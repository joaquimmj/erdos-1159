#!/usr/bin/env python3
"""CNF for: S subset of PG(2,p) (p prime), |S| = s, every line meets S in a number in TYPES (default {1,2,4}).
Usage: gen124.py p s [--types 1,2,4] [--frame] [--red] [--out f.cnf]
--frame : normal form (proved in NOTE): z=0 and y=0 are TOPTYPE-lines,
          (1,0,0),(0,1,0),(1,1,0),(0,0,1),(1,0,1) in S.  (valid when max(TYPES)>=3)
--red   : redundant per-point constraints on number of top-lines (implied).
"""
import sys, itertools, argparse
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

def plane(p):
    pts = []
    for x in range(p):
        for y in range(p):
            pts.append((x, y, 1))
    for x in range(p):
        pts.append((x, 1, 0))
    pts.append((1, 0, 0))
    idx = {P: i for i, P in enumerate(pts)}
    lines = pts[:]  # dual coordinates, same normal form
    inc = []
    for L in lines:
        inc.append([i for i, P in enumerate(pts) if (L[0]*P[0]+L[1]*P[1]+L[2]*P[2]) % p == 0])
    return pts, idx, lines, inc

def norm(P, p):
    P = [c % p for c in P]
    for i in (2, 1, 0):
        if P[i]:
            inv = pow(P[i], p-2, p)
            return tuple((c*inv) % p for c in P)
    raise ValueError

def totalizer(lits, pool, clauses, maxk):
    """returns list out[1..maxk] with out[k] <-> (sum >= k), full equivalence."""
    def rec(ls):
        if len(ls) == 1:
            return [ls[0]]
        m = len(ls)//2
        a = rec(ls[:m]); b = rec(ls[m:])
        n = min(len(a)+len(b), maxk)
        o = [pool.id() for _ in range(n)]
        # o[k-1] <-> sum>=k ; a[i-1]: suma>=i
        A = lambda i: None if i == 0 else (a[i-1] if i <= len(a) else False)
        B = lambda j: None if j == 0 else (b[j-1] if j <= len(b) else False)
        for k in range(1, n+1):
            # upward: suma>=i & sumb>=j, i+j=k -> o_k
            for i in range(0, k+1):
                j = k - i
                if i > len(a) or j > len(b):
                    continue
                cl = [o[k-1]]
                if i: cl.append(-a[i-1])
                if j: cl.append(-b[j-1])
                clauses.append(cl)
            # downward: o_k -> exists i+j=k+1 ... standard: ~suma>=i+1 & ~sumb>=j+1 with i+j=k-1 -> ~o_k
            for i in range(0, k):
                j = k - 1 - i
                if i > len(a) or j > len(b):
                    continue
                cl = [-o[k-1]]
                if i+1 <= len(a): cl.append(a[i])
                if j+1 <= len(b): cl.append(b[j])
                clauses.append(cl)
        return o
    return rec(lits)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('p', type=int); ap.add_argument('s', type=int)
    ap.add_argument('--types', default='1,2,4')
    ap.add_argument('--frame', action='store_true')
    ap.add_argument('--red', action='store_true')
    ap.add_argument('--t4', type=int, default=None)
    ap.add_argument('--out', default=None)
    ap.add_argument('--p1k', type=int, default=None, help='P1=(1,0,0) has exactly this many top-lines')
    ap.add_argument('--a', type=int, default=None, help='4th S-point on z=0 is (a,1,0); others on z=0 not in S')
    ap.add_argument('--pencil', default=None, help='types of lines through P1 as string for lines (0,1,c) c=0..p-1 then (0,0,1)')
    a = ap.parse_args()
    p, s = a.p, a.s
    T = sorted(int(t) for t in a.types.split(','))
    top = max(T)
    pts, idx, lines, inc = plane(p)
    N = len(pts)
    pool = IDPool(start_from=N+1)
    cl = []
    x = lambda i: i+1
    linecnt = []
    for L, Li in zip(lines, inc):
        o = totalizer([x(i) for i in Li], pool, cl, top+1)
        linecnt.append(o)
        # forbid values not in T: value v <-> o[v-1] & ~o[v]
        for v in range(0, top+2):
            if v in T: continue
            if v == 0:
                cl.append([o[0]])
            elif v == top+1:
                cl.append([-o[top]])
            else:
                cl.append([-o[v-1], o[v]])
    card = CardEnc.equals(lits=[x(i) for i in range(N)], bound=s, vpool=pool, encoding=EncType.kmtotalizer)
    cl.extend(card.clauses)
    if a.t4 is not None:
        ys = [o[top-1] for o in linecnt]
        c2 = CardEnc.equals(lits=ys, bound=a.t4, vpool=pool, encoding=EncType.kmtotalizer)
        cl.extend(c2.clauses)
    if a.frame:
        for P in [(1,0,0),(0,1,0),(1,1,0),(0,0,1),(1,0,1)]:
            cl.append([x(idx[norm(P,p)])])
        for Lc in [(0,0,1),(0,1,0)]:
            li = lines.index(norm(Lc,p))
            cl.append([linecnt[li][top-1]])
    if a.p1k is not None:
        i1=idx[(1,0,0)]
        ys=[linecnt[li][top-1] for li,Li in enumerate(inc) if i1 in Li]
        c3=CardEnc.equals(lits=ys, bound=a.p1k, vpool=pool, encoding=EncType.kmtotalizer)
        cl.extend(c3.clauses)
    if a.a is not None:
        for t in range(p):
            P=norm((t,1,0),p)
            if t in (0,1): continue
            cl.append([x(idx[P])] if t==a.a else [-x(idx[P])])
    if a.red:
        # per point P: number of top-lines through P; for type (1,2,4):
        # in S: a2 = s-1-3a4 >= 0, a1 = p+2-s+2a4 >= 0 ; off: b2 = s-p-1-3b4>=0, b1 = 2p+2-s+2b4 >= 0
        assert T == [1,2,4]
        ptlines = [[] for _ in range(N)]
        for li, Li in enumerate(inc):
            for i in Li: ptlines[i].append(li)
        lo_in = max(0, -((p+2-s)//2) if (p+2-s) < 0 else 0); lo_in = max(0, -(-(s-p-2)//2))
        hi_in = (s-1)//3
        lo_off = max(0, -(-(s-2*p-2)//2)); hi_off = (s-p-1)//3
        for i in range(N):
            ys = [linecnt[li][top-1] for li in ptlines[i]]
            for (lo, hi, sign) in [(lo_in, hi_in, 1), (lo_off, hi_off, -1)]:
                o = totalizer(ys, pool, cl, hi+1)
                guard = -x(i) if sign == 1 else x(i)
                if lo > 0: cl.append([guard, o[lo-1]])
                if hi+1 <= len(o): cl.append([guard, -o[hi]])
    nv = pool.top
    out = open(a.out, 'w') if a.out else sys.stdout
    out.write(f"p cnf {nv} {len(cl)}\n")
    for c in cl:
        out.write(' '.join(map(str, c)) + ' 0\n')
    sys.stderr.write(f"vars {nv} clauses {len(cl)}\n")

if __name__ == '__main__':
    main()
