import sys,time,json; sys.path.insert(0,'scratch/atk/W3-elliptic')
from sym import *
p=int(sys.argv[1]); C=int(sys.argv[2]); tl=float(sys.argv[3]); top=int(sys.argv[4]); minH=int(sys.argv[5]) if len(sys.argv)>5 else 1
P,inc=plane(p)
cl=[]
for a,b in j_classes(p):
    mats=sym_group(a,b,p); cl.append((len(mats),a,b,mats))
cl.sort(key=lambda t:-t[0])
for H,a,b,mats in [c for c in cl if c[0]>=minH][:top]:
    n=len(ec_points(a,b,p)); t=time.time()
    st,R,nv=solve_sym(p,a,b,C,mats,P,inc,tl)
    print(p,C,(a,b),'N=',n,'|H|=',H,'vars',nv,st,len(R) if R else '','%.1fs'%(time.time()-t),flush=True)
    if st=='SAT':
        S=sorted(np.nonzero(embedded_cubic(a,b,p,None,P))[0].tolist()+R)
        json.dump({'p':p,'C':C,'a':a,'b':b,'H':H,'S':S},open(f'scratch/atk/W3-elliptic/symsol_p{p}_C{C}_{a}_{b}.json','w'))
