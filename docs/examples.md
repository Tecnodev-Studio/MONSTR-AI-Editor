# Worked examples for every style (M1-M20 + E1-E20)

An agent building by number must look at the example for the chosen code before building: motion examples are drawable scenes, editing examples are concrete edit decision lists with shot lengths, transitions, and where sound effects land relative to the cut.

```python
from mgs import examples
examples.motion_scene(cv, 'M16', t, t0)      # draw the M16 example scene
edl = examples.editing_example('E9')         # E9 scenario, rule, shots
examples.editing_timeline(cv, 'E9', t, t0)   # draw the E9 timeline strip
examples.example_for('M5')                   # either kind, one call
```

Galleries (renderable projects, one scene per style): `examples/motion_gallery/`, `examples/editing_gallery/`. Tests: `python tests/test_examples.py`.

## Motion examples M1-M20

![Motion examples M1-M20](assets/motion-examples-sheet.png)

| Code | Style | Example scene | What to notice / copy |
|---|---|---|---|
| M1 | Kinetic Typography | “WORDS THAT HIT” — One accent word | Words pop one by one on the voice; only the keyword is coloured. |
| M2 | Swiss / International Typographic | “Swiss Grid” — Hierarchy, hairlines, one accent. | Flush-left, no bounce, the rule draws under the title. |
| M3 | Bauhaus | “Bauhaus” — Circle. Triangle. Bar. | Primary shapes on a strict grid; motion is mechanical, on the beat. |
| M4 | Memphis Design | “Memphis!” — Squiggles and confetti shapes | Playful geometry, back-out pops, nothing aligned too seriously. |
| M5 | Neo-Brutalism | “NEO-BRUTALISM” — Thick borders. Hard shadows. | Blur is exactly zero; the card slams in and stops dead. |
| M6 | Flat Design / Flat Vector | “Flat Design” — Friendly cards, soft pops | Flat colour, rounded cards, numbered steps build in stagger. |
| M7 | Isometric Illustration | “Isometric” — A tiny world builds up | 30-degree cubes stack with soft ticks; no perspective distortion. |
| M8 | 2.5D Parallax | “2.5D Parallax” — Layers drift at different speeds | Depth from layer speed, not camera moves; slow ease in/out. |
| M9 | Liquid Motion | “Liquid Motion” — Blobs merge and split | Organic easing; the whoosh peaks exactly on the merge. |
| M10 | Morphing | “Morphing” — One shape becomes another | Continuous transformation, no cut; sound swells through the morph. |
| M11 | Frame-by-Frame Cel | “Cel Animation” — Drawn on twos, boil and all | Stepped 12fps timing; outlines wobble like hand-drawn frames. |
| M12 | Stop Motion | “Stop Motion” — Real objects, frame by frame | Stepped movement with tiny imperfections; tactile taps. |
| M13 | Cut-Out Collage | “Cut-Out Collage” — Paper pieces slap down | Torn edges, slight rotations, stepped 8-12fps landings. |
| M14 | Mixed Media | “Mixed Media” — Photo + marker + tape | Media types collide on the cut; karaoke captions, beat-led. |
| M15 | Glitch / Datamosh | “GLITCH” — Signal breaks, then recovers | RGB split bursts under 3 flashes/sec; zap lands on the burst. |
| M16 | Retro 80s / Synthwave | “SYNTHWAVE” — Chrome sun, neon grid | Retro 80s: gradient sun, perspective grid, synth swell. |
| M17 | Y2K | “Y2K Bubble” — Chrome, sparkles, jelly type | Glossy bubble shapes and sparkle pops, back-out easing. |
| M18 | Analog Film Grain | “Analog Film” — Grain, gate weave, warm fade | 24fps feel, slow dissolves, room tone instead of pops. |
| M19 | Data Visualization | “Data Story” — The chart builds the argument | Staged bars, direct labels, one accent series only. |
| M20 | UI / Product Motion | “Product UI” — The interface is the scene | Material timing 300/240ms, soft taps, real UI states. |

## Editing examples E1-E20

![Editing examples E1-E20](assets/editing-examples-sheet.png)

SFX offset is relative to the cut into the shot: negative starts before the cut (whoosh/riser), `0` lands on the cut frame (impact/pop).

