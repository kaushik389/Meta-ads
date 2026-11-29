# Account structure (Andromeda era) and the testing system

> How many campaigns and ad sets, how many creatives, budgets per ad set, naming/UTMs, timing, targeting history, and how new videos are tested and graduated.

**Read this when:** planning or auditing structure, adding new videos, deciding between a new ad set and an existing one, or running the starved-ads check.

Numbers are from one reference account (an Indian paid-workshop funnel, Oct–Nov 2026, ₹51–₹99 ticket, high-ticket program pitched at the end). Treat them as benchmarks to calibrate against, not as targets. Your owner's `RULEBOOK.md` overrides anything here.

## Contents

- 1. Campaign and ad-set structure principles (Andromeda era)
  - 1.1 Why structure matters now: the mechanics behind the rules
  - 1.2 Few campaigns: one per product or offer
  - 1.3 Ad sets by audience or lane, never by video type
  - 1.4 Many genuinely different creatives per ad set
  - 1.5 Budget per ad set: at least 7 × cost per result
  - 1.6 CBO vs ABO
  - 1.7 When to create a new ad set and when to add ads (latest rule and what it replaced)
  - 1.8 One video, one place: zero duplicates (the strictest rule)
  - 1.9 Naming and UTM pattern (makes per-ad attribution possible)
  - 1.10 Launch timing
  - 1.11 Targeting: how it evolved, and the latest version
  - 1.12 Exclusions
  - 1.13 Retargeting
  - 1.14 Structure audit checklist (run daily and before every launch)
- 2. Testing system
  - 2.1 What failed first: one video per ad set
  - 2.2 The current test pool
  - 2.3 Graduation gate
  - 2.4 Pre-launch checklist for every new ad
  - 2.5 How to judge a creative (in this order)
  - 2.6 Starved-ads check (daily SOP, early afternoon run)
  - 2.7 Creative supply quotas
- 3. Audience tests

---

## 1. Campaign and ad-set structure principles (Andromeda era)

### 1.1 Why structure matters now: the mechanics behind the rules
- **Andromeda is the retrieval stage, not the auction.** It cuts tens of millions of candidate ads down to a few thousand for each person. Larger ranking models (Lattice, GEM) then decide which ads are shown. *(Meta engineering blog, Dec 2024)*
- **The creative is now the main targeting input.** Meta: "the focus has shifted from niche targeting to creative diversification as the best lever to find the most relevant audiences."
  - Targeting fields only set the boundary of who is eligible.
  - Inside that boundary, the content of each ad decides who it reaches.
- **Ads that look or feel alike count as one creative** (Meta, Dec 2025).
  - A new hook on the same footage, the same founder in the same setting, or a subtitle or colour change is an *iteration*, not new diversity.
  - Practitioner claims (an "Entity ID", a "60% similarity" merge, a need for at least 6 Entity IDs) are **not confirmed by Meta**. Use them as rules of thumb only.
- **Meta's fatigue system counts every exposure of a video from your Page across all campaigns.** Copying a video into more campaigns does not give it a fresh audience.
- **What restarts learning** (a "significant edit"):
  - *Always:* any targeting change, any creative change, a change of optimisation event, **adding a new ad**, removing ads, a pause of 7 days or more, a change of bid strategy.
  - *Depends on size:* budget amount, bid or cost goal, spend limit. Meta's example: $100 → $101 is fine; $100 → $1,000 "may" reset.
  - *Never:* campaign budget (CBO) moving money between ad sets, or adding a new ad set to a CBO campaign. Changing the CBO budget itself can push all its ad sets back into learning.
- **Learning-limited:** an ad set that is unlikely to get about **50 optimisation events in the 7 days after its last significant edit**. Meta's fixes are to combine ad sets, widen the audience, raise the budget, or pick a more frequent event.

