import sys; sys.path.insert(0,'.')
from curvestruct import *
for f in ['q7_cap4.txt','q11_cap4.txt','q13_cap5_illes_pisinger24.txt','q13_cap5.txt','q17_cap5.txt']:
    p,pts=load('/home/user/erdos-1159/results/'+f); s=len(pts); k=s-p
    A=allpoints(p); P=np.array(pts)
    loads={l:int(np.sum((P@np.array(l))%p==0)) for l in A}
    zs=[];tang=[]
    for q in pts:
        ls=[l for l in A if (l[0]*q[0]+l[1]*q[1]+l[2]*q[2])%p==0]
        z=sum(1 for l in ls if loads[l]>1); t=sum(1 for l in ls if loads[l]==1)
        zs.append(z); tang.append(t)
    print(f,'p',p,'s',s,'k',k,'s<=2p-2',s<=2*p-2,'nontangent range',min(zs),max(zs),'tangents min',min(tang),'pred z in [',p-k+2,',',k,']')
