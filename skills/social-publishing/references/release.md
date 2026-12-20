# One request, several destinations

Start from the author's latest source, selected platforms and requested action. Respect “只写 txt”, “先给我审”, “只发 X”, “我自己点发布” and later changes independently. If a prior request to submit was explicitly contingent on approval, proceed once that condition is actually met. A status question calls for checking the live state. When “发” clearly refers to the one pending draft, carry out that submission without another confirmation.

| Request | Scope |
| --- | --- |
| 把这篇外文做成图文，文字先给我审 | Prepare the ordered cards and separate copy, including `X.txt`. Return local files for review. |
| 这版已审，按图文清单一键发布，X 只留 txt | Publish the approved photo posts on the selected channels. Keep X offline. |
| 整理这周的周记，明天来对稿 | Prepare the Markdown and review notes locally. Leave the blog and social accounts alone. |
| 小红书发了吗？ | Check the actual post or submission status. Provide evidence and the reader link when available. |

## Choose by reading experience

| Destination | 图文 · a set of visual points | 博客 · a continuous article |
| --- | --- | --- |
| [小红书](xiaohongshu.md) | 上传图文 · ordered cards | 上传图文 · paginated full text |
| [知乎](zhihu.md) | 发想法 · images and copy | 写文章 · full text and links |
| [B 站](bilibili.md) | 发布动态 · images and copy | 专栏投稿 · full text and landscape cover |
| [抖音](douyin.md) | 发布图文 · ordered cards | 发布图文 · continuous pages |
| [公众号](wechat.md) | 图片消息 with caption | 公众号文章 with inline images |
| [X / Twitter](x.md) | Standalone text, quote the original when adapting it | Text excerpt and live permalink if requested |
| GitHub Pages | Only on request, with an approved article | Canonical blog on an authorized deployment |

Give the user a short list of the selected channels and formats. Use [configuration](configuration.md) to narrow defaults. Do not add GitHub to a normal card release, X to every weekly, or 视频号 to a 公众号 request. Prefer native image posts even when a fallback article exists. Check the current account's available entry points. If an image format is genuinely unavailable, use an approved article on that channel when possible, otherwise write a native text version. Keep one format per platform. Login, permission, moderation and site access failures are blockers for that channel. Report them and supply its offline materials. Do not try another interface to get around a site restriction.

## Delegate once

Use the actual Skill in the local catalog or the sibling skillset checkout. Read the selected Skill before invoking its workflow. The release coordinator owns the task folder, source list and destination-specific fields. Give each producer a bounded input and return artifact. Do not start a second publishing loop.

| Need | Owner | Return to this Skill |
| --- | --- | --- |
| Turn a period of notes into a retrospective | `life-integration-writing` | One reviewed Markdown source and date range |
| Write or edit a blog when requested | `personal-blog-writing` | Canonical Markdown with preserved links and credits |
| Discrete knowledge or social cards | [`guizang-social-card-skill`](https://github.com/op7418/guizang-social-card-skill) | Page plan, ordered images and preview from the selected source and its visuals |
| Paginate a finished essay | `xiaohongshu-longform` or installed `blog-to-xiaohongshu` continuous-essay mode | Reading pages, first-page cover and contact sheet |
| Typeset an Official Account article | `wechat-article-draft` | Themed rich text, native fields, local images and cover pair |

Reuse current approved outputs. When a required producer is missing, finish independent text and routing, identify the missing dependency, and preserve the originals. Avoid re-implementing layout, image generation or theme code in the coordinator. With a weekly, follow the writing Skill's weekly publishing preset and the author's series settings. For an approved multi-platform weekly release configured GitHub-first, deploy only the approved revision and its assets, verify the deployment, writing index, post and images, and record the live URL before filling dependent platforms. Draft-only, export-only and single-destination tasks do not initiate a multi-channel deployment.

## Run the batch

Run from the social-publishing directory. The local planner prints JSON and never contacts a platform. Use one stable slug for the same work across channels, matching the [publication index](publication-links.md). Plan the routes first when assets are missing. Once the card package is ready, run with `--package` and `--expected` before uploading. Use `--only` to restrict channels. Track each requested action separately, including an offline-only exception in a live batch.

```sh
python3 -B scripts/plan_release.py cards example-essay --adapted
python3 -B scripts/plan_release.py cards example-essay --adapted --package "$folder" --expected 9 --quote "$source_post" --chart assets/figure.png
python3 -B scripts/plan_release.py article weekly-16 --weekly
python3 -B scripts/plan_release.py cards example-essay --only x --adapted
```

1. Inspect local records and current drafts, pending items and public posts. Verify the signed-in account. Match title, opening, image count and work. An existing draft gets resumed. A known submission or public post gets checked, never sent twice. If a user edits a platform, preserve that edit. Do not spread it to other channels unless requested.
2. Reuse or produce media. For adaptations, follow [the source workflow](adaptations.md). Keep source links and visual credits in the task directory. Supply editable copy per platform. For article routes retain the Markdown, full article derivatives, any independent teaser text and the reading pages. No card package check is needed for blog releases.
3. For review, link the absolute image folder, copy files and any chart separately. Present only the requested materials. If the author has already signed off on the cards, review the text in one pass. For an offline-only review, stop before filling any editor. Edits invalidate only affected derivatives. Keep the approved version of each channel intact.
4. Read each target guide. In the live form verify the title and body separately after uploads finish. Count actual loaded thumbnails in order, excluding upload placeholders, the add button, contact sheets and previews. Inspect first and last images, crop, topic entities, source, originality and AI disclosure. Check the final editor contents again after saving. A local check cannot prove these fields persisted.
5. Execute the requested action for each channel. If the user is typing, do not move their cursor. For explicit submission, recheck the exact approved wording, source and account and click once. If interrupted, inspect the profile or management page before any retry. Work on independent destinations while a channel is blocked.
6. Report one evidence-backed state per channel. Distinguish local package, filled editor, saved draft, submitted, under review, verified public post and blocked. For a public item give its reader link. Use the index only for real handoffs and submissions. Keep local-only and blocked notes in the task folder. Record a missing public link for later reconciliation.

## Card package check

Use the existing work folder. Keep an ordered `output/01.png`, `02.png`, … or numbered JPEG series. Pass the actual page count from the approved plan to catch a missing last page. The following UTF-8 files use the title on line one, a blank line, then the caption with its own topics. If the live editor lacks a title field, integrate the title once in the opening.

```text
小红书.txt    知乎想法.txt    B站动态.txt    抖音.txt    公众号图片消息.txt
X.txt        (text only, retain the author's paragraph breaks)
```

Read `checked_card_package`, `warnings`, each target's `errors` and `next`, and the remaining `manual_checks`. An empty error list covers only the requested local checks. Inspect actual image contents, attribution, text, approvals and live forms separately. Repair affected channels on a nonzero check. Independent valid destinations can proceed within the user's scope. Reconcile missing or pending records before submitting. Files, media and routing do not grant publication permission. See [X](x.md) for the separate weighted-length check and the intentional long-post exception.
