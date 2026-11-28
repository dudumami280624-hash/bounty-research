"""Recover structural export checkpoints from actual Actions logs; no vendor rows.
Usage: python audit_snapshot_run_log.py job.log
"""
import json
import re
import sys
from collections import Counter

def audit(log):
    basis = Counter()
    successes = {}
    failures = set()
    for line in log.splitlines():
        match = re.search(r'Absent or mixed source adjustment basis: (\[[^\]]*\])', line)
        if match:
            basis[match.group(1)] += 1
        try:
            row = json.loads(line[line.index("{"):])
        except (ValueError, TypeError):
            continue
        if not isinstance(row, dict) or not row.get("symbol"):
            continue
        symbol = row["symbol"]
        if row.get("rows") and row.get("sha256"):
            if symbol in successes and successes[symbol] != row:
                raise ValueError("Conflicting export checkpoint: " + symbol)
            successes[symbol] = row
        elif row.get("error"):
            failures.add(symbol)
    if failures.intersection(successes):
        raise ValueError("Conflicting success and failure")
    if sum(basis.values()) != len(failures):
        raise ValueError("Coverage and integration counts disagree")
    return dict(successful=len(successes), failed=len(failures),
                structural_rows=sum(r["rows"] for r in successes.values()),
                basis_counts=dict(basis), checkpoints=successes,
                failed_symbols=sorted(failures), eligible_signals=0,
                limitation="Log evidence only; no raw rows or adjustment verification")

if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as f:
        print(json.dumps(audit(f.read()), indent=2))
