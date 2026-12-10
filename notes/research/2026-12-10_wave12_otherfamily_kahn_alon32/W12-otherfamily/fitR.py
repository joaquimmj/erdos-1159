import sys, itertools, numpy as np
from conicmodel import build
q=int(sys.argv[1]); pts,lines,M,prod=build(q)
n=len(pts)
P=np.array(pts)  # line i corresponds to r=pts[i]
sq=np.zeros(q,int); 
for x in range(1,q): sq[x*x%q]=1
eta=np.where(sq==1,1,-1); eta[0]=0
for z in [0,5,17]:
    col=M[:,z]  # for each line (rho index), value 0 ext,1 conic,2 int
    mask=col!=1
    target=np.where(col==0,1,-1)[mask]
    R=P[mask]
    a,b,c=R[:,0],R[:,1],R[:,2]
    mons=np.stack([a*a,b*b,c*c,a*b,a*c,b*c],1)%q
    found=[]
    for co in itertools.product(range(q),repeat=6):
        v=(mons@np.array(co))%q
        e=eta[v]
        if np.all(e==target): found.append(co)
        elif np.all(e==-target): found.append(('neg',co))
        if len(found)>3: break
    print("z",pts[z],"conic-lines",np.nonzero(col==1)[0][:5],"found",found[:4])
