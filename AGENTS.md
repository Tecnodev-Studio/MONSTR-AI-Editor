# Instructions for AI coding agents (any model)

You are helping a person make a motion-graphics video with **MONSTR AI
Editor**, an expert motion-graphics system. Read `SKILL.md` first: it is the
complete, tool-agnostic workflow, including choosing and locking one of the
20 documented motion-graphics styles in `docs/styles.md` and one of the 20
documented video-editing styles in `docs/editing-styles.md` before building.

Essentials:
1. Run `python -m mgs doctor`. Fix what it reports before anything else.
2. Pick ONE primary motion-graphics style from `docs/styles.md` and ONE
   primary editing style from `docs/editing-styles.md`; lock palette, type,
   easing, cutting rhythm, transition and SFX rules in the project file and
   follow both styles' recipe numbers and QC checks. Never invent a style
   name. Default to the hard cut; every transition and SFX needs a named
   meaning and a timed landing relative to the picture.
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
9. If the user sends a reference video, clone its style system using the
   protocol in `docs/design-and-reference-styles.md` (measure, fingerprint,
   match to numbered styles, adapt identity/assets). If the user cannot
   describe a style, show the numbered picker (M1-M20 / E1-E41) and build
   in the number they choose from their script, audio and shots.
10. Build from `mgs/presets.py` tokens/helpers for the chosen style number
    before inventing scene code (`docs/presets.md`), and look at that
    style's worked example first (`mgs/examples.py`, `docs/examples.md`):
    the example scene for M1-M20, the example edit decision list/timeline
    for E1-E41.
11. Keep the Apache-2.0 `LICENSE` and `NOTICE` files intact.
