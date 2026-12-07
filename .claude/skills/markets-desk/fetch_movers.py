#!/usr/bin/env python3
"""Save the last finished session's biggest gainers and losers across the whole market, for the desk.

Usage:
  python3 .claude/skills/markets-desk/fetch_movers.py           save the movers
  python3 .claude/skills/markets-desk/fetch_movers.py --leads   then list news leads for the top five each way

For the reasons: open the leads, check the cause at the outlet, and write it into desk/movers.json as
"why" (one short line), "source" and "url" on that stock's row. Leave "why" out when no reason is found;
"no news found" is a fact worth stating only when the move is large (5% or more).

Also saves each market's biggest movers over the past week and month ("week", "month", from TradingView's screener)
and the reasons written in the last 31 days ("why_log"), which those lists reuse.

The desk runs every other day, so when a new session replaces the saved one, the old session's top-five movers of 5%
or more still without a reason are kept in "missed" (with their "session"), listed with leads by --leads and in the
brief, until the next desk writes their why, source and url (path egx/missed/t=TICKER/why); they then move to why_log.

Writes desk/movers.json: the EGX session's breadth (how many stocks that traded rose, fell or were unchanged),
and the ten biggest rises and falls and the ten most traded by value ("active") among all EGX stocks (Mubasher's price list; TradingView's screener when Mubasher refuses it, as it has since
November 2026, with the names saved from Mubasher earlier or else TradingView's) and
among US companies worth $10bn or more (TradingView's screener). Thinly traded stocks are
left out so a few trades cannot top the list: on the EGX, those that traded under EGP 1m in the session.
While the EGX trades (the desk runs after its 10:00 open), the session that just finished is read from
TradingView's previous-bar closes; a US market still trading keeps the session already saved. Prints one line per market.

It also refreshes each desk stock's market value in desk/stocks.json ("cap"), which the stock lists sort
by: Egyptian stocks from Mubasher's stock pages, US stocks from the same Nasdaq screener.
"""
import concurrent.futures
import datetime
import html
import json
import os
import re
import sys
import urllib.request
from zoneinfo import ZoneInfo

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
OUT = os.path.join(ROOT, "desk", "movers.json")
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"
NY, CAIRO = ZoneInfo("America/New_York"), ZoneInfo("Africa/Cairo")
MIN_TURNOVER_EGP, MIN_CAP_USD, TOP = 1e6, 10e9, 10


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=40).read().decode("utf-8", "replace")


def num(s):
    s = re.sub(r"[^\d.\-]", "", str(s or ""))
    return float(s) if s not in ("", "-", ".") else None


def rank(rows):
    """The ten biggest rises and falls, and the ten most active (by value traded, where the rows have it)."""
    by = sorted(rows, key=lambda r: r["pct"], reverse=True)
    out = {"gainers": by[:TOP], "losers": [r for r in reversed(by) if r["pct"] < 0][:TOP], "count": len(rows)}
    if any(r.get("turnover") for r in rows):
        out["active"] = sorted((r for r in rows if r.get("turnover")), key=lambda r: r["turnover"], reverse=True)[:TOP]
    return out


