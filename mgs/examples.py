# Copyright 2026 Tecnodev Studio. Licensed under the Apache License 2.0 (see LICENSE).
"""Worked examples for every numbered style (M1-M20 motion, E1-E41 editing).

An agent building by number should LOOK at the example for the chosen code
before building: motion examples are drawable scenes (`motion_scene`), editing
examples are concrete edit decision lists (`editing_example`) plus a drawable
timeline strip (`editing_timeline`) showing shot lengths, where transitions
sit, and where sound effects land relative to the cut.

    from mgs import examples
    examples.motion_scene(cv, 'M16', t, t0)          # synthwave scene
    edl = examples.editing_example('E9')             # retention EDL dict
    examples.editing_timeline(cv, 'E9', t, t0)       # timeline strip

Catalog with stills: docs/examples.md. Galleries: examples/motion_gallery/,
examples/editing_gallery/.
"""
import math
from . import kit as K
from . import presets

# ---------------------------------------------------------------- motion ----
# code: (example title, example body, what to notice / copy)
MOTION_EXAMPLES = {
 "M1": ("WORDS THAT HIT", "One accent word", "Words pop one by one on the voice; only the keyword is coloured."),
 "M2": ("Swiss Grid", "Hierarchy, hairlines, one accent.", "Flush-left, no bounce, the rule draws under the title."),
 "M3": ("Bauhaus", "Circle. Triangle. Bar.", "Primary shapes on a strict grid; motion is mechanical, on the beat."),
 "M4": ("Memphis!", "Squiggles and confetti shapes", "Playful geometry, back-out pops, nothing aligned too seriously."),
 "M5": ("NEO-BRUTALISM", "Thick borders. Hard shadows.", "Blur is exactly zero; the card slams in and stops dead."),
 "M6": ("Flat Design", "Friendly cards, soft pops", "Flat colour, rounded cards, numbered steps build in stagger."),
 "M7": ("Isometric", "A tiny world builds up", "30-degree cubes stack with soft ticks; no perspective distortion."),
 "M8": ("2.5D Parallax", "Layers drift at different speeds", "Depth from layer speed, not camera moves; slow ease in/out."),
 "M9": ("Liquid Motion", "Blobs merge and split", "Organic easing; the whoosh peaks exactly on the merge."),
 "M10": ("Morphing", "One shape becomes another", "Continuous transformation, no cut; sound swells through the morph."),
 "M11": ("Cel Animation", "Drawn on twos, boil and all", "Stepped 12fps timing; outlines wobble like hand-drawn frames."),
 "M12": ("Stop Motion", "Real objects, frame by frame", "Stepped movement with tiny imperfections; tactile taps."),
 "M13": ("Cut-Out Collage", "Paper pieces slap down", "Torn edges, slight rotations, stepped 8-12fps landings."),
 "M14": ("Mixed Media", "Photo + marker + tape", "Media types collide on the cut; karaoke captions, beat-led."),
 "M15": ("GLITCH", "Signal breaks, then recovers", "RGB split bursts under 3 flashes/sec; zap lands on the burst."),
 "M16": ("SYNTHWAVE", "Chrome sun, neon grid", "Retro 80s: gradient sun, perspective grid, synth swell."),
 "M17": ("Y2K Bubble", "Chrome, sparkles, jelly type", "Glossy bubble shapes and sparkle pops, back-out easing."),
 "M18": ("Analog Film", "Grain, gate weave, warm fade", "24fps feel, slow dissolves, room tone instead of pops."),
 "M19": ("Data Story", "The chart builds the argument", "Staged bars, direct labels, one accent series only."),
 "M20": ("Product UI", "The interface is the scene", "Material timing 300/240ms, soft taps, real UI states."),
}

def _title(cv, text, sub, p, t, t0, y=430, size=92):
    a = K.eo3(K.cl((t - t0) / (p["entrance_ms"] / 1000)))
    W = cv.shape[1]
    K.blit(cv, K.txtf(text, W - 160, size, p["ink"], False), W / 2, y + (1 - a) * 40, a)
    if sub:
        K.blit(cv, K.txtf(sub, W - 200, 44, K.mix(p["ink"], p["bg"], .3), False),
               W / 2, y + 105, K.eo3(K.cl((t - t0 - .25) / .5)))

