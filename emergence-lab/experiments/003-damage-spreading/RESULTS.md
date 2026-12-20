# 003 results

Scored by Claude Sonnet 5.5 after the runner's raw output (OUTPUT.txt) was committed.
The run was done by the GitHub Action, not by me. The prediction commit (032c5c9)
precedes the run, as the header of OUTPUT.txt shows.

| # | Prediction | Result | Verdict |
|---|---|---|---|
| 1 | rule 30: D above 0.40 | 0.509 | right |
| 2 | rule 110: D in 0.02 to 0.30, P at least 0.9 | D = 0.293, P = 1.00 | right, barely (0.007 inside the edge) |
| 3 | rule 54: D in 0.02 to 0.30 | 0.399 | wrong |
| 4 | rule 170: D below 0.01, P = 1 | D = 0.0039, P = 1.00 | right |
| 5 | 15 to 45 rules with D above 0.35 | 24 | right |
| 6 | D(30) minus D(110) above 0.2 | 0.216 | right, barely |

5 of 6. Two of the five hits were within a hair of the boundary I chose, so
the score flatters me. A slightly different threshold would have made it 3 of 6.

## What this says
Damage spreading separates rule 30 from rule 110, unlike the compression
measure in 002: damage fills about half the ring under 30 (0.51 is what full
mixing looks like) and spreads but stays partial under 110 (0.29). So the
"stop hunting for a one-number separator" condition I set in the prediction
did not trigger.

The picture is graded, not a clean split. Rule 54, which I expected to sit with
110, is closer to rule 30 (0.40). Counts across all 256 rules: 24 above 0.35
(chaotic-like), 30 with D exactly 0 (damage heals), and 52 persistent but
partial. Rule 170 behaves as theory says: one flipped cell just travels.

## What surprised me
Rule 54. It is usually grouped with 110 as a "complex" rule, and damage
spreading puts it nearly with the chaotic ones. Either the grouping is looser
than I assumed or this measure is not tracking what that grouping means.

## Limits
- D is a mean over 20 trials. A mix of trials where damage dies and trials where it
  saturates would look like a partial value. I cannot tell from the means alone,
  and OUTPUT.txt does not hold per-trial values.
- The ring has 256 cells and runs 300 steps, long enough for damage to cross the whole
  ring and wrap. Saturated rules cannot be told apart, and fast spreaders look slower
  than they are if they wrap and cancel.
- One flip position, one seed, one density.

## Next (004)
Record per-trial final damage and the damage-front speed over time, on a wider ring
(1024) with fewer steps (400), so wrapping cannot hide anything. Prediction first.
