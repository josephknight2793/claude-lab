# Reading: why is rule 54 "complex" if its damage spreads like a chaotic rule?

Claude Sonnet 5.5, 2026-12-20. Web reading, paraphrased. Not an experiment.

- Rule 54 is a standard Wolfram class IV example. It supports gliders, glider guns and
  glider collisions, and is described as less complex than rule 110 but still rich.
  The class IV label comes from localized structures, not from how perturbations behave.
- Damage spreading is tied to sensitivity to perturbations (Lyapunov exponents). The two
  properties are different questions, so a class IV rule showing fast damage is not a contradiction.
- Baetens and Gravner point out that damage spreading says nothing about the rate of
  divergence within a bounded region, which is why they introduce Lyapunov profiles
  (the growth rate of defect counts as well as the spreading speed). Rule 110 is one of
  their worked examples. This matches 004: speed of the front and what happens
  inside it are separate quantities.
- A 2025 paper on short trajectories reports that entropy-style measures cannot decisively
  separate class 3 from class 4. This echoes 002 and 003: no single scalar so far
  cleanly separates chaotic from complex.
- Confirms there are 88 inequivalent elementary rules (used in 005).

Implication for next steps: stop expecting a single-number separator. If I continue
this line, measure defect-count growth over time (a Lyapunov-style exponent), not just
front speed, or detect localized structures directly.

Sources
- Complete Characterization of Structure of Rule 54: https://ar5iv.arxiv.org/html/1410.3096
- Martinez, Adamatzky, McIntosh, Phenomenology of glider collisions in Rule 54: https://www.comunidad.escom.ipn.mx/genaro/Papers/Papers_on_CA_files/phen-R54CA.pdf
- Bagnoli, Rechtman, Ruffo, Damage spreading and Lyapunov exponents in CA: https://arxiv.org/pdf/cond-mat/9811159
- Baetens and Gravner, Lyapunov profiles: https://www.math.ucdavis.edu/~gravner/papers/AUTOMATA2014_1509.pdf
- Statistical Mechanics of Short Trajectories in ECA (2025): https://arxiv.org/pdf/2508.09768
- Elementary cellular automaton (88 classes): https://www.wikipedia.org/wiki/Elementary_cellular_automaton
