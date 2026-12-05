#!/usr/bin/env python3
"""CNF for one n = 6 frame (frames.py line): S in PG(2,p), every line meets S in 1..4 points, l: z = 0 meets S in
exactly 2 points, the centres Q1..Q3 are in S, and for every R in T: R not in S, the lines R Q_i are 4-secants and
the other lines through R except l are tangents (R has type (10,1,0,3) with the R Q_i as its 4-secants).
|S| = 24 is then implied (|A| = 3*4 + 10 = 22); it is added anyway.  Options: --mom adds the (implied) moment
conditions sum_A a^i b^j = 3 sum_Q x^i y^j, 1 <= i+j <= 5.
usage: gen.py framefile index [--mom] > f.cnf"""
import sys, itertools
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
def norm(v, p):
    v = [x % p for x in v]
    for x in v:
        if x: i = pow(x, p - 2, p); return tuple(y * i % p for y in v)
def build(p, Q, T, mom=False, size=24):
    pts = sorted({norm(v, p) for v in itertools.product(range(p), repeat=3) if any(v)})
    var = {P: i + 1 for i, P in enumerate(pts)}
    lines = [[P for P in pts if sum(a * b for a, b in zip(L, P)) % p == 0] for L in pts]
    pool = IDPool(start_from=len(pts) + 1); cl = []
    def card(lits, lo, hi):
        if lo == hi: cl.extend(CardEnc.equals(lits, bound=lo, vpool=pool, encoding=EncType.seqcounter).clauses); return
        if lo > 0: cl.extend(CardEnc.atleast(lits, bound=lo, vpool=pool, encoding=EncType.seqcounter).clauses)
        if hi < len(lits): cl.extend(CardEnc.atmost(lits, bound=hi, vpool=pool, encoding=EncType.seqcounter).clauses)
    linf = [P for P in pts if P[2] == 0]
    Qp = [norm((a, b, 1), p) for a, b in Q]; Rp = [norm((x, y, 0), p) for x, y in T]
    for P in Qp: cl.append([var[P]])
    for R in Rp: cl.append([-var[R]])
    card([var[P] for P in linf], 2, 2)
    for L in lines:
        if all(P[2] == 0 for P in L): continue
        lits = [var[P] for P in L]
        R = next(P for P in L if P[2] == 0)
        if R in Rp:
            card(lits, 4, 4) if any(P in L for P in Qp) else card(lits, 1, 1)
        else:
            card(lits, 1, 4)
    card([var[P] for P in pts], size, size)
    if mom:
        aff = [(a, b) for a in range(p) for b in range(p)]
        for i in range(6):
            for j in range(6 - i):
                if i + j == 0: continue
                tgt = 3 * sum(pow(a, i, p) * pow(b, j, p) for a, b in Q) % p
                # one-hot chain of partial sums mod p
                cur = {0: None}
                for (a, b) in aff:
                    g = pow(a, i, p) * pow(b, j, p) % p; x = var[norm((a, b, 1), p)]
                    if g == 0: continue
                    nxt = {v: pool.id() for v in range(p)}
                    for v, lv in cur.items():
                        pre = [-lv] if lv else []
                        cl.append(pre + [x, nxt[v]]); cl.append(pre + [-x, nxt[(v + g) % p]])
                    for v1 in range(p):
                        for v2 in range(v1 + 1, p): cl.append([-nxt[v1], -nxt[v2]])
                    cur = nxt
                cl.append([cur[tgt]] if cur[tgt] else [])
    return pool.top, cl, var
def parse(line):
    f = line.split(); Q = [tuple(map(int, s.split(','))) for s in f[2:5]]; T = [tuple(map(int, s.split(','))) for s in f[5:11]]
    return Q, T
if __name__ == '__main__':
    p = 13
    ln = [l for l in open(sys.argv[1]) if l.split()[0] == sys.argv[2]][0]
    Q, T = parse(ln)
    n, cl, _ = build(p, Q, T, '--mom' in sys.argv)
    out = sys.stdout; out.write(f'p cnf {n} {len(cl)}\n')
    out.write(''.join(' '.join(map(str, c)) + ' 0\n' for c in cl))
