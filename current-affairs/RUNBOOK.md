# SRJ EDU APP – Daily Current Affairs runbook (one carousel post per day)

Rules from Suraj: Buffer only accepts a post about 1 hour before its publish time (2026-12-15). Current affairs is ONE post per day at 12:30 PM IST on Instagram + Facebook (2026-12-16). Each post is a CAROUSEL, not a poll-style single card (2026-12-21).

## Slot
The run starts about 11:35 AM IST and creates the post for today 12:30 PM IST. FIRST list scheduled Buffer posts on Instagram and Facebook (org "My organization", id 6b05ccaa5c3cdf93679ea380) whose text contains "#CurrentAffairs". If today 12:30 PM already has one on a channel, skip that channel; if both have it, stop and report "already scheduled". Never schedule in the past; if it is already past 12:30 PM, stop and report. Never touch non-current-affairs posts or YouTube.

## Format: carousel of 2 slides
Slide 1 = question card (`<file>.png`, answer NOT shown). Slide 2 = answer card (`<file>-a.png`: correct option, 2-3 short lines of Malayalam explanation, source line). One entry in cards.json renders both when it has `"ans":true,"correct":<0-3>,"exp":"...","src":"ഉറവിടം: ..."` (see `tools/render_cards.js`, `tools/tpl_ans.html`).

## Steps (create the Buffer post by about 25 minutes before the slot)
1. Read `current-affairs/LOG.md`. Note every earlier question (no repeats of topic or answer) and the answer + 1-2 line explanation of the LAST logged question.
2. Research with WebSearch/fetch: ONE current affairs item from the last 24-72 hours (older only if nothing better), relevant for Kerala PSC LDC/LGS/Degree level (Kerala, India, awards, defence, science, sports, economy, international). Mix topics with the last few log entries. Every fact needs at least two independent sources; prefer PIB, The Hindu, official sites. Never invent news. If nothing can be verified, skip and report.
3. Write: question in natural Malayalam, 4 short neutral options, correct answer, 2-3 short line Malayalam explanation, sources.
4. Render: write `cards.json` as a list with one item (svg is a rich flat vector hero illustration of the topic in a 1000x500 viewBox, fills the whole frame; style of existing cards in `cards/`, sample `samples/new-style-sample-railway.png`). Run `node current-affairs/tools/render_cards.js cards.json current-affairs/cards` (NODE_PATH=/opt/node22/lib/node_modules if needed). File base name `YYYY-MM-DD-ca-1230` gives `...-1230.png` and `...-1230-a.png`. Look at BOTH PNGs: Malayalam must render fully, nothing clipped. Never overwrite an existing PNG.
5. Commit and push both PNGs to `main` of srjs97/srj-edu-reels (fetch and rebase first if the push is refused). Confirm both raw URLs return 200: `https://raw.githubusercontent.com/srjs97/srj-edu-reels/main/current-affairs/cards/<file>.png`
6. Caption (Malayalam, no markdown asterisks):
   - Starts with `✅ മുൻ ചോദ്യത്തിന്റെ ഉത്തരം: <option letter>) <answer>` + 1-2 line explanation of the PREVIOUS question.
   - Then `🎯 ഇന്നത്തെ ചോദ്യം!` + the question in one short line + "ഉത്തരം കമന്റ് ചെയ്യൂ 👇, ശരിയായ ഉത്തരം അടുത്ത സ്ലൈഡിൽ ➡️"
   - Hashtags: #SRJEDUAPP #KeralaPSC #CurrentAffairs #PSCQuiz #LDC #LGS #DegreeLevel #GKMalayalam + 1-2 topic tags.
7. Buffer: `upload_asset` (url = raw GitHub URL) for both PNGs, then `create_post` for each channel as a carousel: assets = [question slide, answer slide] in that order, each `{image:{id,metadata:{altText}}}`; schedulingType automatic, mode customScheduled, dueAt today 12:30 with +05:30.
   - Instagram channel srj_edu_app id 6b18be005ead0a865d6555d2 (confirm with list_channels), metadata.instagram {type: post, shouldShareToFeed: true}
   - Facebook page id 6b05ce598541f09ecb8d768f, metadata.facebook {type: post}
   - If Buffer refuses as too early, wait a few minutes and retry (still before the slot). Plan limit is 10 scheduled posts per channel: if full, skip that channel and report.
8. Append a block to `current-affairs/LOG.md`: date, question, correct answer, explanation, sources, Buffer post ids; commit and push (rebase if needed).
9. Report in 2-4 lines: the question, answer, sources, Buffer post ids, anything skipped and why.

## Rules
- Do not claim anything was published; Buffer posts are only scheduled. Say scheduled only after Buffer confirms status scheduled.
- Keep answer options neutral (no hint in the question). The answer appears only on slide 2.
