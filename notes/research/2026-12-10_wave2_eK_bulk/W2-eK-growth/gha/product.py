# Theorem-1 product construction in the Singer model: S1 cup (S2 + t), best t; verifies average identity.
import sys, glob, numpy as np
sys.path.insert(0,'.')
from singer import singer
def ext_vec(S,N,D):
    a=np.zeros(N,dtype=np.int64); a[list(S)]=1
    load=np.zeros(N,dtype=np.int64)
    for d in D: load+=np.roll(a,-d)   # load[j]=sum_d a[d+j]
    return load
def best_set(p,K,N,D):
    best=None
    for f in glob.glob(f'ls_out/ls_p{p}_K{K}_s*.txt')+glob.glob(f'bounds/curve_p{p}_K{K}.txt')+glob.glob(f'sets/inv_p{p}_K{K}_*.txt'):
        S=set(map(int,open(f).read().split()))
        if not S: continue
        l=ext_vec(S,N,D)
        if l.max()>K: continue
        e=int((l==0).sum())
        if best is None or e<best[0]: best=(e,S,f)
    return best
p=int(sys.argv[1]); N,D=singer(p)
# conic: Singer model -> take an oval: use curve file? build from K=2: points x with ... use set of K=2 from bounds if present, else greedy arc
import random
def greedy_arc(seed):
    rng=random.Random(seed); order=list(range(N)); rng.shuffle(order); S=set(); 
    load=np.zeros(N,dtype=np.int64)
    lines_of=[[ (x-d)%N for d in D] for x in range(N)]
    for x in order:
        if all(load[j]<2 for j in lines_of[x]):
            S.add(x)
            for j in lines_of[x]: load[j]+=1
    return S
sets={}
arcs=[greedy_arc(s) for s in range(20)]
arcs=[(int((ext_vec(A,N,D)==0).sum()),A) for A in arcs]; sets[2]=min(arcs,key=lambda t:t[0])
for K in (3,4,5):
    b=best_set(p,K,N,D)
    if b: sets[K]=(b[0],b[1])
out=[]
for K1 in sets:
    for K2 in sets:
        if K1>K2: continue
        e1,S1=sets[K1]; e2,S2=sets[K2]
        E1=(ext_vec(S1,N,D)==0).astype(np.int64); E2=(ext_vec(S2,N,D)==0).astype(np.int64)
        # |Ext(S1) cap Ext(S2+t)|: Ext(S2+t) = Ext(S2)+t
        corr=np.array([int((E1*np.roll(E2,t)).sum()) for t in range(N)])
        assert abs(corr.mean()-e1*e2/N)<1e-9   # Theorem 1 averaging identity (Singer group regular on lines)
        t=int(corr.argmin()); U=set(S1)|set((x+t)%N for x in S2); l=ext_vec(U,N,D)
        assert int((l==0).sum())==corr[t] and l.max()<=K1+K2
        out.append((K1+K2,int(corr[t]),K1,K2,e1,e2,e1*e2/N))
        if K1+K2<=6: open(f'ls_out/prod_p{p}_K{K1+K2}_{K1}x{K2}.txt','w').write(" ".join(map(str,sorted(U)))+"\n")
for o in sorted(out): print(f"p={p} K={o[0]} from {o[2]}+{o[3]}: e<= {o[1]}  (e{o[2]}={o[4]}, e{o[3]}={o[5]}, avg={o[6]:.1f})")
