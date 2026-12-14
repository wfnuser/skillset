# Local publishing configuration

Use `$XDG_CONFIG_HOME/skillset/publishing.json`, or `~/.config/skillset/publishing.json` when XDG_CONFIG_HOME is unset. This file stays outside the Skill repository and is not installed or pushed with public Skill updates. Users may sync it privately between machines.

Read the `defaults`, target `platforms.<platform>`, and matching `series` entry only. Current user instructions override saved values. A default such as `author_review` controls the handoff; no configuration value authorizes a new upload or publication by itself.

Personal settings include account display names, handles, author signatures, series titles, collections, groups, fixed topic lists, caption endings, preferred campaigns, and donation/appreciation settings. Keep credentials, cookies, tokens, and OTPs out of this file; use the platform's normal authenticated session.

The adjacent [configuration.example.json](configuration.example.json) is a neutral starting point, not an active configuration. Unknown values stay null or empty until supplied by the user or verified in the current UI. Do not copy one platform's values into another.

When the user says “remember this in the Skill,” place reusable workflow knowledge in the Skill and personal values in this local file. Update existing configuration without discarding unrelated platforms or series. Explain this split in the handoff.

`platforms.blog.series.weekly.deploy_first` records an author's explicit request to deploy the reviewed blog first during a weekly release. Keep other platforms at their own final-action boundary. `defaults.publication_index` is the path to the author's private publication index JSON file. The [link workflow](publication-links.md) maintains a readable Markdown view beside that file. Keep both files outside this repository.
