"""Style presets demo (9:16): one scene per ready-made preset helper.

Shows the numbered picker in code: M1 kinetic, M2 Swiss, M5 neo-brutalism,
M6 flat cards, M19 data. Pick a number, send script + audio + shots, build.
"""
import os
from mgs.engine import Project
from mgs import presets

HERE = os.path.dirname(os.path.abspath(__file__))
project = Project('shorts', timing=os.path.join(HERE, 'timing.json'), rtl=False,
                  theme=presets.theme_for('M5'))
P = project.P; W, H = project.W, project.H

@project.scene(0.0, bg=presets.get('M1')['bg'], transition='cut')
def m1(cv, t):
    presets.kinetic_title(cv, "Pick a style by number", t, .2, W / 2, H * .40, 140, rtl=False)

@project.scene(project.boundary(2), bg=presets.get('M2')['bg'], transition='wipe')
def m2(cv, t):
    presets.swiss_title(cv, "M2 Swiss", "Grid, hierarchy, one accent.", t, P(2), y=int(H * .30), rtl=False)

@project.scene(project.boundary(3), bg=presets.get('M5')['bg'], transition='slide')
def m5(cv, t):
    presets.neo_brutalist_card(cv, "M5 Neo-Brutalism", "Thick borders. Hard shadows. Slam in.",
                               t, P(3), cy=int(H * .45), rtl=False)

@project.scene(project.boundary(4), bg=presets.get('M6')['bg'], transition='crossfade')
def m6(cv, t):
    presets.flat_cards(cv, ["Send the script", "Send the voice-over", "Send the shots"],
                       t, P(4), y0=int(H * .34), rtl=False)

@project.scene(project.boundary(5), bg=presets.get('M19')['bg'], transition='crossfade')
def m19(cv, t):
    presets.data_scene(cv, "M19 Data", [("Styles", 40), ("Presets", 40), ("Guessing", 5)],
                       t, P(5), rtl=False)

project.set_captions('phrase', size=48)
for t0, n, g in ((P(1), 'pop', .3), (P(3), 'impact', .35), (P(4), 'pop', .25), (P(5), 'tick', .3)):
    project.sfx(t0, n, g)
