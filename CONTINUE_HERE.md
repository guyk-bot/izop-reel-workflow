# Cross-chat handoff — iZop creative production

Updated 30 November 2026. This is the decision history and operating brief for a new chat on this project. It is a curated handoff, not a verbatim transcript. Read current campaign files and live tool state before acting: other computers also work in these repositories.

## Read first

1. This file, `CLAUDE.md`, `README.md`, and `.cursor/rules/campaign-guide.mdc`.
2. The requested campaign's README, frame analysis, generation/test records, and posting manifest.
3. For site work, the separate iZop repo's `AGENTS.md`, `.cursor/FAST_MAP.md`, `.cursor/WORKING_MAP.md`, `.cursor/AGENT_HANDOFF.md`, `docs/RESOURCE_GUIDE_PLAYBOOK.md`, and `docs/MEDIA_PREVIEW_SIZING_20261130.md`.
4. For comment delivery, `KEYWORD_DELIVERY_WORKFLOW.md` and the site's `docs/RESOURCE_KEYWORD_AUTOMATION.md` / `docs/MANUAL_INSTAGRAM_REEL_KEYWORD_LINKING.md`.
5. For publishing, [PUBLISHING_REVIEW.md](PUBLISHING_REVIEW.md) is the current eight-platform review rule.

## Repositories and machines

- Creative source, frames, reel scripts, music samples, campaign history, posting state: **https://github.com/guyk-bot/izop-reel-workflow**. This Windows checkout is `D:/iZop AI video generation posts/izop-reel-workflow`.
- Website, Resources routes, shared components, publishing and keyword automation server: **https://github.com/guyk-bot/iZop**. Current Windows checkout: `D:/DevCache/Temp/izop-resources-site`. Production: https://www.izop.ai . Never put app code in the creative repo.
- Both repositories are private. Another machine must authenticate as an account with repository access. Localhost servers, Chrome tabs, tool-memory stores and absolute Windows paths are not portable; commit essential assets or record durable authorized URLs and rebuild instructions.
- Inspect git status and fetch before integration. Preserve concurrent edits; stage only this task's files. Never overwrite another campaign's work or publish its branch incidentally. Do not commit tokens, cookies, `.env` files, personal reference photos without permission, or credentials.

## Latest owner instruction: finish first, push once

The owner explicitly said: **Only push after the work is finished.** Complete the requested batch, visual QA, required checks and handoff updates locally, then make one final commit/push per affected repository. Do not push each small change or wait through deployments repeatedly. This newer direct instruction controls over older always-push/per-edit habits in repository guidance. A campaign-specific explicit no-push-until-authorized instruction still applies to that campaign (notably Calm to Impact). Do not merge/publish another campaign merely because it exists in the same project.

For site code, run the required verify-web check before the final push, verify the resulting live deployment once, and report the result. A documentation-only creative-repo push does not require a website deployment. Avoid unsupported claims that local edits are already live.

## Goal and production method

Build a repeatable system: analyze a successful educational reel; extract its shot/transition logic; propose an original interpretation; get stills approved; create one video test; then assemble the reel, publish a useful mobile Resources guide, and prepare platform-specific posts and actual delivery automation where supported. The purpose is to help viewers reproduce the idea in iZop and convert through the trial/credits offer.

1. Open the exact reference reel, not merely the account profile. Save screenshots **every second**, plus precise cut/transition endpoints. Watch the actual motion. Read the associated prompt document/PDF when available. If inaccessible, say so; do not invent its contents or generate unrelated imagery.
2. Record hook, duration, reveal order, first/last frames, camera direction/angle, occlusion or transition anchor, source-shot vs AI comparison, typography, sound, CTA and guide structure. Keep analysis internal.
3. Preserve the reference's useful spatial/transition logic and timing while changing people, scenery, products, artwork and words. The owner rejected both literal copies and unrelated reinterpretations. Ground the creative changes in the observed sequence.
4. For a genuinely new concept, offer three directions with concrete first/last frame pairs and shot logic, then follow the chosen direction. Do not reopen choices already decided.
5. Generate stills first and obtain image approval. Realism is a priority: plausible camera geometry, practical light, natural texture and imperfections, believable people, hands, clothing, jewellery and architecture. Avoid glossy CGI, fantasy additions, unrelated subjects or excessive AI polish.
6. Show the **full video prompt/settings and current Spark quote before generation** and honor the campaign's approval gate. Use live supported model discovery. Prefer the requested **MAGI-2**; never substitute a different model silently. Older unavailable-provider errors are historical, not proof it is still unavailable.
7. Generate only the first requested clip for review before a whole batch. Inspect start/middle/end and scene joins. Distinguish proposed prompts, approved stills, actual generated results, and final approved edits. Labels must name the model really used: the landmark reel is **KLING 3.0**, not MAGI-2.
8. Use a native iZop Editor project when appropriate; read its current revision before MCP edits. MCP edits save the project; export is a browser action. Save portable assets/scripts and exact IDs/settings in the campaign.
9. Prepare the mobile guide and final social drafts. When the owner asks to publish, use the [combined eight-platform review](PUBLISHING_REVIEW.md) and publish only the exact approved versions.

