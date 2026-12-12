import numpy as np,sys
from scipy.optimize import milp,LinearConstraint,Bounds
p=int(sys.argv[1]);K=int(sys.argv[2])
P=np.array([(1,y,z) for y in range(p) for z in range(p)]+[(0,1,z) for z in range(p)]+[(0,0,1)])
N=len(P); I=((P@P.T)%p==0).astype(float)  # lines indexed by same vectors
c=np.r_[np.zeros(N),np.ones(N)]
A1=np.c_[I,np.zeros((N,N))]; A2=np.c_[I,np.eye(N)]
r=milp(c,constraints=[LinearConstraint(A1,-np.inf,K),LinearConstraint(A2,1,np.inf)],integrality=np.ones(2*N),bounds=Bounds(0,1),options={'time_limit':600})
print(p,K,r.status,r.fun,getattr(r,'mip_dual_bound',None),r.message)
