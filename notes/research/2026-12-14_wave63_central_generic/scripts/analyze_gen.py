"""Same as analyze.py, restricted to the CP-SAT-generated (1..4)-sets of PG(2,7) (out/gen_sets_p7.json).
Output out/analyze_gen.txt"""
import os, json
from pg import plane
import analyze
out = open(os.path.join(os.path.dirname(__file__), '..', 'out', 'analyze_gen.txt'), 'w')
PL = plane(7)
for s, sets in sorted(json.load(open(os.path.join(os.path.dirname(__file__), '..', 'out', 'gen_sets_p7.json'))).items(), key=lambda a: int(a[0])):
    for k, S in enumerate(sets):
        analyze.report(PL, S, 'gen_p7_s%s#%d' % (s, k), out, tl=10.0)