### 1.2 Few campaigns: one per product or offer
- **Rule:** the main product runs as **3 campaigns and about 5 ad sets, no more**:
  1. A **proven-winners campaign** (CBO), with ad sets split by audience or lane only.
  2. **One test pool** for all new videos ("weekly new videos" / "TEST-n" batches).
  3. **One retargeting campaign.**
- Each separate product or funnel keeps its own campaign: the 3-hour workshop, VSL call booking, lead forms.
- Temporary tests are allowed only with an end date. After judging they are merged into the main structure or closed.
- Owner (3 Nov): **"Do not split into lots of campaigns."**
- **Why:** many small campaigns split learning and bid against each other in the same auction. Meta's own top fix in Opportunity Score is "audience fragmentation" (+35 points).
- **Evidence:**
  - Until 3 Nov, the same videos ran in about 20 small campaigns to the same owner audience, and CPL rose to **₹1,500–2,300**.
  - On 4 Nov, 27 duplicate copies were paused and 13 small campaigns were merged. The first morning after, the proven campaign sold 3 tickets at **₹592** each, and the whole account sold 7 at **about ₹700**.
  - An agency anecdote (Smart Marketer): going from 8 campaigns to 2 gave CPM −20% and CPA −35% "within days".
- **Stop and quote the rule** if anyone asks for a new campaign per video, per batch or per video type.

### 1.3 Ad sets by audience or lane, never by video type
- **Rule:** open a separate ad set **only** for a genuine difference in:
  - audience;
  - optimisation event (Purchase vs a custom "qualified" event vs highest value); or
  - budget allocation.
- Never split ad sets by creative type (UGC / founder / demo / testimonial). All types compete in the same pool.
- **History of the lanes:**
  - **Interest lanes** (1 Nov): owner job titles, manufacturing, distribution & trading, construction/EPC. Each new ad set used ONE lane, and a winner was copied only into a lane it was not already in.
  - **Event lanes replaced them on 6 Nov**, when targeting went open (§1.11). Lanes became Purchase / Qualified10L / QualifiedPurchase / highest value.
- **Proposal turned down:** on 4 Nov the owner proposed a separate UGC campaign. The recommendation was against it, because it would split the same audience.

### 1.4 Many genuinely different creatives per ad set
- **How many:**
  - Proven/scale ad set: **8–12 distinct concepts** (6–15 ads).
  - Test batch: **4–6 concepts**, up to 10–12 videos.
  - Flag any ad set that has only 1 ad.
  - The proven campaign started with **15 proven videos of mixed types**, against a target of about 20.
- **What counts as diverse:** change **at least two** of these:
  - angle or promise;
  - persona;
  - speaker;
  - setting;
  - format (founder to camera, UGC testimonial, podcast clip, screen demo, static);
  - story structure (problem → solution, contrarian, case study, day-in-the-life, objection-busting).
- **Spend concentration:**
  - Watch when the top ad takes more than 70% of the ad set's 7-day spend.
  - Act (add new concepts) above 85%.
  - Account practice: when one video carried most of an ad set's spend, the ad set needed new videos (added as a new batch, never into the running ad set). On 26 Oct one video carried about 90% of two ad sets, and another about 70% of a third.
- **Why:** retrieval needs choices inside the ad set. A single-video ad set gives it none, and multiplies the number of learning phases.
- Meta removed its old advice of "no more than six ads" in early 2025. Distinct concepts matter more than ad count.
- Page limit: 250 live ads for Pages spending under $100k a month.

### 1.5 Budget per ad set: at least 7 × cost per result
- **Rule:** daily budget per ad set ≥ (50 ÷ 7) × cost per result ≈ **7.1 × CPL**.

| Optimisation event | Cost per event (actual / goal) | Minimum per ad set per day |
|---|---|---|
| Purchase (ticket) | ₹1,300 / ₹1,000 | **₹9,300 / ₹7,100** |
| QualifiedPurchase (₹50L+, about 30% of tickets) | about ₹4,300 / ₹3,300 | **about ₹31,000 / ₹24,000** |

