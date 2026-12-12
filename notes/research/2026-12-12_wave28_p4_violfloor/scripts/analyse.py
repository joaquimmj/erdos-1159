#!/usr/bin/env python3
"""Parse hk/vf logs in ../data, tabulate e_K upper bounds, fit e_K = a*p^b per K, and the W2 amplification bound
c <= K*(floor(ln N/ln(N/e_K))+1) (rigorous given a verified witness; W2-amplif). Run from scripts/."""
import re, glob, math, os
import numpy as np
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
rows = {}
for f in sorted(glob.glob(os.path.join(D, 'hk_p*_K*.log'))):
    txt = open(f).read()
    m = re.search(r'RESULT p=(\d+) K=(\d+) T=([\d.]+) it=(\d+) start=(\d+) best=(\d+) size=(\d+) maxload=(\d+) maxconc=(\d+)', txt)
    if not m: continue
    p, K, T, it, st, b, sz, ml, mc = m.groups(); p, K = int(p), int(K)
    cps = dict((int(a), int(c)) for a, c in re.findall(r'cp t=(\d+) best=(\d+)', txt))
    rows[(p, K)] = dict(T=float(T), it=int(it), start=int(st), e=int(b), size=int(sz), maxconc=int(mc), cps=cps)
print("p K | greedy_start e_K_ub e/N e/p | size maxconc | e at t=1,10,30s | amp bound")
for (p, K), r in sorted(rows.items()):
    N = p*p+p+1; e = r['e']
    amp = K*(math.floor(math.log(N)/math.log(N/e))+1) if e > 0 else K
    cp = [r['cps'].get(t, '-') for t in (1, 10, 30)]
    print(f"{p:4d} {K} | {r['start']:6d} {e:6d} {e/N:.4f} {e/p:7.2f} | {r['size']:5d} {r['maxconc']:3d} | {cp} | c<={amp}")
print()
for K in (5, 6, 7):
    pts = [(p, r['e']) for (p, k), r in rows.items() if k == K and r['e'] > 0]
    if len(pts) < 3: continue
    ps = np.array([a for a, _ in pts], float); es = np.array([b for _, b in pts], float)
    b, a = np.polyfit(np.log(ps), np.log(es), 1)
    big = ps >= 199
    b2 = np.polyfit(np.log(ps[big]), np.log(es[big]), 1)[0] if big.sum() >= 3 else float('nan')
    fr = es/(ps*ps+ps+1)
    print(f"K={K}: fit e ~ {math.exp(a):.3g} p^{b:.2f} (all p); slope on p>=199: {b2:.2f}; e/N = " + ", ".join(f"{int(x)}:{y:.3f}" for x, y in zip(ps, fr)))
