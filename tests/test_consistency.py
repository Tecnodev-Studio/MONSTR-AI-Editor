#!/usr/bin/env python3
# Copyright 2026 Tecnodev Studio. Licensed under the Apache License 2.0 (see LICENSE).
"""Consistency tests: version, counts and docs must agree (no stale numbers)."""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT)
from mgs import presets, examples, __version__
FAILS = []
def ok(name, cond, extra=''):
    print(('PASS ' if cond else 'FAIL ') + name + (f'  {extra}' if extra and not cond else ''))
    if not cond: FAILS.append(name)
py = open(os.path.join(ROOT, 'pyproject.toml')).read()
ok('version pyproject == package', f'version = "{__version__}"' in py)
chg = open(os.path.join(ROOT, 'CHANGELOG.md'), encoding='utf-8').read()
ok('changelog has current version', f'## {__version__}' in chg)
codes = [c for c, _ in presets.list_presets()]
ok('picker M1-M20 + E1-E41', codes == [f'M{i}' for i in range(1, 21)] + [f'E{i}' for i in range(1, 42)])
ok('examples cover picker', examples.list_examples() == codes)
d = json.load(open(os.path.join(ROOT, 'docs', 'editing-styles.json')))
ok('editing json has 41 styles', len(d['styles']) == 41, str(len(d['styles'])))
for doc in ('README.md', 'README.ar.md', 'SKILL.md', 'AGENTS.md', 'docs/examples.md'):
    s = open(os.path.join(ROOT, doc), encoding='utf-8').read()
    ok(f'{doc} picker range current', 'E1-E41' in s and 'E1-E20' not in s and 'E1-E31' not in s)
ok('helper_for every motion style', all(callable(presets.helper_for(f'M{i}')) for i in range(1, 21)))
try:
    presets.helper_for('E9'); ok('helper_for editing raises', False)
except ValueError:
    ok('helper_for editing raises', True)
req = open(os.path.join(ROOT, 'requirements.txt')).read()
ok('scipy not a hard requirement', not re.search(r'^scipy', req, re.M))
ci = open(os.path.join(ROOT, '.github/workflows/ci.yml')).read()
ok('CI actions current majors', 'checkout@v5' in ci and 'setup-python@v6' in ci)
print('\n' + ('ALL CONSISTENCY TESTS PASSED' if not FAILS else f'{len(FAILS)} FAILED: {FAILS}'))
sys.exit(1 if FAILS else 0)
