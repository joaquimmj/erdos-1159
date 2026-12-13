import random, sys
from indep import setup, orbits
random.seed(1)
def test(p, r, s, t, e, trials=4):
    q, A, M, pw, pts, idx, norm, lines = data = setup(p, r)
    n=q-1; N=len(pts)
    H = [(pw[(e*s*k)%n], pw[(e*t*k)%n]) for k in range(n//e)]
    act = [[idx[norm((M[a][P[0]], M[b][P[1]], P[2]))] for P in pts] for (a,b) in H]
    oid,_ = orbits(q, M, pw, pts, idx, norm, s, t, e)
    for tr in range(trials):
        # start from a union of a few orbits + noise, then patch to blocking
        orbs = list(set(oid)); random.shuffle(orbs)
        S = {i for i in range(N) if oid[i] in orbs[:random.randint(1,6)]}
        S |= set(random.sample(range(N), random.randint(0, 2*q)))
        for L in lines:
            if not S.intersection(L): S.add(random.choice(L))
        S = sorted(S); Sset=set(S)
        loads = [len(Sset.intersection(L)) for L in lines]; C = max(loads); assert min(loads)>=1
        h=len(H); m=[0]*N
        for g in act:
            # P in hS  <=> h^{-1}P in S ; summing over all h same as counting images g(S)
            for i in S: m[g[i]]+=1
        inter = sum(len(Sset.intersection(g[i] for i in S)) for g in act)
        eta = 1 - inter/(h*len(S))
        Aset = {P for P in range(N) if m[P] > C*h/(C+1)}
        inv = all(set(g[i] for i in Aset)==Aset for g in act)
        maxA = max(len(Aset.intersection(L)) for L in lines)
        miss = sum(1 for L in lines if not Aset.intersection(L))
        bnd_c = (C+1)*(q+1)*eta*len(S)
        dSA = len(Sset-Aset); dAS=len(Aset-Sset)
        ok = inv and maxA<=C and miss<=bnd_c+1e-9 and dSA<=(C+1)*eta*len(S)+1e-9 and dAS<=(C+1)*eta*len(S)/C+1e-9
        print(f"q={q} H=({s},{t},{e}) |S|={len(S)} C={C} eta={eta:.3f} |A|={len(Aset)} inv={inv} maxA={maxA} miss={miss} bound={bnd_c:.1f} |S-A|={dSA} |A-S|={dAS} OK={ok}")
        # union identity with an H-invariant A0 (union of 2 orbits)
        A0 = {i for i in range(N) if oid[i] in orbs[:2]}
        T = Sset; Tp = T-A0; U = T|A0
        def eta_of(X):
            X=set(X); return 1 - sum(len(X.intersection(g[i] for i in X)) for g in act)/(h*len(X))
        lhs = eta_of(U); rhs = len(Tp)*eta_of(Tp)/(len(Tp)+len(A0)) if Tp else 0
        print(f"   union identity: {lhs:.6f} vs {rhs:.6f}")
test(13,1,1,4,1); test(3,2,1,4,1); test(3,3,1,5,1,3); test(3,3,1,4,2,2)
