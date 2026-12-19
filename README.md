# Creator Content Skill Kit

Original, lightweight checklists and a Python planner for small YouTube / social creators.
Inspired by the Dec 2026 GitHub trend toward reusable agent skills — written from scratch, no copied code.

## Use
```bash
python3 planner.py --niche bhakti --days 7
python3 planner.py --niche history --days 7
python3 shorts_hook.py --topic "Hanuman Chalisa meaning"
python3 -m unittest test_shorts_hook -v
```

## What's inside
- `planner.py` — generates a 7-day content plan (hook, title idea, thumbnail text, CTA)
- `skills/thumbnail-checklist.md`
- `skills/title-checklist.md`
- `skills/upload-checklist.md`
- `skills/shorts-hook/SKILL.md` — agent skill: honest first-3-seconds hooks (added 19 Dec 2026, following the SKILL.md format trending on GitHub)
- `shorts_hook.py` — generates and scores 5 hook angles, rejects overpromises
- `test_shorts_hook.py` — unit tests

MIT-style: free to use with attribution. Demo/sample work, no income or virality guarantee.
