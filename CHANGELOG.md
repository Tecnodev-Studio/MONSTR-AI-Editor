# Changelog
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
