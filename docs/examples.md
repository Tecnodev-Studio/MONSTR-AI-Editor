# Worked examples for every style (M1-M20 + E1-E41)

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

## Editing examples E1-E41

![Editing examples E1-E41](assets/editing-examples-sheet.png)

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

### E21 Me & Bro Duo Character Edit — 11s example

**Scenario:** Two rival characters as 'me and bro' in a 12s Short.  
**Rule:** Alternate labelled singles, unite them under us:, end on dark aura clips; glitch slices on the beat.  
**Rhythm:** alternate me:/bro: singles, then us: composite · **SFX:** phonk beat hits on label swaps

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | me: character A shrugs | 1.8s | hard cut | beat hit (+0.0s) | Red me: label, same spot every time |
| 2 | bro: character B points | 1.2s | glitch slice | glitch zap (+0.0s) | Label swaps to bro:, colour stays red |
| 3 | me: A again, new clip | 1.5s | glitch slice | beat hit (+0.0s) | Alternate 0.6-1.8s singles |
| 4 | bro: B smiles | 1.2s | glitch slice | beat hit (+0.0s) | Keep faces large, centred |
| 5 | us: both cut out on black | 2.8s | mask zoom | riser (-1.0s) | Composite facing each other, label us: |
| 6 | Aura outro: dark clips fast | 2.5s | flash cut | impact hits (+0.0s) | Faster cuts, darker grade, end on face |

### E22 Anime Velocity / Glow Edit — 13s example

**Scenario:** Anime fighter edit built around one beat drop.  
**Rule:** Calm portrait, eye CU, then velocity ramp into impact on the drop; neon title and credit outro.  
**Rhythm:** slow build, explosive beat drops, eye close-ups · **SFX:** bass hit + whoosh on ramp peaks

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | Neon outlined title | 2.0s | fade in | synth riser (-1.5s) | Title is a graphic, not a caption |
| 2 | Portrait slow zoom | 3.0s | hard cut | music build (+0.0s) | Calm before the drop |
| 3 | Eye extreme CU | 1.5s | hard cut | silence beat (+0.0s) | Eye CU signals the drop |
| 4 | Action velocity ramp | 2.5s | speed ramp | bass hit (+0.0s) | 200% into 40% on impact frame |
| 5 | Flash + shake hits x3 | 2.0s | flash cut | impacts (+0.0s) | 2-3 frame flashes, shake decays |
| 6 | Edited-by credit card | 2.0s | hard cut | music tail (+0.0s) | Editor brand outro |

### E23 Slowed + Reverb Aura Edit — 10s example

**Scenario:** Flex/aura loop edit over a slowed + reverb track.  
**Rule:** Loop flex clips; flash frame or collage insert on every beat; one cold grade unifies sources.  
**Rhythm:** looped flex clips, collage inserts, beat flashes · **SFX:** slowed phonk, hits on flash frames

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | Car front, cold grade | 2.0s | flash cut | slowed kick (+0.0s) | Establish the flex world |
| 2 | Character poses | 2.0s | flash cut | kick + flash (+0.0s) | White flash frame on the beat |
| 3 | Money close-up insert | 1.5s | collage swap | kick (+0.0s) | Fake-collage insert as variation |
| 4 | Duo flex shot | 2.0s | flash cut | kick (+0.0s) | Name tag graphic appears |
| 5 | Loop point: car again | 2.0s | flash cut | kick (+0.0s) | Seamless loop, new insert next round |

### E24 Cinematic Character Aura Edit — 16s example

**Scenario:** Movie villain/hero aura edit around one quote.  
**Rule:** Quote is the spine; scenes darken and harden until the reveal lands on the key word.  
**Rhythm:** quote-led, dark scenes, power moments · **SFX:** deep braam / thunder under quote

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | Storm wide, quote starts | 4.0s | fade in | thunder low (+0.0s) | Voice leads, picture supports |
| 2 | Face in shadow | 3.0s | hard cut | braam soft (+0.0s) | Teal-dark grade throughout |
| 3 | B&W insert: arms spread | 3.0s | hard cut | quote rises (+0.0s) | B&W = power contrast |
| 4 | Helmet/face reveal | 2.5s | lightning flash | braam hit (+0.0s) | Reveal on the quote's key word |
| 5 | Emblem CU out | 3.0s | hard cut | reverb tail (+0.0s) | End on the symbol |

