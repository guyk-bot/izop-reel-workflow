# Calm to Impact (frame-pair reel): handoff

Written from the Mac session, 30 November 2026. This campaign is separate from the other active tasks in this repository.

![Reel frame](preview/reel-frame.jpg)

## Where it stands

| Item | State |
| --- | --- |
| 8 frames, 4 videos (10 s each) | Generated. Videos were sent to the owner. |
| Reel (40 s, 1080x1920, version 5) | Built. The owner shaped the label and colours. No final sign-off on posting yet. |
| Web guide | Updated on branch `calm-to-impact-guide` of `guyk-bot/iZop` (preview only). **Not merged, not live.** |
| iZop Library upload of the reel, caption, keyword automation, scheduling | **Not done.** |

Preview page: https://izop-ai-git-calm-to-impact-guide-guys-projects-e6eb36c2.vercel.app/help/resources/calm-to-impact

## Next steps

1. Rebuild the reel with the kit below and show it to the owner. Get explicit approval.
2. Check the Vercel preview of the guide page on desktop and phone width.
3. Merge or publish the page only after the owner says so. `calm-to-impact-guide` and `christmas-moments-guide` both add a card at the same spot in `resources/page.tsx`, and `main` has newer Resources changes, so expect a conflict.
4. Caption, keyword delivery (see `KEYWORD_DELIVERY_WORKFLOW.md`) and posting: only after approval of the exact final preview.

## Owner decisions to keep

- Send the full script or prompts and the Spark cost, and wait for approval, before every generation.
- **Push to GitHub only when the owner says so**, preview branches included. One approval covers one push.
- Clips are 10 s. Build the event up gradually and realistically, then end with a big climax that reaches the subject.
- For every reference video: screenshot every second, read its prompt document, make original images, keep the same page format.
- Four clearly different scenes, each with its own first and last frame (8 images).
- Brand: iZop AI, never the Guy Kogen personal brand.
- Page title is `Four shots. Four big moments.` The campaign name and URL stay `Calm to Impact`.
- **Guide pages show the exact prompts used to generate the images and videos**, even where a result differs. Do not reword them to describe the result.

## Reel format (reuse it for the next frame-pair reels)

Canvas 1080x1920, white background, 25 fps. Everything stays inside y 285 to 1635 (the 4:5 feed crop); ink runs from y 291 to 1612.

| Element | Position and style |
| --- | --- |
| Top label | Slanted sticker centred at x 540, y 350. Width 284, height 70, skew 18, tilted 4.6 degrees rising to the right. White rim 5 px, soft lifted shadow, thin inner line. |
| Label content | White iZop mark plus `iZop AI` in SF Pro Semibold 42, tilted with the sticker. |
| Label colour | Guide page hero teal: gradient `#092b35` to `#0b3e4a` to `#155d68`, light teal glow `#48becd` at top right, inner line `#4696a0`. |
| Frame captions | `FIRST FRAME` and `LAST FRAME`, Georgia 34, black, letter spacing 2, centre y 475. |
| Frame pair | Two images 390x292 at y 506, x 100 and x 590. |
| Plus sign | Between the images, 30x30, 4 px bars, teal `#0b7285` (the guide accent). Not red. |
| Model name | `MAGI-2`, Georgia 39 with the digit in Arial Bold 37, baseline y 857. |
| Video | 892x668 at x 94, y 882. |
| Handle | Gray `@IZOP.AI` pasted at y 1572 (`reel/assets/handle.png`). |
| Audio | Native clip audio, 0.2 s fade in and out at every cut. |
| Order | Glacier, Lighthouse, Liftoff, Sandstorm; hard cuts; 10 s each. |

For a new campaign, change `reel/campaign.json` (links, model name, colours). Take the label and plus colours from that campaign's guide page theme.

The owner rejected, in this order: the plain logo with `izop.ai`, black pill and block shapes, brush strokes, mascot labels, a black sticker too close to the frame captions, and a red plus next to the teal sticker. The approved direction is the compact slanted sticker in the page colour with clear space above the captions.

## Rebuild the reel

All paths are relative to `reel/`. Videos and images are downloaded from the links in `campaign.json`; they are not stored in this repository.

macOS (tested: it reproduces version 5 frame for frame):

```bash
cd campaigns/calm-to-impact/reel
python3 fetch.py
python3 make_overlays.py
swiftc -O -suppress-warnings -o join_reel join_reel.swift
mkdir -p out
./join_reel out/calm-to-impact-reel.mp4 input/1.mp4 overlays/bg1.png input/2.mp4 overlays/bg2.png input/3.mp4 overlays/bg3.png input/4.mp4 overlays/bg4.png
```

Windows or Linux: the finished `overlays/*.png` are committed, so run `python fetch.py` and then `python join_reel_ffmpeg.py` (needs ffmpeg). **The ffmpeg script has not been tested.** `make_overlays.py` needs macOS system fonts.

## Assets and generation

- `reel/campaign.json`: final image and video links, and iZop Library video asset IDs.
- `generation-prompts.json`: the exact prompts and reference images that produced the final assets.
- `guide-prompts.json`: what the web page shows. The prompts are the exact ones used (a rewrite that described the finished videos was tried and then reversed by the owner). The lighthouse first frame was made from an earlier image, so the page also shows that reference image and its exact prompt as a step before the first frame (`extraReference` in `generation-prompts.json`). The page note names the models and settings.
- Images: Nano Banana 2.1, 4:3. Quotes were 8 Sparks text-only and 10 Sparks with a reference image.
- Videos: MAGI-2 (`yir-magi-2`), frames-to-video, 1080p setting, adaptive aspect (output 1664x1246), audio on. Quotes were 40 Sparks per 10 s clip, about 5 minutes each. Prices and availability may have changed: quote again.
- To bring a last frame to a bigger climax, generate a new last frame first: the video ends on it.

## Known imperfections (the owner kept the videos)

- Glacier: two straight white wake lines on the water at about 3.5 to 5.5 s.
- Sandstorm: the palm trees never bend and dust only reaches the far edge of the village, although the prompts ask for both.
- Sound was measured but not reviewed by listening.

## Web guide files (in `guyk-bot/iZop`, branch `calm-to-impact-guide`)

- `apps/web/src/app/help/resources/calm-to-impact/page.tsx`
- `apps/web/src/lib/resources/calm-to-impact.json`
- `apps/web/public/resources/calm-to-impact/` (8 frames, `02_lighthouse_reference.png` and a 1500x1000 `hero.png`)
- `apps/web/src/app/help/resources/resources.module.css` (`.themeStorm`)
- `apps/web/src/app/help/resources/page.tsx` (card) and `apps/web/src/app/sitemap.ts`

On the Mac, `gh` is not signed in, so files were uploaded through the GitHub web interface in Chrome.

## Related: Christmas Moments

Parked on branch `christmas-moments-guide` (red-only theme, preview verified, not merged). Eight frames are approved, no video yet. Preview: https://izop-ai-git-christmas-moments-guide-guys-projects-e6eb36c2.vercel.app/help/resources/christmas-moments
