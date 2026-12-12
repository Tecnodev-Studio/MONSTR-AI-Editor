# Design fundamentals, reference-style cloning, and the numbered style picker

This document teaches an AI agent three things:

1. **How professional video design works** (fundamentals distilled from
   design/motion-design teaching, sources at the end).
2. **How to analyse a reference video the user likes and apply its design
   style** to the user's own script, voice-over and shots — cloning the
   *style system*, never copying protected assets, text, music or footage.
3. **How to offer the numbered style picker** when the user cannot describe
   the design they want: they reply with a number, send script + audio +
   shots, and the agent builds in that style.

---

## 1. Design fundamentals every agent must apply

Design is communication, not decoration: every element either delivers the
message faster or it is removed. Before animating anything, the still frame
must already work as a poster (**pause test**: freeze the most dynamic
moment; spacing, contrast and alignment must be perfect without motion).

- **Visual hierarchy.** Decide what the eye sees first, second, third.
  Control it with size, weight, contrast, colour isolation and placement.
  Two-second test: show the frame for two seconds and ask what was noticed;
  if it is not the hero element, change size/contrast/position. When
  everything is emphasised, nothing is.
- **Composition.** Place subjects deliberately (rule-of-thirds power points,
  leading lines, negative space). Balance visual weight: a large dark shape
  can be balanced by a small saturated one. Keep key content inside the
  platform safe area.
- **Grid, alignment, repetition.** Invisible columns/baselines; every edge
  aligns to something. Repetition of shapes, colours, type sizes and motion
  patterns creates rhythm and brand recognition; vary one element at a time
  for emphasis.
- **Colour.** Limit the palette (60-30-10: dominant / secondary / accent).
  The accent has a job: operative word, data highlight, CTA. Contrast for
  text at least 4.5:1. Colour carries meaning (urgency, trust, calm) and
  must support the story, not fight it.
- **Typography.** One or two typefaces maximum. Hierarchy by size/weight,
  not by adding fonts. Short lines, tight leading for display, generous
  line-height for body. Verify the font contains every glyph the script
  needs (e.g. Arabic-script گ) before designing around it. Captions
  reproduce the approved script exactly.
- **Shape language.** Corner radius, border weight and shadow type
  (soft / hard offset / none) are style decisions; keep them identical
  across every scene. Shape layers + trim paths draw lines, icons and
  reveals cleanly.
- **Motion grammar.** Timing is hierarchy in the fourth dimension: what
  moves first is read first. Easing gives weight and character — control
  curves (graph editor), never linear by default. Anticipation prepares,
  follow-through settles, overlapping action keeps scenes alive. Core
  checks: timing, weight, rhythm, intention. A move that drags feels lazy;
  a rushed reveal is never seen.
- **Believability when compositing.** Graphics over footage must match
  scale, perspective, light direction, shadow geometry, colour temperature
  and sharpness/noise. Depth comes from masking/occlusion and tracking,
  not from fake drop shadows.
- **Taste is trained by dissection.** Study work that stops the scroll:
  typography, pacing, music, transitions, frame design, motion. Rebuild it
  with one element changed (the "3% rule") until the system is understood.
  This is exactly the reference-cloning protocol below.

## 2. Reference-style cloning protocol

When the user sends a reference video (file or link) and says "design mine
like this", do **not** start building. Analyse first, report the style
fingerprint, then apply it.

### 2.1 Ingest and measure (free tools only)
- Get the file locally (user upload, or a downloader the user has rights to
  use). Record duration, resolution, fps, aspect.
- Extract frames: scene-change frames plus 1 fps contact sheet
  (`ffmpeg -i ref.mp4 -vf "select='gt(scene,0.35)',scale=360:-1,tile=6x6" -frames:v 1 sheet.png`
  and a 1 fps sheet). **Look at the sheets.**
- Audio: loudness (`ffmpeg -i ref.mp4 -af loudnorm=print_format=json -f null -`),
  silence map (`silencedetect`), waveform; note music/SFX/voice balance.
  You cannot hear it — measure it and say what is estimated.
