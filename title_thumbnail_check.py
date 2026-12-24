#!/usr/bin/env python3
"""Original title + thumbnail-text pair checker for small creators.

The title and the words burned onto a thumbnail should add to each other,
not repeat each other: on a phone feed a viewer reads both in about a
second. This checks one pair you wrote yourself - length, word overlap,
shouting, punctuation spam and overpromise words - and scores it.
It fetches nothing and copies no other channel's packaging.
"""
import argparse, re, sys

STOP = {"the", "a", "an", "of", "to", "in", "on", "for", "and", "is",
        "ka", "ki", "ke", "mein", "hai", "aur", "se", "ko"}
OVERPROMISE = ["guaranteed", "100%", "viral", "secret trick", "overnight",
               "no one tells", "shocking truth", "earn daily", "free money"]


def words(text):
    return [w.lower() for w in re.findall(r"[A-Za-z0-9%']+", text)]


def check_pair(title, thumbnail_text):
    """Return {'score': 0-100, 'issues': [...], 'overlap': [...]}."""
    issues, score = [], 100
    t_words, th_words = words(title), words(thumbnail_text)

    if not title.strip():
        issues.append("title is empty"); score -= 50
    elif len(title) > 70:
        issues.append(f"title is {len(title)} chars - likely cut off on mobile (aim <=70)")
        score -= 15
    elif len(title) < 20:
        issues.append("title is very short - add the searchable topic words")
        score -= 10

    if not thumbnail_text.strip():
        issues.append("thumbnail text is empty - 2-4 big words help on a small feed")
        score -= 20
    elif len(th_words) > 4:
        issues.append(f"thumbnail has {len(th_words)} words - aim for 2-4 big words")
        score -= 15
    if len(thumbnail_text) > 24:
        issues.append("thumbnail text is long - it will shrink to unreadable on a phone")
        score -= 10

    meaningful = [w for w in th_words if w not in STOP]
    overlap = sorted({w for w in meaningful if w in t_words})
    if meaningful and len(overlap) / len(meaningful) > 0.5:
        issues.append("thumbnail mostly repeats the title (" + ", ".join(overlap)
                      + ") - make it add a new angle instead")
        score -= 20

    letters = [c for c in title if c.isalpha()]
    if letters and sum(c.isupper() for c in letters) / len(letters) > 0.7 and len(title) > 12:
        issues.append("title is mostly ALL CAPS - reads as shouting, harder to scan")
        score -= 10
    if len(re.findall(r"[!?]{2,}", title + " " + thumbnail_text)):
        issues.append("repeated !! / ?? punctuation - one mark is enough")
        score -= 5
    low = (title + " " + thumbnail_text).lower()
    for phrase in OVERPROMISE:
        if phrase in low:
            issues.append(f"overpromise wording: '{phrase}' - promise only what the video delivers")
            score -= 15
    return {"score": max(score, 0), "issues": issues, "overlap": overlap}


def main(argv=None):
    p = argparse.ArgumentParser(description="Check a title + thumbnail-text pair")
    p.add_argument("--title", required=True)
    p.add_argument("--thumb", required=True, help="words written on the thumbnail")
    args = p.parse_args(argv)
    r = check_pair(args.title, args.thumb)
    print(f"score {r['score']}/100")
    for issue in r["issues"]:
        print(" -", issue)
    if not r["issues"]:
        print(" - pair looks clean: title and thumbnail add to each other")
    return 0


if __name__ == "__main__":
    sys.exit(main())
