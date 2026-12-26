#!/usr/bin/env python3
"""Small reference checklist accompanying the working note.

This is intentionally not a validator of scientific correctness. It only makes
missing reporting items visible.
"""
from __future__ import annotations
import json, sys
CHECKS = ("crs", "nodata", "temporal_alignment", "units", "environment", "availability")
def review(record: dict) -> dict:
    rows = {}
    for key in CHECKS:
        item = record.get(key) or {}
        status = item.get("status", "missing")
        evidence = str(item.get("evidence", "")).strip()
        ok = status == "reported" and bool(evidence)
        rows[key] = {"complete": ok, "status": status, "evidence": evidence}
    return {"complete": all(r["complete"] for r in rows.values()), "checks": rows}
if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: reporting_checklist.py record.json")
    print(json.dumps(review(json.load(open(sys.argv[1]))), indent=2))
