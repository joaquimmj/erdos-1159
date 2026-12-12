r"""Torus family: K_r = {diag(a, a^r, 1)} of order p-1 acting on PG(2,p).
Orbits O_c = {(a, c a^r, 1)}.  S = vertices subset  U  union_{c in B} O_c.
Generic line loads: L(s) = sum_{c in B} nu(c s), nu = histogram of f(v)=(1-v) v^{-r}, v in F_p\{0,1}.
Vertex-line loads as in the notes.  Exact min-cap via CP-SAT.  usage: lo hi Cmax"""
import sys, json, math
from ortools.sat.python import cp_model

def primes(a, b):
    return [n for n in range(max(a,2), b+1) if all(n % d for d in range(2, int(n**0.5)+1))]

def primroot(p):
    fs = [q for q in range(2, p) if (p-1) % q == 0 and all(q % d for d in range(2, q))]
    for g in range(2, p):
        if all(pow(g, (p-1)//q, p) != 1 for q in fs): return g

def nu_hist(p, r, g, lg):
    nu = [0]*(p-1)  # indexed by discrete log
    for v in range(2, p):
        val = (1 - v) * pow(v, (p-1-r) % (p-1), p) % p
        nu[lg[val]] += 1
    return nu

def canon(p, r):
    # S3 on triangle acts on exponent lattice Z_{p-1}^2 (x/z, y/z exponents)
    n = p-1
    K = [(i % n, r*i % n) for i in range(n)]
    maps = [lambda i, j: (i, j), lambda i, j: (j, i), lambda i, j: (-i, j-i), lambda i, j: (j-i, -i),
            lambda i, j: (-j, i-j), lambda i, j: (i-j, -j)]
    best = None
    for f in maps:
        img = tuple(sorted(((a % n), (b % n)) for a, b in (f(i, j) for i, j in K)))
        if best is None or img < best: best = img
    return best

def solve(p, r, nu, lg, C, tlim=30.0):
    n = p-1
    g1, g2 = math.gcd(r, n), math.gcd(r-1, n)
    md = cp_model.CpModel()
    x = [md.NewBoolVar(f'x{k}') for k in range(n)]
    V = [md.NewBoolVar(f'v{i}') for i in range(3)]   # V0=(0,1,0), V1=(1,0,0), V2=(0,0,1)
    md.Add(x[0] == 1)
    supp = [k for k in range(n) if nu[k]]
    # generic lines
    for s in range(n):
        t = [nu[k]*x[(k - s) % n] for k in supp]   # c = k - s  => c+s = k
        md.Add(sum(t) >= 1); md.Add(sum(t) <= C)
    b = sum(x)
    # axis lines: x=0 contains V0,V2 ; y=0 contains V1,V2 ; z=0 contains V0,V1
    md.Add(V[0] + V[2] >= 1); md.Add(V[1] + V[2] >= 1); md.Add(V[0] + V[1] >= 1)
    # type 2 lines x = e z : load b + V0
    md.Add(b + V[0] <= C)
    # type 3: y = e z: g1 * #{c in B : e - c in r*Z_n} + V1, for each class of e mod g1
    for cls in range(g1):
        t = sum(x[k] for k in range(n) if (cls - k) % g1 == 0)
        md.Add(g1*t + V[1] >= 1); md.Add(g1*t + V[1] <= C)
    for cls in range(g2):
        t = sum(x[k] for k in range(n) if (cls - k) % g2 == 0)
        md.Add(g2*t + V[2] >= 1); md.Add(g2*t + V[2] <= C)
    s_ = cp_model.CpSolver(); s_.parameters.max_time_in_seconds = tlim; s_.parameters.num_workers = 1
    res = s_.Solve(md)
    if res in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return 'SAT', [k for k in range(n) if s_.Value(x[k])], [s_.Value(v) for v in V]
    return ('UNSAT' if res == cp_model.INFEASIBLE else 'UNKNOWN'), None, None

if __name__ == '__main__':
    lo, hi, Cmax = map(int, sys.argv[1:4])
    allres = {}
    for p in primes(lo, hi):
        g = primroot(p); lg = [0]*p; a = 1
        for i in range(p-1): lg[a] = i; a = a*g % p
        seen = set(); rows = []
        for r in range(2, p-1):
            n = p-1
            if math.gcd(r, n) > 2 or math.gcd(r-1, n) > 2: continue
            cK = canon(p, r)
            if cK in seen: continue
            seen.add(cK)
            nu = nu_hist(p, r, g, lg)
            mx = max(nu)
            rec = [r, mx]
            if mx <= Cmax:
                for C in range(max(mx, 2), Cmax+1):
                    st, B, V = solve(p, r, nu, lg, C)
                    if st == 'SAT': rec += [C, B, V]; break
                    if st == 'UNKNOWN': rec += ['?%d' % C]
            rows.append(rec)
        caps = [rr[2] for rr in rows if len(rr) > 2 and isinstance(rr[2], int)]
        print(p, 'classes', len(rows), 'min maxnu', min(rr[1] for rr in rows), 'best cap', min(caps) if caps else None,
              'cap counts', {c: caps.count(c) for c in sorted(set(caps))}, 'unknown', sum(1 for rr in rows if any(isinstance(z, str) for z in rr)), flush=True)
        allres[p] = rows
    json.dump(allres, open(f'torus_scan_{lo}_{hi}_C{Cmax}.json', 'w'))