### E25 Motivational Quote Anime Edit — 20s example

**Scenario:** Motivational anime speech edit with glowing quote text.  
**Rule:** One clip per spoken phrase; glowing keywords sync to words; hold the payoff.  
**Rhythm:** speech phrases drive cuts, glowing quote text · **SFX:** music swells under speech, hits on keywords

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | Speech starts, walk shot | 4.0s | hard cut | music low (+0.0s) | Subtitle = glowing kinetic text |
| 2 | 'Best friends' phrase | 4.0s | hard cut | swell (-0.5s) | Keyword glows on the spoken word |
| 3 | Fight clip escalates | 5.0s | hard cut | hits under voice (+0.0s) | Clip intensity follows speech |
| 4 | 'The act of applause' line | 4.0s | hard cut | music peak (+0.0s) | Biggest text treatment |
| 5 | Payoff reaction held | 3.0s | dissolve | music resolves (+0.0s) | Hold 2-3s, let it land |

### E26 Funk AMV Duo Edit — 15s example

**Scenario:** Rival duo AMV over a Brazilian funk groove.  
**Rule:** Name-title introductions, alternate on groove bars, eye zoom before the drop.  
**Rhythm:** name titles, duo contrast, funk groove cuts · **SFX:** Brazilian funk beat is the clock

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | Duo question card | 3.0s | hard cut | funk intro (+0.0s) | Pose the duo premise |
| 2 | Name title: character A | 3.0s | beat cut | groove starts (+0.0s) | Signature clip + name graphic |
| 3 | Name title: character B | 3.0s | beat cut | groove (+0.0s) | Mirror the introduction |
| 4 | Eye CU zoom | 2.0s | zoom cut | riser (-0.8s) | Eye zoom = drop warning |
| 5 | Intercut both, faster | 4.0s | beat cuts | funk drop (+0.0s) | Cuts shorten to half-bars |

### E27 Historical Painting Funk Edit — 18s example

**Scenario:** Historical figure edit: paintings pulsing to funk.  
**Rule:** Framed artwork over its own blurred copy; scale/shake pulse on every kick; swap art per phrase.  
**Rhythm:** framed painting pulses on beat over blurred bg · **SFX:** funk loop, kick = zoom pulse

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | Meme context clip | 3.0s | hard cut | funk starts (+0.0s) | Hook with the joke/context |
| 2 | Painting framed, pulsing | 4.0s | loop cut | kick = zoom pulse (+0.0s) | White frame, blurred bg copy |
| 3 | Second artwork swap | 4.0s | loop cut | kick pulse (+0.0s) | Swap every 2-4 bars |
| 4 | Film still, shake heavier | 4.0s | loop cut | kick + shake (+0.0s) | Escalate shake on drop |
| 5 | Meme clip returns (loop) | 3.0s | loop cut | funk loop (+0.0s) | Loop point for replays |

### E28 Cinematic AMV Story Edit — 22s example

**Scenario:** Cinematic AMV: a hero's entrance as mini-story.  
**Rule:** Presents card, dialogue chapters in colour, withhold the hero until the entrance climax.  
**Rhythm:** dialogue scenes, colour chapters, slow build · **SFX:** score-led, dialogue ducked under music

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | 'X presents' title card | 3.0s | fade in | score starts (+0.0s) | Brand the edit like a film |
| 2 | Dialogue scene, blue chapter | 6.0s | dissolve | dialogue subtitled (+0.0s) | Subtitles carry the story |
| 3 | Tension scene, red chapter | 6.0s | match cut | score rises (+0.0s) | Colour = chapter change |
| 4 | Entrance reveal | 4.0s | hard cut | music peak hit (+0.0s) | Hero withheld until now |
| 5 | Logo outro | 2.5s | fade | score tail (+0.0s) | Editor logo closes |

