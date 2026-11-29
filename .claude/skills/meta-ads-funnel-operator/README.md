# Meta Ads Funnel Operator: install and first-day guide

This skill gives Claude a complete operating system for running Meta (Facebook + Instagram) ads for a
**paid workshop / webinar funnel that sells a high-ticket program**: a ₹51–₹299 ticket, then a workshop, then a pitch.
It was distilled from a real Indian ad account spending ₹1 lakh+ a day: every rule, every number and every expensive
mistake, with the "why" behind each one. All account IDs, people, links and secrets have been removed.

## What's inside

| Part | What it does |
|---|---|
| `SKILL.md` | The 15 laws, default numbers, which reference to read when, and how to report |
| `references/00` | Day-one interview, go / no-go checklist, account and pixel setup, the first 14 days |
| `references/01` | The lead sheet as the source of truth, matching tickets to ads, metrics, page snippets |
| `references/02` | Account structure (Andromeda era), test batches, graduation, starved ads |
| `references/03` | Targeting, placements, exclusions, retargeting, lookalikes |
| `references/04` | Purchase vs "qualified" events vs value bidding; pixel health |
| `references/05` | The launch protocol and the 28-point pre-flight guard |
| `references/06` | Decision rules: keep, raise, cut, pause, stop, undo; scaling history |
| `references/07` | Buyer quality and economics: bands, buying rates, quality ceiling, ROI formulas |
| `references/08` | Creative system: length, hooks, scripts, formats, editing, UGC, testimonials, copy, fatigue, briefs |
| `references/09` | Landing pages, filter page, checkout, dates, order bump |
| `references/10` | Daily rhythm: runs, nightly audit, reports, creative pickup, pitch night |
| `references/11` | The mistakes ledger (43 costly mistakes in one table, then every dated incident) |
| `references/12` | Meta Ads MCP / API mechanics and error codes |
| `references/13` | Working with the business owner: permissions, voice instructions, saving rules |
| `references/14` | Benchmarks from the reference account |
| `references/15` | Ad policy, account security, customer-data law, building the ticket pipeline, CAPI, small budgets, show-up rate, first targets |
| `templates/` | RULEBOOK, day log, change log, launch spec, weekly creative brief |
| `scripts/` | `scorecard.py` (3-day / 7-day winner and stop scorecard) and `transcript_overlap.py` (duplicate-video check) |

## Install

**Claude.ai or the Claude desktop app**
1. Take the `meta-ads-funnel-operator.zip` file you were given (do not unzip it).
2. Open **Settings → Capabilities** (on some plans: **Settings → Skills**). Make sure Skills / code execution is on.
3. Click **Upload skill** and choose the zip.
4. Start a new chat and say: *"Set up my Meta ads account using the meta-ads-funnel-operator skill."*

**Claude Code (terminal or IDE)**
1. Unzip so the folder sits at `~/.claude/skills/meta-ads-funnel-operator/` (for all your projects) or at
   `.claude/skills/meta-ads-funnel-operator/` inside one project.
2. Start Claude Code in your project folder and ask: *"Use the meta-ads-funnel-operator skill to set up my account."*

**Connect Meta Ads:** to let Claude read and build in your ad account, add the Meta Ads connector (MCP) in Claude's
connector settings and sign in with the Facebook profile that has access to your ad account. Without it, Claude can
still plan, write copy and scripts, and analyse numbers you paste or upload.

**No skill support?** `meta-ads-funnel-operator-COMPLETE.md` (shared alongside the zip) holds the whole skill in one file. Add it to a Claude
Project's knowledge (or paste it at the start of a chat), then say: *"Follow this operating manual."*

## Your first session (about 30 minutes)

1. Claude asks the **day-one interview**: your funnel, prices, pitch day, the checkout question that shows who will
   buy (e.g. monthly turnover), your daily goal, budget, creative team and data access. Answer in short lines.
2. Claude writes your **`RULEBOOK.md`** with your real numbers. Read it and correct anything wrong. From now on, your
   rulebook beats the skill's defaults.
3. Claude runs the **go / no-go checklist**: pixel fires once per ticket with a value, the checkout asks the
   qualifier, every ticket lands in your lead sheet with UTMs, buyer exclusions are loaded, and 15–25 different videos
   are ready. Fix anything red before spending.
4. Claude fills a **launch spec** for one campaign with one open ad set and 10–15 videos, starting at the next midnight.
   You approve it, and only then does Claude build.

## How to work with it day to day

- Ask "performance?" any time. You get TODAY / LAST 3 DAYS / LAST 7 DAYS from your sheet, with the buyer-quality mix.
- Claude **proposes, you decide.** Pauses, budget changes and launches always end with the exact reply needed, such as
  `STOP <ad name> / KEEP`.
- Keep saving: when you give a new rule, Claude writes it into your rulebook in the same turn.
- Ask for new videos 3–4 days before you need them; Claude counts your unlaunched pool every day.

## Five rules to remember even without the skill

1. Never touch what is working; test beside it, on new traffic.
2. Zero duplicate videos; one video lives in one place.
3. Open targeting; the creative chooses the audience.
4. Your own lead sheet is the truth, judged on 3 + 7 days, never one day.
5. Quality before volume: watch the small-buyer share and program buyers, not only cost per ticket.

*Numbers in this skill come from one business. Use them as starting points, then measure your own and write them into
your rulebook.*
