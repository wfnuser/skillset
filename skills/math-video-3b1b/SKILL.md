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
2. **Concrete intuition before formalism + explicit opening bridge + strict entity-color binding**:
   - **Choose a compelling hook that belongs to this topic.** A striking animation, a short story, a surprising observation, a concrete application, or a genuine question can all work. An opening question is optional. Skip contrived puzzles and generic introductions. Start with a meaningful frame and name the core concept in the video title.
   - Connect the hook to the mathematics in the first few seconds. Build intuition through the animation, name the concept, and return to the hook to explain what happened. Distinguish the particular example from the general result.
   - **Restrained 2–3 Color Palette Discipline (2026-12-11 user rule)**: Stick to **2 primary accents + at most 1 muted alert accent** on `#0E1117` slate + neutral Ivory/Slate (`#F4F6FA` / `#94A3B8`) — e.g., Calm Cyan `#58C4DD` + Warm Gold `#F4D35E` + Soft Coral `#E06C75`. Keep card borders subtle neutral slate (`rgba(148,163,184,0.24)`) and keep section-number colors consistent across scenes; **avoid 5-color neon rainbow screens** (mixing bright green, bright purple, bright cyan, bright gold, and bright red together).
   - Build in 1.0–1.35 s "epiphany pauses" after key questions and visual breakthroughs so the music breathes and the viewer absorbs the insight.
3. **Visual text minimalism & Option A Clean Chinese Headers (少字、无 `ACT`/英文眉标、让几何说话)**:
   - Keep on-screen HUD cards and overlays ultra-concise: **short keyword titles, 4–10 character phrases, and clean KaTeX formulas only**.
   - Never duplicate full spoken narration sentences as paragraphs on screen cards — let the voiceover + verbatim subtitles carry the prose while the canvas breathes visually.
   - **No PPT/AI `ACT 01` Headers (2026-12-11 user rule)**: Never render English ALL-CAPS eyebrows (`ACT 01 · ...`) or boxed top-right text pills on Chinese math videos. Default to **Option A**: top-left restrained Chinese index + title (`01 / 什么是矩阵的秩`), top-right pure borderless KaTeX formula (or clean blank space).
4. **Native Chinese Math Voice & Mathematical Rigor (中文母语讲数学，零 AI 味、零翻译腔)**:
   - Write directly in natural native Chinese — like a mathematician who genuinely understands the subject explaining enthusiastically to a friend. **Never** think in English and translate literally (ban translationese such as "整张矩阵的真正动作", "建立起一座可逆桥梁").
   - **Let the math provide the surprise**: ban AI hype/clickbait filler ("大名鼎鼎", "一秒就透", "几何真相", "终极利器", "生死线", "尽收眼底", "最完美", "刺眼").
   - Follow the mathematical dependency between ideas. Use a question when it naturally advances the explanation. A demonstration or a direct statement can do the same job.
   - **Strict mathematical precision**: colloquial speech and rigor must coexist (e.g., never confuse column space $C(A)$ with codomain $\mathbb{R}^m$; state the square-matrix condition for invertibility; distinguish unique orthogonal projection $A\hat{\mathbf{x}}$ from unique least-squares $\hat{\mathbf{x}}$; use real theorem names only).
   - **Series ending**. Finish the opening example, give a dedicated spoken recap, then connect it to the next episode. Follow the sequence below. If the creator has a configured logo or handle, fade it into an unobtrusive corner using the same timing as the next-episode title. Keep the lesson, recap and transition question free of branding. Omit the mark when there is no preview title. Leave clean space around formulas. Omit spoken self-introductions, requests to follow, and standalone logo or series-title end cards.
5. **Restrained full-bleed covers in BOTH 16:9 & 3:4 (`cover-16x9.png` + `cover-xhs-3x4.png`)**:
   - **Generate both covers for every new episode**, even when the request mentions only one platform or the MP4. Render `cover-16x9.html` → `cover-16x9.png` (1920 × 1080, Bilibili/Zhihu) and `cover-xhs.html` → `cover-xhs-3x4.png` (1242 × 1656, Xiaohongshu) in headless Chrome after local fonts, math and graphics finish loading.
   - Start from the series’ last approved cover layouts. Reuse the current episode’s drawing code, fonts and key geometry. Compose each ratio independently. Typically place the title on the left and the visual on the right in landscape, then move the title above the visual in portrait. Keep the episode number and wording consistent. Avoid stretching or cropping one layout into the other.
   - Before handoff, check both PNG dimensions and review both at thumbnail size for legibility, missing glyphs and clipped labels. Record both files in `REVIEW.md`. Regenerate affected variants if the episode number, title or main visual changes. Preserve approved covers across audio-only or timing-only revisions.
   - **Make it look like the single most iconic paused frame from the video — NOT a noisy infographic poster**:
     - Strictly **2 restrained accent colors + crisp white** on deep matte `#0B0E14` blackboard (e.g., 3B1B Gold `#F4D35E` + Calm Blue `#58C4DD` + White `#F4F6FA`; **never** mix 4–5 loud neon colors on a cover).
     - **Full-bleed geometry**: zero nested glass card frames, zero eyebrow pills, zero boxed label badges — let contours/lines bleed organically off the canvas edges, with clean floating KaTeX math symbols directly on the dark ground.
     - Keep text to the giant serif keyword title + at most one floating core equation and a subtle muted 3-keyword line. Always visually inspect both PNGs for zero collisions.