### E29 Long-Form Fight AMV Edit — 51s example

**Scenario:** Long-form fight AMV with rounds structure.  
**Rule:** Intros, dialogue breathers, rounds, final-round card; impacts flash on landed hits.  
**Rhythm:** rounds structure, dialogue breaks, final-round card · **SFX:** impacts on hits, silence before final blow

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | Fighter intros + quotes | 10.0s | hard cut | dialogue (+0.0s) | Name/quote cards per fighter |
| 2 | Round 1 exchanges | 15.0s | hard cuts | impact flashes (+0.0s) | Flash on landed hits only |
| 3 | Dialogue breather | 8.0s | hard cut | music ducks (+0.0s) | Story beat between rounds |
| 4 | FINAL ROUND card | 2.0s | smash cut | braam (+0.0s) | Card resets stakes |
| 5 | Finishing sequence | 12.0s | hard cuts | silence then impact (-0.5s) | Silence before final blow |
| 6 | Thanks-for-watching outro | 4.0s | fade | music tail (+0.0s) | Credit + subscribe |

### E30 Game Loop Funk Edit — 27s example

**Scenario:** Game character loop edit over slowed funk.  
**Rule:** Seamless gameplay loop; each repeat adds an effect layer synced to the beat.  
**Rhythm:** gameplay loops repeat with escalating effects · **SFX:** slowed funk loop drives effect swaps

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | Clean gameplay loop | 6.0s | loop cut | funk loop (+0.0s) | Loop must cut seamlessly |
| 2 | Neon outline version | 6.0s | flash cut | kick (+0.0s) | Effect layer 1: glow outline |
| 3 | Emblem/heart insert | 3.0s | hard cut | bass hit (+0.0s) | Insert breaks the loop visually |
| 4 | Inverted colours + shake | 6.0s | flash cut | kick + shake (+0.0s) | Escalate per repeat |
| 5 | Clean loop returns | 6.0s | loop cut | funk resolves (+0.0s) | Bookend for replay loop |

### E31 Manga Panel Dark Edit — 13s example

**Scenario:** Dark manga-panel edit with selective red.  
**Rule:** B&W panels, blur-whip + shake between them, colour only on the accent; slam = bass hit.  
**Rhythm:** B&W panels, red-accent eyes, violent shake · **SFX:** dark phonk, hits on panel slams

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | Wide manga panel push-in | 3.0s | fade in | dark phonk (+0.0s) | B&W only, vignette |
| 2 | Face CU, red eyes | 2.5s | blur whip | bass hit (+0.0s) | Red accent lands with the hit |
| 3 | Panel slam x2 | 2.0s | shake cut | impacts (+0.0s) | Shake decays after slam |
| 4 | Silhouette wide panel | 3.0s | blur whip | phonk groove (+0.0s) | Alternate wide / CU rhythm |
| 5 | Final face, red flare | 2.5s | shake cut | final hit (+0.0s) | End on the accent |

### E32 Cinematic Football Edit — 22s example

**Scenario:** World Cup moments as a cinematic anthem edit.  
**Rule:** Faces, crowd, goals full-speed then slow replay; anthem carries the emotion.  
**Rhythm:** match moments build to goals, crowd peaks · **SFX:** anthem track, crowd under music

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | Player face CU, anthem starts | 4.0s | fade in | anthem + crowd (+0.0s) | Emotion before action |
| 2 | Crowd wave wide | 3.0s | hard cut | crowd swell (+0.0s) | Scale of the moment |
| 3 | Goal full speed | 4.0s | hard cut | crowd eruption (+0.0s) | Truth first, no slow-mo yet |
| 4 | Slow-mo replay, lyric peak | 5.0s | dissolve | anthem peak (+0.0s) | Replay = feeling |
| 5 | Celebration montage | 6.0s | hard cuts | anthem chorus (+0.0s) | Faces and flags, warm grade |

### E33 Car Phonk Edit — 14s example

