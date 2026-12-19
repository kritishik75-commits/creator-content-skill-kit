#!/usr/bin/env python3
"""Original Shorts hook generator + scorer by MD Modassir Akhtar.

Generates five honest hook angles for a topic and scores each one.
No copied code; deterministic, no network, no API key.
"""
import argparse

ANGLES = [
    ("surprising-fact", "Most people miss this about {topic}"),
    ("question", "Why does {topic} work this way?"),
    ("result-first", "Here is the result: {topic}, step by step"),
    ("common-mistake", "Stop this one mistake in {topic}"),
    ("number-benefit", "3 simple checks before {topic}"),
]
OVERPROMISE = ("guaranteed", "100%", "viral", "rich", "overnight", "secret trick")

def score(hook: str) -> int:
    """0-100: brevity, specificity, question/curiosity, honesty."""
    words = hook.split()
    points = 40
    if 4 <= len(words) <= 10:
        points += 25
    elif len(words) <= 13:
        points += 10
    if "?" in hook or any(w.isdigit() for w in hook):
        points += 15
    if not any(bad in hook.lower() for bad in OVERPROMISE):
        points += 20
    return min(points, 100)

def hooks(topic: str):
    topic = topic.strip().rstrip(".")
    return [(angle, text.format(topic=topic), score(text.format(topic=topic)))
            for angle, text in ANGLES]

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--topic", required=True, help="e.g. 'Hanuman Chalisa meaning'")
    args = parser.parse_args()
    for angle, hook, points in sorted(hooks(args.topic), key=lambda h: -h[2]):
        print(f"[{points:3d}] {angle:16s} {hook} | CTA: comment your answer")
