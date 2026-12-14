"""Analyse local-search near-misses at q = 27 (ls27b output: FAIL / NEAR / BAD lines).
For each final set: its size, the loads of its bad lines (load 0 or >= 5, recomputed with gf.py), and the pencil
structure of v = (1 - x_L) mod 3: candidate centres = points carrying >= q - 2 equal nonzero values of v (one less
than in classify_ls.py, to allow the bad line), and the Hamming distance between v and the best combination of
<= 3 candidate pencils (exhaustive over candidate subsets). Distance = 0 would mean C3-structure off nothing;
small distance means 'C3 structure up to the bad lines'.
Usage: python3 near27.py ls27b_output [h]"""
import sys, itertools, json
from collections import Counter
import gf


def main():
    h = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    P = gf.Plane(h)
    q = P.F.q
    out = []
    for line in open(sys.argv[1]):
        if not line.startswith(('NEAR', 'SOL')):
            continue
        S = sorted(int(t) for t in line.split(':')[1].split())
        x = P.loads(S)
        bad = sorted(t for t in x if t == 0 or t > 4)
        v = [(1 - t) % 3 for t in x]
        Ss = set(S)
        cand = []
        for i in range(P.N):
            vals = [v[j] for j in P.ptlines[i]]
            for lam in (1, 2):
                if vals.count(lam) >= q - 2:
                    cand.append((i, lam))
        best = (sum(1 for t in v if t), ())
        for c in range(1, 4):
            for comb in itertools.combinations(cand, c):
                if len({i for i, _ in comb}) < c:
                    continue
                w = [0] * P.N
                for i, lam in comb:
                    for j in P.ptlines[i]:
                        w[j] = (w[j] + lam) % 3
                d = sum(1 for a, b in zip(v, w) if a != b)
                if d < best[0]:
                    best = (d, comb)
        rec = {'kind': line[:4].strip(), 'size': len(S), 'bad_loads': bad, 'weight_v': sum(1 for t in v if t),
               'n_cand': len(cand), 'best_dist': best[0],
               'best_centres': [[list(P.pts[i]), lam, 'A' if i in Ss else 'B'] for i, lam in best[1]],
               'tvec': [x.count(k) for k in range(max(x) + 1)]}
        out.append(rec)
        print(json.dumps(rec), flush=True)


if __name__ == '__main__':
    main()
