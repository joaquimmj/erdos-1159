"""Scan the W34-c5 two-graph witness files (repo data, read-only) for essential points with small h_4.
Index convention of those files: i < q^2 -> affine (i//q, i%q); q^2+m -> (1:m:0); q^2+q -> (0:1:0) = R.
Here affine (x,y) -> (1,x,y), (1:m:0) -> (0,1,m), R -> (0,0,1).  Prime q only."""
import sys, os, json, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dp_plane import Plane
from dp_sat import minimalise

src = sys.argv[1]
planes = {}
rows = []
for fn in sorted(glob.glob(os.path.join(src, '*.jsonl'))):
    for line in open(fn):
        w = json.loads(line)
        q, C = w['q'], w['C']
        if w.get('r', 1) != 1:
            continue
        PL = planes.setdefault(q, Plane(q))
        S = []
        for i in w['S']:
            if i < q * q:
                P = (1, i // q, i % q)
            elif i < q * q + q:
                P = (0, 1, i - q * q)
            else:
                P = (0, 0, 1)
            S.append(PL.pidx[P])
        Ss = set(S)
        loads = [sum(1 for i in l if i in Ss) for l in PL.on]
        assert min(loads) >= 1 and max(loads) <= C
        best = None
        for P in S:
            if any(loads[j] == 1 for j in PL.thru[P]):
                pen = [loads[j] for j in PL.thru[P]]
                h4 = sum(1 for t in pen if t >= 4)
                prof = tuple(pen.count(k) for k in (1, 2, 3))
                if best is None or h4 < best[0]:
                    best = (h4, P, prof)
        # minimalise keeping the argmin point, recompute its h_4
        Sm, ess = minimalise(PL, S, best[1])
        Sms = set(Sm)
        lm = [sum(1 for i in l if i in Sms) for l in PL.on]
        h4m = sum(1 for j in PL.thru[best[1]] if lm[j] >= 4)
        R_in = PL.pidx[(0, 0, 1)] in Ss
        rows.append((os.path.basename(fn), q, C, len(S), best[0], best[2], R_in, len(Sm), h4m, ess))
agg = {}
for r in rows:
    k = (r[0], r[1], r[2])
    a = agg.setdefault(k, [0, 99, 99, [], 0])
    a[0] += 1
    a[1] = min(a[1], r[4]); a[2] = min(a[2], r[8])
    if r[8] == 0:
        a[4] += 1
for k, a in sorted(agg.items(), key=lambda t: (t[0][1], t[0][2])):
    print(f'{k[0]:22s} p={k[1]:3d} C={k[2]:2d} n={a[0]:3d} min_h4_ess(raw)={a[1]:3d} min_h4(after minimalising)={a[2]:3d} #h4=0:{a[4]}')
