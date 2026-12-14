# Known char-3 cap-4 sets: two graphs {(x, x^3)} u {(x, nu x^3)} (+ points at infinity) at q = 27, 81.
import sys, json, numpy as np
from pg3 import PG
def twograph(G, nu, Q=3):
    F = G.F; S = set()
    for x in range(G.q):
        y = F.pw(x, Q)
        S.add(G.idx[G.norm((x, y, 1))]); S.add(G.idx[G.norm((x, int(F.mul[nu, y]), 1))])
    return S
if __name__ == '__main__':
    out = {}
    for q in [27, 81]:
        G = PG(q); found = None
        for nu in range(2, q):
            S = twograph(G, nu)
            for extra in [[], [G.idx[(0, 1, 0)]], [G.idx[(1, 0, 0)]], [G.idx[(0, 1, 0)], G.idx[(1, 0, 0)]]]:
                T = S | set(extra); ld = G.loads(T)
                if ld.min() >= 1 and ld.max() <= 4:
                    found = (nu, sorted(T)); break
            if found: break
        print(q, 'nu', found[0], 's', len(found[1]), np.bincount(G.loads(found[1]), minlength=5))
        out[q] = found[1]
    json.dump({str(k): v for k, v in out.items()}, open('../sets/known.json', 'w'))
