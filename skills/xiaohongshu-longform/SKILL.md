---
name: xiaohongshu-longform
description: Compile a finished long-form Markdown article into a continuous-reading Xiaohongshu image carousel with natural pagination, restrained typography, inline images, recurring series presets, and traceable source metadata. Use for weekly reflections, monthly essays, annual reviews, travel writing, diaries, and other prose whose order and cadence should remain intact. Do not use for one-idea-per-page knowledge cards, product teardowns, or paper lists.
---

# Xiaohongshu Longform

Compile one canonical article into a readable Xiaohongshu carousel without creating a second drifting draft. Treat the carousel as one continuous article viewed through equal-height page windows, not as a deck of independent cards.

## Start here

1. Read the complete canonical article and its front matter.
2. If the article belongs to a recurring series, read `references/series-presets.md` and apply the matching preset.
3. Record the canonical source and chosen series in `source.md`.
4. Copy `assets/continuous-essay.html` and `assets/render.cjs` into the derivative project instead of starting from blank files.
5. Preserve article order and paginate naturally.
6. Deliver a ready-to-paste opening for the Xiaohongshu post in `caption.md`, alongside the images.

## Canonical-source rule

- Treat the selected Markdown article as the single source of truth.
- Do not silently rewrite, shorten, reorder, or correct it while compiling.
- Keep the derivative carousel in a separate project folder.
- Copy only images actually used into the derivative project's `assets/` folder.
- Reference project-local relative image paths from the rendered HTML.
- Keep platform captions and promotional copy separate from the canonical article.

## Project contract

Each derivative folder should contain:

```text
<slug>/
├── source.md
├── caption.md
├── index.html
├── render.cjs
├── assets/
├── output/
└── preview-contact-sheet.png
```

Record at least the following in `source.md`:

```yaml
source: path or wiki link to the canonical article
mode: continuous-essay
series: monthly-reflection | life-integration-weekly | annual-review | custom
issue: optional
date_range: optional
cover: final cover copy
images: semantic anchor or unanchored
page_plan: ordered page roles
```

## Xiaohongshu post opening

Every export includes `caption.md`: a short opening paragraph for the post's text field, separate from the cover and article images. If the user asks only to revise an existing opening, update this file without re-rendering unchanged images. Explicit image-only requests can omit it.

- Write in the author's first-person, conversational voice, using the current article and supplied wording as evidence. For personal reflections, usually 2–4 short sentences (roughly 60–120 Chinese characters) are enough.
- Begin with the immediate situation or reason for this entry, mention one or two concrete experiences, then end on a small, natural observation. Adapt to the material; do not reuse the same opening every issue or force all three parts.
- Preserve casual phrasing and understated humor. Avoid an article synopsis, a list of section names, marketing hooks, obligatory life lessons, or invented feelings and experiences.
- When the user supplies a draft, lightly polish that draft rather than replacing its meaning. Do not insert the opening into the canonical blog or image body unless requested.
- Keep the file ready to paste: the paragraph itself, with no production notes, explanatory heading, or automatic hashtags/CTA. Show the opening in the final handoff, or link the file if the response would otherwise be long.

Example tone for a holiday entry: “放了几天假，干脆把两周的记录并成一篇写了。没专门赶景点，就在街区里随便走走、吃点东西、看两场电影。感觉还没做什么，假期一下子就过去了。” This illustrates cadence, not reusable factual content.

## Continuous-reading composition

- Mount one article stream and reveal successive equal-height windows from it.
- Use one consistent body area, type size, line height, margins, running header, and footer across body pages.
- Preserve headings only where the source reaches them; never repeat a title because a new image begins.
- Allow paragraphs and, when necessary, sentences to cross page boundaries.
- Keep true headings with the first lines that follow them without reserving a new page for every heading.
- Count inline images by the vertical space they occupy, then continue the article normally.
- Prefer full pages. Fix sparse pages by changing page count or flow boundaries, not by inventing copy or decoration.
- Preserve a few meaningful bold phrases; do not bold whole paragraphs by default.

## Image rules

- Keep semantically anchored images beside the paragraph they illustrate.
- Treat screenshots as evidence: use `object-fit: contain` and do not crop important UI or labels.
- Distribute unanchored images only when they support nearby prose; omit weak filler images.
- Keep captions short, quiet, and centered beneath the image.
- Do not invent stock imagery for a text-first article unless the user asks.

## Cover rules

- Use one primary visual idea: title, formula, quotation, date range, or recurring series mark.
- Keep the series name, issue number, and subtitle subordinate to that idea.
- Reuse a preset's class names and numeric tokens verbatim across issues instead of eyeballing an older image.
- For `life-integration-weekly`, the font-smoothing invariant in the preset is part of the fixed cover contract.
- Include a clear left-swipe cue and count the cover in page numbering.
- Keep the cover legible at thumbnail size and avoid decorative devices that compete with the article identity.

## Build and verification

1. Update `--body-pages`, the mounting script's page count, total counters, article content, and image anchors together.
2. Render numbered `1080×1440` PNG files plus a contact sheet.
3. Adjust the body-page count until the final page is comfortably filled without clipping.
4. Verify text clipping, image cropping, page order, repeated headings, and accidental blank lower bands.
5. Show the cover and contact sheet before optional visual critique or publication.
6. Include `caption.md`; confirm its opening is grounded in this issue and the canonical article remains unchanged.

External publishing requires an explicit user request.

When asked to fill the platform editor, use `social-publishing` for platform settings and the final-review handoff. Keep weekly naming and fixed fields in the weekly writing preset.
