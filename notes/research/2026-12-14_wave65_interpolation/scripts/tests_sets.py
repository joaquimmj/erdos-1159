"""Finite Theorem A (all folds t, sharpened finite form of the memo) and its variants on every stored prime set,
on the 836 (1..4)-sets of wave 64 (prime orders only), and on the counter-models (Baer unions q = 25, 49; S_A(27);
binary family q = 32).

Finite form (Theorem A', memo section 2):  S a point set of PG(2,p), p prime, loads <= C,
    L_t = sum over lines of (t - y)_+ (t - y + 1),  e = isqrt(L_t).
    If e < p - max(C, t) then  2 t s + (2t+1) e >= (2t+1) t p + t.
Variants: (P) pointed: lines through a point O are exempt (O chosen with the most low lines);
          (S') subsets: greedy deletion of points of S, t = 1 (L_1 = 2 * number of missed lines).
Usage: python3 -B tests_sets.py > ../out/tests_sets.txt   (about 3 minutes)"""
import sys, math, random
import numpy as np
sys.path.insert(0, '/home/user/erdos-1159/notes/research/2026-12-14_wave63_qmodel_test/scripts')
from core import *

def thmA(q, s, ld, C, tmax=None):
    """list of (t, e, status, margin): margin = 2ts + (2t+1)e - (2t+1)tq - t  (>= 0 required when applicable)"""
    out = []
    for t in range(1, (tmax or C) + 1):
        d = np.maximum(t - ld, 0)
        L = int((d * (d + 1)).sum()); e = math.isqrt(L)
        margin = 2 * t * s + (2 * t + 1) * e - (2 * t + 1) * t * q - t
        st = 'vacuous' if e >= q - max(C, t) else ('ok' if margin >= 0 else 'VIOLATED')
        out.append((t, e, st, margin))
    return out

def fmt(res):
    return ' '.join(f"t={t}:e={e},{st}{'' if st == 'vacuous' else f'({m:+d})'}" for t, e, st, m in res)

