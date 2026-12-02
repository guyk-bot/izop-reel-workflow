# Moonlit Silver — current campaign

The [white social reel](moonlit-silver-white-sahara.mp4) uses the corrected 19-second cut with a white frame-pair layout, iZop branding and MAGI-2 typography on all five scenes. Generation provenance stays in the [source manifest](horse-option-04/magi2-finale-matched/cuts.json), including the Seedance 2.0 horse source. The soundtrack is “Sahara” by STRLGHT from the Aura Farming shortlist, starting at 26.333333 seconds of the authorized full source. The [social captions](white-sahara-captions.json) lead with the live guide URL and include five hashtags each.

The [iZop Resources update](https://github.com/guyk-bot/iZop/commit/8f45823) adds the result-only 19-second film, current generation frames, recorded image and video prompts, and the group finale to the [public Moonlit Silver guide](https://www.izop.ai/help/resources/moonlit-silver). The guide credits MAGI-2 on four shots and Seedance 2.0 on the horse opening. Its media and page code are in the iZop app repository.

To reproduce the white export, run the following from this directory using the authorized full track saved in iZop Library.

```sh
python build_reel_v3.py horse-option-04/magi2-finale-matched moonlit-silver-white-sahara.mp4 --white --music /path/to/sahara-full-source.mp3 --music-start 26.333333
```

The [19-second navy edit](moonlit-silver-matched-jewellery.mp4) supplies the shots for the white social reel and the Resources video. Its [three-second MAGI-2 finale](horse-option-04/magi2-finale-matched/moonlit-ensemble-magi2-three-seconds.mp4) uses the existing group footage and a tracked correction to two pieces. The hare wears its open silver crescent and peach moonstone. The wolf wears its solid silver bangle with a single rectangular amethyst. Both pieces follow their individual close-up references.

To rebuild, install Pillow, NumPy, OpenCV (`opencv-python`) and `imageio-ffmpeg`, then run these commands from this directory. The [cut manifest](horse-option-04/magi2-finale-matched/cuts.json) records the sources, jewellery references, image edit prompt and timing. The [previous export](moonlit-silver-magi2-finale.mp4) contains the uncorrected group footage.

```sh
python horse-option-04/magi2-finale-matched/match_jewellery.py horse-option-04/magi2-finale/moonlit-ensemble-magi2-three-seconds.mp4 horse-option-04/magi2-finale-matched/corrected-ensemble.png horse-option-04/magi2-finale-matched/moonlit-ensemble-magi2-three-seconds.mp4
python build_reel_v3.py horse-option-04/magi2-finale-matched moonlit-silver-matched-jewellery.mp4
```

The [five-second horse retake](horse-v4/moonlit-horse-v4-review.mp4) is ready for review. A centred portrait pushes into a forehead macro, keeping a mirrored silver arc and all five stones readable throughout. [Frames, prompts and generation record](horse-v4/shot.json) are saved with the clip. The retake is a standalone candidate; if it is selected for the reel, match the new headpiece in the ensemble before rebuilding.

The [new 22-second Moonlit Silver reel](moonlit-silver-v3-review.mp4) is the current review cut. It animates the [new jewellery frame pairs](frames-v3/review-pairs.jpg) with MAGI-2 and adds an original stereo score. It shows the tourmaline headpiece, moonstone necklace, garnet earring, and amethyst bracelet before a moving group finale with the Resources CTA.

The cut is 1080 × 1920 at 25 fps. The horse takes 5 seconds, the hare, stag and wolf take 4 each, and the finale takes 5. The [image prompts](frames-v3/prompts.json) and the [video prompts, clips and timing](reel-source-v3/cuts.json) are saved here. To rebuild, install Pillow, NumPy and `imageio-ffmpeg`, then run `python build_reel_v3.py reel-source-v3 moonlit-silver-v3-review.mp4` from this directory. The site guide still shows the earlier set. Review and update the guide before publishing this cut.

## Where to review it

- **Current visual Google Doc:** [Moonlit Silver visual approval guide](https://docs.google.com/document/d/1kKFhw_YgMuJzsx_JbwF2WS7QaN0Uy7GnWmeNgFDHygs/edit?usp=drivesdk). A native editable document with one paired image, three copyable prompts and a linked offer card after each animal section. Created in the `ChatGPT` folder of `guykogen@izop.ai` Google Drive. It is private to that account; it is not yet a public keyword-delivery link.
- **Older plain-layout Doc:** [previous approval draft](https://docs.google.com/document/d/1TtlZxQI8EPb94hX9iIpyZNb2AS5OeyhIDy9KjrFUP2A/edit?usp=drivesdk), retained for history. Use the visual guide above for current review.
- **Offline text mirror:** [APPROVAL_GUIDE.md](APPROVAL_GUIDE.md). Use this when the Google account is unavailable to Claude.
- **Visual overview:** [storyboard PNG](moonlit-silver-v2-storyboard.png), [four-page customer guide PDF](moonlit-silver-v2-approval-guide.pdf), and the nine original [frame images](frames/).
- **Reference:** [VISYN animal jewellery reel](https://www.instagram.com/visyn.ai/reel/DVyws2VD_Rd/) and the user's two [screenshots](references/).
- **Frame-by-frame observations:** [REFERENCE_ANALYSIS.md](REFERENCE_ANALYSIS.md).
- **MAGI-2 first-shot attempt:** [MAGI_HORSE_TEST.md](MAGI_HORSE_TEST.md), including the exact request and the no-charge failure.
- **Keyword delivery draft:** [post-delivery.json](post-delivery.json) and the [reusable other-computer workflow](../../KEYWORD_DELIVERY_WORKFLOW.md). The manifest is ready to attach after the final reel/post is approved; no social post automation is active yet.
- **Earlier rejected motion preview:** [prior-reel-preview.mp4](prior-reel-preview.mp4). It is kept only as a record of why the concept was revised.

## User intent and decisions

The user wants to create original iZop AI marketing posts that borrow the reference reel's *teaching grammar*: show how an AI animal jewellery video was made, then deliver a useful guide through a comment keyword. They do not want an exact copy of VISYN's designs, animals, branding or effects.

The user selected **Moonlit Silver** from three animal jewellery directions. The cast is black horse, silver-brown hare, stag and grey wolf. The visual palette stays **midnight blue with cool light and silver jewellery** for this campaign; the user liked the reference's white teaching background but explicitly said to keep this campaign's existing background for now.

The user corrected two mistakes:

1. An early fragrance concept did not relate to the jewellery reel. The campaign must show jewellery and animals.
2. The first generated reel used similar animal portraits and small head turns in every shot. The reference actually alternates between **jewellery first → animal wearing it**, **animal first → jewellery detail**, and varied zooms and angles. The user wants images and an editable guide approved **before** any revised videos are generated.

## What the reference shows

The reel was inspected at 15 points across a 43.5-second runtime. The user's first screenshot shows a jewel close-up as the first frame and a panther wearing jewellery as the last frame. The second shows a peacock wide shot followed by a pendant macro. Other sampled portions show a swan progressing across a scene, animal portraits leading into jewel details, and an ensemble closing scene. The on-screen instructional design shows input frames above a generated result; the caption asks viewers to comment `PDF`. The original guide was a native Google Doc titled [Swarovski AI Animal Jewelry Guide](https://docs.google.com/document/d/1z2RCXsxzC8CMeA_Epq8sXHn85rHy5xaB8ftFsUUDGHg/edit?usp=drivesdk). It was reviewed for structure only; do not copy its brand assets or wording.

## Revised shot plan

| Shot | Frame 1 | Frame 2 | Presentation move |
| --- | --- | --- | --- |
| Horse | Product-only sapphire brow ornament on navy velvet | Black horse wearing it | Jewellery to animal reveal; use a matched cut if interpolation morphs the metal. |
| Hare | Three-quarter hare portrait wearing moonstone | Pendant macro on its fur | Animal to jewel push-in. |
| Stag | Wider side profile with antlers and sapphire ornament | Closer three-quarter front portrait | Camera arc and push. |
| Wolf | Collar clasp macro already on wolf | Wider three-quarter wolf portrait | Jewel detail to animal pullback. |

An [ensemble still](frames/05_ensemble.png) closes the series. The **stag antler branches differ slightly** between stills; match them before motion if the user expects strict anatomical continuity. Each jewellery piece should remain identifiable across its own two frames.

All eight concept frames are 1672 × 941 PNGs. They are **not proof that the proposed video transitions will work**. The horse's product-only to animal transition is the highest-risk interpolation; a clean two-shot edit is a valid way to preserve the product identity.

## Current state and next step

The revised eight frames and ensemble image are published in the [mobile web guide](https://www.izop.ai/help/resources/moonlit-silver), discoverable from [Get Inspired](https://www.izop.ai/help/resources). It contains the full-size image pairs, copyable prompts and offer cards linked to the [10-minute setup booking page](https://www.izop.ai/demo). The editable Google Doc and PDF remain archival working materials.

The first MAGI-2 horse clip succeeded on 1 December 2026. The original five-second version dissolved from the ornament into the horse shot. The [clean-cut horse review](horse-magi2-clean-cut-review.mp4) uses a straight cut to remove the overlap. See [MAGI_HORSE_TEST.md](MAGI_HORSE_TEST.md) for the Library asset, settings and edit.

The [complete social reel](moonlit-silver-social-review.mp4) is ready for review. It runs 21.28 seconds at 1080 × 1920 and 25 fps. It shows the horse product reveal, hare pendant push, stag camera arc, and wolf collar pullback, all generated with MAGI-2. The navy layout shows both input frames and the moving result for each shot. The closing card uses the ensemble still and tells viewers to search **A jewel. A wild reveal.** in iZop Resources. The review has no soundtrack.

All eight iZop AI social accounts were connected when checked on 1 December 2026. The complete edit has not been published. No Moonlit Silver social drafts or keyword automations were created during the edit.

To rebuild, install Pillow and `imageio-ffmpeg`, then run `python build_reel.py reel-source moonlit-silver-social-review.mp4` from this folder. [cuts.json](reel-source/cuts.json) records the saved Library source IDs and the local files used. The three five-second source clips and the shorter horse edit are included. Review the finished reel before preparing the platform-specific posts.

## Prior test, for context only

The earlier reel was about 20 seconds at 720 × 1280 with four Seedance 2.0 Mini 720p, four-second animal clips. Jewellery stayed on the animals throughout, but the four near-identical portrait moves made the series repetitive. The preview is silent. Do not present it as the final creative or use its PDF as the guide to send commenters.

## Rebuild and portability

After installing `requirements.txt`, run `python build_doc_visuals.py`, `python build_cta_banner.py`, then `python build_approval.py` from this folder. `shot_data.py` holds the first, last and video prompts. The builders write paired images, four offer cards, the four-page PDF and the Markdown mirror. All CTA links must point to `https://www.izop.ai/demo`; the images themselves contain no hardcoded URL. The Google Doc is native and editable; the repo's Markdown, PDF, scripts and image files are the portable backup for a different computer. Follow the [project guide rules](../../.cursor/rules/campaign-guide.mdc) for new campaigns.
