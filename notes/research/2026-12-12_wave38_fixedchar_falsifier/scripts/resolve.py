# For each group that gave a solution, (i) search other size windows, (ii) enumerate further solutions via nogoods.
import sys, json, numpy as np
from pg3 import PG, orbits
from symsat import solve
q = int(sys.argv[1]); inf = sys.argv[2]; outf = sys.argv[3]; tl = float(sys.argv[4]); wins = eval(sys.argv[5]); maxenum = int(sys.argv[6])
G = PG(q); recs = json.load(open(inf)); out = []
seen = set()
for r in recs:
    if 'S' not in r or r['M'] is None: continue
    key = (str(r['M']), r['e'])
    if key in seen: continue
    seen.add(key)
    pm = G.apply(r['M'], r['e']); lp = G.line_perm(pm)
    orbs, oid = orbits([pm], G.N); lorbs, _ = orbits([lp], G.N)
    for (lo, hi) in wins:
        cuts = []; n = 0
        while n < maxenum:
            st, ch = solve(G, r['C'], orbs, lorbs, lo, hi, tl, cuts)
            if ch is None:
                print(f"order {r['order']} e={r['e']} [{lo},{hi}] -> {st} after {n}", flush=True); break
            S = sorted(int(P) for i in ch for P in orbs[i]); ld = G.loads(S); assert ld.min() >= 1 and ld.max() <= r['C']
            out.append(dict(q=q, C=r['C'], M=r['M'], e=r['e'], order=r['order'], S=S, s=len(S), status=st))
            cuts.append(ch); n += 1
            print(f"order {r['order']} e={r['e']} [{lo},{hi}] -> {st} s={len(S)}", flush=True)
        json.dump(out, open(outf, 'w'))