## Campaign map and accepted/rejected decisions

### Moonlit Silver — animal jewellery

- Internal reference: https://www.instagram.com/visyn.ai/reel/DVyws2VD_Rd/ . It is animal jewellery, not fragrance. Earlier fragrance/sneaker/coffee boards misunderstood the reference.
- Chosen direction: **Moonlit Silver**, midnight-blue studio, silver jewellery. Owner noted white backgrounds complement jewellery but explicitly kept this campaign's existing background.
- Vary presentation across shots: horse product detail → horse wearing it; hare animal portrait → pendant detail; stag side/wider → closer/front arc; wolf clasp macro → wider animal. Do not repeat the same zoom/angle for every animal. Keep each actual jewellery piece consistent between its endpoints.
- Eight revised first/last images and ensemble image exist in `campaigns/moonlit-silver/frames/`. Guide: https://www.izop.ai/help/resources/moonlit-silver . Read `MAGI_HORSE_TEST.md` for exact settings and history.
- The first MAGI-2 horse generation succeeded on 1 December 2026. Its dissolve was trimmed to a clean cut in the campaign review clip. The complete four-animal MAGI-2 reel is now rendered for review at `campaigns/moonlit-silver/moonlit-silver-social-review.mp4`. It is 21.28 seconds, portrait, with a Resources search CTA and no soundtrack. Posting is pending review. The earlier repetitive reel was rejected. No Moonlit Silver social posts are live.

### Continuous World / Chicago passage

- Internal reference: https://www.instagram.com/reel/DT0YbKiD9Xd/ . Read `campaigns/continuous-world/REFERENCE_FRAME_ANALYSIS.md` and README. The source loops arena → flag/city → gallery/person → waterfront/person → arena, with an upper continuous AI journey and lower original shots joined plainly.
- Chosen original interpretation: pregame basketball arena → U.S. flag/Chicago → gallery → Chicago bridge → same arena. Preserve original transition grammar, beat order, camera continuity and loop. The fighting scene was changed; the later Roman Colosseum interpretation was a misunderstanding and rejected.
- Initial active basketball test had unnatural movement; use the accepted pregame arena with teams at benches and a clear court. Keep flag geometry, crowds and architecture believable.
- Person: user's own back-view build and dark hair. Do not invent a gray-haired person, woman or unrelated model. Gallery artwork was rejected repeatedly; latest is original broad diagonal cobalt, teal, terracotta and cream strokes, no concentric rainbow mosaic. On the bridge stand on the pedestrian deck, **both hands on top of the metal railing**.
- Clothing evolved: tight jeans rejected → loose/baggy jeans; beige quarter-zip/cream trousers/scarf/brown loafers superseded → latest street-style black jacket over white T-shirt, loose light-wash jeans, white low-top sneakers, dark sunglasses and subtle silver watch. The outfit reference supplies styling, not the person's identity. Earlier black graphic T-shirt/khaki hat/black elegant shoe requests are historical, not the latest outfit.
- User's base transition prompt: create an invisible cut through one physically continuous camera move between the supplied endpoints; consistent lighting/depth/perspective; gradual believable colors/shadows/textures; stable realistic motion, natural light and high-resolution texture. Add the exact scene-specific motion route/occlusion. No arbitrary dissolve in the AI row or teleportation.
- Another chat is actively editing this campaign. As of this handoff its files report a **16-second four-transition silent MAGI-2 review loop** at `campaigns/continuous-world/previews/chicago-passage-full-loop.mp4`; first two accepted to proceed, third/fourth still under review. Lower source-shot comparison and final sound/edit polish remain separate. Read all four `*_TRANSITION_TEST.md` files and recheck current status. Do not overwrite them while finishing landmark distribution.
- Local review page: run `python -m http.server 8765 --bind 127.0.0.1` in that campaign, then open `/review-page/`. Localhost does not exist on another computer until it is served there.

### Calm to Impact — separate Mac campaign