- **What this means:**
  - Live ad sets ≤ daily budget ÷ (7.1 × CPA).
  - At ₹45–50k a day, the account could support only **4–6 Purchase ad sets** that can exit learning, and only **one** QualifiedPurchase ad set.
  - That is why value optimisation is the better route to quality at small budgets (`04-optimisation-signals-and-value.md` §8).
- **Evidence:**
  - About 25 ad sets at ₹1,000–3,000 a day meant nearly all of them were learning-limited.
  - Small copies of winners at ₹1–3k failed. One scale copy spent ₹23,146 for 13 tickets (₹1,780), and its last 3 days were ₹7,019 for 0 tickets. One lane copy spent ₹2,363 for 0 tickets.
  - Lesson: **"Small budgets don't learn. Fewer, bigger pools work better."**
- **Exception:** an ad set optimised on a rare event (QualifiedPurchase) will rarely reach 50 events in 7 days. Judge it on 7 days of sheet data, not on whether it exits learning.

### 1.6 CBO vs ABO
- **CBO (Advantage+ campaign budget)** is for the scale campaign:
  - It fits when you value all ad sets the same and measure at campaign level.
  - It is "best suited for at least 2 ad sets". Flag 1 ad set (CBO is pointless) or more than 6.
  - Use as few spend limits as possible inside it. Ad-set budget sharing can move up to 20% between ad sets.
- **CBO starves new ads. Never use it to test new videos next to proven ones.**
  - A new-video batch placed as an ad set inside the proven CBO got **₹380/day**, so the new videos never got a fair test.
  - A starved video that got ₹992 in its ad set later brought 9 of 16 second-product buyers at about ₹470 each when tested on its own.
- **ABO (ad-set budgets)** is for tests that need an even split:
  - landing-page tests: 9 ad sets × ₹1k, one per page;
  - VSL page tests: 3 × ₹1k;
  - Meta's A/B test tool (used for 3 VSL pages, with no audience overlap, for 7 days, and no edits during the test).
- Use ad-set budgets when ad-set values differ a lot, audience sizes differ a lot, or goals and bid strategies are mixed.

### 1.7 When to create a new ad set and when to add ads (latest rule and what it replaced)
- **Latest rule (10 Nov):**
  - **Never add ads to a running ad set or campaign that is performing, in learning, or just out of learning.** Adding an ad is a significant edit.
  - New videos always go into a **NEW test batch** (one ad set, the "TEST-1, TEST-2, TEST-3" pattern).
  - No edits at all to a running ad set (budget, targeting, adding or removing ads, event) until it has about 50 purchase events or 7 days, whichever comes first.
- **It replaced, in order:**
  - 23 Oct: "add new ads to the main ad set in weekly batches".
  - 26 Oct: "feed new videos into the existing winning ad sets".
  - 3 Nov: "graduate winners into the main ad sets once a week".
  - The scaling playbook's "new batch = new ad set inside the same CBO campaign".
- **Graduation is a switch.** A winner *moves* into a NEW winners-only ad set started at 00:00 (never added to a running one, G3): the new copy starts and the test copy stops at the same moment. Reuse the original post so its engagement carries over.
  - If the winners ad set is still learning, new winners queue for its next window.
- **Horizontal vs vertical scaling:**
  - Horizontal = a new ad set with *new* concepts.
  - Never copy the same ad set with the same ads. The copies bid against each other, and Meta counts them as the same creatives for fatigue.

### 1.8 One video, one place: zero duplicates (the strictest rule)
- **Rule:** a video lives in ONE place at a time. No copy into another campaign, ad set, lane, test group, "starved" group or "winners copy", ever.
  - The only standing exception is the single retargeting campaign (warm audience).
  - A move = new ad on and old ad off at the same 00:00.
- **Procedure, before EVERY ad creation:**
  1. List all ACTIVE ads in the account.
  2. Check the video by **name/file and length**. Meta gives re-uploaded videos new IDs, so never compare upload IDs only.
  3. If the video is live anywhere except retargeting, do not create the ad. Stop and remind the owner, naming the live ad it would compete with.
  4. After launch, re-scan and report **"Duplicates: 0"**.
  5. Run a nightly duplicate scan of all active ads.
