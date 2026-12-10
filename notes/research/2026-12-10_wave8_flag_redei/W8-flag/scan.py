import sys, time, json
from flag import Flag, tvec, TYPES
q=int(sys.argv[1]); tl=float(sys.argv[2]); ss=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else None
N=q*q+q+1
out={}
for s in range(q, 3*q+5):
    if ss and s not in ss: continue
    for t3 in range(0, 200):
        t=tvec(q,s,t3)
        if t is None: continue
        t0=time.time()
        F=Flag(q,s,t)
        st,sol=F.solve(True,tl)
        print(f"q={q} s={s} t3={t3} t={t} Pin={len(F.Pin)} Pout={len(F.Pout)} size={F.size()} {st} {time.time()-t0:.1f}s",flush=True)
        out[f"{s},{t3}"]=st
        if st=='FEAS':
            json.dump({str(k):v for k,v in sol.items()}, open(f"wit_q{q}_s{s}_t{t3}.json","w"))
json.dump(out,open(f"scan_q{q}.json","w"))
