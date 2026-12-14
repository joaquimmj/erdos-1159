"""Second (direct-subset) CNF encoding of 'a (1..4)-set S of PG(2,q) with pencil profile (sigma, a)
at O = (0:1:0)', plus cube generation for cube-and-conquer.

Variables: x_P (P in S) = point index + 1.  For every line L: OR(L) (load >= 1) and, for every
5-subset T of L, NOT AND(T) (load <= 4).  For a pencil line L and k in 1..4, a one-hot indicator
e_{L,k} with e_{L,k} -> load(L) = k (every (k+1)-subset forbidden, every (q+2-k)-subset hit) and
exactly one e_{L,k} per pencil line; for each k exactly a_k lines carry e_{L,k} (totalizer).

Symmetry breaking (as in W43 section 2): the three largest loads k0 >= k1 >= k2 go on x=0, x=1,
l_inf; (0,0),(0,1) in S if k0 - sigma >= 2; (1,0) in S if k1 - sigma >= 1.

Cubes (exhaustive by construction): (i) every placement of the remaining load multiset on the
q-2 lines x = c (c != 0,1), (ii) optionally, every choice of the remaining affine points of S on x=0.
"""
import itertools
from pysat.card import CardEnc, EncType
from pysat.formula import CNF
from plane import Plane


class Enc:
    def __init__(self, q, sigma, a, P=None, card=False):
        self.q, self.sigma, self.a = q, sigma, tuple(a)
        P = self.P = P or Plane(q)
        N = P.N
        cnf = self.cnf = CNF()
        self.top = N
        O = self.O = P.point((0, 1, 0))
        self.linf = P.line_of((0, 0, 1))
        self.x0 = P.line_of((1, 0, 0))
        self.x1 = P.line_of((1, 0, P.F.neg[1]))
        pencil = self.pencil = P.through[O]
        cnf.append([O + 1] if sigma else [-(O + 1)])
        for on in P.L:
            cnf.append([i + 1 for i in on])
            for T in itertools.combinations(on, 5):
                cnf.append([-(i + 1) for i in T])
        e = self.e = {}
        for j in pencil:
            for k in range(1, 5):
                self.top += 1
                e[(j, k)] = self.top
            on = P.L[j]
            for k in range(1, 5):
                v = e[(j, k)]
                if k + 1 <= len(on):
                    for T in itertools.combinations(on, k + 1):
                        cnf.append([-v] + [-(i + 1) for i in T])
                for T in itertools.combinations(on, q + 2 - k):
                    cnf.append([-v] + [i + 1 for i in T])
            cnf.append([e[(j, k)] for k in range(1, 5)])
            for k1, k2 in itertools.combinations(range(1, 5), 2):
                cnf.append([-e[(j, k1)], -e[(j, k2)]])
        loads = self.loads = sorted([k for k in range(1, 5) for _ in range(a[k - 1])], reverse=True)
        self.fixed = {self.x0: loads[0], self.x1: loads[1], self.linf: loads[2]}
        for j, k in self.fixed.items():
            cnf.append([e[(j, k)]])
        for k in range(1, 5):
            lits = [e[(j, k)] for j in pencil]
            enc = CardEnc.equals(lits, bound=a[k - 1], top_id=self.top, encoding=EncType.totalizer)
            self.top = max(self.top, enc.nv)
            cnf.extend(enc.clauses)
        if loads[0] - sigma >= 2:
            cnf.append([P.point((0, 0, 1)) + 1])
            cnf.append([P.point((0, 1, 1)) + 1])
        if loads[1] - sigma >= 1:
            cnf.append([P.point((1, 0, 1)) + 1])
        if card:
            s = sum((k + 1) * a[k] for k in range(4)) - q * sigma
            enc = CardEnc.equals(list(range(1, N + 1)), bound=s, top_id=self.top,
                                 encoding=EncType.totalizer)
            self.top = max(self.top, enc.nv)
            cnf.extend(enc.clauses)

    def cubes(self, points_x0=False):
        """Exhaustive list of cubes (lists of unit literals)."""
        P = self.P
        free = [j for j in self.pencil if j not in self.fixed]
        rest = list(self.loads[3:])
        # distinct placements of the multiset `rest` on the ordered list `free`
        plac = set(itertools.permutations(rest))
        out = []
        for pl in sorted(plac):
            cube = [self.e[(j, k)] for j, k in zip(free, pl)]
            out.append(cube)
        if points_x0:
            k0 = self.loads[0]
            known = []
            if k0 - self.sigma >= 2:
                known = [P.point((0, 0, 1)), P.point((0, 1, 1))]
            aff = [i for i in P.L[self.x0] if i != self.O and i not in known]
            need = k0 - self.sigma - len(known)
            new = []
            for c in out:
                for T in itertools.combinations(aff, need):
                    Ts = set(T)
                    new.append(c + [(i + 1) if i in Ts else -(i + 1) for i in aff])
            out = new
        return out


def frob_reduce(E, cubes):
    """Keep one cube per orbit of the Frobenius group <phi>, phi(x,y,z) = (x^p, y^p, z^p).
    phi is a collineation of PG(2,q) fixing O, the lines x=0, x=1, l_inf and the points
    (0,0), (0,1), (1,0); it permutes the lines x = c and maps solutions to solutions with the
    same profile, so a cube and its image are equisatisfiable (memo, Lemma F)."""
    P, F = E.P, E.P.F
    p, r = F.p, F.r
    if r == 1:
        return cubes

    def pw(a):
        b = 1
        for _ in range(p):
            b = F.mul[b][a]
        return b
    pt = {i: P.point(tuple(pw(c) for c in P.pts[i])) for i in range(P.N)}
    # line with coordinates (a,b,c) maps to (a^p,b^p,c^p); lines are indexed like points
    ln = pt
    lit = {}
    for i in range(P.N):
        lit[i + 1] = pt[i] + 1
    for (j, k), v in E.e.items():
        lit[v] = E.e[(ln[j], k)]

    def img(c):
        return tuple(sorted((lit[abs(u)] if u > 0 else -lit[abs(u)]) for u in c))
    seen, out = set(), []
    for c in cubes:
        key = tuple(sorted(c))
        if key in seen:
            continue
        orb, x = set(), key
        for _ in range(r):
            orb.add(x)
            x = img(x)
        seen |= orb
        out.append(list(key))
    return out
