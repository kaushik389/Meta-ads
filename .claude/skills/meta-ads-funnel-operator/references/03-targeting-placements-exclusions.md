# Targeting, placements and exclusions

> Read before creating ANY ad set or touching an audience. This is the single most expensive area to get
> wrong: one narrow-targeting week nearly tripled CPM on the reference account and it never fully recovered.

## Contents

- 1. The default prospecting ad set (copy this)
- 2. Why open targeting wins (Andromeda)
- 3. The narrow-targeting disaster (never repeat)
- 4. When (if ever) to narrow
- 5. Placements
- 6. Exclusions
  - Exclude (on every prospecting ad set)
  - NEVER exclude
  - How exclusions are maintained (do it without touching ad sets)
- 7. Retargeting
- 8. Lookalikes
- 9. Geography and age
- 10. Pre-flight targeting checklist

---

## 1. The default prospecting ad set (copy this)

| Setting | Value | Why |
|---|---|---|
| Location | Your country only (e.g. India), people living in / recently in | Ticket buyers outside your market don't attend or buy |
| Age | Your buyer's real floor to 65, **hard** (reference: 30–65) | Below ~28 the reference account got students and job-seekers, not owners |
| Advantage+ audience | **OFF** only when you need a hard age floor above 25 (Meta caps the hard floor at 25 when it is ON) | Otherwise Meta treats your age as a suggestion and delivers to 18–24 |
| Gender | All | Never restrict unless the offer is gender-specific |
| Detailed targeting | **None.** No job titles, no interests, no behaviours, no "must also match" groups | The creative picks the audience; narrowing only raises CPM |
| Custom audiences (include) | None for prospecting | Inclusion = retargeting, which is a separate ad set |
| Custom audiences (exclude) | Program buyers (all sources), photography/other-business payers if any, low-fit lists | Section 6 |
| Placements | Feeds, Stories, Reels, Explore, (WhatsApp Status) — section 5 | Junk placements took 16% of spend with 0 sales |
| Optimisation | Website Purchase on the ticket (volume lane) | See `04-optimisation-signals-and-value.md` |
| Attribution | 7-day click | Matches how ticket buyers behave; keep it constant so numbers compare |
| Budget | Campaign budget (CBO) ≥ 7 × your cost per ticket per day | Below that the ad set never exits learning |
| Start | Next 00:00 in the account time zone, set at creation | Start time cannot be edited later |

## 2. Why open targeting wins (Andromeda)

Meta's current delivery system (Andromeda) matches each person to the creative most likely to make them act.
It needs two things from you: a **broad pool of people** and **many genuinely different creatives**. The creative,
its first 3 seconds, the on-screen callout ("₹50 lakh+/month business owners ke liye") and the landing page do
the filtering. Detailed targeting fights the system: it shrinks the pool, raises the price of every impression,
and stops Meta from finding the buyers your filters didn't predict.

Proof from the reference account's own history (July–Sep winning set-up, ₹4.31L spend, 1,016 purchases,
₹382 CPM): country only, age 25–65, Advantage+ audience ON, no interests, no titles, Advantage+ placements,
Purchase optimisation, 7-day click, CBO. Interest stacks and lookalikes both lost to broad in July.

The trade-off is real: broad brings more small buyers (61–63% under the quality line when the account went
narrow). You fix quality with **creative, landing-page qualifiers, value signals and exclusions** — never with
narrow targeting. See `07-quality-and-buyer-economics.md`.

## 3. The narrow-targeting disaster (never repeat)

Mid-October the account paused broad ad sets and moved almost all spend to: owner/CEO titles OR small-business
owners AND (must also match) 8–9 industry interests, age 30–60, Advantage+ audience off, only 3 placements.
Later the main ad sets were also switched to a rare "qualified buyer" event.

| Period | Targeting | CPM | Cost per ticket |
|---|---|---:|---:|
| Jul | broad | ₹413 | ₹461 |
| Sep | broad | ₹418 | ₹699 |
| 12–18 Oct | broad | ₹400 | ₹811 |
| **19–25 Oct** | **narrow titles AND industries** | **₹1,087** | **₹1,371** |
| 2–5 Nov | narrow + rare event | ₹1,336 | ₹1,525 |

- Same week, same placement: broad Instagram Reels ₹293–354 CPM vs narrow ₹1,033.
- Good ads "looked fatigued" (CPM doubled, results fell) — but their frequency was 1.0–1.35 and CTR held. It was
  the audience, not the creative. **Never call an ad fatigued without frequency > 3 and CTR falling.**
- An ad judged on a narrow audience has **not been judged**. Relaunch it on the open set-up before calling it a loser.
- The real failure: the operator knew narrow costs more and **did not warn the owner in writing first.**

**Rule:** any change that shrinks the audience or the optimisation signal must come with a one-line written
warning of its expected CPM / delivery / learning cost, BEFORE it is made, and needs the owner's explicit yes.

## 4. When (if ever) to narrow

- Only as a separate **test** ad set beside the open ones, with the owner's OK and the written CPM warning.
- At most ONE simple OR-group of broad interests (e.g. "Entrepreneurship OR Small business owners"). Never two
  AND groups. Never job titles AND industries.
- Geography narrowing only where the product is physically local (an offline event, a city-only workshop, a
  factory visit) — e.g. a city-only 3-hour offline workshop.
