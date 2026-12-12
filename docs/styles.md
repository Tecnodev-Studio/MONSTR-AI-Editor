# MONSTR AI Editor — 20 Professional Motion Graphics Styles

This is the style library of **MONSTR AI Editor**. It contains 20 real,
established motion-graphics / motion-design styles used in professional work.
No style here was invented for this project: each entry names the style's
origin and professional use and links its sources, then gives visual rules,
motion rules, best/avoid use cases, a concrete programmatic recipe an AI
agent can implement (durations, easing curves, scales, frame rates, effects),
and the mistakes/QC checks that separate professional work from amateur work.

## How an agent must use this library

1. **Pick one primary style per video** from the comparison table at the end,
   based on the topic, audience, platform and brand. A second style may be
   used only as a deliberate accent (for example Flat Design scenes with a
   Liquid Motion logo transition). Mixing three or more styles reads as noise.
2. **Lock the style system before building scenes**: palette, typefaces,
   shape language, easing set, transition family, frame-rate treatment
   (smooth 30 fps vs stepped 12 fps) and texture. Write the lock into the
   project file as constants; every scene inherits it.
3. **Follow the recipe numbers** for entrances, holds, exits and staggers.
   They are starting points tuned to each style's character; change them only
   for a stated reason (voice timing, platform, accessibility).
4. **Run the style's QC checks** on stills before rendering, and again on the
   contact sheet after rendering.
5. **Respect safety limits**: glitch/flash effects stay under 3 flashes per
   second, text contrast stays at or above 4.5:1, and essential information
   is never carried by colour or motion alone.

## Shared easing vocabulary

- `easeOutExpo = cubic-bezier(0.16,1,0.3,1)` — fast arrival, long settle
- `easeOutCubic = cubic-bezier(0.33,1,0.68,1)`
- `easeInOutCubic = cubic-bezier(0.65,0,0.35,1)`
- `easeInCubic = cubic-bezier(0.32,0,0.67,0)` — exits
- `backOut = cubic-bezier(0.34,1.56,0.64,1)` — about 10% overshoot
- `linear` — only for loops, grids, counters, mechanical moves
- Hold/stepped — quantize time to 6/8/12 fps for handmade styles

Unless a style says otherwise assume: one hero idea per scene, title-safe
margins, H.264 yuv420p export, and the canvas presets of this toolkit
(`shorts` 1080x1920, `youtube` 1920x1080, `square`, `portrait45`).

## The 20 styles
### 1. Kinetic Typography
*Aliases: kinetic type, motion typography, moving text, temporal typography.*
- **Origin / professional use:** Animation technique mixing motion and text to express ideas/emotion; categorized by behaviour, a form of temporal typography; commonly produced in After Effects with letters/words on separate layers. Used in title sequences, explainers, ads, music videos, social. Sources: https://en.wikipedia.org/wiki/kinetic_typography ; https://www.svgator.com/blog/kinetic-typography-a-guide-to-text-in-motion/
- **Visual:** Type is the hero. 1–2 typefaces, extreme size contrast (e.g. 28 px caption vs 180–320 px keyword), tight leading 0.9–1.0 for display, high contrast, minimal imagery, masks/clipping so words emerge from edges/blocks. Colour codes meaning (one accent for the operative word).
- **Motion:** Word-by-word or line-by-line reveals synced to voice/beat; mask reveal, scale punch, slide, tracking expansion. Motion typography moves intact letters; fluid typography reshapes letterforms. Pacing follows speech: dominant move per phrase, then hold for reading.
- **Best / avoid:** Best: manifestos, lyric videos, quotes, product claims, silent social. Avoid: dense legal/technical copy, long paragraphs, audiences needing to re-read.
- **Recipe:** Split script into phrases ≤5 words. Each phrase 0.9–1.8 s; in 0.35–0.55 s `easeOutExpo`, translateY 40→0 px or clip-path inset 100%→0, stagger words 60–90 ms, keyword scale 0.92→1.0 (punch to 1.06 for 120 ms on stressed syllable). Hold ≥0.45 s after last word lands; exit 0.25 s `easeInCubic` translateY −30 px + fade, or hard cut on beat. Tracking animate −0.02em→0. Camera static; occasional push-in scale 1.00→1.04 over phrase. Remotion: `interpolate(frame,[start,start+12],[40,0],{easing:Easing.out(Easing.exp)})` at 30 fps.
- **Mistakes / QC:** Animating every letter differently; text changing before it can be read (check: hold ≥ words×0.25 s); low contrast; orphan word alone; easing so bouncy tone contradicts copy. Freeze-frame test: any frame should read as a good poster.

### 2. Swiss Style / International Typographic Style
*Aliases: Swiss Design, International Style.*
- **Origin / use:** Emerged 1930s–1950s, Basel/Zurich schools (Hofmann, Ruder, Müller-Brockmann), formalized modernist innovations from Constructivism, De Stijl, Bauhaus; Helvetica/Univers era 1957. Still underlies corporate identity, signage, editorial, interfaces. Sources: https://en.wikipedia.org/wiki/Swiss_Style ; https://design.tutsplus.com/articles/what-is-swiss-design-and-why-you-should-know-its-history--cms-38463
- **Visual:** Mathematical grid, asymmetric layout, flush-left/ragged-right, neutral sans (Helvetica, Akzidenz-Grotesk, Inter), few sizes, generous white space, black/white + one accent (often red), photography over illustration, hairline rules, no ornament.
- **Motion:** Restrained, architectural: elements slide along grid axes, rules draw, blocks wipe; nothing rotates/bounces. Hierarchy revealed in reading order. Camera static or slow orthogonal pan.
- **Best / avoid:** Best: institutions, finance, culture, conferences, data-heavy brand films. Avoid: playful kids, luxury romance, anything needing warmth/chaos.
- **Recipe:** 12-col grid, margin 96 px, gutter 24 px, baseline 8 px. Type scale 24/40/72/128 px, line-height 1.05–1.2, tracking −0.01em display. Entrances: translateX −48→0 or clip wipe L→R, 0.5–0.8 s `easeInOutCubic`, stagger 80 ms by hierarchy; rule scaleX 0→1 transform-origin left, 0.6 s. Accent block wipe 0.45 s. Scene transition: full-frame colour wipe following grid column, 0.5 s. No scale >1.02, no rotation.
- **Mistakes / QC:** Centred text, drop shadows, gradients, many fonts, decorative shapes off-grid. QC: toggle grid overlay — every edge must align to a column/baseline.

