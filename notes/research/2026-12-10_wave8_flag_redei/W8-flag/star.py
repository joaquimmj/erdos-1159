"""Exact point-star layer on top of the flag model, for FIXED x (S-profile counts).
S-star of a point Y (profile a): the multiset of line-compositions (i,M) through Y; the parts M-{a}
 must partition the multiset x - e_a exactly, with a_i lines of type i.
Off-star of X (profile b): multiset of (i,M) through X, b_i of type i, the M's partition x exactly.
Variables sigma[a,star], tau[b,star] (nonneg int). Links:
  sum_star sigma[a,star] = x_a ;  sum_star sigma[a,star]*n_{i,M}(star) = m_M(a) w[i,M]
  sum_star tau[b,star]  = z_b ;  sum_star tau[b,star]*n_{i,M}(star) = u[i,M,b]
"""
import sys, time, itertools
from collections import Counter, defaultdict
from flag import Flag, tvec, TYPES

def partitions(target, parts_by_type, need, limit=2_000_000):
    """target: Counter of profiles; parts_by_type: {i: [(key, Counter part)]}; need: {i: count}.
    Return list of Counter{key: multiplicity}."""
    order = [(i, k, P) for i in sorted(parts_by_type) for (k, P) in parts_by_type[i]]
    res = []
    keys = list(target)
    def rec(idx, rem, need_left, cur):
        if len(res) > limit: raise RuntimeError('too many stars')
        if idx == len(order):
            if all(v == 0 for v in rem.values()) and all(v == 0 for v in need_left.values()):
                res.append(Counter(cur))
            return
        i, k, P = order[idx]
        # max copies
        mx = need_left[i]
        for p, c in P.items():
            mx = min(mx, rem.get(p, 0) // c)
        # if this is last part of type i, must use exactly need_left
        last_of_type = (idx + 1 == len(order)) or order[idx + 1][0] != i
        rng = [need_left[i]] if last_of_type else range(mx, -1, -1)
        for n in rng:
            if n > mx: continue
            for p, c in P.items(): rem[p] -= n * c
            need_left[i] -= n
            if n: cur[k] = n
            rec(idx + 1, rem, need_left, cur)
            if n: del cur[k]
            need_left[i] += n
            for p, c in P.items(): rem[p] += n * c
    rec(0, Counter(target), dict(need), {})
    return res

def add_stars(F, x):
    q = F.q
    S_stars, O_stars = {}, {}
    for a in F.Pin:
        if not x.get(a): 
            F.eq({F.X[a]: 1}, 0, ('xfix', a)); continue
        F.eq({F.X[a]: 1}, x[a], ('xfix', a))
        tgt = Counter(x); tgt[a] -= 1
        tgt = Counter({k: v for k, v in tgt.items() if v})
        pbt = {}
        for i in (2, 3, 4):
            if a[i-1] == 0: continue
            lst = []
            for (M, c) in F.Ms[i]:
                if a in M:
                    Ml = list(M); Ml.remove(a)
                    lst.append(((i, M), Counter(Ml)))
            pbt[i] = lst
            if not lst: pbt[i] = []
        need = {i: a[i-1] for i in pbt}
        if any(need[i] > 0 and not pbt[i] for i in pbt):
            st = []
        else:
            pbt = {i: l for i, l in pbt.items() if l}
            st = partitions(tgt, pbt, need)
        S_stars[a] = st
        sv = [F.var(('sig', a, k)) for k in range(len(st))]
        F.eq({v: 1 for v in sv}, x[a], ('sig0', a))
        link = defaultdict(lambda: defaultdict(int))
        for v, star in zip(sv, st):
            for key, n in star.items(): link[key][v] += n
        for i in (2, 3, 4):
            for (M, c) in F.Ms[i]:
                m = M.count(a)
                if not m: continue
                row = dict(link[(i, M)]); row[F.W[i, M]] = row.get(F.W[i, M], 0) - m
                F.eq(row, 0, ('siglink', a, i, M))
    for b in F.Pout:
        pbt = {}
        for i in TYPES:
            if b[i-1] == 0: continue
            pbt[i] = [((i, M), Counter(M)) for (M, c) in F.Ms[i] if (i, M, b) in F.U]
        need = {i: b[i-1] for i in pbt}
        if any(not l for l in pbt.values()):
            st = []
        else:
            st = partitions(Counter({k: v for k, v in x.items() if v}), pbt, need)
        O_stars[b] = st
        tv = [F.var(('tau', b, k)) for k in range(len(st))]
        F.eq({v: 1 for v in tv} or {F.Z[b]: 0}, 0, ('dummy',)) if False else None
        row = {v: 1 for v in tv}; row[F.Z[b]] = -1
        F.eq(row, 0, ('tau0', b))
        link = defaultdict(lambda: defaultdict(int))
        for v, star in zip(tv, st):
            for key, n in star.items(): link[key][v] += n
        for i in TYPES:
            for (M, c) in F.Ms[i]:
                if (i, M, b) not in F.U: continue
                row = dict(link[(i, M)]); row[F.U[i, M, b]] = row.get(F.U[i, M, b], 0) - 1
                F.eq(row, 0, ('taulink', b, i, M))
    return S_stars, O_stars

if __name__ == '__main__':
    q, s, t3 = map(int, sys.argv[1:4])
    t = tvec(q, s, t3)
    F = Flag(q, s, t)
    st, sol = F.solve(True, 120)
    print('flag', st)
    xs = {a: sol.get(('x', a), 0) for a in F.Pin}
    print('x', xs)
    S_st, O_st = add_stars(F, xs)
    print('S-stars', {a: len(v) for a, v in S_st.items()}, 'O-stars', {b: len(v) for b, v in O_st.items()}, 'size', F.size(), flush=True)
    st2, sol2 = F.solve(True, 600)
    print('star layer:', st2)
    if sol2:
        for k, v in sorted(sol2.items(), key=str):
            if k[0] in ('x', 'z', 'w'): print(k, v)
        for k, v in sorted(sol2.items(), key=str):
            if k[0] == 'sig': print(k, v, dict(S_st[k[1]][k[2]]))
        for k, v in sorted(sol2.items(), key=str):
            if k[0] == 'tau': print(k, v, dict(O_st[k[1]][k[2]]))
