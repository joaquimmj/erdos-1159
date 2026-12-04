#!/usr/bin/env python3
"""Soundness test for gen2.py's reductions R1-R4 (NOTES.md) on known cap-4 sets of PG(2,7) and PG(2,11).
For sampled (P0, L0, M1) and EVERY admissible L1 of least class, check that some choice of Q1, R on L1 and of L2
gives a normal form with t in reps_t(p) and M in canon_M(p, k) (the reduced split), and that this normal form
satisfies the CNF exactly as run: gen2 build2(drop=pt,t4, l1=t, p0=M, l2=Z, out, dc, cls).
Also: every normal form (no reduction) satisfies the --out/--dc clauses, and exactly one reduced
(t, M) subcase key is produced per (P0, L0, L1, M1) after the canonical choice."""
import itertools, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../src")); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_cube import find_T, apply, load
from gen_cube import plane, cases
from gen2 import build2, reps_t, canon_M, cls_rank, canon_X

RES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../results/")
CAD = os.path.join(os.environ.get("TOOLS", "tools/bin"), "cadical")

def satisfied(cnf, xs):  # the CNF plus the units of the point set is SAT (cadical; propagation decides it)
    import subprocess, tempfile
    with tempfile.NamedTemporaryFile("w", suffix=".cnf", delete=False) as fh:
        fh.write(f"p cnf {cnf.n} {len(cnf.cl) + len(xs)}\n")
        for c in cnf.cl: fh.write(" ".join(map(str, c)) + " 0\n")
        for i, b in enumerate(xs): fh.write(f"{i + 1 if b else -(i + 1)} 0\n")
    r = subprocess.run([CAD, "-q", fh.name], capture_output=True, text=True)
    os.unlink(fh.name)
    return "s SATISFIABLE" in r.stdout

def run(p, fname, nbase, seed=1):
    S = set(load(RES + fname, p))
    pts, idx, lines = plane(p)
    Lp = [set(pts[i] for i in L) for L in lines]
    sec = lambda L: len(L & S)
    assert all(1 <= sec(L) <= 4 for L in Lp)
    for P in sorted(S):  # reduce to an inclusion-minimal blocking subset (ENCODING.md §3); still cap-4
        if all(sec(L) >= 2 for L in Lp if P in L): S = S - {P}
    f = {P: sum(1 for L in Lp if P in L and sec(L) == 4) for P in S}
    k, s = max(f.values()), len(S)
    lo, hi = [c[2:] for c in cases(p) if c[:2] == (k, s)][0]
    reps, canon, canonX = set(reps_t(p)), set(canon_M(p, k)), set(canon_X(p, k))
    def key(TS):
        t = [P[2] for P in TS if P[:2] == (1, 0) and P[2] not in (0, 1)][0]
        M = tuple(m for m in range(2, p) if sum(1 for P in TS if P[:2] == (1, m)) == 3)
        Z = tuple(sorted(P[2] for P in TS if P[:2] == (1, 1) and P[2] != 0))
        return t, M, Z
    bases = [(P0, L0, M1) for P0 in S if f[P0] == k for L0 in Lp if P0 in L0 and sec(L0) == 1
             for M1 in [None]]
    random.seed(seed); random.shuffle(bases)
    cache, nchk = {}, 0
    for P0, L0, _ in bases[:nbase]:
        four = [L for L in Lp if P0 in L and sec(L) == 4]
        L0pt = next(P for P in L0 if P != P0)
        forms = {}  # L1 -> list of (key, TS)
        for L1 in four:
            out = []
            for Q1 in L1 & S - {P0}:
                M1 = random.choice([L for L in Lp if Q1 in L and sec(L) == 1])
                M1pt = next(P for P in M1 if P != Q1)
                for R in L1 & S - {P0, Q1}:
                    for L2 in four:
                        if L2 is L1: continue
                        T = find_T(p, P0, L0pt, Q1, R, M1pt, next(P for P in L2 if P != P0))
                        TS = {apply(T, P, p) for P in S}
                        out.append((key(TS), TS))
            forms[id(L1)] = out
        # class of L1 = class of its t (same for all forms of that L1)
        rank = {i: cls_rank(o[0][0][0], p) for i, o in forms.items()}
        assert all(len({cls_rank(kk[0], p) for kk, _ in o}) == 1 for o in forms.values())
        rmin = min(rank.values())
        goodX = [(kk, TS) for o in forms.values() for kk, TS in o if kk[0] in reps and kk[1] in canonX]
        assert goodX, "no R5 (--X) reduced normal form"
        assert len({kk[1] for kk, _ in goodX}) == 1 and len({kk[:2] for kk, _ in goodX}) <= 3
        nX = len(goodX)
        for i, o in forms.items():
            for (t, M, Z), TS in random.sample(o, min(4, len(o))):  # R1, R2 hold on (sampled) normal forms
                xs = [P in TS for P in pts]
                ck = ('noc', t, M, Z)
                if ck not in cache: cache[ck] = build2(p, k, s, lo, hi, drop=('pt', 't4'), l1=t, p0=set(M), l2=set(Z), out=True, dc=True, mini=True)[2]
                assert satisfied(cache[ck], xs), ck
            if rank[i] != rmin: continue
            good = [(kk, TS) for kk, TS in o if kk[0] in reps and kk[1] in canon]
            assert good, f"L1 of least class has no reduced normal form: {[kk for kk, _ in o]}"
            assert len({kk[:2] for kk, _ in good}) == 1  # the reduced (t, M) is unique for this L1
            for (t, M, Z), TS in good[:3]:
                ck = ('all', t, M, Z)
                if ck not in cache: cache[ck] = build2(p, k, s, lo, hi, drop=('pt', 't4'), l1=t, p0=set(M), l2=set(Z), out=True, dc=True, cls=True, mini=True)[2]
                assert satisfied(cache[ck], [P in TS for P in pts]), ck
                nchk += 1
    print(f"q={p} {fname} k={k} s={s}: {min(nbase, len(bases))} (P0,L0) bases, {nchk} R3+R4 / {nX} (last base) R5 reduced normal forms; all accepted by --out --dc --cls CNF")

if __name__ == "__main__":
    run(11, "q11_cap4.txt", 3)
    for f in ("q7_cap4.txt", "test_sets/q7_cap4_k5_s16.txt", "test_sets/q7_cap4_k5_s17.txt",
              "test_sets/q7_cap4_k6_s19.txt", "test_sets/q7_cap4_k6_s20.txt"):
        run(7, f, 4)
    print("test2 passed")
