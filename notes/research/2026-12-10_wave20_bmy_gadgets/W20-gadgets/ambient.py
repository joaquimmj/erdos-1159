# empirical k(p): smallest configs (lines<=4 points) realizable over F_p but (heuristically) not over C,
# found by random constructive growth in PG(2,p) + deletion minimisation
import sys,random,itertools,collections,time,json
from mat import norm,cross,lines_of
from fq import Cfg
from gsearch import fails,core,sub,fullines
from sympy import primerange
def grow(p,rng,maxn=16):
    while True:
        S=[(1,0,0),(0,1,0),(0,0,1),(1,1,1)]
        ok=True
        while len(S)<maxn:
            Ls=lines_of(S,p)
            lsets=collections.defaultdict(set)
            for a,b in itertools.combinations(range(len(S)),2):
                lsets[norm(cross(S[a],S[b]),p)].update([a,b])
            avail=[l for l,v in lsets.items() if len(v)<=3]
            if len(avail)<2: break
            for _ in range(50):
                l1,l2=rng.sample(avail,2)
                X=norm(cross(l1,l2),p)
                if X in S: continue
                # count line sizes after adding X
                bad=False
                for l,v in lsets.items():
                    if sum(a*b for a,b in zip(l,X))%p==0 and len(v)>=4: bad=True;break
                if bad: continue
                S.append(X); break
            else: break
        return S
if __name__=="__main__":
    p=int(sys.argv[1]); tries=int(sys.argv[2]); maxn=int(sys.argv[3]); seed=int(sys.argv[4])
    rng=random.Random(seed)
    Q=[q for q in primerange(11,140) if q!=p][:24]
    best=None; t0=time.time(); found=0
    for t in range(tries):
        S=grow(p,rng,maxn)
        Lfull=fullines(S,p)
        K=core(S,S,p,Lfull)
        if len(K)<7: continue
        if not fails(sub(S,p,K,Lfull),p,Q): continue
        found+=1
        T=K[:]
        changed=True
        while changed:
            changed=False
            for x in T[:]:
                U=core([y for y in T if y!=x],S,p,Lfull)
                if len(U)>=7 and fails(sub(S,p,U,Lfull),p,Q): T=U;changed=True;break
        if best is None or len(T)<len(best):
            best=T; C=sub(S,p,T,Lfull)
            print(json.dumps({'p':p,'size':len(T),'prof':dict(collections.Counter(len(l) for l in C.L)),'pts':T}),flush=True)
    print('AMB',p,'best',len(best) if best else None,'found',found,'of',tries,'time',round(time.time()-t0,1))
