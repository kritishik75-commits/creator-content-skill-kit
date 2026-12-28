#!/usr/bin/env python3
"""Check a pinned comment draft: one question, no link spam, readable length.
Original tool by MD MODASSIR AKHTAR. No copied code."""
import argparse, re, sys

OVERPROMISE = ["guaranteed", "100% viral", "earn money fast", "free iphone"]
SPAM = ["sub4sub", "follow4follow", "check my channel", "first comment"]

def check(text):
    issues, score = [], 100
    t = text.strip()
    if not t:
        return 0, ["empty comment"]
    if len(t) > 280:
        issues.append("over 280 chars - pinned comments should scan in 2 seconds"); score -= 20
    if "?" not in t:
        issues.append("no question - pinned comments work best asking one clear thing"); score -= 25
    if t.count("?") > 2:
        issues.append("too many questions - ask one"); score -= 10
    links = re.findall(r"https?://\S+", t)
    if len(links) > 1:
        issues.append("more than one link - looks like spam"); score -= 20
    low = t.lower()
    for w in OVERPROMISE:
        if w in low:
            issues.append(f"overpromise phrase: {w}"); score -= 25
    for w in SPAM:
        if w in low:
            issues.append(f"spam phrase: {w}"); score -= 20
    if t == t.upper() and len(t) > 20:
        issues.append("all caps - reads as shouting"); score -= 15
    if t.count("!") > 3:
        issues.append("too many exclamation marks"); score -= 10
    return max(score, 0), issues

def main():
    p = argparse.ArgumentParser(description="Score a pinned-comment draft 0-100")
    p.add_argument("text", nargs="+", help="pinned comment text")
    a = p.parse_args()
    score, issues = check(" ".join(a.text))
    print(f"Score: {score}/100")
    for i in issues:
        print(f"- {i}")
    if not issues:
        print("Looks good: one clear question, no spam signals.")
    return 0 if score >= 60 else 1

if __name__ == "__main__":
    sys.exit(main())
