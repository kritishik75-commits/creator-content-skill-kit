#!/usr/bin/env python3
"""Check a community-post draft before posting: clear hook, one call to action,
no spam signals. Original tool by MD MODASSIR AKHTAR. No copied code."""
import argparse, re, sys

OVERPROMISE = ["guaranteed", "100% viral", "earn money fast", "get rich", "free iphone"]
SPAM = ["sub4sub", "follow4follow", "like4like", "check my channel"]
CTA_WORDS = ["vote", "comment", "which", "choose", "tell me", "watch", "join", "reply", "?"]

def check(text):
    issues, score = [], 100
    t = text.strip()
    if not t:
        return 0, ["empty post"]
    first_line = t.splitlines()[0].strip()
    if len(first_line) > 120:
        issues.append("first line over 120 chars - the hook gets cut off in feeds"); score -= 15
    if len(t) > 1000:
        issues.append("over 1000 chars - community posts should stay scannable"); score -= 15
    if len(t) < 20:
        issues.append("under 20 chars - too thin to give viewers a reason to respond"); score -= 15
    low = t.lower()
    if not any(w in low for w in CTA_WORDS):
        issues.append("no call to action - ask a question or invite a vote/comment"); score -= 25
    if t.count("?") > 3:
        issues.append("too many questions - ask one clear thing"); score -= 10
    links = re.findall(r"https?://\S+", t)
    if len(links) > 1:
        issues.append("more than one link - looks like spam"); score -= 20
    if links and t.startswith(links[0]):
        issues.append("starts with a link - lead with the hook, link last"); score -= 15
    hashtags = re.findall(r"#\w+", t)
    if len(hashtags) > 5:
        issues.append("more than 5 hashtags - reads as hashtag stuffing"); score -= 15
    if len(hashtags) != len({h.lower() for h in hashtags}):
        issues.append("duplicate hashtags"); score -= 10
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
    p = argparse.ArgumentParser(description="Score a community-post draft 0-100")
    p.add_argument("text", nargs="+", help="community post text")
    a = p.parse_args()
    score, issues = check(" ".join(a.text))
    print(f"Score: {score}/100")
    for i in issues:
        print(f"- {i}")
    if not issues:
        print("Looks good: clear hook, one call to action, no spam signals.")
    return 0 if score >= 60 else 1

if __name__ == "__main__":
    sys.exit(main())
