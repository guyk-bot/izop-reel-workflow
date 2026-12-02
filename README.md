# iZop reel workflow

This repository is a portable creative workflow for studying an Instagram reel, designing an original iZop AI campaign in a similar **instructional structure**, generating its assets, and preparing a useful keyword-delivered guide. The published web guide lives in the separate [iZop app repository](https://github.com/guyk-bot/iZop/blob/main/docs/RESOURCE_GUIDE_PLAYBOOK.md).

## Start here

- [New-chat context and copyable continuation prompt](CONTINUE_HERE.md): final decisions, rejected approaches, both repos, campaign boundaries, search-first captions, branding and finish-before-push rules.

- [Active landmarks distribution task](campaigns/landmarks-after-dark/README.md): Resources search/media viewer, rotated landscape sizing, Sahara Aura Farming branded reel and six saved social drafts pending approval.

- [Claude handoff](CLAUDE.md): instructions and the current approval gate.
- [Eight-platform publishing review](PUBLISHING_REVIEW.md) for the saved iZop AI previews and approval.
- [Selected music samples](music%20samples/README.md): 11 MP3 audition files in four collections, with a portable file index and production-use notes.
- [Current campaign: Moonlit Silver](campaigns/moonlit-silver/README.md): reference analysis, decisions, assets and next actions.
- [Published customer guide](https://www.izop.ai/help/resources/moonlit-silver): mobile-friendly images and copyable prompts. The [older editable Google Doc](https://docs.google.com/document/d/1kKFhw_YgMuJzsx_JbwF2WS7QaN0Uy7GnWmeNgFDHygs/edit?usp=drivesdk) remains an archival working copy, private to `guykogen@izop.ai`.
- [Repository mirror of the guide](campaigns/moonlit-silver/APPROVAL_GUIDE.md): readable without Google Drive access.
- [Video prompting notes](video-prompting.md): general guidance; live model capabilities and prices must be checked in iZop before use.
- [Keyword delivery workflow](KEYWORD_DELIVERY_WORKFLOW.md): reusable per-post setup for a different computer, with a [copyable manifest](templates/post-delivery.json).
- [Manual Instagram upload limitation](KEYWORD_DELIVERY_WORKFLOW.md#if-the-reel-is-uploaded-manually-with-meta-library-music): email-links posts need the [verified Reel-linking feature](https://github.com/guyk-bot/iZop/blob/main/docs/MANUAL_INSTAGRAM_REEL_KEYWORD_LINKING.md) before their keywords can work.

The user requested **one first horse video for approval using MAGI-2 only**. The revised images have not been animated. The [published web guide](https://www.izop.ai/help/resources/moonlit-silver) shows image pairs, copyable prompts and varied offers linked to the [10-minute setup booking page](https://www.izop.ai/demo). Three earlier MAGI-2 generation attempts failed before output; two more quote requests on 29 November 2026 reported MAGI-2 temporarily unavailable at Yir before a job started. No Sparks were charged for these failures. The earlier [`prior-reel-preview.mp4`](campaigns/moonlit-silver/prior-reel-preview.mp4) is an abandoned direction kept only to show what the user rejected.

## Repeatable production process

1. **Inspect the source reel frame by frame.** Record each beat's screen layout, first/last images, camera path, product reveal, result clip, duration, caption keyword and guide structure. Classify each beat as product-to-animal, animal-to-detail, angle change, prompt-only, or multiple references. Do not assume every pair is a before/after transformation.
2. **Extract the useful grammar, then create a distinct campaign.** Preserve what helps teach the method, while changing the subjects, product designs, lighting, layout and pacing. Never reproduce a source brand's assets or exact composition.
3. **Offer three visual directions.** Each needs a short concept, shot sequence, draft frames, keyword and guide outline. The user chooses before full production.
4. **Make full-size stills for the chosen direction.** Present each first/last pair and an ensemble or CTA frame. Check product identity, anatomy, lighting and camera geometry. The user approves these images before any paid video generation.
5. **Prepare the guide as an iZop Resources web page.** Include the actual images, one-click copyable frame and video prompts, and direct offer links. Follow the [site playbook](https://github.com/guyk-bot/iZop/blob/main/docs/RESOURCE_GUIDE_PLAYBOOK.md) and mirror core creative decisions in this repository so a collaborator on another computer has full context.
6. **Quote and test one video shot.** Use iZop's live model list and `quote_media_generation`. Generate only after exact quote approval or when that quote explicitly returns `autoApprove: true`. Record the model, settings, quote and task ID. Inspect the opening, midpoint and ending for product continuity.
7. **Generate the remaining shots, then assemble.** Keep one camera move per shot. Use a cut when a product-only frame to animal frame morphs the jewellery. Check the full vertical reel at phone size and add licensed or platform audio if desired.
8. **Update the guide with verified settings.** Distinguish tested prompts from concepts. Prepare the requested drafts and keyword reply, then follow the [eight-platform publishing review](PUBLISHING_REVIEW.md) at publication approval.

The campaign data should drive the frame pairs, reel cards and guide from one source. This repository's [Moonlit Silver build script](campaigns/moonlit-silver/build_approval.py) is an early reproducible example, not a full automation system.

## Working with iZop

The iZop connection may be configured differently in Cursor, Claude or Codex. Never copy an API token, bearer header, browser cookie or private link credential into this repository. Use the connected tools available in the current environment. Quote every generation and check live prices; older Spark amounts and model capabilities in historical notes may have changed. Use the **iZop AI** brand for this campaign. Do not publish to Guy Kogen's personal brand.

The comment keyword for the current concept is `MOONLIT`. Its proposed [delivery manifest](campaigns/moonlit-silver/post-delivery.json) points to the public web guide, but it is **not active**: the final reel and social post do not exist yet. The Instagram follow check and guide-link delivery are implemented for `content_guide` campaigns in the iZop server; follow [the repeatable setup](KEYWORD_DELIVERY_WORKFLOW.md) and test the whole flow on each published post. The Google Doc is only an approval workspace.

## Rebuild the approval artifacts

The original 16:9 PNG frames are in [`campaigns/moonlit-silver/frames/`](campaigns/moonlit-silver/frames/). The build script makes the storyboard PNG and compact PDF from those files:

```bash
python -m pip install -r requirements.txt
python campaigns/moonlit-silver/build_approval.py
```

The Google Doc is edited in Google Docs; the script does not overwrite it. The repository includes the generated storyboard and PDF for offline review.
