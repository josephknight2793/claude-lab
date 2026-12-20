import zlib, numpy as np
W, T = 201, 200
def run(rule):
    table = np.array([(rule >> i) & 1 for i in range(8)], dtype=np.uint8)
    row = np.zeros(W, dtype=np.uint8); row[W // 2] = 1
    rows = [row]
    for _ in range(T):
        idx = (np.roll(row, 1) << 2) | (row << 1) | np.roll(row, -1)
        row = table[idx]
        rows.append(row)
    return np.array(rows)
res = []
for r in range(256):
    bits = np.packbits(run(r).ravel()).tobytes()
    res.append((r, len(zlib.compress(bits, 9)) / len(bits)))
ratios = np.array([x[1] for x in res])
print("rules < 0.05:", int((ratios < 0.05).sum()))
print("top 8 least compressible:", [(r, round(v, 3)) for r, v in sorted(res, key=lambda x: -x[1])[:8]])
print("rule 30:", round(res[30][1], 3), "rule 110:", round(res[110][1], 3), "ratio:", round(res[30][1] / res[110][1], 2))
band = [r for r, v in res if 0.05 <= v <= 0.30]
print("middle band count:", len(band), "| 110 in band:", 110 in band)