- Transcript if speech exists (any free recogniser); note caption style,
  position, chunking and highlight behaviour from frames.

### 2.2 Write the style fingerprint
Fill every field from evidence; mark confidence (measured / estimated /
unknown). Never invent a value you could not observe.

```yaml
reference: {title, url_or_file, duration_s, aspect, fps}
format: {platform_guess, safe_areas, hook_first_3s}
palette: {background, surface, text, accent, accent_job, grade}
typography: {display_font_character, weights, sizes_ratio, case, alignment, caption_style}
layout: {grid, margins, hero_position, card_style, corner_radius, border, shadow}
shape_language: {shapes, icons, imagery_type, texture_grain}
motion: {entrance_types, entrance_ms, easing_character, stagger_ms, hold_s, exit_ms, idle_motion}
editing: {asl_s, cut_points, transition_family, transition_ms, pattern_interrupts}
sound: {music_role, sfx_types, sfx_landing, silence_use, loudness_lufs}
closest_library_styles: {motion: "M# name", editing: "E# name", confidence}
do_not_copy: [exact text, logos, music, footage, character designs]
```

### 2.3 Map to the library, then adapt
1. Match the fingerprint to the closest numbered styles in
   `docs/styles.md` (motion, M1-M20) and `docs/editing-styles.md`
   (editing, E1-E20). The library recipe supplies the numbers the
   reference alone cannot prove (exact easing, durations, QC).
2. Lock the adapted system in the project file: palette, type scale, shape
   language, easing/duration tokens, transition family, caption style,
   SFX landing rules — using the **user's** brand/content, not the
   reference's assets. Change at least the identity layer (palette/type/
   imagery) unless the user owns the reference style.
3. Build scene templates from the fingerprint (hook, title, card list,
   data, verdict, CTA) so every scene inherits the system.
4. Render stills and compare side-by-side with reference frames: hierarchy,
   margins, type ratio, accent job, caption position. Fix differences that
   are accidental; keep differences that are the user's identity.
5. Preview, render, run `check`, and deliver with a short report: what was
   cloned (system), what was changed (identity/assets), what was estimated.

**Rights rule:** style systems (layout, rhythm, palette logic, motion
grammar) can be learned and applied; specific creative assets (footage,
music, logos, illustrations, exact script) cannot be copied. If the user
does not own the reference, recreate the system with their own/licensed
assets and labelled placeholders where a real asset is missing.

## 3. The numbered style picker (when the user cannot describe a style)

If the user does not know how to describe the design they want, **show this
menu and ask for a number**. They may pick one motion style (M), one
editing style (E), or both — e.g. "M5", "E9", or "M5 + E9". Then they send
the script, the voice-over audio and any shots/images, and the agent builds
the video in exactly that style, following the numbered recipe in
`docs/styles.md` / `docs/editing-styles.md`. If they send only a number with
no letter, treat it as a motion-design style (M) and confirm in one line.

### Motion-graphics design styles (M1-M20) — `docs/styles.md`
| # | Style | Pick it for |
|---|---|---|
| M1 | Kinetic Typography | claims, lyrics, manifestos, silent-first social |
| M2 | Swiss / International Typographic | institutions, finance, editorial, serious data |
| M3 | Bauhaus | arts, festivals, architecture, identity |
| M4 | Memphis Design | youth, music, playful brands |
| M5 | Neo-Brutalism | startups, creator tools, loud portfolios |
| M6 | Flat Design / Flat Vector | SaaS explainers, onboarding, education |
| M7 | Isometric Illustration | systems, platforms, logistics, cities |
| M8 | 2.5D Parallax | photo film, documentary, hero product |
| M9 | Liquid Motion | logos, transitions, beauty, drinks |
| M10 | Morphing | logo reveals, icon systems, concept change |
| M11 | Frame-by-Frame Cel | character, mascot, music, nostalgia |
| M12 | Stop Motion | tactile product, food, crafts, whimsy |
| M13 | Cut-Out Collage | editorial, history, satire, kids |
| M14 | Mixed Media | music videos, fashion, youth brands |
| M15 | Glitch / Datamosh | gaming, cyber, electronic music |
| M16 | Retro 80s / Synthwave | music, gaming, nightlife, retro products |
| M17 | Y2K | beauty, fashion, pop, Gen-Z commerce |
| M18 | Analog Film Grain | nostalgia, documentary, fashion film |
| M19 | Data Visualization | reports, growth stories, comparisons |
| M20 | UI / Product Motion | apps, SaaS promos, tutorials, launches |

