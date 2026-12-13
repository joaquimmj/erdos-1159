"""Post-hoc (NOT pre-registered) follow-up: distribution of R2 (best conic by T2 random 3-nets) on n plain-search
(1..C)-sets from uniform random starts (f = 1, size s0) versus n uniform random sets of the same median size.
usage: python3 conic_batch.py BUILD OUT.jsonl p C s0 n T2"""
import sys, os, json, subprocess
import numpy as np
from pgcore import build, read_set, all_points, loads
from analyse import net_scan
from curves import Plane


def main():
    B, out, p, C, s0, n, T2 = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7])
    P = all_points(p); plane = Plane(p); sizes = []
    for k in range(n):
        rng = np.random.default_rng(777000 + 1000 * p + k)
        fin = os.path.join(B, 'cb_init_%d_%d.txt' % (p, k)); fo = os.path.join(B, 'cb_%d_%d.txt' % (p, k))
        np.savetxt(fin, P[rng.choice(len(P), s0, replace=False)], fmt='%d')
        r = subprocess.run(['nice', '-n', '19', os.path.join(B, 'pls'), str(p), str(C), '20', str(100 + k), fin, fo], capture_output=True, text=True)
        if r.returncode != 0: continue
        S = read_set(fo, p); L = loads(S, p, plane.P)
        assert L.min() >= 1 and L.max() <= C
        res = net_scan(p, S, 2, T2, 1, 7, plane)
        sizes.append(len(S))
        with open(out, 'a') as fh: fh.write(json.dumps(dict(kind='A', p=p, C=C, k=k, s=len(S), R2=res['m'], k95=res['k95'])) + '\n')
        print('A', k, len(S), res['m'], flush=True)
    s = int(np.median(sizes))
    for k in range(n):
        rng = np.random.default_rng(888000 + 1000 * p + k)
        U = P[rng.choice(len(P), s, replace=False)]
        res = net_scan(p, U, 2, T2, 1, 7, plane)
        with open(out, 'a') as fh: fh.write(json.dumps(dict(kind='U', p=p, C=C, k=k, s=s, R2=res['m'], k95=res['k95'])) + '\n')
        print('U', k, s, res['m'], flush=True)


if __name__ == '__main__':
    main()
