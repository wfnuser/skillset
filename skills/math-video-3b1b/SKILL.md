---
name: math-video-3b1b
description: Use when creating or iterating on 3Blue1Brown-style mathematical, AI, or technical explainer videos with HyperFrames, Chinese neural voiceover, verbatim speech-aligned subtitles, and original FluidSynth chamber music. Encodes the verified end-to-end pipeline, strict subtitle alignment rules, and rendered-video QA gates.
---

# 3Blue1Brown-Style Programmatic Video Pipeline (HyperFrames)

Use this skill alongside `hyperframes`, `manim` (`3brown1blue` pedagogy/palette rules), `motionmaxxing`, and `video-spec-builder` whenever producing a narrated math, AI, or technical explainer video.

## Hard Constraints (Non-Negotiable)

1. **Subtitles MUST be verbatim and speech-aligned**:
   - The `data-track-kind="captions"` track is strictly for **real subtitles** matching the exact spoken narration word-for-word.
   - **Never** put paraphrased summaries, bullet takeaways, or shortened headlines in the subtitle track. Concept takeaways, titles, and equations belong on `data-track-kind="graphics"` overlays, never disguised as captions.
   - Split every spoken sentence into readable short chunks (~10–18 CJK characters per line, single line) at natural Chinese/English phrase boundaries and align each chunk's `data-start` / `data-duration` to actual speech timestamps from TTS boundary events (`edge-tts` `WordBoundary` / `SentenceBoundary` calibrated against the trimmed waveform, or forced alignment), never holding one static summary across a 6–12 s paragraph.
2. **Concrete intuition before formalism + strict entity-color binding**:
   - Never open with a raw textbook definition or a blank frame 0. Establish a concrete question, paradox, or visual mechanism first, and earn every formula or technical term visually before introducing abstraction (geometry before algebra in math; token/signal flow before jargon in AI/CS; concrete dilemma before theory in economics/engineering).
   - Bind one semantic hex color per core entity across equations, paper highlights, and 3D/2D visuals throughout the entire film (e.g., Cyan `#3FB4C9`, Coral `#FC6255`, Magenta/Violet `#C084FC`, Gold `#F9E04C`, Green `#83C167` on `#0E1117` slate).
   - Build in 1.0–1.35 s "epiphany pauses" after key questions and visual breakthroughs so the music breathes and the viewer absorbs the insight.
3. **Clean storage boundary**:
   - Keep final publishable MP4, clean HTML compositions, generator scripts, design docs (`STORYLINES.md`, `SPEC.md`, `REVIEW.md`), and compact assets (subset fonts, vendored JS/KaTeX, SFX, MIDI, `timeline.json`) separated from build dependencies.
   - Never place `node_modules`, `.venv`, `__pycache__`, `.hyperframes/`, `.review/`, or large uncompressed intermediate WAVs inside cloud-synced notes vaults or Git repositories.

## Verified 5-Step Workflow

### Step 1: Storylines & Quantified Spec
- Write `STORYLINES.md` (3 distinct approaches, recommend and pick 1) and `SPEC.md` turning every visual adjective into exact numbers (hex palette, font sizes ≥ 28 px, safe areas, banned AI-slop defaults).

### Step 2: Audio-as-Clock Narration + Verbatim Word-Aligned Subtitles
- Synthesize Chinese narration first with `edge-tts` (recommended baseline: `zh-CN-YunxiNeural`, `rate="+8%"`, `pitch="-2Hz"`), trimming outer silence cleanly with `ffmpeg silenceremove` and normalizing narration to `-16 LUFS` / `-1.5 dBTP`.
- Capture per-word timing boundaries (`boundary="WordBoundary"`) and cross-correlate against each trimmed WAV to account for leading silence trim; emit a single source of truth `assets/voice/timeline.json` containing exact scene boundaries, beat cues, and **verbatim timed subtitle chunks**.
- Auto-generate `index.html` and `compositions/captions.html` from `timeline.json` so timing or script edits propagate automatically.

### Step 3: Original Chamber Score & Micro-SFX
- Compose a chapter-aware multi-instrument MIDI score (`mido`) aligned to `timeline.json` scene moods and epiphany pauses (Grand Piano, Cello, Chamber Strings, Celesta, Pizzicato).
- Render via `fluidsynth` + a real sampled open-license SoundFont such as MIT-licensed `MuseScore_General.sf3` (`~/Library/Caches/soundfonts/MuseScore_General.sf3`), avoiding raw sine-wave synth pads.
- Master with `ffmpeg`: highpass `42 Hz`, carve `-3 dB` at `2.4 kHz` for vocal clarity, apply asymmetric speech-synced ducking (`~0.24 s` fast dip to `0.32×` under speech, `~0.55 s` warm bloom to `0.80×` on pauses), and verify `> 85%` energy above `150 Hz` for phone speakers.
- Add sparse, restrained acoustic SFX placed 1 frame after visual peaks.
- Final mix target: `-16` to `-14 LUFS`, True Peak `≤ -1.0 dBFS`.

### Step 4: Deterministic HyperFrames Rendering (Zero Network Fetches)
- Drive every Canvas/3D scene purely from timeline time `t` via a GSAP paused linear proxy (`onUpdate: () => renderAt(state.t)`). Never use `requestAnimationFrame` or `Math.random()`; precompute physics/optimization trajectories once at init.
- Prefer high-DPI 1920×1080 2D Canvas 3D perspective projection + Phong shading + painter's algorithm over spawning multiple WebGL contexts across sub-compositions (avoids headless Chrome context limits and 1 px ANGLE line-width caps).
- Vendor GSAP and KaTeX locally (`output: "html"` in `katex.render` to prevent false `container_overflow` on hidden 1×1 `.katex-mathml`; copy `.woff2`, `.woff`, and `.ttf` KaTeX fonts).
- Subset CJK variable fonts with `pyftsubset` into compact `.woff2` files (`< 2 MB` inline limit) covering every character across HTML and `timeline.json`.
- Keep persistent scene UI clips spanning full scene `data-duration` so elements never blink out 0.1–0.2 s before a cut seam.

### Step 5: Automated Gates + Visual Review + Final MP4 Audit
1. Run `npx hyperframes check --json` — resolve errors, `container_overflow`, and `dead_stretch` (`> 3 s` stillness).
2. Run `npx hyperframes snapshot --review` — visually inspect beats, `±0.2 s` cut seams, and the `360 px` phone sheet; fix all P0/P1 collisions, clipping, orphan wrapping, or spoiler leaks, then re-snapshot changed frames.
3. Render `npx hyperframes render --format mp4 --fps 30`.
4. Audit the actual encoded MP4 with `ffprobe`, `ebur128`, `hyperframes audio`, and an extracted MP4 frame sheet; write `REVIEW.md` and explicitly disclose that audio was measured rather than heard by human ears.