### 3. Bauhaus
*Aliases: Geometric Bauhaus, Bauhaus graphic style.*
- **Origin / use:** German school 1919–1933 (Gropius; Weimar/Dessau/Berlin); graphic language of geometric construction, asymmetrical layouts, sans lettering, controlled colour; Bayer's Universal lowercase alphabet (1925), Moholy-Nagy typophoto. Note: primary-colour triad is partly later shorthand (Kandinsky 1923 questionnaire), not a uniform historical house style. Sources: https://moryarty.sk/blogs/news/bauhaus-posters-decorating-guide ; https://designbycurio.com/learn/bauhaus-weimar
- **Visual:** Circle/square/triangle, half-circles, bars; red/yellow/blue + black on cream/off-white; flat fills, heavy black rules, geometric sans often lowercase, one diagonal cutting an orthogonal grid. Shapes are structural (hold dates, direct eye), not scattered decoration.
- **Motion:** Mechanical, beat-driven: shapes slide/rotate in 90° steps, scale from centre, assemble like a construction set; type locks to grid. Metronomic pacing.
- **Best / avoid:** Best: arts/education, festivals, architecture, music visuals, identity systems. Avoid: soft wellness, photoreal product, long body copy on yellow (contrast ~1.6:1 on white).
- **Recipe:** Palette e.g. `#E63946 / #1D3557 or #0047AB / #F2C500 / #111 / #F4EFE6`. Grid unit 120 px. Shapes enter on beats (120 BPM = 0.5 s/beat): translate one grid unit or rotate 0→90°, 0.35 s `easeInOutCubic` with tiny overshoot none; stagger 1 beat. Circle scale 0→1 `backOut` restrained (overshoot ≤4%). Diagonal bar rotate −30° static. Transition: shapes re-tile into next composition over 0.8 s, no fade. Type lowercase, sizes 32/64/120 px.
- **Mistakes / QC:** Random confetti shapes, gradients/shadows, serif/display fonts, pastel palette, text on yellow/blue vibrating pairs. QC: remove colour — composition must still work in black/cream.

### 4. Memphis Design
*Aliases: Memphis Milano, Memphis Group style.*
- **Origin / use:** Milan, founded Dec 1980 by Ettore Sottsass group, unveiled Sept 1981; postmodern protest against modernist restraint; spread to TV sets, album covers, graphics, fashion; revived in contemporary branding/interiors. Sources: https://www.arch2o.com/memphis-design/ ; https://www.creativebloq.com/inspiration/10-iconic-examples-of-memphis-design&quot
- **Visual:** Clashing saturated primaries + pastels (hot pink, turquoise, mint, lilac, yellow) with black/white; squiggles (Bacterio), terrazzo speckle, dots, dashes, stripes/checks; tilted geometric volumes, thick black outlines, hard offset shadows, flat laminate-like surfaces.
- **Motion:** Playful pop: shapes bounce in at odd angles, squiggle draws itself, patterns slide opposite directions, elements wiggle/rotate ±3°. Bouncy but graphic, not liquid.
- **Best / avoid:** Best: youth, music, festivals, playful DTC, social stickers. Avoid: serious finance/health, minimal luxury, dense information.
- **Recipe:** Background cream `#FFF6E9` + terrazzo speckle (random dots r 2–6 px, 300–600, seeded). 12–20 confetti shapes (squiggle SVG path, zigzag, half-circle, triangle) sizes 40–160 px, rotations −25°…25°. Enter scale 0→1 `backOut`, 0.4 s, stagger 40–70 ms; idle float translateY ±6 px, period 2.4 s sine, phase offset. Squiggle stroke-dashoffset draw 0.7 s linear. Type chunky geometric, rotate −3°, hard shadow offset 6,6 px black, no blur. Transition: pattern wipe / shapes scale up to cover frame 0.5 s.
- **Mistakes / QC:** Harmonious muted palette (defeats point), soft shadows/gradients, aligned tidy grid, too many shapes behind text. QC: text zone must sit on solid slab; clash is deliberate, legibility is not negotiable.

