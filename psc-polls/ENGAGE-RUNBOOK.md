# SRJ EDU APP – Daily comment-engagement posts runbook (updated by Suraj 2026-12-13)

Two separate daily tasks, each schedules SAME-DAY posts on Instagram + Facebook (3 posts x 2 channels = 6 Buffer posts per run):
- WRONG task, runs 8:00 AM IST: 3 posts "WHICH ONE IS WRONG? ❌" at 9:00 AM, 9:30 AM, 10:00 AM.
- GUESS task, runs 12:00 PM IST: 3 posts "GUESS THE NUMBER 🔢" (or "GUESS THE YEAR 📅") at 1:00 PM, 2:00 PM, 3:00 PM.
Which task you are is stated in your prompt. Do only that one. Never schedule a time in the past; check Buffer first and skip slots that already have a post.

## Rules
- SIMPLE questions (Suraj: simple questions get more comments). Everyday Kerala PSC GK that most followers can answer from memory: Kerala basics, India basics (capitals, symbols, rivers, first persons, leaders), basic science, basic history dates. No tricky, long or obscure items.
- WRONG posts: question `ഇവയിൽ തെറ്റായ പ്രസ്താവന ഏത്?` + 4 SHORT statements (A-D, max ~28 chars each), exactly one wrong; the wrong one is a plausible tweak of a real fact. Random letter for the wrong one. Three different topics per run.
- GUESS posts: easy fact with a number/year answer, 4 options. Three different topics per run.
- PICTURE (Suraj 2026-12-13, wants attractive images): every post MUST have `ico` = ONE topic emoji shown big in a glowing ring (e.g. 🇮🇳 India, 🌊 river, 🏛️ history/polity, 🔬 science, 🌴 Kerala, 🗓️ year). The emoji must be the general TOPIC, never the answer or a hint to it (e.g. for a national-animal question do not show the tiger; use 🇮🇳). Different emoji for the 3 posts of a run.
- Answer never on the image. Caption starts with the PREVIOUS post's answer in chronological order: `✅ മുൻ ചോദ്യത്തിന്റെ ഉത്തരം: <letter>) <answer>` + one short explanation line. Chain: yesterday's last Guess (3 PM) -> W1 (9:00) -> W2 -> W3 -> G1 (1 PM) -> G2 -> G3. Read the last answers from `psc-polls/ENGAGE-LOG.md` (the log must always hold each post's correct answer).  If an earlier post of today is missing in the log, say nothing wrong: use the last logged answer.
- Then teaser line (`തെറ്റ് കണ്ടുപിടിക്കാമോ? 🤔` / `എത്ര എന്ന് അറിയാമോ? 🤔`), `നിങ്ങളുടെ ഉത്തരം കമന്റ് ചെയ്യൂ 👇`, `#KeralaPSC #PSCQuestions #SRJEDUAPP` + #WhichOneIsWrong or #GuessTheNumber.
- Only facts you are confident in; never invent exam/year sources. No repeated fact/topic from ENGAGE-LOG.md, TF-LOG.md, LOG.md in the last 14 days.
- Never claim scheduled unless Buffer confirms. Never touch YouTube.

## Steps
1. Write `posts.json`: [{"file":"<today>-wrong-1","label":"WHICH ONE IS WRONG? ❌","ico":"🏛️","q":"ഇവയിൽ തെറ്റായ പ്രസ്താവന ഏത്?","o":[4]}, ...-wrong-2, -wrong-3] (or `<today>-guess-1..3` with label "GUESS THE NUMBER 🔢"). Render: `node psc-polls/tools/engage.js posts.json psc-polls/engage-images`. View the PNGs (nothing clipped). Never overwrite an existing file.
2. Commit + push PNGs and ENGAGE-LOG to `main` of srjs97/srj-edu-reels (add_repo access push; `git fetch --depth=1 origin main && git rebase origin/main` before pushing if rejected). Confirm raw URLs 200: `https://raw.githubusercontent.com/srjs97/srj-edu-reels/main/psc-polls/engage-images/<file>.png`
3. Buffer (org "My organization" 6b05ccaa5c3cdf93679ea380): list_posts scheduled first. create_post x6: Instagram 6b18be005ead0a865d6555d2 {instagram:{type:"post",shouldShareToFeed:true}}, Facebook 6b05ce598541f09ecb8d768f {facebook:{type:"post"}}; schedulingType automatic, mode customScheduled, dueAt today with +05:30, image asset = raw URL + altText. Free plan: 10 scheduled posts per channel; report if blocked.
4. Verify all 6 posts show status scheduled.
5. Log in `psc-polls/ENGAGE-LOG.md` (date, time, type, question, options, correct answer + letter, explanation, Buffer IDs), commit, push. Try the Google Sheet MASTER TRACKER (id 1CrtGdllAutSYPUEAPgZ4y2cRIY2iY4-PpipS4MOtWa8) too; if "Permission denied", say so.
6. Final message, few lines.

## UPDATE 2026-12-16 (Suraj)
- WRONG: only 1 post/day at 9:00 AM. GUESS: only 1 post/day at 1:00 PM (IG+FB), scheduled by the 12:00 PM run only; 1:00 and 2:00 PM runs do nothing. Caption chain: 1 PM Guess starts with the previous 9 AM wrong answer; 9 AM wrong starts with the previous day's last answer (16 Dec: C) 8).
