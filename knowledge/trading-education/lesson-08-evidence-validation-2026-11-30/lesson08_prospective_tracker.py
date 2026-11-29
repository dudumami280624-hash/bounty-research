"""Frozen v1. Print event status only, without distributing input prices or volume."""
import argparse
import csv
import json
from datetime import date, datetime, time, timezone
from decimal import Decimal
from pathlib import Path
from zoneinfo import ZoneInfo

from lesson08_retention_pilot import HORIZONS, SYMBOLS, load


FIRST_EVENT = date(2026, 12, 1)
ET = ZoneInfo("America/New_York")


def additions(path, session_path, seed_dates):
    if path is None:
        return {}
    post = {}
    with path.open(encoding="utf-8-sig", newline="") as handle:
        for r in csv.DictReader(handle):
            symbol, day = r["symbol"], date.fromisoformat(r["date"])
            if symbol not in SYMBOLS or day.weekday() >= 5:
                raise ValueError(f"Unsupported continuation key: {symbol}, {day}")
            v, c = int(r["volume"]), Decimal(r["close"])
            received = datetime.fromisoformat(r["captured_at"])
            if received.utcoffset() is None or received.astimezone(ET) < datetime.combine(day, time(16), ET):
                raise ValueError(f"Capture must be timestamped after the ordinary close: {symbol}, {day}")
            if v <= 0 or not c.is_finite() or c <= 0 or not r["source_url"].startswith(
                ("https://stockanalysis.com/stocks/", "https://stockanalysis.com/etf/")
            ):
                raise ValueError(f"Invalid observation or source: {symbol}, {day}")
            if symbol in post.setdefault(day, {}):
                raise ValueError(f"Duplicate: {symbol}, {day}")
            post[day][symbol] = (day, c, v, received, r["source_url"])
    for day, rows in post.items():
        if set(rows) != set(SYMBOLS):
            raise ValueError(f"Incomplete cross-section: {day}")
    with session_path.open(encoding="utf-8-sig") as handle:
        expected = [date.fromisoformat(row["date"]) for row in csv.DictReader(handle)]
    if expected != sorted(post) or expected[:20] != seed_dates[-20:]:
        raise ValueError("Dates must match the independently checked exchange-session list including the warmup.")
    if any(day >= FIRST_EVENT for day in expected) and date(2026, 11, 30) not in post:
        raise ValueError("Missing the Nov 30 session between the seed and first prospective event.")
    return post


def run(seed, post, as_of):
    session_days = sorted(post)
    ready_days = [d for d in session_days if all(row[3] <= as_of for row in post[d].values())]
    if ready_days != session_days[:len(ready_days)]:
        raise ValueError("Completed captured sessions must form a chronological prefix.")
    events = []
    mature = {str(h): dict(mature=0, positive=0, kept_mature=0, kept_positive=0) for h in HORIZONS}
    for symbol in SYMBOLS:
        rows = [post[d][symbol][:3] for d in ready_days]
        for i in range(20, len(rows)):
            day, close, volume = rows[i]
            prior = rows[i - 1][1]
            if day < FIRST_EVENT or close <= prior or 20 * volume < 2 * sum(r[2] for r in rows[i-20:i]):
                continue
            record = {"symbol": symbol, "event_date": str(day), "observed_at": post[day][symbol][3].isoformat(),
                      "event_source": post[day][symbol][4], "decision_date": None, "kept_at_least_half": None,
                      "outcome_positive": {str(h): None for h in HORIZONS}}
            events.append(record)
            j = i + 2
            if j >= len(rows):
                continue
            record["decision_date"] = str(rows[j][0])
            record["decision_captured_at"] = post[rows[j][0]][symbol][3].isoformat()
            kept = 2 * rows[j][1] >= prior + close
            record["kept_at_least_half"] = kept
            for h in HORIZONS:
                if j + h >= len(rows):
                    continue
                positive = rows[j+h][1] > rows[j][1]
                record["outcome_positive"][str(h)] = positive
                rec = mature[str(h)]
                rec["mature"] += 1
                rec["positive"] += positive
                rec["kept_mature"] += kept
                rec["kept_positive"] += kept and positive
    return {"first_event_date_et": str(FIRST_EVENT), "latest_input_date_et": str((ready_days or [seed["NVDA"][-1][0]])[-1]),
            "captured_prospective_sessions": sum(d >= FIRST_EVENT for d in ready_days),
            "events": sorted(events, key=lambda r: (r["event_date"], r["symbol"])),
            "mature_outcomes": mature}


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("existing_artifact", type=Path)
    p.add_argument("--extra", type=Path, help="CSV: symbol,date,close,volume,captured_at,source_url")
    p.add_argument("--sessions", type=Path, help="Checked exchange-session schedule CSV: date")
    args = p.parse_args()
    if (args.extra is None) != (args.sessions is None):
        p.error("--extra and --sessions are required together")
    seed = load(args.existing_artifact)
    post = additions(args.extra, args.sessions, [r[0] for r in seed["NVDA"]])
    print(json.dumps(run(seed, post, datetime.now(timezone.utc)), indent=2))