### Video-editing styles (E1-E20) — `docs/editing-styles.md`
| # | Style | Pick it for |
|---|---|---|
| E1 | Classical Continuity | invisible storytelling, film scenes |
| E2 | Soviet Montage | meaning from colliding shots |
| E3 | French New Wave Jump-Cut | freedom, energy, auteur vlogs |
| E4 | Cinéma Vérité / Observational | honest documentary |
| E5 | News Package | broadcast reports |
| E6 | Trailer Editing | hype, launches, coming-soon |
| E7 | Music-Video Beat Editing | cuts locked to the beat |
| E8 | Vlog Jump-Cut | fast personal vlogs |
| E9 | Retention Editing | high-retention YouTube |
| E10 | Talking-Head Educational | lessons, explainers to camera |
| E11 | Podcast Multicam | interviews, podcasts |
| E12 | Gaming Montage | fragmovies, velocity edits |
| E13 | Sports Highlight | matches, goals, replays |
| E14 | Travel Cinematic | travel films, city reels |
| E15 | Speed-Ramping | commercials, action, sports |
| E16 | Match-Cut-Led | clever visual links |
| E17 | J/L-Cut Dialogue | smooth conversations |
| E18 | Split-Screen | simultaneous actions/spaces |
| E19 | Reaction / Commentary | reactions with source video |
| E20 | ASMR / Slow Sensory | calm, tactile, slow content |

### Picker workflow for the agent
1. User cannot describe a style -> show the menu (short form is fine:
   numbers + names + one-line use), ask: "Which number?"
2. User replies with a number (and optionally an E number) -> confirm the
   style name in one line, then ask for / accept: script, voice-over audio,
   shots/images, platform/size. Ask at most one blocking question.
3. Lock that style's system from its recipe (palette logic, type, easing,
   transitions, SFX landing, QC) before building scenes.
4. Build, stills, preview, render, verify, deliver — same gates as
   `SKILL.md`. State the style number/name in the delivery note so the
   user can reuse it ("same as M5 + E9").

## Sources studied for this document (YouTube teaching, read 2026-12-12)
Lessons above are distilled in our own words from these videos' transcripts
and descriptions; no transcript text is reproduced.

- Somrat Dutta — "How to Get Really, Really Damn Good At Motion Design Fast
  (2027 Roadmap)": design fundamentals before tools (composition, shape,
  colour, art direction), timing/weight/rhythm/intention, taste by
  dissection and the 3% rule. https://www.youtube.com/watch?v=LIDQI-cAx3A
- Web D School — "Master Motion Graphics: Kinetic Typography, Tracking &
  Compositing Workflow": reading order, cognitive load, pause test, six
  believability checks. https://www.youtube.com/watch?v=Pkg53zu7xFM
- Envato / Laura Keung — "Graphic Design Basics | FREE COURSE": balance,
  contrast, repetition, rhythm, hierarchy, colour theory, typography.
  https://www.youtube.com/watch?v=GQS7wPujL2k
- After Effects Basics — "Motion Graphics for BEGINNERS": shape layers,
  trim paths, easy ease, motion blur in a first intro animation.
  https://www.youtube.com/watch?v=5tQ0hf2SCeo
- Arttutor — "After effects tutorial: motion graphics basics for
  beginners" (flat-design vector-to-shape-layer workflow; description
  studied, transcript unavailable). https://www.youtube.com/watch?v=PYOTxvw5HKY
- Ag Motion Designs — "Creative Motion Graphics Tutorial in After Effects"
  (kinetic typography, logo reveals, transitions, loops; description
  studied, transcript unavailable). https://www.youtube.com/watch?v=pldJPbHAWfQ
