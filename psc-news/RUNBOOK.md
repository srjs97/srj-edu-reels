# SRJ EDU APP – Daily Kerala PSC News & Updates runbook

Runs daily at 8:00 PM IST (scheduled task, fresh session). Goal: ONE verified Kerala PSC / Kerala govt-job update, as a 1080x1350 Malayalam news graphic, scheduled in Buffer on Instagram + Facebook for **22:00 IST the same night** (D = today's date in IST).
Set up 2026-12-01 at Suraj's request. Suraj approved auto-scheduling for this slot; do not ask again.

## Hard rules
- Never invent news. Every fact on the image and caption (post name, category number, district, dates, deadlines) must be read from the official PDF/page itself. If you cannot open the official source, either use a reliable news report that clearly cites it (badge NEWS REPORT, say "റിപ്പോർട്ട്" in caption) or skip.
- If there is no real, useful update today: post NOTHING. Write a SKIPPED line in LOG.md and report "skipped, no verified update". Never post filler.
- No repeats: read LOG.md first. Same item again only if there is a NEW development (e.g. shortlist -> ranked list, new date, deadline tomorrow).
- No clickbait, no exaggeration, no unnecessary emojis. Simple, natural Malayalam; English post names may stay in English.
- Do not claim scheduled unless Buffer returns status "scheduled". Never use shareNow. Never touch YouTube. Never delete or move other posts.

## Steps
1. **Research (prefer last 24 h).** keralapsc.gov.in is blocked for curl/WebFetch from Bash in this environment; read it with the `web-fetch` agent (Agent tool, subagent_type web-fetch): https://www.keralapsc.gov.in/latest (+ `?page=1`), https://www.keralapsc.gov.in/notifications, https://www.keralapsc.gov.in/press-release (if exists), and the exam-programme / "for confirmation" PDFs. Then WebSearch for news context (Kerala Kaumudi, Mathrubhumi, Manorama, The Hindu) on: new notifications + last dates, exam date changes/postponements, confirmation & admission tickets, shortlists, ranked lists, answer keys, results, OTR/profile changes, departmental tests, other Kerala govt recruitment (KDRB, HCK, KSEB, etc.).
2. **Select one update.** Suraj's rule (2026-12-01): give top importance to deadlines, i.e. application last dates (apply-by), confirmation (for-confirmation / after-confirmation) last dates, and exam dates. Priority order:
   1. Application last date or confirmation last date falling today, tomorrow or within the next ~7 days (closest deadline first; a deadline that is today/tomorrow beats everything).
   2. New notification with a last date, exam date announced/changed/postponed, admission ticket for an exam in the next few days.
   3. Big ranked list / shortlist (LDC, LGS, VEO, Police, Secretariat Assistant, Degree-level, statewide posts), results, answer keys.
   4. Small single-district lists for niche posts are lowest.
   If several deadline items exist, a clean roundup (max 3 rows, each with its date) is fine, e.g. "ഈ ആഴ്ചത്തെ അവസാന തീയതികൾ". Always put the deadline in a `hi:true` fact row and in the caption's 📅 line (tag: അവസാന തീയതി when it is a deadline post). Get the exact last date from the official notification / confirmation PDF; never guess it.
3. **Open the official PDF/page via web-fetch** and copy exact: post name, Cat. No., district/statewide, list/notification number, dates (last date, exam date, wef date). Record the official URL.
4. **Write news.json** (outside the repo, e.g. scratchpad), format in `tools/render.js` header:
   - `tag`: one of നോട്ടിഫിക്കേഷൻ / പരീക്ഷാ തീയതി / ഷോർട്ട് ലിസ്റ്റ് / റാങ്ക് ലിസ്റ്റ് / അഡ്മിഷൻ ടിക്കറ്റ് / ഉത്തരസൂചിക / ഫലം / പ്രധാന അറിയിപ്പ് / സർക്കാർ ജോലി
   - `date`: D in Malayalam, e.g. `01 ഡിസംബർ 2026`
   - `head`: strong factual Malayalam headline, <= ~60 characters, key words in `<em>`
   - `sub`: 1-2 short lines explaining what happened
   - `facts`: 2-4 rows (cat no., district, important date/deadline...); the most urgent date row gets `"hi":true`
   - `ico`: optional emoji for the big icon ring (default comes from `tag`: 📋 shortlist, 🏆 rank list, 📢 notification, ⏰ deadline, 📅 exam date, 🎫 admission ticket, 🔑 answer key, 🎯 result); pick a fitting one when the default is not right
   - `official`: true for keralapsc.gov.in / gov sources, false for news reports; `src`: domain shown on the image
   - `file`: `D-psc-news` (add `-2` if a file for D exists; never overwrite)
5. **Render** (design v2, 13 Dec 2026, Suraj asked for more attractive images: starry nebula background, SRJ logo, big emoji icon ring, gold tag, glass fact cards, amber follow footer; do not revert to the old flat design): `node psc-news/tools/render.js news.json psc-news/images`. It prints OK or OVERFLOW; on OVERFLOW shorten text. Look at the PNG (Read tool): Malayalam conjuncts correct, nothing clipped, facts exactly match the source.
6. **Host**: commit + push the PNG to `main` of srjs97/srj-edu-reels; `curl -sI` the raw URL `https://raw.githubusercontent.com/srjs97/srj-edu-reels/main/psc-news/images/<file>.png` must be 200.
7. **Caption** (same text both platforms, no markdown asterisks):
   ```
   📢 <Malayalam headline>

   <2-3 short factual lines: what, who it affects, key numbers>
   📅 <important date / deadline, if any>
   🔗 ഔദ്യോഗിക വിവരം: <official URL or keralapsc.gov.in>

   ദിവസവും Kerala PSC അപ്ഡേറ്റുകൾക്കായി SRJ EDU APP ഫോളോ ചെയ്യൂ.

   #KeralaPSC #PSCNews #PSCUpdates #KeralaJobs #SRJEDUAPP + 1-3 topic tags (e.g. #LDC #RankList #CivilExciseOfficer)
   ```
   For a news report source write `(റിപ്പോർട്ട്: <outlet>)` instead of "ഔദ്യോഗിക വിവരം".
8. **Buffer** (org "My organization" 6b05ccaa5c3cdf93679ea380, Asia/Kolkata):
   - `list_posts` status scheduled. If a post with `psc-news/images/` already exists at D 22:00, stop (already done).
   - Count scheduled posts per channel: free plan = max 10 per channel. If a channel already has 10, skip that channel and report it as skipped (never delete or move posts).
   - `create_post`, schedulingType automatic, mode customScheduled, dueAt `D T22:00:00+05:30`:
     - Instagram srj_edu_app 6b05ce018541f09ecb8d735d, metadata {instagram:{type:"post",shouldShareToFeed:true}}
     - Facebook page 6b05ce598541f09ecb8d768f, metadata {facebook:{type:"post"}}
     - asset image url = raw URL, altText = short English description.
   - If the run is so late that 22:00 has passed (or is < 5 min away), use the next quarter hour that is at least 10 min ahead and report the changed time.
   - Verify both posts show status "scheduled" with the right dueAt.
9. **Tracker**: append one row to Google Sheet MASTER TRACKER (id 1CrtGdllAutSYPUEAPgZ4y2cRIY2iY4-PpipS4MOtWa8, range `MASTER TRACKER!A:O`): Date `DD Mon YYYY`, `SRJ Education`, `PSC News`, Topic (headline), `Instagram + Facebook`, `Written`, `Ready`, Schedule Date, Publish Status `Scheduled` only if verified (else `Not Scheduled`), Post Link blank, Notes (summary, official URL, caption, Buffer IDs, skipped channels), `SCHEDULED`/`READY` (or `READY`/`DRAFT` if not scheduled), `IG + FB 10:00 PM`, `psc-news/LOG.md (repo srj-edu-reels)`.
10. **LOG.md**: append the entry (date, tag, headline, official URL, why selected, Buffer IDs/status), commit + push.
11. **Final message** (short internal report, plain text): Date; News selected; Official source link; Why selected; Caption; Publishing status (Buffer verified / skipped channels / skipped day and why); Scheduled date and time. Attach nothing else.


## Instagram collaborator (Suraj, 2026-12-27) - MANDATORY
On the Instagram channel (srj_edu_app) post, set metadata.instagram.collaborators = ["srj_edu_app_current_affairs"] in create_post (automatic scheduling, not trial reels). Verified working. Facebook/YouTube: no change.