- Interest **exclusions** are fine (e.g. excluding a profession you can't serve); interest **inclusions** are not.

## 5. Placements

| Keep | Remove (prospecting) | Why removed |
|---|---|---|
| Facebook Feed, Profile Feed | In-stream video | Bought cheap views of long videos, 0 tickets |
| Facebook Stories, Facebook Reels | Audience Network | Junk clicks |
| Instagram Feed (stream), Profile Feed, Explore home | Threads, Marketplace, Search results | 0 tickets |
| Instagram Stories, Instagram Reels | Reels overlay (ads on reels) | 16% of a test campaign's spend went to these, 75% of its page views, **0 tickets** |
| WhatsApp Status (where offered) | Right column | Low intent |

- This is the reference account's final placement rule (7 Nov): broad placements, junk off. In Ads Manager that is Advantage+ placements with the right-hand column removed.
- Never restrict to 3 placements (FB Feed + IG Feed + FB Reels) — that was part of the narrow-era cost blow-up.
- Use **placement asset customisation** so the 9:16 reel version serves Stories/Reels/Status and the 1:1 (or
  4:5) feed version serves feeds — inside ONE ad. Never two ads for one video. Mechanics in
  `12-meta-ads-mcp-mechanics.md`.

## 6. Exclusions

### Exclude (on every prospecting ad set)
1. **Every high-ticket program buyer**, whatever the payment route (gateway token, full fee, EMI platform,
   bank transfer). They already bought; showing them ticket ads wastes money and annoys your best customers —
   including the people who gave you testimonials ("buyers / testimonial givers must never see our ads").
2. A **pixel audience of people who reached the program thank-you page** (180 days) — catches buyers automatically.
3. **Other-business payers** if one payment account serves two businesses (e.g. a photography funnel on the
   same gateway) and their lookalike as an exclusion if they are a large, clearly wrong population.
4. Professions you cannot serve (the reference account excluded photographers and CAs) — but check the data:
   coaches/consultants were first excluded, then found to buy ("Coaches are good mindset people. They buy").
   High-earning members of an excluded group can be kept if the owner wants them.

### NEVER exclude
- **Ticket buyers / registrants.** "They might register again and again until they buy." Many buyers register
  2–3 times across workshops before buying the program. Excluding registrants kills your best warm pool.
- People because their payment failed, or because one day looked bad.
- Anyone at checkout. "Never block anyone at checkout" — quality comes from creative, signal and exclusions.

### How exclusions are maintained (do it without touching ad sets)
- Keep ONE backend customer list (e.g. "Exclude | buyers + low fit") that is already excluded on every ad set.
  Add new people to the LIST — never edit ad set targeting to add a new exclusion (that is a significant edit
  and restarts learning on every ad set you touch; a planned "add exclusion to all ad sets" would have reset
  six ad sets at once).
- Automate it: payment webhook → automation tool (Pabbly/Zapier/Make) → "Add user to custom audience", filtered
  by amount (≥ your program token amount, e.g. > ₹4,899.99 to catch discounted tokens) and by the payment page
  or description (so other products on the same gateway don't leak in). Add a second path for payments that
  don't pass through the gateway (EMI platforms, other checkouts): a webhook you can POST {email, phone} to.
- Weekly: re-post the full client master list (new rows) — Meta only matches people whose Facebook/Instagram
  uses the same email/phone they paid with (~60–70% match), and uploads take a few hours.
- Leaks you cannot close: organic shares/tags of a testimonial video; people who use a different email/phone on
  Meta. Ask the owner for a second email/phone of testimonial givers who still see ads.
- Never add a ticket buyer to the program-buyer list (it happened once — a ticket buyer was added by mistake and
  had to be removed).
- Check exclusion lists belong to THIS ad account (a list from a sister account fails silently or errors
  "custom audience not available").
- Retire exclusion audiences that start catching your own buyers (a website-visitor exclusion built on a domain
  that later hosted the reference account's own checkout hid real buyers for weeks).

## 7. Retargeting

- One small retargeting ad set (e.g. ₹1.5–2k/day): landing-page + checkout visitors 14 days, excluding buyers.
- It is the **only** place a proven video may run a second time (zero-duplicates rule exception).
- Founder "you keep ignoring this invitation" style short videos (40–45 s) work here.
- Never let retargeting become the main lane; it lives off prospecting.

## 8. Lookalikes

- Plain or filtered lookalikes for **prospecting failed** on the reference account: a 1% lookalike of ₹50L+ buyers
  AND owner titles spent ₹6k for 2 tickets, 0 qualified; a value lookalike brought 65% small buyers.
- Use lookalikes only as **exclusions** of large wrong populations (e.g. a 1% lookalike of a photographer
  database you want to keep out).

## 9. Geography and age

- Country only. Never outside your market. Never under 25 (reference: hard 30).
- City-level only for physically local products.
- If you raise the age floor above 25 you must turn Advantage+ audience OFF (or Meta will use it as a suggestion).

## 10. Pre-flight targeting checklist
- [ ] Country only; hard age floor as agreed; all genders
- [ ] No titles / interests / AND groups (or: owner OK + written CPM warning + it is a separate test)
- [ ] Placements = feeds, stories, reels, explore, (status); in-stream / AN / Threads / Marketplace / Search / overlay off
- [ ] Exclusions = buyer list(s) + thank-you pixel audience (+ other-business lists); NO ticket buyers
- [ ] All exclusion lists belong to this ad account
- [ ] Not the same audience + same product as another live ad set (self-competition) unless it is an approved lane
