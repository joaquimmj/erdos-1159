#!/usr/bin/env python3
"""gen_cube.py case CNF (always --drop pt,t4 semantics for the global t4 counter) plus extra sound per-point clauses.
usage: gen624.py p k s [--def D] [--tan m] [--l1 t] [--p0 m1,..] [--v3 lo-hi] > f.cnf
 --def D : sum_{P in S} min(D, k - v4(P)) <= D.  Sound when t4 >= (k s - D)/4 (sum_{P in S} v4 = 4 t4, v4 <= k).
           D = 0: every point of S has v4 = k.
 --tan m : every point of S lies on >= m tangents (m = 1: minimality; m = 2p+1-s: Blokhuis-Brouwer 1986).
 --v3 a-b: (optional, conditional) every point of S has a <= v3 <= b.
 --ctan c: P0 and every point of S on L1, L2 lie on >= c tangents.  --nonc n: at most n points of S have < c tangents
           (needs --ctan).  Justification for 6-24, D = 0 in NOTE624.md.
Base clauses identical to gen_cube.build(p,k,s,lo,hi,drop=('pt','t4'),l1,p0) (same variable numbering for points)."""
import sys, os
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..')); sys.path.insert(0, os.path.join(REPO, 'src'))
from gen_cube import plane, norm, cases, CNF

def build(p, k, s, D=None, tan=0, l1=None, p0=None, v3=None, ctan=None, nonc=None, trip=False, pencil=None, c0only=False):
    pts, idx, lines = plane(p); N = len(pts); cnf = CNF(N); X = lambda i: i + 1
    G = {}
    for li, L in enumerate(lines):
        g = cnf.counter([X(i) for i in L], 5); cnf.add([g[0]]); cnf.add([-g[4]]); G[li] = g
    y = {li: G[li][3] for li in G}
    lid = lambda u: idx[norm(u, p)]
    P0, Q1, R = idx[(0, 0, 1)], idx[(1, 0, 0)], idx[norm((1, 0, 1), p)]
    L0, L1, M1, L2 = lid((1, 0, 0)), lid((0, 1, 0)), lid((0, 0, 1)), lid((1, p - 1, 0))
    cnf.add([X(P0)]); cnf.add([X(Q1)]); cnf.add([X(R)])
    for i in lines[L0]:
        if i != P0: cnf.add([-X(i)])
    for i in lines[M1]:
        if i != Q1: cnf.add([-X(i)])
    cnf.add([y[L1]]); cnf.add([y[L2]])
    if l1 is not None:
        for i in lines[L1]:
            if pts[i][0] == 1 and pts[i][2] not in (0, 1): cnf.add([X(i) if pts[i][2] == l1 else -X(i)])
    if p0 is not None:
        assert len(p0) == k - 2
        for m in range(2, p): cnf.add([y[lid((m, p - 1, 0))] if m in p0 else -y[lid((m, p - 1, 0))]])
    if pencil is not None:  # fix |l ∩ S| for every line y = mu x through P0: pencil = {mu: size}
        for m, sz in pencil.items():
            g = G[lid((m, p - 1, 0))]
            if sz >= 2: cnf.add([g[sz - 2 + 1]])        # >= sz
            if sz <= 3: cnf.add([-g[sz]])               # not >= sz+1
    through = {P: [li for li, L in enumerate(lines) if P in L] for P in range(N)}
    g = cnf.counter([y[li] for li in through[P0]], k + 1); cnf.add([g[k - 1]]); cnf.add([-g[k]])
    dl = []; nl = []; GP = {}
    for P in range(N):
        gp = cnf.counter([y[li] for li in through[P]], k + 1); GP[P] = gp
        if trip: cnf.add([X(P), -gp[3]])   # outside: v4 <= 3 (D = 0: v2+2v3+3v4 = 10)
        if P != P0: cnf.add([-X(P), -gp[k]])            # v4 <= k (k is the max)
        if D is not None:
            for j in range(max(1, k - D + 1), k + 1):    # literal [P in S and v4(P) < j]
                if D == 0: break
                d = cnf.new(); a, b = X(P), gp[j - 1]
                cnf.add([-d, a]); cnf.add([-d, -b]); cnf.add([d, -a, b]); dl.append(d)
            if D == 0: cnf.add([-X(P), gp[k - 1]])
        K = max(tan, ctan or 0)
        if K:
            tc = cnf.counter([-G[li][1] for li in through[P]], K)   # tangents: not >= 2
            if tan: cnf.add([-X(P), tc[tan - 1]])
            if ctan and (P == P0 or (not c0only and (P in lines[L1] or P in lines[L2]))): cnf.add([-X(P), tc[ctan - 1]])
            if nonc is not None:
                d = cnf.new(); cnf.add([-d, X(P)]); cnf.add([-d, -tc[ctan - 1]]); cnf.add([d, -X(P), tc[ctan - 1]]); nl.append(d)
        if v3 is not None:
            th = []
            for li in through[P]:
                z = cnf.new(); a, b = G[li][2], G[li][3]
                cnf.add([-z, a]); cnf.add([-z, -b]); cnf.add([z, -a, b]); th.append(z)
            c3 = cnf.counter(th, v3[1] + 1)
            if v3[0] > 0: cnf.add([-X(P), c3[v3[0] - 1]])
            cnf.add([-X(P), -c3[v3[1]]])
    if D:
        gd = cnf.counter(dl, D + 1); cnf.add([-gd[D]])
    if trip:  # D = 0: every 4-secant has >= 5 outside points on three 4-secants (F5)
        for li, L in enumerate(lines):
            tl = []
            for P in L:
                d = cnf.new(); cnf.add([-d, -X(P)]); cnf.add([-d, GP[P][2]]); cnf.add([d, X(P), -GP[P][2]]); tl.append(d)
            gt = cnf.counter(tl, 5); cnf.add([-y[li], gt[4]])
    if nonc is not None:
        gn = cnf.counter(nl, nonc + 1); cnf.add([-gn[nonc]])
    gs = cnf.counter([X(i) for i in range(N)], s + 1); cnf.add([gs[s - 1]]); cnf.add([-gs[s]])
    return pts, lines, cnf

