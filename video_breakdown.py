#!/usr/bin/env python3
"""Turn your own timestamped viewing notes into an original remake plan.

Written from scratch. It never downloads, transcribes or copies a video:
you write short notes while watching a reference, and this tool measures
pacing (segment lengths, hook timing, CTA placement) so you can plan an
original video with similar energy but your own script, visuals and title.
"""
import argparse
import re
import sys

LINE = re.compile(r"^\s*(?:(\d+):)?(\d{1,2}):(\d{2})\s+(.+?)\s*$")
CTA_WORDS = ("subscribe", "follow", "comment", "share", "link", "join")
CURIOSITY_WORDS = ("why", "secret", "mistake", "never", "wait", "but", "how")


def parse_notes(text):
    """Return sorted [(seconds, label)] from 'M:SS label' lines."""
    rows = []
    for line in text.splitlines():
        m = LINE.match(line)
        if not m:
            continue
        hours = int(m.group(1) or 0)
        seconds = hours * 3600 + int(m.group(2)) * 60 + int(m.group(3))
        rows.append((seconds, m.group(4).strip()))
    return sorted(rows)


def analyse(rows, total_seconds=None):
    if len(rows) < 2:
        raise ValueError("need at least two timestamped notes")
    ends = [r[0] for r in rows[1:]] + [total_seconds or rows[-1][0] + 5]
    durations = [max(0, e - s) for (s, _), e in zip(rows, ends)]
    labels = " ".join(label.lower() for _, label in rows)
    return {
        "segments": len(rows),
        "avg_segment": round(sum(durations) / len(durations), 1),
        "longest_segment": max(durations),
        "first_note_at": rows[0][0],
        "hook_early": rows[0][0] <= 5,
        "cta_found": any(w in labels for w in CTA_WORDS),
        "curiosity_hits": sum(labels.count(w) for w in CURIOSITY_WORDS),
        "durations": durations,
    }


def render_plan(rows, stats, topic):
    lines = [
        f"# Original remake plan: {topic}",
        "",
        f"- Segments noted: {stats['segments']}",
        f"- Average segment: {stats['avg_segment']}s "
        f"(longest {stats['longest_segment']}s)",
        f"- Hook in first 5s: {'yes' if stats['hook_early'] else 'no - add one'}",
        f"- Call to action noted: {'yes' if stats['cta_found'] else 'no - add one'}",
        f"- Curiosity words in notes: {stats['curiosity_hits']}",
        "",
        "## Your own shot list (new script, new visuals, new title)",
    ]
    for (start, label), dur in zip(rows, stats["durations"]):
        lines.append(f"- [{start}s, ~{dur}s] Rework in your words: {label}")
    lines += [
        "",
        "Rules: study pacing and structure only. Do not reuse the reference",
        "script, footage, music, thumbnail or title. No view/income guarantee.",
    ]
    return "\n".join(lines) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("notes", help="text file, one 'M:SS label' note per line")
    ap.add_argument("--topic", default="my next video")
    ap.add_argument("--total", type=int, default=None,
                    help="total video length in seconds, if known")
    args = ap.parse_args(argv)
    with open(args.notes, encoding="utf-8") as fh:
        rows = parse_notes(fh.read())
    try:
        stats = analyse(rows, args.total)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(render_plan(rows, stats, args.topic), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
