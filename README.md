# iZop reel workflow

This repository is a portable creative workflow for studying an Instagram reel, designing an original iZop AI campaign in a similar **instructional structure**, generating its assets, and preparing a useful keyword-delivered guide. It is separate from the iZop web app. Do not edit or commit anything into the app repository while working here.

## Start here

- [Claude handoff](CLAUDE.md): instructions and the current approval gate.
- [Current campaign: Moonlit Silver](campaigns/moonlit-silver/README.md): reference analysis, decisions, assets and next actions.
- [Visual editable approval guide](https://docs.google.com/document/d/1kKFhw_YgMuJzsx_JbwF2WS7QaN0Uy7GnWmeNgFDHygs/edit?usp=drivesdk): the current native Google Doc, with a cover and paired images, private to `guykogen@izop.ai`. It replaces the plain-text layout of the [earlier draft](https://docs.google.com/document/d/1TtlZxQI8EPb94hX9iIpyZNb2AS5OeyhIDy9KjrFUP2A/edit?usp=drivesdk).
- [Repository mirror of the guide](campaigns/moonlit-silver/APPROVAL_GUIDE.md): readable without Google Drive access.
- [Video prompting notes](video-prompting.md): general guidance; live model capabilities and prices must be checked in iZop before use.

The current campaign is **waiting for user approval of its images and Google Doc**. The revised images have not been animated. The Google Doc and four-page PDF now contain four varied, linked offer cards inside the content after the animal sections. All CTA links go to the [10-minute setup booking page](https://www.izop.ai/demo). The customer guide has only paired images and copyable first-image, last-image and video prompts; its inspiration analysis remains internal. Three MAGI-2 attempts for the horse were quoted and auto-approved, but all returned an availability/price error before a video started; no Sparks were charged. The earlier [`prior-reel-preview.mp4`](campaigns/moonlit-silver/prior-reel-preview.mp4) is an abandoned direction kept only to show what the user rejected.

## Repeatable production process

1. **Inspect the source reel frame by frame.** Record each beat's screen layout, first/last images, camera path, product reveal, result clip, duration, caption keyword and guide structure. Classify each beat as product-to-animal, animal-to-detail, angle change, prompt-only, or multiple references. Do not assume every pair is a before/after transformation.
2. **Extract the useful grammar, then create a distinct campaign.** Preserve what helps teach the method, while changing the subjects, product designs, lighting, layout and pacing. Never reproduce a source brand's assets or exact composition.
3. **Offer three visual directions.** Each needs a short concept, shot sequence, draft frames, keyword and guide outline. The user chooses before full production.
4. **Make full-size stills for the chosen direction.** Present each first/last pair and an ensemble or CTA frame. Check product identity, anatomy, lighting and camera geometry. The user approves these images before any paid video generation.
5. **Prepare the guide as an editable Google Doc.** Include the actual images, copyable frame prompts, proposed motion directions, continuity checks and an iZop action. Mirror the text and images in this repository so a collaborator on another computer has full context. The user approves the guide before video generation.
6. **Quote and test one video shot.** Use iZop's live model list and `quote_media_generation`. Generate only after exact quote approval or when that quote explicitly returns `autoApprove: true`. Record the model, settings, quote and task ID. Inspect the opening, midpoint and ending for product continuity.
7. **Generate the remaining shots, then assemble.** Keep one camera move per shot. Use a cut when a product-only frame to animal frame morphs the jewellery. Check the full vertical reel at phone size and add licensed or platform audio if desired.
8. **Update the guide with verified settings.** Distinguish tested prompts from concepts. Prepare an Instagram/Facebook draft and keyword reply; publish or schedule only after the user approves the exact final preview.

The campaign data should drive the frame pairs, reel cards and guide from one source. This repository's [Moonlit Silver build script](campaigns/moonlit-silver/build_approval.py) is an early reproducible example, not a full automation system.

## Working with iZop

The iZop connection may be configured differently in Cursor, Claude or Codex. Never copy an API token, bearer header, browser cookie or private link credential into this repository. Use the connected tools available in the current environment. Quote every generation and check live prices; older Spark amounts and model capabilities in historical notes may have changed. Use the **iZop AI** brand for this campaign. Do not publish to Guy Kogen's personal brand.

The comment keyword for the current concept is `MOONLIT`. The iZop app reportedly has a follow check and guide-link delivery flow; verify its current behavior before relying on it. The Google Doc is an **approval workspace**, not a public delivery link. If the final guide is sent to commenters, create a reviewed, accessible delivery copy and test the full flow.

## Rebuild the approval artifacts

The original 16:9 PNG frames are in [`campaigns/moonlit-silver/frames/`](campaigns/moonlit-silver/frames/). The build script makes the storyboard PNG and compact PDF from those files:

```bash
python -m pip install -r requirements.txt
python campaigns/moonlit-silver/build_approval.py
```

The Google Doc is edited in Google Docs; the script does not overwrite it. The repository includes the generated storyboard and PDF for offline review.
