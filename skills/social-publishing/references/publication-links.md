# Published work and later citations

Use one private index for weekly issues, articles, image posts and videos. Read `defaults.publication_index` from the author's local publishing configuration. The index stores one work per stable slug and separate records per destination. A combined issue has one slug. Keep an existing slug when a title changes. Use the original issue end date or video release date for sorting.

## At each handoff

1. Look up the title or slug before creating a post. Preserve previous channel records. Apply an author's GitHub-first instruction to a reviewed weekly release. Check the actual deployment revision, writing list, public post and both the response and contents of each image before marking the blog published.
2. On submission, record the observed state immediately. Use `handoff` when the author still has the final action, `submitted` for an accepted submission and `review` for moderation. If a reader URL is issued during review, retain it on the pending record. Never put a draft, admin, login, local preview, repository, or receipt link in the index.
3. After publication or at the next publishing session, reconcile pending records against the author's visible publication list. Open the reader link and check account, title, issue or episode and content. Record `published` only when verified. If a link becomes unavailable, mark it `unavailable` and look for a fresh official share. Avoid resubmission. Keep the last working reader URL during edits.
4. Use the official permalink or public share link. Preserve necessary Xiaohongshu PC share fields when the bare note is inaccessible. Exclude login/session details. Never copy private data or actual publishing URLs into shared Skill files. Report unverified destinations individually.

## Local commands

Run from this Skill directory. The helper only maintains local files. It does not publish to any account. Use `--index PATH.json` before the command to override the configured path. Keep the adjacent generated Markdown file for reading and use the JSON as the source of truth.

```sh
python3 scripts/publication_links.py find --pending
python3 scripts/publication_links.py record "$slug" blog published --kind weekly --title "$title" --order "$period_end" --url "$permalink" --revision "$sha"
python3 scripts/publication_links.py record "$slug" zhihu handoff
python3 scripts/publication_links.py record "$slug" zhihu published --url "$reader_url"
python3 scripts/publication_links.py find "$slug" --platform xiaohongshu
python3 scripts/publication_links.py find --issue 13 --platform blog
```

The first entry requires a title and kind. Use a weekly slug such as `weekly-12-13` with just the issue numbers, without dates. Use `--published-on YYYY-MM-DD` only when the publication date is known. Provide `--checked` if the verification date differs from the workstation date. Only use `--replace` after confirming a new URL belongs to the same work. Use `render` to refresh the Markdown view after a batch import. Serialize writes to the same index across parallel channels.

## When referencing earlier work

For X use the `x` channel with the verified public `https://x.com/<handle>/status/<id>` link, without share parameters. Record the opening post for the thread. When the thread contains distinct previously indexed works, record each work's own verified media post against its slug. Use a separate post slug for a multi-work thread when needed. The composer and profile are never reader links for a post.

Look up the referenced work first. For “上期”, use the preceding published issue by period, including combined issues. Match by content as well as title. Use the destination's preferred platform where configured, such as Xiaohongshu for the author's own work on Zhihu. Check that the selected public link still opens. If it is missing, try the author's published items and update the index. Keep the original citation or flag the gap if unavailable. Leave papers, attribution, license links and unrelated channels untouched.
