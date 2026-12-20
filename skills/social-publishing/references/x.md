# X / Twitter

Use `platforms.x`, the selected series, and the private [author voice](configuration.md#author-voice). Distinguish copy suggestions, preparing an editor, and publishing. A request to review wording or a bio stays in chat unless the user asks for a live edit. Honor an explicit instruction to publish only the agreed work.

## Source-led quote posts

For adapted card sets, follow [the adaptation guide](adaptations.md). Keep the source post URL, any figure file and the copy in separate fields. Write `X.txt` with only the text the user will see. A requested text review happens there before using the live composer. Lead with attribution and the core point. Use short numbered paragraphs for independent ideas. Attach the original chart in the same post as the claim, with an accurate description where available. A card deck, a naked repost and a reply each lose part of this request.

When the user selects one long text and the account supports it, keep their paragraphs. Check the opening through the first complete point against the standard preview and the whole text against the actual long-post counter. The full draft exceeding the standard target is intentional here. If it cannot fit, prepare a numbered thread and review a material change of format. For regular threads check each post separately as below.

In Quote, inspect the author, original title and post identity, the actual Add a comment field, attachment thumbnail and account. A quoted article preview alone is an empty draft. After submission, open the account's status permalink, expand it, check all points, the photo and the referenced status. Save the publisher's URL in the publication index, keeping the quoted author's URL in the sources.

## Compose for the timeline

- For a cross-post, use the latest published source or approved master indicated by `source_platform`. Preserve the work, facts, full media and order. Adapt the caption to X. Keep outtakes, alternate cuts and campaign tags out unless requested.
- Give the first sentence a concrete observation, useful result, tension or question in the author's own voice. Name the subject and give one payoff before background, calls to action or links. Show the relevant media there when it helps the reader understand. Avoid requiring a click on “Show more” to learn why the post matters.
- Prefer one post when it fits. For a new thread, put one coherent idea in each post. Use two or three when that tells the whole story. [X explains](https://help.x.com/en/using-x/create-a-thread) that four or more posts can collapse in the home timeline. Any post can circulate alone. Give each video its own brief context. Do not bury the only conclusion in a middle reply. Preserve an author's existing split when polishing.
- If asked for variants, vary the angle, such as a first-person learning moment, a specific technique, or a surprising example. If researching successful posts, open the originals and check engagement and author replies. Separate observations from hypotheses about follows or ranking.
- If `collection_link_at_end` is set, put the verified public collection link in the last post. If unavailable, reserve space and ask for the share URL. Keep the draft editable without a placeholder, profile link or substitute episode URL.

## Check length per post

For standard posts and threads, when `prefer_standard_posts` is true or unspecified, aim for at most 280 weighted characters per post, even on a long-post account. Follow the opening check above for an explicitly selected long post. Leave some room for hand edits when practical. The actual preview can vary. [X counting rules](https://docs.x.com/fundamentals/counting-characters) generally count CJK and emoji as two, basic Latin as one and recognized links as 23. Count final whitespace, punctuation, numbering, hashtags and link separators. Do not use a raw string length.

Run the local check from the Skill directory with a JSON array, one exact string per post. It prints counts and warnings without logging copy. Use `--reserve-link` only for a pending link on a new line at the end. Recheck with the actual URL and any label before handoff.

```sh
printf '%s' '["The opening post.", "第二条，附视频。"]' | node scripts/check_x_thread.cjs --reserve-link
```

The checker uses the X-recommended `twitter-text` package. If missing, use the live standard counter or install the isolated dependency locally and rerun.

```sh
npm install --prefix "${XDG_CACHE_HOME:-$HOME/.cache}/skillset/x-text" --ignore-scripts --no-save --package-lock=false --no-audit --no-fund twitter-text@3.1.0
```

- Exit 1 identifies nonstandard posts, including invalid text. Exit 2 indicates a missing dependency or bad input. A fourth post triggers a visibility warning even if each post fits. Empty copy requires a media check. The live standard counter wins on discrepancies, including newer emoji, automatic reply mentions and URL recognition. Ignore remaining long-post quota when assessing the standard preview.
- Tighten repeated setup and filler first. Keep the author's example, qualifications and punchline. When shortening a specific post, do not change its neighbors. Split at a complete thought only when structure is open. If a light edit cannot fit, show the trade-off before substantially rewriting.

## Prepare and verify

1. Check the handle and existing drafts. Reread live fields before each change. If the user is typing, leave focus alone and return suggested text in chat. If they are providing the wording, prepare attachments with empty text.
2. In the composer use **Add post** to extend the same thread. Check the active field before each upload. For distinct video posts, attach each original to its intended post and wait for each to report **Ready**. Verify filenames, durations, order and preview. If blocked, keep the originals intact and report the exact issue. Use a custom cover only when supported.
3. Check content disclosure per post. For AI-generated media use **Made with AI** where applicable. Paid partnership is independent. Recheck both toggles, all text, required links, the standard character counter and how the first lines read without expanding the thread.
4. Leave the live composer open for author review by default. **Post all** publishes the entire thread. After authorized publication, verify public status links and update the [publication index](publication-links.md). If submission is uncertain, inspect the profile before any retry.

## Profile copy

For bio advice, propose a few variants that make the recurring subject and the author's perspective clear early. Keep relevant credentials concise. Use the dedicated website field for a link and suggest a representative pinned post when helpful. [X lists a 160-character bio limit](https://help.x.com/en/managing-your-account/how-to-customize-your-profile). Check the profile editor separately from the post counter. Never promise follower growth or change the profile on a request for ideas.
