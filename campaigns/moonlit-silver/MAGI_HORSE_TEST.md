# First horse video test — MAGI-2

On 29 November 2026, the user explicitly authorized **only the first horse video** and specified **MAGI-2**. Do not switch models to complete this test.

## Intended input

- First frame: [`frames/01_horse_first.png`](frames/01_horse_first.png), the silver sapphire ornament alone on navy velvet.
- Last frame: [`frames/01_horse_last.png`](frames/01_horse_last.png), the black horse wearing that ornament.
- Model: MAGI-2 (`yir-magi-2`).
- Mode: `frames-to-video`, first image URL then last image URL.
- Aspect ratio: `adaptive`; output resolution: `1080p`; duration: `5` seconds; new audio: disabled.

Prompt submitted:

> Luxury jewellery commercial, five seconds. Begin with a crisp macro of the exact silver filigree brow ornament and oval royal-blue sapphire resting on midnight-blue velvet. Hold the product for a beat. Make one clean match cut, not a morph, to the same black horse wearing that exact ornament above its eyes in a three-quarter portrait. After the cut, the horse breathes subtly and the camera makes a gentle push-in. Preserve the gemstone color, curved silver band, filigree, horse identity and cool navy lighting. No jewellery materializing, no extra objects or animals, no text, no logos.

## Result

Three fresh iZop quotes each returned `20 Sparks` and `autoApprove: true`. Each ensuing generation request failed immediately with: `MAGI-2 availability or price changed. No video was started.` All returned `chargedCost: 0` and `refundedCost: 0`. There is **no MAGI-2 output to review** from these attempts. The third attempt followed the CTA update to the visual Google Doc.

The two input frames were temporarily uploaded to the user's private Google Drive `ChatGPT` folder for the iZop request. The repository's copies are permanent. For a future retry, get fresh accessible image URLs and a fresh quote; do not reuse expired transfer URLs or stale quote IDs.

## Latest attempt, 29 November 2026

The user requested the first horse video again for approval, still using MAGI-2 only. The public first and last frames are now available at `https://www.izop.ai/resources/moonlit-silver/01_horse_first.png` and `https://www.izop.ai/resources/moonlit-silver/01_horse_last.png`; both returned HTTP 200 with `image/png`.

The iZop connection for the `iZop AI` brand worked, and the live model list advertised `yir-magi-2` with `frames-to-video`, adaptive aspect, 1080p, and five seconds. Two fresh `quote_media_generation` calls using these frame URLs, the prompt above, five seconds, and audio off both returned: `MAGI-2 is temporarily unavailable at Yir. Choose another model or try again later.` The failure occurred before a quote ID or generation job was created, so no video was made and no Sparks were charged. A Library search for `horse`, `moonlit`, and `magi` found no matching saved clip. Do not substitute another model for this approval test without a new user instruction.

## Retry later on 29 November 2026

At the user's request, the same first-horse `yir-magi-2` frames-to-video job was quoted again with the public first/last frame URLs above, the exact five-second prompt above, 1080p, adaptive aspect and audio off. The live model list still advertised MAGI-2 and the iZop AI connection was authorized, but `quote_media_generation` again returned `MAGI-2 is temporarily unavailable at Yir. Choose another model or try again later.` No quote ID or generation job was created; this read-only quote attempt did not spend Sparks. The first horse clip remains ungenerated.

## Successful first-shot test, 1 December 2026

The same five-second request succeeded through the MAGI-2 backup provider. The quote was 20 Sparks and auto-approved. The completed response reported `chargedCost: 0`. The original result is a 1920 × 1080 silent video at 25 fps.

- iZop task: `yir_2c6ff89c-cbaf-41ea-9828-bda053bdcbcb`
- Library asset: `video-6f6a70a9071e23c01b53ddffb9d2dc6aae788202b6401f7a11c739337bb707da`
- [Original five-second render](https://pub-185d2493605042cdb0240cebb5d78634.r2.dev/ai-studio/cmrxgd9oc000e8x35ji7tp2zf/6f6a70a9071e23c01b53ddffb9d2dc6aae788202b6401f7a11c739337bb707da.mp4)
- [clean-cut horse review](horse-magi2-clean-cut-review.mp4): 3.08 seconds, 77 frames. The model dissolved through the horse reveal. The edit retains frames 0–52 for the ornament and 101–124 for the horse and joins them with a straight cut, removing the overlapping images. Both shots retain their original speed.

The clean cut was used in the [complete four-animal review reel](moonlit-silver-social-review.mp4), which is ready for review. Social publishing remains pending.