6. **Clean storage boundary**:
   - Keep final publishable MP4, `cover-16x9.{png,html}`, `cover-xhs-3x4.png`, `cover-xhs.html`, clean HTML compositions, generator scripts, design docs (`STORYLINES.md`, `SPEC.md`, `REVIEW.md`), and compact assets (subset fonts, vendored JS/KaTeX, SFX, MIDI, `timeline.json`) separated from build dependencies.
   - Never place `node_modules`, `.venv`, `__pycache__`, `.hyperframes/`, `.review/`, or large uncompressed intermediate WAVs inside cloud-synced notes vaults or Git repositories.

## Default series structure

**Hook → intuition → formal concepts → resolve the opening → narrated recap → next episode**

1. **Resolve the example first.** Let the viewer see and hear the outcome before the review begins. Keep example-specific numbers and results attached to the example.
2. **Connect the concepts in speech.** Reserve a distinct closing beat, usually 15–25 seconds. In two to four conversational sentences, explain how each concept leads to the next. Replay the relevant animation as each idea is spoken. Reuse the same objects and colors. Reveal only the current keyword or equation. Avoid silent lists of definitions beside an unrelated diagram.
3. **Let the next question arise from the last result.** Carry an object from the review into a short demonstration of the next topic. Ask a natural question when useful, give the viewer a beat to think, then name the confirmed next episode in one short spoken line. If no next topic is known, end on the insight or an open question without promising a topic.

For a linear algebra episode, show scaled arrows adding, their endpoints filling the span, redundant arrows fading, and the remaining basis being counted. Then use the same basis to introduce a linear map. Ask “如果知道每个基向量变到了哪里，能不能推断出整个空间会怎样变化？” Move the basis vectors and let the grid follow. Close with “下一期，咱们接着聊矩阵和线性变换。” Adapt the objects, phrasing, and question to each episode.

## Verified 5-Step Workflow

### Step 1: Storylines, Spoken Outline & Mandatory User Review Gate (HARD STOP)
- Write `STORYLINES.md` (3 distinct approaches, recommend and pick 1) and `SPEC.md` turning every visual adjective into exact numbers (hex palette, font sizes ≥ 28 px, safe areas, banned AI-slop defaults).
- Include the chosen hook, its payoff, the full recap narration with matching visual cues, and the transition to the next topic in the outline.
- **MANDATORY USER REVIEW GATE (2026-12-11 user requirement)**: Before running TTS synthesis, composing music, or building/rendering ANY video, **present the full act-by-act spoken outline / draft narration script (口播大纲与核心画面对应)** to the user for review and wait for explicit approval or edits. Never skip straight to voice generation or rendering on a new video or major script revision.

### Step 2: Audio-as-Clock Narration + Verbatim Word-Aligned Subtitles
- Synthesize Chinese narration first:
  - **Primary (Studio Quality, Native Character Timestamps)**: MiniMax Speech (`speech-2.8-hd`) via `~/.config/math-video/tts.env` (`MINIMAX_API_KEY`, `MINIMAX_API_BASE`, `MINIMAX_SPEED`, and locked `MINIMAX_TIMBER_WEIGHTS`: 55% `Chinese (Mandarin)_Male_Announcer` + 45% `male-qn-jingying-jingpin`), passing `subtitle_enable: true`, `subtitle_type: "word"`, and a math + adverb `pronunciation_dict` (`一行`, `各行`, `行乘列`, `行列式`, `行向量`, `数乘`, `长短`, `模长`, `倒数(dao4 shu4)`, `唯一地(de5)`, `完好地(de5)`, `自然地(de5)`, `同样地(de5)`, `精确地(de5)` — **always lock `…地` adverbs to `de5`** so MiniMax never reads `dì`!) so polyphones are pronounced accurately while subtitles remain 100% verbatim.
  - **Fallback (Zero-Key)**: `edge-tts` (`zh-CN-YunxiNeural`, `rate="+8%"`, `pitch="-2Hz"`, `boundary="WordBoundary"`).
