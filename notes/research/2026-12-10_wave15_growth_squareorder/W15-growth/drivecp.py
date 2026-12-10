import sys, cps
p,K,secs=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3])
for spec in sys.argv[4:]:
    try: r=cps.run_cp(p,K,spec,secs)
    except Exception as e: r=f"CP p={p} K={K} spec={spec} ERROR {e}"
    print(r,flush=True)