**Scenario:** Car phonk edit: rolling shots and detail close-ups.  
**Rule:** Low angles, cut on phonk kicks, dark grade, one accent colour.  
**Rhythm:** rolling shots, detail CUs, phonk groove · **SFX:** phonk kick = cut, engine under

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | Front 3/4 rolling low | 3.0s | hard cut | phonk kick (+0.0s) | Hero angle first |
| 2 | Wheel close-up rolling | 2.0s | beat cut | kick (+0.0s) | Detail CU on the kick |
| 3 | Rear light CU, tunnel | 2.5s | whip | kick + engine (+0.0s) | Whip between angles |
| 4 | Side tracking shot | 3.0s | beat cut | groove (+0.0s) | Keep direction consistent |
| 5 | Night finale, lights flare | 3.5s | hard cut | phonk drop (+0.0s) | Darkest grade, accent paint pops |

### E34 Sad Multifandom Edit — 30s example

**Scenario:** Sad multifandom: many shows, one emotion.  
**Rule:** Desaturated grade unifies sources; dialogue fragments small under the song.  
**Rhythm:** many fandoms, one emotion, dialogue fragments · **SFX:** sad song, dialogue ducked low

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | Couple scene, desaturated | 6.0s | fade in | sad song (+0.0s) | Emotion, not plot |
| 2 | Dialogue fragment subtitle | 5.0s | dissolve | voice ducked (+0.0s) | Small centred subtitle |
| 3 | Different fandom, same feeling | 6.0s | dissolve | song verse (+0.0s) | Grade makes it one film |
| 4 | Chorus: harder cuts | 8.0s | hard cuts | song chorus (+0.0s) | Cuts land on lyric lines |
| 5 | Final face, fade out | 5.0s | dissolve | song tail (+0.0s) | End on feeling |

### E35 Typography Lyrics Edit — 12s example

**Scenario:** Typography lyrics edit on black.  
**Rule:** Words are the picture: scale, rotate, tile and slam with the singing.  
**Rhythm:** words are the picture, scale/rotation per phrase · **SFX:** lyric timing is the clock

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | First words small, centred | 2.0s | hard cut | lyric starts (+0.0s) | Start minimal |
| 2 | Keyword slams huge | 1.5s | type slam | vocal hit (+0.0s) | Scale = emphasis |
| 3 | Repeated word tiles screen | 2.5s | tile cut | repetition in lyric (+0.0s) | Tiling shows the loop |
| 4 | Words rotate/stack | 3.0s | kinetic cut | phrase rhythm (+0.0s) | Rotation follows melody |
| 5 | Final line, accent colour | 2.5s | hard cut | last note (+0.0s) | One accent colour only |

### E36 Velocity Dance Edit — 8s example

**Scenario:** Velocity edit over a dance track.  
**Rule:** Slow push, whip-zoom out on the beat, cut mid-motion matching direction.  
**Rhythm:** scenes ramp in/out on dance beat, counters · **SFX:** dance track, ramps on beats

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | Scene slow push 40% | 2.0s | hard cut | dance beat (+0.0s) | Start slow |
| 2 | Ramp to 200% zoom out | 1.0s | velocity ramp | beat hit (+0.0s) | Ramp peaks on beat |
| 3 | Next scene, same direction | 2.0s | match-motion cut | beat (+0.0s) | Cut mid-motion |
| 4 | Counter graphic flash | 1.5s | flash cut | accent hit (+0.0s) | Numbers as accent only |
| 5 | Final ramp + freeze | 2.0s | ramp to freeze | last beat (+0.0s) | Freeze on the pose |

### E37 Sad Anime AMV Edit — 18s example

**Scenario:** Sad anime AMV with glowing subtitle lines.  
**Rule:** Blue grade, quiet scenes, dissolves; hard cut only at the climax word.  
**Rhythm:** emotional scenes, subtitle lines, blue grade · **SFX:** ballad, lines land on lyric

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | Girl by window, blue grade | 5.0s | fade in | ballad (+0.0s) | Quiet opening |
| 2 | Glowing subtitle line | 4.0s | dissolve | lyric line (+0.0s) | Text glows, centred low |
| 3 | Hands/object symbolic CU | 4.0s | dissolve | ballad verse (+0.0s) | Objects carry emotion |
| 4 | Climax word card | 2.5s | hard cut | music peak (+0.0s) | Only hard cut in the edit |
| 5 | Emblem fade out | 3.0s | dissolve | tail (+0.0s) | Logo/emblem closes |

