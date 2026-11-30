# Continuous World — image approval brief

Status: **four MAGI-2 transitions are assembled into a 16-second arena → Chicago → gallery → Chicago bridge → arena review loop.** The user approved moving past the first and second sections; the third gallery-to-bridge section and new fourth return-to-arena section are ready for review together. See [FIRST_TRANSITION_TEST.md](FIRST_TRANSITION_TEST.md), [SECOND_TRANSITION_TEST.md](SECOND_TRANSITION_TEST.md), [THIRD_TRANSITION_TEST.md](THIRD_TRANSITION_TEST.md), and [FOURTH_TRANSITION_TEST.md](FOURTH_TRANSITION_TEST.md) for generation details. The initial live-game test was rejected; the Roman Colosseum interpretation was a misunderstanding and is excluded. The gallery and bridge frames use the user's own back-facing photo as a likeness and clothing reference; the original personal photo is not committed to this repository.

The local [transition review page](review-page/index.html) uses the iZop Resources guide layout and shared stylesheet. It presents the [full 16-second loop](previews/chicago-passage-full-loop.mp4), four first/last frame pairs, and draft image and MAGI-2 video prompts. From this campaign directory, run `python -m http.server 8765 --bind 127.0.0.1` and open `http://127.0.0.1:8765/review-page/`. The page is for review only and does not submit video jobs.

Internal reference: https://www.instagram.com/reel/DT0YbKiD9Xd/ . This link is for production analysis only. Do not mention the account, reel, original locations, or original model in public copy or guides.

## What the reference actually does

The 15.37-second vertical reel stacks two horizontal videos. The upper half shows an AI-assisted continuous camera journey and is labeled with the model used in the reference. The lower half shows the original source shots, connected by obvious cuts or dissolves. The edit loops back to its opening arena. A verified screenshot was taken at each whole second; the observed sequence is:

| Second | Upper comparison | Lower original |
| --- | --- | --- |
| 0–1 | Wide boxing arena, camera starts moving toward the ring | Wide boxing arena |
| 2 | Camera passes a large flag-like foreground form into the city | Arena dissolves into city |
| 3–5 | Warm skyline and foreground flag, then camera moves below/through the architecture | City shot |
| 6 | City architecture becomes the gallery entrance/artwork | City dissolves into gallery |
| 7–8 | Person viewed from behind facing a bold geometric wall | Same gallery source shot |
| 9 | Artwork curves become a waterfront architectural form | Gallery dissolves into waterfront |
| 10–12 | Person at railing overlooking harbor and sculptural building | Waterfront source shot |
| 13–14 | Camera rushes through the harbor structure/dark passage toward arena | Waterfront dissolves into arena |
| 15 | Boxing arena, completing the loop | Boxing arena |

This timing is approximate to the nearest second. The user wants the **same sequence, transition beats, timing, loop, and upper/lower comparison**, with different subjects, scenery, artwork, and person. Keep the source footage believable and photographic.

## Revised concept: A Chicago passage

1. [Pregame basketball arena](images/01-basketball-arena-pregame-v2.png): a high crowd viewpoint with both teams standing at their benches, a clear court, and a courtside U.S. flag. The earlier live-game frame remains as a rejected draft.
2. [US flag and Chicago](images/02-us-flag-chicago.png): American flag in the foreground with downtown river, bridge, and buildings in soft late-afternoon light instead of the original country's flag and city.
3. [Gallery painting](images/03-gallery-painting.png): the user seen from behind before an original large abstract painting with broad diagonal cobalt, teal, terracotta and cream brushstrokes. No concentric rainbow arcs or mosaic.
4. [Chicago bridge](images/04-chicago-bridge.png): the user stands **on** the pedestrian bridge with both hands resting on top of the metal guardrail, looking down the river. No harbor or Opera House.

The person wears the same latest outfit in both images, based on the user's street-style reference: relaxed black jacket over a white crew-neck T-shirt, loose light-wash blue jeans, clean white low-top sneakers, dark sunglasses and a subtle silver watch. His dark medium-length hair is visible; the earlier beige quarter-zip, cream trousers, scarf and brown loafers were superseded by this request. Keep the visible back-view build and dark hair from the user's supplied personal photo. Do not replace him with the style-reference model or another person. The supplied style photo is for clothing and accessories, not facial identity or street location.

These are **AI-generated source stills for visual approval**, not real footage, screenshots of the reference, completed video frames, or evidence of MAGI-2 output. They use practical light, subdued colors, slight photographic imperfections, and plausible architecture. Maintain horizontal 16:9 compositions; the final comparison places each in half of a vertical 9:16 canvas. Review closeups for AI artifacts before converting to video, especially flag geometry, crowd faces, hands, and bridge structure.

## Transition plan after approval

- **0–2.4 seconds, 1 → 2:** Hold the pregame arena briefly, then speed-ramp toward the visible courtside U.S. flag. The same flag fills the lens around 1.8–2.2 seconds; its folds reveal the Chicago riverfront flag. The lower comparison makes a plain dissolve from arena to flag/city.
- **3–6 seconds, 2 → 3:** Continue along the riverfront architecture and pass through a plausible gallery entrance. City lines and flag folds resolve into the painting's broad diagonal brushstrokes. Settle into the gallery's eye-level back view of the user. The lower comparison dissolves from flag/city to gallery.
- **7–10 seconds, 3 → 4:** Push toward the painting; blue strokes resolve into river water while darker diagonal marks take on the real bridge's steel depth. Carry the same user onto the bridge, preserving the black jacket, white T-shirt, loose light-wash jeans, white sneakers, body shape, dark hair and camera side. His hands settle naturally onto the guardrail. The lower comparison dissolves from gallery to bridge.
- **11–15 seconds, 4 → 1:** Move under the bridge into shadow; use the dark occlusion to return through the arena concourse and recover the original high basketball angle, completing the loop. The lower comparison dissolves from bridge to arena.

Use the user's base prompt about a physically continuous camera move, stable depth, realistic lighting, and smooth color/shadow/texture continuity. Add each transition's route and scene-specific anchors above. Avoid a generic dissolve in the AI row, warped people, camera teleportation, sudden light jumps, floating objects, pristine CGI textures, or impossible architecture. Generate each bridge using the approved start and end frames when MAGI-2 is available; inspect output before claiming a seamless cut. Preserve the feeling of real documentary footage, not a polished AI concept render.

For the eventual comparison video, label the upper row **With MAGI-2 Transitions** only when the final upper footage was actually generated with MAGI-2. Label the lower row **Original Shots**. Do not claim MAGI-2 generated these current stills or a preview transition.

## Approval gate

The user rejected the first arena-to-Chicago MAGI-2 test because the basketball motion looked unnatural and the transition missed the reference. The revised [first test](FIRST_TRANSITION_TEST.md) and [second test](SECOND_TRANSITION_TEST.md) were accepted for moving on. Show the [full 16-second loop](previews/chicago-passage-full-loop.mp4), including the [third](THIRD_TRANSITION_TEST.md) and [fourth](FOURTH_TRANSITION_TEST.md) transitions, for review. This is the upper continuous journey only; the split-screen source-shot comparison and final sound/edit polish remain separate work.
