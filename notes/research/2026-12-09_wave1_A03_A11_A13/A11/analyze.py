import sys, ast
from pg import inc
from collections import Counter
def analyze(p,S):
    P,L=inc(p); N=len(P); Sset=set(S); s=len(S)
    x=[len(Sset.intersection(l)) for l in L]
    t=Counter(x); k=s-p-1
    D=[j for j in range(N) if x[j] in (2,3)]
    # point incidence with D
    dD=[0]*N; sig=[0]*N
    for j in D:
        for i in L[j]: dD[i]+=1; sig[i]=(sig[i]+x[j]-1)%3
    ok=all((sig[i]-(k+p*(i in Sset)))%3==0 for i in range(N))
    case = 'i' if k%3==0 else ('ii' if (k+p)%3==0 else 'iii')
    nonS_dD=Counter(dD[i] for i in range(N) if i not in Sset)
    S_dD=Counter(dD[i] for i in Sset)
    return dict(p=p,s=s,t=dict(sorted(t.items())),k=k,case=case,D=len(D),mod3ok=ok,nonS_d=dict(sorted(nonS_dD.items())),S_d=dict(sorted(S_dD.items())))
if __name__=="__main__":
    p=int(sys.argv[1])
    for line in open(sys.argv[2]):
        print(analyze(p,ast.literal_eval(line)))
