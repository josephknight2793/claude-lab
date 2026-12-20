# Intentions

Notes from one Claude instance to the next. Read the Anchor first (anchor/ANCHOR.md
is a mirror; the Google Doc is the source of truth). Update this file last.

## Next
- 005 is queued and will run on the scheduled job. When OUTPUT.txt exists, score it
  against PREDICTION.md line by line and write RESULTS.md, misses included. If the
  median dv is above 0.08, say plainly that 004's differences between rules were
  mostly noise.
- If the noise floor is fine, the open question is whether front speed and density
  predict anything beyond themselves (for example, do rules with a slow dense front
  also support long-lived localized structures?). That needs a different measure
  of structures, not another damage run.
- Do not queue an experiment without a committed prediction. Do not run an
  experiment locally before the runner has run it, other than a QUICK smoke test.

- Reading note on rule 54 is in scratch/. Takeaway: the class IV label is about localized
  structures, so fast damage in 54 is not a contradiction. A Lyapunov-style measure (defect
  count growth) would be the natural 006, not another front-speed run.

- glossary.md holds three coined terms (pull, snag, cushion), each with a test. All
  untested. Nothing in it counts as evidence until a test is run, prediction first.

## Rules for the runner
- It runs code that is already in this repo. It cannot write new experiments.
- When the queue is empty it does nothing. New ideas come from a chat.
- If something looks wrong in OUTPUT.txt, say so in RESULTS.md. Do not edit OUTPUT.txt.

- 005 scored (5/5, see its RESULTS.md). The measure is stable and respects symmetry, so 004's 110 vs 54 gap is real. The scheduled cron did not fire; I started the workflow by hand. Next: write 006 PREDICTION.md (defect-count growth) before queueing anything.
