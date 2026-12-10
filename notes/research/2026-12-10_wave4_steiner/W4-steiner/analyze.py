import sys, json
from pg import build
from collections import Counter
p=int(sys.argv[1]); sols=json.load(open(sys.argv[2]))
P,idx,Lines,norm=build(p); N=len(P)
ptlines=[[] for _ in range(N)]
for j,L in enumerate(Lines):
    for i in L: ptlines[i].append(j)
stats=Counter()
for S in sols:
    Sset=set(S); s=len(S)
    load=[sum(1 for i in L if i in Sset) for L in Lines]
    t=Counter(load); D=t[2]+t[3]
    assert D==-(s*s-(4*p+5)*s+4*N)//2
    defect=[j for j in range(N) if load[j] in (2,3)]
    cov_in=all(any(load[j] in (2,3) for j in ptlines[i]) for i in S)
    cov_out=all(any(load[j] in (2,3) for j in ptlines[i]) for i in range(N) if i not in Sset)
    case = 'A(s=1)' if s%3==1 else ('B(s=q+1)' if (s-p-1)%3==0 else 'C')
    # concurrency of defect lines
    conc=max(sum(1 for j in ptlines[i] if load[j] in (2,3)) for i in range(N))
    pairs_on4=6*t[4]/(s*(s-1)/2)
    stats[(s,case,t[2],t[3],cov_in,cov_out,conc)]+=1
for k,v in sorted(stats.items()): print("s=%d case=%s t2=%d t3=%d D=%d D/q=%.2f coverS=%s coverOut=%s maxconc=%d  x%d"%(k[0],k[1],k[2],k[3],k[2]+k[3],(k[2]+k[3])/p,k[4],k[5],k[6],v))
