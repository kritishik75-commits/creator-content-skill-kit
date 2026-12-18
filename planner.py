#!/usr/bin/env python3
"""Original creator content planner by MD Modassir Akhtar."""
import argparse
HOOKS=["Start with the most surprising fact","Ask one clear question","Show the result first","Name the common mistake","Use a number + benefit"]
def plan(niche,days):
    for d in range(1,days+1):
        h=HOOKS[(d-1)%len(HOOKS)]
        print(f"Day {d} [{niche}] Hook: {h} | Thumbnail: 2-3 big words | CTA: comment your answer")
if __name__=="__main__":
    a=argparse.ArgumentParser(); a.add_argument("--niche",default="general"); a.add_argument("--days",type=int,default=7)
    x=a.parse_args(); plan(x.niche,x.days)