### 5. Neo-Brutalism
*Aliases: neobrutalism, neubrutalism (distinct from raw web brutalism c.2014 and architectural brutalism).*
- **Origin / use:** UI/visual trend evolving from brutalism + 90s graphic elements; high contrast, blocky layouts, bold colour, thick borders, unpolished elements; adopted by commercial brands/indie products because loud yet navigable. Sources: https://www.nngroup.com/articles/neobrutalism/ ; https://blog.hubspot.com/website/neo-brutalism
- **Visual:** Thick near-black borders 3–5 px (at 1080p scale 4–8 px), hard offset shadow `6px 6px 0 #000` zero blur, flat saturated fills (yellow, lime, cyan, hot pink) on off-white, oversized bold/mono type, visible grid, sharp corners (radius 0–8 px), stickers/badges.
- **Motion:** Snappy, physical-paper: cards slam/slide in, shadow grows as element lifts, hover/press = translate toward shadow (shadow shrinks). Little/no fade; cuts and pushes.
- **Best / avoid:** Best: startups, creator tools, portfolios, Gen-Z products, event promos. Avoid: enterprise B2B, healthcare, luxury, trust-critical flows.
- **Recipe:** Card: bg flat, border 5 px #111, shadow offset (8,8) blur 0. Enter translateY 32→0 + shadow 0→(8,8), 0.32 s `easeOutExpo`; stagger 60 ms. Press state 0.12 s translate (6,6), shadow (2,2). Marquee ticker linear 120 px/s. Headline 96–160 px extra-bold, tracking −0.02em, highlight marker wipe scaleX 0→1 0.4 s behind keyword. Transition: hard slide of bordered panels, 0.4 s `easeInOutCubic`.
- **Mistakes / QC:** Soft blurred shadows, gradients, rounded pill everything, thin 1 px borders, pastel corporate palette. QC: shadow blur must be exactly 0; check contrast of saturated fills with black text.

### 6. Flat Design / Flat Vector
*Aliases: flat vector illustration, flat 2.0 (with subtle depth cues).*
- **Origin / use:** 2010s reaction to skeuomorphism (Microsoft Windows Phone 2010, Apple iOS 7 2013); Adobe: two-dimensional, simple, silhouette-driven, without highlights/shadows/intricate detail. Dominant explainer/app-onboarding language. Sources: https://www.adobe.com/creativecloud/design/discover/flat-logo-design.html ; https://design.abizvo.com/library/flat-design
- **Visual:** Solid fills, no gradients/bevels/texture, simple geometric shapes, single-weight icons, bold limited palette (3–5 colours), sans type, hierarchy by scale/colour/spacing, depth only by overlap.
- **Motion:** Friendly explainer motion: pop-ins with slight overshoot, squash-and-stretch, shape wipes, character bobbing, elements build scene piece by piece. Overlapping action, follow-through.
- **Best / avoid:** Best: SaaS explainers, onboarding, education, infographics, icons. Avoid: premium photoreal, gritty documentary, horror.
- **Recipe:** Palette 4 hues + neutrals. Enter scale 0.8→1.0 `backOut`, 0.45 s, stagger 70 ms; or translateY 24→0 `easeOutCubic`. Squash on land: scaleY 1→0.92→1, scaleX 1→1.06→1 over 0.25 s, preserve volume approx. Idle: bob ±4 px / 2 s. Scene build: background → props → character → label, each 0.3–0.5 s. Transition: shape (circle/rect) scale to fill 0.6 s `easeInOutCubic`, or lateral slide of whole scene. 30 fps smooth, no grain.
- **Mistakes / QC:** Accidental gradients/drop shadows from assets, too many colours, realistic proportions mixed with icons, everything bouncing at once. QC: sample fills — each shape one flat hex; silhouette readable at 10% size.

### 7. Isometric Illustration
*Aliases: isometric 2.5D, axonometric illustration (isometric is the equal-axes member of axonometric family).*
- **Origin / use:** Formalised 1822 (Farish); technical/architectural drawing, ISO 5456-3 axonometric representations; now tech/product illustration, games, infographics. Three axes 120° apart, ground axes 30° from horizontal, parallel lines stay parallel, no vanishing point. Sources: https://www.arch2o.com/axonometric-vs-isometric/ ; https://isometriccities.com/blog/isometric-vs-axonometric/
- **Visual:** Miniature worlds on platforms/tiles; cubes/blocks with three shaded faces (light top, mid left, dark right); soft pastel or tech palette; consistent light direction; tiny people/objects for scale.
- **Motion:** Build-up: tiles/blocks rise/drop along vertical or grid axes, packets travel along paths, slow orbit is *not* possible without breaking projection — instead pan across world or rotate in 90° steps. Pieces assemble in logical order.
- **Best / avoid:** Best: systems, platforms, logistics, cities, product ecosystems, dashboards. Avoid: emotional close-ups, organic nature, single hero object needing drama.
- **Recipe:** Projection: screenX = (x−y)·cos30°, screenY = (x+y)·sin30° − z. Tile 96×48 px diamond (2:1 approximates 26.57° in pixel art; use true 30° for vector). Face shading multiply 1.0 / 0.82 / 0.64. Blocks enter translateY −60→0 (screen) `easeOutCubic` 0.5 s, stagger by (x+y) 40 ms, land squash scaleY 0.96. Path packet: move along iso axes at constant 140 px/s, linear. Camera: pan 0→−300 px over 6 s linear/easeInOut, scale 1.0→1.08. Sort draw order by x+y+z.
- **Mistakes / QC:** Perspective foreshortening, inconsistent face shading, objects floating off-grid, rotating camera freely. QC: all ground edges at ±30° (or consistent 2:1); check occlusion sorting.

