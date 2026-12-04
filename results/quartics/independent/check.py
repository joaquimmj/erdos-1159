# Self-checks (2) and (3): random quartics with a 4-secant -> normal form -> same line spectrum;
# C fast evaluator vs slow direct evaluation.  usage: python3 check.py q ntrials seed
import itertools, random, subprocess, sys
q, N, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); R = random.Random(seed)
MON = [(i, j, 4-i-j) for i in range(5) for j in range(5-i)]
def norm(v):
    for a in v:
        if a % q: inv = pow(a, -1, q); return tuple(b*inv % q for b in v)
PTS = sorted({norm(v) for v in itertools.product(range(q), repeat=3) if any(v)})
def ev(f, P): return sum(c*pow(P[0],i,q)*pow(P[1],j,q)*pow(P[2],k,q) for (i,j,k),c in f.items()) % q
def on(L, P): return sum(a*b for a, b in zip(L, P)) % q == 0
def spectrum(f):
    Z = [P for P in PTS if ev(f, P) == 0]
    cnt = [sum(on(L, P) for P in Z) for L in PTS]
    return [cnt.count(k) for k in range(q+2)], Z, cnt
def pmul(a, b):
    r = {}
    for m1, c1 in a.items():
        for m2, c2 in b.items():
            m = tuple(x+y for x, y in zip(m1, m2)); r[m] = (r.get(m, 0) + c1*c2) % q
    return r
def subst(f, M):  # g(X) = f(M X)
    lin = [{(1,0,0): M[r][0], (0,1,0): M[r][1], (0,0,1): M[r][2]} for r in range(3)]
    out = {}
    for (i,j,k), c in f.items():
        t = {(0,0,0): c}
        for r, e in ((0,i),(1,j),(2,k)):
            for _ in range(e): t = pmul(t, lin[r])
        for m, a in t.items(): out[m] = (out.get(m, 0) + a) % q
    return {m: c for m, c in out.items() if c}
def co(f, m): return f.get(m, 0) % q
def orbit(l):
    inv = lambda a: pow(a, -1, q)
    return {l, inv(l), (1-l) % q, inv((1-l) % q), l*inv((l-1) % q) % q, (l-1)*inv(l) % q}
def ceval(lam, u, v, c):
    out = subprocess.run(["./qv", "eval", str(q), str(lam), str(u), str(v)] + [str(x) for x in c], capture_output=True, text=True).stdout.split("\n")
    pts = sorted(norm(tuple(map(int, l.split()[1:]))) for l in out if l.startswith("P"))
    H = [int(x) for x in [l for l in out if l.startswith("H")][0].split()[1:]]
    return H, pts
def family(lam, u, v, c):  # the family member as a full ternary quartic (independent of C code)
    f = {(3,1,0): 1, (2,2,0): -(1+lam) % q, (1,3,0): lam % q, (2,1,1): u, (1,2,1): v,
         (2,0,2): c[0], (1,1,2): c[1], (0,2,2): c[2], (1,0,3): c[3], (0,1,3): c[4], (0,0,4): c[5]}
    return {m: x % q for m, x in f.items() if x % q}
ok = skipped = 0
for t in range(N):
    f = {m: R.randrange(q) for m in MON}
    H, Z, cnt = spectrum(f)
    secs = [L for L, n in zip(PTS, cnt) if n == 4]
    if not secs: skipped += 1; continue
    L = R.choice(secs); P4 = [P for P in Z if on(L, P)]
    R4 = next(P for P in PTS if not on(L, P))
    done = False
    for perm in itertools.permutations(P4):
        B, A, C, D = perm  # targets of (0:1:0),(1:0:0),(1:1:0),(lam:1:0)
        sol = [(al, be) for al in range(1, q) for be in range(1, q) if all((al*A[i]+be*B[i]-C[i]) % q == 0 for i in range(3))]
        (al, be), = sol
        (ga, de), = [(g, d) for g in range(q) for d in range(q) if (g, d) != (0, 0) and all((g*A[i]+d*B[i]-D[i]) % q == 0 for i in range(3))]
        lam = ga*be*pow(de*al, -1, q) % q
        if lam != min(orbit(lam)): continue
        T = [[al*A[i] % q, be*B[i] % q, R4[i]] for i in range(3)]
        g = subst(f, T)
        c0 = co(g, (3,1,0)); assert c0
        g = {m: x*pow(c0, -1, q) % q for m, x in g.items()}
        assert all(co(g, (i, 4-i, 0)) == {3:1, 2:-(1+lam) % q, 1:lam}.get(i, 0) for i in range(5)), "h part"
        b = -co(g, (3,0,1)) % q; a = -co(g, (0,3,1))*pow(lam, -1, q) % q
        g = subst(g, [[1,0,a],[0,1,b],[0,0,1]])
        assert co(g, (3,0,1)) == 0 and co(g, (0,3,1)) == 0
        u, v = co(g, (2,1,1)), co(g, (1,2,1)); s = pow(u, -1, q) if u else (pow(v, -1, q) if v else 1)
        g = subst(g, [[1,0,0],[0,1,0],[0,0,s]])
        u, v = co(g, (2,1,1)), co(g, (1,2,1)); assert (u, v) == (0, 0) or (u, v) == (0, 1) or u == 1
        c = [co(g, m) for m in [(2,0,2),(1,1,2),(0,2,2),(1,0,3),(0,1,3),(0,0,4)]]
        assert g == family(lam, u, v, c), "normalised form not in family"
        Hc, ptsc = ceval(lam, u, v, c)
        Hf, Zf, _ = spectrum(family(lam, u, v, c))
        assert H == Hc == Hf, (H, Hc, Hf)
        assert sorted(Zf) == ptsc and len(Zf) == len(Z)
        done = True; break
    assert done, "no ordering gave orbit representative"
    ok += 1
# (3) random family members: C evaluator vs slow evaluator
lams = sorted({min(orbit(l)) for l in range(2, q)})
for t in range(N):
    lam = R.choice(lams); uv = R.randrange(q+2); u, v = (0, 0) if uv == 0 else (0, 1) if uv == 1 else (1, uv-2)
    c = [R.randrange(q) for _ in range(6)]
    Hc, ptsc = ceval(lam, u, v, c); Hf, Zf, _ = spectrum(family(lam, u, v, c))
    assert Hc == Hf and sorted(Zf) == ptsc
print(f"q={q}: {ok} random quartics normalised OK (same spectrum, member of family), {skipped} without 4-secant skipped; {N} random members C==slow; lam reps {lams}")
