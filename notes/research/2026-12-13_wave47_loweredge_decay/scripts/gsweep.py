#!/usr/bin/env python3
"""Group-invariant SAT search for blocking sets of PG(2,p) with cap <= K (p prime).

Everything is done with 3x3 matrices over F_p acting on homogeneous coordinates:
  points v -> M v, lines (dual vectors) L -> M^{-T} L, incidence L.v = 0.
A set invariant under G is a union of G-orbits on points; its load on a line depends only on the line's G-orbit.
SAT: one variable per point orbit; per line-orbit rep: >=1 and (weighted) <=K.

Groups (spec strings):
  singer:d:m   subgroup of order d of a Singer cycle (d | p^2+p+1), m=1 adds the Frobenius (order 3)
  torus:m      diagonal {diag(a,b,1): a,b in mu_m} (m | p-1) extended by S3 permutations (monomial, order 6m^2)
  toruscyc:m   same but extended only by the 3-cycle (order 3m^2)
  hesse, hesse_sub, klein, icosa, octa, tetra   exceptional groups (need p conditions)
  ns:m         nonsplit torus: cyclic group of order m | p^2-1 acting as GF(p^2)* on (x,y), fixing (0,0,1)
               ... extended by Frobenius of GF(p^2) (order 2) if spec 'nsf:m'
usage: gsweep.py p K spec timeout_s [outfile]
prints one line 'RESULT p K spec verdict ...'; on SAT writes homogeneous coordinates (one point per line) to outfile.
"""
import sys, time, threading
import numpy as np, os
_here = os.path.dirname(os.path.abspath(__file__))

def atmost_seq(lits, k, top):
    """Sinz sequential counter for sum(lits) <= k (repeated literals allowed). Returns (clauses, newtop)."""
    n = len(lits); cl = []
    if k == 0: return [[-x] for x in lits], top
    s = [[0] * (k + 1) for _ in range(n)]
    for i in range(n - 1):
        for j in range(1, k + 1): top += 1; s[i][j] = top
    x = lits
    cl.append([-x[0], s[0][1]])
    for j in range(2, k + 1): cl.append([-s[0][j]])
    for i in range(1, n - 1):
        cl.append([-x[i], s[i][1]]); cl.append([-s[i - 1][1], s[i][1]])
        for j in range(2, k + 1):
            cl.append([-x[i], -s[i - 1][j - 1], s[i][j]]); cl.append([-s[i - 1][j], s[i][j]])
        cl.append([-x[i], -s[i - 1][k]])
    cl.append([-x[n - 1], -s[n - 2][k]])
    return cl, top

def inv_mod_mat(M, p):
    M = [[int(x) % p for x in r] for r in M]
    A = [r[:] + [int(i == j) for j in range(3)] for i, r in enumerate(M)]
    for c in range(3):
        piv = next(r for r in range(c, 3) if A[r][c] % p)
        A[c], A[piv] = A[piv], A[c]
        iv = pow(A[c][c], p - 2, p)
        A[c] = [x * iv % p for x in A[c]]
        for r in range(3):
            if r != c and A[r][c]:
                f = A[r][c]; A[r] = [(x - f * y) % p for x, y in zip(A[r], A[c])]
    return np.array([r[3:] for r in A], dtype=np.int64)

def all_points(p):
    P = []
    for x in range(p):
        for y in range(p): P.append((x, y, 1))
    for x in range(p): P.append((x, 1, 0))
    P.append((1, 0, 0))
    return np.array(P, dtype=np.int64)

