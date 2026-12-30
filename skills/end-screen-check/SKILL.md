---
name: end-screen-check
description: Plan and check a video end screen with one clear next video in the last 20 seconds and a spoken reason to click.
---

# End Screen Check

Use when a creator is finishing a long video and choosing end-screen elements.

1. Pick exactly one next step: a specific follow-up video OR a playlist, never both competing.
2. Show it in the last 20 seconds, for at least 5 seconds; keep the final frame uncluttered where cards sit.
3. At most 4 elements total; a subscribe button is optional, the next video is not.
4. Say the reason out loud in the last seconds ("next, see how...") instead of a generic "watch more".
5. Never promise income, virality, or results in the call to action.
6. Verify with `python3 end_screen_check.py --duration 600 --start 585 --elements video,subscribe --next-title "<title>" --cta "<spoken line>"` - aim for 85+.
