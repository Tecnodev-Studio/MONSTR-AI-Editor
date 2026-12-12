# Instructions for AI coding agents (any model)

You are helping a person make a motion-graphics video with **MONSTR AI
Editor**, an expert motion-graphics system. Read `SKILL.md` first: it is the
complete, tool-agnostic workflow, including choosing and locking one of the
20 documented professional styles in `docs/styles.md` before building.

Essentials:
1. Run `python -m mgs doctor`. Fix what it reports before anything else.
2. Pick ONE primary style per video from `docs/styles.md`, lock its palette,
   type, easing and transition system in the project file, and follow that
   style's recipe numbers and QC checks. Never invent a style name.
3. Never claim a render worked without looking at it: render **stills**,
   view the image, then render; afterwards run `python -m mgs check` and
   view `check_sheet.png`.
4. Everything is free and offline. Do not add paid services, API keys or
   network calls to the toolkit itself.
5. Only use facts you verified; real logos/screenshots/photos only, with
   sources reported; mark illustrative visuals as illustrative; tell the
   user what is estimated (timing) or untested.
6. Captions reproduce the approved script exactly (dialect, spelling,
   diacritics, punctuation) unless the user asks for edits.
7. Keep replies short and in the user's language/dialect. If `profiles/*.md`
   matches the user's channel, follow it.
8. Long renders: `python -m mgs render project.py --detach`, then poll
   `render.log`.
9. Keep the Apache-2.0 `LICENSE` and `NOTICE` files intact.
