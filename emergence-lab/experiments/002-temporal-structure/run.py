import zlib, numpy as np
W, T_TOTAL, DISCARD, SEEDS = 256, 400, 100, 3
def run(rule, rng):
    table = np.array([(rule >> i) & 1 for i in range(8)], dtype=np.uint8)
    row = (rng.random(W) < 0.5).astype(np.uint8)
    rows = []
    for t in range(T_TOTAL):
        idx = (np.roll(row, 1) << 2) | (row << 1) | np.roll(row, -1)
        row = table[idx]
        if t >= DISCARD: rows.append(row)
    return np.array(rows)
def ratio(a):
    b = np.packbits(a.ravel()).tobytes()
    return len(zlib.compress(b, 9)) / len(b)
scores = {}
for r in range(256):
    Cs, Ns, Ts = [], [], []
    for s in range(SEEDS):
        rng = np.random.default_rng(1000 * s + r)
        a = run(r, rng)
        orig = ratio(a)
        shuf = ratio(a[rng.permutation(len(a))])
        N = shuf; T = max(0.0, 1 - orig / shuf)
        Cs.append(N * T); Ns.append(N); Ts.append(T)
    scores[r] = (np.mean(Cs), np.mean(Ns), np.mean(Ts))
rank = sorted(scores, key=lambda r: -scores[r][0])
pos = {r: i + 1 for i, r in enumerate(rank)}
print("top 15:", [(r, round(scores[r][0], 3)) for r in rank[:15]])
for r in (110, 124, 137, 193, 54, 30, 170, 240):
    print(f"rule {r}: rank {pos[r]}, C={scores[r][0]:.3f}, N={scores[r][1]:.3f}, T={scores[r][2]:.3f}")
print("rules with C > 0.10:", sum(1 for r in scores if scores[r][0] > 0.10))
print("family in top 10:", [r for r in (110, 124, 137, 193) if pos[r] <= 10])