### E1 Classical Continuity — 15s example

**Scenario:** Two people talk in a kitchen; geography must stay clear.  
**Rule:** Cut on action, keep the 180-degree line, let dialogue lead with J/L bridges.  
**Rhythm:** match on action; 180-degree rule · **SFX:** dialogue-led, J/L bridges

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | Wide: both at table | 4.0s | fade in | room tone (+0.0s) | Establish space first |
| 2 | CU A: asks question | 3.0s | hard cut | none (—) | Eyeline screen-right |
| 3 | CU B: answers (J-cut) | 3.5s | hard cut | B voice starts early (-0.4s) | Audio leads picture |
| 4 | Insert: hands, cup | 1.5s | hard cut | cup clink (+0.0s) | Cutaway on the action |
| 5 | Two-shot: reaction | 3.0s | hard cut | none (—) | Return to geography |

### E2 Soviet Montage — 8s example

**Scenario:** A factory montage: meaning comes from colliding images.  
**Rule:** No single shot explains; juxtaposition creates the idea. Rhythm accelerates.  
**Rhythm:** meaning from shot collision · **SFX:** rhythmic, accented

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | Gears turning | 2.0s | hard cut | metal tick (+0.0s) | Thesis image |
| 2 | Worker's face | 1.6s | hard cut | tick (+0.0s) | Collision: human vs machine |
| 3 | Clock hands | 1.2s | hard cut | tick faster (+0.0s) | Time pressure |
| 4 | Hands assembling | 0.8s | hard cut | tick (+0.0s) | Acceleration |
| 5 | Finished product | 2.5s | hard cut | silence (+0.0s) | Synthesis: hold the result |

### E3 French New Wave Jump-Cut — 11s example

**Scenario:** A walk through the city, time compressed inside one action.  
**Rule:** Jump cuts inside continuous movement; keep natural sound, embrace the break.  
**Rhythm:** cut inside continuous action · **SFX:** natural sound, abrupt

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | Walking, street A | 3.0s | hard cut | street ambience (+0.0s) | Start mid-stride |
| 2 | Same walk, street B | 2.5s | jump cut | ambience jumps (+0.0s) | Same framing, new place |
| 3 | Same walk, bridge | 2.5s | jump cut | wind (+0.0s) | Continuity of motion only |
| 4 | Arrives, looks up | 3.0s | jump cut | ambience settles (+0.0s) | Let the last shot breathe |

### E4 Cinéma Vérité / Observational — 42s example

**Scenario:** Observing a fisherman at dawn; the camera does not intervene.  
**Rule:** Long takes, available sound only, no music, no staged moments.  
**Rhythm:** long takes, observe · **SFX:** available sound only

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | Wide: boat, dawn | 12.0s | fade in | sea, gulls (+0.0s) | Observe, do not direct |
| 2 | Hands mending net | 10.0s | hard cut | rope sounds (+0.0s) | Cut only when action completes |
| 3 | Face, listening | 8.0s | hard cut | sea (+0.0s) | Reaction is the story |
| 4 | Boat leaves frame | 12.0s | hard cut | engine fades (+0.0s) | End on the world, not a point |

### E5 News Package — 35s example

**Scenario:** 90-second news package about a new metro line opening.  
**Rule:** Track / SOT / NAT sound / stand-up structure; every claim gets a picture.  
**Rhythm:** track/SOT/NATs/stand-up, 90s-3min · **SFX:** NAT sound under track

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | Track: 'The line opens today' | 6.0s | hard cut | NAT: train arrives (-1.0s) | NAT under track |
| 2 | SOT: passenger quote | 8.0s | hard cut | none (—) | Sound on tape, lower-third name |
| 3 | B-roll: platform crowds | 6.0s | hard cut | NAT full 1s (+0.0s) | Let NAT breathe between track |
| 4 | Stand-up to camera | 10.0s | hard cut | station ambience (+0.0s) | Reporter bridges to close |
| 5 | Track close + tag | 5.0s | hard cut | NAT out (+0.0s) | Name, station, sign-off |

### E6 Trailer Editing — 32s example

