---
name: description-check
description: Check your own video description before upload. Use when a creator asks whether their description opening, links, or hashtags are ready to publish.
---

# Description Check

Check the creator's **own** description. Never scrape or copy another
creator's description, and never promise ranking, views, or income
from description wording.

## Steps

1. Collect the exact description the creator plans to publish.
2. Run the bundled checker:
   `python3 description_check.py --file description.txt`
3. Report each issue plainly:
   - first line is a bare link instead of what the viewer gets,
   - first two lines too short to explain the video,
   - one long paragraph with no line breaks,
   - more than 15 hashtags,
   - repeated links or overpromise wording.
4. Rewrite only the flagged lines in the creator's own words, keeping
   chapters, credits, and real links intact.
5. Re-run the checker and show the clean score.

## Rules

- The first two lines carry the topic; links and tags come after.
- Credits and disclosure lines stay exactly as the creator wrote them.
- A clean description does not guarantee views or subscribers.
