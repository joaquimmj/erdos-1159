# "mu_r in the non-split torus at R" family (lift of the Z3 symmetry of the q = 5 witness).
# R = (0:1:0).  Identify (X,Z) with xi in F_{p^2} = F_p[t]/(t^2 - nu) (nu a non-square).  M_e: (xi, Y) -> (beta*xi, e*Y)
# with beta = gamma^((p+1)/r) (gamma a generator of F_{p^2}^*), e in F_p^*.  H = <M_e> fixes R and acts on the
# pencil at R with order r.  Sets: unions of H-orbits of points != R with EXACTLY 2 points on each of the p+1 lines
# through R (the exact eps = 0 tangent-free shape, k = 2 in every choice of ell_inf), every other line in [1,C].
# Decided by CaDiCaL over orbit variables.
import sys, itertools, time
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
def run(p, r, C, e_list=None, tlimit=None):
    nu = next(t for t in range(2, p) if pow(t, (p - 1) // 2, p) == p - 1)
    mul2 = lambda a, b: ((a[0]*b[0] + nu*a[1]*b[1]) % p, (a[0]*b[1] + a[1]*b[0]) % p)
    def pw2(a, n):
        r_ = (1, 0)
        for _ in range(n): r_ = mul2(r_, a)
        return r_
    def order2(a):
        k, x = 1, a
        while x != (1, 0): x = mul2(x, a); k += 1
        return k
    gamma = next((u, v) for u in range(p) for v in range(1, p) if order2((u, v)) == p * p - 1)
    beta = pw2(gamma, (p + 1) // r)
    def norm(P):
        for t in P:
            if t % p:
                i = pow(t, p - 2, p); return tuple(x * i % p for x in P)
    pts = sorted({norm(v) for v in itertools.product(range(p), repeat=3) if any(v)})
    R = (0, 1, 0)
    lines = pts
    inc = {L: [P for P in pts if (P[0]*L[0] + P[1]*L[1] + P[2]*L[2]) % p == 0] for L in lines}
    pencil = [L for L in lines if L[1] == 0]          # lines through R: a X + c Z = 0
    others = [L for L in lines if L[1] != 0]
    results = {}
    for e in (e_list or range(1, p)):
        def act(P):   # (X, Y, Z) with xi = X + Z t
            xi = mul2((P[0], P[2]), beta); return norm((xi[0], e * P[1] % p, xi[1]))
        orb_of, orbits = {}, []
        for P in pts:
            if P == R or P in orb_of: continue
            O, Q = [], P
            while Q not in orb_of:
                orb_of[Q] = len(orbits); O.append(Q); Q = act(Q)
            orbits.append(O)
        pool = IDPool(start_from=len(orbits) + 1); cl = []
        def card(L, lo, hi):
            lits = []
            for P in inc[L]:
                if P == R: continue
                lits.append(orb_of[P] + 1)          # multiplicity: an orbit may meet a line twice
            if lo >= 1: cl.extend(CardEnc.atleast(lits, bound=lo, vpool=pool, encoding=EncType.seqcounter).clauses)
            if hi < len(lits): cl.extend(CardEnc.atmost(lits, bound=hi, vpool=pool, encoding=EncType.seqcounter).clauses)
        cl.append([-(len(orbits) + 10**6)]) if False else None
        for L in pencil: card(L, 2, 2)
        for L in others: card(L, 1, C)
        # R itself excluded (not a variable)
        s = Cadical153(bootstrap_with=cl); t0 = time.time(); ok = s.solve()
        sol = None
        if ok:
            mdl = set(l for l in s.get_model() if l > 0)
            sol = [P for i, O in enumerate(orbits) if (i + 1) in mdl for P in O]
            loads = [sum(1 for P in inc[L] if P in set(sol)) for L in lines]
            assert min(loads) >= 1 and max(loads) <= C and all(sum(1 for P in inc[L] if P in set(sol)) == 2 for L in pencil)
        results[e] = (ok, len(orbits), round(time.time() - t0, 2), len(sol) if sol else None)
        if ok:
            with open(f'../data/torus_p{p}_r{r}_C{C}_e{e}.txt', 'w') as f:
                f.write(f'# p={p} r={r} C={C} e={e} nu={nu} beta={beta} |S|={len(sol)}  points (X,Y,Z), R=(0,1,0)\n')
                for P in sorted(sol): f.write(' '.join(map(str, P)) + '\n')
    return results
if __name__ == '__main__':
    p, r, C = map(int, sys.argv[1:4])
    res = run(p, r, C)
    nsat = sum(1 for v in res.values() if v[0])
    print(f"p={p} r={r} C={C}: SAT for {nsat}/{len(res)} values of e;", {e: v for e, v in res.items() if v[0]} or '', 'orbits', next(iter(res.values()))[1], 'max t', max(v[2] for v in res.values()))
