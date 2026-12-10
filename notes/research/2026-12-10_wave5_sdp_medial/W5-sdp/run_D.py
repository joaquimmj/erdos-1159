import sys, time, math
from sdp3 import Model
import direct
def Dvec(m):
    q = m.p; L0 = sorted(m.pl.lines[0]); e = {}
    for k in (2, 3):
        ex = m.excl(L0[:k], L0[k:])
        e = m.add(e, ex, m.N * math.comb(q + 1, k))
    return e
tri = '--tri' in sys.argv
for p in [int(a) for a in sys.argv[1:] if a.isdigit()]:
    m = Model(p, triple_anchor=tri, verbose=False)
    e = Dvec(m)
    st, v, y = direct.solve(m, obj_vec=e)
    st2, v2, y2 = direct.solve(m, obj_vec={k: -c for k, c in e.items()})
    print(p, 'minD', st, round(v, 4), 'maxD', st2, round(-v2, 4), 'threshold 3q+9/8 =', 3 * p + 9 / 8, 's at minD', m.N * y[m.cn([0])], flush=True)