### 8. 2.5D Parallax
*Aliases: multiplane animation, parallax layers, 3D camera projection (related).*
- **Origin / use:** Descends from Disney multiplane camera (stacked artwork at distances); in After Effects flat layers get Z position, virtual camera creates parallax — near layers move faster/larger. Used in photo animation, title sequences, explainers, documentary. Sources: https://zuhuri.com/learn/stories/parallax-from-flat-art/ ; https://mouzeclick.com/after-effects-3d-camera/
- **Visual:** Cut-out planes (foreground blur frame, subject, midground, background) with overlap painted in behind edges; atmospheric haze/blur increases with distance; lighting consistent across planes.
- **Motion:** Slow camera dolly/pan; parallax ratio inverse to distance (twice as far = half shift). Ease in/out, never stop abruptly mid-shot; subtle handheld optional.
- **Best / avoid:** Best: stills-to-film, history, travel, product hero, poster animation. Avoid: fast action, subjects needing true rotation/occlusion reveal, low-res source.
- **Recipe:** 4 planes at relative distances 0.5× / 1× / 2× / 4× subject; scale each by distance ratio to restore framing (50/100/200/400% in AE terms). In code: layer offset = cameraMove × (1/depthFactor): fg 1.6, subject 1.0, mid 0.5, bg 0.25. Camera move 120–240 px over 4–6 s `easeInOutCubic`, or scale push 1.00→1.12. Overscan each layer 115–130%. Blur fg 6–12 px, bg 2–4 px, subject sharp. Add grain/vignette to unify.
- **Mistakes / QC:** Scaling layers by eye so size/speed disagree (cardboard look), gaps revealed at edges, all layers same speed, excessive move exposing flatness. QC: scrub extremes — no transparent edges, no sliding feet/subject.

### 9. Liquid Motion
*Aliases: liquid animation, fluid motion design, blob/gooey/metaball animation, jelly effect.*
- **Origin / use:** Popularised mid-2010s in motion design loops/transitions; blobs merge/split, drops splash into logos; built via shape animation, gooey blur+contrast filter, metaball fields, or 3D fluid sim. Used in brand idents, UI, music visuals. Sources: https://mahsan.app/library/motion/liquid-motion/ ; https://dopesheet.dev/techniques/d3-metaballs
- **Visual:** Rounded blobs/drops/puddles, no hard corners; flat bright colour or glossy chrome/gel with specular highlight; surface tension necks when merging/splitting.
- **Motion:** Elastic easing with overshoot/wobble, nothing stops abruptly; stretch into threads, snap, splash, flood wipe. Viscosity is a character decision: water (fast, thin) vs honey (slow, thick) vs mercury (heavy, metallic).
- **Best / avoid:** Best: logos, transitions, beverages/cosmetics, playful tech, loops. Avoid: precise data, serious institutions, text-heavy scenes (liquid eats legibility).
- **Recipe:** SVG goo filter: `feGaussianBlur stdDeviation=10` + `feColorMatrix` alpha contrast `0 0 0 25 −12` on group of circles. 5–9 blobs r 40–140 px, move on sine/Lissajous paths period 3–6 s, radius breathe ±10%. Merge event 0.8–1.2 s `easeInOutCubic`; wobble after: scale 1→1.08→0.96→1 over 0.6 s damped sine. Liquid wipe: blob scale 0→3.2 to cover frame 0.7 s, swap scene, scale down. Highlight: white ellipse opacity 0.35 offset (−30%,−35%). 30/60 fps smooth.
- **Mistakes / QC:** Random wobbling with no viscosity logic, sharp corners, goo filter applied to text, blobs merging through foreground copy. QC: silhouette stays smooth at merge neck; loop seam invisible.

### 10. Morphing
*Aliases: shape morph, morph animation; 3D: blend shapes / morph targets.*
- **Origin / use:** Seamless transformation of one image/shape into another; early animation (Cohl, *Fantasmagorie* 1908), digital morphing late-1980s Hollywood (*Willow* 1988, *Terminator 2* 1991), now logo/icon systems and explainers. Sources: https://www.adobe.com/creativecloud/animation/discover/morphing-in-animation.html ; https://en.wikipedia.org/wiki/Morphing
- **Visual:** Single continuous form holds attention; intermediate shapes are designed, not mush; matched points (eye→eye, corner→corner); colour interpolates with shape.
- **Motion:** Continuous, no hard cuts; anticipation squash, transform, settle overshoot; chain morphs tell a story (dot→icon→product→logo). Timing slower than a cut because viewer tracks identity.
- **Best / avoid:** Best: logo reveals, concept change, icon systems, before/after. Avoid: unrelated objects with no shared structure, photoreal faces without care (uncanny), fast information delivery.
- **Recipe:** Use SVG paths with equal point counts (e.g. 24–48 points), interpolate point-by-point. Each morph 0.7–1.1 s `easeInOutCubic`; hold recognisable form ≥0.5 s; scale pulse 1→1.05 mid-morph. Colour lerp in OKLab/HSL. For raster: warp both images toward shared mesh + cross-dissolve (not dissolve alone). Chain: A→B→C with matched anchor point staying near centre (±40 px drift). Remotion/GSAP MorphSVG or `flubber` interpolator.
- **Mistakes / QC:** Crossfade mistaken for morph (double features at midpoint), point correspondence twisting, morphing too fast to recognise endpoints. QC: pause at 50% — shape should be intentional, single contour.

### 11. Frame-by-Frame Cel Animation
*Aliases: traditional/hand-drawn animation, cel animation, line boil (modern variant).*
- **Origin / use:** Drawings inked/painted on transparent cels over painted backgrounds, photographed frame by frame; dominant 20th-century feature technique (*Snow White* 1937); modern digital 2D keeps principles. Sources: https://www.reelyard.co/what-is-cel-animation/ ; https://www.edgepedia.org/traditional-animation
- **Visual:** Bold outlines, flat colour areas, painted/textured backgrounds, clean readable character shapes, slight line variation (boil) between drawings.
- **Motion:** Held poses + snappy changes; animated “on twos” = 12 drawings/sec at 24 fps (full animation 24/sec for fast action); squash/stretch, anticipation, arcs, smear frames — Disney 12 principles. Sources: https://en.wikipedia.org/wiki/12_basic_principles_of_animation
- **Best / avoid:** Best: character, emotion, music videos, brand mascots, nostalgic craft. Avoid: precise UI/data, photoreal product, tight deadlines at scale.
- **Recipe:** Render 24 fps, quantize drawing changes to every 2 frames (12 fps unique). Programmatic fake: vector shapes + turbulence displacement (SVG `feTurbulence baseFrequency 0.02`, displacement scale 3–6 px) re-seeded every 2 frames for line boil; posterize motion: sample transforms at 12 fps, hold. Squash volume-preserving scaleX·scaleY≈1. Smear: stretch along velocity 1.3–1.8× for 1 drawing on fast moves. Background static painted texture; grain overlay opacity 0.06.
- **Mistakes / QC:** Smooth 60 fps tweening (kills look), boil so strong shapes crawl, no holds (constant motion = mush). QC: step frame-by-frame — drawings change on twos, poses read in silhouette.

