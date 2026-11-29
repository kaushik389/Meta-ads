# Optimisation signals: Purchase, "qualified" events and value bidding

> How to teach Meta's pixel to find BIG buyers, not just cheap ticket buyers — without starving delivery.

## Contents

- 1. Why it matters
- 2. The three lanes (run side by side, never one replacing another)
- 3. Building the qualified signal (thank-you page)
- 4. Value bidding (highest value on Purchase)
- 5. Signal volume rules
- 6. Signal mistakes (and the rule each created)
- 7. Daily signal health check (every report)
- 8. Quality lanes compared: Purchase vs qualified event vs highest value (reference data)

---

## 1. Why it matters

A Purchase-optimised ad set learns from **who buys**. If most ticket buyers are small businesses, the pixel learns
"find more small businesses" — every day it gets better at the wrong thing. Owner: "If we are not controlling the
audience quality, then pixel will actually not work… we need to get pixel on track all the time."

So the operator controls two things:
- **Who completes the event** (creative, page qualifier, exclusions) → see `07-quality-and-buyer-economics.md`.
- **Which event / value Meta optimises for** → this file.

Meta never sees your qualifier answer itself. It only sees which people fired which event (and what value), and
finds more people like them. Your website does the sorting.

## 2. The three lanes (run side by side, never one replacing another)

| Lane | Event | When to use | Volume needed |
|---|---|---|---|
| **Volume** | Website Purchase (every ticket) | Default for every new ad set and every test batch | ≥ 50/week per ad set |
| **Qualified** | A custom event fired only for qualified buyers (e.g. "Qualified10L" for ₹10L+/month) | Extra lane beside volume once the event fires ≥ ~40/day account-wide (a lane at ~26/day bought junk traffic) | ~40+/week |
| **Value** | Purchase with a value per qualifier band; ad set set to *Highest value* (value optimisation) | Extra lane with big-business creatives and the filter landing page | Purchase volume + values |

- Never put the whole account on a rare event. Never switch a working ad set's event — create a new ad set
  (the event of a published ad set cannot be edited anyway, Meta error 3260011).
- A "very rare" event (e.g. ₹50L+ only, ~3/day) can live in ONE ad set that already has history with it — never as
  the only lane and never as a fresh replacement for a working ad set.

## 3. Building the qualified signal (thank-you page)

1. At checkout, ask ONE qualifier question with **bands** (e.g. monthly turnover: under ₹10L / ₹10–50L / ₹50L–1 Cr /
   ₹1–2.5 Cr / ₹2.5–5 Cr / ₹5 Cr+). Always say "per month" if it is turnover — people read "₹1 crore" as annual.
   (The reference account changed from annual to monthly mid-way; old answers had to be divided by 12.)
2. Save the answer in the browser (sessionStorage) on the checkout page.
3. On the thank-you page, a small snippet reads it and fires:

| Buyer chose | Fire |
|---|---|
| Small band (under the line) | Purchase only (value: low, e.g. 20) |
| Mid band (e.g. ₹10–50L) | Purchase (value e.g. 99) + **Qualified** |
| Target band (e.g. ₹50L–5 Cr) | Purchase (value 800–1,500 by band) + Qualified + **Top-qualified** |
| Too big (e.g. ₹5 Cr+, 0 of 19 bought) | Purchase only (low value) |
| Low-fit business type | Purchase only (low value) |
| Unknown | Purchase (value e.g. 50) |

4. Optional: a custom conversion that is just a named label on the custom event + URL contains /thankyou/ (for
   Ads Manager columns). Never build a custom conversion on "all URL traffic" / PageView — that counts everybody.
5. Ad sets can optimise on the raw custom event: promoted_object `{pixel_id, custom_event_type: "OTHER",
   custom_event_str: "Qualified10L"}`.

**Traps found on the reference account**
- An old snippet (in the WordPress header/footer plugin) blocked the new one — the qualified event silently never
  fired. Never leave two snippets that both fire Purchase active (double counting).
