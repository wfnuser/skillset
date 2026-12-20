---
name: social-publishing
description: Coordinate one-request publishing (一键发布) of 图文, source-based social cards, translations, blogs, weeklies, videos and X threads across Xiaohongshu, Zhihu, Bilibili, Douyin, WeChat Official Accounts, GitHub Pages and X/Twitter. Use for platform copy, author review, drafts, bios, covers, submission and verified links.
---

# Social Publishing

Own release decisions, platform copy, submission and verification. Use the approved source or the author's latest edits. For a preparation request, fill all requested fields and leave the final action to the author. With a clear instruction to publish an identified work to specific destinations, carry it through and verify those destinations. Approval of wording alone leaves the publication decision open. Keep prior explicit authorization in scope across turns.

## Choose the route first

For a multi-platform request or a 图文, article or weekly release, read [Release workflow](references/release.md). Resolve the requested scope before opening editors. One request can cover a batch. A channel list, local setting, or the word “一键” does not expand that scope.

- **图文 / cards**. Discrete visual points. Send the images to 小红书图文、知乎想法、B 站动态、抖音图文、公众号图片消息. Write a separate text version for X. For a translation, excerpt or reworked hit post, also read [Source adaptations](references/adaptations.md). Use `guizang-social-card-skill` for card production when needed.
- **博客 / article**. Preserve the full reading sequence. Use the blog and native article editors, with continuous reading pages for photo platforms. Weekly is an article preset. The release guide maps the writing, rendering and WeChat Skills to their parts.
- **Videos, individual answers, bios and focused edits**. Go directly to the relevant platform guide. A Zhihu answer remains a separate work even during a simultaneous carousel release.

Use [plan_release.py](scripts/plan_release.py) for repeatable batch routing, duplicate checks and card package inspection. It only reads local inputs. Complete actual editor work with the available platform tools. Never report an offline check as a live submission.

## Load the author's configuration

Read [references/configuration.md](references/configuration.md) and the local configuration for the requested platform and series. Keep account identities, collection/group names, fixed captions, and campaign preferences out of this public Skill. Current user instructions take precedence; configuration never grants permission to publish by itself.

Before drafting, editing or matching a voice, read the optional [private writing profile](references/configuration.md#author-voice) and the latest author text. For proofreading keep the structure and change only the requested wording. A request for alternatives leaves the live text alone. Recheck the target field immediately before writing and protect concurrent edits.

## Shared workflow

- Read [Publication links](references/publication-links.md) before reusing earlier work and after each submission or handoff. Reconcile pending entries before retrying. Retain a verified public link per destination. Keep one stable work ID across formats.
- For long-form drafts, retain links and inline images from the latest article. Upload local originals where remote imports fail. For carousels, check the ordered images and use platform-specific captions. Check for an existing draft before creating one. Reopen saved drafts when possible and leave the final action to the author.
- When asked to mirror an edited post, read the actual post detail or latest editor text. A management list can omit the body. Preserve the title, wording and intentional deletions. Carry relevant topics into native fields and omit source-only campaigns unless requested.

- When the author has configured their own creations as original by default, apply that declaration without asking again. Reposts, translations, adaptations, or uncertain provenance require a note for the author's final review; do not label them original automatically.
- Originality and AI-content disclosure are separate. Apply a platform's AI-content declaration when the actual media warrants it, even for the author's own work.
- Keep platform settings separate. A collection, category, topic, campaign, group, cover ratio, or signature on one platform is not a default for the others. Weekly-specific templates do not apply to unrelated math videos.
- Retain edits the author has already made in the live editor. Verify the account, uploaded media, and selected settings using the current UI.
- For math videos, check for both episode-specific covers before uploading. If either is missing or stale, use the math-video-3b1b cover workflow with the episode sources to generate the needed variant. Preserve any approved, current variant. If the sources are missing, flag the gap before handoff.
- Reuse the existing generated cover variants: choose landscape or portrait according to the platform slot. Inspect additional crops for complete titles and key graphics. Do not substitute a video frame, platform AI cover, or redesigned image when approved covers already exist unless the author asks.
- Track each platform as prepared, saved, submitted, under review, blocked, or published based on observed evidence. An open editor is not proof of a saved draft; a local export is not a platform draft.

## Platform references

- X / Twitter (推特): read [references/x.md](references/x.md) for posts, threads, profile copy, media and the [weighted length check](scripts/check_x_thread.cjs). Check each post independently, including any final link. Put the point where the reader will see it without expanding the thread.
- Xiaohongshu: read [references/xiaohongshu.md](references/xiaohongshu.md).
- Bilibili: read [references/bilibili.md](references/bilibili.md).
- Zhihu: read [references/zhihu.md](references/zhihu.md).
- Douyin: read [references/douyin.md](references/douyin.md).
- WeChat Channels (视频号). Check `platforms.wechat_channels.prepare_copy_pack_with_video` for every video handoff, including cross-posts. When enabled, save a small offline `wechat-channels.html` beside the episode with separate copy buttons for the full description (series title, latest author wording and relevant hashtags) and a punctuation-light short title. Provide a manual copy fallback and relative links to the MP4 and both covers. Keep campaign tags exclusive to their source platform. Keep declaration reminders outside the copied text. Include both fields directly in chat. Never put session links or credentials in the file. A copy pack does not authorize submission.
- WeChat Official Account photo messages use [the native photo workflow](references/wechat.md). For articles use the existing `wechat-article-draft` Skill; keep its formatting, image hosting, and account-card rules there. Weekly naming and fixed fields remain in `life-integration-writing`'s weekly publishing preset.

Record reusable UI behavior in the platform reference and personal values in the local configuration. Do not turn a campaign's current availability or a one-off title into a permanent default.
