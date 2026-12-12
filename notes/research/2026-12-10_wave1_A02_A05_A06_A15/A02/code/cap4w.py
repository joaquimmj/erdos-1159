import sys,time
sys.path.insert(0,'.')
from curveplus import *
p=int(sys.argv[1]); C=int(sys.argv[2]); tl=float(sys.argv[3])
N,Cc,inc=setup(p)
seen=set(); t0=time.time(); stats={}
for a in range(p):
    for b in range(p):
        if (4*a**3+27*b*b)%p==0: continue
        on=curve_points(Cc,p,a,b); n=int(on.sum())
        r=solve(p,C,a,b,N,Cc,inc,tl,minimize=False)
        st=r[0] if r else 'capviol'
        if st=='fail': st='fail%d'%r[1]
        stats.setdefault((n,st),0); stats[(n,st)]+=1
        if st=='ok': print('FOUND',a,b,n,r[1:4],r[4],flush=True)
print(stats,'%.0fs'%(time.time()-t0))
