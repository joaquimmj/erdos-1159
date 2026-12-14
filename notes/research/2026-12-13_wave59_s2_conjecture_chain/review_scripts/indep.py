# Independent check: GF(q) plane, torus subgroup orbits by explicit action, CP-SAT existence of invariant (1..C)-sets,
# and Lemma R / union identity on random sets.
import sys, itertools, random
from ortools.sat.python import cp_model

def make_field(p, r):
    if r == 1:
        q = p
        add = [[(a+b)%p for b in range(q)] for a in range(q)]
        mul = [[(a*b)%p for b in range(q)] for a in range(q)]
        return q, add, mul
    # find irreducible monic poly of degree r by brute force
    def polymulmod(a, b, f):
        res = [0]*(2*r)
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                res[i+j] = (res[i+j] + x*y) % p
        for d in range(2*r-1, r-1, -1):
            c = res[d]
            if c:
                for k in range(r+1):
                    res[d-r+k] = (res[d-r+k] - c*f[k]) % p
        return res[:r]
    q = p**r
    def tov(n): return [(n//p**i)%p for i in range(r)]
    def ton(v): return sum(x*p**i for i,x in enumerate(v))
    for tail in itertools.product(range(p), repeat=r):
        f = list(tail)+[1]
        if f[0]==0: continue
        # irreducible iff no roots in subfields... brute: check x^(q) = x and multiplicative order structure
        M = [[ton(polymulmod(tov(a), tov(b), f)) for b in range(q)] for a in range(q)]
        # field check: every nonzero has inverse
        ok = all(any(M[a][b]==1 for b in range(1,q)) for a in range(1,q))
        if ok:
            A = [[ton([(x+y)%p for x,y in zip(tov(a),tov(b))]) for b in range(q)] for a in range(q)]
            return q, A, M
    raise Exception

def setup(p, r):
    q, A, M = make_field(p, r)
    # primitive element
    for g in range(2, q) if q>2 else [1]:
        x, k = g, 1
        while x != 1: x = M[x][g]; k += 1
        if k == q-1: break
    pw = [1]
    for _ in range(q-2): pw.append(M[pw[-1]][g])
    pts = [(x,y,1) for x in range(q) for y in range(q)] + [(x,1,0) for x in range(q)] + [(1,0,0)]
    idx = {P:i for i,P in enumerate(pts)}
    def norm(v):
        x,y,z = v
        if z: inv = next(b for b in range(1,q) if M[z][b]==1); return (M[x][inv], M[y][inv], 1)
        if y: inv = next(b for b in range(1,q) if M[y][b]==1); return (M[x][inv], 1, 0)
        return (1,0,0)
    lines = []
    for L in pts:
        lines.append([i for i,P in enumerate(pts) if A[A[M[L[0]][P[0]]][M[L[1]][P[1]]]][M[L[2]][P[2]]]==0])
    return q, A, M, pw, pts, idx, norm, lines

def orbits(q, M, pw, pts, idx, norm, s, t, e):
    n = q-1
    gens = [(pw[(e*s)%n], pw[(e*t)%n])]
    par = list(range(len(pts)))
    def f(i):
        while par[i]!=i: par[i]=par[par[i]]; i=par[i]
        return i
    for (a,b) in gens:
        for i,P in enumerate(pts):
            Q = norm((M[a][P[0]], M[b][P[1]], P[2]))
            ri, rj = f(i), f(idx[Q])
            if ri!=rj: par[ri]=rj
    roots = sorted(set(f(i) for i in range(len(pts))))
    rid = {r:k for k,r in enumerate(roots)}
    return [rid[f(i)] for i in range(len(pts))], len(roots)

def invariant_set(data, s, t, e, C, tl=60):
    q, A, M, pw, pts, idx, norm, lines = data
    oid, no = orbits(q, M, pw, pts, idx, norm, s, t, e)
    m = cp_model.CpModel(); x = [m.NewBoolVar('') for _ in range(no)]
    seen=set()
    for L in lines:
        cnt = {}
        for i in L: cnt[oid[i]] = cnt.get(oid[i],0)+1
        key = tuple(sorted(cnt.items()))
        if key in seen: continue
        seen.add(key)
        ex = sum(c*x[o] for o,c in cnt.items())
        m.Add(ex>=1); m.Add(ex<=C)
    sv = cp_model.CpSolver(); sv.parameters.num_workers=1; sv.parameters.max_time_in_seconds=tl
    st = sv.Solve(m)
    size=None
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        sel = {o for o in range(no) if sv.Value(x[o])}
        size = sum(1 for i in range(len(pts)) if oid[i] in sel)
    return sv.StatusName(st), no, size

if __name__ == '__main__':
    p, r, C = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    data = setup(p, r)
    for spec in sys.argv[4:]:
        s,t,e = map(int, spec.split(','))
        if (data[0]-1) % e: continue
        print(f"q={p**r} C={C} (s,t,e)=({s},{t},{e})", invariant_set(data, s, t, e, C), flush=True)
