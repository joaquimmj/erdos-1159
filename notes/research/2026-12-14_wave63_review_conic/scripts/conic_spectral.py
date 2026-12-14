"""Numerical probe of Lemma (1) of conic_mixing.md (external notes research/alteration, fc1a5e3).

For a point set R off the conic C = {(u^2:uv:v^2)} of PG(2,q), each P=(a:b:c) gives the
involution J_P = [[b,-a],[c,-b]] of P^1(F_q). For each determinant square class of size m,
T = (1/m) sum_P pi(J_P); we report ||T|| on mean-zero functions next to the random-matching
benchmark 2 sqrt(m-1)/m, and the exact pair-multiplicity max_{g != 1} #{(J1,J2): J1 J2 = g}
(claimed <= max line load of R), and for witnesses the chord count of A = S cap C against
the main term of (1).
Usage: python3 -B conic_spectral.py
"""
import sys, random, itertools
import numpy as np
from plane import PG

random.seed(7); np.random.seed(7)
WIT = '/home/user/erdos-1159/results/'
W32 = '/home/user/erdos-1159/notes/research/2026-12-12_wave32_mobius_helfgott/data/'


class Conic:
    def __init__(self, G):
        self.G = G; F = self.F = G.F; q = G.q
        self.P1 = [(x, 1) for x in range(q)] + [(1, 0)]
        self.p1idx = {}
        for i, (u, v) in enumerate(self.P1):
            self.p1idx[(u, v)] = i
        # points of C
        self.Cpts = []
        for (u, v) in self.P1:
            self.Cpts.append(G.idx[G.normalize((F.mul[u, u], F.mul[u, v], F.mul[v, v]))])
        self.onC = np.zeros(G.N, bool); self.onC[self.Cpts] = True

    def norm1(self, u, v):
        F = self.F
        if v:
            return self.p1idx[(F.mul[u, F.inv[v]], 1)]
        return self.p1idx[(1, 0)]

    def perm(self, P):
        F = self.F; a, b, c = (int(x) for x in self.G.P[P])
        out = []
        for (u, v) in self.P1:
            w = F.sub(F.mul[b, u], F.mul[a, v]); z = F.sub(F.mul[c, u], F.mul[b, v])
            out.append(self.norm1(w, z))
        return np.array(out)

    def det_class(self, P):
        F = self.F; a, b, c = (int(x) for x in self.G.P[P])
        d = F.sub(F.mul[a, c], F.mul[b, b])
        assert d != 0
        sq = {F.mul[x, x] for x in range(1, self.G.q)}
        return 0 if d in sq else 1


def mat_of(G, P):
    F = G.F; a, b, c = (int(x) for x in G.P[P])
    return (b, F.neg[a], c, F.neg[b])


def proj_norm(F, M):
    for x in M:
        if x:
            ix = F.inv[x]
            return tuple(int(F.mul[ix, y]) for y in M)


def mmul(F, A, B):
    a, b, c, d = A; e, f, g, h = B
    return (F.add[F.mul[a, e], F.mul[b, g]], F.add[F.mul[a, f], F.mul[b, h]],
            F.add[F.mul[c, e], F.mul[d, g]], F.add[F.mul[c, f], F.mul[d, h]])


def analyse(G, Cn, R, label, A=None, pairs=True):
    q = G.q; F = G.F
    R = [P for P in R if not Cn.onC[P]]
    maxload = int(G.I[:, R].sum(axis=1).max())
    res = []
    for cl in (0, 1):
        Rc = [P for P in R if Cn.det_class(P) == cl]
        m = len(Rc)
        if m < 2:
            continue
        T = np.zeros((q + 1, q + 1))
        for P in Rc:
            pi = Cn.perm(P)
            T[pi, np.arange(q + 1)] += 1.0
        T /= m
        assert np.allclose(T, T.T)
        ev = np.linalg.eigvalsh(T)
        # remove the constant eigenvalue 1 once
        evs = sorted(ev, key=lambda x: -x)
        k = int(np.argmin(abs(np.array(evs) - 1.0)))
        rest = np.delete(np.array(evs), k)
        nrm = float(max(abs(rest)))
        mult = None
        if pairs and m <= 400:
            cnt = {}
            Ms = [mat_of(G, P) for P in Rc]
            for i in range(m):
                for j in range(m):
                    if i != j:
                        g = proj_norm(F, mmul(F, Ms[i], Ms[j]))
                        cnt[g] = cnt.get(g, 0) + 1
            mult = max(cnt.values())
        res.append((cl, m, round(nrm, 4), round(2 * np.sqrt(m - 1) / m, 4), mult))
    line = f"{label:38s} q={q:4d} |R|={len(R):4d} maxload={maxload}  classes(cl,m,||T||,2sqrt(m-1)/m,maxpairs)={res}"
    if A is not None and len(A) >= 2:
        # chord identity: sum_P |A cap J_P A| over R against |R| a^2/(q+1)
        Aidx = [Cn.Cpts.index(P) for P in A]
        Aset = np.zeros(q + 1, bool); Aset[Aidx] = True
        tot = sum(int(Aset[Cn.perm(P)][Aset].sum()) for P in R)
        a = len(A)
        line += f"  a={a} sum|A^JA|={tot} main={len(R) * a * a / (q + 1):.1f} chord-lower 2a(a-1)-4D"
    print(line, flush=True)


