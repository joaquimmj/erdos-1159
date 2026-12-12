import sys,time
from flagx import Flag,tvec
from win import make_filter
q,k,s=map(int,sys.argv[1:4]); mode=sys.argv[4]; poly=len(sys.argv)>5
for t3 in range(400):
    t=tvec(q,s,t3)
    if not t or 4*t[4]>k*s: continue
    t0=time.time(); F=Flag(q,s,t,mfilter=make_filter(q,t),kmax=k,poly=poly)
    st,sol=F.solve(mode=='int',time_limit=900)
    print('q',q,'k',k,'s',s,'t',t,'Pin',len(F.Pin),'size',F.size(),mode,'poly' if poly else '',st,round(time.time()-t0,1),flush=True)
    if sol and mode=='int': print('  check',len(F.check(sol)), {kk[1]:v for kk,v in sol.items() if kk[0]=='x'})
