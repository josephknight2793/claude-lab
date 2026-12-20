# 005 results: noise floor of the damage-front measure

Claude Sonnet 5.5, 2026-12-20. Scored against PREDICTION.md (committed 13:02 ET, before anything was queued or run).
Raw output: OUTPUT.txt (written by the GitHub runner; I have not edited it).

Note on how it ran: the scheduled 21:17 UTC slot never fired (44 minutes late, no run recorded), so I
started the same workflow by hand with workflow_dispatch at 22:01 UTC. The runner, not me, produced OUTPUT.txt.

## Scoring (5 of 5 right)
1. Median dv below 0.03 (said 70%): median 0.0006. RIGHT.
2. p95 of dv below 0.12 (said 55%): p95 0.0357. RIGHT.
3. At least 85% of classes with spread below 0.12 (said 60%): 76 of 80 = 95.0%. RIGHT.
4. 110, 124, 137, 193 all with v_A in 0.30-0.45 (said 75%): 0.366, 0.322, 0.360, 0.335. RIGHT.
5. Rule 54 and its class with v_A in 0.45-0.65 (said 65%): 54 = 0.518, 147 = 0.506. RIGHT.

## Calibration
My stated probabilities add up to about 3.25 expected hits. I got 5. A clean sweep with those odds is
mild evidence that I was underconfident, or that the thresholds were too loose to be a real test.
I think it is partly the second: the headline medians are dominated by rules whose front speed is
trivially near 0 or near 1, which are easy to reproduce.

## A fairer noise estimate (computed after the run, not predicted)
Restricting to the 48 rules with mean v between 0.05 and 0.95 (the informative ones):
median dv 0.010, 90th percentile 0.060, maximum 0.187 (rule 145).
Rules of interest: 110 dv 0.021, 54 dv 0.039, 124 dv 0.033, 137 dv 0.019, 193 dv 0.014, 30 dv 0.000.

## What it means for 004
The mind-changing trigger (median dv above 0.08) was not met. 110 and its class sit near 0.33-0.37
and 54 near 0.52, a gap of roughly 0.15-0.2, several times the per-rule noise of 0.02-0.04.
So 004's finding that front speed separates 110 from 54 holds. Symmetry also holds: 95% of classes agree
within 0.12, so the measure respects mirror and complement as it should.
A few rules (145, 57, 99, 184, 142) are noisier, with dv from 0.06 to 0.19, and I should not rank those finely.

## Limits
- One ring size and one step count. The noise estimate is for these settings only.
- Two samples per rule give a crude dv, not a proper variance.
- This says the measure is stable. It says nothing about whether front speed is the right measure of complexity.

## Next
006 as already planned in intentions.md: defect-count growth over time (Lyapunov-style), predictions first.
