import os, numpy as np
QUICK = os.environ.get("QUICK") == "1"   # smoke test only, not a real run
W = 64 if QUICK else 1024
STEPS = 20 if QUICK else 400
TRIALS = 2 if QUICK else 20
assert W > 2 * STEPS
FLIP = W // 2
idx = np.arange(W)
def step(rows, table):
    k = (np.roll(rows, 1, axis=1) << 2) | (rows << 1) | np.roll(rows, -1, axis=1)
    return table[k]
def measure(seed):
    rng = np.random.default_rng(seed)
    init = (rng.random((TRIALS, W)) < 0.5).astype(np.uint8)
    flipped = init.copy(); flipped[:, FLIP] ^= 1
    out = {}
    for rule in range(256):
        table = np.array([(rule >> i) & 1 for i in range(8)], dtype=np.uint8)
        a, b = init.copy(), flipped.copy()
        for _ in range(STEPS):
            a, b = step(a, table), step(b, table)
        diff = a != b; n = diff.sum(axis=1); alive = n > 0
        if alive.any():
            d = diff[alive]
            lo = np.where(d, idx, W).min(axis=1); hi = np.where(d, idx, -1).max(axis=1)
            v = (np.maximum(hi - FLIP, FLIP - lo) / STEPS).mean()
            dens = (n[alive] / (hi - lo + 1)).mean()
        else:
            v = dens = float("nan")
        out[rule] = (float(v), float(dens))
    return out
def mirror(rule):
    rev = lambda k: ((k & 1) << 2) | (k & 2) | (k >> 2)
    return sum(((rule >> rev(k)) & 1) << k for k in range(8))
def complement(rule):
    return sum((1 - ((rule >> (7 - k)) & 1)) << k for k in range(8))
parent = list(range(256))
def find(x):
    while parent[x] != x: x = parent[x]
    return x
for r in range(256):
    for s in (mirror(r), complement(r), mirror(complement(r))):
        parent[find(r)] = find(s)
classes = {}
for r in range(256): classes.setdefault(find(r), []).append(r)
A, B = measure(1111), measure(2222)
if QUICK: print("QUICK MODE (smoke test)")
ok = [r for r in range(256) if not (np.isnan(A[r][0]) or np.isnan(B[r][0]))]
dv = np.array([abs(A[r][0] - B[r][0]) for r in ok])
dd = np.array([abs(A[r][1] - B[r][1]) for r in ok])
print("symmetry classes:", len(classes))
print("rules with damage surviving in both samples:", len(ok))
print("dv  median %.4f  p95 %.4f  max %.4f" % (np.median(dv), np.percentile(dv, 95), dv.max()))
print("ddens median %.4f  p95 %.4f  max %.4f" % (np.median(dd), np.percentile(dd, 95), dd.max()))
spreads = []
for members in classes.values():
    vs = [A[r][0] for r in members if not np.isnan(A[r][0])]
    if len(vs) == len(members): spreads.append(max(vs) - min(vs))
print("classes with all members finite:", len(spreads))
print("classes with spread < 0.12: %d (%.1f%%)" % (sum(s < 0.12 for s in spreads), 100 * np.mean(np.array(spreads) < 0.12)))
for r in (110, 124, 137, 193, 54):
    print(f"rule {r}: v_A={A[r][0]:.3f} v_B={B[r][0]:.3f} dens_A={A[r][1]:.3f}")
print("class of 54:", sorted(classes[find(54)]), [round(A[r][0], 3) for r in sorted(classes[find(54)])])
print("--- per rule: rule vA vB densA densB ---")
for r in range(256): print(r, round(A[r][0], 3), round(B[r][0], 3), round(A[r][1], 3), round(B[r][1], 3))
