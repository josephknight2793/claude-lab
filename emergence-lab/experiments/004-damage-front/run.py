import os, numpy as np
QUICK = os.environ.get("QUICK") == "1"   # smoke test only, not a real run
W = 64 if QUICK else 1024
STEPS = 20 if QUICK else 400
TRIALS = 2 if QUICK else 20
assert W > 2 * STEPS, "damage could wrap"
FLIP = W // 2
idx = np.arange(W)
def step(rows, table):
    k = (np.roll(rows, 1, axis=1) << 2) | (rows << 1) | np.roll(rows, -1, axis=1)
    return table[k]
rng = np.random.default_rng(2024)
init = (rng.random((TRIALS, W)) < 0.5).astype(np.uint8)
flipped = init.copy(); flipped[:, FLIP] ^= 1
rows = {}
for rule in range(256):
    table = np.array([(rule >> i) & 1 for i in range(8)], dtype=np.uint8)
    a, b = init.copy(), flipped.copy()
    for _ in range(STEPS):
        a, b = step(a, table), step(b, table)
    diff = a != b
    n = diff.sum(axis=1)
    alive = n > 0
    h = 1 - alive.mean()
    if alive.any():
        d = diff[alive]
        lo = np.where(d, idx, W).min(axis=1); hi = np.where(d, idx, -1).max(axis=1)
        v = (np.maximum(hi - FLIP, FLIP - lo) / STEPS).mean()
        dens = (n[alive] / (hi - lo + 1)).mean()
        F = n[alive] / W
        cv = F.std() / F.mean()
    else:
        v = dens = cv = float("nan")
    rows[rule] = (float(v), float(dens), float(h), float(cv))
if QUICK: print("QUICK MODE (smoke test)")
print("rule v dens h CV")
for r in range(256):
    v, dens, h, cv = rows[r]
    print(r, round(v, 3), round(dens, 3), round(h, 2), round(cv, 3))
print("---")
for r in (30, 110, 54, 170):
    v, dens, h, cv = rows[r]
    print(f"rule {r}: v={v:.3f} dens={dens:.3f} h={h:.2f} CV={cv:.3f}")
chaotic = sum(1 for r in rows if rows[r][1] > 0.35 and rows[r][0] > 0.5)
print("rules with dens > 0.35 and v > 0.5:", chaotic)
print("rules with h == 1.0 (always healed):", sum(1 for r in rows if rows[r][2] == 1.0))
