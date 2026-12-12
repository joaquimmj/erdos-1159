import sys, orb, catalog
p, K, omin, omax, secs = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5])
for o, spec in sorted(catalog.catalog(p, omin, omax), key=lambda x: -x[0]):
    try: r = orb.run_sat(p, K, spec, secs)
    except Exception as e: r = f"SAT p={p} K={K} spec={spec} ERROR {type(e).__name__} {e}"
    print(f"ord={o} {r}", flush=True)
