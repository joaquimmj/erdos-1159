import sys,random,itertools,collections,time,json
from mat import norm,cross,lines_of
from fq import Cfg,realizable_fq
from sympy import primerange
def load(fn,p):
    S=[]
    for l in open(fn):
        l=l.strip()
        if not l or l[0]=='#': continue
        v=norm(tuple(map(int,l.split())),p)
        if v not in S: S.append(v)
    return S
def sub(S,p,T,Lfull):
    Ts=set(T); idx={v:i for i,v in enumerate(T)}
    L=[]
    for l in Lfull:
        m=[idx[x] for x in l if x in Ts]
        if len(m)>=3: L.append(tuple(sorted(m)))
    return Cfg(len(T),L)
def fullines(S,p):
    L=lines_of(S,p)
    return [tuple(S[i] for i in l) for l in L]
TESTQ=None
def core(T,S,p,Lfull):
    # iteratively remove points lying on <=1 line (>=3 pts) of induced config: C-realizability invariant
    T=T[:]
    while True:
        C=sub(S,p,T,Lfull)
        bad=[T[i] for i in range(len(T)) if len(C.lines_of[i])<=1]
        if not bad: return T
        T=[x for x in T if x not in bad]
def fails(C,p,Q):
    # True if not realizable over any q in Q (heuristic for non-C-realizable)
    o=C.order()
    if o is None: return False
    for q in Q:
        if realizable_fq(C,q,o): return False
    return True
def search(S,p,Lfull,rng,Q,maxk=22):
    on=collections.defaultdict(list)
    for l in Lfull:
        for x in l: on[x].append(l)
    # random frame
    for _ in range(100):
        F=rng.sample(S,4)
        if not any(any(set(t)<=set(l) for l in Lfull) for t in itertools.combinations(F,3)): break
    T=list(F)
    while len(T)<min(maxk,len(S)):
        Ts=set(T)
        sc={}
        for x in S:
            if x in Ts: continue
            d=sum(1 for l in on[x] if sum(1 for y in l if y in Ts)>=2)
            sc[x]=d+rng.random()*0.5
        x=max(sc,key=sc.get)
        T.append(x)
        if len(T)>=8:
            K=core(T,S,p,Lfull)
            if len(K)<8: continue
            C=sub(S,p,K,Lfull)
            if fails(C,p,Q): return K
    return None
def minimize(T,S,p,Lfull,Q,rng):
    T=T[:]
    changed=True
    while changed:
        changed=False
        order=T[:]; rng.shuffle(order)
        for x in order:
            U=[y for y in T if y!=x]
            if len(U)<5: continue
            U=core(U,S,p,Lfull)
            if len(U)>=5 and fails(sub(S,p,U,Lfull),p,Q): T=U; changed=True; break
    return T
if __name__=="__main__":
    fn=sys.argv[1]; p=int(sys.argv[2]); tries=int(sys.argv[3]); seed=int(sys.argv[4]) if len(sys.argv)>4 else 0
    S=load(fn,p); Lfull=fullines(S,p)
    Q=[q for q in primerange(11,140) if q!=p][:24]
    rng=random.Random(seed)
    res=[]; t0=time.time()
    for t in range(tries):
        T=search(S,p,Lfull,rng,Q)
        if T is None: res.append(None); continue
        M=minimize(T,S,p,Lfull,Q,rng)
        C=sub(S,p,M,Lfull)
        prof=collections.Counter(len(l) for l in C.L)
        res.append(len(M))
        print(json.dumps({'try':t,'grown':len(T),'min':len(M),'prof':dict(prof),'pts':M}),flush=True)
    print('SUMMARY',fn.split('/')[-1],p,len(S),'mins',res,'time',round(time.time()-t0,1))
