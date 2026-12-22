---
name: caption-readability
description: Check a creator's own .srt captions for readability before upload — reading speed, line length, flashing cues, overlaps. Use when a creator asks whether captions/subtitles are easy to read, or before uploading a video with burned-in or sidecar captions.
---

# Caption Readability

Captions only help if viewers can finish reading them. This skill checks the
creator's own caption file and reports problems; it never downloads captions
from someone else's video and never rewrites meaning.

## Steps

1. Ask for (or locate) the creator's own `.srt` file for the video.
2. Run: `python3 caption_check.py captions.srt`
3. Report each flagged cue with the fix: split the cue, shorten the line, or
   give it more screen time. Aim under 20 characters per second and 42
   characters per line; keep every cue on screen at least 1 second.
4. Fix ALL-CAPS cues to normal sentence case unless it is a deliberate title.
5. Remove overlaps so only one cue shows at a time.
6. Final human check: watch the video once with the sound off. If a line
   cannot be read comfortably at that speed, it is not ready.

## Rules

- Only check captions the creator wrote or owns.
- Keep the words faithful to the audio; readability edits must not change
  meaning, names, or numbers.
- Readable captions help accessibility and silent viewing; they do not
  guarantee views, ranking, or monetization.
