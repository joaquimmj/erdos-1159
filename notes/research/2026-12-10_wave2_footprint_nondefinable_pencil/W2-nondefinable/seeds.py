import numpy as np
def conics(p,k,rng):
    X=[];Y=[]
    xs=np.arange(p)
    for _ in range(k):
        while True:
            a,b,c,d,e,f=rng.integers(0,p,6)
            M=np.array([[2*a,b,d],[b,2*c,e],[d,e,2*f]])
            if round(np.linalg.det(M))%p: break
        for x in range(p):
            ys=np.nonzero((a*x*x+b*x*xs+c*xs*xs+d*x+e*xs+f)%p==0)[0]
            X+= [x]*len(ys); Y+=list(ys)
    return np.array(X,dtype=int),np.array(Y,dtype=int)
def hyper_interval(p,w):
    x,y=np.meshgrid(np.arange(p),np.arange(p),indexing='ij')
    m=((x*y)%p)<w
    return x[m],y[m]
def sq_region(p,T):
    x,y=np.meshgrid(np.arange(p),np.arange(p),indexing='ij')
    m=((x*x)%p+(y*y)%p)<T
    return x[m],y[m]
def floor_par(p,w,a=1.0,c=0.0):
    # band y in [a x^2/p + c, +w) real, mod p
    X=[];Y=[]
    for x in range(p):
        y0=a*x*x/p+c
        for y in range(int(np.ceil(y0)),int(np.ceil(y0+w))):
            X.append(x);Y.append(y%p)
    return np.array(X),np.array(Y)
def mix(p,T):
    # order-mixed: (x^2 mod p) < (y*g mod p) scaled
    x,y=np.meshgrid(np.arange(p),np.arange(p),indexing='ij')
    m=np.abs(((x*x)%p) - ((3*y+x)%p))<T
    return x[m],y[m]
