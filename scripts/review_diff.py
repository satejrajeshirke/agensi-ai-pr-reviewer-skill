"""Static diff analyzer for common security and code quality issues."""

from __future__ import annotations

import argparse
import json
import re
from typing import Dict, List


RULES = [
    ("high", "hardcoded_secret", re.compile(r"(api_key|secret|password)\s*=\s*['\"][^'\"]{6,}['\"]", re.I)),
    ("high", "unsafe_eval", re.compile(r"\beval\s*\(")),
    ("medium", "bare_except", re.compile(r"^\+\s*except\s*:", re.M)),
    ("low", "debug_print", re.compile(r"^\+\s*print\s*\(", re.M)),
]


def review_diff(diff_text: str) -> List[Dict[str, str]]:
    findings: List[Dict[str, str]] = []
    for severity, rule_id, pattern in RULES:
        if pattern.search(diff_text):
            findings.append({"severity": severity, "rule": rule_id})
    return findings


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze a unified diff for PR review findings.")
    parser.add_argument("--diff", required=True, help="Unified diff text")
    args = parser.parse_args()
    print(json.dumps(review_diff(args.diff), indent=2))


if __name__ == "__main__":
    main()
