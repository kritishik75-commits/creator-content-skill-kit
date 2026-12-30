#!/usr/bin/env python3
"""Check an end-screen plan before upload: one clear next video, shown in the
last 20 seconds, with a spoken reason to click. Original tool by
MD MODASSIR AKHTAR. No copied code."""
import argparse, sys

ALLOWED = {"video", "playlist", "subscribe", "channel", "link"}
OVERPROMISE = ["guaranteed", "100% viral", "earn money fast", "get rich"]

def check(duration, start, elements, next_title="", cta=""):
    issues, score = [], 100
    els = [e.strip().lower() for e in elements if e.strip()]
    if duration < 25:
        issues.append("video under 25s - end screens need a longer video"); score -= 30
    if start < 0 or start >= duration:
        issues.append("start time is outside the video"); score -= 30
    elif duration - start > 20:
        issues.append("starts more than 20s before the end - viewers see it too early"); score -= 20
    elif duration - start < 5:
        issues.append("under 5s on screen - too short to notice or tap"); score -= 20
    if not els:
        issues.append("no elements - add one next video or playlist"); score -= 30
    if len(els) > 4:
        issues.append("more than 4 elements - the end screen allows at most 4"); score -= 20
    if len(els) != len(set(els)):
        issues.append("duplicate element type - each slot should do a different job"); score -= 10
    for e in els:
        if e not in ALLOWED:
            issues.append(f"unknown element: {e} (use video, playlist, subscribe, channel or link)"); score -= 10
    if els and not ({"video", "playlist"} & set(els)):
        issues.append("no next video or playlist - the strongest end-screen slot is empty"); score -= 25
    if {"video", "playlist"} <= set(els):
        issues.append("both a video and a playlist compete - pick one clear next step"); score -= 10
    if ("video" in els or "playlist" in els) and not next_title.strip():
        issues.append("next title not named - choose the exact follow-up, not 'best for viewer' by default"); score -= 15
    if len(next_title) > 60:
        issues.append("next title over 60 chars - it will be cut off in the small card"); score -= 10
    if not cta.strip():
        issues.append("no spoken call to action - say why the next video is worth it, on camera or voice-over"); score -= 20
    low = cta.lower()
    for w in OVERPROMISE:
        if w in low:
            issues.append(f"overpromise phrase in call to action: {w}"); score -= 25
    return max(score, 0), issues

def main():
    p = argparse.ArgumentParser(description="Score an end-screen plan 0-100")
    p.add_argument("--duration", type=int, required=True, help="video length in seconds")
    p.add_argument("--start", type=int, required=True, help="end-screen start, seconds from video start")
    p.add_argument("--elements", required=True, help="comma list, e.g. video,subscribe")
    p.add_argument("--next-title", default="", help="exact title of the next video/playlist")
    p.add_argument("--cta", default="", help="spoken call to action in the last seconds")
    a = p.parse_args()
    score, issues = check(a.duration, a.start, a.elements.split(","), a.next_title, a.cta)
    print(f"Score: {score}/100")
    for i in issues:
        print(f"- {i}")
    if not issues:
        print("Looks good: one clear next step, in the last 20 seconds, with a reason to click.")
    return 0 if score >= 60 else 1

if __name__ == "__main__":
    sys.exit(main())
