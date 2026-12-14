"""Statistics on one point set S in PG(2,p) (pre-registered in memo.md section 1):
  loads (min/max), |Stab(S)| (complete frame method, pgcore.stabiliser),
  R2 = best m* over conics found by T2 random 3-point nets (exact inside each net; m* = points of S
       on the conic minus points on F_p-line components),
  R3 = best m* over cubics found by T3 random 7-point nets (same, as the W49 'gen' scan),
  N3, N3_pen, N3_rest of the dual load (gowers_engine, chart z = 1, as W49-prime-T1),
  inherited = |S cap E0| for a given reference curve E0 (the seed witness's best invariant cubic).
usage: python3 analyse.py OUT.jsonl p C kind tag file [T2 T3 seed ref_json]"""
import sys, json, time, os
import numpy as np
from pgcore import build, read_set, loads, all_points, eval_monos, monomials, run_hyperacc, detect_k95, stabiliser
from curves import Plane
import gowers_engine as ge

build()


def net_scan(p, S, d, T, seed, tau, plane):
    Nd = (d + 1) * (d + 2) // 2
    Ed = eval_monos(S, p, d)
    I = np.eye(Nd, dtype=np.int64)
    top, info = run_hyperacc(p, Ed, np.ones(len(S), dtype=np.int64), 1, T=T, seed=seed, tau=tau, lc=(d, I, S))
    best = None
    for m, raw, y in top[:3]:
        desc = plane.describe(y, d, S)
        if best is None or desc['m'] > best['m']:
            best = desc; best['coef'] = y.tolist()
    k95 = detect_k95(len(S), Nd - 3, info.get('good', T))
    return dict(m=None if best is None else best['m'], desc=best, k95=k95, good=info.get('good'), trunc=info.get('trunc'), tau=tau)


def main():
    out, p, C, kind, tag, f = sys.argv[1:7]
    p, C = int(p), int(C)
    T2 = int(sys.argv[7]) if len(sys.argv) > 7 else 20000
    T3 = int(sys.argv[8]) if len(sys.argv) > 8 else 20000
    seed = int(sys.argv[9]) if len(sys.argv) > 9 else 1
    ref = json.loads(sys.argv[10]) if len(sys.argv) > 10 and sys.argv[10] != '-' else None
    S = read_set(f, p)
    plane = Plane(p)
    t0 = time.time()
    L = loads(S, p, plane.P)
    rec = dict(tag=tag, kind=kind, p=p, C=C, s=len(S), minload=int(L.min()), maxload=int(L.max()),
               blocking_capC=bool(L.min() >= 1 and L.max() <= C))
    G, _ = stabiliser(S, p)
    rec['stab'] = len(G)
    rec['conic'] = net_scan(p, S, 2, T2, seed, 7, plane)
    rec['cubic'] = net_scan(p, S, 3, T3, seed + 1, 12, plane)
    h = ge.dual_load(S, p)
    rec.update({k: float(v) for k, v in ge.n3_split(h, p).items()})
    if ref is not None:
        coef = np.array(ref['coef'], dtype=np.int64); d = ref['deg']
        rec['inherited'] = int(((eval_monos(S, p, d) @ coef) % p == 0).sum())
    rec['secs'] = round(time.time() - t0, 1)
    with open(out, 'a') as fh: fh.write(json.dumps(rec) + '\n')
    print(tag, kind, p, 's=%d' % len(S), 'load %d..%d' % (rec['minload'], rec['maxload']), 'stab', rec['stab'],
          'R2', rec['conic']['m'], 'R3', rec['cubic']['m'], 'N3rest %.4f' % rec['N3rest'], rec.get('inherited'), '%.0fs' % rec['secs'], flush=True)


if __name__ == '__main__':
    main()
