# Tracking and data truth: the lead sheet, matching, metrics, pixel code

> Why your own lead sheet decides every number, how tickets are matched to ads, how metrics are computed, and the page snippets that make it work.

**Read this when:** computing cost per ticket or quality, reconciling the pixel with real tickets, fixing missing tickets, or installing the value / matching / UTM snippets.

Numbers are from one reference account (an Indian paid-workshop funnel, Oct–Nov 2026, ₹51–₹99 ticket, high-ticket program pitched at the end). Treat them as benchmarks to calibrate against, not as targets. Your owner's `RULEBOOK.md` overrides anything here.

## Contents

- 1. Tracking and data truth
  - 1.1 Why the lead sheet is the source of truth
  - 1.2 Matching tickets to ads
  - 1.3 Gateway cross-check and backfilling missing rows
  - 1.4 Metrics (compute with scripts, never by hand)
  - 1.5 Turnover answers: units, junk, parsing
  - 1.6 Pixel counts and reconciliation
  - 1.7 Time zones and platform split
- 2. Page snippets: value, external checkout, matching, UTM pass-through
  - 2.1 Purchase value snippet and the double-Purchase check
  - 2.2 External checkout or booking: fire the event on your own domain
  - 2.3 Advanced matching snippet (pay page + thank-you page)
  - 2.4 UTM pass-through to an external checkout
  - 2.5 Browser-agent safety rules (for any of these prompts)

---

## 1. Tracking and data truth

### 1.1 Why the lead sheet is the source of truth
- **Meta's purchase count is not the lead count.**
  - It misses blocked browsers, in-app browsers and closed tabs (about 1 in 4 qualifying events lost).
  - It counts across products.
  - It reports browser+server pairs.
  - It attributes by its own window.
- **Rule:** tickets, CPL and "which ad sold" come from the **lead sheet** that the checkout writes (one row per payment). The payment gateway is the cross-check. Meta is only a cross-check of the cross-check.
  - Owner: "Razorpay/pixel = cross-check only; the sheet wins."
- **Read only the columns you need:** timestamp, amount, GST, utm_source/medium/campaign/term/content, business type, turnover. **Never read the name/phone/email columns**, and read explicit ranges that skip them.
  - If you read one by accident, say so, don't store it and don't use it.
- **Keep one sheet tab per product** (2-day ticket vs 3-hour ticket here), and never mix them in one CPL.
- **Program buyers** come from the finance/sales sheet. Match them to ticket buyers locally by **hashed** phone or email, and never print names, phones or emails.

### 1.2 Matching tickets to ads
- **Ticket → ad set by `utm_term`** (through the code map). **Ticket → ad by `utm_content`.**
- **Blank or unknown UTMs are their own bucket.** Never drop them silently.
- **Payments from other products or business lines are never results.**
  - Filter by product description and amount.
  - Here: the other business's orders had the description "Order NNNNN" and odd amounts.
  - **Match ticket amounts by range, not exact paise**, because fees vary by payment method (card and UPI fees differ by a rupee or two). The ranges used were ~₹59–75 for a ₹51+GST ticket, ₹110–125 for ₹99+GST, and ₹290–370 for ticket + bump.
- **Skip test payments** (utm_campaign containing TEST) and anything not captured.
- **Ad-level spend join:** match utm_content `CODE_TOKEN` to the ad whose ad set is CODE and whose name contains TOKEN, longest match first. List ads that have spend and no ticket separately; this feeds the starved-ads check.
- **Winner sheet after every program sale:** trace each program buyer to their ticket's utm_content. Record it in a "program buyers by ad" tab and an "all winning ads" tab, then add the buyer to the exclusion upload.

### 1.3 Gateway cross-check and backfilling missing rows
- **Every run, pull the day's payments from the gateway, paged** (`count=100`, skip until fewer than 100 come back), into a local `all_payments.jsonl` de-duplicated by payment ID.
- **Derive ticket rows with no personal data** (id, IST date and time, amount, bump, UTMs, business type, monthly turnover, band, low-fit flag), plus attempts vs captured per day. Flag a payment-failure rate above 25%.
- **Backfill procedure when the sheet misses rows:**
  1. Take the last sheet timestamp.
  2. Select gateway payments that are captured, in the ticket amount ranges, after that timestamp, not already in a written-IDs ledger, and not test payments.
  3. Build rows in the sheet's exact column order and time format (`DD/MM/YYYY h:mm:ss AM`, IST).
  4. Append them, then add the IDs to the ledger.
  5. Print only the non-personal columns.
- **Know your normal gap** between platform purchases and backend tickets (the reference pixel missed ~25–30%), and **flag a move of more than 10 points** from it, plus any result with no UTMs.

### 1.4 Metrics (compute with scripts, never by hand)

