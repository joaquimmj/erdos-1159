import tempfile
#!/usr/bin/env python3
"""Soundness test of gentomo.build + the normalisation of NOTE.md section 3 on real cap-4 sets.
For each real set S (PG(2,7) test sets, Klein's 21-set of PG(2,11)), P0 in S, a tangent L0 at P0 and random frames:
put P0 = vertical direction, L0 = line at infinity, A = S minus P0 (affine). Normalise A (lex-min slope, orbit rep,
units), read off ALL parameters of the normalised set, build the CNF with them (cfg, units, forbids of smaller orbits)
and check with CaDiCaL that the normalised set (as unit clauses) is a model. Negative control: one wrong cfg entry
(size moved to another line) must be UNSAT under the same units.
usage: test_gentomo.py [nframes]"""
import itertools, random, subprocess, sys, os
from gentomo import build, model_of
from orbits import configs, image
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../.."))
CAD = os.path.join(os.environ.get("TOOLS", "tools/bin"), "cadical")

def norm(v, p):
    v = [x % p for x in v]
    for x in v:
        if x:
            i = pow(x, -1, p); return tuple(y * i % p for y in v)

def read(path, p):
    return {norm(list(map(int, l.split())), p) for l in open(path) if l.strip() and not l.startswith('#')}

def inv3(M, p):
    (a, b, c), (d, e, f), (g, h, i) = M
    det = (a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)) % p
    di = pow(det, -1, p)
    adj = [[e * i - f * h, c * h - b * i, b * f - c * e], [f * g - d * i, a * i - c * g, c * d - a * f],
           [d * h - e * g, b * g - a * h, a * e - b * d]]
    return [[x * di % p for x in r] for r in adj]

def mul(M, v, p): return norm([sum(M[r][k] * v[k] for k in range(3)) for r in range(3)], p)

def cfg(A, p, m): return tuple(sum(1 for a in range(p) if (a, (m * a + c) % p) in A) for c in range(p))
def rep(v, p): return min(image(v, b, d, p) for b in range(1, p) for d in range(p))

def normalise(A, p):
    reps = {m: rep(cfg(A, p, m), p) for m in range(p)}
    m0 = min(range(p), key=lambda m: reps[m])
    A = {(a, (b - m0 * a) % p) for a, b in A}                      # shear: slope m0 -> slope 0
    v = cfg(A, p, 0)
    beta, delta = next((b, d) for b in range(1, p) for d in range(p) if image(v, b, d, p) == reps[m0])
    A = {(a, (beta * b + delta) % p) for a, b in A}
    r = cfg(A, p, 0); assert r == reps[m0]
    cs = r.index(max(r)); xs = sorted(a for a in range(p) if (a, cs) in A)
    s = pow(xs[1] - xs[0], -1, p)
    A = {((a - xs[0]) * s % p, b) for a, b in A}
    assert (0, cs) in A and (1, cs) in A and cfg(A, p, 0) == r
    return A, r, cs

def params(A, p):
    sizes = {n for m in range(p) for n in cfg(A, p, m)}
    cols = [sum(1 for b in range(p) if (a, b) in A) for a in range(p)]
    sp = [{k: cfg(A, p, m).count(k) for k in sizes} for m in range(p)]
    pin, pout = [], []
    for a, b in itertools.product(range(p), repeat=2):
        pr = {k: sum(1 for m in range(p) if cfg(A, p, m)[(b - m * a) % p] == k) for k in sizes}
        (pin if (a, b) in A else pout).append(pr)
    uniq = lambda L: [dict(t) for t in {tuple(sorted(d.items())) for d in L}]
    return cols, sizes, sp, uniq(pin), uniq(pout)

def solve(cnf, extra):
    path = os.path.join(tempfile.gettempdir(), "_t627.cnf")
    with open(path, "w") as f:
        f.write(f"p cnf {cnf.n} {len(cnf.cl) + len(extra)}\n")
        for c in cnf.cl + [[l] for l in extra]: f.write(" ".join(map(str, c)) + " 0\n")
    r = subprocess.run([CAD, "-q", path], capture_output=True, text=True).stdout
    os.remove(path)
    return "s SATISFIABLE" in r

def main():
    nf = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    random.seed(1)
    sets = [(7, f"{REPO}/results/test_sets/{f}") for f in sorted(os.listdir(f"{REPO}/results/test_sets"))]
    sets.append((11, f"{REPO}/results/q11_cap4.txt"))
    ok = bad = 0
    for p, path in sets:
        S = read(path, p)
        pts = sorted({norm(v, p) for v in itertools.product(range(p), repeat=3) if any(v)})
        for _ in range(nf):
            tg = lambda P0: [L for L in pts if sum(x * y for x, y in zip(L, P0)) % p == 0
                             and sum(1 for Q in S if sum(x * y for x, y in zip(L, Q)) % p == 0) == 1]
            P0 = random.choice([P for P in sorted(S) if tg(P)])   # (test sets need not be minimal)
            tang = tg(P0)
            L0 = random.choice(tang)
            Q = random.choice([P for P in pts if P != P0 and sum(x * y for x, y in zip(L0, P)) % p == 0])
            e1 = random.choice([P for P in pts if sum(x * y for x, y in zip(L0, P)) % p])
            M = inv3([[e1[r], Q[r], P0[r]] for r in range(3)], p)
            img = {mul(M, P, p) for P in S}
            assert (0, 0, 1) in img and all(P[0] != 0 for P in img if P != (0, 0, 1))
            A = {(P[1], P[2]) for P in img if P != (0, 0, 1)}
            A, r, cs = normalise(A, p)
            cols, sizes, sp, pin, pout = params(A, p)
            forbid = []
            for m in (range(1, p) if p <= 7 else []):   # shortcut: forbids only tested for p=7 (p=11 enumeration too slow)
                cnt = sp[m]
                forbid += [(m, v) for v in configs(p, {k: n for k, n in cnt.items() if n})
                           if rep(v, p) < r]
            assert all(cfg(A, p, m) != v for m, v in forbid)
            cnf = build(p, cols, sizes, sp, pin, pout, cfg={0: list(r)}, units=[(0, cs), (1, cs)], forbid=forbid)
            good = solve(cnf, model_of(A, p))
            # negative control: swap the sizes of two lines of slope 0 with different sizes
            i, j = next((i, j) for i in range(p) for j in range(p) if r[i] != r[j])
            w = list(r); w[i], w[j] = w[j], w[i]
            neg = build(p, cols, sizes, sp, pin, pout, cfg={0: w}, units=[(0, cs), (1, cs)])
            badc = solve(neg, model_of(A, p))
            print(os.path.basename(path), "P0", P0, "L0", L0, "nforbid", len(forbid), "model ok" if good else "FAIL",
                  "neg ok" if not badc else "NEG FAIL", flush=True)
            ok += good and not badc; bad += (not good) or badc
    print("passed", ok, "failed", bad)
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
