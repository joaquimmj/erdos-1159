# Loaders for the witness sets used in this wave (all re-verified for the cap/blocking property on load).
import json, glob, os
from ff import PG, repo, load_coords_txt, loads, normalize

def check(G, S, C):
    L = loads(G, S); return min(L) >= 1 and max(L) <= C, (min(L), max(L))

def hermitian_unital(G):
    F = G.F; q = G.q; r = int(round(q ** 0.5))
    def pw(a, k):
        x = 1
        for _ in range(k): x = F.mul[x][a]
        return x
    S = []
    for i, v in enumerate(G.P):
        t = F.add[F.add[pw(v[0], r + 1)][pw(v[1], r + 1)]][pw(v[2], r + 1)]
        if t == 0: S.append(i)
    return S

def baer(G):
    # points with all coordinates in the prime subfield (q = p^2 case: Baer subplane)
    p = G.F.p
    return [i for i, v in enumerate(G.P) if all(c < p for c in v)]

def prime_sets():
    """(name, p, C, S) for prime-field witnesses in the repo."""
    out = []
    for name, p, C in [('q7_cap4', 7, 4), ('q11_cap4', 11, 4), ('q13_cap5', 13, 5),
                       ('q13_cap5_illes_pisinger24', 13, 5), ('q17_cap5', 17, 5), ('q19_cap5', 19, 5)]:
        G = PG(p); S = load_coords_txt(repo('results', name + '.txt'), p)
        ok, mm = check(G, S, C)
        if ok: out.append((name, p, C, S))
    for f in sorted(glob.glob(repo('notes', 'research', '2026-12-10_wave3_sporadic_bohr', 'W3-sporadic', 'sets', '*.json'))):
        d = json.load(open(f)); p = d['p']
        if p > 43: continue
        G = PG(p); S = sorted(set(d['points'])); L = loads(G, S)
        if min(L) < 1: continue
        C = max(L)
        out.append((os.path.basename(f)[:-5], p, C, S))
    return out

def q9_sets():
    G = PG(9); out = [('baer9', 9, 4, baer(G)), ('unital9', 9, 4, hermitian_unital(G))]
    d = json.load(open(repo('notes', 'research', '2026-12-10_wave19_charfilter_proofmining', 'W19-charfilter', 'sets_q9.json')))
    for k, S in enumerate(d):
        ok, mm = check(G, S, 4)
        if ok: out.append(('W19_q9_%d' % k, 9, 4, sorted(S)))
    return out

def q27_sets():
    G = PG(27)
    d = json.load(open(repo('notes', 'research', '2026-12-10_wave19_charfilter_proofmining', 'W19-charfilter', 'sets_q27.json')))
    out = []
    for k, S in enumerate(d):
        ok, mm = check(G, S, 4)
        if ok: out.append(('W19_q27_%d' % k, 27, 4, sorted(S)))
    return out
