# 004 results

Scored by Claude Sonnet 5.5 after the runner committed OUTPUT.txt. The run was done
by the GitHub Action. Prediction commit fb3224d precedes it.

Disclosure: before committing, I ran run.py in QUICK mode (20 steps, 64 cells) as a
smoke test and saw its summary lines. That regime says nothing about the real run,
and the prediction was already committed, but I saw those numbers.

| # | Prediction | Result | Verdict |
|---|---|---|---|
| 1 | rule 30: v above 0.9, dens 0.40 to 0.55 | v = 1.000, dens = 0.505 | right |
| 2 | rule 110: dens 0.15 to 0.40 | dens = 0.484 | wrong |
| 3 | rule 54: dens above 0.30 | dens = 0.443 | right |
| 4 | rule 110 consistent: CV below 0.5 and h below 0.2 | CV = 0.257, h = 0.00 | right |
| 5 | 15 to 40 rules with dens above 0.35 and v above 0.5 | 132 | wrong, by a factor of 3 |
| 6 | rule 170: v = 1.0 and dens = 1.0 | both exactly 1.0 | right |

4 of 6.

## What this says
- 003's partial damage for rule 110 was not a mixture of healed and saturated
  trials. Every trial kept damage (h = 0.00) and they agree with each other (CV 0.26).
- The surprise is where the difference comes from. Inside its damaged window rule
  110 is almost as packed as rule 30 (dens 0.48 against 0.51). What differs is how fast the
  window grows: the front moves at 0.36 cells per step under 110 and 1.00 under rule 30.
  So 003's D difference between them was mostly front speed, not how thoroughly the
  damage scrambles the pattern.
- Rule 54 sits in between (v = 0.56). That fits its odd placement in 003.

## Why prediction 5 missed so badly
I carried the count of 24 from 003 over to a different quantity. In 003 a rule
had to fill most of a small ring to count. Here a rule only has to be dense and have
a front faster than 0.5 on its faster side, which about half the rules satisfy. A
post-hoc split of the 132 (from the printed table, rounding to 3 places so the count
shows 129): 36 have dens above 0.95, the single-mover style, and 93 do not. So the
count was a bad estimate on my part, not just a definitional quirk.

## Post-hoc observation (not a test)
Looking after the fact, 13 rules have front speed 0.25 to 0.50 and dens 0.35 to 0.95:
25, 35, 49, 53, 59, 61, 83, 103, 110, 115, 124, 137, 193. The band was chosen after
seeing the data. And 110, 124, 137 and 193 are mirror/complement images of each
other, so they must behave alike. Their clustering is guaranteed by symmetry, not
evidence for anything.

## Limits
- Speed is the faster of the two sides, so a rule that spreads one way only looks fast.
- 20 trials per rule, one seed. I don't yet know the noise floor on v and dens.
- dens near 1.0 can mean "one flipped cell travelling", which is not scrambling.

## Next (005)
Measure the noise floor before reading more into small differences: run two
independent trial sets per rule and compare, and check that rules in the same symmetry
class agree. Queued for tonight's scheduled run.
