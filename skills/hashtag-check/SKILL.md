---
name: hashtag-check
description: Check your own hashtag list before posting a video or social post. Use when a creator asks whether their hashtags are too many, duplicated, generic, or broken.
---

# Hashtag Check

Check the creator's **own** hashtag list. Never scrape, copy, or reuse
another creator's tag list, and never promise reach, virality, or ranking
from hashtags.

## Steps

1. Collect the exact hashtags the creator plans to post.
2. Run the bundled checker:
   `python3 hashtag_check.py "#history #radar #worldwar2"`
   or `python3 hashtag_check.py --file tags.txt`
3. Report each issue plainly:
   - more than 15 hashtags (platforms may ignore all of them),
   - duplicates (case-insensitive),
   - generic spam tags such as #viral or #fyp,
   - tags with spaces/punctuation that will not parse,
   - over-long or numbers-only tags.
4. Suggest replacing generic tags with specific topic tags from the
   creator's own title/topic, keeping the total at or under 15.
5. Re-run the checker on the revised list and show the clean result.

## Rules

- Original topic tags only; no copied tag blocks.
- Fewer, specific tags beat many generic ones.
- Hashtags do not guarantee views, subscribers, or income.
