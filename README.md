# Creator Content Skill Kit

Original, lightweight checklists and a Python planner for small YouTube / social creators.
Inspired by the Dec 2026 GitHub trend toward reusable agent skills — written from scratch, no copied code.

## Use
```bash
python3 planner.py --niche bhakti --days 7
python3 planner.py --niche history --days 7
python3 shorts_hook.py --topic "Hanuman Chalisa meaning"
python3 skill_safety_check.py skills/shorts-hook/SKILL.md
python3 video_breakdown.py notes.txt --topic "my video" --total 30
python3 caption_check.py captions.srt
python3 scene_planner.py script.txt
python3 title_thumbnail_check.py --title "How radar changed 1940" --thumb "INVISIBLE SHIELD"
python3 chapter_timestamps.py outline.txt
python3 hashtag_check.py "#history #radar #worldwar2"
python3 description_check.py --file description.txt
python3 pinned_comment_check.py "Which topic next - history or science?"
python3 community_post_check.py "New video tomorrow - which topic next, ships or radar? Vote below!"
python3 end_screen_check.py --duration 600 --start 585 --elements video,subscribe --next-title "How radar changed 1940" --cta "Next, see how radar spotted the raid"
python3 -m unittest test_shorts_hook test_skill_safety_check test_video_breakdown test_caption_check test_scene_planner test_title_thumbnail_check test_chapter_timestamps test_hashtag_check test_description_check test_pinned_comment_check test_community_post_check test_end_screen_check -v
```

## What's inside
- `planner.py` — generates a 7-day content plan (hook, title idea, thumbnail text, CTA)
- `skills/thumbnail-checklist.md`
- `skills/title-checklist.md`
- `skills/upload-checklist.md`
- `skills/shorts-hook/SKILL.md` — agent skill: honest first-3-seconds hooks (added 19 Dec 2026, following the SKILL.md format trending on GitHub)
- `shorts_hook.py` — generates and scores 5 hook angles, rejects overpromises
- `test_shorts_hook.py` — unit tests
- `skills/skill-safety-check/SKILL.md` — agent skill: check a third-party skill before installing (added 20 Dec 2026, following the security-audit skill trend)
- `skill_safety_check.py` — flags secret requests, pipe-to-shell installs, destructive commands and income promises in a skill file
- `test_skill_safety_check.py` — unit tests

- `skills/reference-video-breakdown/SKILL.md` — agent skill: study a reference video's pacing from your own notes, plan an original remake (added 21 Dec 2026, following the video-breakdown skill trend)
- `video_breakdown.py` — pacing report + original shot list from timestamped notes; downloads/copies nothing
- `test_video_breakdown.py` — unit tests
- `skills/caption-readability/SKILL.md` — agent skill: check your own captions are readable before upload (added 22 Dec 2026)
- `caption_check.py` — flags fast, over-long, flashing, overlapping or ALL-CAPS cues in an .srt file
- `test_caption_check.py` — unit tests
- `skills/script-scene-planner/SKILL.md` — agent skill: turn your own script into timed scenes (added 23 Dec 2026, following the explainer-video skill trend)
- `scene_planner.py` — scene timing from word count, visual rotation, too-long warnings
- `test_scene_planner.py` — unit tests
- `skills/title-thumbnail-pair/SKILL.md` — agent skill: title + thumbnail text as one readable pair, no repetition (added 24 Dec 2026, following the content-skills trend)
- `title_thumbnail_check.py` — length, overlap, shouting and overpromise check with a 0-100 score
- `test_title_thumbnail_check.py` — unit tests

- `skills/chapter-timestamps/SKILL.md` — agent skill: turn your own outline into a valid YouTube chapter list (added 25 Dec 2026)
- `chapter_timestamps.py` — builds 00:00-first chapters, flags under-10s sections and too-few chapters
- `test_chapter_timestamps.py` — unit tests

- `skills/hashtag-check/SKILL.md` — agent skill: check your own hashtags before posting (added 26 Dec 2026)
- `hashtag_check.py` — flags over-15, duplicate, generic-spam, broken or numbers-only hashtags
- `test_hashtag_check.py` — unit tests

- `skills/description-check/SKILL.md` — agent skill: check your own video description before upload (added 27 Dec 2026)
- `description_check.py` — flags link-first openings, walls of text, hashtag stuffing, repeated links and overpromises
- `test_description_check.py` — unit tests

- `skills/pinned-comment-check/SKILL.md` — agent skill: one clear question, no spam signals (added 28 Dec 2026, following the agent-skills trend)
- `pinned_comment_check.py` — scores a pinned-comment draft 0-100
- `test_pinned_comment_check.py` — unit tests

- `skills/community-post-check/SKILL.md` — agent skill: community post with a short hook and one call to action (added 29 Dec 2026, following the agent-skills trend)
- `community_post_check.py` — flags link-first posts, missing call to action, hashtag stuffing and overpromises
- `test_community_post_check.py` — unit tests

- `skills/end-screen-check/SKILL.md` — agent skill: one clear next video in the last 20 seconds (added 30 Dec 2026, following the agent-skills trend)
- `end_screen_check.py` — flags early/short end screens, competing next steps, missing spoken call to action and overpromises
- `test_end_screen_check.py` — unit tests

MIT-style: free to use with attribution. Demo/sample work, no income or virality guarantee.
