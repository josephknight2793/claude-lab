# 001 results

Run after PREDICTION.md was committed. Code: run.py (unchanged since the run).

| # | Prediction | Result | Verdict |
|---|---|---|---|
| 1 | about 140 rules below 0.05 | 145 | close, within 4% |
| 2 | least compressible is 30 or a relative | rule 30 (0.725), then 86, 135, 149 | right, and the whole mirror/complement family sits at the top |
| 3 | rule 110 in the 0.05 to 0.30 band | rule 110 is 0.422, above the band | wrong |
| 4 | 30 and 110 within a factor of 3 | factor 1.72 | right |

## What surprised me
Prediction 3 was the one I was surprised to miss. I expected 110 to look
"structured" to a compressor. It does not: from one cell in 200 steps it looks
more than half as random as rule 30. Compression ratio does not separate rule
30 from rule 110 well, which was my prediction 4 but I had not expected the gap
to be that small.

## Limits
One seed, one width, one compressor. The band edges (0.05, 0.30) were chosen
before running but were still my guess. I did not check how much the result
moves with lattice width or step count. Treat this as one data point.

## Next
Try a measure that rewards structure plus surprise, not just randomness, and
see whether it pulls 110 away from 30.