def weekly(market):
    """The past week's and past month's ten biggest rises and falls across the whole market, from TradingView's screener
    (its weekly and monthly changes, measured from slightly different days than the desk's own, so the page labels the
    source). Returns {"week": ..., "month": ...}. The
    same liquidity rules as the day's list: EGX stocks trading at least EGP 1m a day on average, US companies worth
    $10bn or more (common stock only)."""
    flt = [{"left": "type", "operation": "equal", "right": "stock"}]
    if market == "us":
        flt += [{"left": "market_cap_basic", "operation": "greater", "right": MIN_CAP_USD},
                {"left": "exchange", "operation": "in_range", "right": ["NYSE", "NASDAQ", "AMEX"]}]   # not over-the-counter shares
    body = json.dumps({"filter": flt, "columns": ["name", "description", "close", "Perf.W", "Perf.1M", "average_volume_10d_calc", "Perf.All"],
                       "range": [0, 3000]}).encode()
    req = urllib.request.Request(f"https://scanner.tradingview.com/{'egypt' if market == 'egx' else 'america'}/scan",
                                 data=body, headers={"User-Agent": UA, "Content-Type": "application/json"})
    names = {}
    if market == "egx":   # Mubasher's company names, as on the day's list (TradingView's carry the odd typo)
        try:
            names = {p["code"]: p["name"] for p in json.loads(get("https://english.mubasher.info/api/1/stocks/prices?country=eg"))["prices"]}
        except Exception:   # Mubasher refuses its list (401 since November 2026): the names saved from it earlier
            names = {t: v["name"] for t, v in saved_names().items()}
    rows = {"week": [], "month": []}
    # TradingView lists a few EGX stocks only by their ISIN (EGS3I0S1C019): find the ticker on Mubasher by company name
    namekey = lambda n: re.sub(r"[^a-z]", "", re.sub(r"\(.*?\)", "", n.lower()))[:24]
    by_name = {namekey(n): c for c, n in names.items()}
    for r in json.loads(urllib.request.urlopen(req, timeout=40).read())["data"]:
        sym, name, close, wk, mo, vol, alltime = r["d"]
        if market == "egx" and re.fullmatch(r"EG[A-Z0-9]{10}", sym or ""):
            sym = by_name.get(namekey(name or ""), sym)
        name = names.get(sym, name)
        if not close or "/" in sym or "." in sym and market == "egx":
            continue
        if market == "egx" and (vol or 0) * close < MIN_TURNOVER_EGP:
            continue
        name = re.sub(r"\s*\([A-Z0-9]{2,6}\)$", "", name)   # Mubasher's "(FCMI)" after a name
        name = re.sub(r"\s+Class [A-C]\b.*$", "", name)
        name = re.sub(r",?\s+(Inc\.?|Corp\.?|Corporation|Co\.?|plc|N\.V\.|S\.A\.E\.?|SAE|Ltd\.?|Company)$", "", name).strip(" ,.")
        for key, v in (("week", wk), ("month", mo)):
            # a stock listed within the period has no price before it: TradingView then measures the change from an
            # old reference price (Banque du Caire's EGP 4.00 par against its 5.30 offer), the same figure as its
            # all-time change, so it is left off that list
            if v is not None and alltime is not None and abs(v - alltime) < 0.01:
                continue
            if v is not None:
                rows[key].append({"t": sym, "name": name, "price": close, "pct": round(v, 2)})
    out = {}
    for key, label in (("week", "Past week, TradingView"), ("month", "Past month, TradingView")):
        out[key] = rank(rows[key])
        out[key].update(basis=label, note=("EGX stocks trading at least EGP 1m a day on average" if market == "egx" else "US companies worth $10bn or more") + f" ({out[key]['count']})")
    return out


def indices():
    """The EGX30 and the EGX70 EWI over the day, week, month and year so far, from TradingView's screener: the EGX70
    EWI has no history the desk can backfill (Mubasher carries the index it replaced), so its changes come from here."""
    body = json.dumps({"symbols": {"tickers": ["EGX:EGX30", "EGX:EGX70EWI"]}, "columns": ["close", "change", "Perf.W", "Perf.1M", "Perf.YTD"]}).encode()
    req = urllib.request.Request("https://scanner.tradingview.com/egypt/scan", data=body, headers={"User-Agent": UA, "Content-Type": "application/json"})
    out = {}
    for r in json.loads(urllib.request.urlopen(req, timeout=30).read())["data"]:
        close, day, w, m, ytd = r["d"]
        out[r["s"].split(":")[1]] = {"close": close, "day": day, "week": w, "month": m, "ytd": ytd}
    return out


def previous_egx_session(today):
    """The last finished EGX session before today: the intraday file's session when it is earlier, otherwise the
    weekday (Sunday to Thursday) before today."""
    try:
        sess = json.load(open(os.path.join(ROOT, "desk", "intraday.json")))["egx"]["session"]
        if sess < today.isoformat():
            return sess
    except Exception:
        pass
    d = today - datetime.timedelta(days=1)
    while d.weekday() in (4, 5):   # Friday, Saturday
        d -= datetime.timedelta(days=1)
    return d.isoformat()


def egx_previous(d, ar, today):
    """The finished session's movers and breadth while the next session trades: each stock's last two closes
    (close[1], close[2]) and turnover (Value.Traded[1]) from TradingView's screener, named from Mubasher's list."""
    names = {p["code"]: p["name"] for p in d["prices"]}
    body = json.dumps({"filter": [{"left": "type", "operation": "equal", "right": "stock"}],
                       "columns": ["name", "description", "close[1]", "close[2]", "Value.Traded[1]"], "range": [0, 1000]}).encode()
    req = urllib.request.Request("https://scanner.tradingview.com/egypt/scan", data=body, headers={"User-Agent": UA, "Content-Type": "application/json"})
    rows, breadth = [], {"up": 0, "down": 0, "flat": 0}
    for r in json.loads(urllib.request.urlopen(req, timeout=30).read())["data"]:
        code, desc, c1, c2, turnover = r["d"]
        if not c1 or not c2:
            continue
        pct = round((c1 / c2 - 1) * 100, 2)
        if (turnover or 0) > 0:
            breadth["up" if pct > 0 else "down" if pct < 0 else "flat"] += 1
        if (turnover or 0) < MIN_TURNOVER_EGP or code not in names:   # Mubasher's list names the stock and drops ISIN-coded duplicates
            continue
        rows.append({"t": code, "name": names[code], "ar": ar.get(code), "price": round(c1, 3), "pct": pct, "turnover": round(turnover, 2)})
    if len(rows) < 50:
        raise RuntimeError(f"only {len(rows)} stocks")
    session = previous_egx_session(today)
    out = rank(rows)
    out.update(session=session, basis=f"All EGX stocks that traded at least EGP 1m ({out['count']} on the day)", breadth=breadth, breadthSource="TradingView")
    return out, f"EGX: {session} (read during the next session from TradingView's previous closes), {out['count']} stocks"


