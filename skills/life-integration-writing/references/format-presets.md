# Format Presets

Read only the preset matching the requested time scale. User instructions and an established series format override these defaults.

## Weekly

Purpose: preserve the week's important inputs, movement, and lived texture while the events are still fresh.

Useful default structure:

```markdown
## 输入
## 研究
## 工作
## 生活
```

- Use a few descriptive `###` subheadings and ordinary paragraphs.
- Keep courses brief: the topic and one memorable point usually suffice.
- For papers, use a flat list of paper titles plus one short sentence each on the key idea, following the paper format in `SKILL.md`.
- Do not force every research idea into its own subsection.
- Prefer one to three short paragraphs per non-paper subtopic.
- Add `输出` only when publishing work is central to that week.
- A recurring series may use front matter such as `type: weekly`, `period`, `series`, `issue`, and `status`.

A PhD Weekly title can follow an established pattern such as:

```markdown
# PhD Weekly #N

> 关于作者在 `YYYY-MM-DD` - `YYYY-MM-DD` 期间的人生积分 #N｜PhD Weekly #N
```

Treat this as a series preset, not a universal title. Preserve the author's pen name, institution suffix, numbering, and exact wording when known.

### Weekly publishing

For a weekly release, work from one saved, approved revision. Read the platform names and formats from `platforms.<platform>.series.weekly`. A narrower request takes priority. Drafting, checking, export-only and single-channel requests never expand into a multichannel deployment.

1. Check the author's release instructions and `platforms.blog.series.weekly.deploy_first`. When the author has requested GitHub first for weekly releases, “准备发布” after review starts with GitHub Pages. An explicit hold or draft-only request overrides this. If deployment was never requested, keep the blog as a local preview.
2. Fetch the deployment branch. Compare the approved article and its images against the remote. Isolate unrelated work. Build and push only the intended changes with a fast-forward push. If the same revision is already live, reuse it.
3. Confirm the remote commit, the successful deployment for that revision, the issue on the public writing list, the reader page and the images. Record the verified public permalink and revision using `social-publishing`. If a step fails, report the exact stage and keep working on independent local assets. Don't distribute a guessed URL.
4. Then prepare the other requested destinations. Use the verified blog URL for 公众号原文链接. For previous issues and videos, look up verified links by work and platform before pasting. A combined issue has a single entry. Check outstanding submissions from the prior handoff when the author publishes manually.

| Destination | Native format | Draft to prepare |
| --- | --- | --- |
| GitHub Pages (`blog`) | Article | Match the previous post's front matter, permalink and local asset layout. Follow the deployment order above. |
| Xiaohongshu (`xiaohongshu`) | 图文 | Export the complete reading carousel with its weekly cover. Prepare a separate caption and the series settings. |
| Zhihu (`zhihu`) | 文章 | Use 写文章. Preserve full text, headings, quotes, inline images and paper links. Apply the Zhihu preference for links to the author's own work. Verify 专栏收录 against `platforms.zhihu.series.weekly.column` in the local configuration. |
| Bilibili (`bilibili`) | 专栏文章 | Use 专栏投稿. Follow the Bilibili weekly cover setting in `social-publishing` to typeset a landscape cover from the current carousel template. Verify images and references. |
| Douyin (`douyin`) | 图文 | Reuse the verified reading pages in order. Supply an independent title and caption. Check the current page limit and cover crop. |
| WeChat Official Account (`wechat`) | 公众号文章 | Use the configured article theme, 摘要, covers, references and account card. |

Prefer the native article editor wherever long-form publishing is available. If an account only offers photo posts, use 图文 and record the change. If access is blocked, keep a local package for that channel and continue the others. Do not turn a weekly into a video. Never copy one channel's collection, tags or closing into another channel by default.

Recheck the saved source before handoff. Refresh outdated derivatives while retaining the author's platform-specific edits. Report each destination as a local package, verified platform draft, submitted, or published. A planned blog URL is not live evidence. GitHub approval never grants permission to submit on other platforms.

Read the author's local publishing configuration before preparing platform derivatives: `$XDG_CONFIG_HOME/skillset/publishing.json`, or `~/.config/skillset/publishing.json` when XDG_CONFIG_HOME is unset. Read only the target platform and series. If no configuration exists, use the author's current instructions and recent published examples; never invent an account, collection, group, or recurring signature.

- Take issue numbers and dates from the latest canonical article. Keep each platform's title pattern independent, including combined-issue punctuation.
- The WeChat backend's **摘要** is a separate field from the article's opening quotation. Apply the configured summary pattern and date range; do not substitute an invented synopsis.
- Prepare a short, independent Xiaohongshu caption. Apply configured closing text, real topic entities, collection, group, and originality settings only to the matching series.
- For WeChat, use `wechat-article-draft`. Fill the configured author, original declaration, appreciation settings, collection, public source link, and native account card. Reuse approved screenshots/covers and verify both crop ratios.
- Reread the canonical file before export because the author may edit concurrently. After a photo changes, update all requested derivatives from the same source.
- Project UI illustrations should come from the current client or a recent screenshot supplied by the project maintainer. Do not label an old README/demo image as the new interface.
- Record GitHub push, local export, platform draft save, and actual publication separately. A local HTML preview is not a WeChat draft. Preserve completed work on other platforms if one platform is unavailable.

Platform interaction details and the final-action boundary belong to `social-publishing`; account and series values belong only to the local configuration.

## Monthly

Purpose: discover what changed across the month and retain a few scenes that give those changes weight.

- Do not concatenate weekly entries.
- Identify one to three recurring themes or movements.
- A narrative title is usually better than “某月月报”.
- Chronology can remain the spine when the month contains a journey or transition.
- Use thematic sections when several parallel threads developed across the month.
- Include fewer, stronger images placed at their semantic anchors.
- The ending may remain unresolved; do not manufacture a monthly lesson.

## Annual

Purpose: reveal long arcs that were difficult to see while living through individual weeks or months.

- Start from evidence: calendar, photos, writing, projects, relationships, travel, health, and unfinished work.
- Group the year by turning points or persistent threads, not necessarily by twelve months.
- Distinguish accomplishments from changes in values, habits, confidence, or responsibility.
- Include failures and abandoned directions when they explain later choices.
- End with current orientation or open questions, not compulsory resolutions.

## Milestone or transition

Purpose: make sense of one boundary in life.

Possible spine:

```text
before -> decision or rupture -> movement and encounters -> arrival -> what remains unsettled
```

- Reconstruct the scene and sequence before interpreting it.
- Let people, place, and material details carry emotional weight.
- Avoid rewriting the event as inevitable in hindsight.
- Use dates and images to preserve provenance without turning the piece into a timeline dump.

## Open period

Purpose: summarize a user-defined interval or life stage that does not fit a calendar preset.

- Ask what boundary makes the period meaningful only when it cannot be inferred.
- For a multi-month period, prefer two to four cross-cutting threads or phases rather than week-by-week replay.
- Choose chronology for a journey and themes for parallel life domains.
- Use `milestone` only when one transition clearly organizes the surrounding material; otherwise keep `open-period`.
- Borrow metadata and title conventions from the nearest established series, but do not force weekly or annual headings onto it.
