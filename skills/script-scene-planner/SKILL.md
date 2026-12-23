---
name: script-scene-planner
description: Turn your own narration script into a timed scene list for a faceless explainer or Short. Use before recording or animating, to catch scenes that run too long and to vary the visuals.
---

# Script Scene Planner

## When to use
You have a finished, original script and need a shot/scene list with timing
before you record voiceover or build animation.

## Steps
1. Save your own script as plain text, one idea per line.
2. Run `python3 scene_planner.py script.txt` (add `--wpm 130` for slow,
   clear narration, e.g. kids or language-learning content).
3. Split every scene flagged "too long" — one idea per scene keeps retention.
4. Replace the suggested visual rotation with your own footage, diagrams or
   drawings. Never reuse another channel's visuals, script or exact style.
5. Check the total runtime against your target (e.g. under 60s for a Short).

## Rules
- Only plan from scripts you wrote or have rights to.
- Timing is an estimate from word count, not a promise of views or retention.
