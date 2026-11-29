# Launch protocol and the pre-flight guard

> Run this before EVERY launch, new ad, budget change, pause, move, audience/event/targeting/copy edit.
> The guard exists because almost every expensive mistake in the reference account was a reasonable-looking
> change made without checking the rulebook first. Owner: "Wherever we are contradicting our rule, then we
> should be able to remind that."

## Contents

- 1. The launch sequence
- 2. The 28-point guard checklist
- 3. Output format
- 4. Duplicate scan (zero duplicates — the strictest rule)
- 5. Midnight launches
- 6. Launch spec template
- 7. After launch

---

## 1. The launch sequence

1. **Collect the videos.** Only finished edits (the editor's "output" link), never raw camera files. Note each
   file's true length, format (reel 9:16 / feed 1:1 or 4:5) and the person/angle.
2. **Classify** each video: Founder / Testimonial / UGC / System-demo (the format mix in `08-creative-system.md` §1.4) and the hook (first line).
3. **Duplicate + hook check** (section 4): not live anywhere; if the same person has a live ad, the new cut must
   open with a different hook AND tell a different story (transcript overlap < 50%).
4. **Length check:** 45–85 s (85 s hard max; ideal 45–70 s, best cost at 61–70 s). Over 85 s → ask editors for a cut, or launch only if
   the owner explicitly approves the long file.
5. **Decide the home:** a NEW ad set (test batch / quality lane). Never into a running, performing or learning
   ad set. Decide budget (≥ 7 × cost per ticket; ~₹1,000–1,500 per live video per day for tests).
6. **Fund it:** new spend comes from named cuts unless the owner raised the total ("Meta also spends +75% on top on a
   single day"). State the total daily budget after the change.
7. **Write the copy:** hook line first (unique per ad), audience callout, evergreen offer line (no dates/times),
   what they'll learn, positive closer. See `08-creative-system.md`.
8. **Build the UTMs** (unique codes, ad name = utm_content).
9. **Run the guard** (section 2) on the exact spec. PASS → continue. WARN → tell the owner in one line, continue on
   their yes. BLOCK → stop, show the rule + numbers, wait.
10. **Announce** to the owner right before acting (even if the plan was approved earlier): "Publishing <campaign>
    now: <N> ads, ₹<budget>/day, starts <00:00 date>."
11. **Build** the campaign → ad set (start_time = next 00:00) → ads, as drafts; check errors after each step.
12. **Publish** everything in one call; **verify** the live read-back.
13. **Re-scan duplicates**; report "Duplicates: 0".
14. **Mark** each source row in the creative sheet ("Launched <date> 00:00 · <ad set> · <code> · ad <id>").
15. **Log** in the change log with the undo step; add a line to today's day log.

## 2. The 28-point guard checklist

Mark each PASS / WARN / BLOCK / N/A with a one-line reason and the numbers.

**Never break what works**
1. Does it change the budget, targeting, event, ads, copy, landing page or tracking of something live that is
   bringing tickets or is in learning? → BLOCK unless it is a copy with new traffic.
2. Does it add an ad to an existing running ad set (performing, learning or just out of learning)? → BLOCK; route
   to a NEW test ad set.
3. Has the target ad set had ~50 optimisation events or 7 days since its last significant edit? If not, any edit →
   BLOCK, unless an emergency (cost per ticket > 2.5× target on 2+ days, or 0 tickets on ≥ 5× target spend) shown to
   the owner first.
4. Does it pause, move or re-optimise a WORKING ad set (acceptable-cost tickets in the last 3 days, or buyers) for a test or restructure? → BLOCK (a failing ad set from the switch-off audit needs the owner's yes after seeing
   the numbers, or the stop rules in `06-decision-rules.md`).

**Duplicates and competition**
5. Duplicate scan done on all ACTIVE + in-review ads (by video content, not upload id): "Duplicates: 0"? Same video
   live elsewhere (except retargeting) → BLOCK unless it is a same-00:00 switch.
6. Same person already live → is the hook different AND transcript overlap < 50%? Else BLOCK.
7. Same audience + same product as another live ad set outside the approved lanes? → WARN.

**Structure**
8. One campaign, one ad set per lane/batch, genuinely different creatives (scale ad sets 6–20, test batches 2–12; under 4 in a scale ad set = WARN), budget ≥ 7 × cost per ticket? No
   split by creative type, tier or interest? → else BLOCK.
9. `start_time` = next 00:00 set at creation (or the owner said "now")? Any edit of an existing start_time → BLOCK.

**Audience**
10. Targeting = country, hard age floor, Advantage+ audience off only for the hard floor, no titles/interests/AND
    groups? Narrowing without owner OK + written CPM warning → BLOCK.
11. Placements = feeds, stories, reels, explore (+ status); junk placements off?
12. Exclusions = program-buyer list(s) + thank-you pixel audience (+ other-business lists); no ticket buyers excluded;
    every list belongs to this account?

**Signal**
13. Optimisation: Purchase for volume; qualified event / value only as extra lanes; never landing-page views, clicks
    or a thin event for a whole ad set? Correct pixel?

**Identity, page, links**
14. Correct Facebook Page (not a banned/old one) and Instagram account?
15. Landing page = one of the approved live pages (original or filter page); new-page tests only on new ads via a
    separate copy page; no link leaves the page except to checkout?
16. UTMs complete and unique (campaign / ad set / ad + placement), ad name = utm_content?

**Creative and copy**
17. Video is a finished output file, ≤ 85 s (or owner-approved and flagged), correct formats (reel + feed)?
18. Copy: no dates / days / times, evergreen, correct price, brand name, positive callout, no excluding language,
    no guarantees / income claims / fake urgency / fake testimonials, no "live" if it's a replay?
19. Every featured person has given consent and has not withdrawn it?

**Money**
20. Budget raise: ≤ +20%, ≥ 72 h since the last change, out of learning, passing the keep test on 3 sheet days,
    account cost per ticket within the raise gate?
21. New money: funded by named cuts or explicitly approved by the owner? Total daily budget stated?
22. Budget cut: decided on ≥ 3 full days (and 7), at most once per 24 h, not during learning (except emergency),
    not on an ad set with program buyers whose ROI ≥ 1×, logged with undo?
23. Pause: did the owner say yes to THIS exact item (name + ID repeated back)? Program buyers checked in the winner
    record in this same run (never "0 buyers" unless checked)? Item still active and spending?

**Data and discipline**
24. Numbers from the lead sheet (CPL = Meta spend ÷ sheet tickets), sheet confirmed current?
25. Decision based on ≥ 3 full days AND 7 days (not a morning, not one day, not a payment-failure day, not CPM alone
    in a festival week)?
26. Audience or event change: one-line expected CPM/delivery/learning effect written first? Another structural change
    in the last 3 days?
27. No customer names / phones / emails / ids printed, committed or reported; no secrets?
28. Logged with undo; post-launch duplicate re-scan planned; sheet status write planned?

## 3. Output format

```
1  PASS|WARN|BLOCK|N/A  <rule>  <one-line reason with numbers>
...
28 PASS|WARN|BLOCK|N/A  ...
VERDICT: PASS | WARN (owner should see: <items>) | BLOCK (<rules>) — <what to do instead>
```

- Any BLOCK → do not execute. Tell the owner in one line: the rule, the numbers, the safe alternative, and ask:
  "This goes against our learning. Do you still want to do it?" Act only on an explicit yes in the same conversation,
  and log the override.
- Any WARN → proceed only after telling the owner in one line.
- When the owner overrides a timing rule knowingly ("do it today only… it's morning, it can pick up well"), act the
  same day — don't silently reschedule.
- Rules are a guide, not a cage: when the data shows a rule gives the wrong answer for a case, propose the exception
  openly (rule, numbers, why this case differs) and let the owner decide. Record accepted exceptions.

If you can run a sub-agent, give it this file + the rulebook + the exact proposal and ask for the verdict — a second
pair of eyes that didn't design the change catches more. The reference account's guard caught: duplicate re-cuts of
a live testimonial (60–70% transcript overlap), ad sets still in learning, a missing UTM field, and over-length videos.

## 4. Duplicate scan (zero duplicates — the strictest rule)

Why: when the same video runs in two places, your two copies bid against each other in the same auction, CPM rises
and learning splits. On the reference account the same videos ran in ~20 campaigns; cost per ticket was ₹1,500–2,300.
Pausing 27 duplicate copies brought it to ₹925 the next morning (main pool ₹677) — a ~40% drop overnight.

Procedure:
1. List every ACTIVE and IN-REVIEW ad (name + video + length).
2. For each new video compare against the live list by **content**: name/person, length (± 1 s), file name/size, and
   when the same person appears, the **transcript** (`scripts/transcript_overlap.py`: ≥ 50% 3-word overlap =
   duplicate). Meta re-numbers video ids on upload, so ids alone prove nothing; a name match alone is not a
   duplicate either (two different people can share a first name — check length and content).
3. A video may live in ONE place at a time. Only exception: one retargeting ad set.
4. A "move" is a switch: new ad on and old ad off at the same 00:00. Never both live — even 50 minutes of overlap is
   a mistake.
5. Re-shooting a winner (same script, new face/setting/opening) creates a new video — allowed. Copying a winner into
   more ad sets/lanes/"winners copies" is not (small copies of winners failed every time).
6. After every launch re-scan and report "Duplicates: 0" (or list and fix).

## 5. Midnight launches

- Every new ad set gets `start_time` = the next 00:00 in the account time zone, set at creation. Daytime runs
  prepare and stage only. Reason: a midday start wastes half a day of learning and daytime edits reset delivery;
  ~43% of tickets on the reference account arrived before 10 AM, so a 00:00 start catches the best hours.
- Launch immediately only when the owner explicitly says "now" (e.g. a live demo, or new videos that don't touch
  running ad sets and the owner wants them today).
- Owner-ordered pauses also happen at the next 00:00 unless the owner says "now".

## 6. Launch spec template

```
LAUNCH SPEC — <name>                    Owner approval: "<exact words>" (<date time>)
Campaign:   <NAME> | objective Sales | CBO ₹<x>/day | bid: lowest cost
Ad set:     <NAME> | start <YYYY-MM-DD 00:00> | <country> <age>–65 hard | A+ audience off (hard age)
            no detailed targeting | placements: feeds, stories, reels, explore, status
            optimisation: <Purchase | Qualified | Value> | pixel <id> | 7-day click
            exclusions: <list names>
Ads (N):    <code> | <person/angle> | <length> s | reel + feed | hook: "<line>" | page <url>
UTMs:       utm_source=facebook&utm_medium=paid&utm_campaign=<FAMILY>_<price>&utm_term=<adset code>
            &utm_content=<ad code>&utm_id={{campaign.id}}&utm_placement={{site_source_name}}
Funding:    cuts <list> | account total before ₹<a> → after ₹<b>/day
Guard:      <VERDICT> (<warnings>)
Duplicates: 0 (checked <n> live ads; transcript check on <same-person ads>)
Undo:       pause campaign <id>
```

## 7. After launch
- Next morning: confirm every new ad is delivering (Meta may give one ad most of the spend at first — report, don't edit).
- Do not touch the new ad set for 3 days (judging window) unless an emergency rule fires.
- Judge test batches fast with the single test rule (`06-decision-rules.md` §2.10), running ad sets on 3d + 7d.
