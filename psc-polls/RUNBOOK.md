# SRJ EDU APP – Daily PSC repeated-question polls runbook

Runs daily at about 4:47 PM IST in a fresh session. Prep must be finished by 6:00 PM IST. Goal: 2 simple, frequently repeated Kerala PSC MCQ poll images, scheduled in Buffer on Instagram + Facebook TODAY (D, IST): Poll 1 at 6:30 PM, Poll 2 at 7:30 PM.
If it is already past 6:30 PM when you run, schedule for the next day's slots instead and say so. Never schedule at a time in the past.

## Rules
- Questions must be genuinely frequently asked Kerala PSC questions (LDC, LGS, Degree level, Secretariat Assistant etc.). Simple, short, answerable from memory (Kerala GK, history, geography, constitution, general science, India GK). No lengthy or confusing questions. 4 options A-D, one correct, short options.
- Only use facts you are confident in; check with a quick search/2 sources if any doubt. NEVER invent an exam/year source: put "source" only when verified, otherwise state "standard PSC GK, no exam/year claimed".
- Read `psc-polls/LOG.md`: no question repeated, and avoid the same topic twice in one day. Also skim `current-affairs/LOG.md` and `sliding-posts/LOG.md` for overlap (e.g. India's area/rank).
- The answer is NEVER shown on the image. Caption of each poll starts with the PREVIOUS poll's answer (user rule): Poll 1 caption starts with the answer of the last logged poll (previous day's Poll 2), Poll 2 caption starts with Poll 1's answer.
- Do not claim anything is scheduled until Buffer confirms (status "scheduled" in the create/get result). Never touch the YouTube channel.

## Steps
1. Pick 2 questions, write `polls.json` (outside the repo): [{"file":"<D>-psc-poll-1","n":1,"q":"Malayalam question","o":[4 short options]},{...poll-2}] (file date = D, the posting date).
2. Render: `node psc-polls/tools/render.js polls.json psc-polls/images` (playwright/chromium preinstalled; reuses fonts from current-affairs/tools/fonts). Same design as the sliding-post daily poll (Day N poll). Look at both PNGs: Malayalam fully visible, nothing clipped. Never overwrite an existing PNG.
3. Commit + push PNGs and LOG to `main` of srjs97/srj-edu-reels (use add_repo with access push if needed). Confirm raw URLs return 200: `https://raw.githubusercontent.com/srjs97/srj-edu-reels/main/psc-polls/images/<file>.png`
4. Captions (short Malayalam, no markdown asterisks), exactly this shape:
   `✅ മുൻ ചോദ്യത്തിന്റെ ഉത്തരം: <letter>) <answer>` + blank line + a one-line teaser question like `<topic>… ഓർമ്മയുണ്ടോ? 🤔` + blank line + `നിങ്ങളുടെ ഉത്തരം കമന്റ് ചെയ്യൂ 👇` + blank line + `#KeralaPSC #PSCQuestions #LDC #SRJEDUAPP`. Do not reveal the current answer.
5. Buffer (org "My organization" 6b05ccaa5c3cdf93679ea380): check `list_posts` (scheduled) first for these slots, skip any that exist. `create_post` x4: schedulingType automatic, mode customScheduled, dueAt with +05:30. Instagram 6b05ce018541f09ecb8d735d metadata {instagram:{type:"post",shouldShareToFeed:true}}; Facebook 6b05ce598541f09ecb8d768f metadata {facebook:{type:"post"}}. Image asset = raw URL + altText. Plan limit: 10 scheduled posts per channel; if it blocks, schedule what fits and report.
6. Verify: `list_posts` scheduled / `get_post` for each of the 4 IDs shows status scheduled and the right dueAt.
7. Log in Google Sheet MASTER TRACKER (id 1CrtGdllAutSYPUEAPgZ4y2cRIY2iY4-PpipS4MOtWa8, sheetId 0, append below the last row, one row per poll, columns A-O): Date, "SRJ Education", "Current Affairs Question" is NOT right here: use Content Type "PSC Poll" if present in dropdown, else "Poll Carousel"; Topic (= question), Platform "Instagram + Facebook", Script Status, Editing Status, Schedule Date, Publish Status "Scheduled" (only if verified in step 6), Post Link blank, Notes (options A-D, correct answer, source if verified, IG caption, FB caption, Buffer IDs), Production Stage SCHEDULED, Status READY, Publish Times "6:30 PM IST" / "7:30 PM IST", Draft File "psc-polls/LOG.md". Read the sheet's last rows first to copy the formatting of existing rows.
8. Append to `psc-polls/LOG.md` (question, options, correct answer, topic, source if verified, Buffer IDs), commit, push.
9. Final message (few lines): the 2 questions with answers, scheduled times, Buffer verification result, any problem.
