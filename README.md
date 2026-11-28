# Reel workflow

This folder is a new project. It is not the iZop app. Do not edit `D:\iZop`. Do not commit this file into that repo.

The job is to watch one Instagram reel, read the guide the user pastes, invent a new ad in the same shape, and show that idea as storyboard images. The user picks one. Only then do we make the short clips, the PDF, and a draft on the iZop AI account.

## Models to use in Cursor

Leave **Fast off** on every model. Do not turn on Max Mode or a 500k context window. Prices below are per million tokens, from Cursor's pricing page on 28 Nov 2026. Included models draw from the weekly pool. Third-party models bill prepaid credit from the first token.

Use these three. Switch by hand. Do not leave a third-party model selected after its one pass.

| When | Model | Why |
|---|---|---|
| Watch the reel and invent the idea. Once per reel. | **Grok 4.7**, Fast off, medium effort | Included in the pool. $2 input, $6 output. Strong enough to judge a video and propose a look. Fast mode is $4 and $12. Do not use it. |
| Write the five storyboard prompts, call iZop, write the PDF, save the draft. The rest of the chat. | **Composer 2.5**, Fast off | Included in the pool. $0.50 input, $2.50 output. This is the default. Fast mode is $3 and $15. Leave Fast off. |
| Only if the Grok idea is weak and the user asks for another pass. | **Claude Sonnet 5.5** | Not in the pool. $2 input, $10 output, from prepaid credit. One pass, then switch back to Composer 2.5. |

Do not use Claude Opus, Claude Fable, GPT-5.6 Sol, Gemini 4 Neon, or Grok 4.7 Fast for this work. They cost more and this workflow does not need them.

## What the user does

1. Opens the reel in the Chrome window that is already signed in.
2. Pastes the reel URL in chat.
3. Pastes the guide, prompts, or DM text that the comment keyword sends. The agent cannot open that DM itself.
4. Picks one storyboard. Says which one. Does not get a video before that.

## What the agent does

### 1. Watch the reel

Use the Chrome that is already open on port **9222**.

- Browser socket: `ws://127.0.0.1:9222/devtools/browser/42ebb174-e9dd-4467-b46f-ffb234217b88`
- `http://127.0.0.1:9222/json/list` returns 404. Connect with the browser websocket, `suppress_origin=True`.
- Do not launch a new Chrome, a new profile, or `scripts/chrome-agent.ps1`.
- Do not close the user's tabs.

Break the reel into beats. For each beat write:

- What is on screen (first frame, last frame, model name, logo, result clip)
- How many reference images the reel actually shows
- The comment keyword and the caption
- The tool they name

Then read the pasted guide and line each section up with a beat.

### 2. Invent one new ad

Same shape as the reel. Different product, different brand, different prompts. One change you can see in each pair: the left picture is the start, the right picture is the end of that same shot.

The idea has to be easy for the video model below. One product, one move per pair, no text in the frames, no real brand logos.

If the source shows 8 reference images, every storyboard shows 8. If it shows 2, every storyboard shows 2. Before and after only. No extra frames.

### 3. Five storyboards, then stop

Generate **5 images**. Each image is one storyboard for one idea.

- One generation holds every reference frame for that idea.
- Grid of pairs. Each row is one shot. Left is the first frame. Right is the last frame.
- The user must be able to tell what changes in each row.
- Use **Nano Banana 2** (`gemini-flash`, about 10 Sparks) for these five drafts.
- Do not use Nano Banana Pro for drafts. Pro is 20 Sparks and is only for the frames of the storyboard the user picks.
- Do not generate a separate image per frame.
- Do not generate the video yet.
- Do not regenerate a board the user rejected. Make a new idea only if they ask.

Show all five. Ask which one, and stop.

### 4. After they pick

1. Rebuild only the chosen frames as separate full-frame stills with **Nano Banana Pro** (`gemini-pro-image`), 9:16.
2. For each pair, quote then generate a short **MAGI-2** clip.
   - Model id: `yir-magi-2`
   - Mode: `frames-to-video`
   - Aspect: `adaptive` (9:16 is rejected for this mode)
   - Resolution: `1080p`
   - Length: 5 seconds unless the source beat is clearly shorter. Minimum 4, maximum 30.
   - Pass the first frame URL, then the last frame URL.
   - Quote first. Generate only when `autoApprove` is true, or the user has approved that exact Spark total.
3. Write a PDF in the same structure as the guide they pasted: style notes, then one section per shot, with the image prompt, the video prompt, and the settings. Name the tools as iZop: Nano Banana Pro for stills, MAGI-2 for motion. Public rate is **$0.08 per second**. Do not say iZop is cheaper.
4. The PDF has to live on Google Drive as a file link (`https://drive.google.com/file/d/...`) shared to anyone with the link. The agent cannot upload to Drive. Save the PDF locally and ask the user for the link.
5. Draft the post on the **iZop AI** brand only. Do not post to Guy Kogen. Show the preview. Do not publish until the user approves that preview.

Caption shape: `Comment KEYWORD and I'll send the prompts and the frames used to make this. Made in iZop.`

One keyword per video. The follow check and the Drive link are already built in the iZop app. This project does not rebuild that.

## iZop tools

MCP namespace: `user-izop`. The key stays in the user Cursor config as `Authorization: Bearer ...`. Do not copy the key into this folder. Do not print it.

- `quote_media_generation` before every generation.
- `generate_media` with the exact `quoteId`, `confirm: true`, and `confirmedSparks`.
- `get_media_job` to check a video. Poll at most once every 8 seconds.
- Brand on every call: `iZop AI`.
- Do not publish or schedule from a generation quote.

## Do not repeat

These already failed. Do not do them again.

- One 15-second clip with no first and last frame.
- An abstract shot where the product is not visible.
- Two sheets that do not pair: a panel on the left must be the start of the panel on its right.
- A new product that is not the same kind of ad as the reel they sent.
- Generating the video before they pick a storyboard.
- Posting, or spending Sparks on a new idea, after they say wait.

## Current choice

They liked the four floating bars: pistachio, raspberry, mango, blueberry, fruit around them. That was one after-frame, not a finished storyboard. The single bar made as its "before" does not match it. Do not build a video from that pair unless they pick it again inside this new project.
