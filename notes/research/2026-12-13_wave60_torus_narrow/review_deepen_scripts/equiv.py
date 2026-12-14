import itertools
n=26
def setlog(t): return {(k%n,(t*k+o)%n) for k in range(n) for o in (0,13)}
def perm_images(S):
    out=[]
    for perm in itertools.permutations(range(3)):
        T=set()
        for a,b in S:
            v=(a,b,0); w=[v[perm[i]] for i in range(3)]
            T.add(((w[0]-w[2])%n,(w[1]-w[2])%n))
        out.append((perm,T))
    return out
for (s,t) in ((3,5),(2,7)):
    A=setlog(s); B=setlog(t); found=[]
    for perm,T in perm_images(A):
        for da in range(n):
            for db in range(n):
                if {((a+da)%n,(b+db)%n) for a,b in T}==B: found.append((perm,da,db))
    print(f"y=+-x^{s} -> y=+-x^{t} over F27 via monomial map:", found[:3])