**Scenario:** 60-second trailer: setup, escalation, title reveal.  
**Rule:** Three acts, stop-downs before reveals, riser ends exactly on the reveal.  
**Rhythm:** three acts, stop-downs · **SFX:** braam/riser ends on reveal

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | Act 1: quiet world | 8.0s | fade in | soft piano (+0.0s) | Normal before the break |
| 2 | Inciting moment | 4.0s | smash cut | braam (+0.0s) | First hit lands on cut |
| 3 | Act 2: montage rising | 12.0s | hard cuts | riser building (-3.0s) | Cuts shorten as riser climbs |
| 4 | Stop-down: black, silence | 1.5s | dip to black | silence (+0.0s) | Silence is the loudest beat |
| 5 | Title reveal | 4.0s | hard cut | impact + title hit (+0.0s) | Riser ends on this frame |
| 6 | Date card | 3.0s | fade | tail reverb (+0.0s) | One piece of information |

### E7 Music-Video Beat Editing — 14s example

**Scenario:** Music video verse: the song is the clock.  
**Rule:** Cut on downbeats and phrase ends; performance and story alternate on bars.  
**Rhythm:** cuts on downbeats/phrases · **SFX:** music is the clock

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | Performance wide (bar 1) | 2.0s | beat cut | downbeat (+0.0s) | Cut ON the beat frame |
| 2 | Story: door opens | 2.0s | beat cut | downbeat (+0.0s) | Action starts on beat |
| 3 | Performance CU | 2.0s | beat cut | downbeat (+0.0s) | Alternate every bar |
| 4 | Story: running | 4.0s | beat cut | phrase end (+0.0s) | Two bars for movement |
| 5 | Chorus: all layers | 4.0s | beat cut | chorus hit (+0.0s) | Biggest image on biggest beat |

### E8 Vlog Jump-Cut — 12s example

**Scenario:** Daily vlog talking to camera; energy comes from removing dead air.  
**Rule:** Jump-cut every pause and breath; voice first, pops sparse or none.  
**Rhythm:** remove dead air · **SFX:** pops sparse, voice first

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | 'So today we...' | 2.2s | jump cut | none (—) | Start mid-energy |
| 2 | '...found this place' | 1.8s | jump cut | none (—) | Cut the thinking pause |
| 3 | B-roll of the place | 3.0s | hard cut | voice continues (L-cut) (+0.0s) | Voice bridges the cutaway |
| 4 | Back to face, punchline | 2.0s | jump cut | soft pop (+0.0s) | Pop only on the joke land |
| 5 | Outro + subscribe | 2.5s | jump cut | none (—) | End before energy drops |

### E9 Retention Editing — 30s example

**Scenario:** Short: hook in 5s, re-hook every ~15s, payoff last.  
**Rule:** New information constantly; whoosh peaks on cut, silence before payoff.  
**Rhythm:** hook 5-10s, re-hooks, new information · **SFX:** whoosh peaks on cut, silence before payoff

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | Hook: result first | 4.0s | hard cut | impact (+0.0s) | Show the end, promise the how |
| 2 | Setup in one line | 5.0s | hard cut | whoosh (-0.3s) | Whoosh starts before cut |
| 3 | Re-hook: 'but wait' | 6.0s | hard cut | riser (-1.0s) | Open a new loop |
| 4 | Build: steps fast | 10.0s | hard cuts | ticks on steps (+0.0s) | Visual change every 2-4s |
| 5 | Silence beat | 0.6s | hard cut | silence (+0.0s) | 300-600ms before payoff |
| 6 | Payoff reveal | 4.0s | hard cut | impact (+0.0s) | Payoff lands, then loop or end |

### E10 Talking-Head Educational — 22s example

**Scenario:** Educational talking head: teach one idea clearly.  
**Rule:** Visual change about every 4s; punch-in 110-120% for emphasis; B-roll proves claims.  
**Rhythm:** visual change ~4s, punch-in 110-120% · **SFX:** soft pops, voice first

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | Face: the claim | 5.0s | jump cut | none (—) | One idea per segment |
| 2 | B-roll: the thing itself | 4.0s | hard cut | voice over (L-cut) (+0.0s) | Show, do not just tell |
| 3 | Face punch-in 115% | 4.0s | jump cut | soft pop (+0.0s) | Scale change = emphasis |
| 4 | Diagram / screen | 5.0s | hard cut | tick on highlight (+0.0s) | Highlight syncs with word |
| 5 | Face: recap line | 4.0s | jump cut | none (—) | End on the takeaway |