def saved_names():
    """{code: {"name", "ar"}} from the EGX rows already saved in desk/movers.json (Mubasher's English and Arabic names,
    from the days its list answered), for naming stocks when TradingView is the only source."""
    out = {}
    try:
        X = json.load(open(OUT)).get("egx") or {}
    except Exception:
        return out
    lists = [X] + [X.get(k) or {} for k in ("week", "month")]
    for L in lists:
        for side in ("gainers", "losers", "active"):
            for r in L.get(side, []):
                cur = out.setdefault(r["t"], {"name": r.get("name"), "ar": None})
                cur["ar"] = cur["ar"] or r.get("ar")
    return out


def clean_name(name):
    name = re.sub(r"\s*\([A-Z0-9]{2,6}\)$", "", name or "")
    name = re.sub(r"\s+-\s+[A-Z0-9]{2,6}$", "", name)   # TradingView's "Egypt Education Platform - EEP"
    return re.sub(r",?\s+(S\.A\.E\.?|SAE|Co\.)$", "", name).strip(" ,.")


def egx_tradingview(now, ar=None):
    """The session's movers and breadth from TradingView's screener alone, for when Mubasher refuses its list. The
    session is the date of the EGX30's last daily bar; while the next session trades (before 14:45 Cairo), the one
    before it, read from each stock's previous-bar closes (close[1], close[2], Value.Traded[1]). Names are those saved
    from Mubasher's list earlier, else TradingView's own ("description")."""
    import tradingview
    today = now.date().isoformat()
    try:
        days = sorted({t.astimezone(CAIRO).date().isoformat() for t, _ in tradingview.bars("EGX:EGX30", "1D", 5)})
        trading = days[-1] == today and now.strftime("%H:%M") < "14:45"
        session = days[-2] if trading else days[-1]
    except Exception:   # no daily bars: the weekday rule
        trading = now.weekday() not in (4, 5) and "10:00" <= now.strftime("%H:%M") < "14:45"
        if not trading:
            raise
        session = previous_egx_session(now.date())
    cols = ["close[1]", "close[2]", "Value.Traded[1]"] if trading else ["close", "close[1]", "Value.Traded"]
    body = json.dumps({"filter": [{"left": "type", "operation": "equal", "right": "stock"}],
                       "columns": ["name", "description"] + cols, "range": [0, 1000]}).encode()
    req = urllib.request.Request("https://scanner.tradingview.com/egypt/scan", data=body, headers={"User-Agent": UA, "Content-Type": "application/json"})
    known, ar = saved_names(), ar or {}
    rows, breadth = [], {"up": 0, "down": 0, "flat": 0}
    for r in json.loads(urllib.request.urlopen(req, timeout=30).read())["data"]:
        code, desc, c1, c2, turnover = r["d"]
        # ISIN-coded duplicates (EGS3I0S1C019) and odd lines, as Mubasher's list leaves them out
        if not c1 or not c2 or not code or re.fullmatch(r"EG[A-Z0-9]{10}", code) or "/" in code or "." in code:
            continue
        pct = round((c1 / c2 - 1) * 100, 2)
        if (turnover or 0) > 0:
            breadth["up" if pct > 0 else "down" if pct < 0 else "flat"] += 1
        if (turnover or 0) < MIN_TURNOVER_EGP:
            continue
        k = known.get(code) or {}
        rows.append({"t": code, "name": k.get("name") or clean_name(desc) or code, "ar": ar.get(code) or k.get("ar"),
                     "price": round(c1, 3), "pct": pct, "turnover": round(turnover, 2)})
    if len(rows) < 50:
        raise RuntimeError(f"only {len(rows)} stocks")
    out = rank(rows)
    out.update(session=session, basis=f"All EGX stocks that traded at least EGP 1m ({out['count']} on the day)", breadth=breadth, breadthSource="TradingView")
    if not trading:
        try:
            out["indices"] = indices()
        except Exception:
            pass
    how = "previous closes, read during the next session" if trading else "closes"
    return out, f"EGX: {session} (TradingView's {how}; Mubasher's list refused), {out['count']} stocks"


