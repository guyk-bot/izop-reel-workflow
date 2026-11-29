# Moonlit Silver — current campaign

## Where to review it

- **Current visual Google Doc:** [Moonlit Silver visual approval guide](https://docs.google.com/document/d/1kKFhw_YgMuJzsx_JbwF2WS7QaN0Uy7GnWmeNgFDHygs/edit?usp=drivesdk). A native editable document with one paired image, three copyable prompts and a linked offer card after each animal section. Created in the `ChatGPT` folder of `guykogen@izop.ai` Google Drive. It is private to that account; it is not yet a public keyword-delivery link.
- **Older plain-layout Doc:** [previous approval draft](https://docs.google.com/document/d/1TtlZxQI8EPb94hX9iIpyZNb2AS5OeyhIDy9KjrFUP2A/edit?usp=drivesdk), retained for history. Use the visual guide above for current review.
- **Offline text mirror:** [APPROVAL_GUIDE.md](APPROVAL_GUIDE.md). Use this when the Google account is unavailable to Claude.
- **Visual overview:** [storyboard PNG](moonlit-silver-v2-storyboard.png), [four-page customer guide PDF](moonlit-silver-v2-approval-guide.pdf), and the nine original [frame images](frames/).
- **Reference:** [VISYN animal jewellery reel](https://www.instagram.com/visyn.ai/reel/DVyws2VD_Rd/) and the user's two [screenshots](references/).
- **Frame-by-frame observations:** [REFERENCE_ANALYSIS.md](REFERENCE_ANALYSIS.md).
- **MAGI-2 first-shot attempt:** [MAGI_HORSE_TEST.md](MAGI_HORSE_TEST.md), including the exact request and the no-charge failure.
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

As of 29 November 2026, the revised eight frames, ensemble image, storyboard PNG, four-page PDF and minimal visual editable Google Doc are complete. The Google Doc and PDF contain four varied in-body CTA cards, after each animal section. Each uses the official iZop icon, Wendy One `iZop AI` wordmark, navy/blue/gold campaign colors, a red LIMITED-TIME OFFER badge, the user-supplied 30-day Starter trial plus $4.50 in credits, a large `izop.ai/demo` URL and a separate clickable text link to the [10-minute setup booking page](https://www.izop.ai/demo). The user reported poor image quality in mobile PDF or Google Doc viewers. A mobile web guide is recommended for customer delivery, with this Doc as the editable master; no web guide has been built yet. The user has **not yet approved** the images. The user requested one horse test using **MAGI-2 only**. Three fresh quotes each showed 20 Sparks and `autoApprove: true`; all generation attempts returned `MAGI-2 availability or price changed. No video was started.` All reported zero charged Sparks. No videos have been generated from these revised pairs. Do not silently switch to Seedance or another model. The older video and PDF are superseded.

Next: ask for specific image and guide edits, then wait for approval. After approval, quote one video test through iZop, inspect its start/middle/end, and only then generate the remaining shots. The final guide must replace proposed directions with prompts, model settings and results actually used. The comment keyword is `MOONLIT`; its delivery URL and Instagram/Facebook draft are not configured for this revised campaign.

## Prior test, for context only

The earlier reel was about 20 seconds at 720 × 1280 with four Seedance 2.0 Mini 720p, four-second animal clips. Jewellery stayed on the animals throughout, but the four near-identical portrait moves made the series repetitive. The preview is silent. Do not present it as the final creative or use its PDF as the guide to send commenters. The earlier MAGI-2 attempt failed; no revised video job has been started.

## Rebuild and portability

After installing `requirements.txt`, run `python build_doc_visuals.py`, `python build_cta_banner.py`, then `python build_approval.py` from this folder. `shot_data.py` holds the first, last and video prompts. The builders write paired images, four offer cards, the four-page PDF and the Markdown mirror. All CTA links must point to `https://www.izop.ai/demo`; the images themselves contain no hardcoded URL. The Google Doc is native and editable; the repo's Markdown, PDF, scripts and image files are the portable backup for a different computer. Follow the [project guide rules](../../.cursor/rules/campaign-guide.mdc) for new campaigns.
