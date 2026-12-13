import itertools, numpy as np
for p in [7,11,13,17,19,23,29,31]:
    xs=np.arange(p); res={}
    for d in range(2,7):
        free=list(range(2,d-1))  # coefficients x^2..x^{d-2}
        mx=0; cnt=0
        for co in itertools.product(range(p),repeat=len(free)):
            f=pow_=(xs**d)%p
            f=f.copy()
            for e,c in zip(free,co): f=(f+c*pow(1,1)*((xs**e)%p))%p
            k=0
            for m in range(p):
                if len(np.unique((f-m*xs)%p))==p: k+=1
            if k>mx: mx=k;cnt=0
            if k==mx: cnt+=1
        res[d]=(mx,cnt)
    print(p,res,flush=True)
