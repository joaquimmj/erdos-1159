import numpy as np, sys, itertools, math
for q in map(int,sys.argv[1:]):
    F=np.load(f"F_{q}.npy"); N=F.shape[0]
    X=(F==0)  # X[j,z]: z external for line j
    worst={}
    for t in (1,2,3):
        dev=0
        for I in itertools.combinations(range(N),t):
            if I[0]!=0: break   # cyclic wlog
            cnt=X[:,list(I)].all(1).sum()
            dev=max(dev,abs(cnt-N/2**t))
        # proof's bound on deviation: 2^-t * [t(q+1)*... ] crude: (sum_J ((4|J|-1)q^1.5 + C(4|J|,2)q + q+1) + t(q+1)*2^t)/2^t
        bnd=(sum(math.comb(t,s)*((4*s-1)*q**1.5+math.comb(4*s,2)*q+q+1) for s in range(1,t+1))+2**t*t*(q+1))/2**t
        print(q,"t",t,"max |count - N/2^t| =",round(dev,2),"proof bound",round(bnd,1))