def random_capset(G, size, cap):
    order = list(range(G.N)); random.shuffle(order)
    load = np.zeros(G.N, int); S = []
    for P in order:
        ls = np.nonzero(G.I[:, P])[0]
        if (load[ls] < cap).all():
            S.append(P); load[ls] += 1
            if len(S) == size:
                break
    return S


def read_set(G, path):
    S = []
    for l in open(path):
        l = l.strip()
        if not l or l[0] == '#':
            continue
        S.append(G.idx[G.normalize(tuple(int(x) % G.q for x in l.split()[:3]))])
    return S


def curve_points(G, f):
    return [i for i in range(G.N) if f(*[int(x) for x in G.P[i]]) % G.q == 0]


def best_conic_shift(G, S, trials=300):
    """random projectivities; keep the image of the conic with the largest |S cap C| (heuristic search)."""
    return None


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else 'all'
    for p in ((31, 61, 101, 151) if mode in ('all', 'primes') else ()):
        G = PG(p); Cn = Conic(G)
        R = random_capset(G, 2 * p, 4)
        analyse(G, Cn, R, 'random greedy (<=4/line), 2p pts', pairs=(p <= 61))
        R = curve_points(G, lambda x, y, z: x * x + 3 * y * y - 5 * z * z)
        analyse(G, Cn, R, "other conic x^2+3y^2-5z^2", pairs=(p <= 61))
        R = curve_points(G, lambda x, y, z: x * z - 2 * y * y)  # same pencil as C (xz - y^2)
        analyse(G, Cn, R, "pencil conic xz-2y^2", pairs=(p <= 61))
        R = curve_points(G, lambda x, y, z: y * y * z - x ** 3 - 7 * z ** 3)
        analyse(G, Cn, R, "elliptic cubic y^2z=x^3+7z^3", pairs=(p <= 61))
        R = curve_points(G, lambda x, y, z: y * z * z - x ** 3)
        analyse(G, Cn, R, "cuspidal cubic yz^2=x^3", pairs=(p <= 61))
        # necessity of the line condition: points of the polar line b = 0 (dihedral involutions)
        R = curve_points(G, lambda x, y, z: y)
        analyse(G, Cn, R, "(control, breaks cap) line y=0", pairs=False)
        R = curve_points(G, lambda x, y, z: x * y * (x - y) * (x + y)) if False else None
    if mode == 'primes':
        return
    # witnesses with a conic through 5 of their points (max |S cap C| over sampled conics is not searched)
    for (q, path, cap) in ((7, WIT + 'q7_cap4.txt', 4), (11, WIT + 'q11_cap4.txt', 4), (13, WIT + 'q13_cap5.txt', 5),
                           (17, WIT + 'q17_cap5.txt', 5), (19, WIT + 'q19_cap5.txt', 5)):
        G = PG(q); Cn = Conic(G)
        S = read_set(G, path)
        A = [P for P in S if Cn.onC[P]]
        analyse(G, Cn, S, f'witness {path.split("/")[-1]} off std conic', A=A)
    # characteristic 3 controls: the q = 27 (1..4)-set of wave 32 (index-based, same point order)
    import json
    G = PG(27); Cn = Conic(G)
    S = json.load(open(W32 + 'sets_q27.json'))[0]
    analyse(G, Cn, S, 'q=27 (1..4)-set (wave32 sets_q27)', A=[P for P in S if Cn.onC[P]], pairs=True)
    Rsub = curve_points(G, lambda x, y, z: 0) if False else None
    # subfield control at q = 27: points of PG(2,3) (rational over F_3) - J_P lie in PGL(2,3)
    sub = [i for i in range(G.N) if all(int(x) < 3 for x in G.P[i])]
    analyse(G, Cn, sub, 'q=27 control: PG(2,3) subplane points')
    G = PG(9); Cn = Conic(G)
    for k, S in enumerate(json.load(open(W32 + 'sets_q9.json'))[:3]):
        analyse(G, Cn, S, f'q=9 (1..4)-set #{k}', A=[P for P in S if Cn.onC[P]])


if __name__ == '__main__':
    main()
