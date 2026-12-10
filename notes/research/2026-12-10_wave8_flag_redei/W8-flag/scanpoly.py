import sys, time
from flag import Flag, tvec, profiles
from quad import solve_quad
q=int(sys.argv[1]); tl=float(sys.argv[2])
for s in map(int,sys.argv[3].split(',')):
    res=[]
    for t3 in range(0,3*q*q):
        t=tvec(q,s,t3)
        if not t: continue
        t0=time.time()
        F=Flag(q,s,t,poly=True); st,_=F.solve(True,tl)
        qs='-'
        if st=='FEAS':
            qs,_=solve_quad(F,tl,2)
        res.append((t3,st,qs))
        print(f'q={q} s={s} t3={t3} Pin={len(F.Pin)} size={F.size()} flag={st} flag+Q={qs} {time.time()-t0:.1f}s',flush=True)
    print('SUMMARY',q,s,[(a,b,c) for a,b,c in res if b!='INFEAS' and b!='INFEAS_TRIVIAL'],flush=True)
