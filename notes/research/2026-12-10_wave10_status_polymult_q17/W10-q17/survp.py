# for each s: find an integer solution of flag model + per-line realizability filter, check it exactly, save it
import sys,time,json
from flagx import Flag,tvec
from win import make_filter
q=int(sys.argv[1]); POLY=len(sys.argv)>3 and sys.argv[3]=="poly"
for s in map(int,sys.argv[2].split(',')):
    ts=[t3 for t3 in range(400) if tvec(q,s,t3)]
    mid=ts[len(ts)//2]; ts.sort(key=lambda x:abs(x-mid))
    found=None
    for t3 in ts:
        t=tvec(q,s,t3); t0=time.time()
        F=Flag(q,s,t,mfilter=make_filter(q,t),poly=POLY)
        st,sol=F.solve(False,time_limit=300)
        if st!='FEAS': print(' s',s,'t3',t3,'LP',st,flush=True); continue
        st,sol=F.solve(True,time_limit=600)
        print(' s',s,'t3',t3,'MILP',st,round(time.time()-t0,1),flush=True)
        if st=='FEAS' and sol:
            bad=F.check(sol); neg=[k for k,v in sol.items() if v<0 or v!=int(v)]
            print(' check: violated rows',len(bad),'neg/nonint',len(neg),flush=True)
            if not bad and not neg:
                found=t3; json.dump({'q':q,'s':s,'t':t,'sol':[[list(map(str,[k])),v] for k,v in sol.items()]},open(f'wit_q{q}_s{s}_t3_{t3}{"_poly" if POLY else ""}.json','w')); break
    print('SURV q',q,'s',s,'witness t3',found,flush=True)
