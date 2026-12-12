# Changelog
## 3.1.0 - 2026-12-12
Worked examples for every style: `mgs/examples.py` with a drawable example
scene for each motion style M1-M20 (`motion_scene`) and a concrete edit
decision list plus drawable timeline strip for each editing style E1-E20
(`editing_example`, `editing_timeline`) - shot lengths, transitions, and
where SFX land relative to the cut. Catalog with stills in `docs/examples.md`
(`docs/assets/motion-examples-sheet.png`, `editing-examples-sheet.png`),
renderable galleries in `examples/motion_gallery/` and
`examples/editing_gallery/`, automated tests in CI (`tests/test_examples.py`).
Agents must look at the chosen style's example before building.

## 3.0.0 - 2026-12-12
Turned the numbered picker into code: `mgs/presets.py` with machine-readable
presets for all 40 styles (M1-M20, E1-E20) and drawing helpers for
M1/M2/M5/M6/M19, a style-presets demo project with rendered stills
(`docs/assets/style-presets-sheet.png`), automated preset tests in CI
(`tests/test_presets.py`), and `docs/presets.md`. Expanded the Arabic README
with the style-picker workflow. License unchanged: Apache License 2.0.

## 2.1.0 - 2026-12-12
Completed the 2.1.0 release with design fundamentals distilled from studied
YouTube design/motion-design teaching, a reference-video style-cloning
protocol (measure, style fingerprint, match to numbered library styles,
adapt identity/assets), and a numbered style picker (M1-M20 motion design,
E1-E20 editing) for users who cannot describe the style they want
(`docs/design-and-reference-styles.md`).
Added a library of 20 documented professional video-editing (montage) styles
(`docs/editing-styles.md`, machine-readable `docs/editing-styles.json`), each
with origin, sources, cutting rhythm, signature transitions and when a hard
cut is correct, sound design with frame/ms landing rules, programmatic
recipes and QC checks, plus general transition and sound-effect decision
tables and loudness targets. SKILL.md and AGENTS.md now require choosing one
editing style alongside one motion-graphics style. License unchanged:
Apache License 2.0.

## 2.0.0 - 2026-12-12
Renamed to **MONSTR AI Editor** (formerly Motion Graphics Studio). Added a
library of 20 documented professional motion-graphics styles
(`docs/styles.md`, machine-readable `docs/styles.json`), each with origin,
sources, visual/motion rules, programmatic recipes and QC checks. Rewrote
`SKILL.md` as an expert system: style selection and locking, design and
motion grammar, exact-caption and real-assets rules, mandatory stills/QC
gates, verified delivery and publishing discipline. License unchanged:
Apache License 2.0.

## 1.0.0
First public release: drawing kit, 14 components, 9 transitions, post-fx, synthesized SFX, voice/music mixing with ducking, phrase alignment (estimated or from word timings), SRT/VTT export, word-synced karaoke captions, parallel + resumable renderer, optional robot presenter, 4 example projects, self-test.
