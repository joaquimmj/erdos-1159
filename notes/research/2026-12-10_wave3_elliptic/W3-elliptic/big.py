import sys,time,json; sys.path.insert(0,'.')
from ell import *; from satR import feas, verify
p=int(sys.argv[1]); C=int(sys.argv[2]); budget=int(sys.argv[3]); maxc=int(sys.argv[4]) if len(sys.argv)>4 else 4
P,inc=plane(p)
reps=j_classes(p)
# pick curves with N closest to p+1 first
cand=sorted(reps,key=lambda ab: abs(len(ec_points(*ab,p))-(p+1)))[:maxc]
for a,b in cand:
    m=embedded_cubic(a,b,p,None,P)
    t=time.time(); st,R=feas(inc,m,C,budget=budget,solver='cadical153')
    print(p,C,(a,b),int(m.sum()),st,len(R) if R else '', '%.1fs'%(time.time()-t),flush=True)
    if st=='SAT':
        mn,mx,s=verify(inc,m,R,C); print(' verified min,max,|S| =',mn,mx,s,flush=True)
        json.dump({'p':p,'C':C,'a':a,'b':b,'S':sorted(np.nonzero(m)[0].tolist()+R)},open(f'big_p{p}_C{C}_{a}_{b}.json','w'))
        break