### 12. Stop Motion
*Aliases: stop-frame animation; subforms claymation, puppet, object, pixilation.*
- **Origin / use:** Physical objects moved in small increments between individually photographed frames; playback (typically 24 fps cinema, 12–15 fps stylised web) creates movement. Used in features (Aardman/Laika tradition), ads, product, social. Sources: https://www.adobe.com/in/creativecloud/roc/blog/video/stop-motion-animation.html ; https://borisfx.com/blog/what-is-frame-by-frame-animation/
- **Visual:** Real materials/textures, miniature sets, practical lighting/shadows, fingerprints/imperfections, shallow depth of field.
- **Motion:** Slightly stepped/charming imperfection, no motion blur (or added), objects move incrementally; ease by spacing increments closer at start/end (slow-in/out in physical steps).
- **Best / avoid:** Best: tactile products, food, crafts, whimsy, handmade brand values. Avoid: sleek tech precision, long dialogue, fluid camera moves.
- **Recipe (programmatic simulation):** Quantize all transforms to 12 fps holds (at 24/30 fps output repeat frames), position jitter ±1–2 px and rotation ±0.4° per held frame (seeded), no interpolation, no motion blur. Increment spacing: ease curve sampled at 12 fps. Lighting: hard shadow offset, slight exposure flicker ±1.5% brightness per frame. Texture: paper/clay noise overlay. Real shoot reference: move subject 1–3 mm/frame, ≥12 distinct fps.
- **Mistakes / QC:** Smooth easing between frames, digital-perfect shadows, jitter so large it reads as error, inconsistent light. QC: histogram flicker subtle; motion steps even except intentional eases.

### 13. Cut-Out Collage
*Aliases: cutout/paper cut-out animation, collage/photomontage animation.*
- **Origin / use:** Flat characters/props/backgrounds cut from paper, card, fabric, photographs, moved as puppets frame by frame; Reiniger *Prince Achmed* (1926), Terry Gilliam *Monty Python* collage (1969–75); today often digital with scanned/vector pieces and pivot anchors. Sources: https://en.wikipedia.org/wiki/Cutout_animation ; https://www.adobe.com/uk/creativecloud/animation/discover/cut-out-animation.html
- **Visual:** Torn/cut edges, layered paper with drop shadows, halftone/print textures, mismatched scales/sources, visible seams; type as cut headline letters.
- **Motion:** Stepped 6–12 fps nudges, hinged joint rotation (rivet/anchor), pieces slide in from edges, rotate like paper on table; camera locked top-down or straight-on.
- **Best / avoid:** Best: editorial, history, satire, kids, music, explainers with archival imagery. Avoid: premium minimal, seamless realism, dense data.
- **Recipe:** Each element PNG/SVG with irregular edge mask (polygon jitter ±3 px), shadow offset (6,10) blur 4 px opacity 0.25, paper texture multiply opacity 0.15. Animate at 8–12 fps holds: enter translate from off-frame in 4–6 steps, rotate settle −4°→2°→0. Jointed limbs rotate around anchor, stepped. Halftone overlay on photos (dot pattern 6 px). Transition: pieces swept off / new layer slapped on with 2-frame overshoot scale 1.03→1.
- **Mistakes / QC:** Clean vector edges, soft modern shadows, smooth 30 fps slides, uniform scale sources. QC: edges/shadows visible; every element looks physically placed.

### 14. Mixed Media
*Aliases: mixed-media animation, live-action/animation hybrid, collage film.*
- **Origin / use:** Combines ≥2 techniques in one piece — hand-drawn + live action, stop motion + 3D, photo/paper + motion graphics; hybrid form dates to *The Enchanted Drawing* (1900), current wave in features/ads. Craft rests on compositing: keying, tracking, rotoscoping, grading. Sources: https://www.vainnewyork.com/post/mixed-media-animation ; https://bigstudios.com.br/mixed-media-animation-the-style-thats-everywhere/
- **Visual:** Deliberate texture collision: photographic plate + ink line + halftone + type/stickers; edges may show; one unifying palette/grain/grade.
- **Motion:** Each medium keeps its frame rate/character (live 24 fps smooth, drawn on twos, collage stepped) but shares timing beats and screen direction; animated elements interact with real surfaces (shadow/contact).
- **Best / avoid:** Best: music videos, fashion, youth brands, stories about imagination/memory, social-first ads. Avoid: corporate trust, instructional clarity, small budgets without compositing skill.
- **Recipe:** Base plate locked or tracked; overlay layers: (a) drawn line boil 12 fps, (b) cut-out photos 8 fps, (c) kinetic type 30 fps. Unify: same grain overlay opacity 0.08, palette limit 5 hues, contact shadows under animated elements (ellipse blur 8 px opacity 0.3, follows element). Beats: media swap on music cuts every 0.5–1 s; match-cut shape/position across media. Track overlay to plate with 2D tracker; if camera moves >10 px, tracking mandatory.
- **Mistakes / QC:** Random styles with no rule (mix must be the idea), floating elements without contact shadow, mismatched black levels. QC: name each medium's job in one sentence; remove one layer — scene should lose meaning.

