"""Independent checks of the quadratic-character theorem of the external notes
(research/alteration, bf806bc), file sts_sign.md.  Pure Python.

A. sign construction, identity (2), F == 0, B(L), second moment on known exact
   collinear Steiner triple systems (AG(2,3) at p=3, Hesse at p=7,13,19,31,43,
   the 19-point system at p=11).
B. cosets of subgroups of cubic curves, p = 19,23,31,43,47: which are exact?
C. the pencil identity F = G_t of section 7 on random odd cap-4 sets with a
   clean point.
"""
import sys, random
from itertools import combinations
from collections import Counter, defaultdict
from pathlib import Path

def chi(x, p):
    x %= p
    return 0 if x == 0 else (1 if pow(x, (p-1)//2, p) == 1 else -1)

def cross(u, v, p):
    return ((u[1]*v[2]-u[2]*v[1]) % p, (u[2]*v[0]-u[0]*v[2]) % p, (u[0]*v[1]-u[1]*v[0]) % p)

def dot(u, v, p):
    return (u[0]*v[0]+u[1]*v[1]+u[2]*v[2]) % p

def norm(v, p):
    for c in v:
        if c:
            i = pow(c, -1, p)
            return tuple(x*i % p for x in v)
    raise ValueError

def all_lines(p):
    return [(x, y, 1) for x in range(p) for y in range(p)] + [(x, 1, 0) for x in range(p)] + [(1, 0, 0)]

def line_hist(U, p):
    L = defaultdict(set)
    for i, j in combinations(range(len(U)), 2):
        L[norm(cross(U[i], U[j], p), p)].update((i, j))
    return L

def ratio(u, v, p):
    """kappa with u = kappa*v for proportional nonzero vectors."""
    k = next(i for i in range(3) if v[i])
    kap = u[k]*pow(v[k], -1, p) % p
    assert all((u[i]-kap*v[i]) % p == 0 for i in range(3))
    return kap

def signs_general(U, p):
    """For every x: (c_x, list of even secants through x).  The product over
    y != x of [x,y,T] equals c_x * square * prod of the normalised equations
    of the 2- and 4-secants through x.  No use is made of any lemma."""
    n = len(U)
    L = line_hist(U, p)
    out = []
    for x in range(n):
        c = 1
        ev = []
        for l, pts in L.items():
            if x not in pts:
                continue
            others = sorted(pts-{x})
            ks = [ratio(cross(U[x], U[y], p), l, p) for y in others]
            if len(others) == 2:      # 3-line: kappa1*kappa2*l^2
                c = c*ks[0]*ks[1] % p
            else:                      # 2-line: kappa*l ; 4-line: k1k2k3*l^3
                for k in ks:
                    c = c*k % p
                ev.append(l)
        out.append((c, ev))
    return out, L

def relation(vx, vy, vz, p):
    """a,b,c not all zero with a vx + b vy + c vz = 0 (collinear points)."""
    for k in range(3):
        for m in range(k+1, 3):
            det = (vx[k]*vy[m]-vx[m]*vy[k]) % p
            if det:
                # solve a vx + b vy = -vz in coordinates k,m  (c = 1)
                i = pow(det, -1, p)
                a = (-vz[k]*vy[m]+vz[m]*vy[k])*i % p
                b = (-vx[k]*vz[m]+vx[m]*vz[k])*i % p
                assert all((a*vx[t]+b*vy[t]+vz[t]) % p == 0 for t in range(3))
                return a, b, 1
    raise ValueError

def audit_exact(U, p, name):
    n = len(U)
    d = (p-1)//2
    sg, L = signs_general(U, p)
    sizes = Counter(len(v) for v in L.values())
    assert set(sizes) <= {3}, (name, sizes)       # exact: no 2-lines, cap 3
    assert all(not ev for _, ev in sg)
    sig = [chi(c, p) for c, _ in sg]
    ok2 = 0
    bad2 = 0
    for l, pts in L.items():
        x, y, z = sorted(pts)
        a, b, c = relation(U[x], U[y], U[z], p)
        if sig[x]*chi(a, p) == sig[y]*chi(b, p) == sig[z]*chi(c, p):
            ok2 += 1
        else:
            bad2 += 1
    # F as a polynomial: coefficients sum_x sigma_x v^alpha, |alpha| = d
    Fzero = all(sum(s*pow(v[0], a, p)*pow(v[1], b, p)*pow(v[2], d-a-b, p) for s, v in zip(sig, U)) % p == 0
                for a in range(d+1) for b in range(d-a+1))
    stats = Counter()
    energy = 0
    for Ln in all_lines(p):
        vals = [chi(dot(Ln, v, p), p) for v in U]
        B = sum(s*c for s, c in zip(sig, vals))
        energy += B*B
        stats[(vals.count(0), abs(B))] += 1
    t0 = sum(v for (k, _), v in stats.items() if k == 0)
    lhs = n*n-(3*p+7)*n+3*(p*p+p+1)
    print(f"{name}: p={p} (p mod 4 = {p%4}) n={n} d={d} n>d:{n>d}  identity(2) ok/bad={ok2}/{bad2}  "
          f"F==0:{Fzero}  sum B^2==n p^2:{energy==n*p*p}  t0={t0} (t0<=n:{t0<=n})  (1) lhs={lhs}  (zeros,|B|):{dict(sorted(stats.items()))}")
    return ok2, bad2, Fzero

def hesse(p):
    """Flexes of x^3+y^3+z^3: nine points when p = 1 mod 3."""
    w = next(i for i in range(2, p) if pow(i, 3, p) == 1)
    eps = [(-pow(w, k, p)) % p for k in range(3)]     # cube roots of -1
    return [(0, 1, e) for e in eps] + [(e, 0, 1) for e in eps] + [(1, e, 0) for e in eps]

# ---------------------------------------------------------------- B. cubics
def curve_points(a, b, p):
    sq = defaultdict(list)
    for y in range(p):
        sq[y*y % p].append(y)
    pts = [None]
    for x in range(p):
        for y in sq.get((x*x*x+a*x+b) % p, []):
            pts.append((x, y))
    return pts

def ec_add(P, Q, a, p):
    if P is None: return Q
    if Q is None: return P
    if P[0] == Q[0]:
        if (P[1]+Q[1]) % p == 0: return None
        lam = (3*P[0]*P[0]+a)*pow(2*P[1], -1, p) % p
    else:
        lam = (Q[1]-P[1])*pow(Q[0]-P[0], -1, p) % p
    x = (lam*lam-P[0]-Q[0]) % p
    return (x, (lam*(P[0]-x)-P[1]) % p)

def canonical(a, b, p):
    best = (a, b)
    for u in range(1, p):
        u2 = u*u % p; u4 = u2*u2 % p; u6 = u4*u2 % p
        best = min(best, (a*u4 % p, b*u6 % p))
    return best

def cubic_cosets(p):
    """All cosets K = c+H, 3c in H, of all subgroups H of all smooth Weierstrass
    cubics over F_p up to isomorphism.  For each: geometric line histogram."""
    res = Counter()          # (|K|, number of 2-secants) -> count
    largest_exact = 0
    best_near = {}           # size -> min number of 2-secants among sizes > (p-1)/2
    ncurves = 0
    for a in range(p):
        for b in range(p):
            if (4*a**3+27*b*b) % p == 0 or canonical(a, b, p) != (a, b):
                continue
            ncurves += 1
            pts = curve_points(a, b, p)
            idx = {P: i for i, P in enumerate(pts)}
            N = len(pts)
            add = [[idx[ec_add(P, Q, a, p)] for Q in pts] for P in pts]
            def gen(S):
                S = set(S) | {0}
                frontier = list(S)
                while frontier:
                    g = frontier.pop()
                    for h in list(S):
                        s = add[g][h]
                        if s not in S:
                            S.add(s); frontier.append(s)
                return frozenset(S)
            cyc = {gen([g]) for g in range(N)}
            subs = set(cyc)
            for A, B in combinations(sorted(cyc, key=sorted), 2):
                subs.add(gen(A | B))
            proj = [(0, 1, 0) if P is None else (P[0], P[1], 1) for P in pts]
            for H in subs:
                seen = set()
                for c in range(N):
                    if add[add[c][c]][c] not in H:
                        continue
                    K = frozenset(add[c][h] for h in H)
                    if K in seen:
                        continue
                    seen.add(K)
                    U = [proj[i] for i in sorted(K)]
                    if len(U) < 2:
                        continue
                    L = line_hist(U, p)
                    sz = Counter(len(v) for v in L.values())
                    assert max(sz) <= 3
                    two = sz.get(2, 0)
                    # theory: 2-secants = tangents at the points P of K with 3P != 0
                    flex = sum(1 for i in K if add[add[i][i]][i] == 0)
                    assert two == len(K)-flex, (a, b, len(K), two, flex)
                    res[(len(K), two)] += 1
                    if two == 0:
                        largest_exact = max(largest_exact, len(K))
                    if len(K) > (p-1)//2:
                        best_near[len(K)] = min(best_near.get(len(K), 10**9), two)
    return ncurves, largest_exact, best_near, res

# ------------------------------------------------- C. section 7 pencil identity
def random_clean_set(p, k, rng):
    """t plus pairs on lines through t, cap 4 enforced; t is clean by construction."""
    pts = [(x, y, 1) for x in range(p) for y in range(p)] + [(x, 1, 0) for x in range(p)] + [(1, 0, 0)]
    t = rng.choice(pts)
    U = [t]
    lines_t = [l for l in all_lines(p) if dot(l, t, p) == 0]
    rng.shuffle(lines_t)
    load = Counter()
    for l in lines_t:
        if len(U) >= 2*k+1:
            break
        cand = [q for q in pts if dot(l, q, p) == 0 and q != t]
        rng.shuffle(cand)
        y, z = cand[:2]
        added = Counter()
        ok = True
        for q in (y, z):
            for u in U:
                if u == t:
                    continue
                added[norm(cross(q, u, p), p)] += 1
        for m, c in added.items():
            base = sum(1 for u in U if dot(m, u, p) == 0)
            extra = sum(1 for q in (y, z) if dot(m, q, p) == 0)
            if base+extra > 4:
                ok = False
                break
        if ok:
            U += [y, z]
    return U

def pencil_identity(U, p):
    """For every clean t and every line L through t: the integer
    sum_{x in W, x != t} sigma_x chi(L(x)) + sum_{x in H} eta_x(t) chi(L(x)) is 0."""
    sg, L = signs_general(U, p)
    n = len(U)
    assert max(len(v) for v in L.values()) <= 4 and n % 2 == 1
    Hset = {x for x in range(n) if sg[x][1]}
    tested = bad = 0
    for t in range(n):
        if t in Hset:
            continue
        sign = []
        for x in range(n):
            c, ev = sg[x]
            val = c
            for l in ev:
                val = val*dot(l, U[t], p) % p
            sign.append(chi(val, p))
        assert all(sign[x] != 0 for x in range(n))
        for Ln in all_lines(p):
            if dot(Ln, U[t], p):
                continue
            B = sum(sign[x]*chi(dot(Ln, U[x], p), p) for x in range(n) if x != t)
            tested += 1
            bad += (B != 0)
    return len(Hset), n-len(Hset), tested, bad

if __name__ == "__main__":
    here = Path(__file__).resolve()
    print("== A. exact systems ==")
    audit_exact([(x, y, 1) for x in range(3) for y in range(3)], 3, "AG(2,3)")
    for p in (7, 13, 19, 31, 37, 43):
        audit_exact(hesse(p), p, "Hesse")
    f = next(here.parents[2].glob('*wave4_fp*/W4*/ksttg_p11_19.txt'))
    U = [tuple(map(int, l.split())) for l in f.read_text().splitlines()[1:] if l.strip()]
    audit_exact(U, 11, "STS(19)")
    rng = random.Random(64)
    audit_exact([tuple(k*c % 11 for c in v) for v in U for k in [rng.randrange(1, 11)]], 11, "STS(19), random lifts")
    print("== B. cosets of subgroups of smooth cubics ==")
    for p in (19, 23, 31, 43, 47):
        nc, big, near, res = cubic_cosets(p)
        sizes = sorted(near)
        print(f"p={p}: {nc} isomorphism classes; largest exact coset = {big} points; "
              f"cosets with more than (p-1)/2={(p-1)//2} points: sizes {sizes[0]}..{sizes[-1]}, "
              f"min number of 2-secants over them = {min(near.values())}, "
              f"min of (2-secants)/(size) = {min(near[s]/s for s in near):.3f}; "
              f"exact sizes seen: {sorted({k for (k, two) in res if two == 0})}")
    print("== C. section 7 pencil identity on random odd cap-4 sets ==")
    tot = Counter()
    for p in (7, 11, 19, 23, 31, 43):
        for trial in range(40):
            U = random_clean_set(p, max(2, p//3), rng)
            h, w, tested, bad = pencil_identity(U, p)
            tot[p, 'sets'] += 1; tot[p, 'pencil lines'] += tested; tot[p, 'bad'] += bad; tot[p, 'h'] += h; tot[p, 'n'] += len(U)
        print(f"p={p} (mod 4: {p%4}): sets={tot[p,'sets']} mean n={tot[p,'n']/40:.1f} mean h={tot[p,'h']/40:.1f} pencil lines tested={tot[p,'pencil lines']} failures={tot[p,'bad']}")
    for p in (13, 17, 29):
        b = t = 0
        for trial in range(40):
            U = random_clean_set(p, max(2, p//3), rng)
            h, w, tested, bad = pencil_identity(U, p)
            b += bad; t += tested
        print(f"control p={p} (mod 4: {p%4}): pencil lines tested={t} failures={b}  (identity is not expected to hold)")
