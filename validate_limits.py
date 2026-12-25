#!/usr/bin/env python3
"""Check text length against 2026 social, SMS, and SEO character limits."""
import argparse, json
from pathlib import Path

DATA = json.loads(Path(__file__).with_name("platform_limits_2026.json").read_text())["limits"]

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--text", default="Exact limits prevent silent truncation on X, Bluesky, and SMS.")
    a = ap.parse_args()
    n = len(a.text)
    report = {k: {"len": n, "limit": v["chars"], "ok": n <= v["chars"]} for k, v in DATA.items()}
    print(json.dumps(report, indent=2))
