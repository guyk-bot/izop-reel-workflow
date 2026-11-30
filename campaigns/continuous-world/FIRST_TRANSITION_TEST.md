# First transition tests — MAGI-2

On 30 November 2026, the user authorized **only the first Chicago Passage transition** for review: basketball arena → American flag and Chicago river. The remaining transitions have not been generated. The first test below was rejected for unnatural player movement and a transition unlike the reference.

## Inputs and settings

- First frame: `images/01-basketball-arena.png`, saved in iZop Library as `upload-1796049243211-0-aha5hu`.
- Last frame: `images/02-us-flag-chicago.png`, saved in iZop Library as `upload-1796049243212-1-yyhu7n`.
- Model: MAGI-2 (`yir-magi-2`), `frames-to-video`.
- Aspect: adaptive from the 16:9 frames. Output: 1920 × 1080, 4 seconds, audio off.
- Quote: 16 Sparks, `autoApprove: true`; quote ID `a86b29ad-36ad-4907-95df-60eb4bea4d36`.
- Generation task: `yir_a98c5cd8-e7d0-4725-97bf-8b0277082875`.
- Result Library asset: `video-4f787c3f4723f6916f85fe2bb9ef25a9b7260a8e1df70790a38c3c18741a5cad`.
- [Playable clip](https://pub-185d2493605042cdb0240cebb5d78634.r2.dev/ai-studio/cmrxgd9oc000e8x35ji7tp2zf/4f787c3f4723f6916f85fe2bb9ef25a9b7260a8e1df70790a38c3c18741a5cad.mp4).
- iZop reported `status: succeeded` and `chargedCost: 0` at completion.

Prompt used:

> One physically continuous, forward-moving camera shot, four seconds. Begin at the exact high crowd viewpoint of the basketball arena. Push toward a bright upper concourse opening with stable perspective and believable crowd movement. A nearby piece of fabric passes close across the lens; its folds and shadows lead naturally into the American flag beside the Chicago river and skyline in the supplied last frame. Preserve real architectural depth, late-afternoon light, natural texture, and the flag's correct geometry. Smooth color and shadow continuity. No dissolve, jump cut, camera teleportation, warped faces, extra text, logos, or pristine CGI surfaces.

## First test: rejected

The opening matches the high arena viewpoint. Around 1.8 seconds, a large flag fills much of the frame and several people appear in a bright indoor passage. The ending reaches the intended flag and Chicago river view. The user rejected the unnatural basketball action and invented concourse transition. Do not publish this version as an approved result.

## Revised pregame test: awaiting approval

- New first frame: `images/01-basketball-arena-pregame-v2.png`, saved in iZop Library as `upload-1796050381667-0-q0qmd1`. Both teams stand beside their benches, the court is clear, and a ceremonial U.S. flag is visible at the right sideline.
- Last frame: the same `images/02-us-flag-chicago.png`.
- Model and settings: MAGI-2 (`yir-magi-2`), frames-to-video, adaptive 16:9, 1080p, 4 seconds, audio off.
- Quote: 16 Sparks, `autoApprove: true`; quote ID `6fcd073e-78af-41a1-883b-d22e7ddaf01a`.
- Generation task: `yir_bed9ab73-34b2-4ca2-858f-c33ef0280456`.
- Result Library asset: `video-dd4df1fa9af62023f1587fb11b776691fa614fc0dd1276e9ad4185c70c787da3`.
- [Playable revised clip](https://pub-185d2493605042cdb0240cebb5d78634.r2.dev/ai-studio/cmrxgd9oc000e8x35ji7tp2zf/dd4df1fa9af62023f1587fb11b776691fa614fc0dd1276e9ad4185c70c787da3.mp4).
- iZop reported `status: succeeded` and `chargedCost: 0` at completion.

Prompt used:

> One continuous photoreal camera move, matching the supplied first and last frames. Start in the high, wide pregame basketball arena: empty court, both teams remain standing by their benches, spectators mostly still. The camera holds briefly, then makes a rapid, smooth forward push with a subtle rightward steer directly toward the real U.S. flag held at the right sideline. Increase speed and natural radial motion blur as the flag grows from a courtside detail to fill the entire lens. For one brief beat, only red, white and blue fabric folds are visible. Continue the same forward motion through the fabric; the folds resolve into the large U.S. flag beside the Chicago River in the supplied last frame. Ease out into the exact final city composition, with flagpole at left and bridge and skyline in depth. Keep the flag's stars and stripes coherent, physics plausible and camera path continuous. No basketball play, dribbling, running, invented moving players, concourse, person walking through the transition, dissolve, teleport, or unrelated flag.

Frame inspection at 0.25-second intervals: the arena and still teams hold through roughly 1.25 seconds; the push reaches the courtside flag at about 1.55–1.80 seconds; flag fabric fills the view around 2.05–2.30 seconds; Chicago appears around 2.55 seconds and settles through the end. This follows the reference's flag bridge more closely; the user must judge the look before any later transitions are generated. See [REFERENCE_FRAME_ANALYSIS.md](REFERENCE_FRAME_ANALYSIS.md) for reference timing and evidence limits.

