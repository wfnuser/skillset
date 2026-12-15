#!/usr/bin/env python3
"""Maintain the author's private cross-platform links and generate an Obsidian table."""
from __future__ import annotations

import argparse
import ipaddress
import json
import os
import re
import sys
import tempfile
from datetime import date
from pathlib import Path
from urllib.parse import parse_qsl, unquote, urlsplit

CHANNELS = {
    "blog": "博客", "xiaohongshu": "小红书", "zhihu": "知乎", "bilibili": "B 站",
    "douyin": "抖音", "wechat": "公众号", "wechat_channels": "视频号", "youtube": "YouTube",
    "x": "X",
}
HOSTS = {
    "xiaohongshu": ("xiaohongshu.com", "xhslink.com"),
    "zhihu": ("zhihu.com",), "bilibili": ("bilibili.com", "b23.tv"),
    "douyin": ("douyin.com",), "wechat": ("mp.weixin.qq.com",),
    "wechat_channels": ("channels.weixin.qq.com", "weixin.qq.com", "weixin.qq.com.cn"),
    "youtube": ("youtube.com", "youtu.be"),
    "x": ("x.com", "twitter.com"),
}
TYPES = {"weekly": "周记", "video": "视频", "article": "文章", "post": "图文"}
STATES = {"handoff": "待核实", "submitted": "已提交", "review": "审核中",
          "published": "已发布", "unavailable": "失效"}
# Only reader-facing query fields. A Xiaohongshu public share must remain intact.
QUERY = {
    "xiaohongshu": {"source", "xhsshare", "xsec_source", "xsec_token"},
    "wechat": {"__biz", "mid", "idx", "sn", "chksm", "scene"},
    "youtube": {"v", "t"}, "bilibili": {"p", "t"},
}


def check_url(channel, url):
    u = urlsplit(url)
    host = u.hostname or ""
    path = unquote(u.path).lower()
    if (u.scheme != "https" or u.username is not None or u.password is not None
            or "." not in host or host.endswith((".local", ".localhost", ".internal"))
            or u.port not in (None, 443) or re.search(r'[\s<>|\\\x00-\x1f]', url)):
        raise ValueError("Use a public HTTPS reader link")
    try:
        addr = ipaddress.ip_address(host)
    except ValueError:
        addr = None
    if addr or host.startswith(("creator.", "member.", "studio.", "admin.")) or re.search(
            r"/(edit|editor|drafts?|manage|management|creator|upload|preview|platform)(/|$)", path):
        raise ValueError("Local, creator and editor links cannot be cited")
    if channel != "blog" and not any(host == d or host.endswith("." + d) for d in HOSTS[channel]):
        raise ValueError("Link belongs to a different platform")
    if channel == "blog" and host in {"github.com", "www.github.com", "raw.githubusercontent.com"}:
        raise ValueError("Use the deployed blog page")
    if channel == "wechat" and not re.match(r"^/s(?:/|$)", path):
        raise ValueError("Use the public article share link")
    if channel == "x" and (
            host not in {"x.com", "www.x.com", "twitter.com", "www.twitter.com", "mobile.twitter.com"}
            or u.fragment or not re.fullmatch(r"/(?:[a-z0-9_]{1,15}|i/web)/status/[1-9][0-9]*/?", u.path, re.I)):
        raise ValueError("Use a public X post permalink")
    params = dict(parse_qsl(u.query, keep_blank_values=True))
    if set(params) - QUERY.get(channel, set()) or "=" in unquote(u.fragment):
        raise ValueError("Remove tracking, session and non-reader parameters")
    if "xsec_token" in params and not (params.get("xsec_source") == "pc_share"
            and re.fullmatch(r"/(discovery/item|explore)/[0-9a-f]{24}/?", path)):
        raise ValueError("Use the official public note share link")


def registry_path(explicit):
    if explicit:
        return Path(explicit).expanduser()
    cfg = Path(os.environ.get("XDG_CONFIG_HOME") or "~/.config").expanduser() / "skillset/publishing.json"
    path = json.loads(cfg.read_text(encoding="utf-8"))["defaults"].get("publication_index")
    if not path:
        raise ValueError("Configure defaults.publication_index or supply --index")
    return Path(os.path.expandvars(path)).expanduser()


def atomic_write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=path.parent, delete=False) as f:
        f.write(text)
    os.replace(f.name, path)


def table(data):
    lines = ["# 发布链接", "", "每行对应一篇文章或一部作品。点平台名打开原文。合刊只记一行。",
             "「—」表示尚未收录链接，不代表没有发布。待核实、已提交和审核中的条目暂不引用。",
             "", "<!-- Generated from " + data["file"] + " by publication_links.py -->"]
    for kind, heading in TYPES.items():
        rows = [w for w in data["works"].values() if w["kind"] == kind]
        if not rows:
            continue
        cols = [c for c in CHANNELS if any(c in w["channels"] for w in rows)]
        lines += ["", "## " + heading, "", "| 作品 | " + " | ".join(CHANNELS[c] for c in cols) + " |",
                  "| " + "--- | " * (len(cols)+1)]
        for w in sorted(rows, key=lambda r: r["order"], reverse=True):
            cells = [w["title"].replace("|", "｜").replace("\n", " ")]
            for c in cols:
                entry = w["channels"].get(c)
                if not entry:
                    cells.append("—")
                elif entry["state"] == "published":
                    check_url(c, entry["url"])
                    cells.append(f'[{CHANNELS[c]}](<{entry["url"]}>)')
                else:
                    cells.append(STATES[entry["state"]])
            lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(l.rstrip() for l in lines) + "\n"


