#!/usr/bin/env python3
"""Original chapter-timestamp builder for your own long videos.

YouTube chapters help a viewer jump to the part they came for, but they
only activate when the first timestamp is 00:00, there are at least
three chapters, and each chapter is at least 10 seconds long. Feed this
tool your own outline - one section per line as "seconds | title" (how
long that section runs) - and it prints a paste-ready chapter list and
flags sections that would break those rules. It fetches nothing and
copies no other channel's chapters.
"""
import argparse, sys

MIN_GAP = 10          # seconds; shorter chapters stop YouTube activating them
MIN_CHAPTERS = 3
MAX_TITLE = 60


def parse_outline(text):
    """Return [(seconds, title), ...] from 'seconds | title' lines."""
    sections = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if "|" not in line:
            raise ValueError(f"line needs 'seconds | title': {line!r}")
        secs, title = line.split("|", 1)
        sections.append((int(secs.strip()), title.strip()))
    return sections


def fmt(seconds):
    h, rem = divmod(int(seconds), 3600)
    m, s = divmod(rem, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def build_chapters(sections):
    """Return {'lines': [...], 'issues': [...]} for [(seconds, title)]."""
    issues, lines, at = [], [], 0
    if len(sections) < MIN_CHAPTERS:
        issues.append(f"only {len(sections)} section(s) - chapters need at least {MIN_CHAPTERS}")
    for i, (secs, title) in enumerate(sections):
        if secs <= 0:
            issues.append(f"section {i + 1} ({title!r}) has non-positive length {secs}s")
        elif secs < MIN_GAP and i < len(sections) - 1:
            issues.append(f"section {i + 1} ({title!r}) is {secs}s - under the {MIN_GAP}s minimum, merge it with a neighbour")
        if not title:
            issues.append(f"section {i + 1} has an empty title")
        elif len(title) > MAX_TITLE:
            issues.append(f"chapter title {title!r} is {len(title)} chars - aim for <= {MAX_TITLE} so it stays readable")
        lines.append(f"{fmt(at)} {title}")
        at += max(secs, 0)
    return {"lines": lines, "issues": issues, "total_seconds": at}


def main(argv=None):
    p = argparse.ArgumentParser(description="Build YouTube chapters from your own outline")
    p.add_argument("outline", help="text file, one 'seconds | title' line per section")
    a = p.parse_args(argv)
    with open(a.outline, encoding="utf-8") as fh:
        result = build_chapters(parse_outline(fh.read()))
    print("\n".join(result["lines"]))
    for issue in result["issues"]:
        print(f"  ! {issue}", file=sys.stderr)
    print(f"# total {fmt(result['total_seconds'])}", file=sys.stderr)
    return 1 if result["issues"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
