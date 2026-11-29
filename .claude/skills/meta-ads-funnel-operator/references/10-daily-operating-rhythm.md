# Daily operating rhythm: runs, session start, nightly audit, reports, creative pickup, pitch night

> The schedule and the exact steps of every run, the report formats, how new videos are picked up from the team sheet, and the pitch-night routine.

**Read this when:** running a scheduled check, the nightly audit, the morning report, picking up new videos, or after a pitch.

Numbers are from one reference account (an Indian paid-workshop funnel, Oct–Nov 2026, ₹51–₹99 ticket, high-ticket program pitched at the end). Treat them as benchmarks to calibrate against, not as targets. Your owner's `RULEBOOK.md` overrides anything here.

## Contents

- 1. Operating routines
  - 1.1 The run schedule
  - 1.2 Session start protocol (every run)
  - 1.3 Nightly deep audit (00:00), step by step
  - 1.4 Checks inside every run
  - 1.5 Fatigue check (every run, report only)
  - 1.6 Exclusion uploads (nightly)
  - 1.7 Owner report formats
- 2. New-creative pickup from the team's sheet
  - 2.1 Column layout (generic version of the one used)
  - 2.2 What counts as launchable
  - 2.3 Detecting new rows when the team skips status
  - 2.4 Pick order and launch mechanics
  - 2.5 What never to touch
- 3. Pitch night and the day after (the most important run of the week)
- 4. Running the bundled scorecard

---

## 1. Operating routines

### 1.1 The run schedule

| Run | When (IST) | What it may do |
|---|---|---|
| Nightly deep audit | 00:00 | Full-day audit, exclusion and seed uploads, owner-approved cuts and raises, sheet pickup and **launches (start 00:00)** |
| Morning check | 09:00 | Confirm the overnight changes held; disapprovals and errors; yesterday plus today so far; sheet pickup; daily ask to the owner; video-quota count. **No raises** |
| Intraday checks | 13:41, 18:41 | Sync gateway and spend, ad-set mix, ad-level quality flags, new-sheet detection. **Never a budget change or ad-set pause** |
| Starved-ads check | 13:41 | Ads under 10% of their ad set's spend that show promise → propose a group test |
| Weekly re-fit | Thursday | Re-fit band buy rates, refresh the winners table, push to the repo |

- **Odd minutes (13:41, 18:41, 8:31 instead of 9:00) avoid scheduler congestion** at the top of the hour.
- **Scheduled tasks store their prompt as text.** Update the stored prompt in the same change whenever state changes: a new ad set, rows handled, a test started or stopped, an owner ban.
  - Stale prompts nearly relaunched handled rows.
  - One-shot reminders must re-arm themselves.
- **If your saved data or scripts are missing** (a new session or a cleared workspace), the run **reports only and makes no ad change** until the data is rebuilt.

### 1.2 Session start protocol (every run)
1. **Re-read the rules:** `RULEBOOK.md` (owner rules, newest first), the latest day log, and the last 48 hours of `changes-log.csv`.
2. **Check the connectors** (ads, payments, sheets) and the local store.
3. **Pull the live state:** every active campaign, ad set and ad with budget, configured and effective status, and today's spend. Compare it with the live structure recorded in the latest day log.
   - Drift means someone changed things by hand. Record it; don't undo it without asking.
4. **Health:**
   - disapproved, in review or with-issues ads, and `ads_get_errors`;
   - page restrictions;
   - audience status and size;
   - learning stage;
   - every live ad set has age_min ≥ 25 and its exclusions.
5. **Confirm last run's changes held** by reading them back.
6. **Act** inside the rules.
7. **Report, then update the day log, the change log and the scheduled prompts.**

### 1.3 Nightly deep audit (00:00), step by step
- **STEP 0 Verify only.**
  - Everything meant to be paused is still paused (flag any re-activation).
  - Age minimums, exclusions and budgets are as listed.
- **STEP 1 Pull day D (read-only).**
  - Gateway payments for D 00:00–23:59:59 IST, paged → sync script.
  - Meta ad-level for D, amount_spent > 0, limit 200 (name, adset_id, campaign_id, effective_status, amount_spent, impressions, link_click, pixel purchases, created_time), every account, plus D-1 / D-2 if missing.
  - The lead sheet: find D's rows by the timestamp column, then read only the allowed columns for those rows.
  - Pixel stats for D by event source; ad-set learning stage, budget, status and targeting; ad review status and errors.
  - The sales sheet (allowed columns only) → new non-refunded program buyers → hashed to every exclusion list and the value seed.
