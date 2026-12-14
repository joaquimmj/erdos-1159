"""deepen_families.py -- exact Gowers norms of the dual load for the known YES families
(deepen.md, Section 5).  Own GF(p^k) code; FFT Gowers engine over G = F_q^2 = F_p^{2k}.

Families:
  unital   : Hermitian unital {y^Q + y = x^{Q+1}} u {(0:1:0)} in PG(2,Q^2)
  baer     : Baer subplane PG(2,Q) in PG(2,Q^2)
  SA       : {(x,x^Q)} u {(x,nu x^Q)} u {(0:1:0)}, nu not a (Q-1)-th power (W33 construction A)
  triple   : {(x,c_i x^2), i=1,2,3}, c1+c2+c3=0, u {(0:1:0)}, q = 2^r (W33 construction B)
  twograph : {(x,+-x^3)} u {(0:1:0)}, q = 27 (control, memo.md value N3 = 4.0803)

usage: python3 deepen_families.py            (prints a table; d=3 everywhere, d=4/5 where cheap)
"""
import itertools, sys, time
import numpy as np


# ---------------------------------------------------------------- GF(p^k)
class GF:
    def __init__(self, p, k):
        self.p, self.k, self.q = p, k, p ** k
        q = self.q
        # find a primitive polynomial by brute force
        for coeffs in itertools.product(range(p), repeat=k):
            if coeffs[0] == 0:
                continue
            alog = self._powers(coeffs)
            if alog is not None:
                break
        self.alog = alog                         # alog[e] = int code of g^e
        self.log = np.full(q, -1, dtype=np.int64)
        for e, v in enumerate(alog):
            self.log[v] = e
        digits = np.array([[(x // p ** i) % p for i in range(k)] for x in range(q)])
        self.digits = digits
        pw = p ** np.arange(k)
        self.add = ((digits[:, None, :] + digits[None, :, :]) % p) @ pw
        self.neg = ((-digits) % p) @ pw
        L = self.log
        mul = np.zeros((q, q), dtype=np.int64)
        for x in range(1, q):
            for y in range(1, q):
                mul[x, y] = alog[(L[x] + L[y]) % (q - 1)]
        self.mul = mul

    def _powers(self, c):
        p, k, q = self.p, self.k, self.q
        v = [0] * k; v[0] = 1
        out = []
        for e in range(q - 1):
            val = sum(v[i] * p ** i for i in range(k))
            if e > 0 and val == 1:
                return None
            out.append(val)
            top = v[k - 1]
            v = [0] + v[:k - 1]
            v = [(v[i] - top * c[i]) % p for i in range(k)]
        if sum(v[i] * p ** i for i in range(k)) != 1:
            return None
        return np.array(out, dtype=np.int64)

    def pw(self, x, e):
        if x == 0:
            return 0 if e > 0 else 1
        return int(self.alog[(self.log[x] * e) % (self.q - 1)])


# ---------------------------------------------------------------- dual load
def dual_load(F, aff, inf_slopes):
    """h[m,b] = #affine points on y = m x + b  +  [(1:m:0) in S]."""
    q = F.q
    h = np.zeros((q, q), dtype=np.int64)
    for (x, y) in aff:
        for m in range(q):
            b = F.add[y, F.neg[F.mul[m, x]]]
            h[m, b] += 1
    for m in inf_slopes:
        h[m, :] += 1
    return h


def all_loads(F, aff, inf_slopes, vinf):
    """loads of all q^2+q+1 lines (for the (1..C) check)."""
    q = F.q
    h = dual_load(F, aff, inf_slopes).ravel().tolist()
    xs = {}
    for (x, y) in aff:
        xs[x] = xs.get(x, 0) + 1
    h += [xs.get(c, 0) + (1 if vinf else 0) for c in range(q)]       # vertical lines x = c
    h.append(len(inf_slopes) + (1 if vinf else 0))                    # line at infinity
    return min(h), max(h)


# ---------------------------------------------------------------- Gowers engine
def to_grid(F, h):
    """h on G = F_q x F_q -> array on F_p^{2k} (axes = digits of m then of b)."""
    p, k = F.p, F.k
    arr = np.zeros((p,) * (2 * k))
    for m in range(F.q):
        dm = tuple(F.digits[m])
        for b in range(F.q):
            arr[dm + tuple(F.digits[b])] = h[m, b]
    return arr


def u2_4(f):
    fh = np.fft.fftn(f) / f.size
    return float(np.sum(np.abs(fh) ** 4))


def gowers(f, d):
    """||f||_{U^d}^{2^d} for real f on F_p^n (array), exact by FFT."""
    shape = f.shape
    shifts = list(itertools.product(*[range(s) for s in shape]))
    if d == 2:
        return u2_4(f)
    tot = 0.0
    if d == 3:
        for h in shifts:
            tot += u2_4(f * np.roll(f, h, axis=tuple(range(f.ndim))))
        return tot / f.size
    if d == 4:
        for h1 in shifts:
            g = f * np.roll(f, h1, axis=tuple(range(f.ndim)))
            for h2 in shifts:
                tot += u2_4(g * np.roll(g, h2, axis=tuple(range(f.ndim))))
        return tot / f.size ** 2
    if d == 5:
        for h1 in shifts:
            g = f * np.roll(f, h1, axis=tuple(range(f.ndim)))
            for h2 in shifts:
                g2 = g * np.roll(g, h2, axis=tuple(range(f.ndim)))
                for h3 in shifts:
                    tot += u2_4(g2 * np.roll(g2, h3, axis=tuple(range(f.ndim))))
        return tot / f.size ** 3
    raise ValueError


# ---------------------------------------------------------------- families
def fam_unital(Q):
    F = GF(Q, 2)                      # Q prime here
    q = F.q
    aff = [(x, y) for x in range(q) for y in range(q)
           if F.add[F.pw(y, Q), y] == F.pw(x, Q + 1)]
    assert len(aff) == Q ** 3
    return F, aff, [], True


def fam_baer(Q):
    F = GF(Q, 2)
    sub = [x for x in range(F.q) if F.pw(x, Q) == x]           # F_Q inside F_{Q^2}
    aff = [(x, y) for x in sub for y in sub]
    return F, aff, sub, True


def fam_SA(p, r, Qe):
    F = GF(p, r)
    q = F.q
    Q = Qe
    powers = {F.pw(x, Q - 1) for x in range(1, q)}
    nu = next(x for x in range(1, q) if x not in powers)
    aff = [(x, F.pw(x, Q)) for x in range(q)] + [(x, F.mul[nu, F.pw(x, Q)]) for x in range(1, q)]
    return F, aff, [], True


def fam_triple(r):
    F = GF(2, r)
    c1, c2 = 1, F.alog[1]
    c3 = F.add[c1, c2]
    aff = []
    seen = set()
    for c in (c1, c2, c3):
        for x in range(F.q):
            P = (x, int(F.mul[c, F.mul[x, x]]))
            if P not in seen:
                seen.add(P); aff.append(P)
    return F, aff, [], True


def fam_twograph27():
    F = GF(3, 3)
    seen, aff = set(), []
    for x in range(F.q):
        for s in (1, -1):
            y = F.pw(x, 3) if s == 1 else int(F.neg[F.pw(x, 3)])
            if (x, y) not in seen:
                seen.add((x, y)); aff.append((x, y))
    return F, aff, [], True


def report(name, fam, ds):
    t0 = time.time()
    F, aff, infs, vinf = fam
    lo, hi = all_loads(F, aff, infs, vinf)
    h = dual_load(F, aff, infs).astype(float)
    f = h - h.mean()
    v = float(np.mean(f ** 2))
    grid = to_grid(F, f)
    G = grid.size
    out = []
    for d in ds:
        val = gowers(grid, d)
        N = G * val / v ** (2 ** (d - 1))
        rho = (N / G) ** (1.0 / 2 ** d)
        out.append((d, val, N, rho))
    s = f"{name:18s} q={F.q:4d} |S|={len(aff) + len(infs) + (1 if vinf else 0):5d} loads=[{lo}..{hi}] v={v:.5f}"
    for (d, val, N, rho) in out:
        s += f" | d={d}: ||f||^{2**d}={val:.6g} N={N:.5g} rho={rho:.4f}"
    print(s + f"  ({time.time() - t0:.1f}s)", flush=True)
    return F, aff, f


if __name__ == "__main__":
    # unital: also check the closed form f = 1 - Q*[N(m) + Tr(b) = 0]
    for Q, ds in ((3, (3, 4, 5)), (5, (3, 4)), (7, (3,))):
        F, aff, f = report(f"unital Q={Q}", fam_unital(Q), ds)
        q = F.q
        Nm = np.array([F.pw(m, Q + 1) for m in range(q)])
        Trb = np.array([F.add[F.pw(b, Q), b] for b in range(q)])
        phi0 = np.array([[F.add[Nm[m], Trb[b]] == 0 for b in range(q)] for m in range(q)])
        g = 1.0 - Q * phi0
        print(f"   closed form f = 1 - Q[N(m)+Tr(b)=0]: max err {np.max(np.abs(g - f)):.2e}")
    for Q, ds in ((3, (3, 4, 5)), (5, (3, 4)), (7, (3,))):
        report(f"Baer Q={Q}", fam_baer(Q), ds)
    report("twograph (control)", fam_twograph27(), (3,))
    for (p, r, Qe, ds) in ((5, 2, 5, (3, 4)), (5, 3, 5, (3,)), (3, 4, 3, (3,))):
        report(f"S_A p={p} r={r} Q={Qe}", fam_SA(p, r, Qe), ds)
    for r, ds in ((4, (3, 4)), (5, (3,)), (6, (3,)), (7, (3,))):
        report(f"trace triple r={r}", fam_triple(r), ds)
