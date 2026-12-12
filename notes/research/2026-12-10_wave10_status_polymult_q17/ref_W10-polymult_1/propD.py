import numpy as np, sys
sys.path.insert(0,'.')
from real import plane, idx, load_txt
for p in [7,11,13]:
    N,C,inc=plane(p)
    eps=next(e for e in range(2,p) if pow(e,(p-1)//2,p)==p-1)
    linf=[i for i in range(N) if C[i][2]==0]
    for j in [1,2,3]:
        S=set(linf)
        for a in range(1,j+1):
            S|={idx((x,y,1),p) for x in range(p) for y in range(p) if (x*x-eps*y*y)%p==a}
        v=np.zeros(N,int); v[list(S)]=1; n=inc.astype(int)@v
        nl=sorted(set(n.tolist()))
        print(p,j,len(S),(j+1)*(p+1),"loads",nl, "mod p", sorted(set((n%p).tolist())))
# D(iii) on a real set
p=11; N,C,inc=plane(p); S=load_txt('/home/user/erdos-1159/results/q11_cap4.txt',p)
v=np.zeros(N,int); v[list(S)]=1; A=inc.astype(int).T  # A[P,L]
n=A.T@v
tot=n.sum(); print(tot%(p+1)==0, all(((A@n)[P]-tot//(p+1))%p==0 for P in range(N)))
x=np.linalg.solve(A.T.astype(float),n.astype(float)); print(np.allclose(x,v))
