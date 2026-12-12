# Copyright 2026 Tecnodev Studio. Licensed under the Apache License 2.0 (see LICENSE).
"""Ready-made style presets for MONSTR AI Editor.

Every numbered style from the picker (M1-M20 motion design, E1-E41 editing)
has a machine-readable preset: palette, easing, entrance/hold/exit/stagger
timing, transition family, caption treatment and sound-landing rule. The
most-used motion styles also have drawing helpers so an agent can build a
scene by number instead of inventing the design from scratch:

    from mgs import presets
    p = presets.get("M5")                 # Neo-Brutalism tokens
    presets.neo_brutalist_card(cv, "Title", "Body", t, t0)

Full recipes and sources: docs/styles.md, docs/editing-styles.md,
docs/design-and-reference-styles.md.
"""
from . import kit as K
from . import components as C

# code: (name, bg, ink, accent, easing, entrance_ms, hold_s, exit_ms,
#        stagger_ms, transition, caption, sfx_rule)
_MOTION = {
 "M1": ("Kinetic Typography", (14,10,28), (250,248,255), (255,60,150), "easeOutExpo", 450, 0.6, 250, 75, "cut", "karaoke", "pop on keyword frame"),
 "M2": ("Swiss / International Typographic", (250,250,248), (17,17,17), (214,40,40), "easeInOutCubic", 650, 1.0, 400, 80, "wipe", "phrase", "none or soft tick"),
 "M3": ("Bauhaus", (244,239,230), (17,17,17), (230,57,70), "easeInOutCubic", 350, 0.8, 300, 500, "cut", "phrase", "beat tick"),
 "M4": ("Memphis Design", (255,246,233), (17,17,17), (255,47,150), "backOut", 400, 0.8, 300, 55, "zoom", "phrase", "pop on land"),
 "M5": ("Neo-Brutalism", (255,248,231), (17,17,17), (255,209,26), "easeOutExpo", 320, 0.9, 220, 60, "slide", "phrase", "slam/pop on land"),
 "M6": ("Flat Design / Flat Vector", (240,247,250), (26,42,58), (0,150,199), "backOut", 450, 0.9, 300, 70, "crossfade", "phrase", "soft pop"),
 "M7": ("Isometric Illustration", (235,242,248), (30,45,65), (72,149,239), "easeOutCubic", 500, 1.2, 350, 40, "crossfade", "phrase", "soft tick on build"),
 "M8": ("2.5D Parallax", (24,28,38), (245,242,235), (217,130,75), "easeInOutCubic", 1200, 2.0, 800, 0, "crossfade", "phrase", "ambience, no pops"),
 "M9": ("Liquid Motion", (250,245,255), (40,20,70), (150,80,255), "easeInOutCubic", 800, 0.8, 600, 90, "zoom", "phrase", "liquid whoosh peaks on merge"),
 "M10": ("Morphing", (248,248,250), (25,25,35), (0,180,160), "easeInOutCubic", 900, 0.6, 500, 0, "cut", "phrase", "soft swell through morph"),
 "M11": ("Frame-by-Frame Cel", (250,246,235), (30,28,25), (220,80,60), "stepped-12fps", 300, 0.7, 200, 83, "cut", "phrase", "cartoon pop, sparse"),
 "M12": ("Stop Motion", (246,240,230), (45,38,30), (200,120,60), "stepped-12fps", 300, 0.9, 200, 83, "cut", "phrase", "tactile taps"),
 "M13": ("Cut-Out Collage", (242,236,220), (35,30,25), (200,60,50), "stepped-8-12fps", 350, 0.9, 250, 100, "cut", "phrase", "paper slap on land"),
 "M14": ("Mixed Media", (245,240,235), (25,25,25), (255,90,40), "mixed", 350, 0.7, 250, 70, "cut", "karaoke", "beat-led, media swaps on cuts"),
 "M15": ("Glitch / Datamosh", (5,5,12), (240,255,255), (0,255,220), "burst", 120, 0.6, 100, 40, "glitch", "phrase", "digital zap on burst, flashes <3/s"),
 "M16": ("Retro 80s / Synthwave", (11,0,24), (255,240,250), (255,46,136), "linear", 600, 1.2, 500, 80, "crossfade", "phrase", "synth swell"),
 "M17": ("Y2K", (240,244,255), (35,40,70), (255,110,200), "backOut", 500, 0.9, 350, 70, "zoom", "phrase", "sparkle pop"),
 "M18": ("Analog Film Grain", (38,32,28), (245,238,225), (200,140,90), "24fps", 800, 1.5, 700, 0, "crossfade", "phrase", "room tone, sparse"),
 "M19": ("Data Visualization", (250,250,250), (25,35,50), (0,120,200), "easeOutCubic", 1000, 1.2, 400, 90, "crossfade", "phrase", "tick on highlight"),
 "M20": ("UI / Product Motion", (248,249,252), (25,30,45), (60,110,255), "material-standard", 300, 1.0, 240, 40, "crossfade", "phrase", "soft UI tap"),
}
_EDITING = {
 "E1": ("Classical Continuity", "hard cut", "match on action; 180-degree rule", "dialogue-led, J/L bridges"),
 "E2": ("Soviet Montage", "hard cut / collision", "meaning from shot collision", "rhythmic, accented"),
 "E3": ("French New Wave Jump-Cut", "jump cut", "cut inside continuous action", "natural sound, abrupt"),
 "E4": ("Cinéma Vérité / Observational", "hard cut", "long takes, observe", "available sound only"),
 "E5": ("News Package", "hard cut", "track/SOT/NATs/stand-up, 90s-3min", "NAT sound under track"),
 "E6": ("Trailer Editing", "smash cut / dip", "three acts, stop-downs", "braam/riser ends on reveal"),
 "E7": ("Music-Video Beat Editing", "beat cut", "cuts on downbeats/phrases", "music is the clock"),
 "E8": ("Vlog Jump-Cut", "jump cut", "remove dead air", "pops sparse, voice first"),
 "E9": ("Retention Editing", "hard cut", "hook 5-10s, re-hooks, new information", "whoosh peaks on cut, silence before payoff"),
 "E10": ("Talking-Head Educational", "jump cut + B-roll", "visual change ~4s, punch-in 110-120%", "soft pops, voice first"),
 "E11": ("Podcast Multicam", "hard cut", "cut on speaker/reaction, min shot ~2s", "-16/-14 LUFS"),
 "E12": ("Gaming Montage", "beat cut / speed ramp", "kill frame is the beat frame", "impact on kill frame"),
 "E13": ("Sports Highlight", "hard cut", "full speed first, replay to clarify", "crowd/impact natural"),
 "E14": ("Travel Cinematic", "match / whip", "1-3s shots, max two transition families", "whoosh on whip only"),
 "E15": ("Speed-Ramping", "ramp as transition", "slow into moment, fast out", "pitch/riser follows ramp"),
 "E16": ("Match-Cut-Led", "match cut", "graphic/action/sound-bridge matches", "sound bridge across match"),
 "E17": ("J/L-Cut Dialogue", "split edit", "audio leads/trails by frames-2s", "dialogue continuity first"),
 "E18": ("Split-Screen", "panel slide", "simultaneous spaces/actions", "one audio focus at a time"),
 "E19": ("Reaction / Commentary", "hard cut / PiP", "sync-locked source, credit on screen", "source ducked about -10dB"),
 "E20": ("ASMR / Slow Sensory", "long dissolve 1-2s", "15-60s shots", "no music/SFX, about -20 LUFS"),
}

