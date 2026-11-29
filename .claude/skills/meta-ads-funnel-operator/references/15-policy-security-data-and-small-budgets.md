# Policy, account safety, customer data, pipelines, small budgets and first targets

> The things a new operator needs on day one that the reference account learned outside the ads themselves: Meta's
> rules, keeping the account alive, the law on customer lists, building the ticket pipeline, CAPI, running on a small
> budget, show-up rate, and setting first targets with no history.

**Read this when:** writing hooks that mention money or size, an ad is disapproved or the account is restricted,
setting up access for a team, uploading customer lists, building the lead sheet from nothing, setting up CAPI, the
budget is below 7 × the target cost per ticket, or there is no history to set targets from.

This is practical guidance, not legal advice. Policies change; when in doubt, read Meta's current Advertising
Standards and ask a lawyer about data law.

## Contents

- 1. Meta ad policies that bite this kind of funnel
- 2. Disapprovals, restrictions and banned assets
- 3. Account security and access
- 4. Customer data and the law (India)
- 5. Building the lead-sheet pipeline from nothing
- 6. Conversions API (CAPI), step by step
- 7. Running on a small budget (below 7 × target cost per ticket)
- 8. Show-up rate: the KPI between tickets and buyers
- 9. Setting first targets with no history

---

## 1. Meta ad policies that bite this kind of funnel

- **Personal attributes.** Ads must not assert or imply that they know the viewer's personal characteristics,
  including financial status ("Are you in debt?", "You earn under ₹50k"). Size callouts written as **who the event is
  for** ("for owners of businesses doing ₹10 lakh+/month") ran fine in the reference account. Second-person lines about
  the viewer's money ("your turnover is…") are the riskiest form; if one is disapproved, rewrite it as a "for owners
  of…" callout in a **new** ad.
- **Income, results and guarantees.** No "earn ₹X", "double your business", "90% automatic", no unrealistic outcomes.
  These break both the copy rules (`08-creative-system.md` §1.15) and Meta's misleading-claims standards.
- **Honesty.** Don't call a replay "live". Testimonials must be real customers who agreed in writing; a UGC presenter
  never pretends to be a customer.
- **Page match.** The landing page must show the same offer and price as the ad, a privacy policy, contact details and
  a working checkout. Dead ends and bait-and-switch pages lead to rejections and low quality rankings.
- **Special ad categories.** If an offer touches credit, loans, employment, housing or social issues, the campaign
  must declare the category (targeting options become limited). A business-education workshop normally does not.

## 2. Disapprovals, restrictions and banned assets

- **Disapproved ad:** read the exact reason in Account Quality. Fix it by creating a **new** ad (creatives cannot be
  edited in place, and editing live ads resets learning). Request one review if you believe the decision is wrong.
- **Restricted ad account or profile:** use Account Quality → request review, with ID verification if asked. Keep a
  record of what ran. **Never open new accounts or pages to get around a restriction:** circumventing enforcement can
  get the whole Business Manager disabled.
- **Banned page:** record it in `RULEBOOK.md` and build every new ad on a healthy page. In the reference account, every
  new ad on a banned page failed with error 1885260 ("content blocked by our security systems").
- **Delivery checks every morning:** the account spend limit, the payment method (keep a backup card), and
  disapprovals. In the reference account, one spend-limit stop cost about 14 hours of delivery.

## 3. Account security and access

- Two-factor authentication on every admin's Facebook profile.
- At least **two admins** on the Business Manager (owner + one trusted person), so one locked profile never locks the
  business out.
- The ad account, pixel/dataset, page and Instagram account are **owned by your Business Manager**, not by a staff
  member's personal profile. Agencies and operators get partner or role access, never a shared login.
- Remove ex-staff the day they leave. Review access monthly.
- AI/operator tools connect through the official sign-in (the Meta Ads connector), which can be revoked. Website access
  uses a revocable application password; payment-gateway keys sit in a secret store. **No password, key or webhook URL
  ever goes in chat, a sheet, a repo or a shared document.**

## 4. Customer data and the law (India)

- India's **Digital Personal Data Protection Act, 2023** (and its Rules) expects a clear notice and consent for using
  personal data. Say on the checkout and in the privacy policy that contact details may be used to show or **exclude**
  ads on platforms such as Meta.
- Upload customer lists **hashed** (the Meta tools hash emails and phones), use them only for the stated purpose, and
  remove a person from your lists when they ask to be deleted.
- Meta's custom audience terms require that you have the right to use the data you upload.
- Keep personal data out of chats, reports, repos and shared docs. Read it into a local file, match it there, and
  delete the file afterwards (rule B-PII).
