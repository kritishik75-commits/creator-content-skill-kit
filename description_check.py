#!/usr/bin/env python3
"""Check a creator's own video description before upload.

Original tool: the first two lines are what viewers see before
"show more", so they should say what the video gives them. Flags an
empty or link-first opening, a wall of text with no line breaks,
hashtag stuffing, repeated links, and overpromise wording.
It never scrapes or copies anyone else's description.
"""
import argparse
import re
import sys

MAX_HASHTAGS = 15
OVERPROMISES = (
    "guaranteed viral", "100% viral", "earn guaranteed",
    "guaranteed income", "watch till end for money",
)


def check_description(text):
    issues = []
    stripped = text.strip()
    if not stripped:
        return {"issues": ["description is empty"], "ok": False, "score": 0}
    lines = [ln.strip() for ln in stripped.splitlines() if ln.strip()]
    first_two = " ".join(lines[:2])
    if lines and lines[0].startswith(("http://", "https://")):
        issues.append("first line is a bare link; lead with what the viewer gets")
    if len(first_two) < 40:
        issues.append("first two lines are under 40 characters; say what the video covers")
    if len(lines) == 1 and len(stripped) > 300:
        issues.append("one long paragraph over 300 characters; add line breaks")
    hashtags = re.findall(r"#[A-Za-z0-9_]+", stripped)
    if len(hashtags) > MAX_HASHTAGS:
        issues.append(f"{len(hashtags)} hashtags: over {MAX_HASHTAGS}, platforms may ignore them")
    links = re.findall(r"https?://\S+", stripped)
    seen = set()
    for link in links:
        if link in seen:
            issues.append(f"link repeated: {link}")
        seen.add(link)
    lowered = stripped.lower()
    for phrase in OVERPROMISES:
        if phrase in lowered:
            issues.append(f"overpromise wording: '{phrase}'")
    score = max(0, 100 - 20 * len(issues))
    return {"issues": issues, "ok": not issues, "score": score}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", help="read the description from a text file")
    parser.add_argument("text", nargs="*", help="description text")
    args = parser.parse_args(argv)
    if args.file:
        with open(args.file, encoding="utf-8") as fh:
            text = fh.read()
    elif args.text:
        text = " ".join(args.text)
    else:
        parser.error("give description text or --file")
    result = check_description(text)
    for issue in result["issues"]:
        print(f"- {issue}")
    print(f"Score: {result['score']}/100")
    print("OK: ready to upload" if result["ok"] else "Fix the issues above before uploading")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