def egx():
    try:
        d = json.loads(get("https://english.mubasher.info/api/1/stocks/prices?country=eg"))
    except Exception as e:   # Mubasher's list answers 401 "Session invalid token" since November 2026
        print(f"EGX: Mubasher's list failed ({e}); reading the session from TradingView")
        return egx_tradingview(datetime.datetime.now(CAIRO))
    try:   # Arabic names, for searching Egyptian news about smaller companies
        ar = {p["code"]: p["name"] for p in json.loads(get("https://www.mubasher.info/api/1/stocks/prices?country=eg"))["prices"]}
    except Exception:
        ar = {}
    session = d["lastUpdate"][:10]
    now = datetime.datetime.now(CAIRO)
    if session == now.date().isoformat() and now.strftime("%H:%M") < "14:45":
        # the desk runs after the 10:00 open, so the session that just finished is read from TradingView's
        # previous-bar closes instead of Mubasher's live list
        try:
            return egx_previous(d, ar, now.date())
        except Exception as e:
            return None, f"EGX: {session} is still trading and the previous session could not be read ({e}); kept the saved session"
    rows, breadth = [], {"up": 0, "down": 0, "flat": 0}
    for p in d["prices"]:
        pct, price, turnover = num(p.get("changePercentage")), num(p.get("value")), num(p.get("turnover"))
        # market breadth: every stock that traded in the session, however little
        if pct is not None and (turnover or 0) > 0:
            breadth["up" if pct > 0 else "down" if pct < 0 else "flat"] += 1
        if pct is None or price is None or (turnover or 0) < MIN_TURNOVER_EGP:
            continue
        rows.append({"t": p["code"], "name": p["name"], "ar": ar.get(p["code"]), "price": price, "pct": pct, "turnover": turnover})
    out = rank(rows)
    out.update(session=session, basis=f"All EGX stocks that traded at least EGP 1m ({out['count']} on the day)", breadth=breadth)
    try:
        out["indices"] = indices()
    except Exception:
        pass
    return out, f"EGX: {session}, {out['count']} stocks"


DESK = {"egx": ["COMI", "TMGH", "ETEL", "PHDC", "SWDY", "ORAS", "FWRY", "ABUK", "HRHO", "CLHO", "JUFO", "ALCN", "MFPC", "EAST", "EFIH", "EMFD", "BQDC", "EGAL", "AMOC", "SKPC", "EFID"],
        "us": ["AAPL", "MSFT", "NVDA", "AMZN", "GOOGL", "META", "TSLA", "JPM", "XOM", "AVGO", "BRK.B", "WMT", "V", "ORCL", "COST", "NFLX", "INTC", "LLY"]}
SCREENER = []
# listed but not yet trading: Mubasher's market value for them predates the offering
NOT_TRADING = {"BQDC"} if datetime.date.today() < datetime.date(2026, 11, 2) else set()


def screener():
    if not SCREENER:
        SCREENER.extend(json.loads(get("https://api.nasdaq.com/api/screener/stocks?tableonly=true&limit=10000&download=true"))["data"]["rows"])
    return SCREENER


def mubasher_cap(t):
    page = get(f"https://english.mubasher.info/markets/EGX/stocks/{t}")
    text = re.sub(r"\s*\|[\s|]*", "|", html.unescape(re.sub(r"<[^>]+>", "|", re.sub(r"<(script|style)[^>]*>.*?</\1>", "", page, flags=re.S))))
    m = re.search(r"Market Cap\|([\d,.]+)", text)
    return num(m.group(1)) if m else None


def tv_caps(tickers):
    """{ticker: market value in EGP} from TradingView's screener, one request for every desk stock."""
    body = json.dumps({"symbols": {"tickers": [f"EGX:{t}" for t in tickers]}, "columns": ["market_cap_basic"]}).encode()
    req = urllib.request.Request("https://scanner.tradingview.com/egypt/scan", data=body, headers={"User-Agent": UA, "Content-Type": "application/json"})
    return {r["s"].split(":")[1]: r["d"][0] for r in json.loads(urllib.request.urlopen(req, timeout=30).read())["data"] if r["d"][0]}


