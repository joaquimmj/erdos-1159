"""The 'order-0' Nullstellensatz dual over F_r for PG(2,q) with q == 0 mod r:
   E[W] = 1 if W is collinear (|W|<=2 counts as collinear) and |W| <= C, else 0  (E[empty] = 1).
Claim: E satisfies every degree-D NS dual equation  sum_{J subset L,|J|<=C} (-1)^|J| E[U u J] = 0 (mod r)
for |U| <= D-C, whenever D <= 2C-1 and C(q+1,j) == 0 mod r for 2<=j<=C (true for q=p prime, C<=p-1; q=9,27 & r=3, C<q).
E is PGL-invariant, so it suffices to check one U per PGL-orbit of collinear sets (unique orbit for |U|<=3) and all lines;
non-collinear U give E[U u J]=0 identically. We also show the equation for |U|=C fails (so the construction stops at D=2C)."""
import itertools
from plane import Plane
def E(P, W, C):
    W = list(W)
    if len(W) > C: return 0
    if len(W) <= 2: return 1
    L = P.lineset[P.join[(W[0], W[1])]]
    return 1 if all(w in L for w in W) else 0
def check(q, r, C):
    P = Plane(q)
    L0 = P.lines[0]
    res = {}
    for t in range(0, C + 1):
        U = tuple(L0[:t])
        bad = 0
        for L in P.lines:
            tot = 0
            for j in range(C + 1):
                for J in itertools.combinations(L, j):
                    W = set(U) | set(J)
                    # A-axiom zeros: C+1 collinear -> E=0 automatically since |W|>C or not collinear
                    tot += (-1) ** j * E(P, W, C)
            if tot % r: bad += 1
        res[t] = bad
    return res
for q, r in ((5, 5), (7, 7), (9, 3), (11, 11)):
    for C in (2, 3, 4):
        if C >= r and q == r: continue
        res = check(q, r, C)
        ok = all(res[t] == 0 for t in range(C))
        print(f'q={q:2d} over F_{r}: C={C}: violated lines per |U|=t (collinear U): {res}  -> dual valid for all D<=2C-1={2*C-1}: {ok}; fails at |U|=C: {res[C] > 0}')
