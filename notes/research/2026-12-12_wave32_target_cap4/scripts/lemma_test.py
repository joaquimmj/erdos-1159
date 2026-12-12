"""Test the polynomial lemmas of paper/pg13 Section 4 (Lemma P, Lemma Delta, Cor. Delta-lin(b))
on stored cap-4 blocking sets in PG(2,q), q prime and q = 8, 9, 16, 27.
The lemmas are proved in the paper for q = p prime; here we only evaluate their conclusions.
Usage: python3 lemma_test.py   (reads ../data, writes to stdout)"""
import json, os, sys
from gf import PG, normalize
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data')

def load_coord(G, fn):
    S = []
    for line in open(fn):
        line = line.strip()
        if not line or line.startswith('#'): continue
        v = tuple(int(x) for x in line.split()[:3])
        S.append(G.idx[normalize(G.F, v)])
    return S

def is_minimal(G, S):
    Ss = set(S); ld = G.loads(S)
    for P in S:
        if all(ld[j] >= 2 for j in G.ptlines[P]): return False
    return True

def test(G, S, tag):
    q = G.q; p = G.F.p; s = len(S); Ss = set(S); ld = G.loads(S)
    assert min(ld) >= 1 and max(ld) <= 4, (tag, min(ld), max(ld))
    t = [ld.count(i) for i in range(5)]
    minimal = is_minimal(G, S)
    # point types
    v = {P: [0]*5 for P in S}
    for j, l in enumerate(G.L):
        for P in l:
            if P in Ss: v[P][ld[j]] += 1
    e0 = s - q - 1
    viol = {'P1': 0, 'P2': 0, 'P3': 0}
    for P in S:
        v1, v2, v3, v4 = v[P][1:]
        if v2+v3+v4 > e0+1: viol['P1'] += 1
        # P2/P3 with the divisibility read as "char p divides"
        if (e0 % p) and v3+v4 > e0: viol['P2'] += 1
        if (e0 % p == 0) and not (v3+v4 <= e0-1 or v2 == 0): viol['P2'] += 1
        if (e0*(e0-1) % p) and v4 > e0-1: viol['P3'] += 1
        if (e0*(e0-1) % p == 0) and not (v4 <= e0-2 or v3 == 0): viol['P3'] += 1
    # Lemma Delta on every line satisfying (a),(b)
    dl = {'tested': 0, 'violated': 0, 'max_ratio': 0.0, 'worst': None}
    for j, l in enumerate(G.L):
        w = ld[j]; e = s - w - q
        if not (0 <= e <= q-2 and s < 3*q+3-2*w) or e < 2: continue
        lhs = 0
        for R in l:
            if R in Ss: continue
            for jj in G.ptlines[R]:
                if jj != j: lhs += max(ld[jj]-2, 0)
        dl['tested'] += 1
        r = lhs / (e*(e-1))
        if lhs > e*(e-1): dl['violated'] += 1
        if r > dl['max_ratio']: dl['max_ratio'] = r; dl['worst'] = (w, e, lhs, e*(e-1))
    return dict(tag=tag, q=q, s=s, delta=s-2*q, t=t[1:], minimal=minimal, P=viol, Delta=dl)

def main():
    out = []
    for q, files in ((7, ['q7_cap4.txt', 'q7_cap4_k5_s16.txt', 'q7_cap4_k5_s17.txt', 'q7_cap4_k6_s19.txt', 'q7_cap4_k6_s20.txt']),
                     (11, ['q11_cap4.txt'])):
        G = PG(q)
        for f in files:
            out.append(test(G, load_coord(G, os.path.join(DATA, f)), f))
    for q in (8, 9, 16, 27):
        G = PG(q)
        sets = json.load(open(os.path.join(DATA, 'sets_q%d.json' % q)))
        seen = set()
        for i, S in enumerate(sets):
            key = (len(S), tuple(sorted(G.loads(S))))
            if key in seen: continue
            seen.add(key)
            out.append(test(G, S, 'sets_q%d[%d]' % (q, i)))
    for r in out: print(json.dumps(r))
if __name__ == '__main__': main()
