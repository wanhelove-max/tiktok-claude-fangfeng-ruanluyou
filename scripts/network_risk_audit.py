#!/usr/bin/env python3
"""CLI entrypoint for Cross-border Anti-Ban Audit & Soft-Router Multi-WiFi Planner."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from ruanluyou_planner.core import build_isolation_plan, format_markdown


def main() -> int:
    parser = argparse.ArgumentParser(description="Cross-border anti-ban audit & soft-router isolation planner.")
    parser.add_argument("--devices", type=int, default=3, help="Number of devices to isolate (default: 3)")
    parser.add_argument("--region", default="US", help="Target region code (US/UK/DE/JP/SG)")
    parser.add_argument("--json", action="store_true", help="Output structured JSON")
    args = parser.parse_args()

    plan = build_isolation_plan(devices=args.devices, region=args.region)
    if args.json:
        print(json.dumps(plan, ensure_ascii=False, indent=2))
    else:
        print(format_markdown(plan))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
