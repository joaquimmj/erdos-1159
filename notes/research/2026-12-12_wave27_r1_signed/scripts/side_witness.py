"""Build and check the separating K_2-invariant R1 witness with signed side orbits (p = 29, C = 7).
Vertices (0:1:0), (1:0:0) weight 1, (0:0:1) weight 0; curve orbits {(x, c x^2, 1) : x != 0} for c in {4, 18, 19},
weight 1 each; side points (0, y, 1), y != 0, weight +1 if y is a square mod p and -1 otherwise.
Writes the witness file and checks it with a plain all-lines count (pure Python, independent of plane_check.py).
usage: side_witness.py out_file"""
import sys
p, C, CS = 29, 7, (4, 18, 19)
sq = {x * x % p for x in range(1, p)}
pts = {(0, 1, 0): 1, (1, 0, 0): 1}
for c in CS:
    for x in range(1, p):
        pts[(x, c * x * x % p, 1)] = pts.get((x, c * x * x % p, 1), 0) + 1
for y in range(1, p):
    pts[(0, y, 1)] = 1 if y in sq else -1
pts = {k: m for k, m in pts.items() if m}
lines = [(1, 0, 0)] + [(a, 1, 0) for a in range(p)] + [(a, b, 1) for a in range(p) for b in range(p)]
hist = {}
for (a, b, c) in lines:
    L = sum(m for (x, y, z), m in pts.items() if (a * x + b * y + c * z) % p == 0)
    hist[L] = hist.get(L, 0) + 1
ok = min(hist) >= 1 and max(hist) <= C
print(f"p={p} C={C} points={len(pts)} negative={sum(m < 0 for m in pts.values())} mass={sum(pts.values())} "
      f"lines={len(lines)} hist={dict(sorted(hist.items()))} -> {'OK' if ok else 'FAIL'}")
with open(sys.argv[1], 'w') as f:
    f.write(f"# p {p} C {C}  (K_2-invariant signed multiset with signed side orbit on x = 0; columns x y z multiplicity)\n")
    for (x, y, z), m in sorted(pts.items()):
        f.write(f"{x} {y} {z} {m}\n")
