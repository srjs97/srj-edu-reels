# SRJ EDU APP – PSC Maths question posts (IG + FB) runbook

Task fires at 6:25 AM, 12:25 PM, 6:25 PM, 9:55 PM IST (changed 2026-12-15). Each run schedules ONE post for the slot about 1 hour ahead (never days ahead; free Buffer plan = 10 scheduled per channel).
Slots (Suraj, 2026-12-15): 07:30 Basic | 13:30 Shortcut | 19:30 PYQ-slot | 23:00 Difficult. Run time -> slot: 6:25 -> 07:30, 12:25 -> 13:30, 18:25 -> 19:30, 21:55 -> 23:00. Schedule only about 1 hour ahead.
Posts go to Instagram AND Facebook (Suraj, 2026-12-14). Nothing for YouTube.

## Sheet
"SRJ PSC Maths FB Question Bank" id 14ROBNLKCTE4SvAGQXtC5UdBuVLP7WfTG2tupx8rDSgQ, tab QuestionBank, cols A-Y: A ID, B Subject, C Topic, D Difficulty, E Question, F-I options, J Correct (A-D), K Explanation (Malayalam), L Shortcut, M Source, N Publication Date, O Status (BANK/READY/SCHEDULED/PUBLISHED/SKIP), P Post URL, Q Reach, R Comments, S Shares, T Earnings, U Slot, V Hash, W Verified, X Image Link, Y Buffer Post ID. M0001 is a SAMPLE row, skip it.

## Steps (one question per run)
1. Check Buffer list_posts scheduled for today's slot on the FB channel; if one exists at that dueAt, stop.
2. Read the sheet. Pick the first row with Status BANK, Verified YES and Difficulty matching the slot (Basic/Shortcut/Difficult). PYQ slot (19:30): use a row labelled PYQ only if Source is a verified exam+year; otherwise use a Shortcut row and do NOT call it PYQ in the graphic or caption (badge shows SHORTCUT). Never invent PYQs.
3. Re-verify the answer yourself (recompute). If wrong, set Status SKIP and take the next.
4. Render: write data.json {"badge":"BASIC • <Topic>","q":"<question, <b>numbers</b> allowed>","o":[A,B,C,D]}, run `node psc-maths-fb/tools/render.js data.json psc-maths-fb/images/<ID>.png` (playwright at /opt/node22/lib/node_modules). View the PNG: nothing clipped, answer NOT shown.
5. git commit + push to main of srjs97/srj-edu-reels; confirm `https://raw.githubusercontent.com/srjs97/srj-edu-reels/main/psc-maths-fb/images/<ID>.png` returns 200.
6. Buffer (org 6b05ccaa5c3cdf93679ea380): upload_asset from the raw URL, then create_post x2 (schedulingType automatic, mode customScheduled, dueAt slot with +05:30): Facebook 6b05ce598541f09ecb8d768f metadata {facebook:{type:"post"}}; Instagram 6b18be005ead0a865d6555d2 metadata {instagram:{type:"post",shouldShareToFeed:true}}. Asset {image:{id,metadata:{altText}}}.
7. Caption (Malayalam, no markdown): first block = previous scheduled question's answer + short explanation + shortcut (skip if none), blank line, `🎯 <slot label> ചോദ്യം!` + question text, blank line, `നിങ്ങളുടെ ഉത്തരം കമന്റ് ചെയ്യൂ 👇`, blank line, `#SRJEDUAPP #KeralaPSC #PSCMaths #LDC #LGS`. Never reveal the current answer.
8. Verify with get_post/list_posts: status scheduled, right dueAt. Then update the sheet row: O=SCHEDULED, N=date, X=image URL, Y=Buffer FB id. Only claim scheduled after verification.
9. Top-up: if fewer than 6 BANK rows remain for any difficulty, generate 8 new ones (new unique IDs, no hash duplicates, Python-verified answers, Malayalam explanation + shortcut, Source "Original (SRJ)") using tools/bank_build.py style checks, and append to the sheet.
10. Failures: after the slot time, check list_posts status=error and retry with edit_post shareNow (Meta outages happen). Report only problems in the final message, in 2-3 lines.


## Instagram collaborator (Suraj, 2026-12-27) - MANDATORY
On the Instagram channel (srj_edu_app) post, set metadata.instagram.collaborators = ["srj_edu_app_maths"] in create_post (automatic scheduling, not trial reels). Verified working. Facebook/YouTube: no change.