### E11 Podcast Multicam — 27s example

**Scenario:** Two-host podcast, three cameras, cut on speaker and reaction.  
**Rule:** Minimum shot about 2s; reaction shots carry jokes; -16 LUFS podcast loudness.  
**Rhythm:** cut on speaker/reaction, min shot ~2s · **SFX:** -16/-14 LUFS

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | Wide: both hosts | 4.0s | hard cut | room tone (+0.0s) | Reset geography |
| 2 | CU host A speaking | 8.0s | hard cut | none (—) | Cut on sentence starts |
| 3 | CU host B reacting | 3.0s | hard cut | laugh natural (+0.0s) | Reaction while A continues (J/L) |
| 4 | CU host B answers | 8.0s | hard cut | none (—) | Audio leads by a few frames |
| 5 | Wide: segment close | 4.0s | hard cut | none (—) | Breathe before next topic |

### E12 Gaming Montage — 8s example

**Scenario:** Gaming montage: kills land on the beat.  
**Rule:** The kill frame IS the beat frame; impact on that exact frame, never late.  
**Rhythm:** kill frame is the beat frame · **SFX:** impact on kill frame

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | Setup: aim, tension | 2.0s | hard cut | riser short (-0.8s) | Build to the moment |
| 2 | Kill 1 on downbeat | 1.2s | beat cut | impact (+0.0s) | Impact on kill frame |
| 3 | Speed-ramp reposition | 1.0s | ramp | whoosh (-0.2s) | Fast between moments |
| 4 | Kill 2, bigger | 1.2s | beat cut | impact + bass (+0.0s) | Escalate hits |
| 5 | Final kill, slow-mo tail | 2.5s | ramp out | impact then reverb (+0.0s) | Let the last one ring |

### E13 Sports Highlight — 21s example

**Scenario:** Sports highlight: the goal, then why it was special.  
**Rule:** Full speed first for truth, replay to clarify; crowd sound is the score.  
**Rhythm:** full speed first, replay to clarify · **SFX:** crowd/impact natural

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | Build-up play, full speed | 6.0s | hard cut | crowd rising (+0.0s) | Real time, real tension |
| 2 | Goal moment | 3.0s | hard cut | crowd eruption (+0.0s) | Do not slow the truth first |
| 3 | Replay slow-mo angle 2 | 5.0s | dissolve | crowd ducked (+0.0s) | Replay explains technique |
| 4 | Player celebration CU | 4.0s | hard cut | crowd full (+0.0s) | Emotion after analysis |
| 5 | Score graphic out | 3.0s | hard cut | whistle (+0.0s) | Facts close the clip |

### E14 Travel Cinematic — 13s example

**Scenario:** Travel film: a city in 30 seconds of movement.  
**Rule:** 1-3s shots, at most two transition families, whoosh only on whips.  
**Rhythm:** 1-3s shots, max two transition families · **SFX:** whoosh on whip only

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | Aerial approach | 3.0s | fade in | ambience + music (+0.0s) | Establish scale |
| 2 | Street whip pan | 1.5s | whip | whoosh (-0.2s) | Whoosh peaks on the whip |
| 3 | Market details x3 | 3.0s | match cuts | natural sounds (+0.0s) | Match shapes between shots |
| 4 | Golden-hour wide | 3.0s | crossfade | music swell (+0.0s) | Slow down for beauty |
| 5 | Night lights, end card | 2.5s | crossfade | music tail (+0.0s) | End on the postcard |

### E15 Speed-Ramping — 9s example

**Scenario:** Action beat: slow into the moment, fast out of it.  
**Rule:** Ramp is the transition; sound pitch/riser follows the ramp curve.  
**Rhythm:** slow into moment, fast out · **SFX:** pitch/riser follows ramp

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | Run-up full speed | 2.0s | hard cut | footsteps (+0.0s) | Normal time first |
| 2 | Ramp down into jump | 2.5s | speed ramp | pitch drops (-0.5s) | Slow INTO the moment |
| 3 | Peak moment, slowest | 1.5s | continuous | near silence (+0.0s) | Hold the apex |
| 4 | Ramp up, landing | 1.0s | speed ramp | riser + impact (-0.4s) | Fast OUT, impact on land |
| 5 | Reaction, normal speed | 2.0s | hard cut | crowd (+0.0s) | Return to real time |

