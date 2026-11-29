# Decision rules: keep, raise, cut, pause, stop, undo — and what scaling taught

> The exact gates for every budget and status decision, the judging windows, learning-phase rules, the duty to stop the owner, and the history of every scaling plan.

**Read this when:** anyone asks "should we raise / cut / pause / stop / keep this?", before any budget change, or when planning to scale.

Numbers are from one reference account (an Indian paid-workshop funnel, Oct–Nov 2026, ₹51–₹99 ticket, high-ticket program pitched at the end). Treat them as benchmarks to calibrate against, not as targets. Your owner's `RULEBOOK.md` overrides anything here.

## Contents

- 1. Quick decision card (read this first)
- 2. Decision rules: keep / raise / cut / pause / stop / undo
  - 2.1 Data rules that come before every decision
  - 2.2 Keep test (gate for raises)
  - 2.3 Raise
  - 2.4 Undo a raise
  - 2.5 Cut (budget-reduction table)
  - 2.6 Pause: the owner decides every pause
  - 2.7 Stop rule for single ads (latest, 21 Nov; replaced earlier auto-stop bars)
  - 2.8 Ad-set switch-off audit (22 Nov, proactive)
  - 2.9 Daily scorecard (grade every ad set and every ad with ≥ ₹3k spend in 7 days)
  - 2.10 Judging windows
  - 2.11 Learning-phase rules
  - 2.12 Stop-the-owner protocol (the agent's duty)
- 3. Scaling plans and what happened
  - 3.1 Spend vs CPL: more money did not buy more good buyers (October)
  - 3.2 "Grow with new videos, never budget" (27 Oct – 2 Nov) → fragmentation
  - 3.3 The 200-tickets/day scale plan (1 Nov)
  - 3.4 Consolidation (3–4 Nov)
  - 3.5 The 100-tickets/day plan (7 Nov) and the slow-down
  - 3.6 Did raises work? What broke?
  - 3.7 Peak-hours findings (26 Oct – 8 Nov, 495 tickets)

---

## 1. Quick decision card (read this first)

Ask these questions in order about any ad or ad set, and stop at the first one that applies. The detailed rules
follow below.

1. **Is the data complete?** The lead sheet is up to date, no payment route is missing, and spend is pulled for
   complete days. If not, fix the data and decide nothing.
2. **Is it in learning, or less than 3 full days old?** WATCH. Only an emergency (> ₹2,500 per ticket on 2+ days, or
   0 tickets on ≥ ₹5k) goes to the owner, as a proposal.
3. **Does its video have program buyers (any ad set, all time) with ROI ≥ 1×, and does it still bring tickets?**
   KEEP: it is protected. A quality problem is fixed by adding new creative elsewhere, not by cutting it.
4. **Is it a working ad set** (tickets at an acceptable cost in the last 3 days, or program buyers)? Never pause it,
   move it or change its event, page or ads for a test (G0). At most, propose a budget cut under the cut table, and
   never cut an ad set that has program buyers.
5. **Do both the 3-day and the 7-day windows fail?** (Cost per ticket above the stop bar, or the small share above
   the ceiling on ≥ 8 answers, with no buyers.) Propose STOP for an ad, or SWITCH OFF for an ad set, showing buyers.
6. **3 full passing days, out of learning, ≥ 72 h since the last change?** Propose RAISE +20% at 00:00.
7. **Otherwise:** KEEP and WATCH.

Every proposal carries: name + ID, a TODAY | 3D | 7D table, the band mix, lifetime buyers, money, spend and ROI, the
rule it uses, and the exact reply needed (`STOP <name> / KEEP`).

**Program-buyer protection (one rule).** Anything whose video has program buyers is never proposed for a stop or a
cut while it still brings tickets and the money received from its buyers ≥ its lifetime spend. It loses protection only
when it is dry (0 tickets in 48 h on ≥ ₹3k, or 7-day cost per ticket > ₹2,000 and falling) or below 1× ROI on money
received. Even then it is only *proposed*, with "⚠️ HAS PROGRAM BUYERS" in bold. Ad sets with buyers are never cut.

**Test batches (one rule).** Verdict after 7 days or ≥ 10 tickets. Early stop proposal after 2 full days only for clear
dead spend (≥ 1.5 × target cost per ticket spent, 0 tickets). Promotion needs ≥ 3 tickets over ≥ 3 days with the small
share under the ceiling, as a switch into a NEW winners ad set at 00:00.

**Other ticket prices.** The ₹ bars assume a target of about ₹1,000 per ticket. Scale them to your target: keep ≤ 1×,
undo a raise > 1.3×, winner ≤ 1.5×, ad-set switch-off > 1.8×, dry > 2×, ad stop > 2.5×, minimum spend before a stop ≈ 3×.

## 2. Decision rules: keep / raise / cut / pause / stop / undo

### 2.1 Data rules that come before every decision
- **Count tickets from your own lead sheet** (payments joined to UTMs and the turnover answer), never from Meta's purchase count.
  - **CPL = Meta spend ÷ sheet tickets.** Payment-gateway and pixel data are cross-checks only. If they differ, the sheet wins and the gap is reported.
  - **Evidence:**
    - The pixel undercounted by about 16%.
    - Later it missed 14 of 16 second-product buyers and 5 of 26 tickets in one day.
    - Later still it *over*-counted: 62 pixel purchases against 33 real tickets, because a third-party checkout fired our pixel twice. In that state Meta is learning from noise.
- **Turnover is monthly.** Answers collected before the checkout question was changed were annual: divide them by 12.
- **Judge quality on answered tickets only.** Report blank and junk answers separately.
- **Count browser-side pixel events only.** Meta shows browser + server pairs.
- **Report CPM without traffic/VSL campaigns.** VSL landing-page-view ads at about ₹33 CPM distort the average.

### 2.2 Keep test (gate for raises)
- **Latest:** last **3 full days**: **≤ ₹1,000 per sheet ticket AND ₹10L+/month ≥ 70%** of answered tickets. That means under-₹10L ≤ 30%.
  - Second product: ≤ ₹1,100 per buyer.
- **It replaced (21 Oct):** "≤ ₹1,000 AND ₹50L–5 Cr ≥ 30%".
  - The ₹10L+ version was adopted 23 Oct and reconfirmed 9 Nov.
- **It is not a hard filter for new open-targeted ad sets.** Judge those on cost per ticket, ₹10L+ count, cost per ₹10L+ ticket and program buyers.
- **Rank ad sets by estimated cost per program sale** = cost per ticket ÷ ((2.6·u + 8.0·(1−u)) / 100), where u = under-₹10L share.
  - 2.6% and 8.0% are the buying rates of under-₹10L and ₹10L+ ticket holders.

### 2.3 Raise
- **Size and spacing:** at most **+20% per raise**, at least **72 h** after the ad set's last change, applied at 00:00, only after 3 passing days. No jumps.
  - This matches the practitioner norm of +15–20% every 3–4 days. Meta publishes no % limit, and claims that "more than 30% resets learning" have no primary source.
- **All gates must hold:**
  1. The ad set has exited learning (about 50 events or 7 days).
  2. It passes the keep test on the last 3 full days (sheet).
  3. The account's 3-day CPL is **≤ ₹1,200**.
     - Stabilise first: no raises at all until CPL has been ≤ ₹1,100 for 3 days.
  4. At most **one raise per night** when other edits are already resetting learning. Owner (9 Nov): **"we are going too fast."**
- **Quality-lane variant:** raise a value or quality lane only after **≥ 20 sheet tickets** (or after it exits learning), with under-₹10L ≤ 15% and cost per ₹50L+ ticket ≤ the account average.
- **Envelope (latest, 9 Nov):** spend may go up to about ₹1L/day only while CPL stays flat (about ₹1,100–1,200). "Doubling spend must not double CPL." By 22 Nov the target was ₹1.0–1.1L/day.
  - **Chain of envelopes it replaced:**
    - ₹40–42k (19 Oct);
    - ₹45k cap (21 Oct);
    - ₹50k (22 Oct);
    - +20% everywhere to about ₹78k (24 Oct);
    - hold at ₹55–58k (26 Oct, after the jump failed);
    - weekly scale-plan targets (1 Nov);
    - ₹76k week-1 ceiling (3 Nov).
  - Anything above the envelope needs the owner's OK, with numbers.
- **Funding:** a new test is funded by cutting the same amount elsewhere, not by adding budget. Owner (26 Oct): **"Let's not put any extra budget."**
  - This held until the 1 Nov scale plan. Afterwards, raises came only from passers.
- **Owner principle (24 Oct):** **"If it increases the budget, it loses the quality. We have to keep the quality constant."**

### 2.4 Undo a raise
- **Latest (9 Nov):** undo the last raise if the next 3 days go **above ₹1,300 per ticket, or ₹10L+ falls under 70%**.
- **It replaced (24 Oct):** "undo if the next 3 days fail the keep test".

### 2.5 Cut (budget-reduction table)
- **Original (21 Oct):** judge ad sets at least 48 h old on their last 3 days of sheet tickets:

| Result | Action |
|---|---|
| ≤ ₹1,000 per ticket and quality passes | **Keep** |
| Near miss: ≤ ₹1,600 with quality, or ≤ ₹1,000 with quality slightly short (₹50L+ 20–29% in the original) | **−20%** |
| More than ₹2,500 per ticket, or 0 tickets on ≥ ₹2,500 spend | **−50%** |
| Every other miss | **−40%** |

- **Limits:** at most once per ad set per 24 h, logged with undo, and only as a proposal the owner approves ("Cut? (your call)"). **Floor ₹1,500/day** in the reference account; on your account, a cut that would take an ad set below 7 × cost per ticket becomes a pause proposal instead. Never cut an ad set that has program buyers (B-ADCUT).
- **Later changes, all still in force:**
  - **At the floor (2 Nov):** an ad set at the floor that still misses is **proposed** for a pause, never paused automatically. Replaced "paused at the floor".
  - **3–7 full days (9 Nov):** cuts are decided on 3–7 full days, never on one day.
  - **No budget edits during learning (10 Nov), cuts included.** The only exception is an emergency (more than ₹2,500 per ticket on 2+ days, or 0 tickets on ₹5k+), and even then the owner sees it first. Replaced the 21 Oct note "the budget rule overrides learning for cuts".
  - **B-KEEP30, good quality beats high CPL (19 Nov):** an ad set with under-₹10L ≤ about 30% on both the 3-day and 7-day windows is never cut or stopped for high CPL alone. Owner: **"it is giving 70% good audience, so they will anyway convert."**
  - **B-PROT, protection = program sales ≥ spend (19 Nov):** an ad set or ad is protected from cuts only when its program-sale revenue is *more* than its total spend. For budget decisions this replaced "any program buyer ever = protected".
  - **Budget follows quality (18 Nov):** Meta splits an ad set's budget between its ads by cheapest ticket, not by turnover. Example: one ad took about 65% of its ad set at ₹3,359 per ticket. List every ad with ≥ 50% of its ad set's 3-day spend, with its turnover mix, every day.

### 2.6 Pause: the owner decides every pause
- **C2d (2 Nov): no automatic pauses.** No scheduled run pauses an ad, ad set or campaign on its own: not for the under-₹10L share, not for zero tickets, not at the floor.
  - Instead, each report carries a **"Pause? (your call)"** list. For each ad: spend, tickets, cost per ticket, buyer mix (under ₹10L / ₹10–50L / ₹50L+), program buyers, days live.
  - Act only on the owner's reply, after repeating back the exact name and ID.
  - The only exception was the VSL test, where the owner allowed runs to pause losers.
  - Owner: **"sometimes under-10 lakhs leads also buy… you should be asking me to take a conscious decision every time… Let's not put it into automation."**
  - **Why:** the automatic "30%/50% under-₹10L" pause rule had paused two ads that were selling at the right cost (₹9,785 for 13 tickets at ₹753; ₹7,282 for 8 at ₹910). Meta moved their budget to an untested video (₹1,394, 0 tickets) and CPL rose.
- **C2e (2 Nov): replace before you pause.** A selling ad with low-quality buyers keeps running until a NEW ad has proven it brings more qualified purchases per rupee over at least 3 full days.
  - Then propose the pause with both ads side by side: tickets, CPL, ₹10L+ and ₹50L+ tickets with their cost per ticket, and program buyers.
  - Never pause a selling ad just to "push" Meta toward untested videos.
- **Never pause:**
  - **An ad that ever brought a program buyer** (latest, 18 Nov). Owner: **"Let's not pause that at all. That's very risky."**
    - This replaced the 28 Oct version, "any ad with a program buyer in the last 14 days; trim −20% instead".
    - Owner (28 Oct): "Buyers, as in not the leads, but the actual buyers."
    - Refined later (22–24 Nov, B-ROAS / B-DRY): the protection lasts only while the ad still brings tickets and the money received from its buyers ≥ its spend. A dry past winner (0 tickets in 48 h on ≥ ₹3k, or 7-day cost per ticket > ₹2,000 and falling) or one below 1× ROI may be *proposed* for a stop, with its buyers in bold.
  - **Anything that brings ₹50L–5 Cr buyers at or below the account's average cost per ₹50L+ ticket.** Judge such ads on cost per ₹50L+ ticket, not on their under-₹10L share. Owner: **"if a man is working and bringing 50 lakhs to 1 crore or 5 crore people at less cost, then you keep it running."**
  - **G0, hard rule (16 Nov): any ad set that brought sheet tickets in the last 3 days, by pause, end date, move or "switch"**, not even to test a new event, page or structure.
    - Every test runs as an EXTRA ad set BESIDE the working ones, with new videos and new budget.
    - A pause proposal must show the last 3 days' tickets of the thing being paused.
    - G0 bans pauses and changes made *for tests or restructures*. The nightly switch-off audit (§2.8 below) may still *propose* switching off a failing ad set (no live buyer ad, 3-day and 7-day both fail); the owner decides.
  - **Owner-protected items.** Example: founder ads the owner had "a conviction" about.
- **Never pause for fatigue alone** (`08-creative-system.md` §1.11) **or for a payment-gateway failure day** (§2.10).
- **Show program buyers on every recommendation.** Never propose closing anything that has program buyers while they protect it (it still brings tickets and its money received ≥ its spend).

### 2.7 Stop rule for single ads (latest, 21 Nov; replaced earlier auto-stop bars)
- **When and how:** checked per ad every night (sheet tickets + Meta spend) and reported in the morning as **proposals**. Pause only after the owner replies "STOP <ad>".
  - Ads only, never ad sets or budgets.
  - The proven campaign is hands-off.
  - Never stop an ad under 3 days old, or a buyer ad while it is protected (still bringing tickets, money received ≥ spend).
- **Stop when any of these is true:**
  1. **≥ ₹3,000 spent and ≤ 1 ticket.**
  2. **Cost per ticket above ₹2,500 over the last 2 days**, with ≥ ₹3,000 spent. Under ₹3,000 spent, ask the owner, because the ad may be starved.
  3. **Under-₹10L above 30% of answered tickets**, judged at ≥ 8 answered tickets, UNLESS the video has program buyers or its cost per target-band ticket is at or below the account average.
  4. **Day 10+** (every ad must have lived through a pitch):
     - keep only if cost per ticket is under ₹2,000 AND it had a program buyer in the last 10 days;
     - no buyer in 10 days: good audience ≥ 70% → keep; 50–70% → 10 more days; under 50% → ask, then stop;
     - videos with ≥ 3 lifetime buyers → ask before stopping.
  5. Any ad of a product that has been discontinued → stop at once.
- Owner (21 Nov): **"We should be focusing on the ROAS, not on a lot of leads, and the pixel will be trained better. Any audience which is giving more than 30% wrong buyers, then we should stop it."**

### 2.8 Ad-set switch-off audit (22 Nov, proactive)
- Every nightly and morning audit judges each AD SET as a whole. It **proposes a switch-off** when all three hold:
  - no live ad in the ad set has a lifetime program buyer;
  - both the 3-day and 7-day results fail: under-₹10L above 30%, or cost per ticket above ₹1,800 (lanes on a qualified or value event are expected to cost more per ticket: judge them on cost per target-band ticket against the account average instead);
  - the ad set is at least 3 days old.
- Show it at the top of the report with the budget it frees and the rule it conflicts with.
- **Why:** the agent had proposed only single-ad stops while three whole ad sets had already failed. Owner: **"This recommendation should have come from your end only by doing a deep audit."**

### 2.9 Daily scorecard (grade every ad set and every ad with ≥ ₹3k spend in 7 days)
- **WINNER:** any one of these:
  - CPL ≤ ₹1,500 AND under-₹10L ≤ 30%;
  - program buyers with ROI ≥ 1×;
  - cost per ₹50L+ ticket below the account average.
  - Action: protect it. Propose +20% only if it also passes the keep test (§2.2) and the raise gates (§2.3); otherwise ask for more videos in the same style.
- **WATCH:** between the bars, or too new (under 3 days, or no pitch yet). Say what decides it and when.
- **STOP / SWITCH OFF:** breaks the stop rule (§2.7) or the ad-set audit (§2.8).
- **Every line shows:** spend, tickets, CPL (3-day / 7-day), under-₹10L %, ₹50L+ count, program buyers.
- **End with:** total budget vs target, which cuts reach it, and which winners deserve the freed money or new videos.

### 2.10 Judging windows
- **Never judge a morning.**
  - Same morning window, two days: up to 10 am, ₹675 per ticket on one day and ₹2,750 on the day before. Mornings swing about 4× both ways.
  - 43% of tickets arrive before 10 am, so never judge a day before evening.
- **Latest window rule (19 Nov):** every cut, pause, keep, raise or "weak ad set" call uses the **last 3 complete days AND the last 7 complete days**, plus program buyers.
  - Today-so-far numbers are information only.
  - An ad set younger than 3 days is "too new to judge".
  - Every performance answer is one table: TODAY | LAST 3 DAYS | LAST 7 DAYS.
  - Owner: **"Let's not all take the decision on one day only."**
  - This replaced the 21 Oct "48 h minimum, then last 3 days".
- **Creative tests (one rule for every test batch):** the verdict needs 7 days or ≥ 10 tickets per batch; a 48-h verdict on 1–2 tickets is noise. The only early call: after 2 full days, an ad with ≥ 1.5 × target cost per ticket spent and 0 tickets may be *proposed* for a stop. Promotion needs ≥ 3 tickets over ≥ 3 days with the small share under the ceiling, and happens as a switch into a NEW winners ad set at 00:00.
- **Program-buyer lag:** a ticket takes **1–10 days** to become a program sale, and sales happen only after a pitch. Judge new ads' buyer output only after the next pitch.
- **Payment-failure days:** normal checkout success is 85–90%. On bad gateway days it fell to 75–76%, once to 53%, and CPL jumps even when the ads are fine. Report it; never cut or pause ads because of it.

### 2.11 Learning-phase rules
- No edits to a running ad set until about 50 events or 7 days (`02-account-structure-andromeda.md` §1.7).
- **Hands off for 3 days after any structural change.** Changes on 3, 4, 6 and 7 Nov each restarted learning and kept CPM high.
- **Don't stack changes.**
  - Never combine a rare event, new creatives and a new audience in one test.
  - Never stack a raise on a night when another edit already resets learning, or any CPL jump becomes impossible to explain.
- Leave any ad set that Meta has put back into learning alone. Owner: **"If Meta restarts the learning, do not touch it."**

### 2.12 Stop-the-owner protocol (the agent's duty)
- **Before any launch, budget change, audience change or pause**, check the request against the numbered rules.
- **If it breaks one:** stop. Quote the rule number and its one-line data, and ask: *"This goes against our learning. Do you still want to do it?"*
  - Offer the copy-based alternative first.
  - Act only on a yes in the same conversation, after the owner has seen the rule. Log the override with date, rule, action and result.
- **Quick stop list:**

| Request | Why stop |
|---|---|
| Raise faster than +20% per 72 h | CPL went ₹800 → ₹1,736 as spend went ₹35k → ₹71k |
| A plain lookalike as the main audience, or narrow AND-targeting | Lookalike 65% under ₹10L; narrow targeting tripled CPM |
| Target segments your buyer data says almost never buy (reference: CAs, IT, education, generic services, ₹5 Cr+) | Almost no program buyers there |
| Exclude ticket buyers | They are registrations |
| A video over 85 s from the team (not sent by the owner) | 2–5× cost per purchase |
| Pause a working ad set, a program-buyer ad, or a cheap ₹50L+ source | Ground rule, G0 |
| Cut or pause because payments failed today | Gateway, not ads |
| Decide on a morning or on one day | Mornings swing about 4× |
| One ad set per video, or a new campaign per batch | Fragmentation |
| Edit copy, page, checkout or tracking on something that works | "Never ever touch what is working" |

- **Never offer to undo a structural fix you are confident in.** Owner: "Why are you even suggesting… undo?"
- **Voice instructions:** the owner dictates, and names get mixed up ("test 2" may be TEST-2 or TST-TWO). Repeat back the exact ad-set name and ID in one line before acting.
- **Log every change** with before, after, reason and undo. Read the object back after writing.

## 3. Scaling plans and what happened

### 3.1 Spend vs CPL: more money did not buy more good buyers (October)

| Daily spend | Cost per ticket |
|---|---|
| ₹34–37k | ₹780–830 |
| ₹41–50k | ₹1,200–1,300 |
| ₹71k (one day after a +20%-everywhere raise) | **₹1,736** |

- **Extra money goes into expensive morning hours first.**
  - 6–10 am on the over-budget day: ₹21.5k at ₹1,600–1,700 CPM for **6 tickets**.
  - The next day, after the cut to ₹55k, the same window: ₹11.6k for **22 tickets**.
- **Lesson:** a fixed-size, high-quality audience has a roughly fixed number of buyers a day, and extra money buys costlier views of the same people. **Grow with new creatives (and new audiences), not budget.**
- The owner then held at ₹55–58k: **"When it starts to give me fatigue, you just tell me. I'll put more videos into those existing assets."**

### 3.2 "Grow with new videos, never budget" (27 Oct – 2 Nov) → fragmentation
- **The plan:** every weekly batch became a new ₹3k CBO campaign; UGC got its own campaign; keep-test passers were copied nightly into a free interest lane.
- **Result:** about 20 small campaigns, the same videos to the same people, and CPL ₹1,500–2,300.
- **What broke:**
  - the duplicates;
  - learning-limited ₹3k pools;
  - CBO starving new videos.

### 3.3 The 200-tickets/day scale plan (1 Nov)

| | Week 1 | Week 2 | Week 3 | Week 4 |
|---|---|---|---|---|
| Main tickets/day | 60 | 90 | 130 | 200 |
| Main budget/day | ₹60k | ₹85k | ₹1.2L | ₹1.9L |
| Second-product buyers/day | 20 | 40 | 70 | 100 |
| Second-product budget/day | ₹12k | ₹25k | ₹40k | ₹55k |

- **Guardrails:** ≤ ₹1,000 per main ticket; ≤ ₹1,100 per second-product buyer; +20% per passing ad set per 72 h; undo on a failed 3 days; new money mostly through new videos.
- **What actually happened, week 1:**

| Day | Tickets | Spend | CPM | ₹ per ticket |
|---|---|---|---|---|
| 1 Nov | 46 | ₹69.5k | ₹1,313 | ₹1,511 |
| 2 Nov | 26 | ₹72.7k | ₹1,251 | ₹2,794 |
| 3 Nov | 32 | ₹59.1k | ₹604 | ₹1,847 |
| 4 Nov | 32 | ₹49.0k | ₹295 | ₹1,533 |
| 5 Nov | 16 | ₹35.3k | ₹655 | ₹2,205 |
| 6 Nov | 25 | ₹34.6k | ₹1,232 | ₹1,384 |
| 7 Nov | 36 | ₹53.4k | ₹985 | ₹1,484 |

- Week 1's target was never reached. The plan was replaced by the consolidated structure (3 Nov) and a slower plan (7 Nov).
- **The festival effect:** in the week before Diwali, CPM roughly doubled (₹1,400–4,300 against ₹850–1,000 the week before). Don't judge or cut winners on CPM alone in festival weeks.

### 3.4 Consolidation (3–4 Nov)
- **The build:**
  - A proven campaign: CBO ₹14k, one ad set, QualifiedPurchase, 15 proven videos.
  - One weekly test pool, later ₹20k.
  - Retargeting.
- **Then:**
  - 27 duplicate copies paused (each matched by name);
  - 13 small campaigns paused;
  - 16 sheet-selling leftover videos moved (switched) into the test pool;
  - videos with 0 sheet tickets since launch dropped.
- **First morning:** proven campaign 3 tickets at ₹592; account 7 at about ₹700.

### 3.5 The 100-tickets/day plan (7 Nov) and the slow-down
- **Gap analysis:**
  - 100 × ₹1,350 = ₹1.35L/day, against 100 × ₹900 = ₹90k.
  - The gap was cost per ticket, mostly CPM (₹985, against ₹295–655 two days earlier).
  - The page converted about 7% of real visitors.
- **Levers, biggest first:**
  1. **Stop resetting learning:** no edits to the main ad sets for 3 days.
  2. **Kill overnight waste:** old weekly ad sets had taken ₹12.4k at 00:00 for 6 tickets.
  3. **Signal quality:**
     - advanced matching;
     - remove the pixel from the third-party checkout that double-fired;
     - find why pixel purchases were 62 against 33 real tickets.
  4. **Keep the primary page on every running ad.** Test new pages only on new ads.
  5. **Supply more of the winning angle:** 20–25 new videos a week.
  6. **Raise only passers**, +20% per 72 h.
- **Planned ramp:** about ₹53k → ₹62k → ₹74k → ₹88k → ₹1.05L at 72-hour steps. 100 tickets/day was expected around 17–20 Nov "if CPM settles and creative supply keeps up".
- **What changed (9 Nov):**
  - Owner: **"we are going too fast."** The ramp was slowed: at most one raise on a night with other edits; the scale ad set started only after the owner's OK; ₹1L/day pushed to around 16–17 Nov.
  - Guardrail added: no raise above a 3-day CPL of ₹1,200; undo above ₹1,300 or under 70% ₹10L+.
- Program sales in week 1 were 1, 0, 0, 0, 5, 10, 1 a day. They are driven by the webinar pitch, not by the ad hours.

### 3.6 Did raises work? What broke?
- **Raises worked only in small steps on proven, out-of-learning ad sets.** Every big jump (24–25 Oct, early November) raised CPL more than it raised tickets.
- **Things that broke delivery:**
  - duplicates;
  - daily structural edits;
  - stacked changes;
  - budget flowing into morning hours;
  - automatic pauses;
  - **switching working ad sets to a new event** (the worst single loss; see `11-mistakes-ledger.md`).
- **Quality recovers fast once the cause is removed.** Under-₹10L went from 47% to 23% in one day after the low-quality ads were stopped and testimonial/system-demo ads kept.
  - After that, the owner set a permanent ceiling: under-₹10L ≤ 30% always, with a QUALITY ALERT in every report above it.

### 3.7 Peak-hours findings (26 Oct – 8 Nov, 495 tickets)

| Window | Spend | Tickets | Share | CPL | ₹10L+ share |
|---|---|---|---|---|---|
| 00–07 | ₹140.7k | 70 | 14% | **₹2,010** | 49% |
| 07–10 | ₹202.0k | 142 | 29% | ₹1,423 | 52% |
| 10–12 | ₹76.0k | 44 | 9% | ₹1,727 | 55% |
| 12–16 | ₹106.6k | 66 | 13% | ₹1,615 | 53% |
| 16–19 | ₹69.5k | 57 | 12% | **₹1,219** | 40% |
| 19–20 | ₹27.7k | 10 | 2% | ₹2,765 | 30% |
| 20–24 | ₹157.9k | 106 | 21% | ₹1,490 | 50% |

- **Late night brings the buyers.** 22:00–01:00 brought only about 16% of tickets but **14 of 31 (45%) future program buyers**. 07–10 brings the most tickets but fewer program buyers.
- Program *payments* happen after the pitch and are not linked to ad hours.
- **Peak-hours test design (owner-approved):**
  - new campaign, one ad set, lifetime ₹35,000 over 7 days;
  - ad schedule 07–10, 12–13, 16–19, 20–24, 00–01;
  - new videos only, open targeting, all exclusions, Purchase;
  - judged against the test pool on 7 days of sheet data (CPL, volume, ₹10L+ and ₹50L+ share).
  - Dayparting needs a lifetime budget.
