#!/usr/bin/env python3
"""Check a creator's own hashtag list before posting.

Original tool: flags too many hashtags (platforms ignore or penalise
hashtag stuffing), duplicates, generic spam tags, over-long tags and
tags with spaces/punctuation that will not parse as one hashtag.
It never scrapes or copies anyone else's tags.
"""
import argparse
import re
import sys

GENERIC = {
    "viral", "fyp", "foryou", "foryoupage", "trending", "trend",
    "followme", "like4like", "sub4sub", "follow4follow", "viralvideo",
}
MAX_RECOMMENDED = 15
MAX_TAG_LENGTH = 30


def parse_tags(text):
    """Split on whitespace/commas, keep leading # tags as written."""
    return [t for t in re.split(r"[\s,]+", text.strip()) if t]


def check_hashtags(text):
    tags = parse_tags(text)
    issues = []
    if not tags:
        return {"tags": [], "issues": ["no hashtags found"], "ok": False}
    if len(tags) > MAX_RECOMMENDED:
        issues.append(
            f"{len(tags)} hashtags: over {MAX_RECOMMENDED}, platforms may ignore all of them"
        )
    seen = {}
    for tag in tags:
        if not tag.startswith("#"):
            issues.append(f"'{tag}' has no leading #")
            continue
        body = tag[1:]
        if not body:
            issues.append("empty hashtag '#'")
            continue
        if not re.fullmatch(r"[A-Za-z0-9_]+", body):
            issues.append(f"'{tag}' contains characters that break a hashtag")
        if len(body) > MAX_TAG_LENGTH:
            issues.append(f"'{tag}' is over {MAX_TAG_LENGTH} characters, hard to read/search")
        key = body.lower()
        if key in seen:
            issues.append(f"'{tag}' is a duplicate of '{seen[key]}'")
        else:
            seen[key] = tag
        if key in GENERIC:
            issues.append(f"'{tag}' is a generic spam tag, use a topic tag instead")
        if body.isdigit():
            issues.append(f"'{tag}' is numbers only, add a word so it is searchable")
    return {"tags": tags, "issues": issues, "ok": not issues}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tags", nargs="*", help="hashtags, e.g. '#history #radar'")
    parser.add_argument("--file", help="read hashtags from a text file instead")
    args = parser.parse_args(argv)
    text = ""
    if args.file:
        with open(args.file, encoding="utf-8") as fh:
            text = fh.read()
    elif args.tags:
        text = " ".join(args.tags)
    else:
        parser.error("give hashtags or --file")
    result = check_hashtags(text)
    print(f"{len(result['tags'])} hashtag(s) checked")
    for issue in result["issues"]:
        print(f"- {issue}")
    print("OK: ready to post" if result["ok"] else "Fix the issues above before posting")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