### E16 Match-Cut-Led — 12s example

**Scenario:** Match-cut chain: one shape hands over to the next scene.  
**Rule:** Graphic, action or sound matches carry the cut; align size and position.  
**Rhythm:** graphic/action/sound-bridge matches · **SFX:** sound bridge across match

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | Round window, train | 3.0s | hard cut | train rhythm (+0.0s) | Plant the shape |
| 2 | Round moon, night sky | 3.0s | match cut | sound bridge (-0.5s) | Same size, same screen spot |
| 3 | Round plate, dinner | 3.0s | match cut | clink on cut (+0.0s) | Scale matches, world changes |
| 4 | Eye CU opening | 2.5s | match cut | breath (+0.0s) | Final match lands the idea |

### E17 J/L-Cut Dialogue — 13s example

**Scenario:** Dialogue scene cut for performance, not coverage.  
**Rule:** Audio leads (J) or trails (L) by frames to 2s; dialogue continuity first.  
**Rhythm:** audio leads/trails by frames-2s · **SFX:** dialogue continuity first

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | A speaks on camera | 3.0s | hard cut | none (—) | Start sync |
| 2 | B listening, A continues (L) | 2.5s | split edit | A voice trails (+0.0s) | Reaction under the line |
| 3 | B answers, voice first (J) | 3.0s | split edit | B voice leads (-0.6s) | Hear B before seeing B |
| 4 | A reacts, B trails (L) | 2.5s | split edit | B voice trails (+0.0s) | Performance over coverage |
| 5 | Wide: scene button | 2.0s | hard cut | room tone (+0.0s) | Land the scene |

### E18 Split-Screen — 20s example

**Scenario:** Split-screen: two places, one moment (a phone call).  
**Rule:** Panels slide with intent; only one audio focus at a time.  
**Rhythm:** simultaneous spaces/actions · **SFX:** one audio focus at a time

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | Single: A dials | 3.0s | hard cut | dial tone (+0.0s) | Start in one world |
| 2 | Panel B slides in | 4.0s | panel slide | ring, then answer (+0.0s) | Split = connection made |
| 3 | Both react, A audio focus | 5.0s | continuous | A voice, B ducked (+0.0s) | One focus, other reacts |
| 4 | Focus swaps to B | 5.0s | panel resize | B voice (+0.0s) | Size follows attention |
| 5 | Panel B closes, A alone | 3.0s | panel slide out | call end beep (+0.0s) | Split closing = story beat |

### E19 Reaction / Commentary — 28s example

**Scenario:** Reaction/commentary: source video with your face and voice.  
**Rule:** Source stays sync-locked and credited; duck source about -10dB under you.  
**Rhythm:** sync-locked source, credit on screen · **SFX:** source ducked about -10dB

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | Hook: your take first | 4.0s | hard cut | none (—) | Opinion before footage |
| 2 | Source clip plays (PiP you) | 8.0s | hard cut | source -10dB (+0.0s) | Credit visible on screen |
| 3 | Pause source, you explain | 6.0s | hard cut | source muted (+0.0s) | Freeze frame is a tool |
| 4 | Source resumes to payoff | 6.0s | hard cut | source up briefly (+0.0s) | Let the moment land |
| 5 | Verdict to camera | 4.0s | hard cut | none (—) | End on your judgement |

### E20 ASMR / Slow Sensory — 88s example

**Scenario:** ASMR / slow sensory: rain on a window, tea being poured.  
**Rule:** 15-60s shots, 1-2s dissolves, no music or SFX, about -20 LUFS.  
**Rhythm:** 15-60s shots · **SFX:** no music/SFX, about -20 LUFS

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | Rain on window, wide | 25.0s | fade in | rain only (+0.0s) | Let ears settle |
| 2 | Pouring tea CU | 20.0s | dissolve 2s | pour, cup sounds (+0.0s) | Close mic, no sweetening |
| 3 | Steam rising, still | 18.0s | dissolve 2s | room tone (+0.0s) | Stillness is the content |
| 4 | Window again, darker | 25.0s | dissolve 2s | rain fades (+0.0s) | Bookend, then fade out |

