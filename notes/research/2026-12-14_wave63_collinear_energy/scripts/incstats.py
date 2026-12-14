"""Track collinear_energy (wave 63): incidence statistics vs grid closure.

For a point set U in PG(2,p) with a triple system (blocks = lines meeting U in exactly 3
points) we compute
  * n, |L3|, D (pairs of U on no block), I = 3|L3|
  * CS ratio  I / (n sqrt(|L3|) + |L3|)          (Cauchy-Schwarz, field-agnostic)
  * SdZ ratio I / (n |L3|)^{11/15} and the range exponent  log(n^-2 |L3|^13)/log(p^15)
    (Stevens-de Zeeuw is only proved when this is <= 1 up to constants)
  * Vinh: |I - n|L3|(p+1)/N| / sqrt(p n |L3|)   (expander mixing, any plane)
  * dual density |L3|/N and the richest non-U pencil (lines of L3 through a point off U)
  * concurrence: ordered pairs of distinct blocks meeting in U, / n^3
  * closure: 2-row partial grids tot, closed G, kappa = G/tot, n*kappa
Exact integer arithmetic; numpy only.
"""
import sys, itertools, math
import numpy as np


def plane_points(p):
    pts = [(a, b, 1) for a in range(p) for b in range(p)]
    pts += [(a, 1, 0) for a in range(p)] + [(1, 0, 0)]
    return pts


def canon(v, p):
    x, y, z = [t % p for t in v]
    if z:
        i = pow(z, p - 2, p); return (x * i % p, y * i % p, 1)
    if y:
        i = pow(y, p - 2, p); return (x * i % p, 1, 0)
    return (1, 0, 0)


def cross(u, v, p):
    return ((u[1]*v[2]-u[2]*v[1]) % p, (u[2]*v[0]-u[0]*v[2]) % p, (u[0]*v[1]-u[1]*v[0]) % p)


def triple_system(U, p):
    """Blocks = lines with exactly 3 points of U.  Returns (lines dict line->list idx, op matrix)."""
    n = len(U)
    lines = {}
    for i in range(n):
        for j in range(i+1, n):
            L = canon(cross(U[i], U[j], p), p)
            lines.setdefault(L, set()).update((i, j))
    op = -np.ones((n, n), dtype=np.int64)
    L3 = [sorted(s) for s in lines.values() if len(s) == 3]
    for a, b, c in L3:
        op[a, b] = op[b, a] = c; op[a, c] = op[c, a] = b; op[b, c] = op[c, b] = a
    maxload = max(len(s) for s in lines.values())
    return L3, op, maxload


def closure(op):
    n = op.shape[0]
    tot = 0; G = 0
    for x in range(n):
        a = op[x]                      # a[y]
        for z in range(n):
            c = op[x, z]
            if c < 0 or z == x:
                continue
            b = op[z]                  # b[w]
            Y = np.arange(n)[:, None]; W = np.arange(n)[None, :]
            A = a[:, None] + 0*W; B = b[None, :] + 0*Y
            D = op                     # d[y,w] = op[y,w]
            ok = (A >= 0) & (B >= 0) & (D >= 0)
            # distinctness of x,y,z,w,a,b,c,d
            ents = [np.full((n, n), x), Y + 0*W, np.full((n, n), z), W + 0*Y, A, B, np.full((n, n), c), D]
            for i in range(8):
                for j in range(i+1, 8):
                    ok &= ents[i] != ents[j]
            e1 = np.where(ok, op[np.clip(A, 0, None), np.clip(B, 0, None)], -1)
            e2 = np.where(ok, op[c, np.clip(D, 0, None)], -1)
            ok &= (e1 >= 0) & (e2 >= 0)
            tot += int(ok.sum())
            cl = ok & (e1 == e2)
            for e in ents:
                cl &= e1 != e
            G += int(cl.sum())
    return tot, G


def stats(U, p, label, do_closure=True):
    n = len(U); N = p*p + p + 1
    L3, op, maxload = triple_system(U, p)
    m3 = len(L3); I = 3*m3
    D = n*(n-1)//2 - 3*m3
    cs = I / (n*math.sqrt(m3) + m3) if m3 else 0
    sdz = I / (n*m3)**(11/15) if m3 else 0
    rng = (13*math.log(m3) - 2*math.log(n)) / (15*math.log(p)) if m3 else 0
    vinh = abs(I - n*m3*(p+1)/N) / math.sqrt(p*n*m3) if m3 else 0
    # concurrence in U: ordered pairs of distinct blocks through a common point of U
    deg = np.zeros(n, dtype=np.int64)
    for t in L3:
        for i in t: deg[i] += 1
    conc = int((deg*(deg-1)).sum())
    # richest pencil off U: count blocks through each plane point not in U
    Uset = set(U); pts = plane_points(p)
    off = [q for q in pts if q not in Uset]
    Lvec = np.array([canon(cross(U[a], U[b], p), p) for a, b, c in L3], dtype=np.int64)
    if m3:
        Q = np.array(off, dtype=np.int64)
        cnt = ((Q @ Lvec.T) % p == 0).sum(axis=1)
        offmax, offmean = int(cnt.max()), float(cnt.mean())
    else:
        offmax, offmean = 0, 0.0
    row = dict(label=label, p=p, n=n, cap=maxload, L3=m3, D=D, D_over_n=round(D/n, 2),
               CS=round(cs, 3), SdZ=round(sdz, 3), SdZ_range_exp=round(rng, 3), Vinh=round(vinh, 3),
               dual_density=round(m3/N, 4), offpencil_max=offmax, offpencil_mean=round(offmean, 2),
               Upencil_mean=round(float(deg.mean()), 2), conc_over_n3=round(conc/n**3, 4))
    if do_closure:
        tot, G = closure(op)
        kap = G/tot if tot else 0
        row.update(tot=tot, G=G, n_kappa=round(n*kap, 3), G_over_n4=round(G/n**4, 4))
    return row


def elliptic(p, a, b):
    U = [(x, y, 1) for x in range(p) for y in range(p) if (y*y - x**3 - a*x - b) % p == 0]
    U.append((0, 1, 0))
    return U


def load(fn):
    U = []
    for line in open(fn):
        s = line.split()
        if not s or line.startswith('#') or not all(t.lstrip('-').isdigit() for t in s) or len(s) != 3:
            continue
        U.append(tuple(int(t) for t in s))
    return U
