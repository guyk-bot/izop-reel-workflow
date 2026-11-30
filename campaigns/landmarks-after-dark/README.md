# Five landmarks. One nightfall.

Current task: redesign the Resources collection, then prepare the already-published landmark reel for the six remaining iZop social channels. Instagram and Facebook have already been posted; do not repost them in this batch.

## Public destinations

- Searchable collection: https://www.izop.ai/help/resources
- Guide: https://www.izop.ai/help/resources/landmarks-after-dark
- Exact public title to search: **Five landmarks. One nightfall.**
- Existing Instagram reel: https://www.instagram.com/guy__kogen/reel/DgVz1rQI5uO/
- Website source/rules: https://github.com/guyk-bot/iZop/blob/main/docs/RESOURCE_LIBRARY_20261130.md and https://github.com/guyk-bot/iZop/blob/main/docs/RESOURCE_GUIDE_PLAYBOOK.md

Latest owner correction: the thin Get Inspired/search header retains its original lavender gradient; the collection below is white. Reuse Library masonry spacing and small cards: 271px wide on desktop, two columns on phones, original asset proportions. Every tile reveals its title at the top of the preview and **See guide** at the bottom only on hover or keyboard focus; both stay visible on touch devices. See guide uses highly transparent liquid glass with a faint white border/tint, backdrop blur and bold white text with a dark shadow for legibility. The tile links directly to its dedicated guide, the same destination previously used by Explore prompts. No enlargement modal and no title/subtitle beneath tiles. The landmarks tile remains one continuous 9:16 result-only video containing all five scenes in order, not a teaching reel or carousel. These rules supersede the earlier Enlarge/modal interaction.

## Source and deliverables

Owner's latest Library source: `Landmarks_After_Dark_-_reel.mp4`, id `a8e4c5b9-788e-40fd-a72a-3f791f6dba70`, uploaded 29 November 2026 21:27:55 UTC, 7,894,702 bytes, 1080×1920, 30fps, 18.166667 seconds, silent. An older same-name Library upload also exists; do not substitute it without checking.

Source URL:
https://pub-185d2493605042cdb0240cebb5d78634.r2.dev/uploads/66ee8452-9a02-45dd-b09c-d7a0876fd614-Landmarks_After_Dark_-_reel.mp4

Pisa → Petra → Mont-Saint-Michel → Great Wall → Taj Mahal. The full educational social source includes first/last frames and labels. The site's result-only video was extracted from the lower animation at x351/y902, 378×672, retaining the complete timeline. Its native result resolution is lower than 1080p; obtain the original individual result renders if a higher-resolution website preview is needed.

`drafts/landmarks-fernweh-review.mp4` is the portable social review file, full 1080×1920 teaching layout plus draft music. It is **not** a published post and is **not** the result-only website clip.

## Soundtrack decision

The owner explicitly rejected techno for these historic landmarks. Use the **Vibe** collection, calm/atmospheric travel mood. Current proposed review track is **Fernweh — Resonant Circuits**:

`music samples/Vibe/ES_Fernweh - Resonant Circuits (Version 17636e54) - fullmix_preview.mp3`

The review uses the first 18.166667 seconds, volume 0.65, 0.25s fade-in and 0.85s fade-out starting at 17.3s. Video is stream-copied; audio AAC 192 kbps. Rebuild from the repo root (download the source to `source.mp4` first):

```sh
ffmpeg -i source.mp4 -ss 0 -i "music samples/Vibe/ES_Fernweh - Resonant Circuits (Version 17636e54) - fullmix_preview.mp3" -map 0:v:0 -map 1:a:0 -c:v copy -af "volume=0.65,afade=t=in:d=0.25,afade=t=out:st=17.3:d=0.85" -c:a aac -b:a 192k -t 18.166667 -movflags +faststart drafts/landmarks-fernweh-review.mp4
```

The filename is an audition preview. Production licence/master is not verified in this repo. The Instagram-added La Foule audio is not embedded or reused; availability inside Meta does not establish cross-platform usage permission. Do not serve standalone audition MP3s on the public site.

## Remaining-platform CTA plan

`post-plan.json` contains prepared captions and destinations, **not saved iZop drafts**. Use the iZop AI brand `brand-default`. Platforms: YouTube Shorts, TikTok, X, Threads, LinkedIn and Pinterest. Preserve portrait format and use the full educational review reel. YouTube/TikTok CTA directs people to izop.ai → Resources → search the exact public title; the other captions also include the direct guide link. Do not promise comment DMs on platforms where no automation was configured.

## Current handoff / next action

The browser's local-file upload tool rejected both the campaign folder and the environment's advertised workspace path. No native iZop tool accepts an arbitrary local file path; do not invent ChatGPT attachment IDs or bypass denied paths. `open_device_upload` returned https://www.izop.ai/dashboard/library#upload. The owner has been asked to upload `landmarks-fernweh-review.mp4` and say done.

After confirmation, find the exact filename in Library, created after **2026-11-30T14:20:04.591Z**, and verify 18.166667s / 1080×1920 / audio. Do not substitute the older silent file. Then save six platform drafts with the prepared captions, resolve platform-specific settings and any offered covers, and show every saved preview. YouTube needs the appropriate synthetic-media disclosure for the AI-generated landmark transitions and an explicit visibility choice. Obtain approval of the exact saved versions before publishing/scheduling. No new social draft IDs, reviews, schedules or publications have been confirmed at this handoff.

Keep this file and `post-plan.json` updated with actual tool-returned draft/review IDs and confirmed statuses so another computer can resume without assuming that a planned post already exists.
