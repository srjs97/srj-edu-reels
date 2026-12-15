# SRJ EDU APP – Daily Current Affairs runbook (one post per run)

Rule from Suraj (2026-12-15): Buffer only accepts a post about 1 hour before its publish time. So there is NO nightly batch any more. Three runs a day, each makes and schedules exactly ONE current affairs MCQ post (Instagram + Facebook) for a slot about an hour ahead.

## Slots and run times (IST)
| Run starts about | Creates the post for | Slot name |
|---|---|---|
| 5:05 AM | today 6:00 AM | morning |
| 11:05 AM | today 12:00 PM | noon |
| 11:05 PM | next calendar date 12:00 AM (00:00) | midnight |
Work out the slot from the current IST time (about 5 AM -> 6:00 AM today; about 11 AM -> 12:00 PM today; about 11 PM -> 00:00 of tomorrow's date). Posts of the same day never share a slot.
FIRST list scheduled Buffer posts on Instagram and Facebook (org "My organization", id 6b05ccaa5c3cdf93679ea380) whose text contains "#CurrentAffairs". If that slot already has a current affairs post on a channel, skip that channel; if both channels have it, stop and report "already scheduled". Never schedule in the past; if less than 10 minutes remain before the slot, skip and report. Never touch non-current-affairs posts or YouTube. Posts created by earlier batch runs for later slots are fine: do not duplicate or move them.

## Steps (finish and create the Buffer post by about 25 minutes before the slot)
1. Read `current-affairs/LOG.md`. Note every earlier question (no repeats of topic or answer) and the answer + 1-2 line explanation of the LAST logged question (previous question = the most recent entry by slot time).
2. Research with WebSearch/fetch: ONE current affairs item from the last 24-72 hours (older only if nothing better), relevant for Kerala PSC LDC/LGS/Degree level (Kerala, India, awards, defence, science, sports, economy, international). Mix topics with the last few log entries. Every fact needs at least two independent sources; prefer PIB, The Hindu, official sites. Never invent news. If nothing can be verified, skip the slot and report.
3. Write: question in natural Malayalam, 4 short neutral options, correct answer, 1-2 line Malayalam explanation, sources.
4. Render the card: write `cards.json` as a list with one item (see `tools/render_cards.js`; svg is a flat vector illustration of the topic in a 1000x500 viewBox (large framed hero scene, fill the whole frame, no empty areas), match the style of existing cards in `cards/`). Run `node current-affairs/tools/render_cards.js cards.json current-affairs/cards` (NODE_PATH=/opt/node22/lib/node_modules if needed). File name: `YYYY-MM-DD-ca-HHMM.png` with the post's date and slot time (for example `2026-12-16-ca-0600.png`, `2026-12-16-ca-1200.png`, `2026-12-16-ca-0000.png`). Look at the PNG: Malayalam must render fully, nothing clipped. Never overwrite an existing PNG.
5. Commit and push the PNG to `main` of srjs97/srj-edu-reels (git fetch and rebase first if the push is refused). Confirm the raw URL returns 200: `https://raw.githubusercontent.com/srjs97/srj-edu-reels/main/current-affairs/cards/<file>.png`
6. Caption (Malayalam, no markdown asterisks):
   - Starts with `✅ മുൻ ചോദ്യത്തിന്റെ ഉത്തരം: <option letter>) <answer>` + 1-2 line explanation of the PREVIOUS question.
   - Then `🎯 ഇന്നത്തെ ചോദ്യം!` + the question in one short line + "ശരിയുത്തരം കമന്റ് ചെയ്യൂ 👇" + "ഉത്തരം അടുത്ത പോസ്റ്റിൽ."
   - Hashtags: #SRJEDUAPP #KeralaPSC #CurrentAffairs #PSCQuiz #LDC #LGS #DegreeLevel #GKMalayalam + 1-2 topic tags.
7. Buffer: `upload_asset` (url = the raw GitHub URL) once, then `create_post` for each channel: schedulingType automatic, mode customScheduled, dueAt = the slot with +05:30, asset id with altText.
   - Instagram channel srj_edu_app id 6b18be005ead0a865d6555d2 (confirm with list_channels), metadata.instagram {type: post, shouldShareToFeed: true}
   - Facebook page id 6b05ce598541f09ecb8d768f, metadata.facebook {type: post}
   - If Buffer refuses as too early, wait a few minutes and retry (still before the slot). Plan limit is 10 scheduled posts per channel: if full, skip that channel and report.
8. Append a block to `current-affairs/LOG.md`: slot, question, correct answer, explanation, sources, Buffer post ids; commit and push (rebase if needed).
9. Report in 2-4 lines: the question, answer, sources, Buffer post ids, anything skipped and why.

## Rules
- Do not claim anything was published; Buffer posts are only scheduled. Say scheduled only after Buffer confirms status scheduled.
- Keep answer options neutral (no hint in the question). The answer is not shown on the card.
