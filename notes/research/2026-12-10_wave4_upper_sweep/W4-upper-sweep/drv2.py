import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gsweep, driver
# usage: drv2.py K timeout nPmin nPmax p1 p2 ...   (only Singer-with-multiplier and exceptional groups)
K=int(sys.argv[1]); T=float(sys.argv[2]); lo,hi=float(sys.argv[3]),float(sys.argv[4])
for p in map(int,sys.argv[5:]):
    for est,sp in driver.specs(p):
        if not (lo<=est<=hi): continue
        if not (sp.endswith(':1') and sp.startswith('singer') or sp in ('hesse','hesse_sub','klein','icosa','octa')): continue
        try: r=gsweep.run(p,K,sp,T,f"wit/p{p}_K{K}_{sp.replace(':','_')}.txt")
        except Exception as e: r=f"RESULT p={p} K={K} spec={sp} ERROR {e}"
        print(r,flush=True)
        if ' SAT ' in r: break
