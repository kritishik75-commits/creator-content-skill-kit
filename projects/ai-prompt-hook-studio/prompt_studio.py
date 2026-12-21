#!/usr/bin/env python3
"""AI Prompt & Hook Studio - original CLI by MD MODASSIR AKHTAR.
Generates ready-to-paste prompts for AI image/video/chat tools and
scroll-stopping hooks for social posts. No API key needed."""
import argparse, random

HOOKS = [
    "Stop scrolling - {topic} in 10 seconds",
    "Nobody tells you this about {topic}",
    "I tried {topic} for 7 days, here is the truth",
    "3 mistakes killing your {topic} results",
    "{topic}: beginner to pro in one video",
]
PROMPTS = {
    "image": "Photorealistic scene about {topic}, rich detail, natural light, "
             "big clear subject, no text, no watermark, 4k",
    "video": "Vertical 9:16 video, {topic}, real moving characters, smooth "
             "camera, first 2 seconds strong hook, subtitles space at bottom",
    "chat": "Act as an expert. Explain {topic} in simple words with 5 steps, "
            "one example, and a checklist at the end.",
    "thumbnail": "Bold thumbnail about {topic}, one big expressive face, "
                 "2-3 huge words, high contrast, clean background",
}

def main():
    p = argparse.ArgumentParser(description="AI Prompt & Hook Studio")
    p.add_argument("topic", help="your topic, e.g. 'budget planner'")
    p.add_argument("--tool", choices=list(PROMPTS), default="image")
    p.add_argument("--hooks", type=int, default=5)
    a = p.parse_args()
    print(f"\n=== {a.tool.upper()} PROMPT ===\n" + PROMPTS[a.tool].format(topic=a.topic))
    print("\n=== HOOKS ===")
    for h in random.sample(HOOKS, min(a.hooks, len(HOOKS))):
        print("-", h.format(topic=a.topic))

if __name__ == "__main__":
    main()
