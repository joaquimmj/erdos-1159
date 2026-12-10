import json,itertools,sys
from collections import Counter
for p,f in [(5,'cap4_p5_my.json'),(7,'cap4_p7_my.json')]:
    d=json.load(open('../W4-steiner/'+f))
    sets=d if isinstance(d,list) else d.get('sets',d)
    def norm(v):
        v=[x%p for x in v]
        for k in range(3):
            if v[k]:
                inv=pow(v[k],p-2,p); return tuple((x*inv)%p for x in v)
    import importlib.util,sys
    sys.path.insert(0,'../W4-steiner'); from pg import build
    P,idx,Lines,_=build(p); N=len(P); q=p
    bad=0; Ds=[]; sm_ok=True
    for S in sets:
        S=set(S); s=len(S)
        l=[len(S&set(L)) for L in Lines]
        if min(l)<1 or max(l)>4: bad+=1
        t=Counter(l); D=t[2]+t[3]
        assert D==2*s*(q+1)-2*N-s*(s-1)//2
        Ds.append(D/q)
        # second moments
        inc=[[k for k,L in enumerate(Lines) if x in L] for x in range(N)]
        for i in range(1,5):
            for j in range(i,5):
                lhs=sum(sum(1 for k in inc[x] if l[k]==i)*sum(1 for k in inc[x] if l[k]==j) for x in range(N))
                if lhs!=t[i]*t[j]+(q*t[i] if i==j else 0): sm_ok=False
    print(p,len(sets),"invalid",bad,"D/q range",min(Ds),max(Ds),"2nd moments ok",sm_ok)