def motion_scene(cv, code, t, t0, title=None, body=None):
    """Draw the worked example scene for a motion style M1-M20."""
    code = str(code).strip().upper()
    p = presets.get(code)
    if p["kind"] != "motion":
        raise ValueError(f"{code} is an editing style; use editing_timeline()")
    ex_title, ex_body, _ = MOTION_EXAMPLES[code]
    title = title or ex_title; body = body or ex_body
    W, H = cv.shape[1], cv.shape[0]; cx = W / 2
    a = K.eo3(K.cl((t - t0) / (p["entrance_ms"] / 1000)))
    acc, ink, bg = p["accent"], p["ink"], p["bg"]
    if code == "M1":
        presets.kinetic_title(cv, title, t, t0, cx, H * .42, 150, rtl=False)
        _title(cv, "", body, p, t, t0 + .6, y=int(H * .58))
    elif code == "M2":
        presets.swiss_title(cv, title, body, t, t0, y=int(H * .30), rtl=False)
        K.circle(cv, (W - 220, int(H * .62)), int(90 * a), acc)
    elif code == "M3":
        y = int(H * .52)
        K.circle(cv, (cx - 260, y), int(120 * a), (230, 57, 70))
        K.poly(cv, [(cx, y - 140 * a), (cx - 130 * a, y + 110), (cx + 130 * a, y + 110)], (29, 53, 87))
        K.blit(cv, K.rrect(int(240 * a) or 1, 60, 0, (244, 183, 49)), cx + 270, y + 60, a)
        _title(cv, title, body, p, t, t0, y=int(H * .28))
    elif code == "M4":
        cols = [(255, 47, 150), (0, 191, 255), (255, 209, 26), (80, 220, 140)]
        for i in range(14):
            x = 110 + (i * 173) % (W - 220); y = int(H * .52) + ((i * 211) % 520) - 200
            s = a * (26 + (i % 3) * 14)
            if i % 3 == 0: K.circle(cv, (x, y), int(s), cols[i % 4])
            elif i % 3 == 1: K.poly(cv, [(x, y - s), (x - s, y + s), (x + s, y + s)], cols[i % 4])
            else:
                for j in range(4):
                    K.line(cv, (x - 40 + j * 26, y + (18 if j % 2 else -18)),
                           (x - 14 + j * 26, y + (-18 if j % 2 else 18)), cols[i % 4], 9)
        _title(cv, title, body, p, t, t0, y=int(H * .30))
    elif code == "M5":
        presets.neo_brutalist_card(cv, title, body, t, t0, cy=int(H * .45), rtl=False)
    elif code == "M6":
        _title(cv, title, "", p, t, t0, y=int(H * .24))
        presets.flat_cards(cv, ["Send the script", "Send the voice-over", "Send the shots"],
                           t, t0 + .2, y0=int(H * .40), rtl=False)
    elif code == "M7":
        def cube(x, y, s, c1, c2, c3):
            K.poly(cv, [(x, y - s), (x + s * .87, y - s / 2), (x, y), (x - s * .87, y - s / 2)], c1)
            K.poly(cv, [(x - s * .87, y - s / 2), (x, y), (x, y + s), (x - s * .87, y + s / 2)], c2)
            K.poly(cv, [(x + s * .87, y - s / 2), (x, y), (x, y + s), (x + s * .87, y + s / 2)], c3)
        for i, (dx, dy) in enumerate([(0, 0), (-190, 110), (190, 110), (0, -190)]):
            s = 150 * K.eo3(K.cl((t - t0 - i * .18) / .5))
            if s > 4:
                cube(cx + dx, int(H * .55) + dy, s, K.mix(acc, (255, 255, 255), .45),
                     K.mix(acc, (0, 0, 0), .15), acc)
        _title(cv, title, body, p, t, t0, y=int(H * .26))
    elif code == "M8":
        for i, (yy, rr, sp) in enumerate([(.78, 520, 14), (.86, 640, 30), (.95, 780, 55)]):
            off = math.sin((t - t0) * .35 + i) * sp
            K.circle(cv, (cx - 420 + off, int(H * yy)), rr, K.mix(bg, acc, .18 + i * .16))
            K.circle(cv, (cx + 460 + off * 1.4, int(H * yy) + 60), int(rr * .8),
                     K.mix(bg, acc, .12 + i * .14))
        K.circle(cv, (cx, int(H * .40)), int(110 * a), acc)
        _title(cv, title, body, p, t, t0, y=int(H * .24))
    elif code == "M9":
        m = K.eio(K.cl((t - t0) / 1.1))
        for dx, r, c in [(-260 * (1 - m), 190, acc), (260 * (1 - m), 150, (255, 110, 200)),
                         (0, 120 + 130 * m, K.mix(acc, (255, 110, 200), .5))]:
            K.circle(cv, (cx + dx, int(H * .55) + math.sin((t - t0) * 2 + dx) * 18),
                     int(r * a), c)
        _title(cv, title, body, p, t, t0, y=int(H * .28))
    elif code == "M10":
        m = K.eio(K.cl((t - t0) / 1.2)); pts = []
        for i in range(48):
            th = i / 48 * 2 * math.pi
            r_circ = 230
            r_sq = 230 / max(abs(math.cos(th)), abs(math.sin(th))) * .82
            r = (r_circ * (1 - m) + r_sq * m) * a
            pts.append((cx + r * math.cos(th), int(H * .55) + r * math.sin(th)))
        K.poly(cv, pts, acc)
        _title(cv, title, body, p, t, t0, y=int(H * .28))
    elif code in ("M11", "M12", "M13"):
        step = math.floor(max(t - t0, 0) * (12 if code != "M13" else 10)) / (12 if code != "M13" else 10)
        bounce = abs(math.sin(step * 3.2)) * 260
        if code == "M11":
            K.circle(cv, (cx, int(H * .68) - bounce), 130, acc, 10)
            K.circle(cv, (cx - 45, int(H * .68) - bounce - 30), 16, ink)
            K.circle(cv, (cx + 45, int(H * .68) - bounce - 30), 16, ink)
            K.line(cv, (140, int(H * .76)), (W - 140, int(H * .76)), ink, 8)
        elif code == "M12":
            jx = ((int(step * 12) * 37) % 17) - 8
            K.blit(cv, K.rrect(420, 300, 18, acc), cx + jx, int(H * .60) - bounce * .4, a)
            K.circle(cv, (cx + jx, int(H * .60) - bounce * .4 - 230), 95, (244, 183, 49))
            K.line(cv, (140, int(H * .78)), (W - 140, int(H * .78)), ink, 8)
        else:
            for i, (dx, dy, rot, c) in enumerate([(-240, 0, -4, acc), (0, -120, 3, (244, 183, 49)),
                                                  (250, 30, 6, (29, 53, 87))]):
                yy = int(H * .58) + dy - (bounce if i == 1 else 0)
                K.poly(cv, [(cx + dx - 170, yy - 110 + rot * 4), (cx + dx + 180, yy - 90 - rot * 3),
                            (cx + dx + 160, yy + 120 + rot * 2), (cx + dx - 180, yy + 100 - rot * 4)], c)
        _title(cv, title, body, p, t, t0, y=int(H * .28))
    elif code == "M14":
        K.blit(cv, K.rrect(620, 760, 6, (255, 255, 255), outline=ink, ow=5),
               cx - 90, int(H * .56), a)
        K.blit(cv, K.rrect(540, 560, 4, K.mix(acc, bg, .55)), cx - 90, int(H * .52), a)
        K.blit(cv, K.rrect(300, 70, 4, (250, 230, 160)), cx - 90, int(H * .345), .85)
        for j in range(5):
            K.line(cv, (cx + 190 + j * 8, int(H * .66) + (26 if j % 2 else -26)),
                   (cx + 250 + j * 8, int(H * .66) + (-26 if j % 2 else 26)), acc, 12)
        _title(cv, title, body, p, t, t0, y=int(H * .24))
    elif code == "M15":
        burst = 1 if (t - t0) % 1.4 < .18 else 0
        off = 26 * burst
        for dx, c in [(-off, (255, 40, 90)), (off, (0, 255, 220)), (0, ink)]:
            K.blit(cv, K.txtf(title, W - 160, 130, c, False), cx + dx, int(H * .42), a)
        for i in range(6):
            if burst or i % 2 == 0:
                K.blit(cv, K.rrect(int((180 + i * 90) * a) or 1, 16, 0, acc),
                       200 + (i * 149) % 640, int(H * .56) + i * 54, .9)
        _title(cv, "", body, p, t, t0 + .3, y=int(H * .72))
    elif code == "M16":
        sun_y = int(H * .50)
        for i in range(9):
            yy = sun_y - 230 + i * 52
            half = math.sqrt(max(230 ** 2 - (yy - sun_y) ** 2, 0))
            K.line(cv, (cx - half, yy), (cx + half, yy),
                   K.mix((255, 209, 26), acc, i / 8), 34)
        horizon = int(H * .66)
        for i in range(-6, 7):
            K.line(cv, (cx + i * 60, horizon), (cx + i * 240, H - 60), (0, 220, 255), 5)
        for i in range(6):
            yy = horizon + int((i / 5) ** 2 * (H - horizon - 80))
            K.line(cv, (40, yy), (W - 40, yy), (0, 220, 255), 5)
        _title(cv, title, body, p, t, t0, y=int(H * .26))
    elif code == "M17":
        K.circle(cv, (cx, int(H * .55)), int(250 * a), K.mix(acc, (255, 255, 255), .35))
        K.circle(cv, (cx - 90, int(H * .55) - 110), int(70 * a), (255, 255, 255))
        for i, (dx, dy) in enumerate([(-330, -260), (340, -180), (-300, 240), (320, 280), (0, -380)]):
            s = (34 + 14 * math.sin((t - t0) * 4 + i)) * a
            K.poly(cv, [(cx + dx, int(H * .55) + dy - s), (cx + dx + s * .3, int(H * .55) + dy - s * .3),
                        (cx + dx + s, int(H * .55) + dy), (cx + dx + s * .3, int(H * .55) + dy + s * .3),
                        (cx + dx, int(H * .55) + dy + s), (cx + dx - s * .3, int(H * .55) + dy + s * .3),
                        (cx + dx - s, int(H * .55) + dy), (cx + dx - s * .3, int(H * .55) + dy - s * .3)],
                   (255, 209, 26))
        _title(cv, title, body, p, t, t0, y=int(H * .26))
    elif code == "M18":
        m = 70
        K.blit(cv, K.rrect(W - 2 * m, int(H * .62), 4, K.mix(bg, acc, .25), outline=ink, ow=3),
               cx, int(H * .52), a)
        K.circle(cv, (cx, int(H * .46)), int(120 * a), acc)
        K.poly(cv, [(m + 40, int(H * .80)), (cx - 160, int(H * .58)), (cx + 60, int(H * .80))],
               K.mix(bg, ink, .35))
        K.poly(cv, [(cx - 40, int(H * .80)), (cx + 220, int(H * .60)), (W - m - 40, int(H * .80))],
               K.mix(bg, ink, .5))
        _title(cv, title, body, p, t, t0, y=int(H * .20))
    elif code == "M19":
        presets.data_scene(cv, title, [("Before", 22), ("After", 64), ("Goal", 80)],
                           t, t0, rtl=False)
        _title(cv, "", body, p, t, t0 + .8, y=int(H * .82))
    elif code == "M20":
        K.blit(cv, K.rrect(560, 980, 56, (255, 255, 255), outline=K.mix(ink, bg, .75), ow=4),
               cx, int(H * .55), a)
        K.blit(cv, K.rrect(460, 120, 24, K.mix(acc, bg, .85)), cx, int(H * .36), a)
        K.blit(cv, K.txtf(title, 420, 52, ink, False), cx, int(H * .36), a)
        for i, lab in enumerate(["Notifications", "Dark mode", "Auto-save"]):
            yy = int(H * .47) + i * 150
            K.blit(cv, K.txtf(lab, 300, 42, ink, False), cx - 90, yy, a)
            on = i != 1
            K.blit(cv, K.rrect(120, 64, 32, acc if on else K.mix(ink, bg, .7)), cx + 170, yy, a)
            K.circle(cv, (cx + 170 + (28 if on else -28), yy), 26, (255, 255, 255))
        K.blit(cv, K.rrect(420, 110, 55, acc), cx, int(H * .735), a)
        K.blit(cv, K.txt("Continue", 46, (255, 255, 255), False), cx, int(H * .735), a)
        _title(cv, "", body, p, t, t0 + .3, y=int(H * .16))
    return cv