# Edit-culture styles studied from YouTube EDIT videos (2026-12-12):
# docs/editing-styles.md E21-E31, examples in mgs/examples.py.
_EDITING.update({
 "E21": ('Me & Bro Duo Character Edit', 'glitch slice / mask', 'alternate me:/bro: singles, then us: composite', 'phonk beat hits on label swaps'),
 "E22": ('Anime Velocity / Glow Edit', 'velocity ramp / flash', 'slow build, explosive beat drops, eye close-ups', 'bass hit + whoosh on ramp peaks'),
 "E23": ('Slowed + Reverb Aura Edit', 'flash cut / collage swap', 'looped flex clips, collage inserts, beat flashes', 'slowed phonk, hits on flash frames'),
 "E24": ('Cinematic Character Aura Edit', 'hard cut / lightning flash', 'quote-led, dark scenes, power moments', 'deep braam / thunder under quote'),
 "E25": ('Motivational Quote Anime Edit', 'hard cut on phrase', 'speech phrases drive cuts, glowing quote text', 'music swells under speech, hits on keywords'),
 "E26": ('Funk AMV Duo Edit', 'eye-zoom / beat cut', 'name titles, duo contrast, funk groove cuts', 'Brazilian funk beat is the clock'),
 "E27": ('Historical Painting Funk Edit', 'shake zoom / loop cut', 'framed painting pulses on beat over blurred bg', 'funk loop, kick = zoom pulse'),
 "E28": ('Cinematic AMV Story Edit', 'dissolve / match cut', 'dialogue scenes, colour chapters, slow build', 'score-led, dialogue ducked under music'),
 "E29": ('Long-Form Fight AMV Edit', 'hard cut / impact flash', 'rounds structure, dialogue breaks, final-round card', 'impacts on hits, silence before final blow'),
 "E30": ('Game Loop Funk Edit', 'loop cut / neon flash', 'gameplay loops repeat with escalating effects', 'slowed funk loop drives effect swaps'),
 "E31": ('Manga Panel Dark Edit', 'blur whip / shake cut', 'B&W panels, red-accent eyes, violent shake', 'dark phonk, hits on panel slams'),
})

