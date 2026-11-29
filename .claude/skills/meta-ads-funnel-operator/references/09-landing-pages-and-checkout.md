# Landing pages and checkout: control page, filter page, dates, honesty, order bump, funnel checks

> How pages were protected, tested and fixed without breaking what works, and how to check the funnel before blaming ads.

**Read this when:** any landing page, checkout, date change, order bump or "is the page the problem?" question.

Numbers are from one reference account (an Indian paid-workshop funnel, Oct–Nov 2026, ₹51–₹99 ticket, high-ticket program pitched at the end). Treat them as benchmarks to calibrate against, not as targets. Your owner's `RULEBOOK.md` overrides anything here.

## Contents

- 1. Ground rules for pages and dates
  - 1.1 Ground rules for pages
  - 1.2 Workshop dates from a single source
- 2. Landing pages
  - 2.1 What worked
  - 2.2 Filter page (eligibility bar)
  - 2.3 Don't-touch rules
  - 2.4 Dates only on the landing page
  - 2.5 Honesty edits (replay disclosure, 19 Nov)
  - 2.6 Toolkit order bump
- 3. Landing-page tests (structure view)
- 4. Funnel check: click-test before blaming ads

---

## 1. Ground rules for pages and dates

### 1.1 Ground rules for pages
- **Never edit the working page.**
  - Test a new page as a copy, with new traffic, in a split test.
  - Fix dates or wording **on the landing page instead of on live ads**, which avoids a learning reset.
  - Owner: "Do not change anything in the ad copy where the Meta platform is involved… If something is working, let's keep that working."
- **New ads link only to the approved page set** (two pages here: the original, and a variant with a turnover filter bar). Industry-specific pages only on an explicit owner test.
- **Page lessons:**
  - **Show, don't tell.** Real system screens and real member stories converted about 3× better.
  - **Make the qualifier impossible to miss.** A size line in a tiny strip didn't stop small businesses; put it in a big box above the headline and repeat it at every button.
  - Promise only what is delivered: write the programme from session recordings and mark "shown live" vs "you build".
  - **No fake activity signals** (random "641 viewing", fake "just booked" pop-ups, dropping seat counts). Use real numbers and a real countdown.
- **If the workshop is a scheduled replay, don't call it "live".**
  - Remove "live" wherever it describes the session (keep "live dashboard" product phrases).
  - Add a small footer note: the replay format, plus recording and content-use consent with an opt-out email.
  - **Ask the owner for the support email; never guess it.**
  - Verify the checkout button still works without paying.

### 1.2 Workshop dates from a single source
- **The problem:** the live page showed three different dates.
  - The page's own date script never ran: missing backslashes broke its time regex, so it returned early.
  - A text-swap "updater" tool didn't cover every page.
- **The fix:** one settings record (Day 1, Day 2, start time) that an admin screen saves, plus one site-wide footer snippet on the chosen page IDs. The snippet:
  - reads the settings and rewrites in the browser every date pair, weekday pair, "TUE · 24 NOVEMBER" label, standalone date and clock time that sits near a date or "Zoom/Live";
  - keeps upper case where the source was upper case;
  - handles ordinals (1st, 2nd, 3rd, 11th–13th) and month crossing ("30th November & 1st December");
  - leaves testimonial times alone ("home after 10 PM daily");
  - re-runs after 1.5 s for late-rendered blocks;
  - offers a test switch, `?ws_test=YYYY-MM-DD,YYYY-MM-DD,HH:MM`, to preview any dates without saving.
- **To change dates:** update the settings screen and click "update all" (which clears the page cache). Every page follows.
- **Test** the current dates (only fixes should be visible), a future pair, and a month-crossing pair.

## 2. Landing pages

### 2.1 What worked
- **One control page won for months** and was never edited in place.
  - Early account: the control page beat two alternatives at scale (₹314 vs ₹456 vs ₹957 per result).
  - Page conversion stayed flat at ~5.8–6.4% visit → ticket in late Nov. When CPL rose, it was cost per visit (CPM), not the page.
- **Never split a working ad's traffic.**
  - 7 Nov: a split router was put on the control page itself, sending 7 of 8 visitors to new angle pages. The control made 8 tickets on 1/8 of traffic; the 7 new pages together made 1. Removed the same day.
  - Test pages only on NEW ads.
- **Angle pages built (for later tests):**
  - "₹3 Cr+ revenue but still the bottleneck"
  - "If your business stops when your phone stops, you don't own a business"
  - An industry page for manufacturers, distributors and traders
  - "People don't scale. Systems do."
  - "The ERP didn't fix it. The sheets didn't. More managers didn't."
  - Founder authority
  - Owner on why: "if we show only one landing page to all the audience all the time, the message gets diluted and saturated." Idea: match the page to the video's industry/angle on new ads.
- **Later restriction (LP0, owner 16 Nov):** new ads link only to the control page or the filter page. Industry/angle pages only in an explicit, owner-approved test.

### 2.2 Filter page (eligibility bar)
- **Build:**
  - A copy of the control page with a top bar: "Only book if you have ₹25 Lakh+ monthly revenue."
  - A red IMPORTANT box replacing one line.
  - Everything else identical.
  - Before sending traffic, make sure **every tracking/price/date snippet that targets the control page also targets the copy** (pixel events, price rules, timer/UTM pass-through, date rewriter).
