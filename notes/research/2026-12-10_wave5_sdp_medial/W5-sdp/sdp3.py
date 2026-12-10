import numpy as np, itertools, cvxpy as cp, sys, time
from level2 import Level2
from canon import Canon
from permalg import PermAlgebra
from plane import stabilizer_perms
from algebra import blockdiag

class Model:
    def __init__(self, p, cap=4, pair_anchor=True, triple_anchor=False, line_point=True, verbose=True):
        t0 = time.time()
        self.p, self.cap = p, cap
        self.L2 = L2 = Level2(p, verbose=False)
        self.pl = pl = L2.pl
        self.cn = cn = Canon(pl)
        self.N = pl.N
        self.types = {}
        self.lin_ge, self.lin_eq, self.psd = [], [], []
        T = lambda S: self.t(S)
        # M2
        self.psd.append(('M2', [{T(x | y): 1} for (x, y) in L2.reps], L2.L, blockdiag(L2.P, L2.sizes)))
        if verbose: print('M2 d', L2.d, time.time() - t0)
        a, b = 0, 1
        Gab = L2.Gab
        Hab = Gab[(Gab[:, a] == a)]
        W = [frozenset()] + [frozenset([u]) for u in range(self.N)]
        if pair_anchor:
            A = PermAlgebra(Hab, W)
            self._pairalg = A
            Us = blockdiag(A.P, A.sizes)
            for sig in itertools.product([0, 1], repeat=2):
                ents = [self.loc_entry([a, b], sig, x | y) for (x, y) in A.orbitals]
                self.psd.append(('pair%s' % (sig,), ents, A.L, Us))
            if verbose: print('pair anchor d', A.d, time.time() - t0)
        if triple_anchor:
            L0 = sorted(pl.lines[pl.lineAB(a, b)])
            c_col = next(x for x in L0 if x not in (a, b))
            c_tri = next(x for x in range(self.N) if pl.det3(a, b, x) != 0)
            for c in [c_col, c_tri]:
                Hc = Hab[Hab[:, c] == c]
                A = PermAlgebra(Hc, W)
                Us = blockdiag(A.P, A.sizes)
                for sig in itertools.product([0, 1], repeat=3):
                    ents = [self.loc_entry([a, b, c], sig, x | y) for (x, y) in A.orbitals]
                    self.psd.append(('triple%s%s' % (c, sig), ents, A.L, Us))
                if verbose: print('triple anchor d', A.d, len(Hc), time.time() - t0)
        # line-local
        L0 = sorted(pl.lines[0])
        seenA = set()
        for k in range(0, cap + 1):
            for A_ in itertools.combinations(L0, k):
                key = T(A_)
                if key in seenA: continue
                seenA.add(key)
                e = self.excl(A_, [z for z in L0 if z not in A_])
                (self.lin_eq if k == 0 else self.lin_ge).append(e)
        if line_point:
            off = next(x for x in range(self.N) if x not in pl.lines[0])
            seen = set()
            for k in range(0, cap + 1):
                for A_ in itertools.combinations(L0, k):
                    key = T(set(A_) | {off})
                    if key in seen: continue
                    seen.add(key)
                    rest = [z for z in L0 if z not in A_]
                    e1 = self.excl(list(A_) + [off], rest)  # x_off=1, S cap L = A
                    e0 = self.add(self.excl(A_, rest), e1, -1)
                    self.lin_ge.append(e1)
                    (self.lin_eq if k == 0 else self.lin_ge).append(e0)
        # SA on every type rep: P(S cap B = T) >= 0
        reps = dict(self.types)
        for ty, B in reps.items():
            B = sorted(B)
            for r in range(len(B) + 1):
                for Tt in itertools.combinations(B, r):
                    self.lin_ge.append(self.excl(Tt, [z for z in B if z not in Tt], maxsize=99))
        if verbose: print('types', len(self.types), 'lin', len(self.lin_ge), len(self.lin_eq), time.time() - t0)

    def t(self, S):
        S = frozenset(S)
        # zero if 5 collinear (cap)
        key = self.cn(S)
        if key not in self.types: self.types[key] = S
        return key

    def is_zero(self, S):
        """y_S = 0 forced if S contains cap+1 collinear points"""
        S = sorted(S)
        if len(S) <= self.cap: return False
        pl = self.pl
        for u, v in itertools.combinations(S, 2):
            l = pl.lines[pl.lineAB(u, v)]
            if sum(1 for x in S if x in l) > self.cap: return True
        return False

    def term(self, S):
        if self.is_zero(S): return {}
        return {self.t(S): 1}

    @staticmethod
    def add(e1, e2, c=1):
        e = dict(e1)
        for k, v in e2.items(): e[k] = e.get(k, 0) + c * v
        return {k: v for k, v in e.items() if v != 0}

    def excl(self, A, rest, maxsize=None):
        """P(A subset S, S cap rest = empty) = sum_{C subset rest} (-1)^|C| y_{A u C}; terms with zero y skipped,
        truncated at |A u C| <= cap if rest is a full line (zero beyond)."""
        e = {}
        A = list(A)
        mx = len(rest) if maxsize else max(0, self.cap - 0)
        for m in range(0, len(rest) + 1):
            any_nonzero = False
            for C in itertools.combinations(rest, m):
                S = A + list(C)
                if self.is_zero(S): continue
                any_nonzero = True
                for k, v in self.term(S).items(): e[k] = e.get(k, 0) + (-1) ** m * v
            if not any_nonzero and not maxsize: break
        return {k: v for k, v in e.items() if v != 0}

    def loc_entry(self, R, sig, U):
        R1 = [r for r, s in zip(R, sig) if s == 1]
        R0 = [r for r, s in zip(R, sig) if s == 0]
        e = {}
        for m in range(len(R0) + 1):
            for C in itertools.combinations(R0, m):
                S = set(R1) | set(C) | set(U)
                for k, v in self.term(S).items(): e[k] = e.get(k, 0) + (-1) ** m * v
        return e

    def solve(self, objective='min_s', solver='CLARABEL', extra=None, verbose=False):
        tl = list(self.types)
        idx = {t: i for i, t in enumerate(tl)}
        y = cp.Variable(len(tl))
        lin = lambda e: sum(c * y[idx[k]] for k, c in e.items()) if e else 0
        cons = [y[idx[self.cn(frozenset())]] == 1, y >= 0]
        cons += [lin(e) >= 0 for e in self.lin_ge if e]
        cons += [lin(e) == 0 for e in self.lin_eq if e]
        self.blocks = []
        for name, ents, Ls in self.psd:
            F = {}
            for e, Li in zip(ents, Ls):
                for k, c in e.items():
                    F[k] = F.get(k, 0) + c * Li
            F = {k: (v + v.T) / 2 for k, v in F.items()}
            self.blocks.append((name, F))
            Mx = sum(y[idx[k]] * v for k, v in F.items())
            cons.append(Mx >> 0)
        if extra: cons += extra(y, idx, self)
        s = self.N * y[idx[self.cn(frozenset([0]))]]
        obj = {'min_s': cp.Minimize(s), 'max_s': cp.Maximize(s), 'feas': cp.Minimize(0)}[objective]
        pr = cp.Problem(obj, cons)
        pr.solve(solver=solver, verbose=verbose)
        self.y = y; self.idx = idx; self.prob = pr
        return pr.status, pr.value

if __name__ == '__main__':
    tri = '--tri' in sys.argv
    for p in [int(a) for a in sys.argv[1:] if a.isdigit()]:
        m = Model(p, triple_anchor=tri)
        for o in ['min_s', 'max_s']:
            print(p, o, m.solve(o))
