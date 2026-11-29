# Claude handoff

Read [README.md](README.md), [project-context.md](project-context.md), [campaigns/moonlit-silver/README.md](campaigns/moonlit-silver/README.md), and [.cursor/rules/campaign-guide.mdc](.cursor/rules/campaign-guide.mdc) before continuing the current campaign. The files and images in this repository are available on any cloned computer; do not rely on paths from the original Windows machine.

## Current user decision

The user chose **Moonlit Silver**, an original animal jewellery campaign inspired by the teaching structure of [this VISYN reel](https://www.instagram.com/visyn.ai/reel/DVyws2VD_Rd/). The reference uses different shot types: jewellery first and animal wearing it, animal first and jewellery close-up, varied angles, and an ensemble ending. The user asked to retain the current midnight-blue campaign palette even though the reference's teaching canvas is white.

The current deliverable is **image and guide approval**. Eight revised frames, an ensemble still, a storyboard PNG, a minimal visual editable Google Doc, a four-page PDF and an offline guide mirror are ready. The customer guide contains only paired images and first-image, last-image and video prompts, plus offer cards in the body after each shot. It contains no references to the inspiration reel or internal analysis. The user explicitly requested **one first horse video using MAGI-2 only**. Three fresh 20-Spark quotes returned `autoApprove: true`, but each generation call failed with `MAGI-2 availability or price changed. No video was started.` All reported zero charge. Do not substitute another model. The revised images still have no generated video. The older video in this repo is a rejected preview with repetitive same-angle motion; do not treat it as an approved asset.

## How to collaborate

- Keep the first/last images and jewellery design consistent within each shot, while varying how the product is presented across shots.
- For the horse, a product-only image leads to the horse wearing it. Direct video interpolation may morph the jewellery; a matched cut is an acceptable production solution.
- For the hare, a portrait pushes into the moonstone pendant. For the stag, a wider side profile arcs toward a closer front view. For the wolf, a clasp macro pulls back to the animal.
- The stag's antler branches differ slightly between its two concept stills. Offer a continuity edit if the user wants strict matching.
- Keep text, prompts and settings in the Google Doc and mirror substantive changes to `campaigns/moonlit-silver/APPROVAL_GUIDE.md` so this GitHub repository remains a complete handoff.
- Four linked CTA cards appear in the Google Doc and PDF body, one after each animal section. Their navy, blue and gold palette matches the guide, their LIMITED-TIME OFFER badge is red, and the official iZop icon fills most of its square. Each card varies the headline while repeating the user-supplied 30-day Starter trial and $4.50 credit offer. Every card links to `https://www.izop.ai/demo`, a verified 10-minute setup booking page, and says the viewer books a call to claim. No CTA relies on a footer. The source is `campaigns/moonlit-silver/build_cta_banner.py`; the four generated PNGs are in `doc_visuals/`. Verify eligibility, actual offer terms and MAGI-2 availability before public distribution.
- Use the user's connected iZop tools when available. Quote each generation. The prior tested model was Seedance 2.0 Mini at 720p for four seconds, but that is historical evidence, not a commitment for the revised storyboard.
- Never publish, schedule or send keyword DMs without reviewing the exact final reel, guide access and destination with the user.

The current visual Google Doc is private to `guykogen@izop.ai`: https://docs.google.com/document/d/1kKFhw_YgMuJzsx_JbwF2WS7QaN0Uy7GnWmeNgFDHygs/edit?usp=drivesdk . If Claude cannot access it, the full guide and every image are here in the repository. The earlier plain-layout draft is retained at https://docs.google.com/document/d/1TtlZxQI8EPb94hX9iIpyZNb2AS5OeyhIDy9KjrFUP2A/edit?usp=drivesdk .