- **Also never:** two live ad sets with the same audience for the same product.
  - Different products are not in competition unless they use the same video on the same audience.
- Owner (4 Nov): **"We posted 27 duplicate copies… our total performance has declined drastically… We should not be competing."**
- Owner (3 Nov): **"Competition within the same ad account is not good."**
- Every report that finds two live ads with the same video flags it under "SELF-COMPETITION".

### 1.9 Naming and UTM pattern (makes per-ad attribution possible)
- **Campaign:** `<BRAND> | <ROLE> | <detail>`, e.g. "… | ANDROMEDA MAIN", "… | WEEKLY NEW VIDEOS", "… | PRICE-249 TEST".
- **Ad set:** a short role code:
  - proven pool: MAIN-A;
  - test batch: TEST-1;
  - weekly pool: WNV-W45 (ISO week);
  - starved group: ST1;
  - value lane: VAL-1;
  - QualifiedPurchase test: TEST-1-QP;
  - retargeting: RT1;
  - founder: FD1;
  - UGC: UA2.
- **Ad:** `<ADSET CODE> | <video code>`.
- **UTMs:**
  - `utm_campaign = <BRAND>_<ROLE>_<price>` (e.g. `_MAIN_99`);
  - `utm_term = <adset code>` (e.g. `main_h2`);
  - `utm_content = <ADSET>_<video code>`.
  - Tickets are counted per ad set by utm_term and per ad by utm_content, from your own lead sheet.
- Every UGC campaign, ad set and ad name contains "UGC" and uses a UGC utm_campaign, so a daily UGC report can run.
- **Creatives are immutable.** Renaming an ad set does not change the UTMs already baked into its ads.
  - Example: an ad set renamed from UGC to founder kept a UGC utm_term.
  - Keep a mapping, and never count those tickets in UGC reports.
- Name second-product ads with the product name (e.g. "3-Hour"), so automated rules can find them.

### 1.10 Launch timing
- **Rule:** every new ad set gets `start_time` = the next **00:00 local time**. It cannot be edited after creation, so set it when you create the ad set.
  - Daytime runs only prepare and stage.
  - Launch immediately only when the owner says "launch now".
- Owner (21 Oct): **"At midday, do not launch at all. You just schedule them for tonight, for midnight."**
- **Why:** each test gets full-day pacing and clean day-level numbers.
- Also, a published ad set's conversion event cannot be edited. To change the event or the start, create a new ad set and switch at 00:00.

### 1.11 Targeting: how it evolved, and the latest version
- **July:** broad Advantage+ beat an interest stack (₹523 vs ₹1,097 per purchase) and a lookalike (₹1,810).
  - But broad delivery optimised on the raw ticket purchase brought **55–60% under-₹10L** buyers. Meta optimises for the cheapest ticket, and small owners are both the biggest group and the cheapest to convert.
- **19 Oct – 5 Nov:** the "owner audience":
  - Owner/CEO/Co-founder titles OR Meta's "small business owners" behaviour;
  - AND industry interests;
  - age 30–60 hard, Advantage+ audience off.
- **Latest (6 Nov):** open targeting.
  - India, age 30–65 hard, no titles, no interests, no "must also match".
  - Broad placements (Feed, Stories, Reels, Explore, WhatsApp Status) with junk placements off (in-stream, Audience Network, Threads, Marketplace, Search, Reels overlay took 16% of spend with 0 tickets on 7 Nov); never the old 3-placement set. Exclusions kept.
  - Quality is controlled by the optimisation event or value, by creative, and by exclusions.
  - **Evidence:** narrow AND-targeting **tripled CPM, from ₹400 to ₹1,087.** It must never come back without the owner's OK and a written CPM warning.
