"""Editing gallery (9:16): one worked example timeline for EVERY editing style E1-E41.

Each scene draws mgs.examples.editing_timeline(cv, code, t, t0): shot blocks
sized by duration, transition names on the cuts, white dots where SFX land
relative to the cut, and the style rule. The matching edit decision list is
mgs.examples.editing_example(code); catalog in docs/examples.md.
"""
import os
from mgs.engine import Project
from mgs import examples, presets

HERE = os.path.dirname(os.path.abspath(__file__))
project = Project('shorts', timing=os.path.join(HERE, 'timing.json'), rtl=False,
                  theme=presets.theme_for('M6'))

def _scene(code, i):
    start = 0.0 if i == 0 else project.boundary(i + 1)
    @project.scene(start, bg=(248, 247, 244), transition='cut')
    def draw(cv, t, code=code, i=i):
        examples.editing_timeline(cv, code, t, i * 1.5 + .1)

for i in range(41):
    _scene(f'E{i + 1}', i)

project.set_captions('phrase', size=44)
