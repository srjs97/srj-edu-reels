# SRJ EDU APP – Daily Current Affairs runbook

Run once a day at about 8:47 PM IST (fresh session). Goal: create the next 3 Kerala PSC current affairs MCQ posts and schedule them in Buffer on Instagram and Facebook.

## Slots (IST) – one MCQ per slot, both Instagram and Facebook
Daily slots since 2026-12-07 (Suraj): 6:00 AM, 12:00 PM (noon) and 12:00 AM (midnight, i.e. 00:00 at the start of the next calendar date). Chronological order of the cycle: 6 AM, 12 PM, 12 AM. Older sets used 8 AM / 1 PM / 5 PM or 6 AM / 12 PM / 5 PM; do not touch their already scheduled posts.
RULE (Suraj, 2026-12-07): each night schedule ONLY the next calendar date's three slots: 12:00 AM (00:00), 6:00 AM, 12:00 PM IST. Never schedule beyond tomorrow (no posts for the day after). Look at Buffer `list_posts` (scheduled, Instagram and Facebook, text contains "#CurrentAffairs"; ignore sliding post, reel, maths, true/false posts) and create only the slots of tomorrow that are still empty. Never schedule in the past and never put two current affairs posts in one slot. Example: run on 8 Dec night creates 9 Dec 12 AM, 9 Dec 6 AM, 9 Dec 12 PM. The previous-answer line for the first new post is the answer of the last scheduled question in slot order.
Before creating anything, re-check Buffer for these exact slots. If a slot already has a current affairs post, skip it. Never create duplicates.

## Steps
1. Read `current-affairs/LOG.md` (all earlier questions; no repeats of topics or answers) and note the last logged question's answer: it goes at the top of Q1's caption.
2. Research with WebSearch/fetch: 3 current affairs items from the last 24–72 hours, relevant for Kerala PSC LDC/LGS/Degree level (Kerala, India, awards, defence, science, sports, economy, international). Every fact needs at least two independent sources; prefer PIB, The Hindu, official sites. Drop anything unverified. Never invent news. Mix topics (not 3 of the same kind).
3. For each item write: question in natural Malayalam, 4 short options, correct answer, 1–2 line Malayalam explanation, sources.
4. Render cards: write `cards.json` (see `tools/render_cards.js`), each svg is a flat vector illustration of the topic in a 1080x380 viewBox (match style of existing cards in `cards/`). Run `node current-affairs/tools/render_cards.js cards.json current-affairs/cards`. Look at each PNG: Malayalam must render fully, nothing clipped. File names: `YYYY-MM-DD-ca-q1.png` etc. with date = D+1 (the date of the set's first slot). Never overwrite an existing PNG: the previous set's Q3 card is still scheduled when you run.
5. Commit and push the PNGs to `main` of srjs97/srj-edu-reels. Confirm each raw URL returns 200:
   `https://raw.githubusercontent.com/srjs97/srj-edu-reels/main/current-affairs/cards/<file>.png`
6. Captions (Malayalam), per post:
   - Starts with `✅ മുൻ ചോദ്യത്തിന്റെ ഉത്തരം: <option letter>) <answer>` + 1–2 line explanation of the PREVIOUS question (previous = the question published just before this one in slot order; for Q1 use the last logged question).
   - Then `🎯 ഇന്നത്തെ ചോദ്യം!` + the question in one short line + "ശരിയുത്തരം കമന്റ് ചെയ്യൂ 👇" + "ഉത്തരം അടുത്ത പോസ്റ്റിൽ."
   - Hashtags: #SRJEDUAPP #KeralaPSC #CurrentAffairs #PSCQuiz #LDC #LGS #DegreeLevel #GKMalayalam + 1–2 topic tags.
   - No markdown asterisks.
7. Buffer (organization "My organization", id 6b05ccaa5c3cdf93679ea380): `create_post`, schedulingType automatic, mode customScheduled, dueAt with +05:30.
   - Instagram channel srj_edu_app id 6b18be005ead0a865d6555d2 (check list_channels), metadata.instagram {type: post, shouldShareToFeed: true}
   - Facebook page channel id 6b05ce598541f09ecb8d768f, metadata.facebook {type: post}
   - Image asset = upload_asset(url=raw GitHub URL) then pass the asset id with altText. Do NOT touch the YouTube channel.
   - Plan limit is 10 scheduled posts at a time; if creating would exceed it, schedule what fits and say so.
8. Append the new block to `current-affairs/LOG.md` (questions, correct answers, explanations, sources, slots), commit and push.
9. Report in the final message: the 3 questions with answers and sources, and the Buffer post IDs.

## Rules
- Do not claim anything was published; Buffer posts are only scheduled.
- If research cannot verify 3 good items, schedule fewer and report which slots are empty. Never fabricate to fill a slot.
- Keep answer options neutral (no hint in the question). Answer is not shown on the card.