_EDITING.update({
 "E32": ('Cinematic Football Edit', 'hard cut / slow-mo replay', 'match moments build to goals, crowd peaks', 'anthem track, crowd under music'),
 "E33": ('Car Phonk Edit', 'beat cut / whip', 'rolling shots, detail CUs, phonk groove', 'phonk kick = cut, engine under'),
 "E34": ('Sad Multifandom Edit', 'dissolve / hard cut on lyric', 'many fandoms, one emotion, dialogue fragments', 'sad song, dialogue ducked low'),
 "E35": ('Typography Lyrics Edit', 'kinetic type cut', 'words are the picture, scale/rotation per phrase', 'lyric timing is the clock'),
 "E36": ('Velocity Dance Edit', 'velocity ramp zoom', 'scenes ramp in/out on dance beat, counters', 'dance track, ramps on beats'),
 "E37": ('Sad Anime AMV Edit', 'dissolve / glow fade', 'emotional scenes, subtitle lines, blue grade', 'ballad, lines land on lyric'),
 "E38": ("It's Just A Movie Sad Edit", 'hard cut / dissolve', 'iconic sad scenes chain, tiny subtitles', 'piano/sad song, dialogue fragments'),
 "E39": ('Jumpstyle Phonk Anime Edit', 'flash / shake cut', 'very fast cuts, manga+anime mix, purple grade', 'jumpstyle kicks, hit = flash'),
 "E40": ('Edit Audio Visualizer', 'loop pulse', 'one looping visual, title card, audio is product', 'slowed edit audio, loop seamless'),
 "E41": ('Surreal Cars-in-Space Edit', 'slow dissolve / drift', 'cars floating in space, slow drift, dark', 'slowed ambient/phonk, sparse hits'),
})

def get(code):
    """Return the preset dict for a picker code like 'M5' or 'E9'."""
    code = str(code).strip().upper()
    if code in _MOTION:
        n, bg, ink, acc, ez, ent, hold, ex, stag, tr, cap, sfx = _MOTION[code]
        return dict(code=code, kind="motion", name=n, bg=bg, ink=ink, accent=acc,
                    easing=ez, entrance_ms=ent, hold_s=hold, exit_ms=ex,
                    stagger_ms=stag, transition=tr, caption=cap, sfx_rule=sfx,
                    theme=dict(bg=bg, glow=K.mix(bg, acc, .35), ink=ink, accent=acc,
                               dark_bg=K.mix(bg, (0, 0, 0), .75), dark_glow=K.mix(bg, acc, .2),
                               card=(255, 255, 255)))
    if code in _EDITING:
        n, tr, rhythm, sfx = _EDITING[code]
        return dict(code=code, kind="editing", name=n, transition=tr,
                    rhythm=rhythm, sfx_rule=sfx)
    raise ValueError(f"unknown style code {code!r}; use M1-M20 or E1-E41")

def list_presets():
    """All picker codes with names, in menu order."""
    return [(c, _MOTION[c][0]) for c in sorted(_MOTION, key=lambda c: int(c[1:]))] + \
           [(c, _EDITING[c][0]) for c in sorted(_EDITING, key=lambda c: int(c[1:]))]

def theme_for(code):
    """Project theme dict for a motion preset, e.g. Project(theme=theme_for('M5'))."""
    p = get(code)
    if p["kind"] != "motion":
        raise ValueError(f"{code} is an editing style; pair it with a motion style for a theme")
    return p["theme"]

