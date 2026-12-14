"""Characteristic-3 calibration (q = 9, 27): N3 split of the dual load over G = F_q^2 = F_3^{2r} (F_3-cubes;
pencils = F_q-lines through 0), for the two-graph {(x, +-x^3)} u {V_inf}, Baer PG(2,3) and the Hermitian unital
(q = 9), vs unstructured greedy affine (0..C)-sets of the same size.
usage: nice -n 19 python3 run_char3.py OUTJSONL"""
import sys, json, itertools
import numpy as np


class GF3r:
    def __init__(self, r):
        self.r, self.q = r, 3 ** r
        q = self.q
        digs = np.array([[(a // 3 ** k) % 3 for k in range(r)] for a in range(q)])
        w = 3 ** np.arange(r)
        self.add = ((digs[:, None, :] + digs[None, :, :]) % 3) @ w
        self.neg = ((-digs) % 3) @ w
        # find a primitive polynomial by brute force instead of trusting the table
        for cand in itertools.product(range(3), repeat=r):
            if cand[0] == 0:
                continue
            exp = self._powers(list(cand))
            if exp is not None:
                break
        log = np.zeros(q, dtype=np.int64); log[exp] = np.arange(q - 1)
        mul = np.zeros((q, q), dtype=np.int64)
        A = np.arange(1, q)
        mul[1:, 1:] = exp[(log[A][:, None] + log[A][None, :]) % (q - 1)]
        self.mul = mul

    def _powers(self, red):
        r, q = self.r, self.q
        cur = [1] + [0] * (r - 1); out = []
        for e in range(q - 1):
            out.append(sum(c * 3 ** k for k, c in enumerate(cur)))
            top = cur[-1]; new = [0] + cur[:-1]
            cur = [(new[k] - top * red[k]) % 3 for k in range(r)]
        if len(set(out)) == q - 1 and cur == [1] + [0] * (r - 1):
            return np.array(out)
        return None

    def pw(self, x, e):
        y = 1
        for _ in range(e):
            y = int(self.mul[y, x])
        return y


def norm(F, v):
    a, b, c = v
    for t in (c, b, a):
        if t:
            it = [z for z in range(1, F.q) if F.mul[t, z] == 1][0]
            return (int(F.mul[a, it]), int(F.mul[b, it]), int(F.mul[c, it]))


def dual_load(F, S):
    q = F.q; h = np.zeros((q, q), dtype=np.int64); m = np.arange(q)
    for (x, y, z) in S:
        if z:
            iz = [t for t in range(1, F.q) if F.mul[z, t] == 1][0]
            x, y = F.mul[x, iz], F.mul[y, iz]
            b = F.add[y, F.neg[F.mul[m, x]]]        # b = y - m x
            h[m, b] += 1
        elif x:
            ix = [t for t in range(1, F.q) if F.mul[x, t] == 1][0]
            h[F.mul[y, ix], :] += 1                 # (x:y:0) on y = m x + b iff m = y/x
    return h


def all_loads(F, S):
    q = F.q
    pts = [(x, y, 1) for x in range(q) for y in range(q)] + [(1, y, 0) for y in range(q)] + [(0, 1, 0)]
    Sset = set(S); L = []
    lines = [(a, b, 1) for a in range(q) for b in range(q)] + [(1, b, 0) for b in range(q)] + [(0, 1, 0)]
    for l in lines:
        L.append(sum(1 for P in Sset if F.add[F.add[F.mul[l[0], P[0]], F.mul[l[1], P[1]]], F.mul[l[2], P[2]]] == 0))
    return np.array(L)


def fft3(arr, r, lead):
    sh = arr.shape[:lead] + (3,) * r
    return np.fft.fftn(arr.reshape(sh), axes=tuple(range(lead, lead + r)))


def n3_split(F, h):
    q = F.q; r = F.r; G = q * q
    f = h.astype(float) - h.mean(); v = float((f ** 2).mean())
    # full: h1 = (a, c); g(m, b) = f(m, b) f(m + a, b + c)
    Tf = 0.0
    for a in range(q):
        for c in range(q):
            g = f * f[F.add[np.arange(q), a]][:, F.add[np.arange(q), c]]
            # index (m, b) -> digits of m (r axes) then digits of b (r axes)
            X = np.fft.fftn(g.reshape((3,) * r + (3,) * r)[tuple([slice(None)] * (2 * r))])
            Tf += float((np.abs(X) ** 4).sum())
    Tf /= G
    # pencil part
    Tp = 0.0
    j = np.arange(q)
    dirs = [(1, t) for t in range(q)] + [(0, 1)]
    for (d1, d2) in dirs:
        for c in range(q):
            if d1 == 1:
                ms = j; bs = F.add[c, F.mul[j, d2]]
            else:
                ms = np.full(q, c); bs = j
            row = f[ms, bs]
            for k in range(q):
                gk = row * row[F.add[j, k]]
                X = np.fft.fftn(gk.reshape((3,) * r))
                Tp += float((np.abs(X) ** 4).sum()) / q
    Tp -= q * float((f ** 8).sum())
    nrm = lambda T: G * (T / G ** 4) / v ** 4
    return dict(N3=nrm(Tf), N3pen=nrm(Tp), N3rest=nrm(Tf - Tp), v=v)


def greedy(F, s, K, rng):
    q = F.q; m = np.arange(q)
    for _ in range(50):
        h = np.zeros((q, q), int); vert = np.zeros(q, int); ch = []
        for i in rng.permutation(q * q):
            x, y = divmod(int(i), q)
            b = F.add[y, F.neg[F.mul[m, x]]]
            if h[m, b].max() < K and vert[x] < K:
                h[m, b] += 1; vert[x] += 1; ch.append((x, y, 1))
                if len(ch) == s:
                    return ch
    return None


if __name__ == '__main__':
    out = open(sys.argv[1], 'a'); rng = np.random.default_rng(93)
    # sanity of the engine: digit-FFT reshape must equal a direct character sum at q = 9 on a random f (small check)
    # engine check: r = 1 (q = 3) must agree with the prime engine
    import gowers_engine as GE
    f0 = rng.integers(0, 4, (3, 3))
    a = n3_split(GF3r(1), f0); b = GE.n3_split(f0, 3)
    print('engine check q=3', a, b, flush=True)
    for r in (2, 3):
        F = GF3r(r); q = F.q
        sets = {}
        tg = set()
        for x in range(q):
            y = F.pw(x, 3)
            tg.add((x, y, 1)); tg.add((x, int(F.neg[y]), 1))
        tg.add((0, 1, 0)); sets['twograph'] = sorted(tg)
        if r == 2:
            sets['baer'] = sorted(set(norm(F, v) for v in itertools.product(range(3), repeat=3) if any(v)))
            pts = [(x, y, 1) for x in range(q) for y in range(q)] + [(1, y, 0) for y in range(q)] + [(0, 1, 0)]
            sets['unital'] = [P for P in pts if F.add[F.add[F.pw(P[0], 4), F.pw(P[1], 4)], F.pw(P[2], 4)] == 0]
        for name, S in sets.items():
            L = all_loads(F, S); K = int(L.max())
            res = n3_split(F, dual_load(F, S))
            out.write(json.dumps(dict(q=q, kind=name, s=len(S), minload=int(L.min()), cap=K, **res)) + '\n'); out.flush()
            print(q, name, len(S), 'loads', L.min(), K, res, flush=True)
            for t in range(5):
                T = greedy(F, len(S), K, rng)
                if T is None:
                    print(q, 'greedy fail'); continue
                rr = n3_split(F, dual_load(F, T))
                out.write(json.dumps(dict(q=q, kind='greedy_for_' + name, s=len(T), cap=K, **rr)) + '\n'); out.flush()
                print(q, ' greedy', len(T), rr, flush=True)
