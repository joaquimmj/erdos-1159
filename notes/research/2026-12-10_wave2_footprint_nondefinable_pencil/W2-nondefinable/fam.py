import numpy as np
def rounded_lattice(p,lam,theta,eta,shear,off=(0.3,0.7)):
    d=np.sqrt(p/lam)
    R=np.array([[np.cos(theta),-np.sin(theta)],[np.sin(theta),np.cos(theta)]])
    B=d*R@np.array([[eta,shear*eta],[0,1/eta]])
    Binv=np.linalg.inv(B)
    corners=np.array([[0,0],[p,0],[0,p],[p,p]]).T
    c=Binv@corners
    i0,i1=int(np.floor(c[0].min()))-1,int(np.ceil(c[0].max()))+1
    j0,j1=int(np.floor(c[1].min()))-1,int(np.ceil(c[1].max()))+1
    I,J=np.meshgrid(np.arange(i0,i1+1),np.arange(j0,j1+1),indexing='ij')
    P=B@np.vstack([I.ravel(),J.ravel()])+np.array(off)[:,None]
    m=(P[0]>=0)&(P[0]<p)&(P[1]>=0)&(P[1]<p)
    return np.floor(P[0,m]).astype(int),np.floor(P[1,m]).astype(int)