- **Warning rule:** any change that narrows the audience or the optimisation signal must come with a one-line written warning on CPM, delivery and learning *before* it is made.
  - An ad judged on a narrow audience has not really been judged.
  - A CPM jump after a targeting change is caused by the audience, not by fatigue.
- **Region split:** an experiment only, at most one new-video batch at a time, with a budget ≥ 7 × cost per ticket, only into states with proven sales.
  - Meta does not report purchases by state, so state sales must come from your own sheet.
- **Placements:** Advantage+ placements gave 11.7% lower CPA in Meta's 147k-campaign test. The one exception that held up in the reference data: junk placements with 0 tickets (listed above) are switched off in every new ad set (`03-targeting-placements-exclusions.md` §5).
  - Never switch off a placement because its cost per result looks high. Meta shows the overall cost per result can rise when you do.
  - Block Audience Network at account level only if lead quality there proves poor.
- **Age floor:** never target under 25 or outside India.

### 1.12 Exclusions
- **Exclude:**
  - high-ticket (program/token) buyers;
  - payers from an unrelated sister business (here, a photography funnel) and its website visitors;
  - clearly irrelevant professions.
- **Never exclude ticket buyers.** Owner: **"Those are registrations."**
- **Never edit ad-set targeting to add exclusions.** Add people to one backend customer list that is already attached to every ad set.
  - Evidence: a planned "add the list to every ad set" edit would have reset learning on 6 ad sets. It was cancelled, and 106 buyers were uploaded to the existing list instead.
- Exceptions by value are allowed: if the owner wants the high-value members of an excluded group, keep them out of the exclusion list.

### 1.13 Retargeting
- One retargeting campaign for page and payment visitors, on a small budget (₹1.5k).
- It is the only place a proven video may repeat.
- Reference: 3 tickets at ₹434 on one day.

### 1.14 Structure audit checklist (run daily and before every launch)

| # | Check | Flag if… |
|---|---|---|
| 1 | Live ad sets | more than 8 (target 4–6) at ₹45–50k/day; generally more than budget ÷ (7.1 × CPA) |
| 2 | Budget per Purchase ad set | under 7 × trailing-7-day CPL |
| 3 | Learning-limited share | more than 25% of spend in ad sets whose learning status is FAIL |
| 4 | Ad sets per CBO | 1 or more than 6 (target 2–4) |
| 5 | CBO on the scale campaign | budget not at campaign level |
| 6 | Ads per ad set | scale outside 6–15; test batch outside 2–12 (under 4 = WARN, not a block); any scale ad set with 1 ad |
| 7 | Creative diversity | under 6 distinct videos and under 5 concept tags per scale ad set |
| 8 | Spend concentration | top ad above 70% (watch) or 85% (act) of 7-day spend |
| 9 | Frequency | 7-day frequency above 3.0, or "Creative fatigue" status |
| 10 | Significant edits | more than 1 per ad set per 7 days; ads added to a scale ad set under 7 days old |
| 11 | Budget step | more than +20%, or less than 72 h since the last change |
| 12 | Duplicates | same targeting + same videos live twice; same video in two places |
| 13 | Test share | test pool outside 10–20% of spend |
| 14 | Value readiness | under 100 valued purchases with at least 5 distinct values in 14 days |
| 15 | Signal quality | Purchase EMQ under 6/10; CAPI coverage under 75% |
| 16 | Exclusions | any live ad set missing the buyer or irrelevant-payer lists |
| 17 | Quality outcome | under-₹10L above 30%, or ₹50L–5 Cr under 30% (3-day, at least 5 tickets) |
| 18 | Opportunity Score | report only, never act on it ("you should not turn off campaigns with a low opportunity score") |

The auditor only audits and recommends. Changes are made under the owner's rules, logged with an undo step.

## 2. Testing system

### 2.1 What failed first: one video per ad set
- **22 Oct:** every new video got its own ad set at ₹1,000/day on the winning audience, judged at 48 h. Owner: "test creatives, never audiences… we need to find all the winning ads fast."
- **Why it failed:** each ad set was learning-limited (₹1,000 is about 1 ticket a day), and 48 h of data on 1–2 tickets is noise.
- It was replaced on 23 Oct by batch testing.

