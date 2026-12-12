# MONSTR AI Editor — 20 Professional Video Editing Styles

This is the editing library of **MONSTR AI Editor**: 20 real, established
video-editing (montage) styles used professionally in film, TV, YouTube,
advertising, sports, gaming and documentary. No style here was invented for
this project: each entry names the style's origin and professional use and
links its sources, then teaches the decisions an editor actually makes —
cutting rhythm and shot lengths, **when and why to place each transition**
(and when a hard cut is the correct answer), **when and why to place sound
effects, music cues and silence** relative to the picture, plus a concrete
programmatic recipe (shot ranges, transition frames, audio lead/lag in ms,
zoom percentages, silence thresholds, loudness targets) and QC checks.

This library is separate from the 20 motion-graphics design styles in
`docs/styles.md`. A finished video usually combines **one editing style**
(how footage/scenes are cut and sounded) with **one motion-graphics style**
(how graphic elements look and move).

## How an agent must use this library

1. **Pick one primary editing style** from the comparison table at the end,
   based on format, platform, audience and material. Name it in the project
   notes with a one-sentence justification.
2. **Default to the hard cut.** In professional editing the hard cut carries
   the overwhelming majority of joins. A transition is a punctuation mark
   with a meaning (time passing, memory, chapter change, impact, comedy);
   use the transition decision table below, and never decorate a join that
   has no meaning to add.
3. **Sound leads or lands, never trails.** Whoosh peaks sit on the cut,
   impacts land exactly on the impact frame, risers end dead at the reveal,
   and deliberate silence before a payoff is a sound decision too. Use the
   sound-effects placement table below.
4. **Pacing is information, not cut speed.** Cut when the viewer has received
   the shot's information or when the next piece of information must arrive;
   re-hook at planned intervals in long formats.
5. **Run the style's QC checks** (sync, loudness, caption timing, flash
   safety) before delivery.

## General decision section

### A. Transition decision table

| Situation | Transition | Duration | Accompanying SFX | Why / avoid |
|---|---|---|---|---|
| Same scene, continuous time/space; dialogue angle change; action continues | **Hard cut** (on action / on blink / mid-gesture) | 0 frames | None, or room-tone continuity | Default; invisible. Dissolve here falsely implies time passed [Lumira; VideoEditor.work] |
| Next speaker/scene should be anticipated; new location sound | **J-cut** (audio leads) | Audio lead 4–15 frames dialogue; 0.5–2 s scene change | Incoming ambience/voice itself | Pulls viewer forward [Boris FX; Soundstripe] |
| Reaction matters; outgoing line/emotion should linger | **L-cut** (audio lags) | Audio tail 4–30 frames; up to full line over B-roll | Outgoing voice over new picture | Holds emotion, shows listener [DFI J/L guide] |
| Time passes (hours/days), memory, dream, conceptual link | **Dissolve / cross-dissolve** | 12–48 frames (0.5–2 s); <8 frames reads as mistake | Soft whoosh/air, music phrase change; peak mid-dissolve | Overlap = related/elapsed time [GenVidAtlas; Lumira] |
| Chapter/act boundary, end of day, major section | **Fade/dip to black** (white = memory/obliteration) | 12–24 frames each side + 6–24 frames black hold | Music resolves or stops; silence beat | Black = ending/beginning [GenVidAtlas] |
| Two shots share shape/motion/colour/sound | **Match cut** (hard, occasionally dissolve) | 0 frames (dissolve 12–24 f for time jump) | Sound bridge or impact on cut if reveal | Metaphor/time compression [StudioBinder] |
| Same framing, time removed (vlog, comedy, New Wave) | **Jump cut** | 0 frames; remove ≥0.3 s to read intentional | Usually none; pop only in social/retention | Visible by design; hide with punch-in if not wanted |
| Shock/comedy contrast (calm→chaos) | **Smash cut** | 0 frames | Sudden loud sound or sudden silence on cut | Surprise is the point |
| Fast lateral camera move both sides, same direction | **Whip pan** | 6–16 frames blur; cut at peak blur | Sharp whoosh peaking on cut frame | Only if both shots move same direction [Insta360; Anukalp] |
| Reveal / hero / title / stat | Hard cut + **punch-in zoom** 110–130% | Zoom 3–6 frames or instant | Impact/hit exactly on cut; riser ending at cut | Punctuation, not decoration |
| Parallel action, phone call, before/after, comparison | **Split-screen / PiP** | Panels slide 8–15 frames or hard in | One audio bed only; duck the non-focus panel −10 dB | Simultaneity [DFI Split Screen] |
| Playful/graphic register only (kids, pastiche, sports replay) | **Wipe / dip-to-white** | Wipe 6–24 f; replay dip 8–12 f | Whoosh straddling | Dates serious work; avoid as default [Lumira] |
| Anything else / unsure | **Hard cut** | 0 | None | Plainest transition that carries meaning wins |

### B. Sound-effects placement table

| Event | SFX type | Timing offset vs visual | Volume guidance |
|---|---|---|---|
| Moving transition (slide/wipe/zoom/whip) | Whoosh/swish | Start 100–500 ms **before** cut so loudest point (median ≈160 ms into file) lands **on** cut; tail 100–300 ms after [Igly measured data; Zella] | ≈6 dB below dialogue; felt, not noticed |
| Hard cut to reveal/title/punch-in | Impact/hit/sub-drop | Transient **exactly on** cut frame; start 0–2 frames early max (50 ms early already reads sloppy) [Zella] | Peak −12…−6 dBFS in trailers/ads; −18…−12 dialogue edits |
| Build to reveal/drop | Riser / reverse swell | Ends **dead at** reveal frame; length 0.8–1.5 s social, 1.2–4 s trailer | Starts −24 dB rel. peak, swells to −6 dB; abrupt stop is the effect |
| Text/callout/sticker appears | Pop/click | Start **on** first frame of text (peak ≈20 ms in) | −18…−12 dBFS; max 1 SFX / 2 s in dialogue edits |
| Section/chapter change | Deep whoosh + soft impact | Whoosh starts 0.5–0.8 s before; impact on new section's first frame | Slightly louder than local whoosh (+3 dB) |
| Slow-motion begins | Low boom / pitched-down whoosh | On first slowed frame | −12 dBFS peak; duck music 3 dB under it |
| Speed-up / ramp snap-back | Accelerating whoosh | Straddles ramp; peak at fastest frame | Match energy of move |
| Joke/punchline (social) | Silence, then pop/record-scratch (sparingly) | 300–600 ms silence **before** payoff line/reveal | Silence is the SFX; do not fill |
| New scene anticipation | J-cut ambience (crowd, traffic, music) | Starts 0.5–2 s before picture | Fade in over lead; reach full level at picture cut |
| Emotional line ends | L-cut tail + room tone | Voice/ambience continues 0.3–2 s over next shot | Keep room tone −35…−45 dBFS under cuts to avoid holes |
| Kill/goal/big play | Game/crowd sound + impact | Kill sound pinned to muzzle-flash/contact frame; impact on same frame | Crowd/commentary above music; music duck −8…−12 dB |
| ASMR trigger | None added | Join only on silence/trigger start; audio crossfade ≥40–60 ms | No music/SFX; master ≈−20 LUFS, −3 dBTP |
| Logo/end card | Stinger/logo hit | Hit on logo lock-up frame; tail rings into black | Once per video, at end (or top) |

**Density rule:** sound the cuts that matter (section changes, reveals, punch-ins), not every cut; in a video cutting every 4–5 s, sounding every join turns the mix into percussion [Zella]. Less is more: 2–3 well-placed SFX beat 20 random ones.

---

## The 20 core styles (E1-E20)

