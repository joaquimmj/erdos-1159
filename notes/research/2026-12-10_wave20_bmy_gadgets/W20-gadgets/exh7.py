import itertools,sys
from gsearch import load,fullines,sub,core,fails
from sympy import primerange
p=7; S=load(sys.argv[1],p); L=fullines(S,p)
Q=[q for q in primerange(11,140)][:24]
seen=set(); found={}
for k in range(7,11):
    c=0
    for T in itertools.combinations(S,k):
        K=tuple(core(list(T),S,p,L))
        if len(K)<7 or K in seen: continue
        seen.add(K)
        if fails(sub(S,p,list(K),L),p,Q): found.setdefault(len(K),K); c+=1
    print('k',k,'nonreal cores found',c,{a:len(b) for a,b in found.items()},flush=True)