def record(data, args):
    if not re.fullmatch(r"[a-z0-9][a-z0-9_.-]*", args.work):
        raise ValueError("Use a stable work slug")
    if args.url:
        check_url(args.platform, args.url)
    if args.state == "published" and not args.url:
        raise ValueError("A verified public URL is required")
    works = data["works"]
    if args.work not in works:
        if not args.title or not args.kind:
            raise ValueError("First entry needs --title and --kind")
        works[args.work] = {"title": args.title, "kind": args.kind,
                            "order": args.order or args.checked, "channels": {}}
    w = works[args.work]
    if args.kind and w["kind"] != args.kind:
        raise ValueError("Work ID already used for a different kind")
    channels = w["channels"]
    old = channels.get(args.platform, {})
    if args.checked < old.get("checked", ""):
        raise ValueError("Stale update")
    if old.get("state") == "published" and args.state not in ("published", "unavailable"):
        raise ValueError("Keep the verified URL while preparing a revision")
    if old.get("url") and args.url and old["url"] != args.url and not args.replace:
        raise ValueError("Different URL: verify the same work and use --replace")
    if args.revision and not re.fullmatch("[0-9a-f]{7,64}", args.revision):
        raise ValueError("Invalid revision")
    if args.title:
        w["title"] = args.title
    if args.order:
        w["order"] = args.order
    update = dict(state=args.state, checked=args.checked)
    for key in ("url", "revision", "published_on"):
        value = getattr(args, key)
        if value:
            update[key] = value
    if old.get("url") and args.url and old["url"] != args.url:
        update["previous"] = [*old.get("previous", []),
                              {k: v for k, v in old.items() if k != "previous"}]
    channels[args.platform] = {**old, **update}


def iso(s):
    return date.fromisoformat(s).isoformat()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--index", help="Local JSON location (overrides publishing.json)")
    cmds = p.add_subparsers(dest="action", required=True)
    put = cmds.add_parser("record")
    put.add_argument("work")
    put.add_argument("platform", choices=CHANNELS)
    put.add_argument("state", choices=STATES)
    put.add_argument("--kind", choices=TYPES)
    put.add_argument("--title")
    put.add_argument("--url")
    put.add_argument("--replace", action="store_true")
    put.add_argument("--order", type=iso, help="Issue end date or work date")
    put.add_argument("--checked", type=iso, default=date.today().isoformat())
    put.add_argument("--published-on", type=iso)
    put.add_argument("--revision")
    lookup = cmds.add_parser("find")
    lookup.add_argument("query", nargs="?", default="")
    lookup.add_argument("--platform", choices=CHANNELS)
    lookup.add_argument("--issue", type=int, help="Exact weekly issue, including combined editions")
    lookup.add_argument("--pending", action="store_true")
    cmds.add_parser("render")
    a = p.parse_args()
    path = registry_path(a.index)
    if path.suffix.lower() != ".json":
        p.error("Expected a private .json index")
    original = path.read_bytes() if path.exists() else None
    if original is None and a.action != "record":
        p.error("No publication index at this location")
    data = json.loads(original) if original is not None else {"version": 1, "works": {}}
    if data.get("version") != 1 or not isinstance(data.get("works"), dict):
        p.error("Unrecognized publication index")
    if a.action == "find":
        for slug, w in sorted(data["works"].items(), key=lambda x: x[1]["order"], reverse=True):
            if a.issue is not None and (w["kind"] != "weekly" or
                                        str(a.issue) not in re.findall(r"\d+", slug)):
                continue
            if a.query.casefold() not in (slug + " " + w["title"]).casefold():
                continue
            for c, e in w["channels"].items():
                if a.platform and c != a.platform:
                    continue
                if a.pending != (e["state"] != "published"):
                    continue
                if not a.pending:
                    check_url(c, e["url"])
                print(slug, w["title"], c, STATES[e["state"]] if a.pending else e["url"], sep="\t")
        return
    md = path.with_suffix(".md")
    if md.exists() and ("<!-- Generated from " + path.name + " by publication_links.py -->") not in md.read_text(encoding="utf-8"):
        p.error("An existing Markdown note uses that name. Choose a dedicated index path")
    if a.action == "record":
        record(data, a)
    view = table(dict(data, file=path.name))
    if original != (path.read_bytes() if path.exists() else None):
        p.error("Index changed concurrently. Reread and retry")
    if a.action == "record":
        atomic_write(path, json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    atomic_write(md, view)


if __name__ == "__main__":
    try:
        main()
    except (OSError, KeyError, ValueError) as err:
        sys.exit(str(err))
