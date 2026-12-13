#!/usr/bin/env python3
"""Singer-coset family at q = 9 and q = 27 (prime powers, char 3), for comparison with the prime case.
GF(q^3) = GF(3^n), n = 3e, built from a primitive polynomial over F_3 (found by search); point i of PG(2,q) is
g^i mod N, N = q^2+q+1 (GF(q)^* = <g^N>); the line D = {i : Tr_{q^3/q}(g^i) = 0}, Tr(x) = x + x^q + x^{q^2}.
q = 9 : N = 91 = 7*13. Exhaustive over all unions of cosets of the subgroups of index m = 7, 13 (all T subset Z_m).
q = 27: N = 757 is prime, so the only proper coset family is trivial; instead we test sets invariant under the
multiplier x -> 3x (order 9 on Z_757) and x -> 27x (order 3), i.e. unions of Frobenius orbits, by CP-SAT, cap 4..6."""
import itertools, sys
from collections import Counter


def gf_tables(n):
    Q = 3 ** n
    for coeffs in itertools.product(range(3), repeat=n):
        if coeffs[0] == 0: continue
        # x^n = sum coeffs[i] x^i
        e = [1] + [0] * (n - 1); seen = 0; ok = True
        exp_t = []
        for i in range(Q - 1):
            exp_t.append(tuple(e))
            top = e[-1]; e = [0] + e[:-1]
            e = [(e[j] + top * coeffs[j]) % 3 for j in range(n)]
            if e == [1] + [0] * (n - 1) and i < Q - 2: ok = False; break
        if ok and e == [1] + [0] * (n - 1):
            log_t = {v: i for i, v in enumerate(exp_t)}
            return exp_t, log_t
    raise RuntimeError


def singer_D(e):
    q = 3 ** e; n = 3 * e; Q = q ** 3; N = q * q + q + 1
    ex, lg = gf_tables(n)
    D = set()
    for i in range(Q - 1):
        s = [(a + b + c) % 3 for a, b, c in zip(ex[i], ex[(i * q) % (Q - 1)], ex[(i * q * q) % (Q - 1)])]
        if not any(s): D.add(i % N)
    D = sorted(D); assert len(D) == q + 1, len(D)
    diffs = Counter((a - b) % N for a in D for b in D if a != b); assert len(diffs) == N - 1 and set(diffs.values()) == {1}
    return q, N, D


def q9():
    q, N, D = singer_D(2)
    print(f"q = 9: N = {N}, D = {D}")
    for m in (7, 13):
        L = Counter(x % m for x in D); Lf = [L.get(r, 0) for r in range(m)]
        best = {}
        for mask in range(1, 2 ** m):
            T = [i for i in range(m) if mask >> i & 1]
            loads = [sum(Lf[(t - j) % m] for t in T) for j in range(m)]
            if min(loads) >= 1:
                c = max(loads); best[c] = best.get(c, 0) + 1
        print(f"  m = {m} (cosets of size {N//m}): L = {Lf}; blocking unions by cap: {dict(sorted(best.items()))}")


def q27():
    from ortools.sat.python import cp_model
    q, N, D = singer_D(3)
    print(f"q = 27: N = {N} (prime), |D| = {len(D)}")
    Dset = set(D)
    for mult in (3, 27):
        # orbits of x -> mult x on Z_N (Frobenius-type multipliers; mult*D is a translate of D)
        seen, orbs = set(), []
        for x in range(N):
            if x in seen: continue
            o, y = [], x
            while y not in o: o.append(y); y = y * mult % N
            seen.update(o); orbs.append(o)
        shift = [s for s in range(N) if {(mult * x) % N for x in D} == {(x + s) % N for x in D}]
        oid = {x: i for i, o in enumerate(orbs) for x in o}
        for C in (4, 5, 6):
            mdl = cp_model.CpModel(); v = [mdl.NewBoolVar(f"o{i}") for i in range(len(orbs))]
            rows = set()
            for t in range(N):
                row = Counter(oid[(d + t) % N] for d in D)
                key = tuple(sorted(row.items()))
                if key in rows: continue
                rows.add(key)
                e = sum(c * v[i] for i, c in row.items()); mdl.Add(e >= 1); mdl.Add(e <= C)
            sol = cp_model.CpSolver(); sol.parameters.max_time_in_seconds = 60; sol.parameters.num_workers = 1
            st = sol.Solve(mdl)
            res = sol.StatusName(st)
            extra = ''
            if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
                S = {x for i, o in enumerate(orbs) if sol.Value(v[i]) for x in o}
                loads = Counter(len(S & {(d + t) % N for d in D}) for t in range(N))
                extra = f" |S| = {len(S)}, load histogram {dict(sorted(loads.items()))}"
            print(f"  multiplier {mult}: {len(orbs)} orbits, mult*D = D + {shift}, cap {C}: {res}{extra}")


if __name__ == '__main__':
    q9(); q27()
