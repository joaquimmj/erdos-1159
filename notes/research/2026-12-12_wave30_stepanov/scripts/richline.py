# Lemma G check: a line with n >= C+2 points of S forces at least n-C-1 dependencies among the interpolation
# conditions (sigma >= sum over lines of max(0, n_L - C - 1) when s(e+1) <= h0).  Compare random sets
# with and without a planted rich line, p = 13, 17; C = 5.
import random, json
from flag_interp import Interp, generic_e0, h0
from ff import loads
rng = random.Random(11)
for p, C, s in [(13, 5, 30), (17, 5, 40)]:
    I = Interp(p); G = I.G
    for planted in (0, 7, 9):
        for trial in range(2):
            if planted:
                L0 = rng.randrange(G.N); line = rng.sample(list(G.L[L0]), planted)
                rest = rng.sample([x for x in range(G.N) if x not in G.L[L0]], s - planted); S = line + rest
            else:
                S = rng.sample(range(G.N), s)
            ld = loads(G, S); pred = sum(max(0, n - C - 1) for n in ld)
            e0 = generic_e0(s, C); e = e0 - 1
            st = I.stats(S, C, e)
            print(json.dumps(dict(p=p, C=C, s=s, planted=planted, maxload=max(ld), e=e, h0=st['h0'], conds=st['conds'],
                                  rank=st['rank'], sigma=st['sigma'], predicted_lower_bound=pred)), flush=True)
