import sys, json, random, time, numpy as np
from pg3 import PG
from analyze import analyze
q = int(sys.argv[1]); files = sys.argv[2].split(','); maxsets = int(sys.argv[3]); samples = int(sys.argv[4]); nrand = int(sys.argv[5])
G = PG(q); rng = random.Random(7)
sets = []
for f in files:
    if f.startswith('known'):
        sets.append(('two-graph', json.load(open('../sets/known.json'))[str(q)]))
    else:
        recs = [x for x in json.load(open(f)) if 'S' in x]
        seen = set()
        for x in recs:
            k = tuple(x['S'])
            if k in seen: continue
            seen.add(k); sets.append((f"ord{x['order']}e{x['e']}", x['S']))
rs = random.Random(11); sets = sets[:1] + rs.sample(sets[1:], min(maxsets, len(sets) - 1))
hdr = "label            s   loads              kapOn kapOff  tau Tmax  rho  adim cov2 conic cubic cov2cub nonEss"
print(hdr)
def fmt(lab, r):
    return f"{lab:14s} {r['s']:4d} {str(r['loads']):20s} {r['kap_on']:4d} {r['kap_off']:5d} {r.get('tau',0):5d} {r.get('Tmax',0):4d} {r.get('rho',0):5.3f} {r.get('adim',0):4d} {r.get('cov2',0):4d} {r['conic']:5d} {r['cubic']:5d} {r['cov2cub']:6.3f} {r['noness']:4d}"
done_sizes = {}
for lab, S in sets:
    t = time.time(); r = analyze(G, S, rng, samples); print(fmt(lab, r), f" ({time.time()-t:.0f}s)", flush=True)
    done_sizes[len(S)] = 1
for s in sorted(done_sizes):
    for i in range(nrand):
        R = random.Random(100 + i).sample(range(G.N), s); r = analyze(G, R, rng, samples); print(fmt(f"random{i}", r), flush=True)
