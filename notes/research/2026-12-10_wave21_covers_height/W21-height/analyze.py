import sys, math, itertools, time, json
from geom import *
from construct import *
from sympy import factorint, primerange
def small_factor(N,B=10**6):
    """trial-divide N by primes < B; return dict and cofactor"""
    f={}
    if N==0: return {0:1},0
    N=abs(N)
    for q in primerange(2,B):
        while N%q==0: f[q]=f.get(q,0)+1; N//=q
        if N==1: break
    return f,N
def analyze(S,p,label,maxtry=None,verbose=True):
    S=[norm(v,p) for v in S]; n=len(S)
    prof=profile(S,p)
    lines=mlines(S,p)
    t={}
    for L in lines: t[len(L)]=t.get(len(L),0)+1
    best=best_frame(n,lines,maxtry)
    (nk,negd),f,order,depth=best
    res=dict(label=label,p=p,n=n,profile=prof,t=t,frame=f,constructed=nk,depth=-negd)
    if nk<n:
        res['status']='not constructible from best frame (%d/%d)'%(nk,n); return res,None
    t0=time.time()
    V,stepg=propagate_int(n,f,order)
    if V is None: res['status']=stepg; return res,None
    hmax=max(max(abs(x) for x in v).bit_length() for v in V.values())
    res['maxbits']=hmax
    coll=set()
    for L in lines:
        for tt in itertools.combinations(L,3): coll.add(tt)
    N=0; noncoll_bad_char0=False; D=[]
    for tt in itertools.combinations(range(n),3):
        d=det3(V[tt[0]],V[tt[1]],V[tt[2]])
        if tt in coll: N=math.gcd(N,d)
        else:
            if d==0: noncoll_bad_char0=True
            D.append(d)
    res['N_bits']=abs(N).bit_length()
    fN,cof=small_factor(N)
    res['N_smallfactors']={str(k):v for k,v in fN.items()}; res['N_cofactor_bits']=cof.bit_length() if cof else 0
    # characteristic set: primes q | N, q not dividing step gcds, q not dividing any noncollinear det
    cands=[q for q in fN if q!=0]
    chi=[]
    for q in cands:
        if any(g%q==0 for g in stepg): continue
        if any(d%q==0 for d in D): continue
        chi.append(q)
    # independent check by direct mod-q propagation + full matroid check
    chi2=[q for q in cands if (lambda W: W is not None and check_mod(n,lines,W,q))(propagate_mod(n,f,order,q))]
    res['chi_primes_from_smallfactors']=chi; res['chi_check_direct']=chi2
    res['char0']= (N==0 and not noncoll_bad_char0)
    if cof>1: res['note']='cofactor unfactored; chi may contain primes >1e6 dividing cofactor'
    if res['char0']:
        bad=set()
        for d in D+[g for g in stepg]:
            if d: bad|=set(small_factor(d)[0].keys())
        res['char0_excluded_small_primes']=sorted(bad)
    res['time']=round(time.time()-t0,2)
    return res,(V,N,stepg,D)
if __name__=='__main__':
    p=int(sys.argv[1]); path=sys.argv[2]
    r,_=analyze(load_coords(path),p,path)
    print(json.dumps(r))
