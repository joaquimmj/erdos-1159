#!/usr/bin/env bash
# Prime-order classes r = 2, 3 of PGL(3,q), q = 17, 19: is some cap-4 blocking set <g>-invariant?
# usage (from the repo root): run.sh <chunk> <chunks>      chunk in 0..chunks-1; chunks=6 gives one class per chunk
# env: TOOLS (cadical, drat-trim)  SOLVE (default 11000 s)  DRAT (default 8000 s)
#      VARIANTS (default "0 300": plain gsat CNF and gsat + 300 lex-leader clauses, run in parallel)
#      ITEMS (default: every class of prime order 2 or 3 from cyc.py, q = 17 19; e.g. ITEMS="11:0" for the Klein control)
#      OUT (work dir for CNFs/proofs; default /mnt/sym1719 if usable, else ./sym1719_out)
# Output: one line per class  ITEM q=.. class=.. d=.. verdict=..  {variant: {verdict, cnf_sha, proof_sha, drat, ...}}
# Evidence: UNSAT only with drat-trim "s VERIFIED"; SAT only with src/verify.py OK (both done inside gsat.solve).
set -u
chunk=$1; chunks=$2
HERE=$(cd "$(dirname "$0")" && pwd)
export TOOLS=${TOOLS:-tools/bin} PYTHONDONTWRITEBYTECODE=1
python3 -c 'import numpy' 2>/dev/null || { python3 -m venv /tmp/symvenv && /tmp/symvenv/bin/pip -q install --only-binary :all: numpy && export PATH=/tmp/symvenv/bin:$PATH; }
python3 -c 'import numpy' || { echo "ABORT: numpy not available"; exit 1; }
SOLVE=${SOLVE:-11000}; DRAT=${DRAT:-8000}; VARIANTS=${VARIANTS:-"0 300"}
if [ -z "${OUT:-}" ]; then
  OUT=/mnt/sym1719
  { sudo mkdir -p $OUT && sudo chown "$(id -u)" $OUT && touch $OUT/.w; } 2>/dev/null || OUT=$PWD/sym1719_out
fi
mkdir -p "$OUT"; df -h "$OUT" | tail -1
if [ -z "${ITEMS:-}" ]; then
  ITEMS=$(python3 -c "
import sys; sys.path.insert(0, 'results/symmetric_q17_19_23'); import cyc
print(' '.join(f'{q}:{i}' for q in (17, 19) for i, (d, t, A) in enumerate(cyc.classes(q)) if d in (2, 3)))")
fi
echo "ITEMS: $ITEMS"
[ -n "$ITEMS" ] || { echo "ABORT: empty ITEMS"; exit 1; }
n=0
for it in $ITEMS; do
  if [ $((n % chunks)) -eq "$chunk" ]; then
    q=${it%%:*}; ci=${it##*:}
    for v in $VARIANTS; do
      ( python3 "$HERE/lexgsat.py" "$q" "$ci" "$v" "$SOLVE" "$DRAT" "$OUT/q${q}_c${ci}_lex$v" > "$OUT/res_${q}_${ci}_$v.json" 2> "$OUT/err_${q}_${ci}_$v.txt" || true ) &
    done
    wait
    for v in $VARIANTS; do tail -5 "$OUT/err_${q}_${ci}_$v.txt" | tr -d '\r'; done
    python3 - "$OUT" "$q" "$ci" $VARIANTS <<'EOF' | tr -d '\r'
import sys, json
out, q, ci, vs = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
res, d = {}, '?'
for v in vs:
    try:
        r = json.loads(open(f'{out}/res_{q}_{ci}_{v}.json').read().strip().splitlines()[-1]); d = r['d']
        res[f'lex{v}'] = {k: r.get(k) for k in ('verdict', 'status', 'solve_s', 'drat', 'drat_s', 'cnf_sha', 'proof_sha',
                          'proof_bytes', 'vars', 'clauses', 'point_orbits', 'normalizer_order', 'gens', 'size', 'verify', 'set_file')}
    except Exception as e:
        res[f'lex{v}'] = {'verdict': 'ERROR', 'error': repr(e)}
vv = [x['verdict'] for x in res.values()]
best = next((b for b in ('SAT_VERIFIED', 'UNSAT_VERIFIED', 'SAT_VERIFY_FAILED', 'UNSAT_UNCHECKED', 'UNKNOWN') if b in vv), 'ERROR')
print(f'ITEM q={q} class={ci} d={d} verdict={best} ' + json.dumps(res, separators=(",", ":")))
EOF
    for f in "$OUT"/q${q}_c${ci}_lex*/*.set.txt; do [ -f "$f" ] && { echo "SET $f"; cat "$f"; }; done
  fi
  n=$((n + 1))
done
