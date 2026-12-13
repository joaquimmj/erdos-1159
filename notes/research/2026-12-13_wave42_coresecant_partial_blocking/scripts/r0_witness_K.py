"""Do the wave-34 c2 R0 witnesses F (regenerated with c2's own generator and seeds: repo cap-5 set trimmed, or greedy
blocking sets of max load 5/6) satisfy the K-demand?  For a point P of F: sum_{L∋P}(x_L-1) = s-1 gives
3(n3+n4) = s-1-n2+n3 - sum_{k>=5}(k-1-... ) ; precisely the exact demand 3(n3+n4) >= s-1-n2 holds iff
n3(P) >= sum_{k>=5} (k-1) n_k(P)   [Lemma K1].  The brief's weaker demand n3+n4 >= r - n2 is also reported."""
import sys, random, os
from kcommon import *
relaxF = None
import importlib.util
spec = importlib.util.spec_from_file_location('relaxF', os.path.join(C2, 'relaxF.py'))
relaxF = importlib.util.module_from_spec(spec); spec.loader.exec_module(relaxF)

def evalF(G, F):
    s = len(F); x, prof = profile(G, F)
    bad_ex = bad_br = 0; worst = 0
    for P in F:
        c = prof[P] + [0]*8
        m = c[3] + c[4]
        d_ex, d_br = kdemand(s, c)
        lhs = c[3]; rhs = sum((k-1)*c[k] for k in range(5, len(c)))
        assert (3*m >= s-1-c[2]) == (lhs >= rhs)            # Lemma K1 check
        if m < d_ex: bad_ex += 1; worst = max(worst, d_ex - m)
        if m < d_br: bad_br += 1
    tt = [x.count(k) for k in range(max(x)+1)]
    return tt, bad_ex, bad_br, worst

for p in (11, 13):
    G = PG(p)
    for s in range(2*p, 2*p+6):
        rnd = random.Random(p*1000+s)
        F = None
        for k in range(5):
            F = relaxF.greedy_blocking(G, s, rnd, 5)
            if F: break
        if F is None:
            for k in range(3):
                F = relaxF.greedy_blocking(G, s, rnd, 6)
                if F: break
        if F is None: print(p, s, 'no F'); continue
        tt, be, bb, w = evalF(G, F)
        t5p = sum(tt[5:])
        print(f"p={p} s={s} F hist={tt} lines>=5: {t5p} | 3t3={3*tt[3]} vs sum_k>=5 k(k-1)t_k={sum(k*(k-1)*tt[k] for k in range(5,len(tt)))}"
              f" | points violating exact K-demand: {be}/{s} (max deficit {w}); violating brief demand: {bb}/{s}", flush=True)
G = PG(13)
F = relaxF.read_set(G, os.path.join(RES, '..', '..', 'results', 'q13_cap5.txt'))
tt, be, bb, w = evalF(G, F)
print(f"repo q13 cap-5 set s={len(F)} hist={tt}: exact-demand violations {be}/{len(F)} (max deficit {w}), brief {bb}")