def caps():
    """Market value of each desk stock, in billions of its currency, into desk/stocks.json."""
    path = os.path.join(ROOT, "desk", "stocks.json")
    data = json.load(open(path))
    today = datetime.date.today().isoformat()
    found = {}
    tv = _safe(tv_caps, DESK["egx"]) or {}   # TradingView first: Mubasher's pages no longer carry figures (Nov 2026)
    for t, v in tv.items():
        if t not in NOT_TRADING:
            found[t] = {"value": round(v / 1e9, 1), "currency": "EGP", "date": today, "source": "TradingView"}
    rest = [t for t in DESK["egx"] if t not in found]
    with concurrent.futures.ThreadPoolExecutor(6) as pool:
        for t, v in zip(rest, pool.map(lambda t: _safe(mubasher_cap, t), rest)):
            if v and t not in NOT_TRADING:
                found[t] = {"value": round(v / 1e9, 1), "currency": "EGP", "date": today, "source": "Mubasher"}
    try:
        rows = {r["symbol"]: r for r in screener()}
        for t in DESK["us"]:
            v = num((rows.get(t.replace(".", "/")) or {}).get("marketCap"))
            if v:
                found[t] = {"value": round(v / 1e9, 1), "currency": "USD", "date": today, "source": "Nasdaq"}
    except Exception:
        pass
    for t, c in found.items():
        data["stocks"].setdefault(t, {})["cap"] = c
    with open(path, "w") as f:
        json.dump(data, f, indent=1, ensure_ascii=False)
        f.write("\n")
    return f"Market values: {len(found)} of {len(DESK['egx']) + len(DESK['us'])} updated"


HEAT_DIR = os.path.join(ROOT, "desk", "heat")


def save_heat(market, h):
    """Keep a copy of each session's heatmap (desk/heat/<market>/<session>.json) and list the sessions kept in
    desk/heat/index.json, so the desk for an earlier day, and The week, show the map for their own session; movers.json
    holds only the latest."""
    if not h or not h.get("session"):
        return
    os.makedirs(os.path.join(HEAT_DIR, market), exist_ok=True)
    with open(os.path.join(HEAT_DIR, market, h["session"] + ".json"), "w") as f:
        json.dump(h, f, separators=(",", ":"), ensure_ascii=False)
        f.write("\n")
    idx_path = os.path.join(HEAT_DIR, "index.json")
    idx = json.load(open(idx_path)) if os.path.exists(idx_path) else {}
    idx[market] = sorted(set(idx.get(market, [])) | {h["session"]})
    with open(idx_path, "w") as f:
        json.dump(idx, f, separators=(",", ":"))
        f.write("\n")


def _safe(fn, *a):
    try:
        return fn(*a)
    except Exception:
        return None


def us():
    now = datetime.datetime.now(NY)
    if now.weekday() < 5 and "09:30" <= now.strftime("%H:%M") < "16:15":
        return None, "US: the market is trading; kept the saved session"
    # the last finished session: today after the close, otherwise the weekday before
    d = now.date() if now.weekday() < 5 and now.strftime("%H:%M") >= "16:15" else now.date() - datetime.timedelta(days=1)
    while d.weekday() >= 5:
        d -= datetime.timedelta(days=1)
    # TradingView's screener: Nasdaq's download serves the session before last even the next day, so its changes
    # would be a day late. New York exchanges, common stock, $10bn or more.
    body = json.dumps({"filter": [{"left": "type", "operation": "equal", "right": "stock"},
                                  {"left": "market_cap_basic", "operation": "greater", "right": MIN_CAP_USD},
                                  {"left": "exchange", "operation": "in_range", "right": ["NYSE", "NASDAQ", "AMEX"]}],
                       "columns": ["name", "description", "close", "change", "market_cap_basic", "Value.Traded"], "range": [0, 3000]}).encode()
    req = urllib.request.Request("https://scanner.tradingview.com/america/scan", data=body, headers={"User-Agent": UA, "Content-Type": "application/json"})
    rows = []
    for r in json.loads(urllib.request.urlopen(req, timeout=40).read())["data"]:
        sym, name, price, pct, cap, traded = r["d"]
        if pct is None or not price or "/" in sym:
            continue
        name = re.sub(r"\s+Class [A-C]\b.*$", "", name)
        name = re.sub(r",?\s+(Inc\.?|Corp\.?|Corporation|Co\.?|plc|N\.V\.|Ltd\.?|Company)$", "", name).strip(" ,.")
        rows.append({"t": sym, "name": name, "price": price, "pct": round(pct, 3), "cap": cap, "turnover": round(traded or 0)})
    out = rank(rows)
    out.update(session=d.isoformat(), basis=f"US companies worth $10bn or more ({out['count']})")
    return out, f"US: {d}, {out['count']} companies"


# the EGX30's members grouped as readers know them: TradingView files the property developers under "Finance";
# a member not listed here falls back to its TradingView sector, renamed by SECTOR_OF
HEAT_SECTOR = {**{t: "Banks" for t in ("COMI", "ADIB", "CIEB", "QNBE", "HDBK", "SAUD", "FAIT")},
               **{t: "Financial services" for t in ("HRHO", "CCAP", "BTFH", "VLMR", "VLMRA", "CNFN", "EKHO")},
               **{t: "Real estate" for t in ("TMGH", "PHDC", "EMFD", "HELI", "ORHD", "MASR", "OCDI")},
               **{t: "Technology" for t in ("FWRY", "EFIH", "RAYA")}, "ETEL": "Telecom",
               **{t: "Basic materials" for t in ("EGAL", "MCQE", "ABUK", "MFPC", "SKPC", "ESRS", "EGCH", "KIMA")},
               "AMOC": "Energy", **{t: "Industrials" for t in ("ORAS", "ALCN", "SWDY", "ELEC")},
               **{t: "Consumer" for t in ("EAST", "EFID", "JUFO", "GBCO", "ORWE", "AUTO")},
               **{t: "Healthcare" for t in ("ISPH", "RMDA", "CLHO", "PHAR")}}
