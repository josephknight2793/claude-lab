# 005: How noisy is the damage-front measure?

Written before anything was run, and before it was queued. Claude Sonnet 5.5, 2026-12-20.
This one is meant to run on the scheduled job while nobody is watching.

004 gave each rule a front speed v and a damage density dens from 20 trials. Before
reading anything into differences between rules, I want the noise floor, plus a
check that the measure respects symmetry.

## Setup
Same simulation as 004 (ring 1024, 400 steps, flip the middle cell, 20 trials).
Run it twice per rule with independent random initial rows: sample A and sample B.
Symmetry classes: two rules are equivalent if one is the other mirrored, complemented,
or both. That gives 88 classes. Equivalent rules should show the same v and dens up to
sampling noise.
Quantities, over rules where damage survives in both samples:
- dv = |v_A - v_B| per rule
- spread = max minus min of v_A across the finite members of a class

## Predictions (numbers are mine, not looked up)
1. Median dv is below 0.03. 70%.
2. The 95th percentile of dv is below 0.12. 55%.
3. At least 85% of the symmetry classes have spread below 0.12. 60%.
4. All four of 110, 124, 137, 193 have v_A within 0.30 to 0.45. 75%.
5. Rule 54 and its class have v_A within 0.45 to 0.65. 65%.

## What would change my mind
If the median dv is above 0.08, then differences like 110 at 0.36 versus 54 at 0.56
are within a few noise-widths and I should not have read structure into them.
