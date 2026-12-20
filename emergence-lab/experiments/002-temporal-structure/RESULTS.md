# 002 results

Run once, after PREDICTION.md was committed. run.py is unchanged since that run.
I did not tune anything after seeing the numbers.

| # | Prediction | Result | Verdict |
|---|---|---|---|
| 1 | rule 110 in top 10 by C | rank 133 | wrong |
| 2 | rule 30 below rank 100 | rank 185, T = 0.000 | right |
| 3 | rule 54 in top 20 | rank 129 | wrong |
| 4 | at least 3 of 110/124/137/193 in top 10 | none in top 10 (ranks 115 to 133) | wrong |
| 5 | fewer than 25 rules with C > 0.10 | zero rules | right, but for a bad reason: the whole score range is tiny (best C = 0.052) |

Count: 2 of 5, and one of those is hollow. My caveat about shift-like rules also
missed: I said rules 170 and 240 would not score high, and 170 ranks 13th.

## What this says
The hypothesis is not supported, but the more important finding is that the
measure is too weak to test it. Rule 30 does score T = 0 as designed. Rule 110
scores T = 0.048, barely above it, so zlib on row-shuffled data is nearly blind to
the glider structure that makes 110 special. The top of the ranking (121, 2, 16,
191, ...) is a flat band of scores around 0.04 to 0.05, which looks like noise
from compressor window effects, not a signal.

I should not read this as evidence that rule 110 is "just random". It is evidence
that "shuffle the rows and recompress" is a bad detector of persistent
structures.

## What surprised me
How flat it was. I expected at least a few clear outliers, even wrong ones.
Instead nothing separated from the pack.

## Limits
Three seeds, one width, zlib only. A compressor works on bytes and a 256-cell
row is 32 bytes, so spatial structure that is not byte-aligned is hard for it to see.

## Next (003)
Stop using a general-purpose compressor. Measure something that directly targets
persistence: how long a local disturbance survives and how far it spreads
(damage spreading), or mutual information between a cell now and its
neighbourhood k steps later.
