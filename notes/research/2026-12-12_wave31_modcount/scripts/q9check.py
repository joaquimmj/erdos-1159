"""Where primality enters: q = 9 (and 7 for comparison).
(a) Sylow p-subgroup U (unitriangular) orbits on points: sizes 1, q, q^2 -> Fix(U)=0 for C<q.
(b) Fix(elation) and Fix(J3) for C=4 by direct block DFS (time-limited)."""
import os, subprocess, sys
from plane import plane, perm_of, gen_group, orbits
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(HERE, "..", "data")

def cyc(g):
    n = len(g); sn = [False] * n; cs = []
    for i in range(n):
        if not sn[i]:
            c = []; j = i
            while not sn[j]: sn[j] = True; c.append(j); j = g[j]
            cs.append(c)
    return cs

def fixcount(q, lines, blocks, C, tag, tmax):
    inc = os.path.join(DATA, f"tmp_{tag}.inc"); blk = os.path.join(DATA, f"tmp_{tag}.blk")
    with open(inc, "w") as f:
        f.write(f"{len(lines)}\n")
        for l in lines: f.write(f"{len(l)} " + " ".join(map(str, l)) + "\n")
    # order blocks: those meeting many short lines first (simple: by min index of a line they finish)
    with open(blk, "w") as f:
        f.write(f"{len(blocks)}\n")
        for b in blocks: f.write(f"{len(b)} " + " ".join(map(str, b)) + "\n")
    try:
        out = subprocess.run(["nice", "-n", "19", os.path.join(HERE, "count"), inc, str(C), blk],
                             capture_output=True, text=True, timeout=tmax).stdout
        return out.strip().replace("\n", "; ")
    except subprocess.TimeoutExpired:
        return "timeout"

for q in (7, 9):
    P, lines, idx, A, M = plane(q)
    one = 1
    ws = [1, 3] if q == 9 else [1]  # F_9 additive basis {1, i} (code 3 = i)
    gens = []
    for (i, j) in [(0, 1), (0, 2), (1, 2)]:
        for a in ws:
            g = [[1 if r == c else 0 for c in range(3)] for r in range(3)]; g[i][j] = a
            gens.append(perm_of(g, q, P, idx, A, M))
    U = gen_group(gens, len(P))
    print(f"q={q}: |U|={len(U)} point-orbit sizes {sorted(len(o) for o in orbits(U, len(P)))}")
    el = perm_of([[1, 0, 1], [0, 1, 0], [0, 0, 1]], q, P, idx, A, M)
    j3 = perm_of([[1, 1, 0], [0, 1, 1], [0, 0, 1]], q, P, idx, A, M)
    for name, g in (("elation", el), ("J3", j3)):
        cs = cyc(g)
        sizes = sorted(len(c) for c in cs)
        cs.sort(key=lambda c: (len(c) > 1, c))
        print(f"  {name}: cycle sizes {dict((s, sizes.count(s)) for s in set(sizes))}; C=4 Fix = "
              f"{fixcount(q, lines, cs, 4, f'{q}_{name}', 240)}", flush=True)