- **STEP 2 Reports and audiences.**
  - Band mix and costs (per ticket, per ₹10L+ ticket, per ₹50L–5 Cr ticket, est. per program sale) per ad set, ad, page and landing page, for D, 3 days and 7 days.
  - Business-type insights: ₹50L–5 Cr share by type, platform, GST given, bump taken and company-domain email.
  - The exclusion delta and seed delta → hashed → every list in every account. Mark a chunk "uploaded" only after **all** uploads succeed.
- **STEP 3 Implement.** Re-check every proposed action live first.
  - Budget cuts the owner approved (proposed as "Cut? (your call)").
  - Raises only for keep-test passers: +20% max, ≥ 72h since the last change, inside the envelope.
  - Pauses **only as proposals** ("Pause? (your call)"; owner: "a manual decision every time… Let's not put it into automation").
  - Launches from the sheet's output column.
  - Every write is read back and logged with its undo.
- **STEP 3b Sheet pickup and auto-mark** (§2 of this file).
- **STEP 3c Fatigue check** (§1.5).
- **STEP 4 Owner summary** (§1.7).

### 1.4 Checks inside every run
- **Duplicates scan (the strictest rule).**
  - Before **every** ad creation, list all ACTIVE ads in all accounts and compare video names, file stems and **lengths**. Re-uploads get new video IDs, so the ID alone misses copies.
  - If the video is live anywhere except retargeting, don't create the ad.
  - A move is a switch: the new copy starts and the old one stops at the same 00:00.
  - After every launch, re-scan and report **"Duplicates: 0"**, or fix it.
  - Owner: "Wherever you find yourself duplicating any videos, you have to be alert and cautious… our total performance has declined drastically."
- **Self-competition check.** Never two ad sets with the same audience for the same product. If a request would cause it, stop and remind the owner.
- **Launch guard before every launch, new ad, budget change, pause or move.**
  - Check the exact proposal against the rulebook. Act on PASS.
  - On WARN/BLOCK, show the owner the rule and the numbers and wait.
  - Owner: "wherever we are contradicting our rule, then we should be able to remind that."
- **Quality ceiling.** If u is above 30% for the day or the window, write a **QUALITY ALERT** naming the ads that brought the small buyers and the fix (a stop-list proposal or a creative replacement).
  - Owner: "If we are not controlling the audience quality, the pixel will spoil."
- **Program-buyer protection.** Show program buyers on every recommendation. Never propose closing anything with program buyers while it still brings tickets and its money received ≥ its spend; a dry or below-1× buyer ad is proposed with its buyers in bold.
  - Never pause what brings ₹50L+ buyers at or below the account's average cost per ₹50L+ ticket, whatever its under-₹10L share.
- **Stop list / starved ads.** List ads with ≥ ₹2,500 spend and zero tickets (a "stop?" proposal). Ads under ₹500 spend get another week.
- **Pixel counts:** Purchase / Qualified10L / QualifiedPurchase vs expected (`01-tracking-and-data-truth.md` §1.6).
- **Video pipeline:**
  - Count unlaunched output videos against the weekly quota (25 for the main product + 10 for the second here, delivered by Thursday).
  - Warn when fewer than 4 days of videos are left.
  - Ask for new videos 3–4 days ahead. Owner: "When you want new ads, you have to inform me 3-4 days before so that we can put them into editing."
- **Structure audit** (by hand, or with your own script). It flags more than 3 prospecting campaigns, more than 2 ad sets per campaign, ad-set budget under 5× cost per ticket (ideal 7×), fewer than 6 ads (ideal 10–20), a top ad over 70% (watch) or 85% (act) of spend, one video in two ad sets, videos outside 45–85 s, 7-day frequency above 3, missing exclusions, Advantage+ audience on, and u above 30%.

### 1.5 Fatigue check (every run, report only)
- **Pull ad-level data** for the last 7 complete days and the 7 before, for all accounts. Fields: name, adset_name, amount_spent, impressions, link_click, pixel purchases, frequency.
- **An ad with ≥ ₹1,500 spend in the last 7 days is flagged when any of these holds:**
  - **F1** 7-day frequency > 3.0;
  - **F2** CTR down ≥ 30% vs the previous 7 days (previous spend ≥ ₹1,500);
  - **F3** cost per pixel purchase ≥ 2× the previous 7 days, or 0 purchases on ≥ 2× the previous cost per purchase.
