"""For prime p and cap K: run CP-SAT (1 worker) on every catalogue group with order in [omin,omax], largest first."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import catalog, cps
p, K, omin, omax, secs = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5])
for o, spec in sorted(catalog.catalog(p, omin, omax), key=lambda x: -x[0]):
    try: r = cps.run_cp(p, K, spec, secs)
    except Exception as e: r = f"CP p={p} K={K} spec={spec} ERROR {type(e).__name__} {e}"
    print(f"ord={o} {r}", flush=True)