# ---- drawing helpers for the most-used motion styles -----------------------
def kinetic_title(cv, text, t, t0, cx, cy, size=130, accent_word=-1, rtl=None):
    """M1: words pop in one by one, one accent word, hold for reading."""
    p = get("M1"); words = text.split()
    acc = {accent_word % len(words)} if words else set()
    C.kinetic_text(cv, words, t, t0, cx, cy, size, p["ink"],
                   stagger=p["stagger_ms"] / 1000, accent=acc,
                   accent_color=p["accent"], rtl=rtl)

def swiss_title(cv, text, sub, t, t0, x=96, y=300, rtl=None):
    """M2: flush-left title, hairline rule draws, accent block, no bounce."""
    p = get("M2"); W = cv.shape[1]
    a = K.eio(K.cl((t - t0) / .65))
    K.blit(cv, K.txtf(text, W - 2 * x, 96, p["ink"], rtl), x + (W - 2 * x) / 2, y, a)
    K.line(cv, (x, y + 90), (x + (W - 2 * x) * a, y + 90), p["ink"], 4)
    K.blit(cv, K.rrect(120, 26, 0, p["accent"]), x + 60, y + 140, a)
    if sub:
        K.blit(cv, K.txtf(sub, W - 2 * x, 44, K.mix(p["ink"], p["bg"], .35), rtl),
               x + (W - 2 * x) / 2, y + 230, K.eio(K.cl((t - t0 - .2) / .6)))

def neo_brutalist_card(cv, title, body, t, t0, cx=540, cy=900, w=880, h=420, rtl=None):
    """M5: thick black border, hard offset shadow (blur exactly 0), slam-in."""
    p = get("M5"); sc, al = K.pop(t, t0, p["entrance_ms"] / 1000)
    if al <= 0: return
    dy = int((1 - K.eo3(K.cl((t - t0) / (p["entrance_ms"] / 1000)))) * 32)
    K.blit(cv, K.rrect(w, h, 8, (17, 17, 17)), cx + 10, cy + 10 + dy, al, sc)      # hard shadow
    K.blit(cv, K.rrect(w, h, 8, p["accent"], outline=(17, 17, 17), ow=6), cx, cy + dy, al, sc)
    K.blit(cv, K.txtf(title, w - 120, 76, p["ink"], rtl), cx, cy - h / 4 + dy, al, sc)
    if body:
        K.blit(cv, K.txtf(body, w - 140, 46, p["ink"], rtl), cx, cy + h / 5 + dy, al, sc)

def flat_cards(cv, items, t, t0, cx=540, y0=620, rtl=None):
    """M6: friendly flat cards pop in with slight overshoot, staggered."""
    p = get("M6")
    for i, text in enumerate(items):
        r = K.slide_card(cv, cx, y0 + i * 190, 860, 150, t,
                         t0 + i * p["stagger_ms"] / 1000 * 4, 1 if i % 2 == 0 else -1)
        if r:
            x, al = r
            K.circle(cv, (x - 350, y0 + i * 190), 34, p["accent"])
            K.blit(cv, K.txt(str(i + 1), 44, (255, 255, 255), False), x - 350, y0 + i * 190, al)
            K.blit(cv, K.txtf(text, 620, 50, p["ink"], rtl), x + 40, y0 + i * 190, al)

def data_scene(cv, title, data, t, t0, rtl=None):
    """M19: staged chart build, direct labels, one accent series."""
    p = get("M19"); W = cv.shape[1]
    K.title(cv, [(title, p["ink"])], 72, 280, t, t0, rtl=rtl)
    colors = [p["accent"]] + [K.mix(p["ink"], p["bg"], .65)] * (len(data) - 1)
    C.bar_chart(cv, data, t, t0 + .3, (W / 2, 980, 820, 620), p["ink"],
                K.mix(p["ink"], p["bg"], .88), colors, stagger=.09, rtl=rtl)

HELPERS = {"M1": kinetic_title, "M2": swiss_title, "M5": neo_brutalist_card,
           "M6": flat_cards, "M19": data_scene}

def helper_for(code):
    """Drawing helper for ANY motion style M1-M20: fn(cv, t, t0) draws its
    worked example scene (mgs/examples.py). Specialised helpers above remain
    for M1/M2/M5/M6/M19 when building custom content."""
    code = str(code).strip().upper()
    if get(code)["kind"] != "motion":
        raise ValueError(f"{code} is an editing style; see examples.editing_example()")
    from . import examples
    return lambda cv, t, t0, title=None, body=None: examples.motion_scene(
        cv, code, t, t0, title=title, body=body)
