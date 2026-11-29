#!/usr/bin/env python3
"""
scorecard.py — 3-day + 7-day scorecard for a ticket -> webinar -> high-ticket funnel.

Standard library only. Works in Claude.ai's analysis tool, Claude Code, or any Python 3.8+.

INPUTS (CSV files; header names are case-insensitive, extra columns are ignored)

  --tickets tickets.csv   one row per paid ticket (from YOUR lead sheet, not from Meta)
      required: timestamp, ad_set, ad
      optional: qualifier   the raw checkout answer, MONTHLY. Numbers ("2500000", "25,00,000", "Rs 1,00,000"),
                            text ("10 lakh", "1.5 cr", "50k") and dropdown labels ("Under ₹10L", "₹10–50 Lakh",
                            "₹5 Cr+") are all read. Answers that say "year"/"annual" are divided by 12.
                amount
      ad_set = utm_term, ad = utm_content. Blank UTMs are counted as "(no utm)".

  --spend spend.csv       Meta spend per day
      required: date, spend, and at least one of ad_set / ad
      Either one row per ad per day (ad_set AND ad filled; ad-set spend is then the sum of its ads),
      or one row per ad set per day (ad blank), or both (ad-set rows then win for ad-set totals).

  --buyers buyers.csv     (optional) high-ticket program buyers per ad (lifetime)
      required: ad, buyers        optional: revenue (money actually RECEIVED from those buyers:
      token + balance + upsells; never the list price)

OPTIONS
  --end YYYY-MM-DD        last COMPLETE day to include (default: yesterday)
  --bands 1000000,5000000,50000000   qualifier band edges: under A = "small", A..B = "mid",
                          B..C = "target", C+ = "too big". Defaults are the reference account's
                          monthly-turnover bands (₹10L, ₹50L, ₹5 Cr).
  --ceiling 0.30          max share of "small" buyers allowed (quality ceiling)
  --stop-cpl 2500 --win-cpl 1500 --lane-cpl 1800 --min-spend 3000 --dry-cpl 2000   thresholds (₹).
                          The defaults assume a target of about ₹1,000 per ticket; scale them to yours
                          (stop 2.5×, switch-off 1.8×, winner 1.5×, dry 2× the target cost per ticket).
  --program-value N       average money RECEIVED per program buyer, used only when buyers.csv has no
                          revenue. No default: without money data ROI is shown as unknown and buyer ads
                          stay protected (they are never proposed for a stop on a guess).

OUTPUT: a markdown report to stdout: account summary, QUALITY ALERT if needed, and one card per
ad set and per ad with 3d | 7d numbers and a verdict (WINNER / WATCH / STOP? / SWITCH OFF?).
Verdicts are PROPOSALS for the owner — this script never changes anything.
"""
import argparse, csv, datetime as dt, re, sys
from collections import defaultdict


def norm_header(row):
    return {(k or "").strip().lower(): (v or "").strip() for k, v in row.items()}


def parse_ts(s):
    s = (s or "").strip()
    if not s:
        return None
    fmts = ["%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d",
            "%d/%m/%Y %H:%M:%S", "%d/%m/%Y %I:%M:%S %p", "%d/%m/%Y %H:%M", "%d/%m/%Y",
            "%d-%m-%Y %H:%M:%S", "%d-%m-%Y", "%m/%d/%Y %H:%M:%S", "%m/%d/%Y"]
    s2 = s.replace("Z", "").split("+")[0].strip()
    for f in fmts:
        try:
            return dt.datetime.strptime(s2, f)
        except ValueError:
            pass
    return None


def parse_money(s):
    s = re.sub(r"(?i)rs\.?|inr|₹|,|\s", "", str(s or ""))
    try:
        return float(s)
    except ValueError:
        return None


UNITS = {"cr": 1e7, "crore": 1e7, "crores": 1e7, "l": 1e5, "lakh": 1e5, "lakhs": 1e5, "lac": 1e5,
         "lacs": 1e5, "k": 1e3, "thousand": 1e3}


