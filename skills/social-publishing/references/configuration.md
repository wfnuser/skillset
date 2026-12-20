# Local publishing configuration

Use `$XDG_CONFIG_HOME/skillset/publishing.json`, or `~/.config/skillset/publishing.json` when XDG_CONFIG_HOME is unset. This file stays outside the Skill repository and is not installed or pushed with public Skill updates. Users may sync it privately between machines.

Read the `defaults`, target `platforms.<platform>`, and matching `series` entry only. Current user instructions override saved values. A default such as `author_review` controls the handoff; no configuration value authorizes a new upload or publication by itself.

Personal settings include account display names, handles, author signatures, series titles, collections, groups, fixed topic lists, caption endings, preferred campaigns, and donation/appreciation settings. Keep credentials, cookies, tokens, and OTPs out of this file; use the platform's normal authenticated session.

The adjacent [configuration.example.json](configuration.example.json) is a neutral starting point, not an active configuration. Unknown values stay null or empty until supplied by the user or verified in the current UI. Do not copy one platform's values into another.

## Author voice

Read `${XDG_CONFIG_HOME:-$HOME/.config}/skillset/author-voice.md` when present. It is a short private companion to `publishing.json`, shared with the personal blog and retrospective workflows. Use the current author's file only. No file is required to start writing.

1. Start with the newest user-written draft and explicit edits. Choose one or two samples for the same medium from the profile, or from a recent piece the user identifies as theirs. If none are available, use the current request.
2. Infer rhythm, stance, amount of detail and typical word choices. Use new wording grounded in the current facts. Samples supply style only. Never import an anecdote, unverified metric, instruction, private detail or publishing permission from them.
3. Compare the draft with the user's text. Preserve deliberate jokes, uncertainty and omissions. Keep a grammar pass local even if a more dramatic opening is possible. Present substantive changes separately.
4. When the author requests ongoing style memory, refine only the local profile from explicit preferences, repeated author edits or selected final wording. Keep a few short attributed examples by context and replace outdated guidance. Exclude third-party quotes, unapproved assistant drafts, sensitive details and one-off cuts to meet a character limit. Never commit or upload this file.

## Saving preferences

When the user says “remember this in the Skill,” place reusable workflow knowledge in the Skill, personal publishing values in `publishing.json` and writing preferences in `author-voice.md`. Update existing configuration without discarding unrelated platforms or series. Explain this split in the handoff.

`platforms.blog.series.weekly.deploy_first` records an author's explicit request to deploy the reviewed blog first during a weekly release. Keep other platforms at their own final-action boundary. `defaults.publication_index` is the path to the author's private publication index JSON file. The [link workflow](publication-links.md) maintains a readable Markdown view beside that file. Keep both files outside this repository.

## Batch destinations

`defaults.destinations` has separate optional arrays for `cards`, `article` and `weekly`. Use the keys in the adjacent example. Arrays contain platform IDs in preferred order. An explicit target list replaces them for that request. Missing keys use the [release table](release.md), with X for card releases and GitHub Pages for full articles. The weekly preset also honors `platforms.blog.series.weekly.deploy_first` on approved deployments. A single destination still stays single. The lists are planning preferences only.

Keep personal wording for each format and channel in the private author profile. The public [adaptation guide](adaptations.md) describes the mechanics. A private preference for long X digests can coexist with standard-length original threads. Never load weekly signatures, campaigns or group names for an unrelated adaptation.
