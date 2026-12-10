import numpy as np, itertools, cvxpy as cp, sys, time, pickle
from level2 import Level2

def line_local(L2, cap=4):
    pl, ty = L2.pl, L2.ty
    L0 = sorted(pl.lines[0])
    cons = []  # list of (dict type->coef, kind) kind 'eq' or 'ge'
    # one A per size (3-transitive)
    for k in range(0, 4):
        A = L0[:k]
        rest = [z for z in L0 if z not in A]
        coef = {}
        for m in range(0, cap - k + 1):
            for C in itertools.combinations(rest, m):
                t = ty(frozenset(A) | frozenset(C))
                coef[t] = coef.get(t, 0) + (-1) ** m
        cons.append((coef, 'eq' if k == 0 else 'ge'))
    # 4-sets on the line: types
    ctypes = set(ty(frozenset(C)) for C in itertools.combinations(L0, 4))
    return cons, ctypes

def sa_constraints(L2, ctypes):
    pl, ty = L2.pl, L2.ty
    L0 = sorted(pl.lines[0])
    reps = {}
    for C in itertools.combinations(L0, 4):
        reps.setdefault(ty(frozenset(C)), frozenset(C))
    # T31 and Q reps
    a, b, c = L0[:3]
    off = next(x for x in range(pl.N) if x not in pl.lines[0])
    reps[ty(frozenset([a, b, c, off]))] = frozenset([a, b, c, off])
    f = next(f for f in itertools.combinations(range(pl.N), 4) if ty(frozenset(f)) == (4, 'Q'))
    reps[(4, 'Q')] = frozenset(f)
    cons = []
    for t, B in reps.items():
        for r in range(0, 5):
            for T in itertools.combinations(sorted(B), r):
                rest = [z for z in B if z not in T]
                coef = {}
                for m in range(len(rest) + 1):
                    for C in itertools.combinations(rest, m):
                        tt = ty(frozenset(T) | frozenset(C))
                        coef[tt] = coef.get(tt, 0) + (-1) ** m
                cons.append(coef)
    return cons

def build(p, cap=4):
    L2 = Level2(p, verbose=False)
    ll, ctypes = line_local(L2, cap)
    sa = sa_constraints(L2, ctypes)
    alltypes = sorted(set(L2.types) | set(t for c, _ in ll for t in c) | set(t for c in sa for t in c), key=str)
    return L2, ll, sa, alltypes

def solve(p, sense='min', extra=None, cap=4, data=None, solver='CLARABEL'):
    L2, ll, sa, alltypes = data if data else build(p, cap)
    idx = {t: i for i, t in enumerate(alltypes)}
    y = cp.Variable(len(alltypes))
    cons = [y[idx[(0,)]] == 1, y >= 0]
    def lin(coef): return sum(c * y[idx[t]] for t, c in coef.items())
    for coef, kind in ll:
        cons.append(lin(coef) == 0 if kind == 'eq' else lin(coef) >= 0)
    for coef in sa: cons.append(lin(coef) >= 0)
    Lc = sum(y[idx[t]] * Li for t, Li in zip(L2.types, L2.L))
    Ls = (Lc + Lc.T) / 2
    cons.append(Ls >> 0)
    if extra: cons += extra(y, idx, L2)
    N = L2.pl.N
    obj = cp.Minimize(N * y[idx[(1,)]]) if sense == 'min' else cp.Maximize(N * y[idx[(1,)]])
    pr = cp.Problem(obj, cons)
    pr.solve(solver=solver)
    return pr.status, pr.value, {t: y.value[idx[t]] for t in alltypes} if y.value is not None else None

if __name__ == '__main__':
    for p in map(int, sys.argv[1:]):
        t0 = time.time()
        data = build(p)
        print(p, 'd', data[0].d, 'ntypes', len(data[3]), time.time() - t0)
        for s in ['min', 'max']:
            st, v, yv = solve(p, s, data=data)
            print(' ', s, st, v)
