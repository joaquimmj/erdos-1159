"""Attempt A4: small-weight codewords of the line code C(2,p) (Chouinard gap, Szonyi-Weiner Cor 4.10,
Bagchi) applied to load-class codewords c_lambda = sum_L lambda(x_L) [L] of a (1..C)-set.
The point value of c_lambda at P is sum_j lambda_j v_j(P) (mod p). For lambda supported on the defect loads
2..C-1 the support of c_lambda is contained in the union of the defect lines, and (Prop A4) equals it up to the
points where sum_j lambda_j v_j(P) is a nonzero multiple of p.
Computes, on the prime witnesses, wt(c_lambda) for several lambda, the size of the union of the lines used,
and the threshold 4p-22 of Szonyi-Weiner Cor 4.10. Writes ../data/a4_defect_codeword.json."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common
import numpy as np

out = {}
for lab, q, S in common.witnesses(maxper=1):
    if q in (9, 27):
        continue
    G = common.plane(q); p = q
    x = G.loads(S); C = int(x.max())
    I = G.I.astype(np.int64)                    # I[line, point]
    lams = {}
    for j in range(2, C):
        lam = np.zeros(C + 1, dtype=np.int64); lam[j] = 1; lams[f'e{j}'] = lam
    lam = np.zeros(C + 1, dtype=np.int64)
    for j in range(2, C):
        lam[j] = (j - 1) % p
    lams['defect_linear'] = lam                 # (x-1) on defect lines only
    lam = np.zeros(C + 1, dtype=np.int64); lam[2] = 2; lam[3] = 1 if C >= 4 else 0
    lams['2v2+v3'] = lam
    rows = {}
    for name, lam in lams.items():
        w_line = lam[x]
        val = (w_line @ I) % p                  # value at each point
        used = w_line % p != 0
        union = int((I[used].sum(0) > 0).sum())
        rows[name] = dict(n_lines=int(used.sum()), weight=int((val != 0).sum()), union=union)
    out[lab] = dict(p=p, s=len(S), C=C, threshold_4p_22=4 * p - 22, codewords=rows)
    print(lab, 'p', p, 's', len(S), 'C', C, {k: (v['n_lines'], v['weight'], v['union']) for k, v in rows.items()}, '4p-22 =', 4 * p - 22)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'a4_defect_codeword.json'), 'w'), indent=1)
