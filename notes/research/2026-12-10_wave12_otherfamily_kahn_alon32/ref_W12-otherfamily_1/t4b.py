import numpy as np, sys, itertools, time
q=int(sys.argv[1]); F=np.load(f"F_{q}.npy"); N=F.shape[0]
B=(F>=1)  # B[j,c]
t0=time.time(); cnt=0; it=0
for a,b,c in itertools.combinations(range(1,N),3):
    it+=1
    if (B[:,0]|B[:,a]|B[:,b]|B[:,c]).all(): cnt+=1
print(q,"iters",it,"blocking",cnt,time.time()-t0)
