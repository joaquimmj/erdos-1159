"""(1) check the identity 3|U| = T(p+1) + p + 2 t2 + t3 (T = s-p-1) on every stored set;
(2) for prime p, range of the U-excess E_U = |U| - ceil(T/3)(p+1) over moment-feasible type vectors at each s,
    the Ball threshold (p+1)/2, and (for p = 13) the best t-fold blocking sets found by tfold.py.
    The labels "Ball cuts some types" / "KILLED" are printed only for s <= 2p+1 (hypothesis of Lemma 2: U line-free);
    for s >= 2p+2 the Ball bound is not applicable and the line is marked "n/a".
Usage: python3 excess.py"""
import math
from sympy import isprime
from window import types
from derived import load_sets, analyse

def EU(p, s, t2, t3):
    T = s-p-1; t = -(-T//3)
    num = T*(p+1)+p+2*t2+t3
    assert num % 3 == 0
    return num//3 - t*(p+1)

if __name__ == '__main__':
    bad = 0; n = 0
    for q in (5, 7, 9, 11):
        for tag, S in load_sets(q):
            r = analyse(q, S); t1, t2, t3, t4 = r['t']
            n += 1
            if 3*r['U'] != (r['s']-q-1)*(q+1)+q+2*t2+t3: bad += 1
    print(f"identity 3|U| = T(q+1)+q+2t2+t3 checked on {n} stored sets, failures: {bad}")
    tf13 = {2: 11, 3: 12, 4: 12, 5: 14, 6: 13, 7: 12, 8: 14}   # excess of best t-fold sets found (tfold_q13.out)
    for p in (13, 17, 19, 23, 101, 1009):
        print(f"== p = {p}  Ball threshold (p+1)/2 = {(p+1)/2}  (cut labels only for s <= 2p+1 = {2*p+1})")
        for s in range(p, 3*p+5):
            ts = types(p, s)
            if not ts: continue
            E = [EU(p, s, a[1], a[2]) for a in ts]
            T = s-p-1; t = -(-T//3)
            line = f"s={s} a={s-2*p:+d} T%3={T%3} t={t} f={ts[0][1]+ts[0][2]} E_U in [{min(E)},{max(E)}]"
            if s > 2*p+1: line += "  n/a (s > 2p+1, Lemma 2 fails)"
            else:
                if min(E) < (p+1)/2: line += "  <- Ball cuts some types"
                if max(E) < (p+1)/2: line += "  KILLED"
            if p == 13 and t in tf13: line += f"  | t-fold set w/o line found with excess {tf13[t]}"
            if p <= 23 or abs(s-2*p-2) <= 1 or max(E) < (p+1)/2 + 2: print(line)
