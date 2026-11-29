# Launch spec: <short name>

Fill this in, run the guard (`references/05-launch-protocol-and-guard.md`), show it to the owner, and build only
after their yes. Keep the filled spec: if a draft is lost, you rebuild from it.

| Field | Value |
|---|---|
| Owner approval | "<owner's exact words>", <date, time> |
| Guard verdict | PASS / WARN (rule ID, reason, owner's OK) / BLOCK (do not build) |
| Campaign | new or existing (name + ID); objective Sales; campaign budget ₹<amount>/day (≥ 7 × target cost per ticket) |
| Ad set name | `<LANE> \| Open <age range> \| <event> \| <n> videos` |
| Start time | next 00:00 <time zone>, set at creation (it cannot be edited later) |
| Targeting | <country>; age <floor>–<max> hard; no interests, titles or AND groups; Advantage+ audience <on/off> |
| Placements | Feed, Stories, Reels, Explore (+ WhatsApp Status); in-stream, Audience Network, Threads, Marketplace, Search, Reels overlay off; reel 9:16 + feed 4:5 placement-customised where both files exist |
| Exclusions | program-buyer list(s); thank-you-page buyer audience; other-business payers; never ticket registrants |
| Optimisation | Purchase / <qualified custom event> / highest value |
| Landing page | control page or filter page (new ads only; never change a running ad's link) |
| UTMs | `utm_source=facebook&utm_medium=paid&utm_campaign=<CAMPAIGN>&utm_term=<UNIQUE_ADSET>&utm_content=<UNIQUE_AD>&utm_placement={{site_source_name}}` |
| Funding | which budgets go down to pay for it (new spend is funded by cuts; Meta can overspend up to ~75% on a day) |
| Judge on | <date> (3 full days) and <date> (7 days / one pitch cycle). Pass bar: <cost per ticket, small-band share, buyers> |

## Ads

| # | Ad name (= utm_content) | Video file | Length (s) | Person / angle | Hook line (unique) | Max transcript overlap with any live ad | Copy opening line | Headline | Description |
|---:|---|---|---:|---|---|---:|---|---|---|
| 1 | | | | | | % | | | |

## Pre-flight (all must be ticked)

- [ ] Duplicate scan done: every active ad listed; no video live anywhere else (name, file, length; same person →
      transcript overlap < 50%). Result: "Duplicates: 0".
- [ ] Every video is 45–85 s (or the owner approved the exception in writing).
- [ ] Copy has no dates, days, times, "live" (unless truly live), guarantees, income numbers or fake urgency; the size
      callout is in the first line; every ad has a different hook.
- [ ] Nothing is being added to a running ad set (performing, learning or just out of learning).
- [ ] Nothing that brought tickets in the last 3 days is paused, moved or changed.
- [ ] Any raise is ≤ +20%, ≥ 72 h after the last change, on an ad set out of learning.
- [ ] Ad set budget ≥ 7 × cost per ticket.
- [ ] The target page has the pixel, the price/date snippets and UTM pass-through, verified after publishing.
- [ ] Separate offers are not mixed (price and offer name match the page).

## After publishing

- Read back: status, start time, budget, targeting, event, exclusions, URL and UTMs of every ad.
- Re-scan for duplicates and report "Duplicates: 0".
- Log every object in `changes-log.csv` with its undo step, and add the launch to today's day log.
- Put the judging dates in the day log's "Experiments running" table.
