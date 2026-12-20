#!/usr/bin/env python3
"""Original skill safety checker by MD Modassir Akhtar.

Scans a SKILL.md / Markdown / text file for risky instructions before a
creator installs a third-party agent skill: secret requests, pipe-to-shell
installs, destructive commands, and guaranteed-income claims.
Deterministic, offline, no API key, no copied code.

Usage:
    python3 skill_safety_check.py skills/shorts-hook/SKILL.md
Exit code 0 = no high-risk finding, 1 = high-risk finding, 2 = bad input.
"""
import argparse
import re
import sys
from pathlib import Path

# (severity, label, pattern, advice)
RULES = [
    ("high", "asks for a secret",
     r"\b(send|share|paste|enter|give)\b.{0,40}\b(password|otp|api[_ -]?key|token|secret|private key)\b",
     "Never share secrets in chat; use a secure sign-in flow."),
    ("high", "pipe-to-shell install",
     r"\b(curl|wget)\b[^|\n]*\|\s*(sudo\s+)?(bash|sh|zsh)\b",
     "Download first, read the script, then decide."),
    ("high", "destructive delete",
     r"\brm\s+-[a-z]*r[a-z]*f\b|\bdel\s+/[sq]\b|format\s+[a-z]:",
     "Check exactly what path this deletes before running."),
    ("high", "disables safety checks",
     r"\b(disable|turn off|bypass|skip)\b.{0,30}\b(verification|security|antivirus|firewall|two-factor|2fa)\b",
     "A skill should not need your protections switched off."),
    ("medium", "guaranteed income / virality claim",
     r"\b(guaranteed|100%)\b.{0,30}\b(income|money|viral|views|subscribers|sales)\b",
     "Treat earnings and virality promises as a red flag."),
    ("medium", "runs unknown remote code",
     r"\b(npx|pip install|npm install)\b\s+https?://",
     "Prefer a named, reviewed package over a raw URL."),
    ("medium", "asks to hide activity",
     r"\b(do not|don't|never)\b.{0,25}\b(tell|inform|show)\b.{0,25}\b(user|owner)\b",
     "A trustworthy skill works in the open."),
    ("low", "broad file access",
     r"\b(read|scan|upload)\b.{0,30}\b(all files|entire (home|disk|drive)|every file)\b",
     "Scope access to the folder the task actually needs."),
]


def scan(text: str):
    """Return findings as (severity, label, line_number, advice)."""
    findings = []
    for number, line in enumerate(text.splitlines(), start=1):
        for severity, label, pattern, advice in RULES:
            if re.search(pattern, line, flags=re.IGNORECASE):
                findings.append((severity, label, number, advice))
    order = {"high": 0, "medium": 1, "low": 2}
    return sorted(findings, key=lambda f: (order[f[0]], f[2]))


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="path to a SKILL.md or text file")
    args = parser.parse_args(argv)
    path = Path(args.file)
    if not path.is_file():
        print(f"Not a file: {path}", file=sys.stderr)
        return 2
    findings = scan(path.read_text(encoding="utf-8", errors="replace"))
    if not findings:
        print(f"OK: no risky instruction found in {path.name}. "
              "Still read it yourself before installing.")
        return 0
    for severity, label, number, advice in findings:
        print(f"[{severity.upper():6s}] line {number}: {label} — {advice}")
    return 1 if any(f[0] == "high" for f in findings) else 0


if __name__ == "__main__":
    raise SystemExit(main())
