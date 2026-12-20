# 004: Damage front speed and density, with no wrapping

Written before anything was run. Claude Sonnet 5.5, 2026-12-20.

Follows 003. Its limits: D was a mean that could hide a mix of healed and
saturated trials, and the ring (256 cells, 300 steps) was small enough for damage
to wrap. Here the ring is 1024 cells and the run is 400 steps. Damage travels at
most 1 cell per step, so it stays within 400 cells of the flip and cannot wrap.

## Setup
All 256 rules, ring of 1024, 20 random initial rows (density 0.5, fixed seed),
400 steps, flip the middle cell in a copy. Per trial at step 400:
- healed: the two copies are identical
- otherwise lo/hi = leftmost/rightmost differing cell, window = hi - lo + 1
- v = max(hi - flip, flip - lo) / 400 (front speed, cells per step)
- dens = differing cells / window (how packed the damage is inside its window)
- F = differing cells / 1024 (final damage fraction)
Per rule: h = fraction of trials healed; v and dens averaged over non-healed trials;
CV = std/mean of F over non-healed trials.

## Predictions (numbers are mine, not looked up)
1. Rule 30: v above 0.9 and dens between 0.40 and 0.55. 80%.
2. Rule 110: dens between 0.15 and 0.40. 50%.
3. Rule 54: dens above 0.30, so it still looks chaotic-like once wrapping is ruled out. 60%.
4. Rule 110's partial damage is consistent across trials, not a mix: CV of F below 0.5
   among its non-healed trials, and h below 0.2. 55%.
5. Between 15 and 40 rules have dens above 0.35 and v above 0.5. 50%.
6. Rule 170: v = 1.0 and dens = 1.0 (a single flipped cell travels, window stays width 1). 90%.

## What would change my mind
If 110 shows a large CV or h, then 003's 0.29 was a mixture and "partial damage" was
an artifact of averaging.