### 15. Glitch / Datamosh
*Aliases: glitch art/aesthetic, databending, datamoshing, pixel sorting, RGB split.*
- **Origin / use:** Art from digital/analogue errors — corrupting files/signals, deleting compression keyframes so motion vectors smear frames, pixel sorting, circuit bending; from 2000s glitch art into music, fashion, gaming, title design. Sources: https://arttypes.com/types/glitch-art ; https://mahsan.app/library/techniques/glitch-art/
- **Visual:** RGB channel split, torn scanline slices, blocky compression artifacts, pixel-sort streaks, static banding, saturated cyan/magenta/acid green on black.
- **Motion:** Interruption, not resting state: bursts 2–6 frames, snap back clean; datamosh smear drags previous frame's pixels into next; jitter random but seeded/repeatable.
- **Best / avoid:** Best: electronic music, gaming, cyber/tech, horror, transitions/logo sting. Avoid: accessibility-critical, medical/finance trust, long durations. **Safety: keep flashes <3/sec, respect reduced-motion.**
- **Recipe:** Burst scheduler: every 1.5–3 s, glitch 80–200 ms. During burst per frame: RGB offset ±(4–18) px horizontal; 5–12 horizontal slices h 8–60 px shifted ±(10–80) px; occasional block corruption 16×16 px macroblocks; scanlines overlay opacity 0.12. Datamosh approximation: frame-blend previous frame displaced by motion/optical flow, or FFmpeg keyframe removal workflow on a copy. Pixel sort: sort rows by brightness within threshold mask. Always return to clean frame ≥0.5 s.
- **Mistakes / QC:** Constant RGB-split filter (reads as cheap effect), glitch hiding essential text, seizure-risk flashing. QC: clean version legible; flash count checked; glitch motivated by beat/cut.

### 16. Retro 80s / Synthwave
*Aliases: synthwave, retrowave, outrun, neon-noir (adjacent).*
- **Origin / use:** Retro-futurist reconstruction (music genre c.2010, Bandcamp/SoundCloud; Sega *Out Run* 1986 ancestor) of an imagined 1980s — neon arcades, chrome cars, Miami sunsets; spread to games/film/ads mid-2010s. It is a 2010s style about the 80s, not an 80s style. Sources: https://designbycurio.com/learn/synthwave-outrun-1984 ; https://akanoodles.com/thinking/reference/synthwave-design
- **Visual:** Hot pink/magenta + cyan glow on black/deep purple, gradient sky pink→purple, striped sun disc on horizon, perspective grid floor vanishing to horizon, chrome dimensional lettering, scanlines/chromatic aberration, palm/mountain silhouettes.
- **Motion:** Forward drive: grid scrolls toward viewer, sun pulses, neon flicker, chrome shine sweep, slow push-in; VHS tracking wobble on transitions.
- **Best / avoid:** Best: music, gaming, nightlife, retro products, event visuals. Avoid: corporate minimal, daytime lifestyle, anything needing bright clean UI.
- **Recipe:** Palette `#FF2E88 / #00E5FF / #2A0A4A / #0B0018`, sunset gradient orange→pink→purple. Grid: perspective plane rotateX ~60°, lines every 64 px, scroll offset linear 1 cell/0.45 s toward viewer; horizon at 58% height. Sun: circle r 260 px gradient yellow→pink, horizontal mask stripes increasing thickness downward. Chrome text: vertical gradient white→cyan→dark blue→pink→white clipped to text + glow text-shadow 0 0 18 px pink. Add scanlines 3 px, vignette, slight RGB offset 2 px. Camera push scale 1→1.06 / 6 s.
- **Mistakes / QC:** Flat pastel 80s (that's Memphis), grid without perspective, chrome gradient on body text, glow so strong type unreadable. QC: horizon composition reads in thumbnail.

### 17. Y2K
*Aliases: Y2K aesthetic/revival, Y2K chrome, millennium pop.*
- **Origin / use:** Late-1990s–2003 techno-optimism: translucent iMac, Mac OS X Aqua, early CGI, pop culture; revived in fashion/music/social design. Sources: https://madegooddesigns.com/y2k-graphic-design/ ; https://aesthetic.fyi/y2k/
- **Visual:** Liquid chrome/metallic gradients, iridescent/holographic sheen, bubble/inflated glossy shapes, translucent plastic panels, electric blue/hot pink/silver/lilac/lime, sparkle stars, futuristic geometric or bubble typography, pixel/mono accents.
- **Motion:** Bouncy pop, glossy shine sweeps, floating orbs/sparkles twinkle, hue-rotate iridescence, elastic scale-ins; optimistic and springy.
- **Best / avoid:** Best: beauty, fashion, pop music, gaming, Gen-Z commerce. Avoid: heritage/luxury restraint, serious B2B, dense text (chrome kills small type).
- **Recipe:** Chrome gradient stops: `#F8F8FF 0%, #B9C4D6 35%, #FFFFFF 50%, #7E8CA8 65%, #E8F2FF 100%` on display type only, plus 1 px white top highlight. Bubbles: border-radius 999 px, radial highlight white 0.7→transparent at 30% 25%, drop shadow soft coloured. Iridescent bg: conic/linear gradient pink→lilac→aqua→butter, hue-rotate 0→30° over 6 s loop. Sparkles 4-point star path, scale 0.6→1.1→0.6, rotate 0→20°, period 1.6 s stagger. Enter `backOut` 0.5 s; idle float ±8 px / 3 s.
- **Mistakes / QC:** Chrome on body copy, square sharp panels, matte flat buttons, confusing with Frutiger Aero (aqua nature) or synthwave (dark neon). QC: body text solid dark on light; chrome reserved for hero.

### 18. Analog Film Grain / Vintage Film
*Aliases: film emulation, vintage film look; components grain, halation, gate weave, light leak.*
- **Origin / use:** Emulating photochemical film: silver-halide grain shifting per frame, reddish halation around highlights, gate weave jitter, faded colour response; used in cinema (*The Holdovers* emulation workflow), music videos, brand nostalgia. Sources: https://nofilmschool.com/four-elements-film-emulation ; https://flashboards.yaroflasher.com/learn/post-production/vintage-film-look/
- **Visual:** Lifted blacks, rolled-off highlights, warm/faded palette (magenta drift on old prints), soft optics/vignette, dust/scratches (wear layer, optional), period aspect/frame rate.
- **Motion:** Underlying motion often 24 fps (or 16–18 fps early film); grain animates every frame, gate weave sub-pixel drift, exposure flicker 1–3%, light leaks drift slowly.
- **Best / avoid:** Best: nostalgia, documentary, fashion film, title sequences, unifying mixed sources. Avoid: clean tech product, UI demos, data (grain destroys fine lines).
- **Recipe (order matters):** 1) Grade: lift blacks 3–6%, saturation −10…−25%, warm shadows. 2) Halation: extract highlights >0.75, blur 12–24 px, tint red-orange, screen blend opacity 0.25. 3) Grain at final resolution: monochrome noise, size 1–2 px (35mm fine) to 3–4 px (16mm/Super 8 coarse), opacity 0.08–0.18, stronger in midtones, new seed every frame. FFmpeg: `noise=alls=12:allf=t+u` approx. 4) Gate weave translate ±0.5–2 px low-frequency random walk; flicker brightness ±1.5%. 5) Vignette + optional dust/scratch sparse.
- **Mistakes / QC:** Static grain overlay, uniform white noise at constant level, grain before grade/resize, weave so big it looks like camera shake. QC: pause — grain pattern must differ next frame; highlights halate, blacks not crushed.