# --------------------------------------------------------------- editing ----
# code: dict(scenario, rule, shots=[(label, seconds, transition_in, sfx, sfx_offset_s, note)])
# sfx_offset_s is relative to the cut INTO the shot: negative = starts before
# the cut (whoosh/riser), 0 = lands on the cut frame (impact/pop).
def _s(label, dur, tr, sfx, off, note):
    return dict(label=label, duration_s=dur, transition_in=tr, sfx=sfx,
                sfx_offset_s=off, note=note)

EDITING_EXAMPLES = {
 "E1": dict(scenario="Two people talk in a kitchen; geography must stay clear.",
   rule="Cut on action, keep the 180-degree line, let dialogue lead with J/L bridges.",
   shots=[_s("Wide: both at table", 4.0, "fade in", "room tone", 0, "Establish space first"),
          _s("CU A: asks question", 3.0, "hard cut", "none", 0, "Eyeline screen-right"),
          _s("CU B: answers (J-cut)", 3.5, "hard cut", "B voice starts early", -0.4, "Audio leads picture"),
          _s("Insert: hands, cup", 1.5, "hard cut", "cup clink", 0, "Cutaway on the action"),
          _s("Two-shot: reaction", 3.0, "hard cut", "none", 0, "Return to geography")]),
 "E2": dict(scenario="A factory montage: meaning comes from colliding images.",
   rule="No single shot explains; juxtaposition creates the idea. Rhythm accelerates.",
   shots=[_s("Gears turning", 2.0, "hard cut", "metal tick", 0, "Thesis image"),
          _s("Worker's face", 1.6, "hard cut", "tick", 0, "Collision: human vs machine"),
          _s("Clock hands", 1.2, "hard cut", "tick faster", 0, "Time pressure"),
          _s("Hands assembling", 0.8, "hard cut", "tick", 0, "Acceleration"),
          _s("Finished product", 2.5, "hard cut", "silence", 0, "Synthesis: hold the result")]),
 "E3": dict(scenario="A walk through the city, time compressed inside one action.",
   rule="Jump cuts inside continuous movement; keep natural sound, embrace the break.",
   shots=[_s("Walking, street A", 3.0, "hard cut", "street ambience", 0, "Start mid-stride"),
          _s("Same walk, street B", 2.5, "jump cut", "ambience jumps", 0, "Same framing, new place"),
          _s("Same walk, bridge", 2.5, "jump cut", "wind", 0, "Continuity of motion only"),
          _s("Arrives, looks up", 3.0, "jump cut", "ambience settles", 0, "Let the last shot breathe")]),
 "E4": dict(scenario="Observing a fisherman at dawn; the camera does not intervene.",
   rule="Long takes, available sound only, no music, no staged moments.",
   shots=[_s("Wide: boat, dawn", 12.0, "fade in", "sea, gulls", 0, "Observe, do not direct"),
          _s("Hands mending net", 10.0, "hard cut", "rope sounds", 0, "Cut only when action completes"),
          _s("Face, listening", 8.0, "hard cut", "sea", 0, "Reaction is the story"),
          _s("Boat leaves frame", 12.0, "hard cut", "engine fades", 0, "End on the world, not a point")]),
 "E5": dict(scenario="90-second news package about a new metro line opening.",
   rule="Track / SOT / NAT sound / stand-up structure; every claim gets a picture.",
   shots=[_s("Track: 'The line opens today'", 6.0, "hard cut", "NAT: train arrives", -1.0, "NAT under track"),
          _s("SOT: passenger quote", 8.0, "hard cut", "none", 0, "Sound on tape, lower-third name"),
          _s("B-roll: platform crowds", 6.0, "hard cut", "NAT full 1s", 0, "Let NAT breathe between track"),
          _s("Stand-up to camera", 10.0, "hard cut", "station ambience", 0, "Reporter bridges to close"),
          _s("Track close + tag", 5.0, "hard cut", "NAT out", 0, "Name, station, sign-off")]),
 "E6": dict(scenario="60-second trailer: setup, escalation, title reveal.",
   rule="Three acts, stop-downs before reveals, riser ends exactly on the reveal.",
   shots=[_s("Act 1: quiet world", 8.0, "fade in", "soft piano", 0, "Normal before the break"),
          _s("Inciting moment", 4.0, "smash cut", "braam", 0, "First hit lands on cut"),
          _s("Act 2: montage rising", 12.0, "hard cuts", "riser building", -3.0, "Cuts shorten as riser climbs"),
          _s("Stop-down: black, silence", 1.5, "dip to black", "silence", 0, "Silence is the loudest beat"),
          _s("Title reveal", 4.0, "hard cut", "impact + title hit", 0, "Riser ends on this frame"),
          _s("Date card", 3.0, "fade", "tail reverb", 0, "One piece of information")]),
 "E7": dict(scenario="Music video verse: the song is the clock.",
   rule="Cut on downbeats and phrase ends; performance and story alternate on bars.",
   shots=[_s("Performance wide (bar 1)", 2.0, "beat cut", "downbeat", 0, "Cut ON the beat frame"),
          _s("Story: door opens", 2.0, "beat cut", "downbeat", 0, "Action starts on beat"),
          _s("Performance CU", 2.0, "beat cut", "downbeat", 0, "Alternate every bar"),
          _s("Story: running", 4.0, "beat cut", "phrase end", 0, "Two bars for movement"),
          _s("Chorus: all layers", 4.0, "beat cut", "chorus hit", 0, "Biggest image on biggest beat")]),
 "E8": dict(scenario="Daily vlog talking to camera; energy comes from removing dead air.",
   rule="Jump-cut every pause and breath; voice first, pops sparse or none.",
   shots=[_s("'So today we...'", 2.2, "jump cut", "none", 0, "Start mid-energy"),
          _s("'...found this place'", 1.8, "jump cut", "none", 0, "Cut the thinking pause"),
          _s("B-roll of the place", 3.0, "hard cut", "voice continues (L-cut)", 0, "Voice bridges the cutaway"),
          _s("Back to face, punchline", 2.0, "jump cut", "soft pop", 0, "Pop only on the joke land"),
          _s("Outro + subscribe", 2.5, "jump cut", "none", 0, "End before energy drops")]),
 "E9": dict(scenario="Short: hook in 5s, re-hook every ~15s, payoff last.",
   rule="New information constantly; whoosh peaks on cut, silence before payoff.",
   shots=[_s("Hook: result first", 4.0, "hard cut", "impact", 0, "Show the end, promise the how"),
          _s("Setup in one line", 5.0, "hard cut", "whoosh", -0.3, "Whoosh starts before cut"),
          _s("Re-hook: 'but wait'", 6.0, "hard cut", "riser", -1.0, "Open a new loop"),
          _s("Build: steps fast", 10.0, "hard cuts", "ticks on steps", 0, "Visual change every 2-4s"),
          _s("Silence beat", 0.6, "hard cut", "silence", 0, "300-600ms before payoff"),
          _s("Payoff reveal", 4.0, "hard cut", "impact", 0, "Payoff lands, then loop or end")]),
 "E10": dict(scenario="Educational talking head: teach one idea clearly.",
   rule="Visual change about every 4s; punch-in 110-120% for emphasis; B-roll proves claims.",
   shots=[_s("Face: the claim", 5.0, "jump cut", "none", 0, "One idea per segment"),
          _s("B-roll: the thing itself", 4.0, "hard cut", "voice over (L-cut)", 0, "Show, do not just tell"),
          _s("Face punch-in 115%", 4.0, "jump cut", "soft pop", 0, "Scale change = emphasis"),
          _s("Diagram / screen", 5.0, "hard cut", "tick on highlight", 0, "Highlight syncs with word"),
          _s("Face: recap line", 4.0, "jump cut", "none", 0, "End on the takeaway")]),
 "E11": dict(scenario="Two-host podcast, three cameras, cut on speaker and reaction.",
   rule="Minimum shot about 2s; reaction shots carry jokes; -16 LUFS podcast loudness.",
   shots=[_s("Wide: both hosts", 4.0, "hard cut", "room tone", 0, "Reset geography"),
          _s("CU host A speaking", 8.0, "hard cut", "none", 0, "Cut on sentence starts"),
          _s("CU host B reacting", 3.0, "hard cut", "laugh natural", 0, "Reaction while A continues (J/L)"),
          _s("CU host B answers", 8.0, "hard cut", "none", 0, "Audio leads by a few frames"),
          _s("Wide: segment close", 4.0, "hard cut", "none", 0, "Breathe before next topic")]),
 "E12": dict(scenario="Gaming montage: kills land on the beat.",
   rule="The kill frame IS the beat frame; impact on that exact frame, never late.",
   shots=[_s("Setup: aim, tension", 2.0, "hard cut", "riser short", -0.8, "Build to the moment"),
          _s("Kill 1 on downbeat", 1.2, "beat cut", "impact", 0, "Impact on kill frame"),
          _s("Speed-ramp reposition", 1.0, "ramp", "whoosh", -0.2, "Fast between moments"),
          _s("Kill 2, bigger", 1.2, "beat cut", "impact + bass", 0, "Escalate hits"),
          _s("Final kill, slow-mo tail", 2.5, "ramp out", "impact then reverb", 0, "Let the last one ring")]),
 "E13": dict(scenario="Sports highlight: the goal, then why it was special.",
   rule="Full speed first for truth, replay to clarify; crowd sound is the score.",
   shots=[_s("Build-up play, full speed", 6.0, "hard cut", "crowd rising", 0, "Real time, real tension"),
          _s("Goal moment", 3.0, "hard cut", "crowd eruption", 0, "Do not slow the truth first"),
          _s("Replay slow-mo angle 2", 5.0, "dissolve", "crowd ducked", 0, "Replay explains technique"),
          _s("Player celebration CU", 4.0, "hard cut", "crowd full", 0, "Emotion after analysis"),
          _s("Score graphic out", 3.0, "hard cut", "whistle", 0, "Facts close the clip")]),
 "E14": dict(scenario="Travel film: a city in 30 seconds of movement.",
   rule="1-3s shots, at most two transition families, whoosh only on whips.",
   shots=[_s("Aerial approach", 3.0, "fade in", "ambience + music", 0, "Establish scale"),
          _s("Street whip pan", 1.5, "whip", "whoosh", -0.25, "Whoosh peaks on the whip"),
          _s("Market details x3", 3.0, "match cuts", "natural sounds", 0, "Match shapes between shots"),
          _s("Golden-hour wide", 3.0, "crossfade", "music swell", 0, "Slow down for beauty"),
          _s("Night lights, end card", 2.5, "crossfade", "music tail", 0, "End on the postcard")]),
 "E15": dict(scenario="Action beat: slow into the moment, fast out of it.",
   rule="Ramp is the transition; sound pitch/riser follows the ramp curve.",
   shots=[_s("Run-up full speed", 2.0, "hard cut", "footsteps", 0, "Normal time first"),
          _s("Ramp down into jump", 2.5, "speed ramp", "pitch drops", -0.5, "Slow INTO the moment"),
          _s("Peak moment, slowest", 1.5, "continuous", "near silence", 0, "Hold the apex"),
          _s("Ramp up, landing", 1.0, "speed ramp", "riser + impact", -0.4, "Fast OUT, impact on land"),
          _s("Reaction, normal speed", 2.0, "hard cut", "crowd", 0, "Return to real time")]),
 "E16": dict(scenario="Match-cut chain: one shape hands over to the next scene.",
   rule="Graphic, action or sound matches carry the cut; align size and position.",
   shots=[_s("Round window, train", 3.0, "hard cut", "train rhythm", 0, "Plant the shape"),
          _s("Round moon, night sky", 3.0, "match cut", "sound bridge", -0.5, "Same size, same screen spot"),
          _s("Round plate, dinner", 3.0, "match cut", "clink on cut", 0, "Scale matches, world changes"),
          _s("Eye CU opening", 2.5, "match cut", "breath", 0, "Final match lands the idea")]),
 "E17": dict(scenario="Dialogue scene cut for performance, not coverage.",
   rule="Audio leads (J) or trails (L) by frames to 2s; dialogue continuity first.",
   shots=[_s("A speaks on camera", 3.0, "hard cut", "none", 0, "Start sync"),
          _s("B listening, A continues (L)", 2.5, "split edit", "A voice trails", 0, "Reaction under the line"),
          _s("B answers, voice first (J)", 3.0, "split edit", "B voice leads", -0.6, "Hear B before seeing B"),
          _s("A reacts, B trails (L)", 2.5, "split edit", "B voice trails", 0, "Performance over coverage"),
          _s("Wide: scene button", 2.0, "hard cut", "room tone", 0, "Land the scene")]),
 "E18": dict(scenario="Split-screen: two places, one moment (a phone call).",
   rule="Panels slide with intent; only one audio focus at a time.",
   shots=[_s("Single: A dials", 3.0, "hard cut", "dial tone", 0, "Start in one world"),
          _s("Panel B slides in", 4.0, "panel slide", "ring, then answer", 0, "Split = connection made"),
          _s("Both react, A audio focus", 5.0, "continuous", "A voice, B ducked", 0, "One focus, other reacts"),
          _s("Focus swaps to B", 5.0, "panel resize", "B voice", 0, "Size follows attention"),
          _s("Panel B closes, A alone", 3.0, "panel slide out", "call end beep", 0, "Split closing = story beat")]),
 "E19": dict(scenario="Reaction/commentary: source video with your face and voice.",
   rule="Source stays sync-locked and credited; duck source about -10dB under you.",
   shots=[_s("Hook: your take first", 4.0, "hard cut", "none", 0, "Opinion before footage"),
          _s("Source clip plays (PiP you)", 8.0, "hard cut", "source -10dB", 0, "Credit visible on screen"),
          _s("Pause source, you explain", 6.0, "hard cut", "source muted", 0, "Freeze frame is a tool"),
          _s("Source resumes to payoff", 6.0, "hard cut", "source up briefly", 0, "Let the moment land"),
          _s("Verdict to camera", 4.0, "hard cut", "none", 0, "End on your judgement")]),
 "E20": dict(scenario="ASMR / slow sensory: rain on a window, tea being poured.",
   rule="15-60s shots, 1-2s dissolves, no music or SFX, about -20 LUFS.",
   shots=[_s("Rain on window, wide", 25.0, "fade in", "rain only", 0, "Let ears settle"),
          _s("Pouring tea CU", 20.0, "dissolve 2s", "pour, cup sounds", 0, "Close mic, no sweetening"),
          _s("Steam rising, still", 18.0, "dissolve 2s", "room tone", 0, "Stillness is the content"),
          _s("Window again, darker", 25.0, "dissolve 2s", "rain fades", 0, "Bookend, then fade out")]),
}

