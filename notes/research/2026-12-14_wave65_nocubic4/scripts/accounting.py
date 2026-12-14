"""Exact line-type accounting for a (1..4)-set S containing the smooth rational locus X of a cubic
(memo section 4).  Input: jsonl produced by sat_classes.py (records with verdict SAT).
For each record prints the table n_{i,r} (i = |l cap X|, r = |l cap R|), checks
   (*)  n02 + 2 n03 + 3 n04 + 2 n30 + n20 - n22 = p + u (rho - p - 1),   u = p + 1 - N,
   D = n30 + n20 + n21 + n11 + n12 + n02 + n03 = 3p - (c-1)(c-4)/2,     c = |S| - 2p,
and the quantities of the sign argument: even R-secants (r in {2,4}), R-points on no even R-secant
('R-clean'), and the bound e + 3u >= rho - (p-1)/2 of the external notes (sts_sign section 4).
usage: python3 accounting.py file.jsonl
"""
import sys, json
from cubics import plane


def main():
    for line in open(sys.argv[1]):
        rec = json.loads(line)
        if rec.get('verdict') != 'SAT':
            continue
        p = rec['p']
        pts, idx, lines = plane(p)
        X = set(idx[tuple(P)] for P in rec['X'])
        S = set(idx[tuple(P)] for P in rec['S'])
        R = S - X
        N, rho, s = len(X), len(R), len(S)
        u, c = p + 1 - N, s - 2 * p
        n = {}
        even_pts = set()
        for l in lines:
            i, r = len(X.intersection(l)), len(R.intersection(l))
            n[(i, r)] = n.get((i, r), 0) + 1
            if r in (2, 4):
                even_pts |= R.intersection(l)
        g = lambda i, r: n.get((i, r), 0)
        lhs = g(0, 2) + 2 * g(0, 3) + 3 * g(0, 4) + 2 * g(3, 0) + g(2, 0) - g(2, 2)
        rhs = p + u * (rho - p - 1)
        D = g(3, 0) + g(2, 0) + g(2, 1) + g(1, 1) + g(1, 2) + g(0, 2) + g(0, 3)
        Dform = 3 * p - (c - 1) * (c - 4) // 2
        E2 = g(2, 2) + g(1, 2) + g(0, 2)
        E4 = g(0, 4)
        clean = rho - len(even_pts)
        print(f"p={p} class={rec['class']} N={N} rho={rho} s={s} c={c} u={u}")
        print("   n_(i,r):", {f"{i}{r}": v for (i, r), v in sorted(n.items())})
        print(f"   identity (*): lhs={lhs} rhs={rhs} ok={lhs == rhs};  D={D} formula={Dform} ok={D == Dform}")
        print(f"   even R-secants: r=2: {E2} (of which tangents (2,2): {g(2,2)}), r=4: {E4}; "
              f"R-clean points: {clean} of {rho}; needed for the sign argument: more than (p-1)/2 = {(p-1)//2} balanced")


if __name__ == '__main__':
    main()
