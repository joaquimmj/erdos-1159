import sys,time
from hist import *
from flag import tvec
q=int(sys.argv[1]); star=sys.argv[2]=='1'
for s in map(int,sys.argv[3].split(',')):
    for t3 in range(0,200):
        t=tvec(q,s,t3)
        if t is None: continue
        t0=time.time()
        try:
            F,H=build(q,s,t3,None,None,star=False,pairs=False)
        except Exception as e:
            print(s,t3,'ERR',e); continue
        st,sol,tm=cpsolve(F,tl=600)
        xs={k[1]:v for k,v in (sol or {}).items() if k[0]=='x'}
        print('q',q,'s',s,'t3',t3,'t',t,'flag+perline',st,round(time.time()-t0,1),xs,flush=True)