### 1. Classical Continuity Editing (Hollywood / invisible editing)
- **Aliases:** continuity system, invisible editing. **Origin/use:** dominant Hollywood narrative system; keeps space/time/action consistent so cuts go unnoticed [Descript]. Modern feature ASL ≈4.3 s (1990–2015) vs 10.5 s (1930–55); action ≈3.5 s, drama ≈5 s [Cutting 2016 via Bransford].
- **Rhythm:** establishing wide → medium → close-ups as emotion rises; cut **on action** (mid-gesture), on eyeline, on dialogue turns (often slightly before/after line end via J/L). Pacing curve follows scene tension, not a metronome.
- **Transitions:** hard cuts ~99% of joins in sampled Hollywood films; dissolve/fade only for time/chapter. Never dissolve inside continuous action.
- **Sound:** production dialogue + room tone continuous across cuts; J/L split edits; score enters on scene turns, ducked under dialogue; silence before revelations.
- **Camera/text:** 180° rule (stay one side of axis), 30° rule (angle/size must change clearly or it reads as jump cut), eyeline match, match-on-action, screen direction preserved [Descript; StudioBinder via MobenProd].
- **Use/avoid:** narrative film/TV, drama, any story clarity job. Avoid when energy/retention or deliberate disorientation is the brief.
- **Recipe:** ASL target 3.5–6 s (drama 5–8, action 1.5–3.5); cut point = action peak ±2 frames, prefer 1–3 frames of motion overlap; dialogue J/L offset 4–12 frames; dissolve 18–36 f only at time jumps; loudness −24 LUFS film / −23 broadcast / −14 online; music −20 dB under dialogue.
- **Mistakes/QC:** crossing the line, <30° angle change, cutting at rest instead of mid-motion, mismatched eyelines/props; QC: mute test (geography still clear?), flip test for screen direction.
- **Sources:** https://www.descript.com/blog/article/the-importance-of-continuity-editing-in-film-and-video · https://www.bransfordmedia.com/research/are-videos-cutting-faster/ · https://mobenprod.com/en/blog/montage-invisible-video-professionnelle/