- Trim outer silence cleanly with `ffmpeg silenceremove`, normalize narration to `-16 LUFS` / `-1.5 dBTP`, and cross-correlate against each trimmed WAV to account for leading silence trim; emit a single source of truth `assets/voice/timeline.json` containing exact scene boundaries, beat cues, and **verbatim timed subtitle chunks**.
- Auto-generate `index.html` and `compositions/captions.html` from `timeline.json` so timing or script edits propagate automatically.

### Step 3: Original Score & Micro-SFX
- Compose a chapter-aware **84 BPM Hessian-style flowing chamber score** (`mido`) aligned to `timeline.json` scene moods and epiphany pauses using `MuseScore_General.sf3`'s strongest real-sampled acoustic instruments (**Grand Piano arpeggios + Solo Cello + restrained String Ensemble halo + crystalline Celesta discovery sparkles + light analytical Pizzicato**). Avoid muffled dark felt-piano lowpass (`4.4 kHz`) and avoid busy plasticky GM synth tracks.
- Render via `fluidsynth` + MIT-licensed `MuseScore_General.sf3` (`~/Library/Caches/soundfonts/MuseScore_General.sf3`) with built-in hall reverb (`room-size=0.68, damp=0.42, width=0.85, level=0.38`) and light chorus (`0.22`).
- Master with `ffmpeg`: clean acoustic EQ (`highpass=80 Hz, lowpass=13500 Hz`, warm body `+1.4 dB` around `190 Hz`, vocal carve `-3.0 dB` at `2.4 kHz`, `loudnorm=I=-18.5:TP=-2.0:LRA=9`), apply asymmetric speech-synced ducking (`0.32×` under speech / `0.80×` on pauses), and verify `> 85%` energy above `150 Hz` for phone speakers.
- Add sparse, restrained acoustic SFX tuned to the score's key, placed 1 frame after visual peaks.
- Final mix target: `-16` to `-14 LUFS`, True Peak `≤ -1.0 dBFS`.

### Step 4: Deterministic HyperFrames Rendering (Zero Network Fetches)
- Drive every Canvas/3D scene purely from timeline time `t` via a GSAP paused linear proxy (`onUpdate: () => renderAt(state.t)`). Never use `requestAnimationFrame` or `Math.random()`; precompute physics/optimization trajectories once at init.
- Prefer high-DPI 1920×1080 2D Canvas 3D perspective projection + Phong shading + painter's algorithm over spawning multiple WebGL contexts across sub-compositions (avoids headless Chrome context limits and 1 px ANGLE line-width caps).
- Vendor GSAP and KaTeX locally (`output: "html"` in `katex.render` to prevent false `container_overflow` on hidden 1×1 `.katex-mathml`; copy `.woff2`, `.woff`, and `.ttf` KaTeX fonts).
- Subset CJK variable fonts with `pyftsubset` into compact `.woff2` files (`< 2 MB` inline limit) covering every character across HTML and `timeline.json`.
- Keep persistent scene UI clips spanning full scene `data-duration` so elements never blink out 0.1–0.2 s before a cut seam.

### Step 5: Automated Gates + Visual Review + Final MP4 Audit + 16:9 & 3:4 Covers
1. Run `npx hyperframes check --json` — resolve errors, `container_overflow`, and `dead_stretch` (`> 3 s` stillness).
2. Run `npx hyperframes snapshot --review` — visually inspect beats, `±0.2 s` cut seams, and the `360 px` phone sheet; fix all P0/P1 collisions, clipping, orphan wrapping, or spoiler leaks, then re-snapshot changed frames.
3. Render `npx hyperframes render --format mp4 --fps 30`.
4. Audit the actual encoded MP4 with `ffprobe`, `ebur128`, `hyperframes audio`, and an extracted MP4 frame sheet; write `REVIEW.md` and explicitly disclose that audio was measured rather than heard by human ears.
5. Render matching **16:9 (`cover-16x9.png`, `1920 × 1080`) and 3:4 (`cover-xhs-3x4.png`, `1242 × 1656`) full-bleed covers** (2 accent colors + white, zero box/pill clutter, looking like an iconic paused hero frame from the film) and visually verify both PNGs.

6. Watch the closing sequence as a single passage. Check that each spoken concept has its own matching visual, the example ends before the recap, the transition follows from the recap, and the mark appears only with the preview title. Inspect frames immediately before and after that reveal.
