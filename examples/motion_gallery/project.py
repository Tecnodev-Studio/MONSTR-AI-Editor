"""Motion gallery (9:16): one worked example scene for EVERY motion style M1-M20.

Each scene is drawn by mgs.examples.motion_scene(cv, code, t, t0). An agent
building by number looks at the chosen style's scene here (and docs/examples.md)
before building, so it copies a real example instead of guessing the look.
"""
import os
from mgs.engine import Project
from mgs import examples, presets

HERE = os.path.dirname(os.path.abspath(__file__))
project = Project('shorts', timing=os.path.join(HERE, 'timing.json'), rtl=False,
                  theme=presets.theme_for('M6'))

def _scene(code, i):
    start = 0.0 if i == 0 else project.boundary(i + 1)
    @project.scene(start, bg=presets.get(code)['bg'],
                   transition=presets.get(code)['transition'])
    def draw(cv, t, code=code, i=i):
        examples.motion_scene(cv, code, t, i * 1.5 + .1)

for i in range(20):
    _scene(f'M{i + 1}', i)

project.set_captions('phrase', size=44)
