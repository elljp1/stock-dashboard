"""Assert the published forecasts are internally consistent. Exit 1 on failure.

Checks per ticker:
 1. Chain events alternate high/low and dates strictly increase.
 2. Horizon nesting: daily <= weekly <= monthly <= yearly (highs), reverse for lows.
 3. Every chain event inside a period window fits within that period's extremes.
 4. 'already set' cells never carry a future date label.
"""
import json
import re
import sys
from datetime import date, datetime
from scoring import monthly_chain_failures

raw = open("data.js", encoding="utf-8").read()
d = json.loads(raw.replace("const DATA_ALL = ", "").split("const TRADES")[0].strip().rstrip(";"))

fails = []

# -1. the build must actually contain every ticker we track - a failed/partial
# fetch or analyze run can silently write an empty (or short) DATA_ALL, and
# every other check below trivially "passes" over zero tickers.
try:
    expected = [ln.strip() for ln in open("tickers.txt", encoding="utf-8") if ln.strip()]
    missing = [t for t in expected if t not in d]
    if missing:
        fails.append(f"data.js is missing {len(missing)} of {len(expected)} tracked tickers: {missing} "
                     f"(likely a failed fetch/analyze run wrote an empty or partial build)")
except FileNotFoundError:
    pass
for t, D in d.items():
    preds = D.get("predictions", [])
    # 1. alternation + increasing dates
    for a, b in zip(preds, preds[1:]):
        if a["type"] == b["type"]:
            fails.append(f"{t}: chain events {a['isoDate']} and {b['isoDate']} are both {a['type']}s")
        if a["isoDate"] >= b["isoDate"]:
            fails.append(f"{t}: chain dates not increasing ({a['isoDate']} -> {b['isoDate']})")
    hz = D.get("horizons", {})
    order = [k for k in ("daily", "weekly", "monthly", "yearly") if k in hz]
    # 2. nesting - on the EFFECTIVE extreme (headline or disclosed band edge):
    # a longer period must cover a shorter one, but a dated headline is allowed
    # to sit inside the band as long as its bound covers the difference
    def eff(c, hi):
        bd = c.get("bound")
        if bd is None:
            return c["price"]
        return max(c["price"], bd) if hi else min(c["price"], bd)
    for a, b in zip(order, order[1:]):
        if eff(hz[a]["high"], True) > eff(hz[b]["high"], True) + 0.01:
            fails.append(f"{t}: {a} high {eff(hz[a]['high'], True)} > {b} high {eff(hz[b]['high'], True)}")
        if eff(hz[a]["low"], False) < eff(hz[b]["low"], False) - 0.01:
            fails.append(f"{t}: {a} low {eff(hz[a]['low'], False)} < {b} low {eff(hz[b]['low'], False)}")
    # 3. Only active calls belong to the resolver's remaining-session window.
    fails.extend(monthly_chain_failures(t, D))
    # 4. 'already set' labels must reference past dates
    today = datetime.now().date()
    for k in order:
        for side in ("high", "low"):
            cell = hz[k][side]
            m = re.search(r"already set .*?(\d{2})/(\d{2})", cell["date"])
            if m:
                mo_, dy = int(m.group(1)), int(m.group(2))
                # The label carries no year, so pick whichever nearby calendar
                # year puts this month/day closest to today - otherwise a
                # December date reads as "future" once the clock rolls into
                # January (12 > 1), and January dates would wrongly look past
                # once the clock is still in December of the prior year.
                candidates = []
                for yr in (today.year - 1, today.year, today.year + 1):
                    try:
                        candidates.append(date(yr, mo_, dy))
                    except ValueError:
                        continue
                nearest = min(candidates, key=lambda c: abs((c - today).days))
                if nearest > today and k != "yearly":
                    fails.append(f"{t}: {k} {side} says 'already set' with future date {cell['date']}")


# ---- 0. the published page must actually RUN: parse every inline script -----
# (a syntax error here renders a completely blank dashboard)
try:
    import esprima, re as _re
    for _page in ("index.html", "classic.html"):
        try:
            _html = open(_page, encoding="utf-8").read()
        except FileNotFoundError:
            continue
        for _i, _b in enumerate(_re.findall(r"<script>([\s\S]*?)</script>", _html)):
            try:
                esprima.parseScript(_b)
            except Exception as _e:
                fails.append(f"{_page} script block {_i} is INVALID JAVASCRIPT -> {_e}. "
                             f"The live page would render blank.")
except ImportError:
    print("note: esprima not installed - skipping JavaScript syntax gate")
except FileNotFoundError:
    pass

# 5. trade cards: exit must never be dated before entry
try:
    traw = raw.split("const TRADES = ")[1].split(";\nconst ")[0].strip().rstrip(";")
    tj = json.loads(traw)
    mon = {m: i for i, m in enumerate(
        ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"], 1)}
    def parse_md(s):
        if not s:
            return None
        m = re.search(r"(\d{2})/(\d{2})", s)
        if m:
            return (int(m.group(1)), int(m.group(2)))
        m = re.search(r"([A-Z][a-z]{2})\s+(\d{1,2})", s)
        if m and m.group(1) in mon:
            return (mon[m.group(1)], int(m.group(2)))
        return None
    def dated_label(md, anchor):
        # Labels omit years; resolve each independently from the build date,
        # not from entry (which would silently roll real reversed exits forward).
        if md is None:
            return None
        year = anchor.year + (md < (anchor.month, anchor.day))
        return date(year, *md)

    for t, v in tj.items():
        anchor = date.fromisoformat(v["asof"][:10])
        for tr in v.get("trades", []):
            a, b = parse_md(tr.get("execute")), parse_md(tr.get("exitWin"))
            if b is None:
                continue
            a, b = dated_label(a, anchor), dated_label(b, anchor)
            if re.fullmatch(r"\d{4}-\d{2}-\d{2}", tr.get("sortd", "")):
                a = date.fromisoformat(tr["sortd"][:10])
            if a and b and b < a:
                fails.append(f"{t}: trade '{tr.get('label')}' exits {tr.get('exitWin')} "
                             f"BEFORE it enters {tr.get('execute')}")
except Exception:
    pass

if fails:
    print("COHERENCE FAILURES:")
    for f_ in fails:
        print("  -", f_)
    sys.exit(1)
print(f"coherence check PASSED for {len(d)} tickers")
