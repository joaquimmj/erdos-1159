import sys, random, math, json
sys.path.insert(0,'.')
from gf import PG
from gen import minimalize
def anneal(G,seed,target,iters=3000000):
    rnd=random.Random(seed); N=G.N
    x=[0]*N
    for i in rnd.sample(range(N),target): x[i]=1
    ld=G.loads([i for i in range(N) if x[i]])
    def pen(k): return (1-k if k<1 else 0)+(k-4 if k>4 else 0)
    E=sum(pen(k) for k in ld); T=1.0
    for it in range(iters):
        i=rnd.randrange(N); d=-1 if x[i] else 1
        dE=sum(pen(ld[j]+d)-pen(ld[j]) for j in G.ptlines[i])
        # size control
        cur=sum(x) if it%5000==0 else None
        if dE<=0 or rnd.random()<math.exp(-dE/T):
            x[i]^=1
            for j in G.ptlines[i]: ld[j]+=d
            E+=dE
            if E==0: return [k for k in range(N) if x[k]]
        T=max(0.05,1.0*(1-it/iters))
    return None
if __name__=='__main__':
    q=int(sys.argv[1]); n=int(sys.argv[2]); G=PG(q); out=set()
    try: out=set(map(tuple,json.load(open('sets_q%d.json'%q))))
    except: pass
    for r in range(n):
        S=anneal(G,r,int(sys.argv[3]),int(sys.argv[4]))
        if S:
            for k in range(3):
                M=minimalize(G,S,7*r+k); ld=G.loads(M); assert min(ld)>=1 and max(ld)<=4; out.add(tuple(M))
        print(r, len(S) if S else None, len(out), flush=True)
        json.dump(sorted(out),open('sets_q%d.json'%q,'w'))