### 19. Data Visualization / Infographic Motion
*Aliases: animated infographic, data-viz animation, motion infographics.*
- **Origin / use:** Animating charts so change over time is shown, not described; annual reports, news (Vox-style), dashboards, investor/impact films. Research: animated transitions help when they preserve object constancy; animate relationships, not decoration. Sources: https://mediascaleup.com/post/how-to-get-data-visualization-in-motion-right-motion ; https://www.graffiy.com/blog/chart-animation-best-practices-perception-research
- **Visual:** Clean chart geometry, direct labels (no legend decoding), one highlighted series + muted context, large type, fixed scales/axes, source/date on screen.
- **Motion:** Staged build: axis → baseline → data → highlight → takeaway. Bars grow from zero, lines draw L→R, counters count then hold, ranking reorders smoothly with object constancy. One finding per scene.
- **Best / avoid:** Best: growth/comparison/share/location/sequence stories. Avoid: lookup of many exact values (use table/static), weak data dressed as drama.
- **Recipe:** Bar grow 0.8–1.2 s `easeOutCubic`, stagger 90 ms, value label fades in last 0.25 s; line draw stroke-dashoffset 1.2–2 s linear-ish `easeInOutCubic` with dot head; counter 1.0–1.6 s easeOut, tabular numerals, then hold ≥1 s; chart transition 0.8–1.5 s (dense 1.5–2.5 s). Keep axis fixed during animation; bar baseline zero. Highlight colour change 0.3 s. Provide static final frame matching data exactly.
- **Mistakes / QC:** Rescaling axis mid-animation, truncated bar axis, counter too fast to read, colour-only encoding, final frame ≠ data. QC: audit final frame against source table; muted viewing still comprehensible.

### 20. UI / Product Motion
*Aliases: interface animation, micro-interactions, product motion design, motion system.*
- **Origin / use:** Codified in design systems — Google Material, IBM Carbon, Apple — converting Disney principles into ms durations/cubic-bezier tokens; used in apps, product films, onboarding, brand motion systems. Sources: https://github.com/cgallic/design-os/blob/HEAD/design_os/canon/motion-design.md ; https://eromin.github.io/insight-hub/insights/cinematic-motion-design-specs.html
- **Visual:** Real UI surfaces/cards/devices, elevation shadows, container transforms (element becomes next screen), shared-element continuity, brand colour/type, no decorative particles.
- **Motion:** Functional: orient, focus, express, connect. Enter ease-out/decelerate, exit ease-in/accelerate (exits faster), on-screen move standard ease-in-out; stagger lists; spring for playful brand moments only.
- **Best / avoid:** Best: SaaS/app promos, feature launches, tutorials, design-system films. Avoid: cinematic emotion, abstract brand poetry (use 1/9/10), >400 ms single UI transitions (feels slow).
- **Recipe:** Durations: micro 100–200 ms, component 200–300 ms, view 300–500 ms; video at 30 fps scale ×1.5–2 for readability (enter 12–18 frames). Easing Material standard `cubic-bezier(0.2,0,0,1)`, decelerate `(0,0,0,1)`, accelerate `(0.3,0,0.8,0.15)` emphasized-accelerate; legacy standard `(0.4,0,0.2,1)`. Enter translateY 16–24 px + fade + scale 0.98→1; exit translateY 8 px + fade, 20% shorter. Stagger 30–50 ms (video) / 50–100 ms list in product, total sequence <500 ms product. Container transform: animate bounds+radius, crossfade content mid-way. Cursor (product film): move `easeInOutCubic` 0.6 s, click scale 0.92 pulse.
- **Mistakes / QC:** Linear easing, everything fading (no spatial logic), exits slower than enters, animating layout properties causing jank, ignoring reduced-motion. QC: mute + 0.5× speed — user can say where each element came from/went.

