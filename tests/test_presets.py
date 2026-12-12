#!/usr/bin/env python3
# Copyright 2026 Tecnodev Studio. Licensed under the Apache License 2.0 (see LICENSE).
"""Preset tests: python tests/test_presets.py  (fast, no rendering)."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT)
import numpy as np
from mgs import presets, kit as K

FAILS = []
def ok(name, cond, extra=''):
    print(('PASS ' if cond else 'FAIL ') + name + (f'  {extra}' if extra and not cond else ''))
    if not cond: FAILS.append(name)

codes = [c for c, _ in presets.list_presets()]
ok('40 presets M1-M20 + E1-E20', codes == [f'M{i}' for i in range(1, 21)] + [f'E{i}' for i in range(1, 21)])
for c in codes:
    p = presets.get(c)
    if p['kind'] == 'motion':
        ok(f'{c} tokens sane', 80 <= p['entrance_ms'] <= 1500 and p['hold_s'] >= .5
           and 80 <= p['exit_ms'] <= 900 and K.contrast(p['ink'], p['bg']) >= 3.0,
           str(p))
        ok(f'{c} theme complete', all(k in p['theme'] for k in ('bg', 'ink', 'accent', 'card')))
    else:
        ok(f'{c} editing tokens', bool(p['transition'] and p['rhythm'] and p['sfx_rule']))
try:
    presets.get('X9'); ok('unknown code raises', False)
except ValueError:
    ok('unknown code raises', True)
try:
    presets.theme_for('E9'); ok('editing theme raises', False)
except ValueError:
    ok('editing theme raises', True)

K.set_canvas(1080, 1920)
for code, fn, args in (
    ('M1', presets.kinetic_title, ("Pick a style",)),
    ('M2', presets.swiss_title, ("Swiss", "sub")),
    ('M5', presets.neo_brutalist_card, ("Title", "Body")),
    ('M6', presets.flat_cards, (["one", "two"],)),
    ('M19', presets.data_scene, ("Data", [("A", 3), ("B", 7)])),
):
    cv = K.solid_bg(presets.get(code)['bg']); before = cv.copy()
    try:
        if code == 'M1': fn(cv, args[0], 2.0, 0.0, 540, 800, rtl=False)
        elif code == 'M2': fn(cv, args[0], args[1], 2.0, 0.0, rtl=False)
        elif code == 'M5': fn(cv, args[0], args[1], 2.0, 0.0, rtl=False)
        elif code == 'M6': fn(cv, args[0], 2.0, 0.0, rtl=False)
        else: fn(cv, args[0], args[1], 3.0, 0.0, rtl=False)
        ok(f'{code} helper draws', bool(np.abs(cv.astype(int) - before.astype(int)).sum() > 0))
    except Exception as ex:
        ok(f'{code} helper draws', False, repr(ex))

print('\n' + ('ALL PRESET TESTS PASSED' if not FAILS else f'{len(FAILS)} FAILED: {FAILS}'))
sys.exit(1 if FAILS else 0)
