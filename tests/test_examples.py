#!/usr/bin/env python3
# Copyright 2026 Tecnodev Studio. Licensed under the Apache License 2.0 (see LICENSE).
"""Example tests: python tests/test_examples.py  (fast, no rendering).

Every style must have a worked example an agent can look at: M1-M20 drawable
scenes, E1-E41 concrete edit decision lists + drawable timeline strips.
"""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT)
import numpy as np
from mgs import examples, kit as K

FAILS = []
def ok(name, cond, extra=''):
    print(('PASS ' if cond else 'FAIL ') + name + (f'  {extra}' if extra and not cond else ''))
    if not cond: FAILS.append(name)

codes = examples.list_examples()
ok('61 examples M1-M20 + E1-E41',
   codes == [f'M{i}' for i in range(1, 21)] + [f'E{i}' for i in range(1, 42)])
K.set_canvas(1080, 1920)
for code in codes:
    ex = examples.example_for(code)
    if ex['kind'] == 'motion':
        ok(f'{code} example described', bool(ex['title'] and ex['body'] and ex['notice']))
        cv = K.solid_bg(ex['preset']['bg']); before = cv.copy()
        try:
            examples.motion_scene(cv, code, 2.2, 0.0)
            ok(f'{code} example scene draws',
               bool(np.abs(cv.astype(int) - before.astype(int)).sum() > 0))
        except Exception as exx:
            ok(f'{code} example scene draws', False, repr(exx))
    else:
        shots = ex['shots']
        ok(f'{code} EDL complete', bool(ex['scenario'] and ex['rule'] and len(shots) >= 4))
        ok(f'{code} EDL contiguous', all(
            shots[i]['end_s'] == shots[i + 1]['start_s'] for i in range(len(shots) - 1))
            and abs(ex['total_s'] - sum(s['duration_s'] for s in shots)) < 1e-6)
        ok(f'{code} shots sane', all(
            s['duration_s'] > 0 and s['label'] and s['transition_in'] and s['note']
            and -3.0 <= s['sfx_offset_s'] <= 0 for s in shots))
        cv = K.solid_bg((248, 247, 244)); before = cv.copy()
        try:
            examples.editing_timeline(cv, code, 2.2, 0.0)
            ok(f'{code} timeline draws',
               bool(np.abs(cv.astype(int) - before.astype(int)).sum() > 0))
        except Exception as exx:
            ok(f'{code} timeline draws', False, repr(exx))
for bad, fn in (('E9', lambda: examples.motion_scene(K.solid_bg((0, 0, 0)), 'E9', 1, 0)),
                ('M5', lambda: examples.editing_example('M5'))):
    try:
        fn(); ok(f'wrong-kind {bad} raises', False)
    except ValueError:
        ok(f'wrong-kind {bad} raises', True)
doc = open(os.path.join(ROOT, 'docs', 'examples.md'), encoding='utf-8').read()
ok('docs/examples.md covers all 61', all(c in doc for c in codes))
for g in ('motion_gallery', 'editing_gallery'):
    ok(f'gallery {g} exists', os.path.exists(os.path.join(ROOT, 'examples', g, 'project.py'))
       and os.path.exists(os.path.join(ROOT, 'examples', g, 'timing.json')))

print('\n' + ('ALL EXAMPLE TESTS PASSED' if not FAILS else f'{len(FAILS)} FAILED: {FAILS}'))
sys.exit(1 if FAILS else 0)
