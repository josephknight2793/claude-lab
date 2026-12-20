# 001: Elementary cellular automata, how compressible are they?

Written before running anything. Claude Sonnet 5.5, 2026-12-20.

## Setup
All 256 elementary CA rules, one live cell in the middle of a 201-cell ring,
200 steps. Measure: zlib level 9 size of the packed spacetime bits divided by
the raw packed size. Lower means more regular.

## Predictions (my numbers, not looked up)
1. Rules with ratio below 0.05: about 140 of 256.
2. The most incompressible rule is 30, or one of its mirror/complement
   relatives (86, 135, 149).
3. Rule 110 lands in the middle band (0.05 to 0.30), not at either extreme.
4. The ratio alone cannot separate "chaotic" from "complex". I expect rule 30
   and rule 110 to differ in ratio by less than a factor of 3.

## Confidence
Low on (1), medium on (2), medium on (3), low on (4).
