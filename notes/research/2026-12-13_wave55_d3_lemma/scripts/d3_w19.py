"""Run the D3 evaluation (d3_eval.evaluate) on the stored W19 (1..4)-sets at q = 8, 9, 16, 27
(notes/research/2026-12-10_wave19_charfilter_proofmining/W19-charfilter/sets_q*.json, point indices in the
wave-28 'common.py' convention), plus the Baer subplane of PG(2,9) (a (1..4)-set with D empty).
Usage: python3 d3_w19.py q [timelimit]"""
import sys, json, numpy as np
sys.path.insert(0, '.')
sys.path.insert(0, '../../2026-12-12_wave28_p3_char0/scripts')
import common as W28
from d3_eval import evaluate
import plane

class Adapter:
    def __init__(self, g):
        self.q = g.q; self.N = len(g.P)
        self.inc = np.zeros((self.N, self.N), dtype=np.int8)
        for j, L in enumerate(g.L): self.inc[j, L] = 1
    def loads(self, S):
        x = np.zeros(self.N, dtype=np.int64); x[list(S)] = 1
        return self.inc.astype(np.int64) @ x

q = int(sys.argv[1]); tl = float(sys.argv[2]) if len(sys.argv) > 2 else 60.0
g = W28.PG(q); P = Adapter(g)
sets = json.load(open('../../2026-12-10_wave19_charfilter_proofmining/W19-charfilter/sets_q%d.json' % q))
seen = set()
for k, S in enumerate(sets):
    key = tuple(sorted(np.bincount(P.loads(S), minlength=5)))  # crude dedup by load profile and size
    key = (len(S),) + tuple(np.bincount(P.loads(S), minlength=5))
    if key in seen: continue
    seen.add(key)
    evaluate(P, S, f"W19_q{q}_{k}", tl, ts=(2, 3, 4))
if q == 9:
    Q = plane.PG2(9)
    baer = [i for i, v in enumerate(Q.pts) if all(c in (0, 1, 2) for c in v)]
    evaluate(Q, baer, "Baer_PG(2,3)_in_PG(2,9)", tl, ts=(2, 3, 4))
