#!/usr/bin/env python3
"""Original script-to-scene planner for faceless explainer videos.

Takes the creator's OWN narration script (plain text, one idea per line or
paragraph) and splits it into timed scenes: estimated narration seconds,
a rotating visual type, and warnings for scenes that run too long.
Downloads nothing and copies no one else's script or style.
"""
import argparse, re, sys

VISUALS = ["talking-head / presenter", "simple diagram", "map or timeline",
           "big-number card", "before / after comparison", "checklist build"]

def estimate_seconds(text, wpm=150):
    words = len(re.findall(r"\S+", text))
    return round(words / wpm * 60, 1) if words else 0.0

def plan_scenes(script, wpm=150, max_scene_seconds=12):
    chunks = [c.strip() for c in re.split(r"\n\s*\n|\n", script) if c.strip()]
    scenes = []
    for i, chunk in enumerate(chunks):
        secs = estimate_seconds(chunk, wpm)
        scenes.append({
            "scene": i + 1, "text": chunk, "seconds": secs,
            "visual": VISUALS[i % len(VISUALS)],
            "warning": "too long - split this scene" if secs > max_scene_seconds else "",
        })
    return scenes

def main(argv=None):
    p = argparse.ArgumentParser(description="Plan timed scenes from your own script")
    p.add_argument("script_file")
    p.add_argument("--wpm", type=int, default=150)
    args = p.parse_args(argv)
    with open(args.script_file, encoding="utf-8") as f:
        scenes = plan_scenes(f.read(), wpm=args.wpm)
    total = sum(s["seconds"] for s in scenes)
    for s in scenes:
        warn = f"  [{s['warning']}]" if s["warning"] else ""
        print(f"{s['scene']:02d}  {s['seconds']:5.1f}s  {s['visual']}{warn}\n    {s['text']}")
    print(f"\n{len(scenes)} scenes, about {total:.0f}s total narration")
    return 0

if __name__ == "__main__":
    sys.exit(main())
