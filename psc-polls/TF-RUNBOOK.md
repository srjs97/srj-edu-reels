# SRJ EDU APP – Daily "True or False Challenge" runbook

Replaces the repeated-question polls (stopped 2026-12-06 by Suraj). Runs daily at about 9:07 PM IST in a fresh session and prepares TOMORROW's posts (D+1). TWO small quiz posts per day (Suraj, 2026-12-06): Post 1 at 10:00 AM and Post 2 at 2:00 PM IST on D+1 (times changed by Suraj 2026-12-07 from 6:30/2:00 PM), both on Instagram + Facebook. If a slot is already past, move to the next day's slot and say so. Never schedule in the past.

## Rules
- One short Malayalam statement that is clearly TRUE or clearly FALSE (Kerala PSC relevant: Kerala GK, history, geography, constitution, science, India GK). Easy enough that most people can answer from memory; use one TRUE and one FALSE per day (swap which comes first now and then). A FALSE statement must be a plausible tweak of a real fact (wrong person/year/place), not a trick.
- Only facts you are confident in; quick search if in doubt. Never invent an exam/year source: note a source only if verified.
- Read `psc-polls/TF-LOG.md` (and skim psc-polls/LOG.md, current-affairs/LOG.md, sliding-posts/LOG.md): no repeated statement or topic from the last 14 days.
- Answer never shown on the image. Caption starts with the PREVIOUS post's answer: `✅ മുൻ ചോദ്യത്തിന്റെ ഉത്തരം: TRUE/FALSE` + one short line of explanation (Post 2 gets Post 1's answer; Post 1 gets yesterday's Post 2 answer). Last PSC poll answer before this series was C) 1930, ignore it.
- Never claim scheduled unless Buffer confirms. Never touch YouTube.

## Steps
1. Write `tf.json`: [{"file":"<D+1>-true-false","s":"..."},{"file":"<D+1>-true-false-2","s":"..."}] (Malayalam statements, max ~2 lines each); render `node psc-polls/tools/tf.js tf.json psc-polls/tf-images`. Look at the PNG: nothing clipped. Never overwrite an existing file.
2. Commit + push PNG and TF-LOG to `main` of srjs97/srj-edu-reels (add_repo access push). Confirm raw URL 200: `https://raw.githubusercontent.com/srjs97/srj-edu-reels/main/psc-polls/tf-images/<file>.png`
3. Caption (short Malayalam, no markdown asterisks): previous-answer line, blank line, `TRUE ആണോ FALSE ആണോ? 🤔` + the topic hint line, blank line, `നിങ്ങളുടെ ഉത്തരം കമന്റ് ചെയ്യൂ 👇`, blank line, `#TrueOrFalse #KeralaPSC #PSCQuestions #SRJEDUAPP`.
4. Buffer (org "My organization" 6b05ccaa5c3cdf93679ea380): list_posts scheduled first, skip an existing slot. create_post x4 (Post 1 at 10:00 AM, Post 2 at 2:00 PM, each on IG and FB): Instagram 6b05ce018541f09ecb8d735d {instagram:{type:"post",shouldShareToFeed:true}}, Facebook 6b05ce598541f09ecb8d768f {facebook:{type:"post"}}; schedulingType automatic, mode customScheduled, dueAt with +05:30, image asset = raw URL + altText. Plan limit 10 scheduled posts per channel; report if it blocks.
5. Verify all 4 posts show status scheduled (create result or get_post).
6. Log in `psc-polls/TF-LOG.md` (date, statement, answer, explanation, Buffer IDs), commit, push. Also add a row to the Google Sheet MASTER TRACKER (id 1CrtGdllAutSYPUEAPgZ4y2cRIY2iY4-PpipS4MOtWa8, Content Type "True or False Challenge") if the Sheets connector works; if "Permission denied", say so and rely on TF-LOG.
7. Final message, few lines: statement, answer, time, Buffer verification, problems.
