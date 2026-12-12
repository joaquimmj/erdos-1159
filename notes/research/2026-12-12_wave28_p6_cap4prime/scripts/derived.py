"""Derived dual objects of (1..4)-sets and the prime-plane bounds applied to them.
For each set S: line types, mod-3 case, the defect set D (load 2 or 3) and U (load >= 2) as point sets of the
dual plane, their fold numbers, and the Blokhuis / Ball bounds.  Usage: python3 derived.py q [q ...]"""
import sys, math
from plane import pg2, field

def norm(v, q):
    A, M = field(q)
    inv = {a: b for a in range(1, q) for b in range(1, q) if M[a][b] == 1}
    x, y, z = v
    c = z if z else (y if y else x)
    i = inv[c]
    return (M[x][i], M[y][i], M[z][i])

def load_sets(q):
    pts, lines, ptlines = pg2(q)
    idx = {p: i for i, p in enumerate(pts)}
    out = []
    try:
        for ln in open(f'../sets/q{q}.txt'):
            w = ln.split()
            if w and w[0] in 'SM':
                out.append((w[0], [int(t) for t in w[2:]]))
    except FileNotFoundError:
        pass
    for fn, tag in [(f'../../../../results/q{q}_cap4.txt', 'R')]:
        try:
            S = []
            for ln in open(fn):
                if ln.startswith('#') or not ln.strip(): continue
                S.append(idx[norm(tuple(int(t) for t in ln.split()[:3]), q)])
            out.append((tag, sorted(S)))
        except FileNotFoundError:
            pass
    try:
        for ln in open(f'../../2026-12-10_wave14_segre_tangents/W14-tangents/q{q}c4.txt'):
            w = ln.split()
            if w and w[0].isdigit() and len(w) == int(w[0])+1:
                S = sorted(int(t) for t in w[1:])
                x = [sum(1 for i in L if i in set(S)) for L in lines]
                if min(x) >= 1 and max(x) <= 4: out.append(('W', S))
    except FileNotFoundError:
        pass
    if q == 9:   # Hermitian unital x^4 + y^4 + z^4 = 0 over GF(9)
        A, M = field(9)
        def pw(a, k):
            r = 1
            for _ in range(k): r = M[r][a]
            return r
        U = [i for i, (x, y, z) in enumerate(pts) if A[A[pw(x, 4)][pw(y, 4)]][pw(z, 4)] == 0]
        out.append(('H', U))
    return out

def analyse(q, S):
    pts, lines, ptlines = pg2(q)
    N = len(pts); Sset = set(S); s = len(S)
    x = [sum(1 for i in L if i in Sset) for L in lines]
    assert min(x) >= 1 and max(x) <= 4, (min(x), max(x))
    t = [x.count(k) for k in range(5)]
    D = [j for j in range(N) if x[j] in (2, 3)]
    U = [j for j in range(N) if x[j] >= 2]
    Dset, Uset = set(D), set(U)
    dD = [sum(1 for j in ptlines[i] if j in Dset) for i in range(N)]
    dU = [sum(1 for j in ptlines[i] if j in Uset) for i in range(N)]
    tan = [sum(1 for j in ptlines[i] if x[j] == 1) for i in range(N)]
    out_pts = [i for i in range(N) if i not in Sset]
    r = dict(q=q, s=s, a=s-2*q, t=t[1:], f=t[2]+t[3],
             case='A' if s % 3 == (1-q) % 3 else ('B' if s % 3 == 1 % 3 else 'C'),
             minimal=all(tan[i] >= 1 for i in S),
             D_blocking=min(dD) >= 1,
             D_uncov_in_S=sum(1 for i in S if dD[i] == 0), D_uncov_out=sum(1 for i in out_pts if dD[i] == 0),
             D_has_line=max(dD) == q+1,
             tU_formula=-(-(s-q-1)//3), tU_out=min(dU[i] for i in out_pts), tU_S=min(dU[i] for i in S),
             U=len(U), U_has_line=min(tan) == 0)
    tt = r['tU_formula']
    r['ball_U'] = (tt+0.5)*(q+1)
    r['U_excess'] = len(U) - tt*(q+1)
    r['ball_ok'] = (len(U) >= r['ball_U']) or r['U_has_line']
    r['blokhuis_D_ok'] = (not r['D_blocking']) or r['D_has_line'] or 2*r['f'] >= 3*(q+1)
    return r

if __name__ == '__main__':
    for q in map(int, sys.argv[1:]):
        seen = set()
        print(f"== q = {q}")
        print("tag s a case (t1,t2,t3,t4) f min | Dblk unc(S,out) Dline | t_form t_out t_S |U| ball(t) excess Uline | ball_ok blokD_ok")
        for tag, S in load_sets(q):
            key = tuple(S)
            if key in seen: continue
            seen.add(key)
            r = analyse(q, S)
            print(tag, r['s'], r['a'], r['case'], tuple(r['t']), r['f'], int(r['minimal']), '|',
                  int(r['D_blocking']), (r['D_uncov_in_S'], r['D_uncov_out']), int(r['D_has_line']), '|',
                  r['tU_formula'], r['tU_out'], r['tU_S'], '|', r['U'], r['ball_U'], r['U_excess'], int(r['U_has_line']), '|',
                  int(r['ball_ok']), int(r['blokhuis_D_ok']))