SECTOR_OF = {"Finance": "Financial services", "Technology Services": "Technology", "Electronic Technology": "Technology",
             "Non-Energy Minerals": "Basic materials", "Process Industries": "Basic materials", "Energy Minerals": "Energy",
             "Consumer Durables": "Consumer", "Consumer Non-Durables": "Consumer", "Consumer Services": "Consumer",
             "Distribution Services": "Consumer", "Retail Trade": "Consumer", "Health Technology": "Healthcare",
             "Health Services": "Healthcare", "Communications": "Telecom", "Industrial Services": "Industrials",
             "Transportation": "Industrials", "Producer Manufacturing": "Industrials", "Utilities": "Utilities"}


US_SECTOR = {"Technology Services": "Technology", "Electronic Technology": "Technology", "Finance": "Financials", "Health Technology": "Healthcare",
             "Health Services": "Healthcare", "Retail Trade": "Retail", "Consumer Non-Durables": "Consumer", "Consumer Durables": "Consumer",
             "Consumer Services": "Consumer", "Energy Minerals": "Energy", "Industrial Services": "Energy", "Producer Manufacturing": "Industrials",
             "Transportation": "Industrials", "Communications": "Telecoms", "Utilities": "Utilities", "Process Industries": "Materials",
             "Non-Energy Minerals": "Materials", "Commercial Services": "Services", "Distribution Services": "Services"}


def us_heatmap(session):
    """The 100 largest members of the S&P 500 by market value (TradingView's index membership; it has no S&P 100
    tag), each with its sector, market value, last close and
    shares traded, and change over the last session, week and month, from one request to TradingView's screener.
    Run after the US close, so the day's change is the finished session's. Two share classes of one company (Alphabet)
    are kept as the larger one only."""
    body = json.dumps({"filter": [{"left": "type", "operation": "equal", "right": "stock"}, {"left": "market_cap_basic", "operation": "greater", "right": 3e10},
                                  {"left": "is_primary", "operation": "equal", "right": True}],
                       "columns": ["name", "description", "sector", "market_cap_basic", "indexes", "close", "change", "Perf.W", "Perf.1M", "volume"],
                       "range": [0, 600], "sort": {"sortBy": "market_cap_basic", "sortOrder": "desc"}}).encode()
    req = urllib.request.Request("https://scanner.tradingview.com/america/scan", data=body, headers={"User-Agent": UA, "Content-Type": "application/json"})
    rows, seen = [], set()
    for r in json.loads(urllib.request.urlopen(req, timeout=40).read())["data"]:
        code, desc, sector, cap, idx, close, d1, w1, m1, vol = r["d"]
        if not any(i.get("name") == "S&P 500" for i in (idx or [])) or None in (cap, close, d1, w1, m1) or len(rows) >= 100:
            continue
        company = re.sub(r"\s+(Class [A-C]|Inc\.?|Corporation|Corp\.?|Company|Co\.?|plc|Incorporated|Holdings?|Group|& Co\.?|,).*$", "", desc).strip()
        if company in seen:
            continue
        seen.add(company)
        rows.append({"t": code, "name": company, "sector": US_SECTOR.get(sector, sector or "Other"), "cap": round(cap), "price": close, "vol": vol,
                     "d1": round(d1, 2), "w1": round(w1, 2), "m1": round(m1, 2)})
    if len(rows) < 60:
        raise ValueError(f"only {len(rows)} S&P 500 members found")
    return {"session": session, "index": "100 largest", "cur": "$", "rows": rows}


ALWAYS_EGX30 = {"SWDY"}


