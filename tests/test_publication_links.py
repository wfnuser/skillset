"""Exercise the private publication index with temporary data only."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

CLI = Path(__file__).resolve().parents[1] / "skills/social-publishing/scripts/publication_links.py"


class LinkTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.index = Path(tmp.name) / "works.json"
        self.note = self.index.with_suffix(".md")

    def cli(self, *args, ok=True):
        r = subprocess.run([sys.executable, str(CLI), "--index", str(self.index), *args],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode == 0, ok, r.stderr)
        return r.stdout

    def test_review_to_live(self):
        post = ("record", "weekly-12-13", "zhihu")
        url = "https://zhuanlan.zhihu.com/p/123"
        self.cli(*post, "review", "--title", "周记 12 & 13", "--kind", "weekly", "--url", url)
        self.assertNotIn(url, self.note.read_text())
        self.assertEqual(self.cli("find"), "")
        self.assertIn("weekly-12-13", self.cli("find", "--pending"))
        self.cli(*post, "published", "--url", url)
        self.cli("record", post[1], "blog", "published", "--url", "https://example.org/posts/week/")
        self.assertEqual(self.cli("find", "--issue", "1"), "")
        self.assertEqual(self.cli("find", "--issue", "12"), self.cli("find", "--issue", "13"))
        self.assertIn(url, self.cli("find", "周记", "--platform", "zhihu"))
        self.cli(*post, "handoff", ok=False)
        self.cli(*post, "published", "--url", url + "4", ok=False)
        self.cli(*post, "published", "--url", url + "4", "--replace")
        self.assertIn(url + "4", self.note.read_text())
        self.assertEqual(self.note.read_text().count("周记 12 & 13"), 1)
        self.assertEqual(json.loads(self.index.read_text())["works"][post[1]]["channels"]
                         ["zhihu"]["previous"][0]["url"], url)
        self.assertIn("example.org", self.cli("find", "--platform", "blog"))

    def test_reject_non_reader_links(self):
        for platform, link in [("blog", "http://127.0.0.1:4000/"), ("blog", "https://github.com/a/b"),
                               ("zhihu", "https://zhuanlan.zhihu.com/p/123/edit"),
                               ("douyin", "https://creator.douyin.com/work"),
                               ("wechat", "https://mp.weixin.qq.com/s/test?pass_ticket=bad"),
                               ("zhihu", "https://example.org/wrong-host")]:
            self.cli("record", "abc", platform, "published", "--kind", "article",
                     "--title", "A", "--url", link, ok=False)
        self.assertFalse(self.index.exists())

    def test_x_thread(self):
        for i, url in enumerate(["https://x.com/Example_1/status/123",
                                 "https://twitter.com/Example_1/status/124",
                                 "https://x.com/i/web/status/125"]):
            self.cli("record", f"example-{i}", "x", "published", "--kind", "post",
                     "--title", "Example", "--url", url)
            self.assertIn(url, self.cli("find", f"example-{i}", "--platform", "x"))
        for url in ["https://x.com/compose/post", "https://x.com/Example_1",
                    "https://x.com/Example_1/status/draft", "https://api.x.com/a/status/127",
                    "https://x.com/a/status/127?s=20", "https://x.com/a/status/127#private",
                    "https://other.example/a/status/127"]:
            self.cli("record", "invalid", "x", "published", "--kind", "post",
                     "--title", "Invalid", "--url", url, ok=False)
        self.assertNotIn("Invalid", self.note.read_text())

    def test_share_and_adjacent_note(self):
        args = ("record", "v1", "xiaohongshu", "published", "--kind", "video", "--title", "A")
        url = "https://www.xiaohongshu.com/discovery/item/" + "1"*24 + "?xsec_token=demo&xsec_source=pc_share"
        self.cli(*args, "--url", url.replace("pc_share", "other"), ok=False)
        self.note.write_text("Author's own text")
        self.cli(*args, "--url", url, ok=False)
        self.assertEqual(self.note.read_text(), "Author's own text")
        self.note.unlink()
        self.cli(*args, "--url", url)
        self.cli("render")
        self.assertIn(url, self.note.read_text())


if __name__ == "__main__":
    unittest.main()
