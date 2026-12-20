# skillset

Personal Agent Skills maintained by [wfnuser](https://github.com/wfnuser). Each Skill is self-contained under `skills/<name>/` and follows the shared `SKILL.md` convention used by Codex, Claude Code, Cursor, OpenCode, and other compatible agents.

## Included Skills

### Writing

| Skill | Purpose |
| --- | --- |
| `personal-blog-writing` | Draft, restructure, or lightly polish a personal Chinese blog article while preserving the author's voice. |
| `life-integration-writing` | Turn diaries, Logseq fragments, photos, and activity records into weekly, monthly, annual, milestone, or other personal life summaries. |

### Publishing and artifacts

| Skill | Purpose |
| --- | --- |
| `xiaohongshu-longform` | Compile long-form prose into a continuous-reading Xiaohongshu carousel with natural pagination and recurring series presets. |
| `social-publishing` | Route [multi-platform releases](skills/social-publishing/references/release.md) by format. Coordinate original or adapted cards, full articles, weekly posts, videos and X text with author review and link verification. |
| `wechat-article-draft` | Format Markdown in the 绿意 theme and save a WeChat Official Account draft with a cover and a native account card for author review. |
| `super-reading` | Produce a fixed three-page paper-reading deck and matching HTML explainer. |
| `interactive-teaching-html` | Build source-grounded or standalone interactive teaching pages with natural derivations, linked visualizations, and optional self-tests. |
| `math-video-3b1b` | Produce 3Blue1Brown-style mathematical and technical explainer videos with HyperFrames, verbatim speech-aligned Chinese subtitles, and FluidSynth chamber music. |
| `storage-analyzer` | Analyze macOS or Windows disk usage and generate a safe, interactive cleanup report. |

The writing Skills produce or refine the canonical article. Presentation Skills consume an approved article or analysis and generate a derivative artifact. Continuous long-form pages belong to `xiaohongshu-longform`; discrete knowledge or promotional cards should use a dedicated social-card Skill such as [`guizang-social-card-skill`](https://github.com/op7418/guizang-social-card-skill) rather than being mixed into the long-form compiler.

## Install

Install every Skill globally for every agent supported by the `skills` CLI:

```bash
npx skills add wfnuser/skillset --skill '*' --agent '*' --global --yes
```

Install only one Skill:

```bash
npx skills add wfnuser/skillset --skill super-reading --agent '*' --global --yes
```

Alternatively, clone the repository and run:

```bash
./scripts/install.sh
```

Install this collection together with the recommended third-party Skills:

```bash
./scripts/bootstrap.sh
```

Preview everything the bootstrap would install without changing the machine:

```bash
./scripts/bootstrap.sh --dry-run
```

For local development, link all agents directly to this checkout so edits become visible immediately:

```bash
./scripts/bootstrap.sh --local
```

Restart or open a new session after installing so each agent refreshes its Skill catalog.

## Private publishing preferences

The writing and publishing Skills can read an optional private `author-voice.md` beside `publishing.json`. The [voice guide](skills/social-publishing/references/configuration.md#author-voice) explains how to use selected writing samples. The [X guide](skills/social-publishing/references/x.md) includes a local thread-length check.

Public Skills contain reusable workflows and neutral examples. Personal publishing settings live outside this repository at `$XDG_CONFIG_HOME/skillset/publishing.json` (default `~/.config/skillset/publishing.json`). Account names, collections, groups, signatures, and recurring captions are not pushed to GitHub. See the `social-publishing` configuration reference for the example format. Sync this file privately if multiple machines should share the same preferences.

## Update

For a normal remote installation:

```bash
./scripts/update.sh
```

For a local development checkout, pull the repository; linked agents see the new files immediately:

```bash
git pull --ff-only
```

## Maintain

1. Edit the canonical source under `skills/<name>/`, never an installed copy under an agent's home directory.
2. Keep reusable instructions in `SKILL.md`; move conditional detail into `references/`, deterministic helpers into `scripts/`, and output templates into `assets/`.
3. Run `python3 scripts/validate.py` before committing.
4. Test the affected Skill on a realistic request and inspect its produced artifact.
5. Commit and push. Remote installations can then update with `npx skills update`.

Use Git tags such as `v0.1.0` for known-good snapshots. Keep ordinary installations on the default branch so `skills update` receives the latest maintained version.

Generated artifacts, personal source material, credentials, and machine-specific absolute paths do not belong in this repository.

## Repository Model

This repository intentionally contains only original Skills maintained here. Third-party Skills remain separate dependencies and retain their own upstream repositories and licenses.

Recommended third-party Skills are declared once in [`third-party-skills.json`](third-party-skills.json). The manifest records only installation metadata, purpose, and upstream license; it does not copy third-party source code into this repository. `scripts/bootstrap.sh` installs this repository first and then processes that manifest.

To recommend another third-party Skill, add one entry to the manifest and run:

```bash
python3 scripts/validate.py
./scripts/bootstrap.sh --dry-run
```

## License

[MIT](LICENSE) © 2026 Qinghao Huang
