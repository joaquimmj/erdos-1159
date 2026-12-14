# Pencil concentration kappa(S) = max over points P of max_j v_j(P)/(q+1), where v_j(P) is the number of
# lines through P with load j.  kappa = 1 - 1/(q+1) or more means a "pencil-uniform" point (all lines but one
# through P have the same load), the shape of the char-3 two-graph sets at O = (0:1:0).
# Reports kappa separately for P in S and P off S, with a random-set control of the same size.
import sys, json, numpy as np
from pg import PG, read_coords

def kappa(G, S):
    x = np.zeros(G.N, bool); x[list(S)] = True
    ld = G.I[:, x].sum(1)                     # load of each line
    best = {True: (0, None), False: (0, None)}
    for P in range(G.N):
        L = np.nonzero(G.I[:, P])[0]
        c = np.bincount(ld[L]); j = int(np.argmax(c)); v = int(c[j])
        k = bool(x[P])
        if v > best[k][0]:
            best[k] = (v, j)
    return best

if __name__ == '__main__':
    q = int(sys.argv[1]); label = sys.argv[2]; src = sys.argv[3]
    G = PG(q)
    if src.startswith('json:'):
        _, f, i = src.split(':'); S = json.load(open(f))[int(i)]
    else:
        S = read_coords(src, G)
    b = kappa(G, S)
    R = list(np.random.default_rng(5).choice(G.N, len(S), replace=False)); br = kappa(G, R)
    f = lambda t: f"{t[0]:3d}/{q+1} (load {t[1]})"
    print(f"{label:26s} q={q:3d} s={len(S):4d}  on S: {f(b[True])}  off S: {f(b[False])}   random: on {f(br[True])} off {f(br[False])}", flush=True)
