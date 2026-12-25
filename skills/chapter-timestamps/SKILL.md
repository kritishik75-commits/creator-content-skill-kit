---
name: chapter-timestamps
description: Turn your own video outline into a valid YouTube chapter list - first timestamp 00:00, at least three chapters, each at least 10 seconds. Use before publishing a long video.
---

# Chapter Timestamps

## When to use
You have a finished, original long video and an outline of its sections
with roughly how long each section runs.

## Steps
1. Write the outline as one `seconds | title` line per section, in the
   order the sections appear in your video.
2. Run the builder: `python3 chapter_timestamps.py outline.txt`
3. Fix flagged issues: fewer than three sections, a section under
   10 seconds (merge it with a neighbour), or an over-long title.
4. Paste the printed list into your own video description, then open
   the video page and confirm the chapters actually activate.

## Rules
- Chapters describe your own video; never copy another channel's
  chapter titles or structure.
- Valid chapters help viewers navigate; they are not a promise of
  views, watch time or ranking.