- Read `campaigns/calm-to-impact/README.md`. Four scenes, eight frames, four 10s MAGI-2 videos; source and reproducible reel kit are there.
- The owner-shaped branding is the reference for future frame-pair reels: compact slanted sticker, white official mark/name, page-theme gradient, white rim and **soft lifted shadow**, matching-theme plus sign, clear space above frame captions. Rejected plain logos/URL, black pills/blocks, brush strokes, mascot labels, black sticker too close to captions, and mismatched red plus.
- Latest correction for landmarks: use a compact crimson gradient (#240914 → #810a21 → #cf092e), crisp white rim, restrained dark inset edge and smooth lifted shadow. Render the overlay at 6× and downsample for clean diagonal corners and shadow joins. This supersedes the earlier orange-brown treatment.
- Its web guide is on a separate preview branch, not approved for main. Honor its owner instruction to push only on explicit authorization; do not ship it as part of landmarks.

### Five landmarks. One nightfall. — active six-platform distribution

- Read `campaigns/landmarks-after-dark/README.md` and **`post-plan.json` for current exact media, draft IDs, latest review IDs and status**. Do not rely on IDs from old chat memory.
- Guide: https://www.izop.ai/help/resources/landmarks-after-dark ; exact search title: **Five landmarks. One nightfall.**
- Pisa → Petra → Mont-Saint-Michel → Great Wall → Taj Mahal. Full 1080×1920 teaching reel for social distribution; a separate result-only 9:16 video for the Resources tile.
- Instagram/Facebook already have this reel. Owner chose only **YouTube, TikTok, X, Threads, LinkedIn, Pinterest** for the current batch, under **iZop AI / brand-default**. Do not repost IG/FB or switch to a personal brand.
- Owner first requested calm Vibe for historical landmarks, rejected techno, then explicitly changed the latest selection to **Aura Farming**. Current selection **Sahara — STRLGHT** supersedes the rejected Fernweh edit. Owner confirmed Epidemic Sound licence coverage for these six accounts on 30 November 2026. Do not ask that again or claim all other tracks are cleared.
- Use frames from the video for all six covers (current selection 2.8 seconds). YouTube **Public + AI-generated disclosure** was explicitly selected. Do not ask these again.
- Current reel uses the revised crimson sticker in iZop Editor revision 10 and Library asset 531e741f-e4d7-4afc-9753-4933e0e72c06. All six destinations published on 30 November 2026 under iZop AI. TikTok, X and Threads used owner-approved platform default covers after their saved 2.8s covers failed to prepare. LinkedIn initially failed due to expired token (401), then published successfully after owner reconnection with the approved video/caption/cover. Read campaign post-plan.json for live links and IDs. Current reel retains the real **KLING 3.0** model label. MAGI-2 preference for new generations is not authorization to mislabel existing footage.
- For any future landmark publishing request, follow the [combined eight-platform review](PUBLISHING_REVIEW.md) and report the live status of each destination from its post record.

## Caption CTA by platform

For future Instagram and Facebook posts offering a guide, start with **“Comment PROMPT and I’ll send you the full guide.”** Verify the matching saved rule on both Meta destinations before publishing or scheduling. Follow [the publishing review](PUBLISHING_REVIEW.md) for the full check.

When a campaign uses the Resources-search CTA, use this format as the **first line of the caption or YouTube description**:

> Get the prompts + full guide: izop.ai → Resources → search “Five landmarks. One nightfall.”

Use the exact searchable public title for that reel. Place the CTA before the hook, descriptive copy and hashtags. YouTube has a separate title field, so place the CTA first in its description. Verify the public search route and honor any platform-specific direct guide link approved for the campaign.

The owner requires **exactly five relevant hashtags on every social post**. Count the hashtags in the final saved caption or description, including hashtags added by Composer, and keep the total at five on each platform. Put them after the caption copy. YouTube and Pinterest keep their separate title fields.

This solves access where captions have no convenient clickable links or bio links. Keep the actual guide URL recorded internally. Do not claim comment automation exists on X/YouTube/TikTok/Pinterest/LinkedIn/Threads without implementing and verifying supported delivery.

## Public Resources design — final decisions override earlier iterations

- Primary customer experience is a responsive **website**, not Google Docs/Slides/PDF. Docs/PDF are archives or separate requested downloads; image quality and mobile footer/link behavior were rejected.
- Navigation: Resources immediately **before Social platforms**, also discoverable from Help/footer. Index heading **Get Inspired**, small/compact; retain subtitle; thin original lavender gradient header with search. White collection background underneath. No “iZop Creative Library”, “Ideas worth making”, oversized hero or “Featured guide” label.
- Media-only Library-style tiles: no permanent title/subtitle/Explore prompts text underneath. Full reel results in original aspect, not the teaching frame-pair layout; combine all result segments into one video, not a carousel.
- Hover/focus: title **at the top of the video**, See guide at the bottom. Highly transparent liquid-glass CTA, white readable text with shadow, subtle white tint/border and blur. Touch displays the controls without hover. Entire tile goes straight to the dedicated guide; no enlargement modal.
- Landscape footprint is portrait dimensions **rotated sideways** (desktop roughly portrait 271×482 vs landscape 482×271), not a two-column stretch. Shared LibraryMasonryGrid uses nine units portrait vs sixteen landscape, preserves native ratios and compact folders/audio. Live sizing change was deployed at site commit `d7da853`; use current branch/files if later commits exist.
- Guides must show the exact prompts actually used for approved generations; do not silently rewrite them into a different recipe. Label untested alternatives as such.
- Guide: short specific original hook/title, no Help/Resources/campaign breadcrumbs or generic “image and video prompt guide” heading. Large first/last images; distinct copyable First image prompt, Last image prompt, Video prompt cards; minimal extra prose.
- No public references to VISYN, inspiration creators, original source posts, “what the reference teaches”, internal approvals, failed generations, or invented verified results.
- Each guide has its own theme matching imagery/site style; use shared components and site fonts. Hero action buttons stay **on the same row** even on phones; wrap text inside buttons, never overflow.
- Guide hero offer button: **Claim your free $4.50 in credits**. All offer buttons open **https://www.izop.ai/demo**, the offer/booking page, not homepage or Studio.
- Inline offer bands after natural sections, not footer-only. Vary headline/button phrases while repeating the same owner-supplied **$4.50 in free credits** and **30-day Starter trial**, both bold, after 10-minute setup booking. Red prominent Limited-time offer badge. No redundant iZop AI wordmark inside website offer cards. Archive PDF/Doc cards once used Wendy One and logo; that is not a rule to restore redundant branding in the website.
- Verify desktop/390px/320px, images, Copy feedback, offer destinations, search by exact public title, keyboard/touch, no overflow or overlapping media.

## Delivery, music and approval facts

- Keyword manifests are portable configuration, **not active automations**. Save/read back authenticated iZop Post.commentAutomation and perform a real comment-to-DM test before marking active. Instagram follow/button sequence and Facebook private reply behavior are described in the technical docs.
- Manual native Instagram upload using email-links + Meta music needs verified Reel linking; at the documented handoff this feature was not implemented/tested. Never hand-edit production status/IDs or pretend a manifest activates it. Inspect current implementation if resuming that feature.
- Music folders contain audition previews: Aura Farming, Vibe, Fashion (techno/commercial clothing mood), chrismes. Follow the owner's latest campaign-specific selection. Meta/TikTok catalogue availability does not confer universal cross-platform rights; the licence confirmation here is specifically the current Sahara six-account use. Do not publish standalone MP3 samples on Resources.
- No new paid generations while just editing captions/branding. No false statements about outputs, Sparks charged, publishing, previews or live deployment. If a tool blocks an action, accurately explain it; do not bypass rejected file paths or permissions.
- Latest publishing guard: use the [combined eight-platform review](PUBLISHING_REVIEW.md) for iZop AI publishing requests. The owner sees every platform together and approves only the exact saved drafts and settings. Keep already supplied decisions and record confirmed results.

## Start a new chat with this prompt

Continue the iZop creative-production project. First read CONTINUE_HERE.md, CLAUDE.md and the relevant campaign README/manifests in guyk-bot/izop-reel-workflow. Inspect current git status so you preserve concurrent work. For website changes also read the guyk-bot/iZop handoff and RESOURCE_GUIDE_PLAYBOOK. Follow the latest corrections in CONTINUE_HERE.md. Complete and test the whole requested batch before one final push, put the platform-specific CTA first in each caption or YouTube description, and use the approved slanted sticker with a soft shadow. For a publishing request, follow PUBLISHING_REVIEW.md and show all eight iZop AI platforms together in one review. For Instagram and Facebook guide posts, verify the comment CTA and matching saved rule before publishing. Study references with a screenshot every second. Keep their transition logic but create original realistic subjects and scenery, approve images before video, show prompts, settings and the Spark quote before paid generation, and use verified model names. Keep campaign assets and statuses separate. Resume only the task I name, recheck live saved state, and publish or schedule only the exact approved version. Begin by briefly stating what is actually completed and the next concrete step, then do the authorized work.