### 2.2 The current test pool
1. **The test pool only tests.** Once a video passes the gate, it **graduates by switch** at the next 00:00, so new tests never squeeze it. This answers the owner's worry that new videos would steal budget from a working one.
2. **New videos enter as a NEW test batch** (one ad set, the next TEST-n), never into a running ad set.
   - One batch a week, Thursday night 00:00: the videos delivered that week, **at most 10–12 per batch**.
3. **Budget:** about **₹1,000–1,500 per live test video per day**.
   - The SOP version: ₹6–8k per batch of 4–6 concepts, about 35–40 purchases a week across the batch.
   - The test share is **10–20% of account spend**. Meta's pre-Andromeda advice was 20–30% of budget on new ads.
4. **Judge after 5–7 days** (§2.5).
5. **Clean-out before each batch:** videos with **≥ ₹2,500 spend and 0 sheet tickets** are proposed for removal (owner's call). The pool stays at about 10–15 live videos.
   - Never re-test an ad that already had ₹2,500 with 0 tickets.
6. **Second chance:** a video that got under ₹500 in its week (Meta skipped it) gets one more week in the next batch.
7. **All creative types test together:** UGC, founder, live-system demo and testimonial. The sheet decides.
8. **All unlaunched videos launch together at 00:00** as one new batch, never trickled in one by one.

### 2.3 Graduation gate
- **Gate:** **≥ 3 sheet tickets, ≤ ₹1,000 per ticket, ≥ 70% ₹10L+.**
- **Earlier:** a once-a-week batch edit adding graduates to all proven ad sets (3 Nov).
- **Later:** winners MOVE (switch) into a **winners-only scale ad set** with a bigger budget (about ₹10k), built as a NEW ad set at 00:00 each time, never by adding ads to a running one.
  - If that ad set is still in learning, winners queue for its next window.
- **Older form (27 Oct; replaced by the single test rule in `06-decision-rules.md` §2.10):** a video with 3+ tickets at ≤ ₹1,000 and ≥ 70% ₹10L+ is promoted. A video with ₹2,500 spent and 0 tickets, or mostly under-₹10L buyers, is proposed for a pause after 48 h.

### 2.4 Pre-launch checklist for every new ad
1. Take the video from the editor's **final output column** only, never from raw files. Owner: "Do not launch the raw ads… in any case."
2. **Duplicate scan** (§1.8).
3. **Length ≤ 85 s.** Flag anything longer, and launch it only if the owner sent that file himself, logged as an override.
4. **Copy:**
   - correct price and product name;
   - the turnover callout;
   - no dates, day names or times in copy, ever (dates live only on the landing page);
   - India only, age ≥ 25.
5. **Landing page:** only the approved primary page(s). Industry-specific pages only when the owner asks for that test.
6. **Thumbnail:** set it for video creatives.
7. **Start time:** the next 00:00.
8. **After launch:**
   - re-scan for duplicates and report "Duplicates: 0";
   - log the change with undo;
   - mark the source row as launched.
9. **Never edit copy on a live ad.** Fix out-of-date wording on the landing page instead.
   - Evidence: rewriting the copy on 24 live VSL ads sent all of them back into review.
   - Owner: **"If something is working, let's keep that working."**

### 2.5 How to judge a creative (in this order)
1. Cost per ₹50L–5 Cr ticket and the ₹50L+ share, with at least 5 tickets.
2. Cost per ticket, plus ₹10L+ count and cost per ₹10L+ ticket.
3. **Spend share inside its ad set.** A concept Meta starves below 5% in 7 days has failed retrieval. Note it and don't force it, but see the starved-ads check below.
4. Hook rate (3-second views ÷ impressions) and hold rate, to diagnose why.
5. Program buyers, once a pitch has happened.

### 2.6 Starved-ads check (daily SOP, early afternoon run)
- Owner (2 Nov): **"check… which ads have not been given money… If an ad has not been given money to spend because some powerful ad was placed, then you have to test those ads separately."**
- **Which ads:** in every active ad set with at least 3 live ads, over the last 7 complete days, an ad is **starved** when it got **under 10% of the ad set's spend and under ₹1,000**, yet shows promise:
  - any ticket or program buyer;
  - LPCR (landing-page conversion) or CTR above its ad set's average; or
  - buyers elsewhere.
- **Action:**
  - Collect the best 3–6 into a separate test group: one new ad set with a budget ≥ 7 × cost per ticket and Purchase optimisation (the reference account's ₹3k groups on a quality event were too small to judge).
  - Launch at the next 00:00.
  - Judge with the single test rule (`06-decision-rules.md` §2.10). Losers are paused in the test group only.
- **Report** the starved list (ad, ad set, 7-day share, signal) daily, even when no group is launched.
- **Conflict note:** after the zero-duplicates rule (3 Nov), a starved ad can be tested only as a **switch** (it leaves its old ad set), never as a copy.
- **Evidence:** the starved video got ₹992 in its ad set, yet brought 9 of 16 second-product buyers at about ₹470 when tested alone.

### 2.7 Creative supply quotas
- **Weekly quota:**
  - Main product: **25 videos/week**: 8 founder, 8 UGC, 6 live-system demo, 3 testimonials.
  - Second product: **10/week**: 5 founder, 3 UGC, 2 live-system.
  - All in the sheet **by Thursday**.
  - Later target: 20–25 a week into the test pool, with the owner aiming at about 30.
- **Lead time:** editing takes 3–4 days, so forecast and ask **3–4 days before** videos are needed.
  - Every morning, count unlaunched videos. When **under 4 days of stock is left** (under 20 at 35 a week), tell the owner that day.
  - Owner: **"intimate me 3 days before… I don't want to do the things at the last moment."**
- **Why:** budget can only grow as fast as new, *different* creatives arrive.
  - Each distinct video reaches a different pocket of people.
  - Raising budget on one tired video pushes Meta into colder, cheaper people.
- **Supply the winning angle.** When one live-system ("dashboard") video carried a third of all tickets, the brief was 5 new system-angle variants that week.
- **Fatigue (report only):**
  - Fatigued = ≥ ₹1,500 spend in 7 days AND one of: frequency above 3.0, CTR down ≥ 30%, or cost per purchase ≥ 2× (last 7 days vs the 7 before).
  - Put it at the top of the owner message with the angle to re-shoot. **Never pause on fatigue alone.**
  - Meta: keep the original ad running while adding a materially different one.
  - Meta's own statuses: "creative limited" = cost per result above past ads but under 2×; "creative fatigue" = 2× or more.
  - Retire by fatigue, not by age.

## 3. Audience tests

- Test creatives, not audiences. When an audience *is* tested, test one at a time, beside the working ad sets, at ≥ 7 × cost per ticket (the reference's ₹3k cells were too small to judge), with proven videos only. Fund it with a cut elsewhere.
- **Lookalikes all failed:**
  - plain value lookalike 1–3%: ₹12.2k, 18 tickets at ₹677, **65% under ₹10L**;
  - a July lookalike: ₹1,810 per ticket;
  - lookalike 1% of the ₹50L+ buyer seed AND owner titles: ₹6.0k, 2 tickets, 0 at ₹50L+.
  - Rule: **no lookalikes at all.** Cheap tickets from a lookalike are the wrong people.
- **Best interest lane (25 Oct – 3 Nov, sheet):** manufacturing, 27 tickets, 68% ₹10L+, 10 at ₹50L+.
  - The QualifiedPurchase lane: 58% ₹10L+.
  - General owner titles: 48%.
  - Founder-video lane: 20%.
- **Business types:** manufacturers 39% ₹50L–5 Cr; distributors/traders 18%; IT, education, food and services almost none.
