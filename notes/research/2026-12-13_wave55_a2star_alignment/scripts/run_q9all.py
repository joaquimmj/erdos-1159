"""All 24 stored q = 9 (1..4)-sets of sets_q9.json (W30), census as in run_witnesses.py -> ../out/census_q9all.jsonl."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import a2core as A, run_witnesses as R
F = A.Field(9); P = F.all_points()
d = json.load(open(os.path.join(A.RES, '2026-12-12_wave30_closure', 'data', 'sets_q9.json')))
fn = os.path.join(R.OUT, 'census_q9all.jsonl')
with open(fn, 'w') as g:
    for i, x in enumerate(d):
        rec = R.census('q9_all_%d' % i, F, P[sorted(x)], None)
        b = rec.get('best_adm') or {}
        print(i, rec['s'], rec.get('C'), 'Nd', rec.get('Nd_max'), 'aligned', b.get('size'), 'd0', b.get('d0'), 'B', b.get('B'),
              'null', rec.get('null_adm'), flush=True)
        g.write(json.dumps(rec, default=float) + '\n')