---

## Comparison Table

| # | Style | Energy | Best for | Programmatic difficulty |
|---|---|---|---|---|
|1|Kinetic Typography|High|Claims, lyrics, manifestos|Easy–Medium|
|2|Swiss / International Typographic|Low|Institutions, editorial, finance|Easy|
|3|Bauhaus|Medium|Arts, festivals, identity|Easy|
|4|Memphis Design|High|Youth, music, playful DTC|Easy–Medium|
|5|Neo-Brutalism|High|Startups, creator tools|Easy|
|6|Flat Design / Flat Vector|Medium|Explainers, onboarding|Easy|
|7|Isometric Illustration|Low–Medium|Systems, platforms, cities|Medium|
|8|2.5D Parallax|Low|Photo film, documentary, hero|Medium|
|9|Liquid Motion|Medium–High|Logos, transitions, beauty/drink|Medium|
|10|Morphing|Medium|Logo/icon, concept change|Medium–Hard|
|11|Cel / Frame-by-Frame|Medium–High|Character, mascot, music|Hard (fake: Medium)|
|12|Stop Motion|Medium|Tactile product, food, craft|Medium (simulation)|
|13|Cut-Out Collage|Medium–High|Editorial, satire, history|Medium|
|14|Mixed Media|High|Music, fashion, youth brands|Hard|
|15|Glitch / Datamosh|Very high|Gaming, electronic music|Medium|
|16|Synthwave / Retro 80s|High|Music, gaming, nightlife|Easy–Medium|
|17|Y2K|High|Beauty, fashion, pop|Easy–Medium|
|18|Analog Film Grain|Low|Nostalgia, documentary, fashion film|Easy–Medium|
|19|Data Viz / Infographic|Low–Medium|Reports, news, dashboards|Medium|
|20|UI / Product Motion|Low–Medium|Apps, SaaS, feature launches|Easy–Medium|

## Sources
All read 2026-12-12, `index`:
- https://en.wikipedia.org/wiki/kinetic_typography
- https://www.svgator.com/blog/kinetic-typography-a-guide-to-text-in-motion/
- https://en.wikipedia.org/wiki/Swiss_Style
- https://design.tutsplus.com/articles/what-is-swiss-design-and-why-you-should-know-its-history--cms-38463
- https://moryarty.sk/blogs/news/bauhaus-posters-decorating-guide
- https://designbycurio.com/learn/bauhaus-weimar
- https://www.arch2o.com/memphis-design/
- https://www.creativebloq.com/inspiration/10-iconic-examples-of-memphis-design&quot
- https://www.nngroup.com/articles/neobrutalism/
- https://blog.hubspot.com/website/neo-brutalism
- https://www.adobe.com/creativecloud/design/discover/flat-logo-design.html
- https://design.abizvo.com/library/flat-design
- https://www.arch2o.com/axonometric-vs-isometric/
- https://isometriccities.com/blog/isometric-vs-axonometric/
- https://zuhuri.com/learn/stories/parallax-from-flat-art/
- https://mouzeclick.com/after-effects-3d-camera/
- https://mahsan.app/library/motion/liquid-motion/
- https://dopesheet.dev/techniques/d3-metaballs
- https://www.adobe.com/creativecloud/animation/discover/morphing-in-animation.html
- https://en.wikipedia.org/wiki/Morphing
- https://www.reelyard.co/what-is-cel-animation/
- https://www.edgepedia.org/traditional-animation
- https://en.wikipedia.org/wiki/12_basic_principles_of_animation
- https://www.adobe.com/in/creativecloud/roc/blog/video/stop-motion-animation.html
- https://borisfx.com/blog/what-is-frame-by-frame-animation/
- https://en.wikipedia.org/wiki/Cutout_animation
- https://www.adobe.com/uk/creativecloud/animation/discover/cut-out-animation.html
- https://www.vainnewyork.com/post/mixed-media-animation
- https://bigstudios.com.br/mixed-media-animation-the-style-thats-everywhere/
- https://arttypes.com/types/glitch-art
- https://mahsan.app/library/techniques/glitch-art/
- https://designbycurio.com/learn/synthwave-outrun-1984
- https://akanoodles.com/thinking/reference/synthwave-design
- https://madegooddesigns.com/y2k-graphic-design/
- https://aesthetic.fyi/y2k/
- https://nofilmschool.com/four-elements-film-emulation
- https://flashboards.yaroflasher.com/learn/post-production/vintage-film-look/
- https://mediascaleup.com/post/how-to-get-data-visualization-in-motion-right-motion
- https://www.graffiy.com/blog/chart-animation-best-practices-perception-research
- https://github.com/cgallic/design-os/blob/HEAD/design_os/canon/motion-design.md
- https://eromin.github.io/insight-hub/insights/cinematic-motion-design-specs.html

## Sources and honesty note

Style origins and characteristics above are grounded in the linked sources
(read 2026-12-12). Numeric recipes are a practical synthesis for programmatic
implementation, not quotations, except source-backed values noted in the text
(Material UI motion tokens, isometric 30°/120° geometry, cel animation on
twos at 12 fps, stop-motion frame rates). A few styles (Liquid Motion,
Synthwave, Y2K, Mixed Media) have no single canonical standard and are
documented through design publications and professional practice.