### E38 It's Just A Movie Sad Edit — 34s example

**Scenario:** It's just a movie: iconic sad scenes chained.  
**Rule:** Restraint: longer scenes, tiny subtitles, no effects.  
**Rhythm:** iconic sad scenes chain, tiny subtitles · **SFX:** piano/sad song, dialogue fragments

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | Famous sad scene plays | 7.0s | fade in | piano song (+0.0s) | Let it play, no zoom |
| 2 | Tiny subtitle fragment | 6.0s | dissolve | dialogue low (+0.0s) | Subtitle small, centred |
| 3 | Next film, same emotion | 7.0s | hard cut | song continues (+0.0s) | Escalate by scene choice |
| 4 | Peak scene, tears | 8.0s | dissolve | song peak (+0.0s) | Longest hold at peak |
| 5 | Quiet final scene | 6.0s | fade out | song tail (+0.0s) | End quietly |

### E39 Jumpstyle Phonk Anime Edit — 7s example

**Scenario:** Jumpstyle phonk anime edit, very fast cutting.  
**Rule:** Cut on every kick; anime/manga/B&W alternate; flash under 3/sec.  
**Rhythm:** very fast cuts, manga+anime mix, purple grade · **SFX:** jumpstyle kicks, hit = flash

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | Eye CU, purple grade | 1.5s | hard cut | jumpstyle intro (+0.0s) | Eye before drop |
| 2 | Anime action frame | 1.0s | flash cut | kick + flash (+0.0s) | Flash on strongest kick |
| 3 | Manga panel B&W | 1.0s | shake cut | kick (+0.0s) | Alternate sources fast |
| 4 | Shake hits x4 | 2.0s | shake cuts | kicks (+0.0s) | Shake decays fast |
| 5 | Final pose, white flash | 1.5s | flash cut | final kick (+0.0s) | End on pose |

### E40 Edit Audio Visualizer — 32s example

**Scenario:** Edit-audio video: the audio is the product.  
**Rule:** One seamless loop visual, fixed title card, accents pulse on beats.  
**Rhythm:** one looping visual, title card, audio is product · **SFX:** slowed edit audio, loop seamless

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | Loop visual + title card | 8.0s | fade in | slowed audio starts (+0.0s) | Title fixed, readable |
| 2 | Loop repeats, pulse accent | 8.0s | loop cut | beat pulse (+0.0s) | Seamless loop point |
| 3 | Lightning/line accent | 8.0s | loop cut | accent hit (+0.0s) | Accent only, no new scene |
| 4 | Loop continues to end | 8.0s | loop cut | audio loop (+0.0s) | Credit original song |

### E41 Surreal Cars-in-Space Edit — 26s example

**Scenario:** Surreal cars floating in space.  
**Rule:** Slow drift composites, rim light, dissolves, sparse cuts.  
**Rhythm:** cars floating in space, slow drift, dark · **SFX:** slowed ambient/phonk, sparse hits

| # | Shot | Length | Transition in | SFX (offset) | Why |
|---|---|---|---|---|---|
| 1 | Car over Earth, slow drift | 6.0s | fade in | slowed ambient (+0.0s) | Dreamlike pacing |
| 2 | Wheel/detail in space | 5.0s | dissolve | sparse hit (+0.0s) | Rim light sells composite |
| 3 | Second car, asteroid field | 6.0s | dissolve | ambient (+0.0s) | Dissolve, never hard cut |
| 4 | Logo emblem insert | 3.0s | dissolve | soft hit (+0.0s) | Emblem as chapter mark |
| 5 | Final car silhouette | 6.0s | fade out | tail (+0.0s) | End on silhouette |

