"""Track option (b): F_p-rank of the span of the k-lines (load k) of a (1..4)-set inside F_p^N
(full plane, not restricted to S), against random line sets of the same size.
Partial repeat of W26-coding-schur / W46-prank-sg-invariant (those use the S-restricted matrix).
Output out/prank4.txt"""
import os, json, random
import numpy as np
from pg import plane, read_txt, loads, W32DATA

def rank_mod_p(M, p):
    M = M.copy() % p; r = 0; rows, cols = M.shape
    for c in range(cols):
        piv = np.nonzero(M[r:, c])[0]
        if len(piv) == 0: continue
        i = r + piv[0]; M[[r, i]] = M[[i, r]]
        M[r] = (M[r] * pow(int(M[r, c]), p - 2, p)) % p
        nz = np.nonzero(M[:, c])[0]
        for i in nz:
            if i != r: M[i] = (M[i] - M[i, c] * M[r]) % p
        r += 1
        if r == rows: break
    return r

out = open(os.path.join(os.path.dirname(__file__), '..', 'out', 'prank4.txt'), 'w')
def go(PL, S, lab):
    p = PL.p; ld = loads(PL, S); rnd = random.Random(1)
    inc = np.zeros((PL.N, PL.N), dtype=np.int64)
    for li, L in enumerate(PL.lines): inc[li, L] = 1
    res = []
    for name, sel in [('t4', [l for l in range(PL.N) if ld[l] == 4]), ('Delta', [l for l in range(PL.N) if ld[l] in (2, 3)]),
                      ('t1', [l for l in range(PL.N) if ld[l] == 1])]:
        rk = rank_mod_p(inc[sel], p)
        rr = [rank_mod_p(inc[rnd.sample(range(PL.N), len(sel))], p) for _ in range(5)]
        res.append('%s: n=%d rank=%d random=%s' % (name, len(sel), rk, rr))
    line = '%-22s p=%d s=%d dimC=%d | ' % (lab, p, len(S), (p * p + p + 2) // 2) + ' ; '.join(res)
    print(line, flush=True); out.write(line + '\n')
for q, fn in [(7, 'q7_cap4.txt'), (11, 'q11_cap4.txt')]:
    PL = plane(q); go(PL, read_txt(os.path.join(W32DATA, fn), PL), fn)
PL = plane(7)
d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'out', 'gen_sets_p7.json')))
for s, sets in sorted(d.items(), key=lambda a: int(a[0])):
    for k, S in enumerate(sets[:2]):
        go(PL, S, 'gen_p7_s%s#%d' % (s, k))