### 2. Soviet Montage (Eisenstein)
- **Aliases:** montage theory, dialectical/intellectual montage. **Origin/use:** 1920s USSR — Eisenstein, Kuleshov, Pudovkin, Vertov; meaning from collision of shots, opposite of continuity [PremiumBeat; FilmDaft]. Five methods (1929): metric (fixed frame lengths), rhythmic (movement within frame), tonal (mood/light), overtonal (all combined), intellectual (idea from juxtaposition).
- **Rhythm:** metric = metronomic shot lengths that shorten to raise tension; rhythmic = cut against/within movement (Odessa Steps boots); tonal = longer mood shots. Curve: acceleration toward a climax of collisions.
- **Transitions:** hard cuts only — the cut *is* the meaning. No dissolves (they soften collision). Graphic/symbolic juxtapositions (lion statues, gods→machine in *October*).
- **Sound:** originally silent/live score; modern use: percussive hits on collisions, contrapuntal sound (Eisenstein's sound manifesto idea), silence before intellectual punch.
- **Camera/text:** symbolic inserts, crowds as hero, low angles, typage faces; no captions needed — image pairs argue.
- **Use/avoid:** propaganda/essay film, music videos, trailers, ads wanting an idea in 2 shots. Avoid for spatial clarity or gentle emotion.
- **Recipe:** metric sequences: shot lengths e.g. 48→36→24→18→12 frames at 24 fps; intellectual pair: hold A 1.5–3 s, B 1–2 s, hard cut, optional impact on B's first frame at −12 dBFS; Kuleshov test: same face + 3 contexts.
- **Mistakes/QC:** random "arty" juxtaposition with no readable third meaning; QC: can a viewer state the idea A+B creates in one sentence?
- **Sources:** https://www.premiumbeat.com/blog/soviet-montage-theory-types/ · https://filmdaft.com/what-is-soviet-montage-theory-meaning-origin-examples/ · https://fiveable.me/film-history-and-form/unit-10/eisensteins-theories-montage/study-guide/cl6nbp8Pq3pBpy9r

### 3. French New Wave Jump-Cut Style
- **Aliases:** Nouvelle Vague discontinuous editing. **Origin/use:** Godard *Breathless* (1960), editor Cécile Decugis; scenes shortened from within, cuts left visible against Hollywood invisibility [ParisAtlas; InsightCrunch]. Handheld location shooting, improvised dialogue.
- **Rhythm:** irregular, nervous; dead time snipped inside a continuous framing so subject/background jump forward; long loose scenes punctuated by bursts of jump cuts (car sequence).
- **Transitions:** jump cut as signature; also direct address, freeze, abrupt scene exits. Hard cut is the only transition; dissolves would betray the aesthetic.
- **Sound:** location sound, jazz score entering/leaving abruptly, dialogue continuing over jumps; sound often smoother than picture.
- **Camera/text:** handheld, real streets, available light, actors glance at lens; minimal graphics.
- **Use/avoid:** indie/arthouse, fashion, music video, youthful brand films. Avoid corporate/trust or instructional content.
- **Recipe:** remove 0.5–4 s from middle of same-framing takes, keep framing identical (that's what makes it read); cluster 3–8 jumps in a sequence then a long take for contrast; no punch-in compensation; keep audio continuous or jump it too for extra rupture.
- **Mistakes/QC:** accidental-looking single jump (commit to a pattern); jump so small (<0.3 s) it reads as error.
- **Sources:** https://parisatlas.com/works/breathless-1960 · https://insightcrunch.com/2022/04/01/breathless-godard-french-new-wave/ · https://www.republicofcinema.com/world-cinema/what-was-the-french-new-wave-in-cinema-republic-of-cinema

### 4. Documentary Observational / Cinéma Vérité / Direct Cinema
- **Aliases:** fly-on-the-wall, observational mode (Bill Nichols). **Origin/use:** France 1960–61 (Rouch/Morin *Chronicle of a Summer*); US direct cinema (Drew, Leacock, Pennebaker, Maysles, Wiseman, *Primary* 1960) enabled by lightweight sync-sound kit [MasterClass; Wikipedia]. Vérité admits/provokes with camera; direct cinema observes without intervening.
- **Rhythm:** long takes, scenes play in near-real time; story found in edit from months of footage; ASL often 8–30 s+. Cut on completed behaviour/micro-beats, not on lines.
- **Transitions:** hard cuts between scenes; occasional fade for day/chapter. No coverage-style cutaways that fake simultaneity (ethics).
- **Sound:** sync location sound only; typically no narration, no added music, no interviews (direct cinema); ambience is the score.
- **Camera/text:** handheld 16mm heritage, available light, non-actors, everyday situations; minimal lower-thirds.
- **Use/avoid:** observational docs, reality formats descended from it. Avoid when argument/explanation must be explicit (use expository/essay mode instead).
- **Recipe:** preserve takes ≥8 s; trim only dead heads/tails; join scenes on ambience J-cut 0.5–1.5 s; loudness −23/−14 LUFS by platform but keep dynamics (LRA 10–18 LU); no SFX, no ducking tricks.
- **Mistakes/QC:** adding music to manufacture emotion, compressing time misleadingly, cutting reactions from other moments; QC: could the subject recognise the event as it happened?
- **Sources:** https://www.masterclass.com/articles/what-is-cinema-verite-in-filmmaking · https://en.wikipedia.org/wiki/Cinema_v%C3%A9rit%C3%A9 · https://www.dfirentals.com/news/what-is-cinema-verite-direct-cinema-you-can-see-everything

### 5. News Package Editing (broadcast PKG)
- **Aliases:** VO/SOT/PKG, anchored package. **Origin/use:** TV newsrooms; pre-recorded correspondent story inside a rundown, typically 90 s–3 min [NBCU Academy; Journalism University].
- **Rhythm:** nat-sound/SOT hook → reporter track (VO) over B-roll sequences → SOT (soundbite) → VO → SOT → stand-up → sig-out. B-roll shots 2–4 s; SOTs 8–15 s, one idea each.
- **Transitions:** hard cuts; dissolve only for time/place change or archive; graphics wipe in news branding packages.
- **Sound:** track carries facts, SOT carries feeling, NATs (natural sound) raised in pauses between track lines ("let nat sound breathe" 1–2 s); no music in hard news.
- **Camera/text:** sequences (wide→medium→close) not random B-roll; lower-third name+role on first SOT appearance; stand-up bridges locations/time.
- **Use/avoid:** news, corporate/reportage, explainer journalism. Avoid for entertainment pacing or opinion-led pieces without balance.
- **Recipe:** build spine first (track+SOT audio), then cover with B-roll; never narrate what's already visible; J-cut SOT audio 6–12 frames under VO tail; nat-sound bumps +6–10 dB for 1–2 s at pauses; −23 LUFS broadcast.
- **Mistakes/QC:** wallpaper B-roll unrelated to track, SOT repeating track, missing lower-third, wrong name spelling; QC against rundown TRT/outcue.
- **Sources:** https://nbcuacademy.com/news-rundown-terms-lingo/ · https://editin.app/guides/news-package · https://journalism.university/broadcast-and-online-journalism/producing-engaging-tv-news-programmes/

### 6. Trailer Editing
- **Aliases:** theatrical trailer / teaser / promo. **Origin/use:** studio marketing; abridged three-act structure selling feeling, hiding plot [CinematicsFX; MotifKit].
- **Rhythm:** Act 1 setup (holds 3–5 s, sparse dialogue) → Act 2 conflict/build (2–3 s) → stop-down (silence/one line) → Act 3 montage barrage (0.5–1.2 s on beats) → title on hit → button joke/scare → date. Teaser 30–60 s, trailer 90–150 s.
- **Transitions:** hard cuts + dip-to-black between acts; flash-white on hits sparingly; copy cards 1.5–2.5 s between acts. No decorative wipes.
- **Sound:** music is structure — drone/pulse Act 1, ostinato+braams Act 2, everything + key lift Act 3; risers into hits, braam/impact on title cards, 0.5–1 s near-silence before big hit; dialogue placed in music gaps, lines end on hits.
- **Camera/text:** biggest images saved for Act 3; text = copy cards + title only, no captions.
- **Use/avoid:** films/games/launches/events. Avoid explaining plot or using resolution shots.
- **Recipe:** cut on downbeats/phrase changes; riser start = hit −1.2 s (short) or −4 s (long), peak exactly on hit frame; braam peak −6…−3 dBFS; dialogue duck music 6–10 dB only under lines; −14 LUFS online, check −23 broadcast version.
- **Mistakes/QC:** cutting on every beat for long stretches, 20 hits in 15 s becoming noise (alternate sub/mid frequency), spoiling third act.
- **Sources:** https://cinematicsfx.com/guides/how-to-sound-design-a-movie-trailer/ · https://motifkit.com/how-to-write-a-trailer-cue-for-tv/

### 7. Music-Video Rhythmic / Beat Editing
- **Aliases:** beat-sync editing, cutting to the beat. **Origin/use:** MTV era → all music-led short form. Tempo grid: 1 beat = 60/BPM s; 4/4 bar = 240/BPM s (120 BPM → beat 0.5 s, bar 2 s) [Muvora].
- **Rhythm:** cut on **downbeats/phrases** (2/4/8 beats), not every beat. Shot length by section: intro 2–4 bars, verse 2 bars, pre-chorus 1–2 bars shortening, chorus 1 bar, drop ½–1 bar with strongest image, bridge longer, outro 2–4 bars [Muvora].
- **Transitions:** hard cuts on beat; whip/zoom/flash on accents; match cuts on lyric images; speed ramps into drop.
- **Sound:** song is master clock; added SFX only as accents synced to transients; lyric word = cut trigger for narrative videos.
- **Camera/text:** performance + narrative/B-roll intercut; scale change each cut (wide↔close) so beat cuts read.
- **Use/avoid:** music videos, dance, fashion, montage ads. Avoid dialogue-led content (beat grid fights speech).
- **Recipe:** detect BPM+first downbeat; frames_per_beat=(60/BPM)×fps; snap cuts to nearest downbeat ±1 frame; biggest visual exactly on drop frame; eighth-note accents (½ beat) max in bursts.
- **Mistakes/QC:** cutting every beat throughout (frantic), cuts 2–3 frames off beat (reads as slip); QC: waveform transient vs cut frame alignment.
- **Sources:** https://www.muvora.ai/guides/how-to-edit-a-music-video-to-the-beat · https://theorigin.video/use-cases/beat-sync

### 8. Vlog Jump-Cut Editing
- **Aliases:** vlogging jump cut, direct-address monologue editing. **Origin/use:** early YouTube; jump cut became inherent vlog convention for stringing best parts of a performance [First Monday]; Casey Neistat template: story-first, music-driven, whip pans, jump cuts [In Depth Cine; ScriptCut].
- **Rhythm:** sentences butt-joined, pauses/breaths removed; talking segments alternate with B-roll/activity; music sections pace montages. ASL 2–6 s talking, 0.8–2 s montage.
- **Transitions:** jump cut (same framing), whip/swish pan between locations (cut at peak blur), match cut gags; hard cuts elsewhere.
- **Sound:** voice continuous and tight; music bed ducked under speech, full in montages; natural sound for activity beats.
- **Camera/text:** direct address to lens, handheld/selfie, simple text overlays for names/places; show-don't-tell inserts.
- **Use/avoid:** personal vlogs, creator diary, behind-scenes. Avoid formal interviews or where pauses carry emotion.
- **Recipe:** silence trim: remove gaps >0.35–0.5 s, keep 80–150 ms breath before sentences; cut early on predictable sentence tails ("cut-off" style) only if meaning survives; whip transition 8–14 frames; music −20 dB under voice, −14 LUFS master.
- **Mistakes/QC:** removing all breaths (robotic), jump cuts hiding continuity errors that confuse place/time; QC transcript-first story check.
- **Sources:** https://firstmonday.org/ojs/index.php/fm/article/download/10547/11266/83223 · https://www.indepthcine.com/videos/casey-neistat · https://scriptcut.io/blog/how-to-edit-a-vlog

### 9. Retention Editing (high-retention YouTube)
- **Aliases:** MrBeast-style editing (descriptive, not endorsed). **Origin/use:** large entertainment YouTube; edit judged by audience-retention curve [Azelify]. Key correction from sources: pacing = **new information rate**, not raw cut speed; MrBeast's leaked doc stresses first 60 s and re-engagement at ~3 and ~6 min, and in 2024 he publicly slowed pacing and views rose [MarkStudios; Azelify].
- **Rhythm:** hook confirms title/thumbnail promise in first 5–10 s; intro <45 s; shots commonly 2–3 s in high-energy form but vary with breathers; planned re-hooks/stakes raises every 60–180 s; payoff then end fast (no long outro).
- **Transitions:** hard cuts, punch-ins, pattern interrupts (zoom, B-roll, graphic, sound) — each must add information; whoosh/riser only on section/reveal.
- **Sound:** SFX on beats/reveals (whoosh on cuts that matter, riser before reveal, hit when number appears), music changes per section, 0.5 s silence before payoff [MarkStudios].
- **Camera/text:** big simple captions 1–3 words, key words emphasised; stakes object/timer on screen; first shot matches thumbnail.
- **Use/avoid:** challenge/entertainment/education at scale. Avoid copying hyper-fast cuts onto slow-burn or trust-based content — repetition hurts retention more than slow cuts [Azelify/Joos].
- **Recipe:** visual change every 3–5 s max in hook, 5–10 s body if information density high; silence trim >0.3 s; caption lead −2 frames vs word; SFX ≤1 per 2 s, −6 dB rel. voice; −14 LUFS.
- **Mistakes/QC:** cuts without new info, hook betraying title, no re-hook before midpoint; QC retention graph cliffs = bad cuts/betrayed loop.
- **Sources:** https://azelify.com/blog/editing-styles/retention-editing · https://www.markstudios.com/guide · https://claudefreeskills.com/blog/mrbeast-editing-style/

### 10. Talking-Head Educational Editing
- **Aliases:** explainer/tutorial talking head, Hormozi-style captions (variant). **Origin/use:** YouTube/TikTok education & business creators.
- **Rhythm:** trim dead air first, then visual change ≈every 4 s (pattern interrupt); OpusClip analysis cited: interrupt every 4 s ≈58% vs 41% retention static [Monty]. B-roll 1–3 s when a concrete noun/number is named.
- **Transitions:** jump cuts after trim; punch-in zoom to hide jarring jump and mark key lines; B-roll hard in/out (or 2-frame crossfade in short-form).
- **Sound:** voice first; music ≈20 dB under voice; pop on text/stat, whoosh only on section change.
- **Camera/text:** shoot 4K for 1080p export to allow punch-ins; alternate 100% / 110–120% framing (don't stack zooms); captions word-by-word or phrase, stressed word coloured; B-roll ≤40% runtime or persona disappears.
- **Use/avoid:** tutorials, explainers, coaching, UGC ads. Avoid cinematic narrative (captions/punch-ins break immersion).
- **Recipe:** cut silences >0.5–0.7 s solo (0.3–0.5 s tutorials); emphasis zoom +8–12% over 4 frames on stressed keyword, hold 15–20 f; J-cut B-roll audio 8–15 f lead in short-form; caption in at word start −2 f; −14 LUFS.
- **Mistakes/QC:** zoom on every cut (drift), B-roll on abstract words, captions covering face/safe zones.
- **Sources:** https://www.monty.fast/blog/how-to-edit-talking-head-videos/ · https://cutistic.com/blog/edit-talking-head-videos/

### 11. Podcast Multicam Editing
- **Aliases:** video podcast, multicam interview switching. **Origin/use:** YouTube/Spotify video podcasts; 2–4 cameras (wide + singles), separate mics [PacingHouse].
- **Rhythm:** ASL 4–12 s set by speaker turns; minimum shot ≈2 s; wide reset every 30–60 s and on overlap/laughter; cold-open teaser 30–60 s of best lines, then episode.
- **Transitions:** cuts only; dip to black into outro. Cut to speaker at sentence start (not on one-word "yeah"); listener reaction via L-cut.
- **Sound:** each mic levelled/de-essed, bleed gated (non-speaker mic down), room tone under joins; music intro/outro only; no SFX in conversation.
- **Camera/text:** matched colour/exposure across cams; chapters; burned captions on clips, sidecar SRT on episode; punch-in to hide pause removals.
- **Use/avoid:** interviews, panels, livestream conversations. Avoid reordering statements (teaser excepted) — trust/ethics.
- **Recipe:** sync by waveform/clap; switch 100–300 ms after speaker onset (fraction late feels natural); ignore interjections <0.7 s; pause cut threshold ≈0.9 s; −16 LUFS audio feed, −14 LUFS YouTube.
- **Mistakes/QC:** switching on every "mhm", fake reactions, lip-sync drift; QC sync at head/mid/tail.
- **Sources:** https://pacinghouse.com/guides/how-to-edit-a-podcast-video/ · https://sokocut.com/en/

### 12. Gaming Montage (fragmovie / velocity edit)
- **Aliases:** fragmovie, highlight edit, velocity edit. **Origin/use:** FPS/esports culture (CS/Valorant etc.); kills synced to music [OnsetEngine; InVideo docs].
- **Rhythm:** intro 5–10 s atmosphere → build (mid plays on beat) → drop/climax (best plays, multi-kills on bass drop) → breakdown (slow-mo/POV) → final ace. Phonk: cuts every 4 beats; dubstep: long build, heavy drop.
- **Transitions:** hard cuts on beat, velocity ramps (0.3×→2× snap) on kills, flash/glitch/shake-zoom on impacts, letterbox for cinematic sections.
- **Sound:** song leads; gunshot/kill sound pinned to muzzle-flash frame and to musical hit; hit SFX over slowed sections where game audio is muted; bass drop = best play.
- **Camera/text:** POV gameplay + cinematic angles; text callouts for ace/clutch; killfeed visible as proof.
- **Use/avoid:** montages, player promos, Shorts. Avoid ranked/educational VOD review (needs uncut context).
- **Recipe:** detect beats + kill events (killfeed/audio onsets); place kill frame exactly on beat frame (±1 f); ramp: 100%→25–40% for 0.4–0.8 s around kill → snap 150–200% out; shake 4–8 px decaying 6–10 f on drop hits; −14 LUFS, check phone speaker (sub loss).
- **Mistakes/QC:** desync (top audience complaint), every kill same effect; QC frame-step kill vs beat, loudness.
- **Sources:** https://www.onsetengine.com/guides/edit-gaming-esports-montages-fast/ · https://docs.invideo.io/how-to/creators/gaming-montage

### 13. Sports Highlight Editing
- **Aliases:** highlight reel/recap, recruiting tape. **Origin/use:** broadcast recaps, club/social, recruiting. Structure: hook → context → setup → action → clarification → reaction [CapCut].
- **Rhythm:** ASL 2–5 s; each play 1–2 s setup, action at full speed first, 0.5–1 s reaction, out. Best play first (recruiters may stop at 30 s); match highlights chronological, recruiting grouped by skill.
- **Transitions:** straight cuts between plays (on beat if music-led); dip-to-white 8–12 f before replay; dip-to-black before player/stats card.
- **Sound:** crowd/commentary/whistle/impact carry meaning — music must not bury them; duck music under commentary and crowd eruption; impact SFX sparingly on freeze/big hit.
- **Camera/text:** identify player before play (freeze + ring/spotlight ≈1 s for recruiting); score/minute graphics; captions for commentary-led clips; text away from ball/faces.
- **Use/avoid:** recaps, recruiting, social clips 15–45 s. Avoid slow-mo everywhere — replay only when it answers a question (where pass came from, keeper touch) [CapCut].
- **Recipe:** start clip before action (pass/run-up), end after result+reaction; replay slow-mo 40–50% once for best plays; speed ramp into contact 0.4–0.5× then snap back; music bed −10 dB rel. game sound peaks; −14 LUFS social / −23 broadcast.
- **Mistakes/QC:** no player ID, 20 s dead lead-in per play, unverified names/scores in graphics.
- **Sources:** https://www.capcut.com/create/sports-highlight-editing-that-gets-shared · https://docs.invideo.io/how-to/personal/sports-highlight-reel

### 14. Travel Cinematic Editing
- **Aliases:** travel film / destination montage. **Origin/use:** creator travel films, tourism/hotel promos; arrival → discovery → peak → reflection/sunset arc.
- **Rhythm:** ASL 1–3 s on beat; drone/wide reveals 3–5 s; details 0.8–1.5 s; change every 1/2/4 beats, slow cut rate in reflection section.
- **Transitions:** match cuts (shape/motion/colour), whip pan same-direction, object-pass/body-cover wipes, speed ramp into peak; dissolve/dip only for reflection. Max ~2 transition families per film [Insta360].
- **Sound:** song leads near full level; ambience (market, waves, street) woven under music at location changes (J-cut ambience); whoosh only on whips.
- **Camera/text:** gimbal/drone/phone mix; keep camera motion continuous across cuts (don't cut fast push → static unless drop); minimal location titles.
- **Use/avoid:** trip films, destination ads, honeymoon. Avoid information-dense itineraries (use vlog/news grammar).
- **Recipe:** beat grid as §7; cut on action ⅓ into a move; whip 12–16 f (harder) to ~1 s (cinematic); ambience J-lead 0.5–1 s at new place, duck music 4–6 dB there; −14 LUFS.
- **Mistakes/QC:** transition zoo, mismatched motion direction, drone-only monotony (alternate detail/wide).
- **Sources:** https://www.insta360.com/blog/tips/how-to-create-film-transitions.html · https://disruptiv-e.com/article/7-seamless-cinematic-video-transitions-you-can-build-directly-in-premiere-pro-no-plug-ins-any-camera

### 15. Speed-Ramping Action Editing (commercial/sports)
- **Aliases:** time remapping, velocity ramping. **Origin/use:** popularised by *300* (2006); action films, sports, car/product commercials [Adobe; FilmDaft]. Gradual speed change within a shot: slow-mo ↔ real ↔ fast.
- **Rhythm:** approach at 150–300% (or real time) → ramp down to 20–50% through pivotal moment (contact, splash, reveal) → snap back. One or two ramps per short ad or none stands out.
- **Transitions:** ramp itself bridges shots (speed up into cut, land normal); whip/zoom ramps; hard cut at fastest frame.
- **Sound:** whoosh accelerating with footage, low boom on slow-mo entry, impact on snap-back/contact frame; music hit aligned to speed change.
- **Camera/text:** shoot 60–120 fps+ for clean slow sections (optical flow only as rescue); motion blur strongest at fastest point.
- **Use/avoid:** action, automotive, sportswear, product hero moments. Avoid dialogue, documentary truth claims, ASMR.
- **Recipe:** speed curve keyframes with bezier easing over 6–18 frames (abrupt) to 24–48 f (luxury); slow section 0.3–0.8 s screen time; ensure handles/spare frames both sides of ramp transitions; SFX peak on contact frame.
- **Mistakes/QC:** ramping 24/30 fps footage into choppy slow-mo, ramp with no pivotal moment, audio pitch artefacts (mute/replace production sound in ramp).
- **Sources:** https://www.adobe.com/creativecloud/video/hub/guides/premiere-pro-speed-ramp.html · https://filmdaft.com/what-is-speed-ramping-and-how-to-create-it/

### 16. Match-Cut-Led Editing
- **Aliases:** graphic match, match on action, sound bridge (three families [StudioBinder]).
- **Origin/use:** classical cinema to ads/social: *2001* bone→satellite, *Psycho* drain→eye dissolve, *Lawrence of Arabia* flame→sunrise colour match, *Raiders* hat toss.
- **Rhythm:** normal pacing of host genre; match cut is a planned punctuation — hold A long enough to register anchor (≥1 s), cut at matched position/motion phase, hold B to confirm.
- **Transitions:** hard cut default; dissolve 12–24 f when time passage also implied (Titanic wreck→ship). Sound bridge: sound carries across (alarm, dialogue) as J/L variant.
- **Sound:** either silence/impact on cut to spotlight match, or continuous sound bridging unlike images.
- **Camera/text:** anchor (shape/colour/composition/motion direction) same screen position/size; plan in shoot — edit cannot create a match that isn't in footage.
- **Use/avoid:** time jumps, metaphor, location changes, product transformations. Avoid forcing weak similarity (reads as coincidence/error).
- **Recipe:** align anchor centroid within ~5% frame width/height, scale within ~10%; cut mid-motion at same phase (e.g. rotation angle ±15°); one dominant anchor only; QC freeze last frame A / first frame B side by side.
- **Mistakes/QC:** two competing anchors, mismatched direction/speed, holding B too short to read.
- **Sources:** https://www.studiobinder.com/blog/match-cuts-creative-transitions-examples/

### 17. J-Cut / L-Cut Dialogue Editing (audio-led / split edits)
- **Aliases:** split edits; J = audio lead/advance/under, L = audio lag/tail [Soundstripe; Boris FX].
- **Origin/use:** film/TV dialogue, interviews, documentary — most common tool for natural dialogue flow [DFI].
- **Rhythm:** picture cuts on reactions and thought changes, not line boundaries: hear next speaker over current face (J), or cut to listener while speaker finishes (L). Overlaps subtle: few frames to 1–2 s; if audience notices stagger, too long [DFI].
- **Transitions:** the split itself replaces transitions; straight cut correct for clean break, new scene, after silence, intentional abruptness.
- **Sound:** this *is* the sound design — anticipation (J: voice/crowd/music before picture) vs lingering emotion (L). Room tone bridges both.
- **Camera/text:** coverage singles/OTS; eyelines maintained; B-roll covered by L-cut voice (interviewee continues over illustration).
- **Use/avoid:** dialogue scenes, interviews, wedding vows over B-roll, news SOT entry. Avoid in beat-montage where audio/picture must lock.
- **Recipe:** dialogue J lead 4–15 frames, L tail 4–30 frames; scene-change J ambience 0.5–2 s; interview B-roll: voice L-continues full sentence; crossfade ambience 3–10 f at split points to avoid clicks.
- **Mistakes/QC:** both voices overlapping unintelligibly, J lead revealing punchline early, audio holes at joins.
- **Sources:** https://borisfx.com/blog/l-and-j-cuts-smoother-more-cinematic/ · https://www.soundstripe.com/blogs/a-video-editors-guide-to-j-cuts-and-l-cuts · https://www.dfirentals.com/news/what-is-a-j-cut-l-cuts-match-cuts-editing-guide

### 18. Split-Screen / Multi-Panel Editing
- **Aliases:** multiscreen, multi-image, PiP (inset variant). **Origin/use:** *Suspense* (1913) triptych, Gance *Napoléon* Polyvision, *Pillow Talk* phone call, De Palma *Sisters/Carrie*, *24* grids, *500 Days of Summer* expectation/reality [DFI].
- **Rhythm:** panels held longer than full-frame shots (viewer must scan); one panel dominates at a time via motion/brightness/sound; enter/exit split on story turn.
- **Transitions:** panels slide/push 8–15 f, hard in for shock, or grow from PiP; divider 2–8 px bar or none.
- **Sound:** one audio focus at a time; non-focus panel ducked −10 dB or muted; phone-call audio alternates with speaker; music bridges both.
- **Camera/text:** frame for panel shape (half of 16:9 ≈ 8:9); subjects face toward divide, eyes level, matched lens/height; label panels if time/place differs.
- **Use/avoid:** simultaneity, phone calls, comparison, before/after, reaction duets, surveillance. Avoid equal intense motion in all panels (viewer misses essentials).
- **Recipe:** 2 panels default, 3–4 max for grids; panel minimum hold 2–3 s; attention handoff = motion onset or audio switch, stagger by ≥0.5 s; captions in band between panes for vertical.
- **Mistakes/QC:** faces cut by divider, both panels talking, tiny unreadable panels on phone; QC at mobile size.
- **Sources:** https://dfirentals.com/news/what-is-split-screen-in-film-carrie-thomas-crown-affair · https://flashboards.yaroflasher.com/learn/editing/split-screen/

### 19. Reaction / Commentary Editing
- **Aliases:** reaction video, duet/stitch (TikTok), PiP commentary. **Origin/use:** YouTube/TikTok reaction formats; source clip + facecam, commentary must add value (fair-use/reused-content risk if mostly silent watching) [Asendify summarising vidIQ/Epidemic/Clipchamp/CapCut guidance].
- **Rhythm:** hook = most surprising source moment + strongest reaction in first ~1.5 s (short-form) → context line → source with pauses/freezes/zooms where commentary lands → verdict → CTA. Visual change ≈every 3 s (zoom detail, freeze+callout, punch-in face).
- **Transitions:** cuts only; flash on reveal at most once; freeze-frame to talk over source without losing sync.
- **Sound:** reactor voice leads; source audio bed ducked ≈10 dB whenever reactor speaks; never fake reaction audio.
- **Camera/text:** source largest element, facecam corner PiP or split half; captions = reactor's words; on-screen credit to source creator throughout.
- **Use/avoid:** commentary, critique, comedy, education. Avoid long unedited source stretches (dead air + rights risk), desyncing face from source by autocutting pauses.
- **Recipe:** sync via clap/offset, lock offset — cut only whole sections from both tracks equally; freeze source during commentary >2 s; punch-in face 115–130% on verdict lines; −14 LUFS.
- **Mistakes/QC:** silent-face stretches, source louder than voice, no credit, commentary repeating source.
- **Sources:** https://www.asendify.co/blog/how-do-i-edit-a-reaction-video-so-it-does-not-feel-lazy-to-viewers/ · https://gbtimes.com/how-do-you-make-a-reaction-video-on-youtube/

### 20. ASMR / Slow Sensory Editing
- **Aliases:** trigger video, sleep/ambient slow editing. **Origin/use:** YouTube ASMR community; audio is the product, edit stays out of the way.
- **Rhythm:** ASL 15–60 s; trigger blocks 2–8 min (one family per block: tapping, brushing, whisper); hold a trigger ≥20–30 s before changing; settle-in 10% → triggers 80% → wind-down 10%. A cut is an event that can break relaxation [UmbrellaCreators].
- **Transitions:** slow dissolves 1–2 s (up to 2–3 s fade) between trigger blocks; one dip to black at end; never pattern interrupt, never zoom punch.
- **Sound:** no music, no added SFX; binaural L/R preserved exactly (no mono fold/pan/widening); no aggressive denoise/compression (smears triggers, lifts breath hiss); silence/pauses are intentional.
- **Camera/text:** stable close framing, slow deliberate hand movement; no captions; optional small title at start.
- **Use/avoid:** ASMR, sleep, meditation, slow cooking/nature. Avoid any retention/energy brief.
- **Recipe:** no autocut/silence removal; join takes only on silence or trigger start, audio crossfade ≥40–60 ms; master ≈−20 LUFS, −3 dBTP, no brick-wall limiting; QC headphone listen for clicks/hiss/pumping and any jolt.
- **Mistakes/QC:** cutting like a music video, loud outro/end screen, normalising to −14 LUFS (destroys intimacy).
- **Sources:** https://umbrellacreators.com/blog/youtube-editor-for-asmr-creators · https://domer.io/blog/how-to-create-popular-asmr-videos-production-tips-for-creators

### Appendix variants (covered, not counted in the 20)
- **Product commercial:** hook 0–2 s → desire/details → hero reveal on music lift → proof/action on beats → payoff → packshot/end card held on final hit (15/30/60 s structures; ads hit length to the frame); 2–5 SFX per 30 s, natural product sounds (click, pour) raised momentarily. Sources: https://verified-skill.com/skills/hormuz-labs/agentshot/promos-and-montages/versions/1.0.0 · https://templates.memes.com/ai-video-guides/how-to-make-an-ai-product-commercial
- **Wedding/event highlight:** 3–5 min; spoken spine first (vows/speeches radio edit 8–15 lines), then picture; prep→ceremony→portraits→speeches→party→send-off; ASL 2–4 s, emotional holds 4–6 s, party 1–2 s; J-cut vows 0.5–1.5 s, cover speech joins with B-roll, song ducks under speech. Sources: https://www.afterrushes.com/guides/wedding-highlight-film/highlight-film-structure/ · https://wedit.video/how-to-structure-a-wedding-highlight-film/

---

## Edit-culture styles E21-E31 (studied from YouTube EDIT videos, 2026-12-12)

These eleven styles come from analysing real EDIT videos frame by frame (contact sheets + cut detection): the reference Short the user sent plus ten videos found by searching YouTube for EDIT. Copyright rule: copy the style system (structure, transitions, text treatment, sound landings), never the footage, music or artwork. Worked EDL examples: `mgs/examples.py`, catalog `docs/examples.md`.

### 21. Me & Bro Duo Character Edit (E21)
- **Studied from:** Me & Bro Fr | Dexter & Jane Edit — CLWD, 12s Short, 2.25M views, https://youtube.com/shorts/Q19JNO9GZEA
- **Signature:** Two characters labelled me:/bro: in red, alternating singles, then both cut out together on black under us:, glitch-slice transitions, velocity zooms, dark grade, aura outro.
- **Transition family:** glitch slice / mask; **rhythm:** alternate me:/bro: singles, then us: composite; **sound:** phonk beat hits on label swaps.
- **Recipe:** 0-55%: alternate single-character clips 0.6-1.8s, red lowercase label (me:/bro:) same screen spot, cut/glitch on beat. 55-80%: both characters cut out facing each other on black, label becomes us:, mask/zoom transitions. 80-100%: dark 'aura' clips, faster cuts, flash frames. Watermark small, centred low.
- **Avoid:** copying the source footage/music; flashes at/above 3 per second; labels/text changing position between cuts.

### 22. Anime Velocity / Glow Edit (E22)
- **Studied from:** Toji Edit But it Took Me WAY too LONG to Make — Molob, 23s, https://youtube.com/watch?v=_iBFhb1RDDs
- **Signature:** Neon outlined title text, extreme eye close-ups, glow/bloom grade, speed ramps into impacts, editor credit outro card.
- **Transition family:** velocity ramp / flash; **rhythm:** slow build, explosive beat drops, eye close-ups; **sound:** bass hit + whoosh on ramp peaks.
- **Recipe:** Open on outlined neon title over character. Alternate calm portrait (slow zoom) with violent action on the drop: ramp 200%->40% into impact frame, flash 2-3 frames, shake. Eye CU before each drop. End with 'edited by' credit card.
- **Avoid:** copying the source footage/music; flashes at/above 3 per second; labels/text changing position between cuts.

### 23. Slowed + Reverb Aura Edit (E23)
- **Studied from:** BLUFF (SLOWED + REVERB) MrBeast Edit — Onimai, 104s, https://youtube.com/watch?v=K5f7RE-N-r8
- **Signature:** Slowed+reverb track, luxury/flex imagery (cars, money), fake-collage inserts, white flash frames, name watermark repeated.
- **Transition family:** flash cut / collage swap; **rhythm:** looped flex clips, collage inserts, beat flashes; **sound:** slowed phonk, hits on flash frames.
- **Recipe:** Loop 4-6 flex clips; every beat gets a flash frame or collage insert swap. Keep one colour grade (cold blue) across sources. Name tag appears as graphic element, not caption. Structure repeats with the loop, variation from inserts.
- **Avoid:** copying the source footage/music; flashes at/above 3 per second; labels/text changing position between cuts.

### 24. Cinematic Character Aura Edit (E24)
- **Studied from:** Hell answers to me... Doom x Iron Man 4k Edit — Montag, 49s, https://youtube.com/watch?v=6QzRB7g1JNU
- **Signature:** Movie scenes graded dark and teal, a spoken quote as spine, B&W inserts, lightning/flash accents, helmet/face reveal on the line's peak.
- **Transition family:** hard cut / lightning flash; **rhythm:** quote-led, dark scenes, power moments; **sound:** deep braam / thunder under quote.
- **Recipe:** Build around one quote: line fragments over rising scenes, cut harder as voice rises. Mix colour, B&W and silhouette. Reveal shot lands exactly on the quote's key word with a flash/braam. End on emblem/helmet CU.
- **Avoid:** copying the source footage/music; flashes at/above 3 per second; labels/text changing position between cuts.

### 25. Motivational Quote Anime Edit (E25)
- **Studied from:** The GREATEST motivational Todo Aoi edit — Auola Edits, 64s, https://youtube.com/watch?v=-BjLrq7xlYQ
- **Signature:** Character speech subtitled as glowing kinetic text, each phrase a new clip, warm grade, emotional payoff shot held longer.
- **Transition family:** hard cut on phrase; **rhythm:** speech phrases drive cuts, glowing quote text; **sound:** music swells under speech, hits on keywords.
- **Recipe:** Transcribe the speech; one clip per phrase, glowing keyword text synced to the spoken word. Escalate clip intensity with the speech. Hold the payoff reaction 2-3s. Music ducks under voice, swells in gaps.
- **Avoid:** copying the source footage/music; flashes at/above 3 per second; labels/text changing position between cuts.

### 26. Funk AMV Duo Edit (E26)
- **Studied from:** Sasuke X Itachi - FUNK TAKA [Edit/AMV] — Zyper, 31s, https://youtube.com/watch?v=pdoRUF26iok
- **Signature:** Duo framed as rivals/brothers: name title cards per character, eye close-up zooms, teal grade, cuts locked to funk groove.
- **Transition family:** eye-zoom / beat cut; **rhythm:** name titles, duo contrast, funk groove cuts; **sound:** Brazilian funk beat is the clock.
- **Recipe:** Intro card poses the duo question. Introduce each character with a name title + signature clip. Alternate them on groove bars; eye CU zoom before the drop. Final sequence intercuts both faster until logo/watermark out.
- **Avoid:** copying the source footage/music; flashes at/above 3 per second; labels/text changing position between cuts.

### 27. Historical Painting Funk Edit (E27)
- **Studied from:** FUNK LOADING | NAPOLEON EDIT — Chalupa, 94s, https://youtube.com/watch?v=IdjPFOHCuhE
- **Signature:** Classical paintings/film stills in a white frame over a blurred enlarged copy of themselves, shake/zoom pulse on every kick, meme intro clip.
- **Transition family:** shake zoom / loop cut; **rhythm:** framed painting pulses on beat over blurred bg; **sound:** funk loop, kick = zoom pulse.
- **Recipe:** Frame the artwork (white border) over its own blurred zoom as background. Pulse scale 100->106% + slight shake on each kick. Swap artwork every 2-4 bars. A short meme/context clip opens and returns as a loop point.
- **Avoid:** copying the source footage/music; flashes at/above 3 per second; labels/text changing position between cuts.

### 28. Cinematic AMV Story Edit (E28)
- **Studied from:** JJK S3 Yuta's Entrance - LOUCURA LETAL [Edit/AMV] — Blubz, 42s, https://youtube.com/watch?v=4ndPFh0fmRs
- **Signature:** 'X presents' title card, dialogue subtitles as story spine, colour-coded chapters (blue/red), entrance reveal as climax.
- **Transition family:** dissolve / match cut; **rhythm:** dialogue scenes, colour chapters, slow build; **sound:** score-led, dialogue ducked under music.
- **Recipe:** Open with presents/title card. Tell a mini-story: dialogue lines subtitled, each chapter one colour grade. Withhold the hero; entrance shot is the climax on the music peak. Logo outro.
- **Avoid:** copying the source footage/music; flashes at/above 3 per second; labels/text changing position between cuts.

### 29. Long-Form Fight AMV Edit (E29)
- **Studied from:** I spent 40+ Hours On this Gojo Vs Toji Edit — Ritveek, 95s, https://youtube.com/watch?v=D3sMwLmNNF0
- **Signature:** Full fight narrative: introductions, dialogue, rounds, 'FINAL ROUND' card, thanks-for-watching outro; subtitles throughout.
- **Transition family:** hard cut / impact flash; **rhythm:** rounds structure, dialogue breaks, final-round card; **sound:** impacts on hits, silence before final blow.
- **Recipe:** Structure like a match: intros with name/quote, round 1 exchanges, dialogue breather, round 2 escalation, final-round card, finishing sequence, outro. Impact flash on landed hits; keep geography readable between exchanges.
- **Avoid:** copying the source footage/music; flashes at/above 3 per second; labels/text changing position between cuts.

### 30. Game Loop Funk Edit (E30)
- **Studied from:** BREGA DO SANS (SLOWED + REVERB) Sans Edit — Yoriichi, 120s, https://youtube.com/watch?v=MFzzkq_9Wjk
- **Signature:** Game scenes looped seamlessly, neon outline/glow versions alternate with clean versions, heart/emblem inserts, effect intensity escalates per loop.
- **Transition family:** loop cut / neon flash; **rhythm:** gameplay loops repeat with escalating effects; **sound:** slowed funk loop drives effect swaps.
- **Recipe:** Pick a 4-8s gameplay loop that cuts seamlessly. Each repeat adds a layer: neon outline, colour inversion, shake, emblem insert. Sync effect swaps to the loop's beat. End by returning to the clean loop.
- **Avoid:** copying the source footage/music; flashes at/above 3 per second; labels/text changing position between cuts.

### 31. Manga Panel Dark Edit (E31)
- **Studied from:** DECAPITEKK (slowed) x JIU JI TAE EDIT TikTok Version — Roydzen, 111s, https://youtube.com/watch?v=cJQ8EXOGTXk
- **Signature:** Black-and-white manga panels with selective red (eyes/blood), heavy shake and motion-blur whips between panels, vignette, dark grade.
- **Transition family:** blur whip / shake cut; **rhythm:** B&W panels, red-accent eyes, violent shake; **sound:** dark phonk, hits on panel slams.
- **Recipe:** Use manga panels as shots: slow push-in, then blur-whip to next panel on the beat with shake. Keep B&W; colour only the accent (red eyes). Panel slam = bass hit. Alternate wide panel / face CU for rhythm.
- **Avoid:** copying the source footage/music; flashes at/above 3 per second; labels/text changing position between cuts.

## More edit-culture styles E32-E41 (studied 2026-12-12, second EDIT search)

Ten more styles from a second YouTube EDIT search (football, car phonk, sad, lyrics, velocity, anime, movie, jumpstyle, edit-audio, surreal trends), analysed frame by frame. Copy the system, never the footage/music.

### 32. Cinematic Football Edit (E32)
- **Studied from:** FIFA World Cup Best Moments Love Me Again (4K Football Edit) — Aedits, 232s, https://youtube.com/watch?v=o0XuZ_ky2y8
- **Signature:** Tournament moments as cinema: player faces, crowd waves, goals at full speed then slow replay, anthem track carries emotion.
- **Transition family:** hard cut / slow-mo replay; **rhythm:** match moments build to goals, crowd peaks; **sound:** anthem track, crowd under music.
- **Recipe:** Alternate face CU / crowd / play wide. Goals full speed first, slow-mo replay on the lyric peak. Build section by section toward final celebration. Grade warm, slight slow zooms on faces.
- **Avoid:** copying source footage/music; flashes at/above 3 per second.

### 33. Car Phonk Edit (E33)
- **Studied from:** OGRYZEK - AURA (CAR VIDEO EDIT) — Phonk Time, 115s, https://youtube.com/watch?v=VtUVZqYlsFk
- **Signature:** Low rolling car shots, wheel/light detail close-ups, dark grade, cuts on phonk kicks, tunnel/night section.
- **Transition family:** beat cut / whip; **rhythm:** rolling shots, detail CUs, phonk groove; **sound:** phonk kick = cut, engine under.
- **Recipe:** Shoot/edit low angles: front 3/4 rolling, wheel CU, rear light CU. Cut on kicks, whip between angles of same car. Darken grade, keep one accent colour (car paint). Night/tunnel finale.
- **Avoid:** copying source footage/music; flashes at/above 3 per second.

### 34. Sad Multifandom Edit (E34)
- **Studied from:** sad multifandom | i will always love you — cengiz, 348s, https://youtube.com/watch?v=o9SznnTCsJs
- **Signature:** Scenes from many shows/films unified by one emotion and desaturated grade; dialogue fragments subtitled small.
- **Transition family:** dissolve / hard cut on lyric; **rhythm:** many fandoms, one emotion, dialogue fragments; **sound:** sad song, dialogue ducked low.
- **Recipe:** Pick scenes by emotion, not plot. One desaturated grade unifies sources. Dialogue fragments appear as small subtitles, ducked under song. Dissolves in verses, hard cuts on chorus lines.
- **Avoid:** copying source footage/music; flashes at/above 3 per second.

### 35. Typography Lyrics Edit (E35)
- **Studied from:** we both reached for the gun || typography edit — venushoyo, 66s, https://youtube.com/watch?v=Eq0ddl7RFCs
- **Signature:** Black background, lyrics as kinetic typography: words scale, rotate, tile and slam in sync with singing; 2-3 accent colours.
- **Transition family:** kinetic type cut; **rhythm:** words are the picture, scale/rotation per phrase; **sound:** lyric timing is the clock.
- **Recipe:** One phrase per composition. Keyword gets scale/colour; repeated words tile the screen. Rotate/stack words to show rhythm. No footage needed; type motion carries energy.
- **Avoid:** copying source footage/music; flashes at/above 3 per second.

### 36. Velocity Dance Edit (E36)
- **Studied from:** One Dance - Velocity Edit — Mr.Nobody, 43s, https://youtube.com/watch?v=Sj-NVH42-Bk
- **Signature:** Movie/TV scenes velocity-ramped: slow push then whip zoom out on beat, glowing counters/numbers as graphic accents.
- **Transition family:** velocity ramp zoom; **rhythm:** scenes ramp in/out on dance beat, counters; **sound:** dance track, ramps on beats.
- **Recipe:** Each clip: start slow (40%), ramp to 200%+ zoom on the beat, cut mid-motion to next scene matching direction. Keep motion direction consistent. Numbers/graphics flash as accents only.
- **Avoid:** copying source footage/music; flashes at/above 3 per second.

### 37. Sad Anime AMV Edit (E37)
- **Studied from:** The Saddest Anime Edit You'll Ever See - Daylight — shenhe, 121s, https://youtube.com/watch?v=aUwLhrzlduA
- **Signature:** Blue/teal grade, glowing subtitle lines, close faces and symbolic objects, slow dissolves, title-word card near climax.
- **Transition family:** dissolve / glow fade; **rhythm:** emotional scenes, subtitle lines, blue grade; **sound:** ballad, lines land on lyric.
- **Recipe:** Choose quiet scenes: faces, hands, objects. Subtitle the emotional lines with glow. Dissolve slowly; hard cut only at climax word card. End on logo/emblem fade.
- **Avoid:** copying source footage/music; flashes at/above 3 per second.

### 38. It's Just A Movie Sad Edit (E38)
- **Studied from:** it's just a movie — Dieter, 288s, https://youtube.com/watch?v=iFjRhmK1PYo
- **Signature:** Chain of famous emotional film scenes, natural grade slightly desaturated, tiny centred subtitles, no effects - restraint is the style.
- **Transition family:** hard cut / dissolve; **rhythm:** iconic sad scenes chain, tiny subtitles; **sound:** piano/sad song, dialogue fragments.
- **Recipe:** Let scenes play longer (4-8s). Tiny subtitles, no zooms or flashes. Order scenes as emotional escalation. Music continuous; dialogue fragments only at peaks.
- **Avoid:** copying source footage/music; flashes at/above 3 per second.

### 39. Jumpstyle Phonk Anime Edit (E39)
- **Studied from:** HEAVENLY JUMPSTYLE [PHONK EDIT] — Overtaker, 116s, https://youtube.com/watch?v=3qC99gRycV8
- **Signature:** Extremely fast cutting (~1 cut/sec), anime and manga frames mixed, purple/black grade, white flash frames, shake on kicks.
- **Transition family:** flash / shake cut; **rhythm:** very fast cuts, manga+anime mix, purple grade; **sound:** jumpstyle kicks, hit = flash.
- **Recipe:** Cut on every kick; alternate anime frame / manga panel / B&W frame. Flash frame on strongest hits (keep <3 flashes/sec). Shake decays fast. Eye CU before drops.
- **Avoid:** copying source footage/music; flashes at/above 3 per second.

### 40. Edit Audio Visualizer (E40)
- **Studied from:** E.T. (Slowed) - Katy Perry [Edit Audio] — HanEditx, 59s, https://youtube.com/watch?v=Rmp9QX2yka0
- **Signature:** Audio-first video: single looping background visual with song title card, subtle pulse/lightning accents; made to be reused by other editors.
- **Transition family:** loop pulse; **rhythm:** one looping visual, title card, audio is product; **sound:** slowed edit audio, loop seamless.
- **Recipe:** One seamless loop visual (6-10s), title + 'audio edit' text fixed. Accents pulse on beats only. Audio loop point must be inaudible. Credit original song.
- **Avoid:** copying source footage/music; flashes at/above 3 per second.

### 41. Surreal Cars-in-Space Edit (E41)
- **Studied from:** VISION - Slowed (Cars in space edit) TikTok Trend — MYTX, 145s, https://youtube.com/watch?v=QirLpL3bMQo
- **Signature:** Cars composited floating over Earth/space, slow drifting camera, dark grade with rim light, logo emblem insert, dreamlike pacing.
- **Transition family:** slow dissolve / drift; **rhythm:** cars floating in space, slow drift, dark; **sound:** slowed ambient/phonk, sparse hits.
- **Recipe:** Composite car cutouts over space plates; slow drift/rotation, rim light sells it. Dissolve between cars. Sparse cuts (4-8s). Emblem/logo insert as chapter mark.
- **Avoid:** copying source footage/music; flashes at/above 3 per second.

## Comparison table

| # | Style | Pacing (typical ASL) | Cut driver | Best for | Programmatic difficulty |
|---|---|---|---|---|---|
| 1 | Continuity | 3.5–6 s | Action/dialogue | Narrative film/TV | Hard (geography/eyelines) |
| 2 | Soviet montage | 0.5–3 s bursts | Idea collision | Essay, ads, MV | Medium (needs semantic pairing) |
| 3 | French New Wave | Irregular 1–10 s | Dead-time removal | Indie/fashion | Easy mechanically, hard tastefully |
| 4 | Vérité/observational | 8–30 s+ | Behaviour | Documentary | Hard (selection/ethics) |
| 5 | News package | B-roll 2–4 s, SOT 8–15 s | Track/SOT spine | Broadcast news | Medium (structure templatable) |
| 6 | Trailer | 3–5 s → 0.5–1.2 s | Music acts/hits | Film/game marketing | Medium |
| 7 | Music-video beat | 1–4 bars | Downbeat/phrase | MV, dance, fashion | Easy (beat detection) |
| 8 | Vlog jump-cut | 2–6 s | Speech tightening | Creator vlogs | Easy (silence trim) |
| 9 | Retention | 2–3 s, varied | New information | YouTube entertainment | Hard (judgement) |
| 10 | Talking-head educational | Change ≈4 s | Speech + interrupts | Tutorials/UGC | Easy–medium |
| 11 | Podcast multicam | 4–12 s | Speaker turns | Interviews | Easy (diarisation) |
| 12 | Gaming montage | 0.5–2 s at drop | Kill = beat | Esports/Shorts | Medium (event detection) |
| 13 | Sports highlight | 2–5 s/play | Play structure | Recaps/recruiting | Medium |
| 14 | Travel cinematic | 1–3 s, wides 3–5 s | Beat + place arc | Travel/tourism | Easy–medium |
| 15 | Speed-ramping | Ramp 0.3–0.8 s slow | Pivotal moment | Action/ads | Medium (needs high fps) |
| 16 | Match-cut-led | Host genre | Shared anchor | Transitions/metaphor | Hard (needs matched footage) |
| 17 | J/L dialogue | Line/reaction based | Audio stagger | Dialogue/interview | Easy–medium |
| 18 | Split-screen | Panels ≥2–3 s | Simultaneity | Calls/comparison | Medium (layout/attention) |
| 19 | Reaction/commentary | Change ≈3 s | Source + verdict | Commentary/duet | Easy (sync lock critical) |
| 20 | ASMR slow | 15–60 s | Trigger blocks | ASMR/sleep | Easy (mostly restraint) |

## Sources (all read 2026-12-12, index)
Continuity/ASL: descript.com, bransfordmedia.com, mobenprod.com · Soviet: premiumbeat.com, filmdaft.com, fiveable.me · New Wave: parisatlas.com, insightcrunch.com, republicofcinema.com · Vérité: masterclass.com, en.wikipedia.org/wiki/Cinema_vérité, dfirentals.com · News: nbcuacademy.com, editin.app, journalism.university · Trailer: cinematicsfx.com, motifkit.com · Beat editing: muvora.ai, theorigin.video · Vlog: firstmonday.org, indepthcine.com, scriptcut.io · Retention: azelify.com, markstudios.com, claudefreeskills.com · Talking head: monty.fast, cutistic.com · Podcast: pacinghouse.com, sokocut.com · Gaming: onsetengine.com, docs.invideo.io · Sports: capcut.com, docs.invideo.io · Travel: insta360.com, disruptiv-e.com · Speed ramp: adobe.com, filmdaft.com · Match cut: studiobinder.com · J/L: borisfx.com, soundstripe.com, dfirentals.com · Split screen: dfirentals.com, flashboards.yaroflasher.com · Reaction: asendify.co, gbtimes.com · ASMR: umbrellacreators.com, domer.io · Transitions: lumirastudio.com, genvidatlas.com, videoeditor.work · SFX timing: zellahq.com, igly.ai · Loudness: jsm-loudness.com, versely.studio, postmix.roexaudio.com. Full URLs inline per style above.


## Sources and honesty note

Style definitions, history and professional conventions above are grounded in
the linked sources (read 2026-12-12). Measured average-shot-length corpora
exist mainly for feature film; other shot-length ranges are practitioner
guides. Numeric recipes are labelled engineering defaults for programmatic
implementation. Retention-editing cut-rate claims conflict across sources and
are reported as such. Non-broadcast loudness targets are reverse-engineered
from platform behaviour, not published specifications.
