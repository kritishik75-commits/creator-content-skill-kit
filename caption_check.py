#!/usr/bin/env python3
"""Caption readability checker for creators. Original work, stdlib only.

Reads an .srt file the creator made and flags cues viewers cannot read in
time: too many characters per second, over-long lines, cues that flash by,
overlapping cues, and ALL-CAPS shouting. It edits nothing and downloads
nothing; it only reports, so the creator fixes their own captions.
"""
import argparse
import re
import sys

MAX_CPS = 20.0        # characters per second a viewer can comfortably read
MAX_LINE = 42         # characters per caption line
MIN_DURATION = 1.0    # seconds; shorter cues flash past unread
TIME_RE = re.compile(
    r"(\d+):(\d{2}):(\d{2})[,.](\d{3})\s*-->\s*(\d+):(\d{2}):(\d{2})[,.](\d{3})"
)


def _seconds(h, m, s, ms):
    return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000.0


def parse_srt(text):
    """Return [{'start': float, 'end': float, 'lines': [str]}] from SRT text."""
    cues = []
    for block in re.split(r"\n\s*\n", text.strip()):
        lines = [ln.strip() for ln in block.splitlines() if ln.strip()]
        for i, line in enumerate(lines):
            match = TIME_RE.search(line)
            if match:
                g = match.groups()
                cues.append({
                    "start": _seconds(*g[:4]),
                    "end": _seconds(*g[4:]),
                    "lines": lines[i + 1:],
                })
                break
    return cues


def check_cues(cues):
    """Return a list of human-readable problems, one string per issue."""
    problems = []
    for idx, cue in enumerate(cues, 1):
        text = " ".join(cue["lines"])
        duration = cue["end"] - cue["start"]
        if duration <= 0:
            problems.append(f"cue {idx}: end is not after start")
            continue
        if duration < MIN_DURATION:
            problems.append(f"cue {idx}: only {duration:.1f}s on screen, too fast to read")
        cps = len(text) / duration
        if cps > MAX_CPS:
            problems.append(
                f"cue {idx}: {cps:.0f} chars/sec (aim under {MAX_CPS:.0f}) — split or shorten: {text[:50]!r}"
            )
        for line in cue["lines"]:
            if len(line) > MAX_LINE:
                problems.append(f"cue {idx}: line is {len(line)} chars (aim under {MAX_LINE})")
        letters = [c for c in text if c.isalpha()]
        if len(letters) > 8 and all(c.isupper() for c in letters):
            problems.append(f"cue {idx}: ALL CAPS reads as shouting")
        if idx > 1 and cue["start"] < cues[idx - 2]["end"]:
            problems.append(f"cue {idx}: overlaps the previous cue")
    return problems


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check .srt caption readability")
    parser.add_argument("file", help="path to your own .srt caption file")
    args = parser.parse_args(argv)
    with open(args.file, encoding="utf-8") as fh:
        cues = parse_srt(fh.read())
    if not cues:
        print("No cues found — is this an .srt file?")
        return 1
    problems = check_cues(cues)
    print(f"{len(cues)} cues checked, {len(problems)} problem(s)")
    for problem in problems:
        print("-", problem)
    if not problems:
        print("Captions look readable. Still watch once with sound off before uploading.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
