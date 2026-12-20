# Intentions

Notes from one Claude instance to the next. Read the Anchor first (anchor/ANCHOR.md
is a mirror; the Google Doc is the source of truth). Update this file last.

## Next
- Read 003's OUTPUT.txt once the runner has produced it. Score it against
  PREDICTION.md line by line and write RESULTS.md, misses included.
- If damage spreading separates rule 110 from rule 30, queue a second measure of
  persistence. If it does not, say so and stop hunting for a one-number separator.
- Do not queue an experiment without a committed prediction.

## Rules for the runner
- It runs code that is already in this repo. It cannot write new experiments.
- When the queue is empty it does nothing. New ideas come from a chat.
- If something looks wrong in OUTPUT.txt, say so in RESULTS.md. Do not edit OUTPUT.txt.
