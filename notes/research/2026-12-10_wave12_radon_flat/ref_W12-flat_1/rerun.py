import numpy as np, walk, singer, sys, json
p=int(sys.argv[1]); C=int(sys.argv[2]); c=0.5*(C+1)+0.5; tl=float(sys.argv[3])
P,x,_=walk.walk(p,c,lo=1.0,hi=float(C),seed=0)
S,st=walk.finish_cpsat(P,x,timelimit=tl,Cmax=C)
if S is None: print(p,C,"FAIL",st); sys.exit()
N=P.N; D=P.D
assert singer.check_pds(D,N)
Sset=set(int(s) for s in S)
loads=[sum(((d+t)%N) in Sset for d in D) for t in range(N)]
print(json.dumps(dict(p=p,C=C,st=st,size=len(S),mn=min(loads),mx=max(loads),hist=np.bincount(loads).tolist())))
np.save(f"S_{p}_{C}.npy",S)
