# Reuse the keyword-to-guide flow on another computer

This workflow applies to **every new post**, not only Moonlit Silver. The same post-specific keyword, guide URL, Instagram buttons, follow step and Facebook private reply can be set up from a different PC after cloning this repository and the [iZop site repository](https://github.com/guyk-bot/iZop).

## If the Reel is uploaded manually with Meta library music

**This route does not activate iZop keyword automation today.** Scheduling with **Email me links** sends media/caption to the owner's email and leaves the iZop post `SCHEDULED`. Uploading it in Instagram adds no `POSTED` Instagram `PostTarget` or `platformPostId` to that iZop post. Saving this manifest, or even saving `commentAutomation` on the scheduled post, is insufficient. An `ImportedPost` that later appears in analytics is also insufficient.

The other agent should implement the verified **Link published Instagram Reel** feature described in the iZop repository's [manual-Reel linking specification](https://github.com/guyk-bot/iZop/blob/main/docs/MANUAL_INSTAGRAM_REEL_KEYWORD_LINKING.md) before promising this workflow. The intended user sequence is: save the post and keyword configuration in iZop → choose **Email me links** → manually upload in Instagram and choose Meta library music → paste the published Reel URL back into the original iZop post → iZop verifies the Reel belongs to the connected account and links the exact platform media ID → confirm the guide/keyword → test the full comment-to-DM flow. Linking must not republish the Reel. Until that feature is built and tested, leave the campaign `draft_not_active` for keyword delivery and tell the owner it will not run automatically.

## What to copy for a new campaign

Copy [`templates/post-delivery.json`](templates/post-delivery.json) into the new campaign folder. Set the campaign slug, public Resources page URL, guide title, and the tool name actually used. Keep **PROMPT** as the keyword unless the owner chooses a campaign-specific keyword. If it changes, update the caption CTA and automation together. Keep `status` as `draft_not_active` until the post is live and the full delivery test passes. Fill `postRecord` with the real iZop post ID, social URLs and test date after setup. Commit/push this manifest so an agent on any computer sees the exact intended values. It contains no tokens.

The `commentAutomation` object is the portion that must be saved on the iZop post. The rest of the manifest is a handoff and checklist, not an API payload. A GitHub commit alone cannot enable the automation.

## Set up the post

1. Finish the creative, receive approval for the exact reel and guide, then publish the dedicated iZop Resources page. Check images and copy buttons on a phone, and confirm every page offer button opens `https://www.izop.ai/demo`. The website CTA buttons are part of the page, separate from the Instagram message buttons.
2. Create an unpublished iZop draft for the intended connected **iZop AI** Instagram and Facebook accounts. Use a Meta-only draft so both accounts can share the comment CTA and guide setup. Save the post ID. A native Instagram upload using the email-links route needs the linking feature above.
3. From a signed-in, authorized iZop connection, save the keyword, guide URL and title using iZop's comment guide setup. The authenticated posts API also supports the `commentAutomation` object at draft creation or on a saved draft. Read back the saved rule and both captions, then follow the [publishing review](PUBLISHING_REVIEW.md) before publishing through iZop. Technical field rules and the exact sequence live in the iZop repository's [`docs/RESOURCE_KEYWORD_AUTOMATION.md`](https://github.com/guyk-bot/iZop/blob/main/docs/RESOURCE_KEYWORD_AUTOMATION.md).
4. Check the post and both platform targets are `POSTED`. Test a whole-word keyword comment from an account other than the publishing account. On Instagram, check the **Send me the access** button, follow check, optional **Visit profile / I'm following** buttons, and final guide message. On Facebook, check the private guide reply. Confirm the public acknowledgement and that the actual guide URL opens cleanly in the social browser.
5. Only after the live test, change the manifest status to `active_tested`, record the IDs/URLs/date, and push it. If it fails, keep it `draft_not_active` and diagnose Meta permissions, account status, post IDs and worker logs.

Each guide can be requested once per platform post by the same viewer. A viewer can request a different guide from another post. The separate 30-day Starter trial-code campaign is not this guide flow; the guide itself carries the current $4.50 credit/30-day Starter offer and booking CTAs.

## What the delivered sequence says

- Caption first line for Instagram and Facebook: “Comment PROMPT and I’ll send you the full guide.” Use the exact keyword from the saved rule.
- Instagram private reply: “Send me the access” button. If a follow cannot be confirmed, the viewer gets profile and “I'm following” buttons. After confirmation, the visitor gets the guide title, optional verified tool name and dedicated link.
- Facebook private reply: guide title, optional verified tool name and dedicated link immediately.
- Public comment reply: acknowledges the DM. The Instagram guide reply tells the viewer to tap the button, because the guide has not yet been sent at that point.
- Resources page: full-size visuals, copyable prompts, and the offer buttons linking to `/demo`.

The button labels and follow logic are shared server behavior, not editable fields in the campaign manifest. If a future campaign needs different button text or a different sequence, change and test the iZop server implementation before claiming that manifest alone can do it.
