"""Exploratory replay. Reads restricted local inputs and prints aggregates only."""
import hashlib
import json
import sys
from datetime import date
from pathlib import Path
from statistics import mean
from zipfile import ZipFile

SYMBOLS = ("NVDA", "AAPL", "KO", "SPY", "QQQ")
HORIZONS = (20, 60, 120, 250)
SPLIT = date(2026, 1, 1)
EXPECTED_SHA256 = "1d699f1101ee7a5f7aec59513c27fc9e979d7d893907a55f5e0fd1f59e367348"


def load(archive):
    series = {}
    assert hashlib.sha256(archive.read_bytes()).hexdigest() == EXPECTED_SHA256
    with ZipFile(archive) as bundle:
        for symbol in SYMBOLS:
            rows = json.loads(bundle.read(f"twelve-{symbol}-daily.json"))["data"]["values"]
            observations = sorted(
                (date.fromisoformat(x["datetime"]), float(x["close"]), int(x["volume"])) for x in rows
            )
            assert len(observations) == len({row[0] for row in observations}) == 500
            assert all(close > 0 and volume > 0 for _, close, volume in observations)
            series[symbol] = observations
    assert all([row[0] for row in x] == [row[0] for row in series["NVDA"]] for x in series.values())
    return series


def events(series, horizon):
    for symbol, rows in series.items():
        for i in range(20, len(rows) - 2 - horizon):
            previous, event = rows[i - 1][1], rows[i][1]
            if event <= previous or rows[i][2] < 2 * mean(x[2] for x in rows[i - 20:i]):
                continue
            decision, after = rows[i + 2], rows[i + 2 + horizon]
            has_retained = decision[1] >= (previous + event) / 2
            result = 100 * (after[1] / decision[1] - 1)
            yield symbol, decision[0], after[0], has_retained, result


def summary(rows):
    r = [x[-1] for x in rows]
    return dict(n=len(r), dates=len({x[1] for x in rows}), positive=sum(v > 0 for v in r),
                mean_pct=round(mean(r), 4) if r else None)


def nonoverlap(rows):
    selected = []
    for row in sorted(rows, key=lambda x: (x[1], SYMBOLS.index(x[0]))):
        if not selected or row[1] > selected[-1][2]:
            selected.append(row)
    return selected


def table(series):
    payload = {}
    for h in HORIZONS:
        rows = list(events(series, h))
        crossing = [x for x in rows if x[1] < SPLIT <= x[2]]
        record = {"crossing_split_excluded": summary(crossing)}
        for period in ("pre-2026", "2026"):
            pool = [x for x in rows if (x[2] < SPLIT if period == "pre-2026" else x[1] >= SPLIT)]
            row = {}
            for label, sample in [("all_observations", pool), ("time_disjoint", nonoverlap(pool))]:
                row[label] = dict(all=summary(sample), kept=summary([x for x in sample if x[3]]),
                                  lost=summary([x for x in sample if not x[3]]))
            record[period] = row
        payload[str(h)] = record
    return payload


if __name__ == "__main__":
    print(json.dumps(table(load(Path(sys.argv[1]))), indent=2))
