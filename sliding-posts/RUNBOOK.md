# SRJ EDU APP – Daily Sliding Post + Poll runbook

Runs once a day at about 5:45 AM IST in a fresh session (changed from the night before by Suraj on 2026-12-11). Goal: take the next topic from the Google Sheet "Days_Poll_Topics" (id 1AkOLTOcld3VlXaowb8qmUxx8iKof3FFPqSpWQizP4l4, tab 1000_Topics, columns A Day, B Subject/Category, C Poll Topic, D Comment Hook Type, E Status), make ONE 10-slide "10 PSC Facts" carousel and ONE daily poll, and schedule them in Buffer for TODAY (the same IST date as the run) on Instagram and Facebook.

## Slots (IST)
Let D = today's date in IST. Carousel at D 8:00 AM, poll at D 4:00 PM (changed from 10 AM and 6 PM by Suraj on 2026-12-07). Both on Instagram (id 6b18be005ead0a865d6555d2 after the 8 Dec reconnect; always confirm with list_channels) and Facebook (id 6b05ce598541f09ecb8d768f). Organization "My organization" id 6b05ccaa5c3cdf93679ea380. Do NOT touch YouTube.
Before creating anything, `list_posts` (scheduled) for those exact slots on both channels. If a slot already has a post, skip it. Never duplicate. If BOTH of D's slots are already filled on both channels (e.g. the first morning after the switch, 11 Dec, was made the night before), schedule nothing, do not render or log a new Day, and just report. The Buffer posts must exist before 7:50 AM IST; if 8 AM has passed, schedule at least 10 minutes ahead and say so.

## Steps
1. Read `sliding-posts/LOG.md`. Next day number N = last logged day + 1 (do not use the sheet Status to choose; Status is only updated for record). Read row for Day N in the sheet (A:E). If the sheet is unreachable or Day N is missing, stop and report.
2. Research the topic (row column C) with WebSearch/fetch. Every fact needs two independent sources (NCERT, PIB, Kerala govt/PSC sources, Britannica, official sites). Drop anything you cannot verify. Never invent facts. If sources disagree (common in PSC), use the wording the PSC books agree on or leave it out. Do not repeat facts already in LOG.md.
3. Write 10 facts, one per slide, natural Malayalam. Each slide: `t` = 1-2 short sentences with the key words wrapped in *asterisks* (rendered gold), `k` = short English key point shown in the white bar (e.g. "Latitude: 8°18' N – 12°48' N"). Slide 1 states the headline fact; slide 10 ends with a strong exam fact. Also write ONE poll: `q` Malayalam question, `o` 4 short options (names may be in English), one correct. Use the "Comment Hook Type" in column D (Confusing Fact / Most Mistaken / Tricky Exception / Year Trap) to make the poll tricky but fair. Poll must not just repeat a fact word for word from a prior poll in LOG.md.
4. Write `post.json` (see header of `sliding-posts/tools/render.js`): {"day":N,"date":"<D+1 as YYYY-MM-DD>","tag":"<CATEGORY IN CAPS, from column B, short>","slides":[10 items],"poll":{...}}. Render: `node sliding-posts/tools/render.js post.json sliding-posts/images` (needs playwright; chromium is preinstalled). LOOK at several PNGs (first, longest text, poll): Malayalam must not be clipped, the poll options must not overlap the footer. Shorten text if needed.
5. Commit and push the PNGs + LOG to `main` of srjs97/srj-edu-reels. Confirm raw URLs return 200: `https://raw.githubusercontent.com/srjs97/srj-edu-reels/main/sliding-posts/images/<date>-s01.png` ... `-s10.png`, `-poll.png`.
6. Captions (Malayalam, no markdown asterisks):
   - Carousel: `Day N • 10 PSC Facts 🔥 <topic in Malayalam>` + 1-2 lines about what the slides cover + "📌 Save ചെയ്യൂ ... 📤 Share ചെയ്യൂ ... 🔔 ദിവസവും PSC പഠിക്കാൻ SRJ EDU APP Follow ചെയ്യൂ" + hashtags (#SRJEDUAPP #KeralaPSC #PSCMalayalam #PSCFacts #LDC #LGS #DegreeLevel #GKMalayalam + topic tags; Facebook: only 5 hashtags).
   - Poll: first, when LOG.md has a previous poll: `✅ മുൻ പോളിന്റെ ഉത്തരം: <letter>) <answer>` + 1-2 line explanation. Then `Day N • Daily Poll 🔥 <topic>`, the question in one line, "A, B, C, D – ശരിയുത്തരം കമന്റ് ചെയ്യൂ 👇", "ഉത്തരം നാളത്തെ പോളിന്റെ ക്യാപ്ഷനിൽ.", follow line, hashtags (+ #DailyPoll #PSCQuiz).
7. Buffer `create_post` x4 (carousel IG, carousel FB, poll IG, poll FB): schedulingType automatic, mode customScheduled, dueAt with +05:30. IG metadata {instagram:{type:"post",shouldShareToFeed:true}}, FB metadata {facebook:{type:"post"}}. Carousel = the 10 slide URLs in order as image assets (with altText); poll = the poll image. If the plan's scheduled-post limit stops a post, schedule what fits and say which are missing.
8. Update the sheet: set column E of row for Day N to `Scheduled <D+1>` (Google Sheets update_values).
9. Append to `sliding-posts/LOG.md`: day, date, topic, the 10 facts (short), poll question + options + correct answer (this answer goes in NEXT day's poll caption), sources, Buffer post IDs. Commit and push.
10. Final message: topic, the poll with its correct answer, sources, Buffer post IDs.

## Rules
- Buffer posts are only scheduled; never say anything was published.
- Never fabricate. If a fact cannot be verified with two sources, drop it and use a verified one.
- Keep everything about SRJ EDU APP's existing look: same renderer, same colours.
