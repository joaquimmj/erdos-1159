import sys, time, json
from flag import Flag, tvec, TYPES
q=int(sys.argv[1]); tl=float(sys.argv[2]); slist=[int(x) for x in sys.argv[3].split(',')]
for s in slist:
    cases=[]
    for t3 in range(0, 3*q*q):
        t=tvec(q,s,t3)
        if t is None: continue
        from flag import profiles
        cases.append((len(profiles(q,s-1,t,True))*len(profiles(q,s-q-1,t)),t3,t))
    cases.sort(key=lambda c:c[0])
    res=[]
    for n,t3,t in cases:
        t0=time.time(); F=Flag(q,s,t)
        st,sol=F.solve(True,tl)
        res.append((t3,st))
        print(f"q={q} s={s} t3={t3} size={F.size()} {st} {time.time()-t0:.1f}s",flush=True)
        if st=='FEAS':
            json.dump({str(k):v for k,v in sol.items()}, open(f"wit_q{q}_s{s}_t{t3}.json","w"))
            break
    print(f"SUMMARY q={q} s={s} {res}",flush=True)
