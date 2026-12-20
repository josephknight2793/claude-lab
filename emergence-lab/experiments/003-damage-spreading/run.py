import os, numpy as np
QUICK = os.environ.get("QUICK") == "1"   # smoke test only, not a real run
W = 256
STEPS = 20 if QUICK else 300
TRIALS = 2 if QUICK else 20
def step(rows, table):
    idx = (np.roll(rows, 1, axis=1) << 2) | (rows << 1) | np.roll(rows, -1, axis=1)
    return table[idx]
rng = np.random.default_rng(12345)
init = (rng.random((TRIALS, W)) < 0.5).astype(np.uint8)
flipped = init.copy()
flipped[:, W // 2] ^= 1
D, P = {}, {}
for rule in range(256):
    table = np.array([(rule >> i) & 1 for i in range(8)], dtype=np.uint8)
    a, b = init.copy(), flipped.copy()
    for _ in range(STEPS):
        a, b = step(a, table), step(b, table)
    final = (a != b).mean(axis=1)
    D[rule], P[rule] = float(final.mean()), float((final > 0).mean())
if QUICK: print("QUICK MODE (smoke test)")
print("rule D P")
for r in range(256):
    print(r, round(D[r], 4), round(P[r], 2))
print("---")
for r in (30, 110, 54, 170):
    print(f"rule {r}: D={D[r]:.4f} P={P[r]:.2f}")
print("rules with D > 0.35:", sum(1 for r in D if D[r] > 0.35))
print("rules with D == 0:", sum(1 for r in D if D[r] == 0))
print("rules with 0 < D <= 0.35 and P >= 0.9:", sum(1 for r in D if 0 < D[r] <= 0.35 and P[r] >= 0.9))
print("D(30) - D(110):", round(D[30] - D[110], 4))
