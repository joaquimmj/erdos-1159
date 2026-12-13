"""Merge the part files of one cube-and-conquer run; check that every cube index 0..n-1 is present
exactly once with v = UNSAT and lrat = VERIFIED; print the aggregate sha256 over (cnf_sha + proof_sha)
in cube order, plus timing totals.
usage: python3 agg.py file1.jsonl [file2.jsonl ...]"""
import sys, json, hashlib

recs, n, tag = {}, None, None
for fn in sys.argv[1:]:
    for line in open(fn):
        d = json.loads(line)
        if 'header' in d:
            n, tag = d['cubes'], d['header']
        elif 'cube' in d:
            assert d['cube'] not in recs, 'duplicate cube %d' % d['cube']
            recs[d['cube']] = d
missing = [i for i in range(n) if i not in recs]
bad = [i for i, d in recs.items() if not (d['v'] == 'UNSAT' and d.get('lrat') == 'VERIFIED')]
agg = hashlib.sha256()
for i in range(n):
    if i in recs and i not in bad:
        agg.update((recs[i]['cnf_sha'] + recs[i]['proof_sha']).encode())
ok = not missing and not bad
print(json.dumps(dict(run=tag, cubes=n, verified=len(recs) - len(bad), missing=len(missing), bad=bad[:10],
                      verdict='UNSAT-LRAT (all cubes)' if ok else 'INCOMPLETE',
                      solve_s=round(sum(d['solve'] for d in recs.values()), 1),
                      check_s=round(sum(d.get('check', 0) for d in recs.values()), 1),
                      max_proof_mb=max((d.get('proof_mb', 0) for d in recs.values()), default=0),
                      total_proof_mb=round(sum(d.get('proof_mb', 0) for d in recs.values()), 1),
                      agg_sha=agg.hexdigest() if ok else None)))
