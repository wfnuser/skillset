# Bilibili

## 图文动态

For cards use a native dynamic post with images. Check existing dynamics first. Fill the title even if marked optional whenever a title is supplied. Read the current length counter, including the 20-character field where shown. Fill the separate body with the approved short introduction. Verify the first card and all thumbnails after upload. An active 发布 button alone says nothing about the title or body. Do not send a duplicate 专栏 or inherit its collection, cover or video tags.

## Weekly articles

- Open 专栏投稿 and check 草稿箱 for the same issue before 新的创作. Use the editable article pane, not the phone preview. A video series and a 专栏文集 are separate. Do not create a new 文集 without a request.
- For the weekly article cover, use the current issue's approved Xiaohongshu typography in a landscape layout when `platforms.bilibili.series.weekly.cover_variant` is `weekly-integral-landscape`. Keep the series label, dates, integral and subtitle. Drop the swipe prompt and page number. Leave illustrations in the body. Never crop or stretch the portrait cover to fit.
- From this Skill directory, run `node scripts/weekly_bilibili_cover.cjs <carousel/index.html> <article/cover-16x9.png>` with Playwright, Chromium and mathjax-full 3.x available. The renderer reads the three fields from the corresponding weekly cover and exports a separate 1920 × 1080 PNG. Inspect the integral limits, issue, dates, type and crop before handoff. If the author wants to upload it personally, provide the file and leave the editor untouched.
- Paste the formatted article in sections around the original local images. Check each image against the paragraphs immediately before and after it. Recheck pasted links after the editor finishes processing them. If it strips external links, keep the titles in the text and append the missing addresses once under 参考链接. Preserve asset credits and licenses.
- In 发布设置 choose 自定义封面, check the crop, and set originality and AI assistance independently. Only add a relevant available topic. Wait for 保存成功 after 保存为草稿. The editor URL may be generic, so identify the saved draft by its title.

## Videos

- Keep Bilibili's title, description, tags, category, collection, and campaign choices separate from Xiaohongshu's.
- For the author's own videos, select **自制** where offered. Apply AI-content disclosures according to the actual media.
- Prefer an existing landscape cover; check the crop and mobile-size legibility.
- Read the category and collection from Bilibili's own local configuration and verify them in the creator UI. When the user requests a collection and no matching one exists, create and join the agreed collection.
- The current editor offers **含AI生成内容** and an independent **内容为自制：未经作者允许，禁止转载** declaration. Originality does not replace the AI label.
- The cover editor may have separate **4:3 首页推荐** and **16:9 个人空间** slots. Upload the approved landscape cover to both, then adjust the 4:3 crop without cutting off its title; verify both previews. Clicking a video-frame thumbnail can replace the uploaded cover.
- Auto-detected categories and tags may be unrelated. Check them after upload and remove unsuitable suggestions. Add tags one at a time and wait for the visible validation result before adding the next.
- Upload completion may overwrite the initial title with the filename. Verify the final title after upload and cover editing; if form filling does not persist, use normal keyboard input and blur the field.
- Honor the requested final action. After explicit publication, **稿件投递成功** confirms submission; the progress page separately shows transcoding and review. Do not describe review-in-progress as publicly available.
- 存草稿 may redirect to the draft list after 已存入草稿箱. For a live handoff, reopen the saved title, check the cover, title, declaration, category, tags and collection, and leave 立即投稿 to the author. If the page changes to 稿件投递成功, stop and check 视频管理 for the existing BV number before any retry.
