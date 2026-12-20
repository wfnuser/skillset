#!/usr/bin/env python3
"""Plan one release locally. Inspect existing materials without uploading or changing them."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import sys

from publication_links import CHANNELS, STATES, check_url


# Editor, editable copy filename. A native editor may lack a title field.
CARDS = {
    "xiaohongshu": ("上传图文", "小红书.txt"),
    "zhihu": ("发想法", "知乎想法.txt"),
    "bilibili": ("发布动态", "B站动态.txt"),
    "douyin": ("发布图文", "抖音.txt"),
    "wechat": ("图片消息", "公众号图片消息.txt"),
    "x": ("文字帖", "X.txt"),
}
ARTICLE = {
    "blog": "GitHub Pages",
    "zhihu": "写文章",
    "bilibili": "专栏投稿",
    "wechat": "公众号文章",
    "xiaohongshu": "连续阅读图文",
    "douyin": "连续阅读图文",
}
NEXT = {
    "published": "verify_existing_do_not_submit",
    "review": "check_review_do_not_resubmit",
    "submitted": "check_submission_do_not_resubmit",
    "unavailable": "recover_reader_link",
    "handoff": "check_profile_then_resume_matching_draft",
}


def read_json(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"Expected a JSON object in {path.name}")
    return data


def check_images(folder, expected):
    errors, numbered = [], {}
    for f in (folder / "output").glob("*"):
        if not f.is_file() or f.suffix.lower() not in {".png", ".jpg", ".jpeg"}:
            continue
        if not re.fullmatch("[0-9]+", f.stem):
            continue
        n = int(f.stem)
        if n < 1 or n in numbered or f.stat().st_size == 0:
            errors.append("Invalid, duplicate or empty page " + f.name)
        numbered[n] = f.name
    order = sorted(numbered)
    if not order or order != list(range(1, len(order) + 1)):
        errors.append("Expected consecutive images starting at 01 in output/")
    if expected is not None and len(order) != expected:
        errors.append(f"Expected {expected} images, found {len(order)}")
    return [numbered[n] for n in order], errors


def check_copy(file, channel):
    if not file.is_file():
        return ["Missing " + file.name]
    raw = file.read_text(encoding="utf-8-sig")
    raw = re.sub(r"[\u200b\ufeff\u2060]", "", raw)
    if channel == "x":
        title, body = None, raw
    else:
        title, _, body = raw.partition("\n")
    errors = []
    if title is not None and not re.sub(r"(?:^|\s)#[^\s]+", "", title).strip():
        errors.append("Missing title")
    if not re.sub(r"(?:^|\s)#[^\s]+", "", body).strip():
        errors.append("Missing body")
    return errors


def plan(args):
    cfg = Path(os.getenv("XDG_CONFIG_HOME") or "~/.config").expanduser() / "skillset/publishing.json"
    config = read_json(args.config or cfg) if args.config or cfg.exists() else {}
    defaults = config.get("defaults", {})
    platforms = config.get("platforms", {})
    cards = args.kind == "cards"
    if args.weekly and cards:
        raise ValueError("Use article --weekly for a weekly release")
    if not cards and (args.package or args.expected is not None):
        raise ValueError("The numbered package check is for cards")
    if args.expected is not None and (not args.package or args.expected < 1):
        raise ValueError("--expected requires --package and a positive count")
    if not re.fullmatch(r"[a-z0-9][a-z0-9_.-]*", args.work):
        raise ValueError("Use a stable work ID from the link index")
    key = "weekly" if args.weekly else args.kind
    editors = CARDS if cards else ARTICLE
    selected = args.only or defaults.get("destinations", {}).get(key, list(editors))
    allowed = set(editors) | {"x"}
    if not isinstance(selected, list) or not selected or any(k not in allowed for k in selected):
        raise ValueError(f"Invalid destinations for {key}. Choose from {', '.join(sorted(allowed))}")
    targets = list(dict.fromkeys(selected))
    first = (args.weekly and "blog" in targets and len(targets) > 1 and
             platforms.get("blog", {}).get("series", {}).get("weekly", {}).get("deploy_first"))
    if first:
        targets.remove("blog")
        targets.insert(0, "blog")

    link_file = args.index or defaults.get("publication_index")
    path = Path(os.path.expandvars(str(link_file))).expanduser() if link_file else None
    report = {"work": args.work, "mode": key, "adapted": args.adapted,
              "github_first_on_approved_release": bool(first),
              "checked_card_package": bool(args.package),
              "manual_checks": [
                  "Verify scope, approved wording, media contents, credits and declarations.",
                  "Check the signed-in account, existing posts and drafts, live form and submission status.",
              ],
              "warnings": [], "targets": []}
    if "x" in targets:
        report["manual_checks"].append(
            "Check X weighted length, visible opening, quote and media against the live account.")
    previous = {}
    if path and path.is_file():
        index = read_json(path)
        if index.get("version") != 1 or not isinstance(index.get("works"), dict):
            raise ValueError("Unrecognized publication index")
        work = index["works"].get(args.work)
        if work:
            if work["kind"] != ("post" if cards else key):
                raise ValueError("Work ID already used for another kind. Check the existing work.")
            previous = work["channels"]
            report["indexed_title"] = work["title"]
    else:
        report["warnings"].append("No publication index available. Check live posts and drafts first.")
    if args.adapted:
        report["warnings"].append("Review attribution and copy. No automatic original declaration.")
    image_errors = []
    if args.package:
        if not args.package.is_dir():
            raise ValueError("Missing card package directory")
        if args.adapted and not any(p.is_file() and p.stat().st_size
                                    for p in (args.package / "source.md", args.package / "assets/SOURCES.md")):
            report["warnings"].append("Locate attribution and original figure credits before handoff.")
        if any(c != "x" for c in targets):
            report["pages"], image_errors = check_images(args.package, args.expected)
            if args.expected is None:
                report["warnings"].append("Compare the final page count with the approved plan.")
    for ch in targets:
        entry = previous.get(ch, {})
        state = entry.get("state")
        if state and state not in STATES:
            raise ValueError(f"Unknown publication state for {ch}")
        route = CARDS[ch][0] if cards or ch == "x" else ARTICLE[ch]
        row = {"platform": ch, "name": CHANNELS[ch], "editor": route, "errors": [],
               "state": state or "untracked", "next": NEXT.get(state, "check_live_posts_and_drafts")}
        if ch == "x":
            if args.quote:
                row["editor"] = "Quote · 文字帖"
                try:
                    check_url("x", args.quote)
                    row["quote"] = args.quote
                except ValueError:
                    row["errors"].append("Expected original public X status URL")
            elif args.adapted:
                report["warnings"].append("Locate the original X post or credit the verified source link in X.txt.")
            if args.chart:
                chart = (args.package or Path.cwd()) / args.chart
                if not chart.is_file() or not chart.stat().st_size:
                    row["errors"].append("Missing chart")
                row["chart"] = str(chart)
        elif cards:
            row["errors"].extend(image_errors)
        if args.package:
            row["copy"] = CARDS[ch][1]
            row["errors"].extend(check_copy(args.package / row["copy"], ch))
        report["targets"].append(row)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kind", choices=("cards", "article"))
    parser.add_argument("work", help="Stable publication index slug")
    parser.add_argument("--weekly", action="store_true")
    parser.add_argument("--adapted", action="store_true")
    parser.add_argument("--only", nargs="+", choices=sorted(set(ARTICLE) | set(CARDS)))
    parser.add_argument("--package", type=Path, help="Folder with platform copy and output/ images")
    parser.add_argument("--expected", type=int, help="Approved card count")
    parser.add_argument("--quote", help="Public X status of the source author")
    parser.add_argument("--chart", type=Path, help="Original figure, relative to the package or absolute")
    parser.add_argument("--config", type=Path, help="Private publishing settings")
    parser.add_argument("--index", type=Path, help="Override the local publication index")
    try:
        result = plan(parser.parse_args())
    except (KeyError, OSError, ValueError, AttributeError, TypeError) as error:
        parser.error(str(error))
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return int(any(row["errors"] for row in result["targets"]))


if __name__ == "__main__":
    sys.exit(main())
