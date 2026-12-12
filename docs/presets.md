# Ready-made style presets (build by number)

Since 3.0.0 the numbered picker is backed by code, not only documentation.
`mgs/presets.py` contains a machine-readable preset for **every** style
(M1-M20 motion design, E1-E41 editing): palette, easing, entrance/hold/
exit/stagger timing, transition family, caption treatment and the
sound-landing rule. The most-used motion styles also have drawing helpers.

![Style presets demo stills](assets/style-presets-sheet.png)

## Use a preset
```python
from mgs.engine import Project
from mgs import presets

p = presets.get('M5')                    # Neo-Brutalism tokens
project = Project('shorts', timing='timing.json', theme=presets.theme_for('M5'))

@project.scene(0.0, bg=p['bg'], transition=p['transition'])
def hook(cv, t):
    presets.neo_brutalist_card(cv, "Title", "Body", t, project.P(1))
```
Editing presets carry the cutting rules an agent must follow:
```python
e = presets.get('E9')   # Retention: transition, rhythm, sfx_rule
```

## Drawing helpers available now
| Code | Helper | Draws |
|---|---|---|
| M1 | `presets.kinetic_title(cv, text, t, t0, cx, cy)` | words pop in, one accent word |
| M2 | `presets.swiss_title(cv, text, sub, t, t0)` | title, hairline rule, accent block |
| M5 | `presets.neo_brutalist_card(cv, title, body, t, t0)` | thick border, hard offset shadow |
| M6 | `presets.flat_cards(cv, items, t, t0)` | numbered flat cards, staggered |
| M19 | `presets.data_scene(cv, title, data, t, t0)` | staged bar chart, direct labels |

Demo project: `examples/style_presets_demo/` (one scene per helper).
Worked examples for ALL 61 styles: `docs/examples.md` (`mgs/examples.py`).
Tests: `python tests/test_presets.py`. `presets.helper_for(code)` returns a drawing helper for every motion style M1-M20.

## Honest scope
Presets lock the style system and remove guesswork; they do not replace
judgement. Styles without a drawing helper yet still have full tokens and
recipes (`docs/styles.md`, `docs/editing-styles.md`) and are built from the
components in `docs/components.md`.