def heatmap(upto=None):
    """The EGX30's members (TradingView's index membership, so a reshuffle is followed), each with its sector, market
    value, last close and shares traded, and change over the last finished session, five sessions and 21 sessions,
    from TradingView's daily bars."""
    import tradingview
    body = json.dumps({"filter": [{"left": "type", "operation": "equal", "right": "stock"}],
                       "columns": ["name", "description", "sector", "market_cap_basic", "indexes"], "range": [0, 1000]}).encode()
    req = urllib.request.Request("https://scanner.tradingview.com/egypt/scan", data=body, headers={"User-Agent": UA, "Content-Type": "application/json"})
    # TradingView's membership misses Elsewedy (as of November 2026), so it is always included
    members = [r["d"] for r in json.loads(urllib.request.urlopen(req, timeout=30).read())["data"]
               if any(i.get("proname") == "EGX:EGX30" for i in (r["d"][4] or [])) or r["d"][0] in ALWAYS_EGX30]
    now = datetime.datetime.now(CAIRO)
    trading = now.weekday() not in (4, 5) and now.strftime("%H:%M") < "14:45"

    def closes(code):
        bars = [(t.astimezone(CAIRO).date().isoformat(), v, vol) for t, v, vol in tradingview.bars("EGX:" + code, "1D", 90 if upto else 30, volume=True)]
        if trading and bars and bars[-1][0] == now.date().isoformat():
            bars = bars[:-1]   # today's session is still trading
        return [b for b in bars if not upto or b[0] <= upto]   # upto: a backfill for an earlier desk

    rows, sessions = [], []
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        got = list(zip(members, pool.map(lambda m: _safe(closes, m[0]), members)))
    # every member is measured to the same session, the one most of them end on: a member whose bars already hold
    # the next session's first trades (e-finance's did on Nov 10) is cut back to it
    ends = [b[-1][0] for _, b in got if b]
    common = max(set(ends), key=ends.count) if ends else None
    for (code, desc, sector, cap, _), bars in got:
        bars = [b for b in (bars or []) if b[0] <= common]
        if len(bars) < 22 or not cap or bars[-1][0] != common:
            continue
        c = [b[1] for b in bars]
        sessions.append(bars[-1][0])
        rows.append({"t": code, "name": desc, "sector": HEAT_SECTOR.get(code) or SECTOR_OF.get(sector, sector), "cap": round(cap), "price": c[-1], "vol": bars[-1][2],
                     "d1": round((c[-1] / c[-2] - 1) * 100, 2), "w1": round((c[-1] / c[-6] - 1) * 100, 2), "m1": round((c[-1] / c[-22] - 1) * 100, 2)})
    # one box per company: a second share line of the same company (Valmore's dollar-priced VLMR beside its pound
    # shares, VLMRA) gives way to the more traded one
    best = {}
    for r in rows:
        if r["name"] not in best or (r["vol"] or 0) > (best[r["name"]]["vol"] or 0):
            best[r["name"]] = r
    rows = [r for r in rows if best[r["name"]] is r]
    if len(rows) < 20:
        raise RuntimeError(f"only {len(rows)} members read")
    return {"session": max(set(sessions), key=sessions.count), "rows": rows,
            "basis": "EGX30 members, sized by market value, coloured by change; TradingView"}


def _safe(fn, *a):
    try:
        return fn(*a)
    except Exception:
        return None


def leads(saved):
    """News leads for the top five gainers and losers in each market, from the last two days, then for the movers of
    sessions the desk missed ("missed"), reaching back to their session."""
    sys.path.insert(0, os.path.dirname(__file__))
    import stock_news as sn
    try:
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "daily-newsletter"))
        import articles as art
    except Exception:
        art = None
    read = []
    for m in ("egx", "us"):
        X = saved.get(m)
        if not X:
            continue
        print(f"\n# {m.upper()} {X['session']}")
        rows_ = [(r, 3) for side in ("gainers", "losers") for r in X[side][:5]]
        if X.get("missed"):
            print(f"(then the movers of earlier sessions the desk did not cover: missed)")
            rows_ += [(r, min(10, (datetime.date.today() - datetime.date.fromisoformat(r["session"])).days + 2)) for r in X["missed"] if not r.get("why")]
        for r, back in rows_:
            q = f'"{r["ar"]}"' if m == "egx" and r.get("ar") else f'"{r["name"]}" stock'
            core = (r.get("ar") or r["name"]).split()[0] if m == "egx" else r["name"].split()[0]
            try:
                rows = sn.google(q, back, arabic=(m == "egx" and bool(r.get("ar"))))
            except Exception as e:
                rows = []
            rows = [x for x in sorted(rows, key=lambda x: x[0], reverse=True) if core in x[2]][:4]
            print(f"## {r['t']} {r['pct']:+.1f}%  {r['name']}" + (f"  (missed session {r['session']})" if r.get("session") else ""))
            urls = [sn.resolve(l) for w, o, t, l in rows]
            # the pages themselves, so the reason can usually be written without opening them (articles.py)
            pages = art.read_many(urls) if art and abs(r.get("pct") or 0) >= 5 and not r.get("why") else [None] * len(rows)
            for (w, o, t, l), u, pg in zip(rows, urls, pages):
                print(f"- {w:%a %d %b} | {o} | {t}\n  {art.short(u) if art else u}")
                if pg and not pg["error"] and art.names(pg["text"], [core]):
                    print(f"  > {art.excerpt(pg['text'], 50, [core])}")
                    read.append(pg["url"])
                elif pg and pg["error"]:
                    print(f"  (page: {pg['error']})")
            if not rows:
                print("- no headlines found")
    if art and read:
        cairo = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=2)).date().isoformat()
        art.log_pages(cairo, "desk", read)


