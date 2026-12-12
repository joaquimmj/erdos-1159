"""U-excess and defect counts of the repo's cap-4 sets in non-prime planes PG(2,8), PG(2,16), PG(2,27)
(sets and plane code from the wave-19 directory, read only).  Usage: python3 nonprime.py"""
import sys, json, os
W19 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '2026-12-10_wave19_charfilter_proofmining', 'W19-charfilter')
sys.path.insert(0, W19)
from gf import PG
for q in (8, 16, 27):
    G = PG(q)
    sets = json.load(open(os.path.join(W19, f'sets_q{q}.json')))
    seen = set()
    for S in sets:
        Ss = set(S); s = len(S)
        x = [sum(1 for P in l if P in Ss) for l in G.L]
        assert min(x) >= 1 and max(x) <= 4
        t = [x.count(k) for k in range(1, 5)]
        T = s-q-1; tt = -(-T//3); U = t[1]+t[2]+t[3]
        key = (s, tuple(t))
        if key in seen: continue
        seen.add(key)
        print(f"q={q} s={s} a={s-2*q:+d} types={tuple(t)} f={t[1]+t[2]} 2t2+t3={2*t[1]+t[2]} t={tt} |U|={U} "
              f"E_U={U-tt*(q+1)} (q+1)/2={(q+1)/2}")