if __name__ == '__main__':
    a = sys.argv[1:]; p, k, s = map(int, a[:3])
    opt = lambda n: a[a.index(n) + 1] if n in a else None
    D = int(opt('--def')) if opt('--def') else None
    tan = int(opt('--tan') or 0); l1 = int(opt('--l1')) if opt('--l1') else None
    p0 = set(map(int, opt('--p0').split(','))) if opt('--p0') else None
    v3 = tuple(map(int, opt('--v3').split('-'))) if opt('--v3') else None
    ctan = int(opt('--ctan')) if opt('--ctan') else None; nonc = int(opt('--nonc')) if opt('--nonc') else None
    pen = None
    if opt('--pencil'):  # "M;T;B2;B3" (comma lists): slopes of the 4-secants, tangents, 2-secants, 3-secants through P0
        pen = {}
        for sz, part in zip((4, 1, 2, 3), opt('--pencil').split(';')):
            for m in part.split(','):
                if m: pen[int(m)] = sz
        pen[0] = pen[1] = 4; assert sorted(pen) == list(range(p)), pen
    _, _, cnf = build(p, k, s, D, tan, l1, p0, v3, ctan, nonc, '--trip' in a, pen, '--c0only' in a)
    w = sys.stdout.write
    w(f"c gen624 p={p} k={k} s={s} def={D} tan={tan} l1={l1} p0={sorted(p0) if p0 else None} v3={v3} ctan={ctan} nonc={nonc}\n")
    w(f"p cnf {cnf.n} {len(cnf.cl)}\n")
    for c in cnf.cl: w(" ".join(map(str, c)) + " 0\n")