def main():
    saved = json.load(open(OUT)) if os.path.exists(OUT) else {}
    # reasons written for earlier sessions' movers, kept a month so the weekly and monthly lists can reuse them
    why_log = {}
    for name in ("egx", "us"):
        X = saved.get(name) or {}
        log = dict(X.get("why_log") or {})
        for side in ("gainers", "losers"):
            for r in X.get(side, []):
                if r.get("why"):
                    log[r["t"]] = {k: r[k] for k in ("why", "source", "url") if k in r} | {"session": X.get("session", "")}
        cutoff = (datetime.date.today() - datetime.timedelta(days=31)).isoformat()
        why_log[name] = {t: v for t, v in log.items() if v.get("session", "") >= cutoff}
    cutoff10 = (datetime.date.today() - datetime.timedelta(days=10)).isoformat()
    for name, fn in (("egx", egx), ("us", us)):
        try:
            data, line = fn()
        except Exception as e:
            data, line = None, f"{name.upper()}: failed ({e}); kept the saved session"
        if data and data["session"] >= (saved.get(name) or {}).get("session", ""):
            old = saved.get(name) or {}
            # the desk runs every other day: a session it never saw keeps its unexplained top movers in "missed"
            # until the next desk gives each a reason (then they go to why_log) or they are ten days old
            missed = [r for r in old.get("missed", []) if not r.get("why") and r.get("session", "") >= cutoff10]
            for r in old.get("missed", []):
                if r.get("why"):
                    why_log[name][r["t"]] = {k: r[k] for k in ("why", "source", "url") if k in r} | {"session": r.get("session", "")}
            if old.get("session") and old["session"] != data["session"]:
                for side in ("gainers", "losers"):
                    for r in old.get(side, [])[:5]:
                        if not r.get("why") and abs(r.get("pct") or 0) >= 5 and not any(x["t"] == r["t"] and x["session"] == old["session"] for x in missed):
                            missed.append({k: r[k] for k in ("t", "name", "ar", "price", "pct") if k in r} | {"session": old["session"]})
            data["missed"] = missed
            if old.get("session") == data["session"]:   # same session again: keep the reasons already written
                notes = {r["t"]: r for side in ("gainers", "losers") for r in old.get(side, []) if r.get("why")}
                for side in ("gainers", "losers"):
                    for r in data[side]:
                        for k in ("why", "source", "url"):
                            if r["t"] in notes and k in notes[r["t"]]:
                                r[k] = notes[r["t"]][k]
            saved[name] = data
        print(line)
        if saved.get(name) is not None:
            saved[name]["why_log"] = why_log.get(name, {})
            try:
                saved[name].update(weekly(name))
                print(f"{name.upper()} week and month: {saved[name]['week']['note']}")
            except Exception as e:
                print(f"{name.upper()} week and month: failed ({e}); kept the saved lists")
    if saved.get("egx") is not None:
        try:
            saved["egx"]["heat"] = heatmap()
            h = saved["egx"]["heat"]
            save_heat("egx", h)
            print(f"EGX30 heatmap: {h['session']}, {len(h['rows'])} members")
        except Exception as e:
            print(f"EGX30 heatmap: failed ({e}); kept the saved one")
        try:
            saved["us"]["heat"] = us_heatmap(saved["us"].get("session"))
            save_heat("us", saved["us"]["heat"])
            print(f"US heatmap: {saved['us']['heat']['session']}, {len(saved['us']['heat']['rows'])} members")
        except Exception as e:
            print(f"US heatmap: failed ({e}); kept the saved one")
    print(caps())
    saved["note"] = "Biggest gainers and losers of the last finished session across the whole market. Written by fetch_movers.py."
    with open(OUT, "w") as f:
        json.dump(saved, f, separators=(",", ":"), ensure_ascii=False)
        f.write("\n")
    if "--leads" in sys.argv:
        leads(saved)


if __name__ == "__main__":
    if "--heat-backfill" in sys.argv:
        # rebuild the EGX30 heatmap for earlier sessions from TradingView's daily bars (market values are today's):
        # python3 fetch_movers.py --heat-backfill 2026-11-12 2026-11-13 ...
        for s in sys.argv[sys.argv.index("--heat-backfill") + 1:]:
            try:
                h = heatmap(upto=s)
                if h["session"] != s:
                    print(f"{s}: no session (bars end {h['session']}); skipped")
                    continue
                save_heat("egx", h)
                print(f"{s}: {len(h['rows'])} members")
            except Exception as e:
                print(f"{s}: failed ({e})")
        sys.exit(0)
    sys.exit(main())
