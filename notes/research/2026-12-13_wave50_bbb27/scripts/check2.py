"""Independent checker (does not import gf.py): reads a point set of PG(2,3^h) given as coordinate triples of
integers 0..q-1 (base-3 digit encoding, same modulus convention as gf.py, re-implemented here as polynomial
arithmetic on coefficient lists) and reports the load spectrum over ALL lines, enumerated as all normalised
coefficient triples [a,b,c], incidence tested by a*x+b*y+c*z = 0 computed with explicit polynomial reduction.
Also classifies the C3 configuration: returns the three-pencil decomposition of v = (1 - x_L) mod 3 if one exists
among the points carrying >= q-1 equal nonzero v-values.

Usage: python3 check2.py h file.json   (json: {"points": [[x,y,z],...]})
"""
import sys, json, itertools

MOD = {1: [0], 2: [1, 1], 3: [1, 1, 0], 4: [1, 0, 0, 1]}   # x^h = sum MOD[h][i] x^i


def mk(h):
    q = 3 ** h

    def dec(a):
        return [(a // 3 ** i) % 3 for i in range(h)]

    def enc(v):
        return sum(c * 3 ** i for i, c in enumerate(v))

    def mul(a, b):
        A, B = dec(a), dec(b)
        r = [0] * (2 * h - 1) if h > 1 else [0]
        for i in range(h):
            for j in range(h):
                r[i + j] += A[i] * B[j]
        r = [c % 3 for c in r]
        # reduce from the top using x^h = MOD
        for k in range(len(r) - 1, h - 1, -1):
            c = r[k]
            r[k] = 0
            for i, t in enumerate(MOD[h]):
                r[k - h + i] = (r[k - h + i] + c * t) % 3
        return enc(r[:h])

    def add(a, b):
        return enc([(x + y) % 3 for x, y in zip(dec(a), dec(b))])
    return q, mul, add


def main():
    h = int(sys.argv[1])
    pts = [tuple(p) for p in json.load(open(sys.argv[2]))['points']]
    q, mul, add = mk(h)
    # normalised triples
    trip = [(x, y, 1) for x in range(q) for y in range(q)] + [(x, 1, 0) for x in range(q)] + [(1, 0, 0)]
    Sset = set(pts)
    assert Sset <= set(trip), 'points must be normalised'
    MT = [[mul(a, b) for b in range(q)] for a in range(q)]
    AT = [[add(a, b) for b in range(q)] for a in range(q)]
    loads = {}
    for (a, b, c) in trip:
        n = 0
        for (x, y, z) in pts:
            if AT[AT[MT[a][x]][MT[b][y]]][MT[c][z]] == 0:
                n += 1
        loads[(a, b, c)] = n
    spec = sorted(set(loads.values()))
    v = {L: (1 - n) % 3 for L, n in loads.items()}
    # pencils: lines through point P
    def on(L, P):
        return AT[AT[MT[L[0]][P[0]]][MT[L[1]][P[1]]]][MT[L[2]][P[2]]] == 0
    cand = []
    for P in trip:
        vals = [v[L] for L in trip if on(L, P)]
        for lam in (1, 2):
            if vals.count(lam) >= q - 1:
                cand.append((P, lam))
    dec = None
    for c in range(0, 4):
        for comb in itertools.combinations(cand, c):
            if len({P for P, _ in comb}) < c:
                continue
            ok = True
            for L in trip:
                w = sum(lam for P, lam in comb if on(L, P)) % 3
                if w != v[L]:
                    ok = False
                    break
            if ok:
                dec = [(P, lam, 'A' if P in Sset else 'B') for P, lam in comb]
                break
        if dec is not None:
            break
    print(json.dumps({'h': h, 'size': len(pts), 'distinct': len(Sset), 'spectrum': spec,
                      'max': max(loads.values()), 'min': min(loads.values()), 'decomposition': dec}))


if __name__ == '__main__':
    main()