if __name__ == '__main__':
    rng = random.Random(1)
    print("# 1. stored prime sets: Theorem A' for t = 1..C  (applicability needs e < p - max(C,t))")
    viol = 0; nonvac = 0; tot = 0
    for lab, p, S in stored_sets():
        lines = all_points(p)
        ld = loads(p, S, lines); C = int(ld.max()); s = len(S)
        res = thmA(p, s, ld, C)
        tot += 1
        nonvac += sum(1 for r in res if r[2] != 'vacuous' and r[0] > 1)
        viol += sum(1 for r in res if r[2] == 'VIOLATED')
        gap = min((e - (p - max(C, t))) / p for t, e, st, m in res if t >= 2)
        print(f"{lab.split('/')[-1]:34s} p={p:3d} s={s:4d} a={s/p:.3f} C={C:2d}  {fmt(res[:4])}  | min_t>=2 (e-(p-max(C,t)))/p = {gap:.2f}")
    print(f"sets {tot}, non-vacuous instances with t >= 2: {nonvac}, violations: {viol}")

    print("# 2. wave-64 (1..4)-sets at prime orders 5, 7, 11: Theorem A' all t")
    from gf import GF, Plane
    sets = review_sets()
    for q in ('5', '7', '11'):
        p = int(q); PL = Plane(GF(p, 1)); cnt = {'ok': 0, 'vacuous': 0, 'VIOLATED': 0}
        for idx in sets.get(q, []):
            ld = PL.loads(np.array(idx))
            for t, e, st, m in thmA(p, len(idx), ld, int(ld.max())):
                cnt[st] += 1
        print(f"  q={q}: {len(sets.get(q, []))} sets, instances {cnt}")

    print("# 3. subsets S' of stored sets (greedy deletion keeping the number of missed lines small), t = 1:")
    print("#    2|S'| + 3e >= 3p + 1 with e = isqrt(2 * missed), applicable if e < p - C")
    for lab, p, S in stored_sets(maxp=47):
        lines = all_points(p); S = list(S)
        inc = ((np.array(S) @ lines.T) % p == 0)            # s x N
        ld = inc.sum(0); C = int(ld.max())
        cur = list(range(len(S))); worst = None; nonv = 0
        while len(cur) > p // 2:
            tang = [(int((inc[i] & (ld == 1)).sum()), rng.random(), i) for i in cur]
            _, _, i = min(tang)
            cur.remove(i); ld = ld - inc[i]
            missed = int((ld == 0).sum()); e = math.isqrt(2 * missed)
            if e < p - C:
                nonv += 1
                m = 2 * len(cur) + 3 * e - 3 * p - 1
                if worst is None or m < worst[0]: worst = (m, len(cur), missed, e)
        print(f"  {lab.split('/')[-1]:30s} p={p:3d} s={len(S):3d}: applicable steps {nonv}, least margin (margin, |S'|, missed, e) = {worst}")

    print("# 4. counter-models")
    print("# 4a. Baer subplane unions (wave 64 construction), Theorem A' with q in place of p")
    for p0 in (5, 7):
        F = GF(p0, 2); PL = Plane(F); q = F.q
        base = sorted(set(PL.idx[PL.norm((a, b, c))] for a in range(p0) for b in range(p0) for c in range(p0) if (a, b, c) != (0, 0, 0)))
        def image():
            while True:
                M = [[rng.randrange(q) for _ in range(3)] for _ in range(3)]
                try:
                    im = set(PL.idx[PL.norm(tuple(F.a(F.a(F.m(M[r][0], PL.pts[i][0]), F.m(M[r][1], PL.pts[i][1])), F.m(M[r][2], PL.pts[i][2])) for r in range(3)))] for i in base)
                except ValueError:
                    continue
                if len(im) == len(base): return im
        planes = [set(base)]; tries = 0
        while len(planes) < 3 and tries < 6000:
            tries += 1; B = image()
            if all(not (B & A) for A in planes): planes.append(B)
        for k in range(1, len(planes) + 1):
            S = sorted(set().union(*planes[:k])); ld = PL.loads(np.array(S))
            print(f"  q={q} k={k}: s={len(S)} loads {int(ld.min())}..{int(ld.max())}: {fmt(thmA(q, len(S), ld, int(ld.max()), tmax=k + 1))}")
    print("# 4b. char 3: S_A(27) = two cubic graphs + a point")
    F = GF(3, 3); PL = Plane(F); q = 27
    nu = next(a for a in range(2, q) if not F.is_sq(a))
    S = sorted(set([PL.idx[(x, F.pw(x, 3), 1)] for x in range(q)]) | set([PL.idx[(x, F.m(nu, F.pw(x, 3)), 1)] for x in range(q)]) | {PL.idx[(0, 1, 0)]})
    ld = PL.loads(np.array(S)); h = np.bincount(ld)
    print(f"  q=27 s={len(S)} loads {dict((i, int(v)) for i, v in enumerate(h) if v)}: {fmt(thmA(q, len(S), ld, int(ld.max())))}")
    # the derived cover used at C = 4: D = lines of load 2, 3 (weight 1) as a 3-fold cover of the affine plane with deficits
    Dl = np.where((ld == 2) | (ld == 3))[0]
    for t in (1, 2, 3):
        cov = np.zeros(PL.N, dtype=np.int64)
        for L in Dl:
            cov += PL.on_line(PL.pts[L])
        best = None
        for o in range(PL.N):                    # line at infinity = any line not in D; affine points = points off it
            if ld[o] in (2, 3): continue
            off = ~PL.on_line(PL.pts[o])
            d = np.maximum(t - cov[off], 0); e = math.isqrt(int((d * (d + 1)).sum()))
            k = len(Dl) + e - t * q
            if best is None or e < best[0]: best = (e, k)
        e, k = best
        print(f"  D = 2,3-secants: n={len(Dl)}, fold t={t}: least e={e}, k=n+e-tq={k}; char=3 so the window k < char is empty; "
              f"prime-field inequality 2tk >= t(q+1)-e would read {2*t*k} >= {t*(q+1)-e}: {'holds' if 2*t*k >= t*(q+1)-e else 'FAILS'} (e < q-t: {e < q - t})")
    print("# 4c. char 2: binary family of the external notes (research/alteration, bf806bc), q = 32")
    def mul(a, b):
        r = 0
        while b:
            if b & 1: r ^= a
            a = (a << 1) ^ (37 if a & 16 else 0); b >>= 1
        return r
    def pw(a, n):
        r = 1
        for _ in range(n): r = mul(r, a)
        return r
    q, tt = 32, 8
    Dset = [1, 2, 4, 8, 15]
    pts = [(x, mul(pw(i, tt - 1), pw(x, tt))) for x in range(1, q) for i in Dset] + [(0, 0)]
    ldl = []
    ldl.append(1)                                           # line at infinity: the point (0:1:0)
    for x0 in range(q): ldl.append(1 + sum(1 for x, y in pts if x == x0))
    for m in range(q):
        cnt = {}
        for x, y in pts:
            h = y ^ mul(m, x); cnt[h] = cnt.get(h, 0) + 1
        for h in range(q): ldl.append(cnt.get(h, 0))
    ld = np.array(ldl); s = len(pts) + 1
    print(f"  q=32 s={s} a={s/q:.3f} loads {dict((i, int(v)) for i, v in enumerate(np.bincount(ld)) if v)}: {fmt(thmA(q, s, ld, int(ld.max())))}")
