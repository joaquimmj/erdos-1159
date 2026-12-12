import json,sys
from collections import Counter
W='scratch/atk/W19-charfilter/'
def field(q,p,mod):  # mod: low->high monic
    h=len(mod)-1
    def vec(a): return [(a//p**i)%p for i in range(h)]
    def num(v): return sum(c*p**i for i,c in enumerate(v))
    def mul(a,b):
        A,B=vec(a),vec(b);C=[0]*(2*h)
        for i in range(h):
            for j in range(h): C[i+j]+=A[i]*B[j]
        for d in range(2*h-1,h-1,-1):
            c=C[d]%p
            for i in range(h+1): C[d-h+i]-=c*mod[i]
        return num([x%p for x in C[:h]])
    def add(a,b): return num([(x+y)%p for x,y in zip(vec(a),vec(b))])
    M=[[mul(a,b) for b in range(q)] for a in range(q)]
    A=[[add(a,b) for b in range(q)] for a in range(q)]
    # field check
    for a in range(1,q): assert sorted(M[a])==list(range(q))
    return A,M
def pg(q,p,mod):
    A,M=field(q,p,mod)
    P=[(x,y,1) for x in range(q) for y in range(q)]+[(x,1,0) for x in range(q)]+[(1,0,0)]
    L=[]
    for u in P:
        L.append([i for i,v in enumerate(P) if A[A[M[u[0]][v[0]]][M[u[1]][v[1]]]][M[u[2]][v[2]]]==0])
    return P,L,A,M
for q,p,mod in [(9,3,[2,2,1]),(27,3,[1,2,0,1]),(8,2,[1,1,0,1]),(16,2,[1,1,0,0,1])]:
    P,L,A,M=pg(q,p,mod)
    assert all(len(l)==q+1 for l in L)
    sets=json.load(open(W+'sets_q%d.json'%q))
    for S in sets:
        Ss=set(S); ld=[len(Ss.intersection(l)) for l in L]
        c=Counter(ld)
        # minimality: each point has a tangent line
        minimal=all(any(len(Ss.intersection(l))==1 for l in L if x in l) for x in S)
        extra=''
        if q==27:
            inv=[None]+[next(b for b in range(q) if M[a][b]==1) for a in range(1,q)]
            def norm(v):
                for i in (2,1,0):
                    if v[i]: iv=inv[v[i]]; return tuple(M[iv][c] for c in v)
            idx={v:i for i,v in enumerate(P)}
            fr=lambda x:M[M[x][x]][x]
            img={idx[norm(tuple(fr(c) for c in P[i]))] for i in S}
            extra='frob-invariant=%s'%(img==Ss)
        print(q,len(S),sorted(c.items()),'minimal',minimal,extra)
