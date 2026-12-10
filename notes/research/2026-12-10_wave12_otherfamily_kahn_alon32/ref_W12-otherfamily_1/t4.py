import numpy as np, sys
q=int(sys.argv[1]); F=np.load(f"F_{q}.npy"); N=F.shape[0]
mask=[sum(1<<j for j in range(N) if F[j,c]>=1) for c in range(N)]
full=(1<<N)-1; cnt=0
m0=mask[0]
for a in range(1,N):
    ma=m0|mask[a]
    for b in range(a+1,N):
        mb=ma|mask[b]
        need=full&~mb
        for c in range(b+1,N):
            if mask[c]&need==need: cnt+=1
print(q,"blocking 4-sets containing 0:",cnt)
