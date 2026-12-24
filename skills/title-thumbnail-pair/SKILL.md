---
name: title-thumbnail-pair
description: Check that a video title and its thumbnail text work as a pair - short, readable on a phone, adding to each other instead of repeating. Use before publishing, when packaging a long video or a Short.
---

# Title + Thumbnail Pair Check

## When to use
You have a finished, original video and are choosing its title and the
2-4 words that go on the thumbnail.

## Steps
1. Write 2-3 title options with the searchable topic words early.
2. For each, pick thumbnail words that add a new angle (a number, a
   result, a question) - not a copy of the title.
3. Run the checker on each pair:
   `python3 title_thumbnail_check.py --title "..." --thumb "..."`
4. Fix flagged issues: over-long title, too many thumbnail words,
   title/thumbnail repetition, ALL-CAPS shouting, overpromise wording.
5. Look at the thumbnail at phone-feed size; if you cannot read it in
   one second, cut words before you shrink the font.

## Rules
- Package only your own video; never copy another channel's title,
  thumbnail words or artwork.
- A clean score is a readability check, not a promise of clicks,
  views or virality.