# Edit-culture examples E21-E31 (studied from YouTube EDIT videos, 2026-12-12)
EDITING_EXAMPLES.update({
 'E21': dict(scenario="Two rival characters as 'me and bro' in a 12s Short.",
   rule='Alternate labelled singles, unite them under us:, end on dark aura clips; glitch slices on the beat.',
   shots=[
    _s('me: character A shrugs', 1.8, 'hard cut', 'beat hit', 0, 'Red me: label, same spot every time'),
    _s('bro: character B points', 1.2, 'glitch slice', 'glitch zap', 0, 'Label swaps to bro:, colour stays red'),
    _s('me: A again, new clip', 1.5, 'glitch slice', 'beat hit', 0, 'Alternate 0.6-1.8s singles'),
    _s('bro: B smiles', 1.2, 'glitch slice', 'beat hit', 0, 'Keep faces large, centred'),
    _s('us: both cut out on black', 2.8, 'mask zoom', 'riser', -1.0, 'Composite facing each other, label us:'),
    _s('Aura outro: dark clips fast', 2.5, 'flash cut', 'impact hits', 0, 'Faster cuts, darker grade, end on face'),
   ]),
 'E22': dict(scenario='Anime fighter edit built around one beat drop.',
   rule='Calm portrait, eye CU, then velocity ramp into impact on the drop; neon title and credit outro.',
   shots=[
    _s('Neon outlined title', 2.0, 'fade in', 'synth riser', -1.5, 'Title is a graphic, not a caption'),
    _s('Portrait slow zoom', 3.0, 'hard cut', 'music build', 0, 'Calm before the drop'),
    _s('Eye extreme CU', 1.5, 'hard cut', 'silence beat', 0, 'Eye CU signals the drop'),
    _s('Action velocity ramp', 2.5, 'speed ramp', 'bass hit', 0, '200% into 40% on impact frame'),
    _s('Flash + shake hits x3', 2.0, 'flash cut', 'impacts', 0, '2-3 frame flashes, shake decays'),
    _s('Edited-by credit card', 2.0, 'hard cut', 'music tail', 0, 'Editor brand outro'),
   ]),
 'E23': dict(scenario='Flex/aura loop edit over a slowed + reverb track.',
   rule='Loop flex clips; flash frame or collage insert on every beat; one cold grade unifies sources.',
   shots=[
    _s('Car front, cold grade', 2.0, 'flash cut', 'slowed kick', 0, 'Establish the flex world'),
    _s('Character poses', 2.0, 'flash cut', 'kick + flash', 0, 'White flash frame on the beat'),
    _s('Money close-up insert', 1.5, 'collage swap', 'kick', 0, 'Fake-collage insert as variation'),
    _s('Duo flex shot', 2.0, 'flash cut', 'kick', 0, 'Name tag graphic appears'),
    _s('Loop point: car again', 2.0, 'flash cut', 'kick', 0, 'Seamless loop, new insert next round'),
   ]),
 'E24': dict(scenario='Movie villain/hero aura edit around one quote.',
   rule='Quote is the spine; scenes darken and harden until the reveal lands on the key word.',
   shots=[
    _s('Storm wide, quote starts', 4.0, 'fade in', 'thunder low', 0, 'Voice leads, picture supports'),
    _s('Face in shadow', 3.0, 'hard cut', 'braam soft', 0, 'Teal-dark grade throughout'),
    _s('B&W insert: arms spread', 3.0, 'hard cut', 'quote rises', 0, 'B&W = power contrast'),
    _s('Helmet/face reveal', 2.5, 'lightning flash', 'braam hit', 0, "Reveal on the quote's key word"),
    _s('Emblem CU out', 3.0, 'hard cut', 'reverb tail', 0, 'End on the symbol'),
   ]),
 'E25': dict(scenario='Motivational anime speech edit with glowing quote text.',
   rule='One clip per spoken phrase; glowing keywords sync to words; hold the payoff.',
   shots=[
    _s('Speech starts, walk shot', 4.0, 'hard cut', 'music low', 0, 'Subtitle = glowing kinetic text'),
    _s("'Best friends' phrase", 4.0, 'hard cut', 'swell', -0.5, 'Keyword glows on the spoken word'),
    _s('Fight clip escalates', 5.0, 'hard cut', 'hits under voice', 0, 'Clip intensity follows speech'),
    _s("'The act of applause' line", 4.0, 'hard cut', 'music peak', 0, 'Biggest text treatment'),
    _s('Payoff reaction held', 3.0, 'dissolve', 'music resolves', 0, 'Hold 2-3s, let it land'),
   ]),
 'E26': dict(scenario='Rival duo AMV over a Brazilian funk groove.',
   rule='Name-title introductions, alternate on groove bars, eye zoom before the drop.',
   shots=[
    _s('Duo question card', 3.0, 'hard cut', 'funk intro', 0, 'Pose the duo premise'),
    _s('Name title: character A', 3.0, 'beat cut', 'groove starts', 0, 'Signature clip + name graphic'),
    _s('Name title: character B', 3.0, 'beat cut', 'groove', 0, 'Mirror the introduction'),
    _s('Eye CU zoom', 2.0, 'zoom cut', 'riser', -0.8, 'Eye zoom = drop warning'),
    _s('Intercut both, faster', 4.0, 'beat cuts', 'funk drop', 0, 'Cuts shorten to half-bars'),
   ]),
 'E27': dict(scenario='Historical figure edit: paintings pulsing to funk.',
   rule='Framed artwork over its own blurred copy; scale/shake pulse on every kick; swap art per phrase.',
   shots=[
    _s('Meme context clip', 3.0, 'hard cut', 'funk starts', 0, 'Hook with the joke/context'),
    _s('Painting framed, pulsing', 4.0, 'loop cut', 'kick = zoom pulse', 0, 'White frame, blurred bg copy'),
    _s('Second artwork swap', 4.0, 'loop cut', 'kick pulse', 0, 'Swap every 2-4 bars'),
    _s('Film still, shake heavier', 4.0, 'loop cut', 'kick + shake', 0, 'Escalate shake on drop'),
    _s('Meme clip returns (loop)', 3.0, 'loop cut', 'funk loop', 0, 'Loop point for replays'),
   ]),
 'E28': dict(scenario="Cinematic AMV: a hero's entrance as mini-story.",
   rule='Presents card, dialogue chapters in colour, withhold the hero until the entrance climax.',
   shots=[
    _s("'X presents' title card", 3.0, 'fade in', 'score starts', 0, 'Brand the edit like a film'),
    _s('Dialogue scene, blue chapter', 6.0, 'dissolve', 'dialogue subtitled', 0, 'Subtitles carry the story'),
    _s('Tension scene, red chapter', 6.0, 'match cut', 'score rises', 0, 'Colour = chapter change'),
    _s('Entrance reveal', 4.0, 'hard cut', 'music peak hit', 0, 'Hero withheld until now'),
    _s('Logo outro', 2.5, 'fade', 'score tail', 0, 'Editor logo closes'),
   ]),
 'E29': dict(scenario='Long-form fight AMV with rounds structure.',
   rule='Intros, dialogue breathers, rounds, final-round card; impacts flash on landed hits.',
   shots=[
    _s('Fighter intros + quotes', 10.0, 'hard cut', 'dialogue', 0, 'Name/quote cards per fighter'),
    _s('Round 1 exchanges', 15.0, 'hard cuts', 'impact flashes', 0, 'Flash on landed hits only'),
    _s('Dialogue breather', 8.0, 'hard cut', 'music ducks', 0, 'Story beat between rounds'),
    _s('FINAL ROUND card', 2.0, 'smash cut', 'braam', 0, 'Card resets stakes'),
    _s('Finishing sequence', 12.0, 'hard cuts', 'silence then impact', -0.5, 'Silence before final blow'),
    _s('Thanks-for-watching outro', 4.0, 'fade', 'music tail', 0, 'Credit + subscribe'),
   ]),
 'E30': dict(scenario='Game character loop edit over slowed funk.',
   rule='Seamless gameplay loop; each repeat adds an effect layer synced to the beat.',
   shots=[
    _s('Clean gameplay loop', 6.0, 'loop cut', 'funk loop', 0, 'Loop must cut seamlessly'),
    _s('Neon outline version', 6.0, 'flash cut', 'kick', 0, 'Effect layer 1: glow outline'),
    _s('Emblem/heart insert', 3.0, 'hard cut', 'bass hit', 0, 'Insert breaks the loop visually'),
    _s('Inverted colours + shake', 6.0, 'flash cut', 'kick + shake', 0, 'Escalate per repeat'),
    _s('Clean loop returns', 6.0, 'loop cut', 'funk resolves', 0, 'Bookend for replay loop'),
   ]),
 'E31': dict(scenario='Dark manga-panel edit with selective red.',
   rule='B&W panels, blur-whip + shake between them, colour only on the accent; slam = bass hit.',
   shots=[
    _s('Wide manga panel push-in', 3.0, 'fade in', 'dark phonk', 0, 'B&W only, vignette'),
    _s('Face CU, red eyes', 2.5, 'blur whip', 'bass hit', 0, 'Red accent lands with the hit'),
    _s('Panel slam x2', 2.0, 'shake cut', 'impacts', 0, 'Shake decays after slam'),
    _s('Silhouette wide panel', 3.0, 'blur whip', 'phonk groove', 0, 'Alternate wide / CU rhythm'),
    _s('Final face, red flare', 2.5, 'shake cut', 'final hit', 0, 'End on the accent'),
   ]),
})

