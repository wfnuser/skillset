"""Run the offline release planner in a fake author home. Never touch live accounts."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPTS = Path(__file__).resolve().parents[1] / "skills/social-publishing/scripts"
QUOTE = "https://x.com/example/status/123456"
PHOTO = {"xiaohongshu", "bilibili", "zhihu", "douyin", "wechat"}


class PlanTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.env = dict(os.environ, XDG_CONFIG_HOME=str(self.root), HOME=str(self.root))
        self.config = self.root / "skillset/publishing.json"
        self.config.parent.mkdir()
        self.index = self.root / "links.json"

    def run_tool(self, script, *args, code=0):
        r = subprocess.run([sys.executable, "-B", str(SCRIPTS / script), *map(str, args)],
                           env=self.env, text=True, capture_output=True, cwd=self.root)
        self.assertEqual(r.returncode, code, r.stderr + r.stdout[:400])
        return r.stdout

    def plan(self, *args, code=0):
        report = json.loads(self.run_tool("plan_release.py", *args, code=code))
        report["by_id"] = {row["platform"]: row for row in report["targets"]}
        return report

    def test_native_routes_are_separate(self):
        cards = self.plan("cards", "sample")
        article = self.plan("article", "essay")
        self.assertEqual(set(cards["by_id"]), PHOTO | {"x"})
        self.assertEqual(set(article["by_id"]), PHOTO | {"blog"})
        self.assertEqual(cards["by_id"]["zhihu"]["editor"], "发想法")
        self.assertEqual(cards["by_id"]["bilibili"]["editor"], "发布动态")
        self.assertEqual(cards["by_id"]["wechat"]["editor"], "图片消息")
        self.assertEqual(article["by_id"]["wechat"]["editor"], "公众号文章")
        self.assertEqual(article["by_id"]["zhihu"]["editor"], "写文章")
        self.assertEqual(article["by_id"]["douyin"]["editor"], "连续阅读图文")
        self.assertFalse(cards["checked_card_package"])
        self.assertFalse(any("weighted length" in check for check in article["manual_checks"]))
        self.assertFalse(self.index.exists())

    def test_private_scope_explicit_scope_and_weekly_order(self):
        profile = {"defaults": {"destinations": {"cards": ["zhihu"], "weekly": ["wechat", "blog"]}},
                   "platforms": {"blog": {"series": {"weekly": {"deploy_first": True}}}}}
        self.config.write_text(json.dumps(profile))
        self.assertEqual(list(self.plan("cards", "c")["by_id"]), ["zhihu"])
        batch = self.plan("article", "weekly-77", "--weekly")
        self.assertTrue(batch["github_first_on_approved_release"])
        self.assertEqual(list(batch["by_id"]), ["blog", "wechat"])
        one = self.plan("article", "weekly-77", "--weekly", "--only", "wechat")
        self.assertFalse(one["github_first_on_approved_release"])
        self.assertEqual(list(one["by_id"]), ["wechat"])
        self.assertFalse(self.plan("article", "q")["github_first_on_approved_release"])
        self.run_tool("plan_release.py", "cards", "q", "--weekly", code=2)
        self.run_tool("plan_release.py", "cards", "q", "--only", "blog", code=2)

    def test_only_x_and_source_chart(self):
        (self.root / "X.txt").write_text("private draft")
        args = ["cards", "c", "--adapted", "--only", "x", "--package", self.root]
        for bad in ("https://x.com/compose/post", "https://x.com/user/status/1?auth=secret"):
            row = self.plan(*args, "--quote", bad, code=1)["by_id"]["x"]
            self.assertNotIn("quote", row)
        self.plan(*args, "--quote", QUOTE, "--chart", "figure.png", code=1)
        (self.root / "figure.png").write_bytes(b"figure")
        plan = self.plan(*args, "--quote", QUOTE, "--chart", "figure.png")
        self.assertTrue(plan["adapted"])
        self.assertTrue(plan["checked_card_package"])
        self.assertTrue(any("figure credits" in note for note in plan["warnings"]))
        self.assertTrue(any("weighted length" in item for item in plan["manual_checks"]))
        self.assertEqual(list(plan["by_id"]), ["x"])
        self.assertNotIn("pages", plan)
        self.assertEqual(plan["by_id"]["x"]["quote"], QUOTE)
        self.assertNotIn("private draft", str(plan))
        (self.root / "X.txt").write_text(" \u200b\ufeff ")
        self.plan(*args, code=1)

    def test_order_missing_pages_and_incomplete_fields(self):
        folder = self.root / "output"
        folder.mkdir()
        for f in ["01.png", "02.png", "cover.png", "preview-contact-sheet.png"]:
            (folder / f).write_bytes(b"image")
        title = self.root / "知乎想法.txt"
        body = self.root / "B站动态.txt"
        title.write_text("\u200b\n\n有正文")
        body.write_text("标题\n\n#只有话题")
        (self.root / "X.txt").write_text("Text in a different format")
        args = ["cards", "sample", "--package", self.root, "--expected", "3",
                "--only", "zhihu", "bilibili", "x"]
        report = self.plan(*args, code=1)
        self.assertEqual(report["pages"], ["01.png", "02.png"])
        self.assertEqual(report["by_id"]["x"]["errors"], [])
        self.assertIn("Missing title", report["by_id"]["zhihu"]["errors"])
        self.assertIn("Missing body", report["by_id"]["bilibili"]["errors"])
        for f in [title, body]:
            f.write_text("标题\n\n实际正文\n\n#科技")
        self.plan(*args, code=1)
        (folder / "03.jpg").write_bytes(b"image")
        self.assertEqual(self.plan(*args)["pages"][-1], "03.jpg")
        (folder / "3.png").write_bytes(b"duplicate")
        self.plan(*args, code=1)
        (folder / "3.png").unlink()
        (folder / "02.png").rename(folder / "04.png")
        self.plan(*args, code=1)

    def test_index_reconciliation_is_read_only(self):
        record = ["--index", self.index, "record", "sample"]
        self.run_tool("publication_links.py", *record, "x", "published", "--url", QUOTE,
                      "--title", "A title", "--kind", "post")
        for ch, status in [("zhihu","handoff"), ("xiaohongshu","submitted"), ("bilibili","review")]:
            self.run_tool("publication_links.py", *record, ch, status)
        before = self.index.read_bytes()
        rows = self.plan("cards", "sample", "--index", self.index)["by_id"]
        self.assertEqual(rows["x"]["next"], "verify_existing_do_not_submit")
        self.assertIn("resume", rows["zhihu"]["next"])
        for k in ["xiaohongshu", "bilibili"]:
            self.assertIn("do_not_resubmit", rows[k]["next"])
        self.assertEqual(before, self.index.read_bytes())
        self.run_tool("plan_release.py", "article", "sample", "--index", self.index, code=2)