def qual_value(q):
    """Turn a checkout answer into a monthly rupee number (None if unreadable)."""
    t = str(q or "").lower().replace("₹", " ").replace("rs.", " ").replace("rs ", " ").replace("inr", " ")
    t = re.sub(r"(?<=\d),(?=\d)", "", t)                       # 25,00,000 -> 2500000
    toks = re.findall(r"(\d+(?:\.\d+)?)\s*(crores?|cr|lakhs?|lacs?|l|k|thousand)?(?![a-z])", t)
    if not toks:
        return None
    vals, unit = [], None
    for num, u in reversed(toks):                              # a range "10-50 lakh" shares the last unit
        unit = u or unit
        vals.append(float(num) * UNITS.get(unit or "", 1))
    vals.reverse()
    if re.search(r"under|below|less than|upto|up to|<", t):
        x = vals[-1] - 1                                       # "Under 10L" -> just below 10L
    else:
        x = vals[0]                                            # "10-50L" / "5 Cr+" -> lower edge
    if re.search(r"year|annual|p\.?a\b|yearly", t):
        x = x / 12
    return x


def band(q, edges):
    """Return small / mid / target / big / junk for a qualifier answer."""
    x = qual_value(q)
    if x is None or x < 1000:          # blanks, '0', '15', words only: junk answers
        return "junk"
    a, b, c = edges
    if x < a:
        return "small"
    if x < b:
        return "mid"
    if x < c:
        return "target"
    return "big"