- **Test design (21–23 Nov):**
  - Two ad sets, same value bidding, same ₹50L+ callout, same big-business videos, ₹5k each. Only the page differs.
  - Judge at 3 days, confirm at 10.
- **Result:**

| Page | Tickets | Under-₹10L | ₹50L–5 Cr tickets | Cost per ₹50L+ |
|---|---:|---:|---:|---:|
| Filter page | 7 | 17% | 3 | ₹4.1k |
| Normal page | 8 | 25% | 1 | ₹12.9k |

  - The filter lane later ran 3-day at 0% small and ₹3.3k per ₹50L+.
  - The normal-page ad set was paused. The owner said "If the [filter] landing page is performing better, then we should do that." **All new ads go to the filter page.**
- **The filter costs little volume and does not push anyone away in the ad.** The ad never says "not for you"; the page states the bar.

### 2.3 Don't-touch rules
- Never edit in place a page, checkout or tracking snippet that is bringing tickets. Owner: "never ever touch what is working… You should have stopped me." Test on copies with new traffic.
- Never change a running ad's link.
- No link on the page leaves it, except to checkout.
- **Never block anyone at checkout.** Ask monthly turnover there; this is the data source for every quality analysis. The question was switched from annual to monthly mid-stream, so divide older answers by 12.
- Back up before every edit (a page-builder template copy), verify checkout + pixel after publishing, and keep a written undo.
- Text fixes were done by an exact-once text replace inside the page builder's HTML widget, then verified with curl (0 old strings left, all buy buttons intact).

### 2.4 Dates only on the landing page
- Ad copy never has dates. The page shows the dates, rewritten by a small site snippet.
  - Keep the keyword the snippet relies on (here "Zoom") in date strips.
- **25–26 Nov:** the workshop moved from next week to two weeks later, then to 5 days later. Only the two pages needed editing. The fix was verified live the same evening.
- **When the next workshop is far away:**
  - Tickets bought early go cold. Sell mainly in the last ~6–7 days.
  - If you must pause, pause for **under 7 days**: Meta resets learning after a pause of 7+ days. Pausing is better than cutting budgets.
  - Keep small quality lanes running.
  - In the reference case, the owner instead moved the event earlier and kept spending: "We need more and more people."

### 2.5 Honesty edits (replay disclosure, 19 Nov)
- The sessions were scheduled replays, so every "live" claim about the session was removed ("Live on Zoom" → "On Zoom"). Lines describing systems being built stayed.
- A format note was added ("scheduled replay of an earlier live session") plus a recording/content-use note with an opt-out email.
- Over-promises were trimmed ("6 systems built" → "multiple systems"; "BUILD ALL 6 SYSTEMS" → "BUILD MY SYSTEMS"; "systems you build" → "systems shown").
- Real social proof stayed: testimonials and real seat/viewer counts.

### 2.6 Toolkit order bump
- A ~₹240 add-on on the checkout makes the ticket ≈ ₹300–302 vs ≈ ₹60–62.
- **Who takes it:** toolkit buyers skew bigger (27% vs 15% ₹50L+), but only ~4 points less small-business share in the larger later sample.
- **Pitch result:** 19 of 27 program buyers had bought the seat + toolkit. **Keep the bump.** It adds revenue and is a buying signal.

## 3. Landing-page tests (structure view)

- **Run page tests on new traffic only.** Use a split/copy URL on NEW ads. Never change a running ad's link, and never edit the live page that converts.
  - Owner: "never ever touch what is working" applies to landing pages, checkout and tracking too.
- **Evidence:** when the primary page was split live, the primary converted 8 tickets against 1 for seven new pages in one day. The split was taken off the primary.
- **Second-product page test:** 9 ABO ad sets × ₹1k, one per page, judged on day 4 by landing-page views → purchases (LPCR = purchases ÷ landing-page views). Keep the best 2–3 pages, judged by real buyers per page.
- **Judge pages** by tickets per page (referrer or a page-variant parameter), after about 5 days.

## 4. Funnel check: click-test before blaming ads

- **Method:** a headless browser at mobile width (390 px) clicks every step: landing page → CTA → payment link → payment page. Check the price with GST and any redirects.
- **The main funnel was healthy:** page 200 OK, CTA → payment page, split redirect working.
- **The second product had 0 sales from ₹5.4k, 635 clicks and 489 landing-page views. The causes:**
  - **The checkout was branded as the owner's unrelated photography business** (a different logo and seller name), a trust break for business owners.
  - The checkout copy said "weekend workshop" while the page sold a weekday.
  - The sheet sync from that checkout had silently stopped: a real payment was missing from the sheet.
  - A duplicate caching-plugin script threw a JS error (buttons still worked).
  - The first CTA sat below the first mobile screen (y ≈ 1,160 px).
- **Rules from it:**
  - The checkout must carry the same brand as the ad and the page.
  - Re-test the full funnel before restarting ads.
  - Check sheet-sync health before judging any campaign.
  - The normal funnel is about 7–9% of link clicks reaching checkout, and 85–90% of checkout visitors paying. A gap there is a funnel problem, not an ad problem.
- **The geo-restricted second-product relaunch** (one metro, 45 km radius, owners only) spent ₹4.2k a day for about 1 buyer. The owner kept it there to optimise; the product was later stopped.