EDITING_EXAMPLES.update({
 'E32': dict(scenario='World Cup moments as a cinematic anthem edit.',
   rule='Faces, crowd, goals full-speed then slow replay; anthem carries the emotion.',
   shots=[
    _s('Player face CU, anthem starts', 4.0, 'fade in', 'anthem + crowd', 0, 'Emotion before action'),
    _s('Crowd wave wide', 3.0, 'hard cut', 'crowd swell', 0, 'Scale of the moment'),
    _s('Goal full speed', 4.0, 'hard cut', 'crowd eruption', 0, 'Truth first, no slow-mo yet'),
    _s('Slow-mo replay, lyric peak', 5.0, 'dissolve', 'anthem peak', 0, 'Replay = feeling'),
    _s('Celebration montage', 6.0, 'hard cuts', 'anthem chorus', 0, 'Faces and flags, warm grade'),
   ]),
 'E33': dict(scenario='Car phonk edit: rolling shots and detail close-ups.',
   rule='Low angles, cut on phonk kicks, dark grade, one accent colour.',
   shots=[
    _s('Front 3/4 rolling low', 3.0, 'hard cut', 'phonk kick', 0, 'Hero angle first'),
    _s('Wheel close-up rolling', 2.0, 'beat cut', 'kick', 0, 'Detail CU on the kick'),
    _s('Rear light CU, tunnel', 2.5, 'whip', 'kick + engine', 0, 'Whip between angles'),
    _s('Side tracking shot', 3.0, 'beat cut', 'groove', 0, 'Keep direction consistent'),
    _s('Night finale, lights flare', 3.5, 'hard cut', 'phonk drop', 0, 'Darkest grade, accent paint pops'),
   ]),
 'E34': dict(scenario='Sad multifandom: many shows, one emotion.',
   rule='Desaturated grade unifies sources; dialogue fragments small under the song.',
   shots=[
    _s('Couple scene, desaturated', 6.0, 'fade in', 'sad song', 0, 'Emotion, not plot'),
    _s('Dialogue fragment subtitle', 5.0, 'dissolve', 'voice ducked', 0, 'Small centred subtitle'),
    _s('Different fandom, same feeling', 6.0, 'dissolve', 'song verse', 0, 'Grade makes it one film'),
    _s('Chorus: harder cuts', 8.0, 'hard cuts', 'song chorus', 0, 'Cuts land on lyric lines'),
    _s('Final face, fade out', 5.0, 'dissolve', 'song tail', 0, 'End on feeling'),
   ]),
 'E35': dict(scenario='Typography lyrics edit on black.',
   rule='Words are the picture: scale, rotate, tile and slam with the singing.',
   shots=[
    _s('First words small, centred', 2.0, 'hard cut', 'lyric starts', 0, 'Start minimal'),
    _s('Keyword slams huge', 1.5, 'type slam', 'vocal hit', 0, 'Scale = emphasis'),
    _s('Repeated word tiles screen', 2.5, 'tile cut', 'repetition in lyric', 0, 'Tiling shows the loop'),
    _s('Words rotate/stack', 3.0, 'kinetic cut', 'phrase rhythm', 0, 'Rotation follows melody'),
    _s('Final line, accent colour', 2.5, 'hard cut', 'last note', 0, 'One accent colour only'),
   ]),
 'E36': dict(scenario='Velocity edit over a dance track.',
   rule='Slow push, whip-zoom out on the beat, cut mid-motion matching direction.',
   shots=[
    _s('Scene slow push 40%', 2.0, 'hard cut', 'dance beat', 0, 'Start slow'),
    _s('Ramp to 200% zoom out', 1.0, 'velocity ramp', 'beat hit', 0, 'Ramp peaks on beat'),
    _s('Next scene, same direction', 2.0, 'match-motion cut', 'beat', 0, 'Cut mid-motion'),
    _s('Counter graphic flash', 1.5, 'flash cut', 'accent hit', 0, 'Numbers as accent only'),
    _s('Final ramp + freeze', 2.0, 'ramp to freeze', 'last beat', 0, 'Freeze on the pose'),
   ]),
 'E37': dict(scenario='Sad anime AMV with glowing subtitle lines.',
   rule='Blue grade, quiet scenes, dissolves; hard cut only at the climax word.',
   shots=[
    _s('Girl by window, blue grade', 5.0, 'fade in', 'ballad', 0, 'Quiet opening'),
    _s('Glowing subtitle line', 4.0, 'dissolve', 'lyric line', 0, 'Text glows, centred low'),
    _s('Hands/object symbolic CU', 4.0, 'dissolve', 'ballad verse', 0, 'Objects carry emotion'),
    _s('Climax word card', 2.5, 'hard cut', 'music peak', 0, 'Only hard cut in the edit'),
    _s('Emblem fade out', 3.0, 'dissolve', 'tail', 0, 'Logo/emblem closes'),
   ]),
 'E38': dict(scenario="It's just a movie: iconic sad scenes chained.",
   rule='Restraint: longer scenes, tiny subtitles, no effects.',
   shots=[
    _s('Famous sad scene plays', 7.0, 'fade in', 'piano song', 0, 'Let it play, no zoom'),
    _s('Tiny subtitle fragment', 6.0, 'dissolve', 'dialogue low', 0, 'Subtitle small, centred'),
    _s('Next film, same emotion', 7.0, 'hard cut', 'song continues', 0, 'Escalate by scene choice'),
    _s('Peak scene, tears', 8.0, 'dissolve', 'song peak', 0, 'Longest hold at peak'),
    _s('Quiet final scene', 6.0, 'fade out', 'song tail', 0, 'End quietly'),
   ]),
 'E39': dict(scenario='Jumpstyle phonk anime edit, very fast cutting.',
   rule='Cut on every kick; anime/manga/B&W alternate; flash under 3/sec.',
   shots=[
    _s('Eye CU, purple grade', 1.5, 'hard cut', 'jumpstyle intro', 0, 'Eye before drop'),
    _s('Anime action frame', 1.0, 'flash cut', 'kick + flash', 0, 'Flash on strongest kick'),
    _s('Manga panel B&W', 1.0, 'shake cut', 'kick', 0, 'Alternate sources fast'),
    _s('Shake hits x4', 2.0, 'shake cuts', 'kicks', 0, 'Shake decays fast'),
    _s('Final pose, white flash', 1.5, 'flash cut', 'final kick', 0, 'End on pose'),
   ]),
 'E40': dict(scenario='Edit-audio video: the audio is the product.',
   rule='One seamless loop visual, fixed title card, accents pulse on beats.',
   shots=[
    _s('Loop visual + title card', 8.0, 'fade in', 'slowed audio starts', 0, 'Title fixed, readable'),
    _s('Loop repeats, pulse accent', 8.0, 'loop cut', 'beat pulse', 0, 'Seamless loop point'),
    _s('Lightning/line accent', 8.0, 'loop cut', 'accent hit', 0, 'Accent only, no new scene'),
    _s('Loop continues to end', 8.0, 'loop cut', 'audio loop', 0, 'Credit original song'),
   ]),
 'E41': dict(scenario='Surreal cars floating in space.',
   rule='Slow drift composites, rim light, dissolves, sparse cuts.',
   shots=[
    _s('Car over Earth, slow drift', 6.0, 'fade in', 'slowed ambient', 0, 'Dreamlike pacing'),
    _s('Wheel/detail in space', 5.0, 'dissolve', 'sparse hit', 0, 'Rim light sells composite'),
    _s('Second car, asteroid field', 6.0, 'dissolve', 'ambient', 0, 'Dissolve, never hard cut'),
    _s('Logo emblem insert', 3.0, 'dissolve', 'soft hit', 0, 'Emblem as chapter mark'),
    _s('Final car silhouette', 6.0, 'fade out', 'tail', 0, 'End on silhouette'),
   ]),
})

