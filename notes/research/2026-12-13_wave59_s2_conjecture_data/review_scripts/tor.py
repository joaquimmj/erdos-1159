import sys; sys.argv=['x','../../../../notes/research/2026-12-12_wave25_nondesarguesian/witnesses/PG27_c4.txt']
exec(open('./stab.py').read())
g=next(g for g in auts if order(g)==26)
fix=[x for x in P if F.norm(matvec(g,x))==x]
print("fixed points of order-26 element:",fix)
ev=[]
for x in fix:
    y=matvec(g,x); k=next(i for i in range(3) if x[i]); ev.append(F.M[y[k]][F.I[x[k]]])
lg=[F.lg[e] for e in ev]; print("log eigenvalues mod 26:",lg)
# pattern: differences relative to third
for perm in itertools.permutations(range(3)):
    a,b,c=[lg[i] for i in perm]; print(perm, ((a-c)%26,(b-c)%26))
# pencil at each fixed vertex: loads of lines through vertex
for V in fix:
    Ls=[l for l in P if F.dot(l,V)==0]; print(V, "S on V:",V in Ss, sorted(Counter(ld[l] for l in Ls).items()))
def pattern(g):
    fix=[x for x in P if F.norm(matvec(g,x))==x]
    if len(fix)!=3: return None
    lg=[]
    for x in fix:
        y=matvec(g,x); k=next(i for i in range(3) if x[i]); lg.append(F.lg[F.M[y[k]][F.I[x[k]]]])
    return lg
def equiv13(lg):
    from math import gcd
    for u in range(26):
        if gcd(u,26)!=1: continue
        for c in range(26):
            if sorted(((u*x+c)%26) for x in lg)==[0,1,3]: return (u,c)
    return None
res=Counter()
for g in auts:
    if order(g)==26: res[equiv13(pattern(g)) is not None]+=1
print("order-26 elements equivalent to H_{1,3} generator:",res)
