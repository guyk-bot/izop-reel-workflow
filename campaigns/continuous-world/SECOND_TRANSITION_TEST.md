# Second transition test — MAGI-2

The user approved moving on to the second Chicago Passage bridge on 30 November 2026: Chicago riverfront and flag → gallery painting. The third and fourth bridges remain ungenerated.

## Inputs and settings

- First frame: `images/02-us-flag-chicago.png`, iZop Library asset `upload-1796049243212-1-yyhu7n`.
- Last frame: `images/03-gallery-painting.png`, iZop Library asset `upload-1796051378387-0-hb8fyi`.
- Model: MAGI-2 (`yir-magi-2`), frames-to-video, adaptive 16:9, 1080p, 4 seconds, audio off.
- Quote: 16 Sparks, `autoApprove: true`; quote ID `fe6fadc0-04cb-4925-9bc5-a7f7da08dc95`.
- Generation task: `yir_2c98f3ce-5612-4264-93fe-517e30bf265d`.
- Result Library asset: `video-1649c058439af29f2f5fa3f4f09adedf1e2ec17c669ad8ce47bddd2f7551b100`.
- [Playable second clip](https://pub-185d2493605042cdb0240cebb5d78634.r2.dev/ai-studio/cmrxgd9oc000e8x35ji7tp2zf/1649c058439af29f2f5fa3f4f09adedf1e2ec17c669ad8ce47bddd2f7551b100.mp4).
- iZop reported `status: succeeded` and `chargedCost: 0` at completion.

Prompt used:

> A single continuous photoreal forward camera move between the supplied Chicago riverfront first frame and gallery last frame, four seconds. Begin with the U.S. flag, river, bridge and warm skyline in the exact first composition. Let the flag flutter naturally while the camera moves forward and slightly down toward the dark pedestrian opening beneath the bridge and riverside stone architecture. Speed-ramp through that real rectilinear opening: stone edges and shadow pass close to the lens, with brief natural motion blur and continuous perspective. The dark passage becomes the entrance corridor of a Chicago art gallery; light warms and softens as the camera travels forward toward the large original cobalt, teal, orange and cream abstract painting. Ease out at the exact supplied last composition with the same back-facing man already standing still before the painting in his black jacket, white T-shirt, loose light-wash jeans and white sneakers. Keep his body, hair, clothing, gallery walls and artwork stable. The flag stays outdoors and does not transform into art. No dissolve, teleport, impossible architecture, extra people, walking or morphing person, warped painting, signs or text.

The reference's second passage moves from a held skyline and flag view around 4.5 seconds, under a rectilinear architectural opening around 5.25–5.75 seconds, through an interior corridor around 6.0–6.5 seconds, and settles on the back-facing person and artwork by about 7.0 seconds. See [REFERENCE_FRAME_ANALYSIS.md](REFERENCE_FRAME_ANALYSIS.md) for the observed frame timings and limits.

## Result and inspection

The 4-second 1920 × 1080 output was inspected at 0.25-second intervals. It holds the city and flag through roughly 1.05 seconds, descends toward a stone opening around 1.3–1.8 seconds, enters a darker corridor around 2.05–2.8 seconds, and eases into the gallery around 3.05–3.8 seconds. The painting and standing man are already visible at the corridor's far end before the camera reaches them. The man remains mostly still; no obvious invented walking action or gross body morph was seen in the sampled frames. The transition follows the reference's city → architectural opening → interior → artwork grammar. The user should review its motion at playback speed before the third bridge is generated.
