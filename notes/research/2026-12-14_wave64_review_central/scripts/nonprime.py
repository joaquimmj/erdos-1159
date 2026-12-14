"""Which statements of the central-case notes (external notes, research/alteration, bf806bc) need a PRIME field?
(1) Unions of k pairwise disjoint Baer subplanes of PG(2,q0^2) are k-fold blocking sets of size k(q0^2+q0+1) with
    loads <= k(q0+1).  Dually: k(q+sqrt q+1) lines covering every point >= k times with no large pencil.
    They violate, over F_{q0^2}:  deficit Theorem A finite form (3) (t = k, e = 0),
    the double-cover lemma of double_defects sec.2 (k = 2: D < 5q/2 - c sqrt q for large q, no two nearly full pencils),
    the weighted triple-cover theorem (1) of triple_defects (k = 3, h = 0: m = 3(q+sqrt q+1) < 7q/2 - O(sqrt q)).
(2) The char-3 sets S_A(27), S_A(81) (two cubic graphs + a point) against the same finite form.
Usage: python3 -B nonprime.py > ../out/nonprime.txt"""
import sys, math, random
import numpy as np
sys.path.insert(0, '/home/user/erdos-1159/notes/research/2026-12-14_wave63_qmodel_test/scripts')
from gf import GF, Plane
random.seed(7)

def thmA(q, s, load, C):
    out = []
    for t in range(1, 5):
        d = np.maximum(t - load, 0); e = math.isqrt(int((d * (d + 1)).sum()))
        if e < q - max(C, t):
            out.append((t, e, 'ok' if 2 * t * (s + e - t * q) >= t * q - e else 'VIOLATED'))
        else:
            out.append((t, e, 'vacuous'))
    return out

print("(1) disjoint Baer subplanes")
for p in (3, 5, 7):
    F = GF(p, 2); PL = Plane(F); q = F.q
    base = [PL.idx[PL.norm(v)] for v in set(PL.norm((a, b, c)) for a in range(p) for b in range(p) for c in range(p) if (a, b, c) != (0, 0, 0))]
    assert len(set(base)) == p * p + p + 1
    def image():
        while True:
            M = [[random.randrange(q) for _ in range(3)] for _ in range(3)]
            imgs = []
            try:
                for i in set(base):
                    v = PL.pts[i]
                    w = tuple(F.a(F.a(F.m(M[r][0], v[0]), F.m(M[r][1], v[1])), F.m(M[r][2], v[2])) for r in range(3))
                    imgs.append(PL.idx[PL.norm(w)])
            except ValueError:
                continue
            if len(set(imgs)) == p * p + p + 1:
                return set(imgs)
    planes = [set(base)]
    tries = 0
    while len(planes) < 3 and tries < 4000:
        tries += 1
        B = image()
        if all(not (B & A) for A in planes):
            planes.append(B)
    for k in range(1, len(planes) + 1):
        S = sorted(set().union(*planes[:k])); ld = PL.loads(np.array(S)); s = len(S)
        print(f"  q={q}, k={k}: s={s}, loads {int(ld.min())}..{int(ld.max())} (k-fold blocking: {ld.min() >= k}); "
              f"s - kq = {s - k*q} vs q/2 = {q/2};  Theorem A (3): {thmA(q, s, ld, int(ld.max()))[:k+1]};  "
              + (f"double-cover lemma: D = {s} vs 5q/2 = {2.5*q}" if k == 2 else "") + (f"triple cover: m = {s} vs 7q/2 = {3.5*q}" if k == 3 else ""))

print("(2) char-3 two-cubic-graph sets")
for r in (3, 4):
    F = GF(3, r); PL = Plane(F); q = F.q
    nu = next(a for a in range(2, q) if not F.is_sq(a))
    S = sorted(set([PL.idx[(x, F.pw(x, 3), 1)] for x in range(q)]) | set([PL.idx[(x, F.m(nu, F.pw(x, 3)), 1)] for x in range(q)]) | {PL.idx[(0, 1, 0)]})
    ld = PL.loads(np.array(S)); s = len(S)
    h = np.bincount(ld)
    print(f"  q={q}: s={s}, loads histogram {dict((i, int(v)) for i, v in enumerate(h) if v)}, Theorem A (3): {thmA(q, s, ld, int(ld.max()))}")