def fmt_inr(x):
    if x is None:
        return "—"
    return "₹{:,.0f}".format(x)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tickets", required=True)
    ap.add_argument("--spend", required=True)
    ap.add_argument("--buyers")
    ap.add_argument("--end")
    ap.add_argument("--bands", default="1000000,5000000,50000000")
    ap.add_argument("--ceiling", type=float, default=0.30)
    ap.add_argument("--stop-cpl", type=float, default=2500)
    ap.add_argument("--win-cpl", type=float, default=1500)
    ap.add_argument("--lane-cpl", type=float, default=1800)
    ap.add_argument("--min-spend", type=float, default=3000)
    ap.add_argument("--dry-cpl", type=float, default=2000)
    ap.add_argument("--program-value", type=float, default=None)
    a = ap.parse_args()

    edges = [float(x) for x in a.bands.split(",")]
    end = dt.datetime.strptime(a.end, "%Y-%m-%d").date() if a.end else dt.date.today() - dt.timedelta(days=1)
    d3 = {end - dt.timedelta(days=i) for i in range(3)}
    d7 = {end - dt.timedelta(days=i) for i in range(7)}

    # tickets[level][key][day][band] = count
    tickets = {"ad_set": defaultdict(lambda: defaultdict(lambda: defaultdict(int))),
               "ad": defaultdict(lambda: defaultdict(lambda: defaultdict(int)))}
    first_seen = {}
    adset_of = {}   # ad -> ad set (from ticket and spend rows), used to roll buyers up to ad sets
    bad_rows = 0
    with open(a.tickets, newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            r = norm_header(row)
            t = parse_ts(r.get("timestamp") or r.get("date") or r.get("time"))
            if not t:
                bad_rows += 1
                continue
            b = band(r.get("qualifier", ""), edges)
            if r.get("ad") and r.get("ad_set"):
                adset_of.setdefault(r["ad"], r["ad_set"])
            for lvl in ("ad_set", "ad"):
                key = r.get(lvl) or "(no utm)"
                tickets[lvl][key][t.date()][b] += 1
                first_seen[(lvl, key)] = min(first_seen.get((lvl, key), t.date()), t.date())

    spend = {"ad_set": defaultdict(lambda: defaultdict(float)), "ad": defaultdict(lambda: defaultdict(float))}
    from_ads = defaultdict(lambda: defaultdict(float))   # ad-set spend summed from ad rows
    with open(a.spend, newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            r = norm_header(row)
            t = parse_ts(r.get("date"))
            s = parse_money(r.get("spend"))
            if not t or s is None:
                continue
            if r.get("ad"):
                if r.get("ad_set"):
                    adset_of.setdefault(r["ad"], r["ad_set"])
                spend["ad"][r["ad"]][t.date()] += s
                first_seen[("ad", r["ad"])] = min(first_seen.get(("ad", r["ad"]), t.date()), t.date())
                if r.get("ad_set"):
                    from_ads[r["ad_set"]][t.date()] += s
            elif r.get("ad_set"):
                spend["ad_set"][r["ad_set"]][t.date()] += s
                first_seen[("ad_set", r["ad_set"])] = min(first_seen.get(("ad_set", r["ad_set"]), t.date()), t.date())

    for k, days in from_ads.items():           # ad sets with no rows of their own get the sum of their ads
        if k not in spend["ad_set"]:
            for d, v in days.items():
                spend["ad_set"][k][d] += v
            first_seen[("ad_set", k)] = min([first_seen.get(("ad_set", k), min(days))] + list(days))

    buyers = {}
    if a.buyers:
        with open(a.buyers, newline="", encoding="utf-8-sig") as f:
            for row in csv.DictReader(f):
                r = norm_header(row)
                n = parse_money(r.get("buyers")) or 0
                rev = parse_money(r.get("revenue"))
                buyers[r.get("ad", "")] = (int(n), rev)

    def window(level, key, days):
        c = defaultdict(int)
        for d in days:
            for b, n in tickets[level][key].get(d, {}).items():
                c[b] += n
        n = sum(c.values())
        answered = n - c["junk"]
        sp = sum(spend[level][key].get(d, 0.0) for d in days)
        good = c["mid"] + c["target"] + c["big"]          # qualified (e.g. ₹10L+)
        tgt = c["target"]                                 # target band only (e.g. ₹50L–5 Cr)
        return {
            "spend": sp, "n": n, "cpl": (sp / n) if n else None,
            "small_share": (c["small"] / answered) if answered else None,
            "answered": answered, "good": good, "target": tgt,
            "cost_good": (sp / good) if good else None,
            "cost_target": (sp / tgt) if tgt else None,
            "bands": dict(c),
        }

    # Account totals
    acc3 = defaultdict(float); acc7 = defaultdict(float)
    for key in set(tickets["ad_set"]) | set(spend["ad_set"]):
        w3, w7 = window("ad_set", key, d3), window("ad_set", key, d7)
        for k in ("spend", "n", "good", "target", "answered"):
            acc3[k] += w3[k]; acc7[k] += w7[k]
        acc3["small"] += w3["bands"].get("small", 0); acc7["small"] += w7["bands"].get("small", 0)

    def acc_line(lbl, acc):
        cpl = acc["spend"] / acc["n"] if acc["n"] else None
        sh = acc["small"] / acc["answered"] if acc["answered"] else None
        cg = acc["spend"] / acc["good"] if acc["good"] else None
        ct = acc["spend"] / acc["target"] if acc["target"] else None
        return (f"| {lbl} | {fmt_inr(acc['spend'])} | {int(acc['n'])} | {fmt_inr(cpl)} | "
                f"{'—' if sh is None else f'{sh:.0%}'} | {int(acc['good'])} ({fmt_inr(cg)}) | "
                f"{int(acc['target'])} ({fmt_inr(ct)}) |"), sh, ct

    out = []
    out.append(f"# Scorecard — 3 days to {end} and 7 days to {end}\n")
    out.append("Numbers: tickets from your lead sheet, spend from Meta. Proposals only — the owner decides.\n")
    out.append("| Window | Spend | Tickets | Cost/ticket | Small-buyer share | Qualified (cost each) | Top band (cost each) |")
    out.append("|---|---|---|---|---|---|---|")
    l3, sh3, ct3 = acc_line("Last 3 days", acc3)
    l7, sh7, ct7 = acc_line("Last 7 days", acc7)
    out += [l3, l7, ""]
    if sh3 is not None and sh3 > a.ceiling:
        out.append(f"**QUALITY ALERT:** small-buyer share {sh3:.0%} (3d) vs ceiling {a.ceiling:.0%}. "
                   "See the ads ranked by small buyers below.\n")
    acct_cost_target = ct3

    def verdict(level, key):
        w3, w7 = window(level, key, d3), window(level, key, d7)
        age = (end - first_seen.get((level, key), end)).days + 1
        if level == "ad":
            nb, rev = buyers.get(key, (0, None))
        else:   # an ad set carries the buyers of the ads inside it
            nb = sum(v[0] for k, v in buyers.items() if adset_of.get(k) == key)
            inside = [v for k, v in buyers.items() if adset_of.get(k) == key and v[0]]
            known = all(v[1] or a.program_value for v in inside)
            rev = sum(v[1] if v[1] else v[0] * (a.program_value or 0) for v in inside) if inside and known else None
        lifetime_spend = sum(spend[level][key].values())
        roi = None
        if nb:
            money = rev if rev else (nb * a.program_value if a.program_value else None)
            roi = money / lifetime_spend if (money and lifetime_spend) else None
        reasons, v = [], "WATCH"
        if age < 3:
            v, reasons = "WATCH", ["too new to judge (< 3 days)"]
        else:
            stop = []
            if w3["spend"] >= a.min_spend and w3["n"] <= 1:
                stop.append(f"≥ {fmt_inr(a.min_spend)} spent and ≤ 1 ticket (3d)")
            bar = a.lane_cpl if level == "ad_set" else a.stop_cpl
            if w3["cpl"] and w3["cpl"] > bar and w7["cpl"] and w7["cpl"] > bar:
                stop.append(f"cost per ticket > {fmt_inr(bar)} on 3d and 7d")
            if (w7["answered"] >= 8 and w7["small_share"] is not None and w7["small_share"] > a.ceiling
                    and w3["small_share"] is not None and w3["small_share"] > a.ceiling):
                stop.append(f"small buyers > {a.ceiling:.0%} on 3d and 7d (≥ 8 answers)")
            dry = ((w3["n"] == 0 and w3["spend"] >= a.min_spend)
                   or (w7["cpl"] and w7["cpl"] > a.dry_cpl and w3["cpl"] and w3["cpl"] > w7["cpl"]))
            # buyers protect while they still bring tickets and money received >= spend (or money unknown)
            protected = bool(nb) and not dry and (roi is None or roi >= 1)
            cheap_top = (w3["target"] >= 2 and w3["cost_target"] is not None and acct_cost_target is not None
                         and w3["cost_target"] <= acct_cost_target)
            win = ((w3["cpl"] and w3["cpl"] <= a.win_cpl and (w3["small_share"] or 0) <= a.ceiling)
                   or protected or cheap_top)
            if stop and not protected and not cheap_top:
                v = "SWITCH OFF?" if level == "ad_set" else "STOP?"
                reasons = stop
                if nb:
                    reasons = stop + ["has program buyers but " + ("is dry" if dry else f"ROI {roi:.1f}× < 1")
                                      + ": show the buyers, the owner decides"]
            elif win:
                v = "WINNER"
                reasons = [x for x in [
                    "cheap and clean" if (w3["cpl"] and w3["cpl"] <= a.win_cpl and (w3["small_share"] or 0) <= a.ceiling) else "",
                    (f"program buyers, ROI {roi:.1f}×" if roi else "program buyers, ROI unknown (add revenue)") if protected else "",
                    "top-band tickets cheaper than account average" if cheap_top else ""] if x]
                if stop:
                    reasons.append("note: also breaks " + "; ".join(stop) + " — protected, so owner decides")
            else:
                reasons = ["between the bars"]
        return w3, w7, v, reasons, nb, roi, age

    def card_rows(level):
        keys = set(tickets[level]) | set(spend[level])
        rows = []
        for key in keys:
            w3, w7, v, reasons, nb, roi, age = verdict(level, key)
            if w7["spend"] < 1 and w7["n"] == 0:
                continue
            rows.append((w7["spend"], key, w3, w7, v, reasons, nb, roi, age))
        rows.sort(reverse=True)
        return rows

    for level, title in (("ad_set", "Ad sets"), ("ad", "Ads")):
        rows = card_rows(level)
        if not rows:
            continue
        out.append(f"## {title}\n")
        out.append("| Name | Verdict | Spend 3d / 7d | Tickets 3d / 7d | Cost/ticket 3d / 7d | Small share 3d / 7d | Top band 3d / 7d | Buyers (ROI) | Why |")
        out.append("|---|---|---|---|---|---|---|---|---|")
        for _, key, w3, w7, v, reasons, nb, roi, age in rows:
            ss = lambda w: "—" if w["small_share"] is None else f"{w['small_share']:.0%}"
            by = f"{nb} ({roi:.1f}×)" if nb and roi else str(nb)
            if nb:
                by = "⚠️ " + by
            out.append(f"| {key} | **{v}** | {fmt_inr(w3['spend'])} / {fmt_inr(w7['spend'])} | {w3['n']} / {w7['n']} | "
                       f"{fmt_inr(w3['cpl'])} / {fmt_inr(w7['cpl'])} | {ss(w3)} / {ss(w7)} | {w3['target']} / {w7['target']} | "
                       f"{by} | {'; '.join(reasons)} |")
        out.append("")

    # Ads ranked by small buyers (3d) for the quality alert
    rank = []
    for key in tickets["ad"]:
        w3 = window("ad", key, d3)
        if w3["bands"].get("small", 0):
            rank.append((w3["bands"]["small"], w3["answered"], key))
    rank.sort(reverse=True)
    if rank:
        out.append("## Ads bringing the most small buyers (3d)\n")
        for s, ans, key in rank[:8]:
            nb = buyers.get(key, (0, None))[0]
            flag = " ⚠️ HAS PROGRAM BUYERS" if nb else ""
            out.append(f"- {key}: {s} of {ans} answered{flag}")
        out.append("")
    if bad_rows:
        out.append(f"_Note: {bad_rows} ticket rows had no readable timestamp and were skipped._")
    print("\n".join(out))


if __name__ == "__main__":
    main()
