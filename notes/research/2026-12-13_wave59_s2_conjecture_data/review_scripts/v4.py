import re
from collections import Counter
src="../../../../notes/research/2026-12-12_wave34_c3_direction_load_tradeoff/out/dlt_free_small.txt"
best={}
for line in open(src):
    m=re.match(r"p=(\d+) C=(\d+) k=(\d+).*SAT.*f=\[([^\]]*)\]",line)
    if not m or "UNSAT" in line: continue
    p,C,k=map(int,m.groups()[:3]); f=list(map(int,m.group(4).split(",")))
    cap=0;bij=[]
    for s in range(p):
        L=Counter((f[a]-s*a)%p for a in range(p)); cap=max(cap,max(L.values()))
        if len(L)==p: bij.append(s)
    K=len(bij)
    # Lemma 2: power sums vanish for 1<=j<K for all slopes; min #nontangent lines over determined slopes >= K+1
    ps_ok=all(sum(pow((f[a]-s*a)%p,j,p) for a in range(p))%p==0 for s in range(p) for j in range(1,K))
    mins=min([sum(1 for b in range(p) if Counter((f[a]-s*a)%p for a in range(p))[b]!=1) for s in range(p) if s not in bij] or [99])
    best[(p,C)]=max(best.get((p,C),0),K)
    print(p,C,"claimed k",k,"actual",K,"cap",cap,"<=C",cap<=C,"powersums0",ps_ok,"min nontangent",mins,">=K+1",mins>=K+1)
print(sorted(best.items()))
