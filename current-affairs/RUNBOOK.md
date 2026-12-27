# SRJ EDU APP – Daily Current Affairs runbook (one 10-question carousel per day)

Rules from Suraj: Buffer only accepts a post about 1 hour before its publish time (2026-12-15). ONE current affairs post per day at 12:30 PM IST on Instagram + Facebook (2026-12-16). From 2026-12-21 the post is a "Daily Current Affairs" CAROUSEL like the reference he showed (trueturnpsc style): a cover slide, then 5 slides with 2 question-and-answer cards each = 10 verified current affairs Q&A, answers shown (not a poll). Suraj: "Ithpole aan vendath".

Two runs per day:
- RUN 1 BUILD (about 9:15 AM IST): research, write, render, push, write `current-affairs/queue/<D>.json`. NO Buffer post.
- RUN 2 POST (about 11:35 AM IST): create the Buffer carousel for 12:30 PM from the queue file.
D = today's date in IST (`TZ=Asia/Kolkata date +%F`).

## RUN 1: BUILD
1. Read `current-affairs/LOG.md`: never repeat a question or topic from earlier days.
2. Research with WebSearch/fetch: 10 current affairs items from the last 24-72 hours (older only if there are not enough), relevant for Kerala PSC LDC/LGS/Degree level. Mix: 2-3 Kerala, 2-3 India national, 1-2 awards/sports, 1 science/defence, 1 economy/banking, 1 international. Every fact needs two independent sources (PIB, The Hindu, official sites, Newsonair...). Never invent; drop anything you cannot verify. Note the main source per item.
3. Write each item as a short Malayalam question (one or two lines, English names kept as is), a short answer (name, number or place; add English in brackets where helpful), and a 1-2 short line Malayalam explanation (max about 90 characters per line; 2 lines). Pick one fitting emoji `ico` per item and 3 emojis for the cover (`cover`).
4. Write `data.json` (format in `tools/render_ca10.js` header, `file` = `<D>-ca10`, `day`, `month` in Malayalam e.g. ഡിസംബർ, `mon` e.g. DEC) and run `NODE_PATH=/opt/node22/lib/node_modules node current-affairs/tools/render_ca10.js data.json current-affairs/cards` (needs playwright; fonts are in tools/fonts; Noto Color Emoji must be installed). It makes `<D>-ca10-0.png` (cover) and `-1` to `-5` (2 questions each). LOOK at all 6 PNGs: Malayalam must render fully, no text clipped or overflowing a card (shorten text if it does), nothing overwritten from earlier days.
5. Write `current-affairs/queue/<D>.json`: `{"date":D,"files":["<D>-ca10-0.png",...,"<D>-ca10-5.png"],"caption":"..."}`. Caption (Malayalam, no markdown asterisks): `📚 ഡെയ്‌ലി കറന്റ് അഫയേഴ്സ് | <date in Malayalam>` + one line "ഇന്നത്തെ 10 പ്രധാന ചോദ്യോത്തരങ്ങൾ — സ്വൈപ്പ് ചെയ്ത് പഠിക്കൂ 👉" + 3 headline bullets from today's items + "സേവ് ചെയ്യൂ, ഷെയർ ചെയ്യൂ, SRJ EDU APP ഫോളോ ചെയ്യൂ ✅" + hashtags #SRJEDUAPP #KeralaPSC #CurrentAffairs #DailyCurrentAffairs #LDC #LGS #DegreeLevel #PSCMalayalam #GKMalayalam.
6. Append to `current-affairs/LOG.md` a block `## <D> (carousel, 12:30 PM)` listing the 10 questions, answers and sources. Commit and push PNGs + queue + LOG to `main` of srjs97/srj-edu-reels (fetch and rebase first if refused). Confirm the 6 raw URLs return 200 (`https://raw.githubusercontent.com/srjs97/srj-edu-reels/main/current-affairs/cards/<file>`).
7. Report in a few lines: the 10 questions and answers with sources. If fewer than 10 items could be verified, use 8 or 9 (the last slide may hold one card) and say so; never pad with unverified items.

## RUN 2: POST (about 11:35 AM IST, slot 12:30 PM IST)
1. List scheduled Buffer posts on Instagram and Facebook (org "My organization", id 6b05ccaa5c3cdf93679ea380) containing "#DailyCurrentAffairs": if today 12:30 PM already has one on a channel, skip that channel; if both have it, stop. If it is already past 12:30 PM IST, stop and report. If `queue/<D>.json` is missing, report that the build did not run and stop. Never touch other posts or YouTube.
2. `upload_asset` (url = raw GitHub URL) for each of the 6 PNGs (in parallel), then `create_post` for each channel as a carousel: assets in order cover, 1..5, each `{image:{id,metadata:{altText}}}`; schedulingType automatic, mode customScheduled, dueAt today 12:30 +05:30.
   - Instagram channel srj_edu_app id 6b18be005ead0a865d6555d2 (confirm with list_channels), metadata.instagram {type: post, shouldShareToFeed: true}
   - Facebook page id 6b05ce598541f09ecb8d768f, metadata.facebook {type: post}
   - If Buffer refuses as too early, wait a few minutes and retry (still before the slot). Plan limit is 10 scheduled posts per channel: if full, skip and report.
3. Append the Buffer post ids to the day's block in LOG.md, commit and push. Report: post ids, status. Say "scheduled" only after Buffer confirms.

## Rules
- Never claim anything was published; Buffer posts are only scheduled.
- Never invent news. Answers must match the sources.
- The older single-question card renderer (`tools/render_cards.js`) is kept but no longer used.


## Instagram collaborator (Suraj, 2026-12-27) - MANDATORY
On the Instagram channel (srj_edu_app) post, set metadata.instagram.collaborators = ["srj_edu_app_current_affairs"] in create_post (automatic scheduling, not trial reels). Verified working. Facebook/YouTube: no change.
