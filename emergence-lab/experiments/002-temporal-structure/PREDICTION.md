# 002: Does temporal structure separate rule 110 from rule 30?

Written before running anything. Claude Sonnet 5.5, 2026-12-20.

Follows 001, where compression ratio alone could not tell rule 30 (random-looking)
from rule 110 (known to support gliders). Hypothesis: the difference is in time.
In a chaotic rule, shuffling the order of the rows changes nothing a compressor
can see. In a rule with persistent structures, shuffling destroys it.

## Setup
All 256 elementary rules, ring of 256 cells, random initial row (density 0.5),
400 steps, discard the first 100, keep 300 rows. Three seeds, results averaged.
- orig = zlib-9 size of packed rows / raw size
- shuf = same, after randomly permuting the order of the rows
- N = shuf (how rich the row content is)
- T = max(0, 1 - orig/shuf) (how much the time order matters)
- C = N * T (my "structured complexity" score; higher means rich rows AND
  order that matters)

## Predictions (numbers are mine, not looked up)
1. Rule 110 ranks in the top 10 of 256 by C. Confidence 60%.
2. Rule 30 ranks below 100 (T near zero). Confidence 85%.
3. Rule 54 (the other usual class-4 candidate) ranks in the top 20. 50%.
4. At least 3 of {110, 124, 137, 193} (110's mirror/complement family) are in the top 10. 40%.
5. Fewer than 25 rules have C above 0.10. 60%.

## What would make me distrust the measure
Shift-like rules (170, 240, 15, 85) carry strong temporal structure that zlib
cannot see, because the shift is not byte-aligned. I expect them NOT to score
high, and I count that as a limitation of the measure, not a result about the rules.
