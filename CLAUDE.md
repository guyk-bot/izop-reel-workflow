# Claude handoff

Read [README.md](README.md), [project-context.md](project-context.md), and [campaigns/moonlit-silver/README.md](campaigns/moonlit-silver/README.md) before continuing the current campaign. The files and images in this repository are available on any cloned computer; do not rely on paths from the original Windows machine.

## Current user decision

The user chose **Moonlit Silver**, an original animal jewellery campaign inspired by the teaching structure of [this VISYN reel](https://www.instagram.com/visyn.ai/reel/DVyws2VD_Rd/). The reference uses different shot types: jewellery first and animal wearing it, animal first and jewellery close-up, varied angles, and an ensemble ending. The user asked to retain the current midnight-blue campaign palette even though the reference's teaching canvas is white.

The current deliverable is **image and guide approval**. Eight revised frames, an ensemble still, a storyboard PNG, a visual editable Google Doc and an offline guide mirror are ready. The user explicitly requested **one first horse video using MAGI-2 only**. Three fresh 20-Spark quotes returned `autoApprove: true`, but each generation call failed with `MAGI-2 availability or price changed. No video was started.` All reported zero charge. Do not substitute another model. The revised images still have no generated video. The older video in this repo is a rejected preview with repetitive same-angle motion; do not treat it as an approved asset.

## How to collaborate

- Keep the first/last images and jewellery design consistent within each shot, while varying how the product is presented across shots.
- For the horse, a product-only image leads to the horse wearing it. Direct video interpolation may morph the jewellery; a matched cut is an acceptable production solution.
- For the hare, a portrait pushes into the moonstone pendant. For the stag, a wider side profile arcs toward a closer front view. For the wolf, a clasp macro pulls back to the animal.
- The stag's antler branches differ slightly between its two concept stills. Offer a continuity edit if the user wants strict matching.
- Keep text, prompts and settings in the Google Doc and mirror substantive changes to `campaigns/moonlit-silver/APPROVAL_GUIDE.md` so this GitHub repository remains a complete handoff.
- The visual Google Doc has a native, linked image footer on every page using the official iZop icon. It says "LIMITED-TIME OFFER / Make your first MAGI-2 video / 30-day Starter trial + $4.50 in free credits / CLAIM YOUR OFFER" and links to `https://www.izop.ai/`, not Studio. The regenerated PDF and Markdown mirror carry the same banner. The source and output are `campaigns/moonlit-silver/build_cta_banner.py` and `campaigns/moonlit-silver/doc_visuals/izop-magi2-offer-footer.png`. This offer was supplied by the user; confirm the signup flow applies it and MAGI-2 can actually generate before distributing the guide publicly.
- Use the user's connected iZop tools when available. Quote each generation. The prior tested model was Seedance 2.0 Mini at 720p for four seconds, but that is historical evidence, not a commitment for the revised storyboard.
- Never publish, schedule or send keyword DMs without reviewing the exact final reel, guide access and destination with the user.

The current visual Google Doc is private to `guykogen@izop.ai`: https://docs.google.com/document/d/1kKFhw_YgMuJzsx_JbwF2WS7QaN0Uy7GnWmeNgFDHygs/edit?usp=drivesdk . If Claude cannot access it, the full guide and every image are here in the repository. The earlier plain-layout draft is retained at https://docs.google.com/document/d/1TtlZxQI8EPb94hX9iIpyZNb2AS5OeyhIDy9KjrFUP2A/edit?usp=drivesdk .
