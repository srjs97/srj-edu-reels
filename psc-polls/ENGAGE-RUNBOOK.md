# SRJ EDU APP – Daily comment-engagement posts runbook (replaces True or False, chosen by Suraj 2026-12-07)

Runs daily at about 9:07 PM IST in a fresh session and prepares TOMORROW (D+1): TWO posts on Instagram + Facebook, Post 1 at 10:00 AM and Post 2 at 2:00 PM IST. Goal: lots of comments.
- Post 1 = "WHICH ONE IS WRONG? ❌" : question `ഇവയിൽ തെറ്റായ പ്രസ്താവന ഏത്?` + 4 SHORT statements (A-D, max ~28 chars each), exactly one wrong. The wrong one must be a plausible tweak of a real fact (wrong person/year/place), not a trick. Put the wrong statement at a random letter.
- Post 2 = "GUESS THE NUMBER 🔢" (or "GUESS THE YEAR 📅"): an easy Kerala PSC fact with a number/year answer, 4 options. Vary the topic (Kerala GK, India GK, science, history, constitution).
- Answer never on the image. Caption starts with the PREVIOUS post's answer: `✅ മുൻ ചോദ്യത്തിന്റെ ഉത്തരം: <letter>) <answer>` + one short explanation line (Post 1 gets yesterday's Post 2 answer, Post 2 gets Post 1's). Then a teaser line (e.g. `തെറ്റ് കണ്ടുപിടിക്കാമോ? 🤔` or `എത്ര എന്ന് അറിയാമോ? 🤔`), then `നിങ്ങളുടെ ഉത്തരം കമന്റ് ചെയ്യൂ 👇`, then `#KeralaPSC #PSCQuestions #SRJEDUAPP` plus #WhichOneIsWrong or #GuessTheNumber.
- Only facts you are confident in (quick search if in doubt). Never invent an exam/year source. Read `psc-polls/ENGAGE-LOG.md` and skim TF-LOG.md, LOG.md, current-affairs/LOG.md, sliding-posts/LOG.md: no repeated fact/topic in the last 14 days.
- Never claim scheduled unless Buffer confirms. Never touch YouTube.

## Steps
1. Write `posts.json`: [{"file":"<D+1>-wrong","label":"WHICH ONE IS WRONG? ❌","q":"ഇവയിൽ തെറ്റായ പ്രസ്താവന ഏത്?","o":[4]},{"file":"<D+1>-guess","label":"GUESS THE NUMBER 🔢","q":"...","o":[4]}]. Render: `node psc-polls/tools/engage.js posts.json psc-polls/engage-images`. Look at both PNGs (nothing clipped; options readable). Never overwrite an existing file.
2. Commit + push PNGs and ENGAGE-LOG to `main` of srjs97/srj-edu-reels (add_repo access push). Confirm raw URLs 200: `https://raw.githubusercontent.com/srjs97/srj-edu-reels/main/psc-polls/engage-images/<file>.png`
3. Buffer (org "My organization" 6b05ccaa5c3cdf93679ea380): list_posts scheduled first, skip slots that already have a post. create_post x4: Instagram 6b05ce018541f09ecb8d735d {instagram:{type:"post",shouldShareToFeed:true}}, Facebook 6b05ce598541f09ecb8d768f {facebook:{type:"post"}}; schedulingType automatic, mode customScheduled, dueAt D+1 10:00 and 14:00 with +05:30, image asset = raw URL + altText. Plan limit 10 scheduled per channel; report if blocked.
4. Verify all 4 posts show status scheduled.
5. Log in `psc-polls/ENGAGE-LOG.md` (date, type, question, options, correct answer, explanation, Buffer IDs), commit, push. Try the Google Sheet MASTER TRACKER (id 1CrtGdllAutSYPUEAPgZ4y2cRIY2iY4-PpipS4MOtWa8) too; if "Permission denied", say so.
6. Final message, few lines.
