# Video prompting notes (Seedance 2.0 and MAGI-2)

Read the current campaign's README and approval status first. This file contains reusable prompting guidance and an older rain-runner example. It is not authorization to generate a video. The user has now requested one Moonlit Silver horse test with MAGI-2 only; current provider availability is recorded in `campaigns/moonlit-silver/MAGI_HORSE_TEST.md`.

Saved 28 Nov 2026 from BytePlus, Runway, Replicate, WaveSpeed, Kie, and creator notes. Links at the bottom. Model capabilities, prices and field names may have changed; check the live iZop quote and model list before production.

## Pick one input mode

Seedance 2.0 has three modes. They cannot be mixed in one request.

| Mode | What we send | When |
|---|---|---|
| Prompt only | Text | We do not care about a locked look. Weakest match to stills we already like. |
| First frame, optional last | 1 still, or start + end of the **same shot** | The clip is one camera setup. Opening (and ending) must match those stills. |
| References | Up to 9 images (2.0) | Identity, style, or set. Not an exact first frame. |

Do not send first/last frames and reference images together. The API rejects it or ignores one of them.

On iZop:

- First + last → `videoMode: frames-to-video` (MAGI-2) or Seedance image-to-video with first and last URLs.
- First only → `image-to-video`.
- Several stills for identity → Seedance reference / `referenceImageUrls`. Do not also pass first/last.

MAGI-2 in this project is still `yir-magi-2`, `frames-to-video`, `adaptive` aspect, first URL then last URL. Minimum 4 seconds, maximum 30. 4 seconds is the **minimum**, not the maximum.

Seedance 2.0 on iZop: model id `wavespeed-seedance-2`. 4–15 seconds. 720p was about 129 Sparks per clip when last listed. Quote every time.

## One shot per generation

- One location. One camera move. BytePlus: do not stack several camera moves in one prompt.
- A cut is a **new clip**, not a morph inside one generation.
- In Moonlit Silver, the horse starts with the ornament alone and ends with a horse wearing it. If a direct first/last generation morphs the jewellery, create two short shots and join them with a deliberate cut and matched highlight.
- Apartment → rooftop as first/last of one job will smear the room into the roof. Do not do that.
- If the story has three beats in three places, make **three short clips** (4 seconds is enough for one beat). Stitch them in the carousel or the editor.
- Give a scare or a punchline at least about 2 seconds.

## What goes in the prompt

The still already has face, clothes, palette, and layout. Do not re-describe those.

Write only:

- Motion (what happens)
- Camera (one move, start and end)
- Timing
- What must not change
- Audio if we want it
- Constraints: no text, no logos, no extra people unless named

I2V template:

`Preserve [face, yellow hoodie, rain, night city] exactly. Only [motion] changes. Camera: [one move]. Constraint: [no text, no extra people].`

Lock only the fragile bits. Locking “everything” freezes the clip.

## How many images

Fewer, cleaner refs beat the maximum.

- **First/last mode:** two stills of the **same shot**. That is the pair. No extra sheets.
- **Reference mode:** BytePlus’s working set is about **4–5 assets**, not 9. Example: 1–2 character images, 1 scene, optional 1 motion video, optional 1 audio.
- **Character on Seedance 2.0:** one headshot (face only, little else) plus one full-body (outfit). Do not put front/side/back on one sheet on 2.0 — extra angles can be read as extra people.
- Do not label names on the image. Map Image 1 / Image 2 in the prompt.
- High-res, plain background, same lighting if we make a sheet.

Prompt-only is for tests when we have no still we care about.

## First-trial rule for this project

Highest chance of a usable first take:

1. Split the story into shots.
2. For each shot, generate a first still and a last still of that **same** place.
3. Quote Seedance 2.0 (or MAGI-2 if the user asked for MAGI) at 4–5 seconds, 720p unless they asked 1080p.
4. Prompt motion only. One camera.
5. Do not generate until the quote is approved, unless `autoApprove` is true.

Do not put the whole house → street → roof story in one 10-second first/last job.

If they insist on one long clip that changes location, switch to **reference mode** (character stills, not first/last) and warn that the first frame will not be pixel-exact.

## Historical rain-runner plan (28 Nov 2026; not the active campaign)

Horizontal 16:9. No provocative clothing. Seedance 2.0, 720p, three clips × 4 seconds.

| Clip | Beat | First still | Last still | Camera |
|---|---|---|---|---|
| 1 | Phone call | One person at the rain window (redo if the still shows two people) | Same window, he turns to leave | Slow push-in |
| 2 | Hood + lightning | The hood-up lightning still they liked | Same roof, hood on, he starts to run | Low, almost locked |
| 3 | Sprint + leap | Mid-run on the wet roof | Leap toward the water tower | Side track |

Quote all three before generating any of them.

## Sources

- BytePlus Seedance 2.0 prompt guide: https://docs.byteplus.com/docs/en/modelark/seedance-2-0-prompt-guide.md
- Runway: Creating with Seedance 2.0: https://help.runwayml.com/hc/en-us/articles/50488490233363-Creating-with-Seedance-2-0
- Replicate Seedance 2.0 inputs: https://replicate.com/bytedance/seedance-2.0/llms.txt
- WaveSpeed I2V: https://wavespeed.ai/models/bytedance/seedance-2.0/image-to-video
- WaveSpeed reference-to-video: https://wavespeed.ai/models/bytedance/seedance-2.0/reference-to-video
- Kie / ByteDance exclusive modes: https://docs.kie.ai/market/bytedance/seedance-2
- I2V field notes: https://github.com/emily2040/seedance-2.0/blob/HEAD/references/i2v-guide.md
- Character consistency (from BytePlus): https://jutsustudio.com/blog/seedance-character-consistency/
- Higgsfield tutorial: https://higgsfield.ai/blog/generating-with-seedance-2-0