| Metric | Formula |
|---|---|
| CPL / cost per ticket | Meta spend ÷ sheet tickets |
| Composition | count and % per band, **% of answered**; blanks/junk counted separately |
| u | under-₹10L ÷ answered |
| Target share Q | ₹50L–5 Cr ÷ answered |
| Cost per qualified ticket | spend ÷ tickets in the band (₹10L+ or ₹50L–5 Cr) |
| Est. program sales per 100 tickets | 2.6·u + 8.0·(1−u) (buy rates %: under ₹10L 2.6, everyone else ≈ 8) |
| Est. cost per program sale | cost per ticket ÷ ((2.6·u + 8.0·(1−u))/100) |

- **The buy-rate table behind this** came from 508 workshop attendees joined to 24 program buyers:
  - under ₹10L 2.6%;
  - ₹10–50L 6.0%;
  - ₹50L–1 Cr 11.1%;
  - ₹1–2.5 Cr 17.4% (the best band);
  - ₹2.5–5 Cr 9.1%;
  - ₹5 Cr+ 0 of 19.

  Trust a table like this at about 300 answered leads and about 20 buyers; until then mark it provisional. Re-fit it weekly (Thursday here) and whenever price, offer or page changes.
- **Under-₹10L buyers were one-third of all program buyers only because they are so numerous.** Their buy rate is a third of the middle bands'.
- **Owner rule: never give a CPL without its composition.** "When I ask you for the CPL, always give me the audience composition with that." Show:
  - under ₹10L / ₹10–50L / ₹50L–5 Cr / ₹5 Cr+ (count and % of answered);
  - blanks/junk;
  - u against the ceiling (30% here).
- **Keep test used for decisions:** ≥ 3 tickets, cost per ticket ≤ ₹1,000, and ≥ 70% ₹10L+ of answered.
  - Judge on the last **3 and 7 complete days**, never today alone.
  - Look at program buyers first.

### 1.5 Turnover answers: units, junk, parsing
- **Monthly vs annual:** checkout asked annual until a known cutover time, then monthly.
  - Hard-code the cutover timestamp.
  - Before it, divide by 12 unless the text says "month".
  - After it, divide by 12 only if the text says "year/annual/pa".
  - *Why:* reading annual figures as monthly makes quality look about 12× better than it is.
- **Parser rules:**
  - Handle "10 lakh", "10L", "1 cr", "2.5 crore", "25,00,000", "1-2 cr" (a range takes the average and shares the unit), and "50k".
  - Strip fillers (approx, around, per month, ₹, rs, turnover).
  - **A bare number under 1,000 with no unit (5, 10, 25, 100, 0) = unknown.**
  - **Leftover words (addresses, company names) = unknown.**
  - Report unknown as its own count. Shares are always of answered.
- **Yardsticks need the same units:**
  - The pre-ban baseline came from a post-workshop form that asked monthly turnover: 58% / 19% / 20% / 4%.
  - The older lead-sheet column was annual. Never compare across them unconverted.
  - Form-fillers skew better than ticket buyers: 63% vs 78% under ₹10L in the same period.

### 1.6 Pixel counts and reconciliation
- **Read dataset stats with `event_source` / `WEB_ONLY`, or halve the paired counts.** A raw "28 QualifiedPurchase" was really 14.
- **Every night, compare expected vs fired:**
  - expected Qualified10L = tickets at ₹10L–5 Cr that aren't low-fit;
  - expected QualifiedPurchase = tickets at ₹50L–5 Cr;
  - fired = browser-side counts.
  - Normal: 8–9 of 10. Flag only several misses in a row.
  - Also confirm that no out-of-band events fire after a rule change (e.g. no ₹5 Cr+ events after the cap).
- **Report daily:**
  - Purchase / Qualified10L / QualifiedPurchase browser counts;
  - each custom conversion count;
  - the % of budget on qualified-event ad sets.
- No test payment is needed if the event already matched every qualifying buyer in a window.

### 1.7 Time zones and platform split
- **Use IST for everything.** Convert gateway epoch timestamps to IST before bucketing days.
  - Use `date_preset=today` (account timezone) for intraday pulls.
  - Take times from system clocks or logs, never from memory. Wrong times in reports were a real error.
- **Meta's hourly pixel buckets are in UTC−8,** so an IST hour bucket starts at :30.
- **Never judge a day before evening.** Here 43% of tickets arrived before 10 AM, but CPL swings all day. Today-only numbers are information only.
- **Facebook vs Instagram:** utm_source says "facebook" for both apps, and Instagram's in-app browser often reports m.facebook.com as the referrer.
  - Use the `fbclid` prefix instead: `PA…` = Instagram, `Iw…` = Facebook.
  - Then add `utm_placement={{site_source_name}}`.
  - Here the two apps had the same quality (24% ₹50L–5 Cr, 49% under ₹10L each).
- **Festival weeks roughly double CPM.** Don't cut winners on CPM alone that week; judge on cost per sale.

## 2. Page snippets: value, external checkout, matching, UTM pass-through

### 2.1 Purchase value snippet and the double-Purchase check
- **Install the value snippet on the thank-you page header** (logic in `00-day-one-setup.md` §3.4). Then set the old empty-value Purchase snippet to inactive. Undo: the reverse.
- **Read-only browser check prompt:**
  - List every snippet on the thank-you page (number, name, active, location).
  - Copy the lines that send Purchase, value and currency, and any Qualified10L/QualifiedPurchase lines.
  - Confirm they read turnover from sessionStorage.
  - **Confirm exactly ONE active Purchase sender.**
  - Open the thank-you page and list the events that fire. Change nothing.
