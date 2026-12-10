import sys,numpy as np
sys.path.insert(0,'/tmp/claude-0/s/421344227245/scratchpad/atk/A02/code')
from curveplus import setup, curve_points
from satcurve import classes
for p in [int(a) for a in sys.argv[1:]]:
    N,Cc,inc=setup(p); best=None; rows=[]
    for a,b in classes(p):
        on=curve_points(Cc,p,a,b); n=int(on.sum())
        miss=~(inc[:,on].any(axis=1))      # lines missing curve
        ext=inc[miss][:, ~on].sum(axis=0)  # per off-curve point
        m=int(ext.max()); nm=int(miss.sum()); lb=-(-nm//m)
        rows.append((n+lb,n,nm,m,lb,(a,b),int((ext==m).sum())))
    rows.sort()
    r=rows[0]; rmax=max(rows,key=lambda t:t[3])
    print(f"p={p}: best |E|+LB={r[0]} (|E|={r[1]}, #ext={r[2]}, maxext={r[3]}, LB={r[4]}, curve={r[5]}, #maxpts={r[6]}); s/p={r[0]/p:.2f}; LB/p={r[4]/p:.2f}; max maxext/(p+1)={rmax[3]/(p+1):.2f} at {rmax[5]}",flush=True)
