# SRJ EDU APP – Daily "True or False Challenge" runbook

Replaces the repeated-question polls (stopped 2026-12-06 by Suraj). Runs daily at about 4:47 PM IST in a fresh session. ONE small quiz post per day, scheduled in Buffer for TODAY (D, IST) at 6:30 PM on Instagram + Facebook. If it is already past 6:30 PM, use the next free evening slot (7:30 PM) or next day 6:30 PM and say so. Never schedule in the past.

## Rules
- One short Malayalam statement that is clearly TRUE or clearly FALSE (Kerala PSC relevant: Kerala GK, history, geography, constitution, science, India GK). Easy enough that most people can answer from memory; vary between TRUE and FALSE answers (do not do the same answer 3 days in a row). A FALSE statement must be a plausible tweak of a real fact (wrong person/year/place), not a trick.
- Only facts you are confident in; quick search if in doubt. Never invent an exam/year source: note a source only if verified.
- Read `psc-polls/TF-LOG.md` (and skim psc-polls/LOG.md, current-affairs/LOG.md, sliding-posts/LOG.md): no repeated statement or topic from the last 14 days.
- Answer never shown on the image. Caption starts with the PREVIOUS day's answer: `✅ ഇന്നലത്തെ ഉത്തരം: TRUE/FALSE` + one short line of explanation (first ever post has none). Last PSC poll answer before this series was C) 1930, ignore it.
- Never claim scheduled unless Buffer confirms. Never touch YouTube.

## Steps
1. Write `tf.json`: [{"file":"<D>-true-false","s":"Malayalam statement (max ~2 lines)"}]; render `node psc-polls/tools/tf.js tf.json psc-polls/tf-images`. Look at the PNG: nothing clipped. Never overwrite an existing file.
2. Commit + push PNG and TF-LOG to `main` of srjs97/srj-edu-reels (add_repo access push). Confirm raw URL 200: `https://raw.githubusercontent.com/srjs97/srj-edu-reels/main/psc-polls/tf-images/<file>.png`
3. Caption (short Malayalam, no markdown asterisks): previous-answer line, blank line, `TRUE ആണോ FALSE ആണോ? 🤔` + the topic hint line, blank line, `നിങ്ങളുടെ ഉത്തരം കമന്റ് ചെയ്യൂ 👇`, blank line, `#TrueOrFalse #KeralaPSC #PSCQuestions #SRJEDUAPP`.
4. Buffer (org "My organization" 6b05ccaa5c3cdf93679ea380): list_posts scheduled first, skip an existing slot. create_post x2: Instagram 6b05ce018541f09ecb8d735d {instagram:{type:"post",shouldShareToFeed:true}}, Facebook 6b05ce598541f09ecb8d768f {facebook:{type:"post"}}; schedulingType automatic, mode customScheduled, dueAt with +05:30, image asset = raw URL + altText. Plan limit 10 scheduled posts per channel; report if it blocks.
5. Verify both posts show status scheduled (create result or get_post).
6. Log in `psc-polls/TF-LOG.md` (date, statement, answer, explanation, Buffer IDs), commit, push. Also add a row to the Google Sheet MASTER TRACKER (id 1CrtGdllAutSYPUEAPgZ4y2cRIY2iY4-PpipS4MOtWa8, Content Type "True or False Challenge") if the Sheets connector works; if "Permission denied", say so and rely on TF-LOG.
7. Final message, few lines: statement, answer, time, Buffer verification, problems.
