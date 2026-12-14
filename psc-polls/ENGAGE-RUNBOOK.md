# SRJ EDU APP – Daily comment-engagement posts runbook (updated by Suraj 2026-12-13)

ONE post per day (Suraj, 2026-12-14), Instagram + Facebook (2 Buffer posts), scheduled same day:
- WRONG task, runs 9:00 AM IST on Mon, Wed, Fri only: 1 post "WHICH ONE IS WRONG? ❌" at 10:00 AM.
- GUESS task, runs 1:00 PM IST on Tue, Thu, Sat only: 1 post "GUESS THE NUMBER 🔢" (or "GUESS THE YEAR 📅") at 2:00 PM (Suraj 2026-12-14: original 10 AM and 2 PM times, scheduled 1 hour before publishing).
- Sunday: no post.
Which task you are is stated in your prompt. Do only that one. Never schedule a time in the past; check Buffer first and skip a slot that already has a post.

## Rules
- SIMPLE questions (Suraj: simple questions get more comments). Everyday Kerala PSC GK that most followers can answer from memory: Kerala basics, India basics (capitals, symbols, rivers, first persons, leaders), basic science, basic history dates. No tricky, long or obscure items.
- WRONG posts: question `ഇവയിൽ തെറ്റായ പ്രസ്താവന ഏത്?` + 4 SHORT statements (A-D, max ~28 chars each), exactly one wrong; the wrong one is a plausible tweak of a real fact. Random letter for the wrong one. 
- GUESS posts: easy fact with a number/year answer, 4 options. 
- PICTURE (Suraj 2026-12-13, wants attractive images): every post MUST have `ico` = ONE topic emoji shown big in a glowing ring (e.g. 🇮🇳 India, 🌊 river, 🏛️ history/polity, 🔬 science, 🌴 Kerala, 🗓️ year). The emoji must be the general TOPIC, never the answer or a hint to it (e.g. for a national-animal question do not show the tiger; use 🇮🇳). 
- Answer never on the image. Caption starts with the PREVIOUS post's answer in chronological order: `✅ മുൻ ചോദ്യത്തിന്റെ ഉത്തരം: <letter>) <answer>` + one short explanation line. The previous post is simply the last post in ENGAGE-LOG.md (whichever type, any earlier day), so Wrong posts start with the last Guess answer and Guess posts with the last Wrong answer. Read it from `psc-polls/ENGAGE-LOG.md` (the log must always hold each post's correct answer).  If an earlier post of today is missing in the log, say nothing wrong: use the last logged answer.
- Then teaser line (`തെറ്റ് കണ്ടുപിടിക്കാമോ? 🤔` / `എത്ര എന്ന് അറിയാമോ? 🤔`), `നിങ്ങളുടെ ഉത്തരം കമന്റ് ചെയ്യൂ 👇`, `#KeralaPSC #PSCQuestions #SRJEDUAPP` + #WhichOneIsWrong or #GuessTheNumber.
- Only facts you are confident in; never invent exam/year sources. No repeated fact/topic from ENGAGE-LOG.md, TF-LOG.md, LOG.md in the last 14 days.
- Never claim scheduled unless Buffer confirms. Never touch YouTube.

## Steps
1. Write `posts.json`: [{"file":"<today>-wrong-1","label":"WHICH ONE IS WRONG? ❌","ico":"🏛️","q":"ഇവയിൽ തെറ്റായ പ്രസ്താവന ഏത്?","o":[4]}, ...-wrong-2, -wrong-3] (or `<today>-guess-1..3` with label "GUESS THE NUMBER 🔢"). Render: `node psc-polls/tools/engage.js posts.json psc-polls/engage-images`. View the PNGs (nothing clipped). Never overwrite an existing file.
2. Commit + push PNGs and ENGAGE-LOG to `main` of srjs97/srj-edu-reels (add_repo access push; `git fetch --depth=1 origin main && git rebase origin/main` before pushing if rejected). Confirm raw URLs 200: `https://raw.githubusercontent.com/srjs97/srj-edu-reels/main/psc-polls/engage-images/<file>.png`
3. Buffer (org "My organization" 6b05ccaa5c3cdf93679ea380): list_posts scheduled first. create_post x2: Instagram 6b05ce018541f09ecb8d735d {instagram:{type:"post",shouldShareToFeed:true}}, Facebook 6b05ce598541f09ecb8d768f {facebook:{type:"post"}}; schedulingType automatic, mode customScheduled, dueAt today with +05:30, image asset = raw URL + altText. Free plan: 10 scheduled posts per channel; report if blocked.
4. Verify both posts show status scheduled.
5. Log in `psc-polls/ENGAGE-LOG.md` (date, time, type, question, options, correct answer + letter, explanation, Buffer IDs), commit, push. Try the Google Sheet MASTER TRACKER (id 1CrtGdllAutSYPUEAPgZ4y2cRIY2iY4-PpipS4MOtWa8) too; if "Permission denied", say so.
6. Final message, few lines.
