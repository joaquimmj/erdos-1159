#!/bin/bash
# Orbit SAT for <g>-invariant cap-4 blocking sets, the cyclic classes left without a verdict at 60 s locally.
# usage (from repo root): bash compute/X_orbsat/run.sh <chunk> <chunks>; items = lines of items.jsonl, item i -> chunk i % chunks.
# mode proof: CaDiCaL with DRAT (solve <= T s), drat-trim (<= drat_T s); UNSAT counts only with "s VERIFIED".
# mode find : kissat without proof; only SAT (checked by src/verify.py) is evidence; UNSAT/UNKNOWN = no claim.
chunk=$1; chunks=$2; D=compute/X_orbsat
mkdir -p out
python3 - "$chunk" "$chunks" <<'PY'
import sys, json, os
sys.path.insert(0, 'compute/X_orbsat'); os.environ.setdefault('VERIFY', 'src/verify.py')
import gsat
gsat.VERIFY = 'src/verify.py'; gsat.TOOLS = os.environ['TOOLS']
ch, n = int(sys.argv[1]), int(sys.argv[2])
for i, l in enumerate(open('compute/X_orbsat/items.jsonl')):
    if i % n != ch: continue
    it = json.loads(l)
    r = gsat.solve(it['q'], 4, it.get('gens') or [it['A']], it['T'], tag=f"q{it['q']}_d{it['d']}_i{i}", outdir='out',
                   proof=(it['mode'] == 'proof'), drat_timeout=it['drat_T'] or None,
                   solver='cadical' if it['mode'] == 'proof' else 'kissat')
    r['item'] = i; r['d'] = it['d']; r['mode'] = it['mode']
    print('RESULT', json.dumps(r), flush=True)
    print(f"ITEM {i} q={it['q']} d={it['d']} verdict={r['verdict']} solve_s={r['solve_s']} drat={r.get('drat','-')} "
          f"cnf_sha={r['cnf_sha']} proof_sha={r.get('proof_sha','-')} size={r.get('size','-')}", flush=True)
PY