- The top-qualified event stopped firing one morning while big buyers kept paying; the ad set optimising on it
  starved and under-spent. → daily signal check (section 7).
- Opening /thankyou/ directly fires a real Purchase. Never load it to "test"; use Events Manager → Test events.
- Low-fit regex lists (e.g. coach|mentor) must be updated when the owner changes who is welcome.
- Caching plugins (WP Rocket etc.) must be cleared after snippet changes.
- **Never send program revenue / ROI to Meta.** Band values are allowed (they describe the buyer); actual program
  money is your private data.

## 4. Value bidding (highest value on Purchase)

- Ad set: optimisation goal VALUE, promoted_object `{pixel_id, custom_event_type: "PURCHASE"}`.
- Pair it with: big-business testimonials/system demos, the **filter landing page** (a visible "for ₹25 lakh+/month
  businesses" bar), and a copy callout for the target band.
- Judge after ~7 days on **cost per qualified ticket** and the **small-buyer share**, not on plain cost per ticket
  (value lanes will look expensive per ticket: the reference value lanes ran ₹2,000–3,500 per ticket with 0–20%
  small buyers).
- Raise a value lane only after it exits learning or reaches ~20 tickets with small share ≤ 15% and cost per
  top-band ticket ≤ account average.
- A value lane with 0 program buyers after a full pitch cycle and cost per qualified ticket far above average is a
  switch-off candidate like any other (owner decides).

## 5. Signal volume rules

- Each ad set needs ~50 optimisation events a week to exit learning. A thin event (~2–3/day for one ad set) never
  will — judge such ad sets on 7 days of sheet data, not on Meta's learning label.
- **Never optimise a whole ad set for a thin signal.** On the reference account an ad set optimised on the
  qualified event (≈26/day account-wide) bought ₹186-CPM junk: 438 page views, 0 tickets, mostly in-stream views of
  a 7-minute video.
- **Never optimise for landing-page views or link clicks** for a sales funnel. A call-booking funnel optimised for
  page views spent ₹7.3k for 3,348 page views and 0 bookings. If the conversion happens off your site (Calendly,
  WhatsApp), fire a pixel event (Schedule / Lead) on the confirmation page and optimise for that.
- A rare event adds cost: same audience and placements, the rare-event ad sets ran ~30% higher CPM than Purchase.

## 6. Signal mistakes (and the rule each created)

| What happened | Cost | Rule |
|---|---|---|
| Working Purchase ad sets paused at 00:00 and replaced by "qualified-event" copies to "train the pixel" | Copies had no history, lost every auction, spent ₹1–158 by mid-morning; ~25 tickets lost in one morning | Never pause/move an ad set that brings tickets; tests run BESIDE, never instead |
| Main ad sets switched to a rare ₹50L+ event | CPM +30%, cost per ticket ₹1,525 | Rare events only as a side lane |
| Whole ad set on a thin event | Junk traffic, 0 tickets | Volume ad sets use Purchase |
| Funnel optimised on landing-page views | ₹7.3k, 0 bookings | Optimise on a real conversion event |
| Old snippet blocked the qualified event | Days of missing signal | Daily signal health check; one snippet per event |

## 7. Daily signal health check (every report)

- 24-hour counts on the pixel of: Purchase, Qualified, Top-qualified (browser side only — Meta shows browser + server
  pairs; count one side).
- **Tracking alert at the top of the report** if a qualified event is 0 for > 15 h while matching buyers exist in the
  lead sheet.
- Compare pixel Purchases to sheet tickets daily. Know your normal gap (the reference pixel missed ~25–30% of tickets); a move of more than 10 points from it means tracking or the sheet automation broke.

## 8. Quality lanes compared: Purchase vs qualified event vs highest value (reference data)

- **Why:** an ad set optimised on Purchase learns from WHO buys. Small buyers teach the pixel to find more small buyers.
  - Owner: **"If we are not controlling the audience quality, the pixel will spoil."**
- **The options, from simplest to strongest:**

| Lane | What Meta optimises | Volume | Budget needed to exit learning | Notes |
|---|---|---|---|---|
| Purchase | any paid ticket | 100% | 7 × CPL (≈ ₹7–9k) | Cheapest CPL; quality drifts to small buyers |
| Qualified10L (custom event) | tickets with ₹10L–5 Cr/month, excluding irrelevant professions | about 3× the ₹50L+ volume (e.g. 19 vs 6 a day) | lower than QP | Learns faster than QP |
| QualifiedPurchase (custom event) | tickets with ₹50L–5 Cr/month | about 30% of tickets (14–44 a day) | ≈ ₹24–31k/day for one ad set | Cleanest signal, rarely exits learning |
| Highest value on Purchase | Purchase with a value per turnover band | 100% of tickets carry a value | as Purchase | Keeps volume and adds quality; needs ≥ 100 conversions with ≥ 5 distinct values in 14 days |

- **Value per band:**
  - **Use the buyer's stated turnover, never program revenue** (owner rule).
  - Set values so they peak at the band that buys most (₹1–2.5 Cr/month, 17% buying rate). Give ₹2.5–5 Cr a *lower* value than ₹1–2.5 Cr, and ₹5 Cr+ a low value.
  - **Live values in the reference account:**

    | Band | Value |
    |---|---|
    | Under ₹10L, ₹5 Cr+, or low-fit profession | 20 |
    | ₹10–50L | 99 |
    | ₹50L–1 Cr | 1,000 |
    | ₹1–2.5 Cr | 1,500 |
    | ₹2.5–5 Cr | 800 |
    | Unknown | 50 |

  - **Alternative scales:**
    - SOP proposal (rounded buying rate × ₹4,999): 130 / 300 / 550 / 850 / 550 / 50.
    - Fallback plan (a separate "TurnoverValue" custom event): 10 / 50 / 200 / 30.
- **Tracking hygiene before any value or quality lane:**
  - **Exactly ONE Purchase sender per pixel** on the thank-you page.
    - An old plain-Purchase snippet ran first and set the same browser key, so the valued Purchase and Qualified10L never fired. Deactivate the old one, purge the cache, and never re-activate it.
  - Other pixels' Purchase snippets on the same page are fine. Inactive duplicate snippets must stay inactive, or purchases are double-counted.
  - **Never open the thank-you page directly on the live pixel:** it fires a real Purchase.
  - **Remove your pixel from third-party checkouts** that double-fire it.
  - Turn on advanced matching (Meta: about +14 EMQ points, typically −10–20% cost per purchase).
  - Run pixel + CAPI with deduplication (same event_id), CAPI coverage ≥ 75%, EMQ ≥ 6/10.
  - Every run compares, per hour, the qualified tickets expected from the sheet with the qualified events that fired, and flags misses.
- **Meta rejects optimising on a too-rare custom conversion.** The program-buyer conversion, at about 10 events a week, returned "Promoted Object Invalid".
- **Lane test rules:**
  - Run the lane as a NEW ad set BESIDE the working ones, with new videos only and its own budget. Make no edits to it.
  - **Pass mark:** ≥ 20 sheet tickets with under-₹10L ≤ 15%, and cost per ₹50L+ ticket ≤ the account average (about ₹4,100).
  - Expect CPL to rise to about ₹1,500–2,500 in quality lanes. **Judge them on cost per ₹50L+ buyer and on program sales, not on CPL.**
  - Growth moves into passing lanes only, with the owner's yes each time. Plain-Purchase ad sets get no new money but keep running.
- **Early results (small samples):**
  - value lane: 0 of 5 under ₹10L;
  - a QualifiedPurchase test: 0 of 4;
  - the QualifiedPurchase proven campaign: 1 of 7 on one day, but 52% over the 3 days before.
  - **Conclusion:** the strongest lever is teaching Meta who the good buyer is, plus creative aimed at bigger businesses. Realistic: 15–20% under ₹10L in 2–3 weeks; 10% needs the signal lanes to hold up at volume.