def editing_example(code):
    """Concrete EDL for an editing style E1-E41 (scenario, rule, shots)."""
    code = str(code).strip().upper()
    p = presets.get(code)
    if p["kind"] != "editing":
        raise ValueError(f"{code} is a motion style; use motion_scene()")
    ex = EDITING_EXAMPLES[code]
    t = 0.0; shots = []
    for s in ex["shots"]:
        shots.append(dict(s, start_s=round(t, 3), end_s=round(t + s["duration_s"], 3)))
        t += s["duration_s"]
    return dict(code=code, name=p["name"], transition=p["transition"],
                rhythm=p["rhythm"], sfx_rule=p["sfx_rule"],
                scenario=ex["scenario"], rule=ex["rule"],
                total_s=round(t, 3), shots=shots)

def editing_timeline(cv, code, t, t0):
    """Draw the example timeline strip: shot blocks, transitions, SFX landings."""
    ex = editing_example(code)
    W, H = cv.shape[1], cv.shape[0]
    ink, acc, bg = (30, 34, 44), (217, 130, 75), (248, 247, 244)
    a = K.eo3(K.cl((t - t0) / .5))
    K.blit(cv, K.txtf(f"{code} {ex['name']}", W - 160, 76, ink, False), W / 2, int(H * .20), a)
    K.blit(cv, K.txtf(ex["scenario"], W - 200, 40, K.mix(ink, bg, .35), False), W / 2, int(H * .20) + 95, a)
    x0, x1, y = 80, W - 80, int(H * .46); total = ex["total_s"]
    cols = [(18, 55, 42), (217, 130, 75), (72, 149, 239), (150, 80, 255),
            (0, 180, 160), (220, 80, 60), (244, 183, 49)]
    for i, s in enumerate(ex["shots"]):
        sx = x0 + (x1 - x0) * s["start_s"] / total
        exx = x0 + (x1 - x0) * s["end_s"] / total
        K.blit(cv, K.rrect(max(int(exx - sx) - 8, 10), 210, 22, cols[i % len(cols)]),
               (sx + exx) / 2, y, a)
        dur = ('%g' % s['duration_s']) + 's'
        K.blit(cv, K.txt(dur, 40, (255, 255, 255), False), (sx + exx) / 2, y - 40, a)
        K.blit(cv, K.txtf(s["label"], max(int(exx - sx) + 120, 200), 34, ink, False),
               (sx + exx) / 2, y + 175 + (i % 2) * 95, a)
        if i:
            K.line(cv, (sx, y - 150), (sx, y + 150), ink, 5)
            K.blit(cv, K.txtf(s["transition_in"], 300, 32, acc, False),
                   min(max(sx, 170), W - 170), y - 195 - (i % 2) * 52, a)
        if s["sfx"] not in ("none",):
            fx = sx + (x1 - x0) * s["sfx_offset_s"] / total
            K.circle(cv, (fx, y + 60), 17, (255, 255, 255))
            K.circle(cv, (fx, y + 60), 17, ink, 4)
    play = x0 + (x1 - x0) * K.cl((t - t0) / max(total, 1))
    K.line(cv, (play, y - 240), (play, y + 240), acc, 7)
    K.blit(cv, K.txtf("Rule: " + ex["rule"], W - 200, 40, ink, False), W / 2, int(H * .80), a)
    K.blit(cv, K.txtf("SFX: " + ex["sfx_rule"], W - 200, 38, K.mix(ink, bg, .3), False),
           W / 2, int(H * .80) + 80, a)
    return cv

def example_for(code):
    """The worked example for any picker code M1-M20 / E1-E41."""
    code = str(code).strip().upper(); p = presets.get(code)
    if p["kind"] == "motion":
        title, body, notice = MOTION_EXAMPLES[code]
        return dict(code=code, kind="motion", name=p["name"], title=title,
                    body=body, notice=notice, preset=p)
    return dict(editing_example(code), kind="editing")

def list_examples():
    return [f"M{i}" for i in range(1, 21)] + [f"E{i}" for i in range(1, 42)]