def index_of(V, p):
    """V: (n,3) array of nonzero vectors -> indices in all_points order."""
    V = V % p
    n = V.shape[0]; out = np.empty(n, dtype=np.int64)
    z = V[:, 2] != 0
    if z.any():
        iz = np.array([pow(int(t), p - 2, p) for t in range(p)], dtype=np.int64)[V[z, 2]]
        x = V[z, 0] * iz % p; y = V[z, 1] * iz % p
        out[z] = x * p + y
    nz = ~z
    yv = nz & (V[:, 1] != 0)
    if yv.any():
        iy = np.array([pow(int(t), p - 2, p) if t else 0 for t in range(p)], dtype=np.int64)[V[yv, 1]]
        out[yv] = p * p + V[yv, 0] * iy % p
    out[nz & (V[:, 1] == 0)] = p * p + p
    return out

# ---------------- groups ----------------
def prim_root(p):
    fac = [q for q in range(2, p) if (p - 1) % q == 0 and all(q % r for r in range(2, int(q ** .5) + 1))]
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in fac): return g

def singer_matrix(p):
    """companion matrix of a primitive cubic: order of its image in PGL is N."""
    N = p * p + p + 1
    fac = [q for q in range(2, N + 1) if N % q == 0 and all(q % r for r in range(2, int(q ** .5) + 1))]
    def matpow(M, e):
        R = np.eye(3, dtype=np.int64); B = M.copy()
        while e:
            if e & 1: R = R @ B % p
            B = B @ B % p; e >>= 1
        return R
    def scalar(M): return M[0, 1] == M[0, 2] == M[1, 0] == M[1, 2] == M[2, 0] == M[2, 1] == 0 and M[0, 0] == M[1, 1] == M[2, 2]
    for a in range(1, p):
        for b in range(p):
            for c in range(p):
                # x^3 = a + b x + c x^2
                M = np.array([[0, 0, a], [1, 0, b], [0, 1, c]], dtype=np.int64)
                if not scalar(matpow(M, N)): continue
                if any(scalar(matpow(M, N // q)) for q in fac): continue
                return M, (a, b, c), matpow

def frobenius_matrix(p, abc):
    """matrix of x -> x^p on GF(p^3)=F_p[x]/(x^3-c x^2-b x-a) in basis 1,x,x^2."""
    a, b, c = abc
    def mul(u, v):
        r = [0] * 5
        for i in range(3):
            for j in range(3): r[i + j] = (r[i + j] + u[i] * v[j]) % p
        for k in (4, 3):
            t = r[k]; r[k] = 0
            r[k - 3] = (r[k - 3] + t * a) % p; r[k - 2] = (r[k - 2] + t * b) % p; r[k - 1] = (r[k - 1] + t * c) % p
        return r[:3]
    def pw(u, e):
        r = [1, 0, 0]
        while e:
            if e & 1: r = mul(r, u)
            u = mul(u, u); e >>= 1
        return r
    xp = pw([0, 1, 0], p); x2p = mul(xp, xp)
    return np.array([[1, xp[0], x2p[0]], [0, xp[1], x2p[1]], [0, xp[2], x2p[2]]], dtype=np.int64)

def gens_for(spec, p):
    t = spec.split(':')
    name = t[0]
    if name == 'singer':
        d, m = int(t[1]), int(t[2]); N = p * p + p + 1; assert N % d == 0
        M, abc, matpow = singer_matrix(p)
        g = [matpow(M, N // d)]
        if m: g.append(frobenius_matrix(p, abc))
        return g
    if name in ('torus', 'toruscyc'):
        m = int(t[1]); assert (p - 1) % m == 0
        z = pow(prim_root(p), (p - 1) // m, p)
        g = [np.diag([z, 1, 1]), np.diag([1, z, 1]), np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0]])]
        if name == 'torus': g.append(np.array([[0, 1, 0], [1, 0, 0], [0, 0, 1]]))
        return [np.array(x, dtype=np.int64) % p for x in g]
    if name in ('ns', 'nsf'):
        # GF(p^2) = F_p[w]/(w^2 - s w - r) primitive; multiplication by w^((p^2-1)/m)
        m = int(t[1]); Q = p * p - 1; assert Q % m == 0
        fac = [q for q in range(2, Q + 1) if Q % q == 0 and all(q % r for r in range(2, int(q ** .5) + 1))]
        def mat2pow(A, e):
            R = np.eye(2, dtype=np.int64); B = A.copy()
            while e:
                if e & 1: R = R @ B % p
                B = B @ B % p; e >>= 1
            return R
        for s in range(p):
            for r in range(1, p):
                A = np.array([[0, r], [1, s]], dtype=np.int64)
                I = np.eye(2, dtype=np.int64)
                if (mat2pow(A, Q) == I).all() and all(not (mat2pow(A, Q // q) == I).all() for q in fac):
                    B = mat2pow(A, Q // m)
                    G = np.eye(3, dtype=np.int64); G[:2, :2] = B
                    g = [G]
                    if name == 'nsf':
                        # Frobenius u -> u^p of GF(p^2) in basis 1,w: w^p = s - w (conjugate root)
                        F = np.eye(3, dtype=np.int64); F[:2, :2] = np.array([[1, s], [0, p - 1]]) % p
                        g.append(F)
                    return g
    if name in ('cs', 'csd', 'cn', 'cnd', 'cb', 'cu'):
        # subgroups of PGL(2,p) acting on PG(2,p) via Sym^2 (stabiliser of the conic Y^2 = XZ)
        def sym2(A):
            a, b, c, d = int(A[0][0]), int(A[0][1]), int(A[1][0]), int(A[1][1])
            return np.array([[a*a, 2*a*b, b*b], [a*c, a*d+b*c, b*d], [c*c, 2*c*d, d*d]], dtype=np.int64) % p
        m = int(t[1]) if len(t) > 1 else 1
        g = []
        if name in ('cs', 'csd', 'cb'):
            assert (p - 1) % m == 0
            z = pow(prim_root(p), (p - 1) // m, p); g.append(sym2([[z, 0], [0, 1]]))
            if name == 'csd': g.append(sym2([[0, 1], [1, 0]]))
            if name == 'cb': g.append(sym2([[1, 1], [0, 1]]))
        elif name == 'cu':
            g.append(sym2([[1, 1], [0, 1]]))
        else:
            assert (p + 1) % m == 0
            Q = p * p - 1
            fac = [q for q in range(2, Q + 1) if Q % q == 0 and all(q % r for r in range(2, int(q ** .5) + 1))]
            def m2p(A, e):
                R = np.eye(2, dtype=np.int64); B = np.array(A, dtype=np.int64)
                while e:
                    if e & 1: R = R @ B % p
                    B = B @ B % p; e >>= 1
                return R
            I = np.eye(2, dtype=np.int64); done = False
            for s_ in range(p):
                for r_ in range(1, p):
                    A = [[0, r_], [1, s_]]
                    if (m2p(A, Q) == I).all() and all(not (m2p(A, Q // q) == I).all() for q in fac):
                        B = m2p(A, (p - 1) * ((p + 1) // m)); g.append(sym2(B))
                        if name == 'cnd': g.append(sym2([[1, s_], [0, p - 1]]))
                        done = True; break
                if done: break
        return g
    sys.path.insert(0, _here)
    import groups3 as GR
    G = getattr(GR, name)(p)
    return [np.array(x, dtype=np.int64) % p for x in G[:]]  # whole group as generators (small)

def orbits(gens, p, P):
    N = len(P); par = np.arange(N)
    def find(x):
        r = x
        while par[r] != r: r = par[r]
        while par[x] != r: par[x], x = r, par[x]
        return r
    for g in gens:
        img = index_of(P @ g.T % p, p)
        for x in range(N):
            a, b = find(x), find(int(img[x]))
            if a != b: par[a] = b
    roots = np.array([find(x) for x in range(N)])
    u, lab = np.unique(roots, return_inverse=True)
    return lab, len(u)

def run(p, K, spec, timeout, outfile=None):
    t0 = time.time()
    P = all_points(p); N = len(P)
    gens = gens_for(spec, p)
    plab, nP = orbits(gens, p, P)
    lgens = [inv_mod_mat(g, p).T % p for g in gens]
    llab, nL = orbits(lgens, p, P)       # lines are dual vectors, same index set
    reps = [int(np.argmax(llab == i)) for i in range(nL)]
    sizes = np.bincount(plab, minlength=nP)
    clauses = []; top = nP; forced = set(); rows = []
    for li in reps:
        on = np.nonzero((P @ P[li]) % p == 0)[0]
        cnt = np.bincount(plab[on], minlength=nP)
        nzr = np.nonzero(cnt)[0]
        rows.append((nzr, cnt[nzr]))
        for o in nzr[cnt[nzr] > K]: forced.add(int(o))
    for o in forced: clauses.append([-(o + 1)])
    for nzr, c in rows:
        ok = [(int(o), int(w)) for o, w in zip(nzr, c) if int(o) not in forced]
        if not ok: return f"RESULT p={p} K={K} spec={spec} UNSAT(trivial: a line has no allowed orbit) nP={nP}"
        clauses.append([o + 1 for o, _ in ok])
        wl = [o + 1 for o, w in ok for _ in range(w)]
        if len(wl) > K:
            c2, top = atmost_seq(wl, K, top); clauses += c2
    import subprocess, tempfile, os as _os
    kissat = _os.environ.get('KISSAT', _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'kissat/build/kissat'))
    fd, cnf = tempfile.mkstemp(suffix='.cnf'); _os.close(fd)
    with open(cnf, 'w') as f:
        f.write(f"p cnf {top} {len(clauses)}\n")
        f.write(''.join(' '.join(map(str, c)) + ' 0\n' for c in clauses))
    pr = subprocess.run([kissat, '-q', f'--time={int(timeout)}', f'--seed={int(_os.environ.get("SEED","0"))}', cnf], capture_output=True, text=True)
    _os.unlink(cnf)
    r = None; mod = []
    for ln in pr.stdout.splitlines():
        if ln.startswith('s SATISFIABLE'): r = True
        elif ln.startswith('s UNSATISFIABLE'): r = False
        elif ln.startswith('v '): mod += [int(x) for x in ln[2:].split()]
    mod = [0] + sorted(mod, key=abs)  # mod[i] = +-i
    info = f"nP={nP} nL={nL} orbit_sizes={dict(zip(*np.unique(sizes, return_counts=True)))}".replace('np.int64(', '').replace(')', '')
    if r is True:
        val = {abs(x): x > 0 for x in mod[1:]}; sel = [o for o in range(nP) if val.get(o + 1, False)]
        S = np.nonzero(np.isin(plab, sel))[0]
        # self-check: loads on all lines (brute force)
        loads = ((P @ P[S].T) % p == 0).sum(1)
        assert loads.min() >= 1 and loads.max() <= K
        if outfile:
            with open(outfile, 'w') as f:
                f.write(f"# PG(2,{p}) blocking set, cap {K}, |S|={len(S)}, invariant under {spec}\n")
                for v in P[S]: f.write(f"{v[0]} {v[1]} {v[2]}\n")
        hist = dict(zip(*np.unique(loads, return_counts=True)))
        return f"RESULT p={p} K={K} spec={spec} SAT size={len(S)} hist={hist} {info} t={time.time()-t0:.0f}".replace('np.int64(', '').replace(')', '')
    v = 'UNSAT' if r is False else 'TIMEOUT'
    return f"RESULT p={p} K={K} spec={spec} {v} {info} t={time.time()-t0:.0f}"

if __name__ == '__main__':
    p, K = int(sys.argv[1]), int(sys.argv[2]); spec = sys.argv[3]; T = float(sys.argv[4])
    out = sys.argv[5] if len(sys.argv) > 5 else None
    print(run(p, K, spec, T, out), flush=True)
