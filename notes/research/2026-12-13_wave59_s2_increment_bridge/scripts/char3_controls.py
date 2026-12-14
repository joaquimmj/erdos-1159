"""N4: q = 9 and q = 27 controls for the bridge.
q = 9: Singer model of PG(2,9) (N = 91 = 7*13); all unions of cosets of the subgroups of order 7 and 13
that are (1..4)-sets (expected: Baer subplanes, unitals).
q = 27: N = 757 is prime (no proper Singer subgroup); the two-graph set {y = c1 x^3} u {y = c2 x^3} u {(1:0:0),(0:1:0)}
is a (1..4)-set for suitable c1, c2; its H_{1,3}-energy is 1 and its load colouring is exactly H_{1,3}-invariant."""
import itertools, numpy as np
from ff import Plane
out = []
def pr(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.append(s)

def singer_labels(P):
    q = P.q; A, M = P.ADD, P.MUL
    N3 = q ** 3 - 1
    rng = np.random.default_rng(3)
    def mul(a, b, c):
        r = [0] * 5
        for i in range(3):
            for j in range(3):
                r[i + j] = A[r[i + j], M[a[i], b[j]]]
        for k in (4, 3):
            t = r[k]; r[k] = 0
            for i in range(3): r[k - 3 + i] = A[r[k - 3 + i], M[t, c[i]]]
        return r[:3]
    while True:
        c = [int(v) for v in rng.integers(0, q, 3)]
        if c[0] == 0: continue
        x = [0, 1, 0]; cur = [1, 0, 0]; order = None
        for k in range(1, N3 + 1):
            cur = mul(cur, x, c)
            if cur == [1, 0, 0]: order = k; break
        if order == N3: break
    # companion matrix acting on coefficient vectors: v -> x*v
    N = q * q + q + 1
    v = [1, 0, 0]; lab = []
    for k in range(N):
        lab.append(P.pidx[P.norm(tuple(int(t) for t in v))]); v = mul(v, [0, 1, 0], c)
    assert len(set(lab)) == N
    return np.array(lab)

# ---------- q = 9
P = Plane(9); N = P.N
lab = singer_labels(P)                      # lab[k] = point index of x^k
pos = np.empty(N, dtype=np.int64); pos[lab] = np.arange(N)
pr('q=9: N=%d = 7*13' % N)
for order in (7, 13):
    step = N // order
    cos = [lab[(np.arange(0, N, step) + r) % N] for r in range(step)]   # cosets of the order-`order` subgroup
    found = {}
    for k in range(1, step + 1):
        if k * order > 40: break
        for comb in itertools.combinations(range(step), k):
            S = np.concatenate([cos[i] for i in comb])
            L = P.loads(S)
            if L.min() >= 1 and L.max() <= 4:
                key = (len(S), tuple(np.bincount(L, minlength=5)[1:]))
                found[key] = found.get(key, 0) + 1
    pr('  Singer subgroup of order %d (index %d): (1..4)-unions of cosets by (|S|, load histogram 1..4): %s' % (order, step, found))

# ---------- q = 27
P = Plane(27); N = P.N
pr('q=27: N=%d (prime: %s)' % (N, all(N % d for d in range(2, 28))))
g = P.g; POW, LOG, MUL = P.POW, P.LOG, P.MUL
cube = lambda x: MUL[MUL[x, x], x]
best = None
for e1 in range(26):
    for e2 in range(e1 + 1, 26):
        c1, c2 = POW[e1], POW[e2]
        S = [P.pidx[(x, int(MUL[c, cube(x)]), 1)] for c in (c1, c2) for x in range(1, 27)]
        S += [P.pidx[(1, 0, 0)], P.pidx[(0, 1, 0)]]
        L = P.loads(S)
        if L.min() >= 1 and L.max() <= 4:
            best = (e1, e2, S, L); break
    if best: break
e1, e2, S, L = best
pr('  two-graph set: c1 = g^%d, c2 = g^%d, |S| = %d, load histogram %s' % (e1, e2, len(S), np.bincount(L, minlength=5).tolist()))
# H_{1,3}: diag(a, a^3, 1); energy and load-colouring invariance
s = np.zeros(N, dtype=bool); s[S] = True
for (sx, ty) in ((1, 3), (1, 2), (1, 5), (2, 3)):
    ovs = []; mism = 0; tot = 0
    for k in range(26):
        a = POW[k]
        pm = P.diag_perm((a, POW[(LOG[a] * ty // sx) % 26] if sx == 1 else POW[(k * ty) % 26], 1))
        if sx != 1:
            pm = P.diag_perm((POW[(k * sx) % 26], POW[(k * ty) % 26], 1))
        ovs.append(int(s[pm[S]].sum()))
        lm = P.diag_perm((POW[(k * sx) % 26], POW[(k * ty) % 26], 1), on_lines=True)
        mism += int((L != L[lm]).sum()); tot += N
    E = np.mean(ovs) / len(S)
    pr('  H_{%d,%d} (order %d): E_H(S) = %.4f ; fraction of (line, h) pairs with L(l) != L(h l) = %.4f' % (sx, ty, 26 // np.gcd(26, np.gcd(sx, ty)) if True else 0, E, mism / tot))
# Singer: N prime, so every nontrivial Singer element generates the whole Singer group
lab = singer_labels(P)
ss = s[lab].astype(float)
ac = np.rint(np.fft.ifft(np.abs(np.fft.fft(ss)) ** 2).real)
pr('  Singer group (cyclic of prime order 757): max_{g != 1} |S cap gS| = %d of %d (E_H = %.4f for the only proper H... none; full group E = %.4f)' % (
    ac[1:].max(), len(S), 0.0, ac.sum() / N / len(S)))
open('../out/char3_controls.txt', 'w').write('\n'.join(out) + '\n')
