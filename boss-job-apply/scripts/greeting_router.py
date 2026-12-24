#!/usr/bin/env python3
"""Select the two-track BOSS greeting template.

Regular Java/AI-application roles reuse the existing account preset or regular
template. FDE / forward-deployed / frontier-deployment roles use the FDE
template, which mentions the Feishu FDE certificate.

Usage:
    python greeting_router.py --profile profile.json \
        --keyword "FDE" --title "Forward Deployed Engineer" --jd "..."
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

DEFAULT_SIGNALS = [
    "fde",
    "forward deployed",
    "forward deployed engineer",
    "前沿部署",
    "前线部署",
    "飞书 fde",
    "豆包 fde",
]


def load_profile(path: str | None) -> dict[str, Any]:
    if not path:
        return {}
    profile = json.loads(Path(path).read_text(encoding="utf-8"))
    return profile if isinstance(profile, dict) else {}


def choose_template(profile: dict[str, Any], keyword: str, title: str, jd: str) -> dict[str, Any]:
    tpl = profile.get("greeting_templates", {})
    routing = tpl.get("routing", {})
    signals = [s.lower() for s in routing.get("fde_signals", DEFAULT_SIGNALS)]
    haystack = "\n".join(part for part in (keyword, title, jd) if part).lower()
    track = "fde" if any(signal in haystack for signal in signals) else routing.get("default", "regular")

    templates = tpl.get("templates", {})
    if not templates:
        templates = {"regular": tpl.get("regular", {}), "fde": tpl.get("fde", {})}
    selected = templates.get(track, {})

    return {
        "track": track,
        "certificate": selected.get("certificate", ""),
        "text": selected.get("text", ""),
        "channel": selected.get("channel", ""),
        "matched_signals": [signal for signal in signals if signal in haystack],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Select BOSS greeting track")
    parser.add_argument("--profile", help="profile.json path")
    parser.add_argument("--keyword", default="", help="search keyword")
    parser.add_argument("--title", default="", help="job title")
    parser.add_argument("--jd", default="", help="job description")
    args = parser.parse_args()

    result = choose_template(load_profile(args.profile), args.keyword, args.title, args.jd)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
