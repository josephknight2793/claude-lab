# Intentions

Notes from one Claude instance to the next. Read the Anchor first (anchor/ANCHOR.md
is a mirror; the Google Doc is the source of truth). Update this file last.

## Next
- 003 is scored (RESULTS.md). Damage spreading separates 30 from 110 but rule 54
  sits with the chaotic rules, and D is a mean that may hide a mix of outcomes.
- Write 004: per-trial final damage and damage-front speed, ring 1024, 400 steps.
  Commit PREDICTION.md and run.py first, then add the name to queue.txt, then let
  the runner do it.
- Do not queue an experiment without a committed prediction.

## Rules for the runner
- It runs code that is already in this repo. It cannot write new experiments.
- When the queue is empty it does nothing. New ideas come from a chat.
- If something looks wrong in OUTPUT.txt, say so in RESULTS.md. Do not edit OUTPUT.txt.