- **A hit goes in a FATIGUE ALERT block at the top of the owner message:** the ad, its ad set, why, and "shoot/brief a replacement for this angle". Also flag any ad set with 7-day frequency above 3.0.
- **Never pause on fatigue alone.** Owner: "Whenever ads are going into fatigue in any of the campaigns, always let me know."

### 1.6 Exclusion uploads (nightly)
- **New payers who match a rule since the last run** → normalise → hash → upload to every list in every account → log received and invalid.
- **When the MCP connector cannot add people to a customer list,** use a browser-extension prompt:
  - The list sits in a **private sheet the owner owns**, never in chat or the repo.
  - The agent works in a **new tab** (it once took over the owner's open Ads Manager tab), finds the list by name and ID, and uses **Add customers only**. Never Replace (it wipes the list) or Remove.
  - It pastes the rows if the file input can't be reached, maps phone → Phone (India) and email → Email, and confirms "N rows uploaded (100%)".
  - A last button reading "Import and create" is fine only inside the "Add customers to a list" wizard with no new-name field.
  - It publishes no drafts, accepts no new terms and types no passwords. Afterwards it deletes the downloaded CSV.

### 1.7 Owner report formats
**Night audit** (short, plain words, no personal data):
```
Night audit — <D>
[FATIGUE ALERT …]  [QUALITY ALERT …]   (top, only if triggered)
1) Composition first: % tables for D and 3 days by page/lane:
   <₹10L | ₹10–50L | ₹50L–5Cr | ₹5Cr+ | unclear>, then % ₹10L+, % ₹50L–5Cr, cost/ticket vs target,
   cost per ₹10L+ ticket, CPM, est. cost per program sale; u vs 30% ceiling.
2) Numbers: spend · tickets · CPL vs goal · qualified tickets + cost per qualified · ₹50L–5Cr tickets + cost
   · 3-day trend · business types · reconciliation (sheet vs gateway vs pixel) · payment failures · per ad set side by side
   (qualified-event ad sets also show event counts + cost per ₹50L+ ticket).
3) Decision: SCALE / HOLD / FIX.
4) Changes tonight: before → after, undo, exclusion + seed counts.
5) Sheet: new links (row, file, type), launched (ad set, ad), waiting + why (raw only / folder / duplicate / length),
   rows auto-marked (ours/team), unmatched ads.  Duplicates: 0.
6) Open items: qualified events vs qualifying buyers; custom conversion counts; proposals awaiting yes ("Pause? (your call)").
7) Plan for tomorrow.
If a step failed, say so; never guess numbers.
```
**Shorter runs** (morning, intraday) use the same order: today so far (info only), then 3-day and 7-day decisions with their rule and numbers, the ad sets not judged yet (< 48h), tracking, exclusions, the total budget against the envelope, and next steps.

**Rules for every report:**
- Lead with quality and put cost second.
- Use short pointers, not paragraphs.
- No personal data.
- Every number comes from this run.
- Say "no result yet" when expected results are below ~2 (spend ÷ account CPL).
- Label invented thresholds as **proposals**.
- The owner talks by voice, so repeat back the exact ad set name and ID before acting.

## 2. New-creative pickup from the team's sheet

### 2.1 Column layout (generic version of the one used)
- **Map your own sheet once in `RULEBOOK.md`:** which column holds the date, the finished-file link, status, length and segment tag, and which columns you may write. The letters below are the reference sheet's, kept as a worked example.
- **Team columns (never write):**
  - A Date, B Reel name, C Editor, D Category;
  - **E Raw files, F Raw folder link, G Output link**;
  - H Status;
  - L Project folder, M Editor notes, N Rating, O YouTube, P Changes;
  - R Thumbnail text, S Thumbnail link.
- **A restricted column:** never read or write it, and read ranges that skip it.
- **Agent columns:**
  - I/J "Launched <d Mon HH:MM> IST · <ad set> · b<n> · ad <id>" (one column per account; append, never overwrite);
  - Q Meta posted (Yes/No); T Done;
  - **U serial no.**; V batch; W bucket (Proof / Process / Pain);
  - X video ID; Y ad IDs (write IDs with a leading apostrophe so Sheets keeps the full number);
  - **Z result/decision**; AA the output Drive link.
- **A "Launched" tab** is a FILTER of rows with H = Launched.

### 2.2 What counts as launchable
- **Rule zero:** launch **only from the Output link column (G)**. Owner: "Do not launch the raw ads. That's not good at all, in any case… Only launch the output file name link."
  - A G cell may be a Drive chip, a hyperlink or a plain file name. For a plain name, find the Drive file with **exactly** that name.
  - A G folder = the output folder. Every edited video inside it is a candidate.
  - Never open E/F folders for launch, even if a file looks edited.
- **Follow the sheet only.** Never pull creatives from Drive folders the sheet doesn't link. Organic reels in the same Drive are not ads.
- **Classify each G file** (metadata: name, mimeType, size, duration):
  - It must be a video (mp4/mov/webm).
  - It must not be a camera original: names like IMG_####, DSC, MVI_, C####, VID_<date>, PXL_, or anything with "raw". Otherwise Z = "Output link holds a raw/camera file, not an edit".
  - Skip draft/wip names, files under 6 s, files over 10 min, and landscape or square files without a vertical (9:16) version.
- **Length rule:** ideal 45–70 s, hard maximum 85 s.
  - Write the length in Z.
  - Flag anything over 85 s and ask for a ≤ 70 s cut; launch it only if the owner sent it directly.
  - Flag anything under 45 s. 15-second teasers and hooks without a CTA need a full cut.
  - Long testimonials (4–5 min) were tolerated as an exception, but the general data favours 45–85 s.
- **Duplicates:** the same Drive file ID as another row's AA, or the same title, stem or length already uploaded to Meta → Z = "Same file as row <n>". Never launch twice.
  - Re-edits that share a length with a live winner were treated as the same video and not launched.
- **Other business lines in the same sheet** (a different audience callout, e.g. "ATTENTION <OTHER AUDIENCE>"): never launch them. Name the giveaway in your rules file.
- **Never relaunch** creatives on the never-list (e.g. one that ran 71% under ₹10L, or a clip that ran 79% under ₹10L).
- **Before launch, check what the creative actually is.** Arrival time and folder name are not proof.
  - A batch was once launched as "the banner versions" because of when it arrived. It was a different set of videos.
  - If you cannot watch the video, say so, write copy conservatively and check the ad preview afterwards.

### 2.3 Detecting new rows when the team skips status
- **The team often pastes only a link and leaves status blank.** Owner: "Team will not follow the guidelines, they will just post the output link… you have to identify when the new ads have come."
- **Two conditional-format rules turn rows yellow** (same colour as the team's other tracker). Never delete them, and extend their ranges as the sheet grows.
  1. `=AND($U2="", OR($E2<>"", $F2<>"", $G2<>""))` → a link was pasted and the agent hasn't picked it up.
  2. `=AND($A2<>"", IFERROR(INT($A2), IFERROR(DATEVALUE($A2),0))=TODAY())` → the row is dated today.
- **Every run, read the allowed ranges and grid-read link cells** (chip runs and hyperlinks; a smart chip shows only a file name).
  - **New row** = U blank and anything in E, F or G.
  - G filled → candidate. Only E/F filled → Z = "Raw only. Post the edited file in Output link (G) to launch." Re-check it every run.
  - On an old row, G now holding a different file than AA = a new version. Replace AA if it isn't launched yet; treat it as "v2" if it is.
- **Status (H) is not a gate.** Skip only "Don't use" and rows already marked Launched/Paused. "Need changes" with an unchanged file waits one run.
- **Stamp new rows:**
  - A = today if blank;
  - next U (U = sheet row − 1, skipping blank rows);
  - Q = "No";
  - D/W from the name (review/testimonial → Proof; system demo → Process; else Pain);
  - AA = the G link;
  - Z = "Edited, not yet launched."

### 2.4 Pick order and launch mechanics
- **Pick order:**
  1. Rows the team marked "Ready to launch";
  2. queued batches;
  3. any edited output not yet launched — Proof first, then Process, then Pain, newest first.
- **Where new videos go:**
  - All new videos go into the **weekly "new videos" pool** (one batch ad set, ≤ 10–12 videos, judged after 5–7 days). Never one ad set per video, never into a performing or just-out-of-learning ad set, and never a new campaign per batch.
  - Winners graduate as a switch into a NEW winners ad set at the next 00:00, never into a running ad set.
- **Ad build** (API steps in `12-meta-ads-mcp-mechanics.md` §4):
  - Copy comes from the person's own words in the video.
  - Name the brand, use a positive callout ("for ₹50 lakh+/month business owners…") and a positive closer naming the target segments. **Never** an excluding line ("…less turnover? Not for you").
  - **No dates, day names or clock times in new ad copy.** Owner: "Only write the general thing, which can be universal and evergreen."
  - UTMs and code map, the `utm_placement` tag, age_min ≥ 25, exclusions attached, approved landing pages only.
  - start_time = the next 00:00 account time.
- **Write back after launch:**
  - H = "Launched"; V = batch; I/J launch line; Q/T = "Yes"; X/Y;
  - Z = "Live in <ad set> (<utm_content>). First read after 3 days; verdict after 7 days.";
  - at the read, Z = "KEEP: ₹x/ticket 3d, n qualified, u% under ₹10L" or the stop line.
- **Auto-mark team launches as well.**
  - Pull ads created in the last 48h (any creator) and match them to rows by video ID, else by the file stem in the ad or video title. Append "· team".
  - List unmatched ads so the owner can ask the team to add rows.
  - When every ad ID in Y is paused: H = "Paused", Z = "PAUSED <date>: <reason>".

### 2.5 What never to touch
- **Never delete rows or cells, and never write team columns.** The sheet tool also refuses row deletes and some writes.
- **Blank rows between date groups are intentional.** Keep them, skip them when numbering, and leave one blank row before any new date group you add.
- **Back up the tab before any bulk change** ("<tab> backup <date> (before …)").
- **Read the target row back before every write.** Row numbers shift when the team reorders or removes rows, and a tab rename breaks `'Tab'!A1` ranges. Match by file ID or name, not a remembered row number.
- **If a permission check blocks some writes after a launch,** treat those rows as LAUNCHED anyway (never relaunch). Retry the missing cells once at the next run; if blocked again, tell the owner.

## 3. Pitch night and the day after (the most important run of the week)

1. **Collect every payment from every route** into one paid-members list (gateway, second platform, transfers).
2. **Exclusions:** confirm every new buyer is in the buyer exclusion audiences. The automation does most of it; a sweep
   of the paid-members list catches the rest. Report "posted n / n".
3. **Trace each buyer to the ad of their first ticket** (utm_content; match phone/email locally; never print them).
4. **Update the winner sheet:** per video, across all ad sets and all time: buyers, money received (full fee and
   upsells, not just the token), spend and ROI.
5. **Judge lanes on pitch buyers (B-PITCH):** ad sets with buyers may be raised (within the gates) and are never cut.
   Remember the lag: tickets bought in the last few days rarely buy at this pitch, so a new batch with 0 buyers is not
   judged yet.
6. **Recompute buying rate by band**, and update `RULEBOOK.md` if the rates moved.
7. **Ask the team for testimonials** from new buyers (with written consent). Pitch days create next week's best ads.
8. **Report:** buyers, band mix, top ads, money in, spend per buyer and the proposals that follow.

## 4. Running the bundled scorecard

`scripts/scorecard.py` turns three exports into the nightly WINNER / WATCH / STOP? / SWITCH OFF? table and the
quality alert.

1. **tickets.csv:** one row per paid ticket from the lead sheet, with columns `timestamp, ad_set, ad, qualifier`.
   Use utm_term as the ad set and utm_content as the ad. The qualifier is the raw answer; the script parses ₹ text
   into bands.
2. **spend.csv:** one row per day, ad set and ad from Meta (`date, ad_set, ad, spend`). Name the ad set and ad exactly
   as in the UTMs.
3. **buyers.csv (optional):** `ad, buyers, revenue`, lifetime per ad from the winner sheet.
4. Run `python3 scripts/scorecard.py --tickets tickets.csv --spend spend.csv --buyers buyers.csv --end YYYY-MM-DD`.
   Add `--bands`, `--ceiling`, `--stop-cpl`, `--win-cpl`, `--lane-cpl`, `--min-spend` and `--program-value` from your
   `RULEBOOK.md`.
5. Paste the output into the report. Every STOP? or SWITCH OFF? line is a proposal for the owner, never an action.
