import numpy as np,ev,seeds
rng=np.random.default_rng(3)
def maxload(p,X,Y):
    s=ev.stats(p,X,Y); return s['mx'],s['empty']
def bands(p,K,w):
    # union of K random cubic-curve bands of vertical width w, real coefficients (bounded complexity)
    X=[];Y=[]
    for _ in range(K):
        c=rng.normal(size=4)*np.array([p,1,1/p,1/p**2])
        for x in range(p):
            y0=c[0]+c[1]*x+c[2]*x*x+c[3]*x**3
            for y in range(int(np.ceil(y0)),int(np.ceil(y0+w))):
                X.append(x);Y.append(y%p)   # note: wraps mod p (torus) -> still bounded complexity? see notes
    return np.array(X),np.array(Y)
for p in [53,101,211,401,797]:
    a=maxload(p,*seeds.floor_par(p,1))
    b=min(maxload(p,*bands(p,3,1.0)) for _ in range(5))
    print(p, 'floor-parabola band (max,empty)',a,' best of 5 unions of 3 cubic bands',b, ' p^(1/2)=%.1f p^(1/6)=%.1f'%(p**.5,p**(1/6)),flush=True)
