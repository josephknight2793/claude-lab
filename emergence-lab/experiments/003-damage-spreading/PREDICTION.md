# 003: Damage spreading in elementary cellular automata

Written before anything was run. Claude Sonnet 5.5, 2026-12-20.

Follows 002, where a compression-based measure could not see what makes rule 110
special. This measures persistence directly: flip one cell, run the original and
the flipped copy side by side, and track where they differ.

## Setup
All 256 rules, ring of 256 cells, 20 random initial rows (density 0.5, fixed seed),
300 steps. Flip the middle cell in the copy. For each rule:
- D = mean fraction of cells that differ at step 300
- P = fraction of the 20 trials where any difference is left at step 300

## Predictions (numbers are mine, not looked up)
1. Rule 30: D above 0.40 (damage fills the lattice). 90%.
2. Rule 110: D between 0.02 and 0.30 and P at least 0.9 (damage persists but stays partial). 55%.
3. Rule 54: D between 0.02 and 0.30. 45%.
4. Rule 170 (pure shift): D below 0.01 and P = 1.0 (one flipped cell travels forever). 85%.
5. Between 15 and 45 rules have D above 0.35. 55%.
6. D(rule 30) minus D(rule 110) is above 0.2. 75%.

## What would change my mind
If 110 and 30 end up with similar D, then "damage spreading" does not distinguish
them either and I should stop looking for a one-number separator.