- **Watch for doubled Purchases:** if pixel Purchases are about 2× gateway tickets, an old sender is still active.

Core of the value snippet (pixel base code omitted):
```js
var q=new URLSearchParams(location.search);
var tx=q.get('razorpay_payment_id')||q.get('payment_id')||q.get('order_id')||'';
var key='p_'+'<PIXEL_ID>'+'_'+(tx||'thankyou'); var now=Date.now();
try{var seen=+localStorage.getItem(key)||0; if(seen&&(tx||now-seen<43200000))return; localStorage.setItem(key,now);}catch(e){}
var d=null; try{d=JSON.parse(sessionStorage.getItem('<turnover_key>')||'null');}catch(e){}
var value=50,band='unknown';
if(d&&d.t&&now-d.at<3600000){ var t=+d.t, biz=String(d.b||'').toLowerCase();
  if(/<lowfit regex>/.test(biz)){value=20;band='low_fit';}
  else if(t<1e6){value=20;band='under_10l';} else if(t<5e6){value=99;band='10l_50l';}
  else if(t<1e7){value=1000;band='50l_1cr';} else if(t<2.5e7){value=1500;band='1cr_2_5cr';}
  else if(t<5e7){value=800;band='2_5cr_5cr';} else {value=20;band='5cr_plus';} }
var data={value:value,currency:'INR',turnover_band:band};
fbq('trackSingle','<PIXEL_ID>','Purchase',data, tx?{eventID:'p_'+tx}:undefined);
if(/^(10l_50l|50l_1cr|1cr_2_5cr|2_5cr_5cr)$/.test(band))
  fbq('trackSingle','<PIXEL_ID>','Qualified10L',data, tx?{eventID:'q10_'+tx}:undefined);
```

### 2.2 External checkout or booking: fire the event on your own domain
1. Create a thank-you page on your domain (e.g. `/3h-thankyou/`) with the same message and community link that the external tool showed.
2. Add a footer snippet on that page only. It:
   - waits until `fbq` exists;
   - reads `order_id`/`payment_id` from the URL;
   - de-duplicates with a sessionStorage key;
   - sends `trackSingle(<PIXEL_ID>, 'Purchase', {value: <price>, currency:'INR', content_name, content_category}, {eventID: <prefix>+tx})`.
3. Add the snippet's key to the caching plugin's delay-JS exclusions, then clear the cache.
4. In the external tool, set "redirect after successful payment" to that page, with `?order_id={order_id}` if the tool supports it. Change only this offering.
5. Test with `?order_id=TEST1` in Events Manager test events, then make one real payment.
6. Record the go-live time.

- **The same method works for call bookings:** fire the standard `Schedule` event with value = the booking fee on the booking-confirmation page.
  - *Why (data):* VSL ads optimised for page visits brought 3,348 cheap visitors and 0 bookings. Optimise for the event you actually want, and make sure it fires.

### 2.3 Advanced matching snippet (pay page + thank-you page)
- **Pay page footer:** on change, click and submit, read the email/phone/first-name inputs and normalise them (lowercase email; phone digits only; add 91 to 10-digit numbers; replace a leading 0 with 91). Save them to sessionStorage as `{em, ph, fn, at}`.
- **Thank-you page:** replace `fbq('init','<PIXEL_ID>')` with an init that passes `{em, ph, fn, country:'in'}` when the saved data is under 1 hour old. Leave every other line alone.
- **Order:** the init snippet runs first (lowest priority number). Add the session key and `fbevents.js` to the delay-JS exclusions.
- **Test:** Test events shows "Advanced matching parameters: Email, Phone".
  - If they are missing, check `sessionStorage.getItem('<key>')` in the console. `null` means the form fields have unusual names; inspect them and adjust the selectors.
- **Privacy:** the data stays in the buyer's own browser for the session and is hashed by the pixel. Nothing is stored server-side.

### 2.4 UTM pass-through to an external checkout
- **The page had a UTM script bound to a CSS class that no button carried.**
- **Fix:** a site-wide footer snippet that acts only on the chosen path. It:
  - adds the pixel PageView (`init` + `trackSingle`) without touching existing pixels;
  - appends `location.search` to every `a[href*="<checkout-domain>/checkout/"]` that lacks `utm_`;
  - re-runs at DOM-ready, 1.5 s and 4 s, because page builders render buttons late.
- **Test with fake UTMs on two different buttons** and read the checkout URL query. Never pay.
- **Never remove or change existing pixels or snippets; only add.**

### 2.5 Browser-agent safety rules (for any of these prompts)
- Work in a **new tab**.
- Touch only the named page or snippet.
- Never type passwords; stop if asked to log in.
- Never pay or submit.
- Never publish drafts.
- Stop and report anything that differs from the steps.
- Report what changed (old → new) with screenshots, and never show personal data.
