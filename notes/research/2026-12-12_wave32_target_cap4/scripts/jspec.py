"""Cross-ratio class (j-invariant numerator/denominator) of the 4-point lines of stored cap-4 sets.
A 4-line {a,b,c,d} has cross-ratio orbit {l,1/l,1-l,...}; we report whether it is harmonic (l=-1),
equianharmonic (l^2-l+1=0), and the number of distinct j-values (computed in the field).
In char 3 harmonic = equianharmonic (l = -1 = 2)."""
import json, os
from collections import Counter
from gf import PG
from lemma_test import load_coord, DATA

def coords_on_line(G, l, pts):
    F = G.F; P0, P1 = G.P[pts[0]], G.P[pts[1]]
    out = []  # parameter t in F u {inf}: X = P0 + t P1 (projectively), P0 -> t=0, P1 -> inf
    for Q in pts:
        X = G.P[Q]
        if Q == pts[1]: out.append(None); continue
        # find lam, t with X = lam*(P0 + t*P1)
        found = None
        for t in range(G.q):
            V = tuple(F.add[P0[i]][F.mul[t][P1[i]]] for i in range(3))
            # check proportional
            ok = all(F.mul[X[i]][V[j]] == F.mul[X[j]][V[i]] for i in range(3) for j in range(3))
            if ok: found = t; break
        out.append(found)
    return out

def cr(F, a, b, c, d):
    # cross ratio (a,b;c,d) = ((c-a)(d-b))/((c-b)(d-a)), with None = infinity
    def sub(x, y): return F.sub(x, y)
    def num_den(a, b, c, d):
        terms_n = [(c, a), (d, b)]; terms_d = [(c, b), (d, a)]
        n = 1; dd = 1
        for (x, y) in terms_n:
            if x is None or y is None: continue
            n = F.mul[n][sub(x, y)]
        for (x, y) in terms_d:
            if x is None or y is None: continue
            dd = F.mul[dd][sub(x, y)]
        return n, dd
    n, dd = num_den(a, b, c, d)
    return F.mul[n][F.inv[dd]]

def jclass(F, lam):
    # j = (l^2 - l + 1)^3 / (l^2 (l-1)^2) up to the constant 256
    one = 1
    l2 = F.mul[lam][lam]
    num = F.add[F.sub(l2, lam)][one]
    num3 = F.mul[F.mul[num][num]][num]
    den = F.mul[l2][F.mul[F.sub(lam, one)][F.sub(lam, one)]]
    return F.mul[num3][F.inv[den]]

def spec(G, S, tag):
    F = G.F; Ss = set(S); ld = G.loads(S)
    js = Counter(); harm = 0; equi = 0; n = 0
    minus1 = F.neg[1]
    for j, l in enumerate(G.L):
        if ld[j] != 4: continue
        pts = [P for P in l if P in Ss]
        t = coords_on_line(G, l, pts)
        lam = cr(F, t[0], t[1], t[2], t[3])
        orbit = {lam, F.inv[lam], F.sub(1, lam), F.inv[F.sub(1, lam)], F.mul[F.sub(lam, 1)][F.inv[lam]], F.mul[lam][F.inv[F.sub(lam, 1)]]}
        n += 1
        if minus1 in orbit: harm += 1
        if F.add[F.sub(F.mul[lam][lam], lam)][1] == 0: equi += 1
        js[jclass(F, lam)] += 1
    return dict(tag=tag, q=G.q, s=len(S), t4=n, harmonic=harm, equianharmonic=equi, distinct_j=len(js), top_j=js.most_common(3))

if __name__ == '__main__':
    for q, files in ((7, ['q7_cap4.txt', 'q7_cap4_k6_s20.txt']), (11, ['q11_cap4.txt'])):
        G = PG(q)
        for f in files: print(json.dumps(spec(G, load_coord(G, os.path.join(DATA, f)), f)))
    for q in (8, 9, 16, 27):
        G = PG(q); seen = set()
        for i, S in enumerate(json.load(open(os.path.join(DATA, 'sets_q%d.json' % q)))):
            key = (len(S), tuple(sorted(G.loads(S))))
            if key in seen: continue
            seen.add(key); print(json.dumps(spec(G, S, 'sets_q%d[%d]' % (q, i))))
