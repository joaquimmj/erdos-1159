# Relative (S-internal) join-meet closure of quadrangles of S, and diagonal-point statistics,
# on cap-C witnesses (prime planes), on the q = 9 / q = 27 cap-4 sets, and on random controls.
#   cl_S(Q): X_0 = Q, X_{k+1} = X_k  u  (S  n  {meets of two joins of X_k}); stop when stable.
#   diag3: fraction of quadrangles of S whose three diagonal points all lie in S.
#   subpl: (q = 9, 27 only) number of quadrangles of S whose prime-subplane closure lies in S.
import sys, json, random, itertools
import numpy as np
from pg import PG, read_coords

random.seed(1)
DATA = '../data/'


def is_quad(G, Q):
    for a, b, c in itertools.combinations(Q, 3):
        if (G.I[:, a] & G.I[:, b] & G.I[:, c]).any():
            return False
    return True


def sample_quads(G, S, n):
    S = list(S); out = []
    tries = 0
    if len(S) <= 22:
        for Q in itertools.combinations(S, 4):
            if is_quad(G, Q):
                out.append(Q)
        return out
    while len(out) < n and tries < 50 * n:
        tries += 1
        Q = random.sample(S, 4)
        if is_quad(G, Q):
            out.append(tuple(Q))
    return out


def rel_closure(G, Smask, Q):
    X = np.zeros(G.N, bool); X[list(Q)] = True
    r = 0
    while True:
        L = G.I[:, X].sum(1) >= 2
        nx = X | (Smask & (G.I[L].sum(0) >= 2))
        if nx.sum() == X.sum():
            return int(X.sum()), r
        X = nx; r += 1


def full_closure(G, Q):
    X = np.zeros(G.N, bool); X[list(Q)] = True
    while True:
        L = G.I[:, X].sum(1) >= 2
        nx = X | (G.I[L].sum(0) >= 2)
        if nx.sum() == X.sum():
            return X
        X = nx


def diag_points(G, Q):
    a, b, c, d = Q
    pairs = [((a, b), (c, d)), ((a, c), (b, d)), ((a, d), (b, c))]
    return [G.meet(G.join(*u), G.join(*v)) for u, v in pairs]


def stats(G, S, nq, subplane=False):
    Smask = np.zeros(G.N, bool); Smask[list(S)] = True
    Qs = sample_quads(G, S, nq)
    cl = []; d3 = 0; d1 = 0; sp = 0
    for Q in Qs:
        c, r = rel_closure(G, Smask, Q); cl.append(c)
        dg = [Smask[x] for x in diag_points(G, Q)]
        d3 += all(dg); d1 += any(dg)
        if subplane:
            X = full_closure(G, Q)
            if X.sum() < G.N and (X <= Smask).all():
                sp += 1
    cl = np.array(cl)
    return dict(nq=len(Qs), clmax=int(cl.max()), clmean=float(cl.mean()), frac_grew=float((cl > 4).mean()),
                diag_all=d3 / len(Qs), diag_any=d1 / len(Qs), subplane_quads=sp)


def fmt(name, s, ld, d):
    return ('%-34s s=%4d loads=[%d,%d]  nq=%5d  cl_max=%3d cl_mean=%6.3f grew=%.3f  diag_all=%.4f diag_any=%.3f  (s/N=%.4f)%s'
            % (name, s, ld.min(), ld.max(), d['nq'], d['clmax'], d['clmean'], d['frac_grew'], d['diag_all'], d['diag_any'],
               d['s/N'], ('  subplane-quads=%d' % d['subplane_quads']) if d.get('sub') else ''))


def run(q, S, name, nq, subplane=False, controls=2):
    G = PG(q) if not isinstance(q, PG) else q
    ld = G.loads(S)
    d = stats(G, S, nq, subplane); d['s/N'] = len(S) / G.N; d['sub'] = subplane
    print(fmt(name, len(S), ld, d), flush=True)
    for k in range(controls):
        R = random.sample(range(G.N), len(S)); ldr = G.loads(R)
        dr = stats(G, R, nq, subplane); dr['s/N'] = len(R) / G.N; dr['sub'] = subplane
        print(fmt('   random control %d' % k, len(R), ldr, dr), flush=True)
    return G


if __name__ == '__main__':
    nq = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    # q = 9: all 24 wave-19 sets (Baer subplanes s=13 are not in that list; add one), q = 27: the 54-set
    G9 = PG(9)
    baer = [i for i, v in enumerate(G9.P) if all(int(c) < 3 for c in v)]  # PG(2,3) coords in {0,1,2}
    run(G9, baer, 'q=9 Baer subplane', nq, True, 1)
    sets9 = json.load(open(DATA + 'sets_q9.json'))
    seen = set()
    for S in sets9:
        if len(S) in seen:
            continue
        seen.add(len(S))
        run(G9, S, 'q=9 cap-4 set (w19) s=%d' % len(S), nq, True, 1)
    G27 = PG(27)
    run(G27, json.load(open(DATA + 'sets_q27.json'))[0], 'q=27 cap-4 set (w19)', nq, True, 1)
    for q, f, nm in [(7, 'q7_cap4.txt', 'p=7 cap-4'), (11, 'q11_cap4.txt', 'p=11 cap-4'),
                     (13, 'q13_cap5.txt', 'p=13 cap-5'), (17, 'q17_cap5.txt', 'p=17 cap-5'),
                     (19, 'q19_cap5.txt', 'p=19 cap-5'), (37, 'cap5_PG2_37_coords.txt', 'p=37 cap-5'),
                     (47, 'PG2_47_cap6_129pts.txt', 'p=47 cap-6'), (53, 'cap6_PG2_53_coords.txt', 'p=53 cap-6'),
                     (79, 'PG2_79_cap6_301pts.txt', 'p=79 cap-6')]:
        G = PG(q); S = read_coords(DATA + f, G)
        run(G, S, nm, nq if q < 60 else nq // 2, q <= 13, 2 if q < 60 else 1)