- Testimonial consent is written and can be withdrawn. If it is withdrawn, pause every ad with that person at once
  (`08-creative-system.md` §1.16).

## 5. Building the lead-sheet pipeline from nothing

The lead sheet is the truth for every decision (`01-tracking-and-data-truth.md`). A minimal pipeline:

1. **Carry the UTMs into the checkout.** The landing page passes `utm_*` (and `fbclid`) from the ad URL into the
   checkout link or hidden fields (snippet in `01-tracking-and-data-truth.md` §2.4).
2. **Payment captured → webhook.** The payment gateway sends a "payment captured" webhook to an automation tool (Pabbly,
   Zapier, Make or your own small server).
3. **Append one row per ticket:** timestamp, payment ID, amount, product, qualifier answer, business type,
   utm_source / medium / campaign / term / content / placement, fbclid. Email and phone go in **private columns** that
   reports never read.
4. **Every payment route gets its own feed** (a second platform, payment links, bank transfers entered by the team).
5. **Test it** with a real order through an ad-style URL, then refund it. Confirm the row, the UTMs and the qualifier.
6. **Back it up:** a scheduled sweep compares the gateway's captured payments with the sheet and adds missing rows. Alert
   if no rows arrive for 2 hours while ads are spending (the reference account lost tickets to a sheet-permission
   error and to a payment connector that was down for days).

## 6. Conversions API (CAPI), step by step

1. Prefer your platform's **native Meta integration** (website/checkout plugin, the checkout platform's Meta
   connection, or the automation tool's "Meta Conversions API" action) over custom code.
2. Send **Purchase** server-side with the **same event_id** as the browser pixel event, so Meta deduplicates the pair.
3. Include value and currency, hashed email and phone, the `fbp` and `fbc` cookies, client IP and user agent, and
   the event source URL.
4. Check Events Manager: the browser and server events show as **deduplicated**, and Event Match Quality is good
   (aim for 6+).
5. Keep **one** Purchase sender per channel. Never send real program revenue as the Purchase value for optimisation
   (`04-optimisation-signals-and-value.md`).
6. Use the Test Events tool, never the live thank-you page, to test (a visit fires a real Purchase).

## 7. Running on a small budget (below 7 × target cost per ticket)

These are rules of thumb; the reference account always had enough budget, so treat them as a careful start.

- **One campaign, one ad set, 4–6 genuinely different videos, Purchase optimisation, open targeting.** No lanes, no
  separate retargeting, no tests beside it, until the budget grows.
- Aim for a daily budget of at least **~3 × the target cost per ticket**, so the ad set gets a few tickets a week.
  Expect "learning limited" and accept it.
- Judge on **7 days and ≥ 10 tickets**, never on 3 days.
- Do not switch to a cheaper, higher-funnel event (landing-page views, link clicks): in the reference account a
  page-view-style optimisation bought junk traffic with 0 tickets.
- Grow by **+20% per 72 h** on passing weeks. Add a second ad set only when the first one is at 7 × cost per ticket.

## 8. Show-up rate: the KPI between tickets and buyers

- Program buyers come only from people who **attend the pitch**. Track tickets → joined day 1 → present at the pitch
  → program buyers, per workshop and, where possible, per ad set (carry utm_content into the attendance list).
- Falling show-up with steady tickets is a reminder or date problem, not an ads problem. Fix reminders, the WhatsApp
  sequence and the date gap before cutting ads.
- The reference account ran a tiny retargeting ad set (≈ ₹500/day) shown only to ticket buyers, to lift attendance.
- Tickets bought far before the event go cold: sell mainly in the last 6–7 days before it
  (`09-landing-pages-and-checkout.md` §2.4).

## 9. Setting first targets with no history

- **Break-even cost per ticket = money received per program buyer × ticket-to-buyer rate.**
  - Example: ₹1,00,000 received per buyer × 3% = ₹3,000 per ticket at break-even on ad spend.
  - For a 3× return on ad spend, divide by 3 → about ₹1,000 per ticket.
- Use a cautious **2–3% ticket-to-buyer rate** until the first pitch is traced. The reference account converted
  about 5% of a pitch cohort (28 buyers from 552 tickets) and received about ₹1L per buyer on average.
- **Daily budget = tickets wanted per day × target cost per ticket.** Then check it against 7 × cost per ticket per
  ad set (`02-account-structure-andromeda.md` §1.5) and use §7 above if it falls short.
- After the first pitch, replace every guess with your own numbers in `RULEBOOK.md`, and calibrate the bands
  (`07-quality-and-buyer-economics.md` §2).
