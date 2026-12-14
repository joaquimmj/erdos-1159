import numpy as np,sys
sys.path.insert(0,'.')
from ident import points,load
p=int(sys.argv[1]); rng=np.random.default_rng(3); P=points(p); worst=0
m,b=np.meshgrid(np.arange(p),np.arange(p),indexing='ij')
for t in range(int(sys.argv[2])):
    k=int(rng.integers(p,3*p)); S=[P[i] for i in rng.choice(len(P)-1,k,replace=False)]
    h=load(p,S); f=h-h.mean()
    for _ in range(40):
        c=rng.integers(0,p,6)
        if _%4==0: c[1]=c[2]=0  # ridge m^2 + ...
        Q=(c[0]*m*m+c[1]*m*b+c[2]*b*b+c[3]*m+c[4]*b)%p
        val=abs((f*np.exp(2j*np.pi*Q/p)).sum())/p**2
        C=int(max(h.max(),1)); bound=(k*(np.sqrt(p)+1)+2*C*p)/p**2
        worst=max(worst,val/bound)
print(p,'max ratio |E f e(Q)| / memo bound =',worst)
