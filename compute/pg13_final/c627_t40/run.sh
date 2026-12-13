#!/bin/bash
# Chunk driver of the 6-27 / t4 = 40 LRAT route for the generic compute.yml workflow (tools = no: this script builds
# its own pinned tools).  usage (repo root): bash compute/pg13_final/c627_t40/run.sh <chunk> <chunks>
# env: ITEMS  item list, 'F:a-b,F:c,...' over (F, IDX) = (0..6, 0..1176); default: the contents of todo.txt in this
#             directory if it exists (compute.yml passes no environment), else all 8,239 cubes;
#      PAR    items in parallel (default 2: CaDiCaL + lrat-check-strict keep the whole formula and the live proof
#             clauses in memory), TO per-item cap in s (default 7200), BUDGET s after which no item starts (16800).
# Prints the TOOLS lines (compute/xcc/tools.sh: pinned lrat-check-strict and lrat-trim), the CaDiCaL pin, one R640 line
# per item (run640.sh: sha256 and size of every LRAT proof, streamed into both checkers and not stored; one proof is
# of the order of 1 GB compressed), and a summary.
chunk=$1; chunks=$2; D=compute/pg13_final/c627_t40
export PAR=${PAR:-2} TO=${TO:-7200} BUDGET=${BUDGET:-16800}
echo "repo $(git rev-parse HEAD 2>/dev/null) c627_t40 chunk $chunk/$chunks PAR=$PAR TO=$TO BUDGET=$BUDGET nproc $(nproc)"
export XB=${XB:-$PWD/out/xb}; mkdir -p $XB out/proofs
source compute/xcc/tools.sh || { echo "TOOLS FAILED"; exit 1; }
CADICAL_PIN=e4d9bd93af444c6575a908a24da2c4130cb2a1c7
( cd $XB/cadical-src && git checkout -q $CADICAL_PIN && ./configure > /dev/null 2>&1 && make -j2 > /dev/null 2>&1 ) || { echo "CADICAL BUILD FAILED"; exit 1; }
export CADICAL=$XB/cadical-src/build/cadical
echo "TOOLS cadical $(git -C $XB/cadical-src rev-parse HEAD) version $($CADICAL --version) bin $(sha256sum $CADICAL | cut -c1-16)"
echo "TOOLS gen640 $(sha256sum $D/gen640.py | cut -c1-16) gen_cube $(sha256sum compute/e627t39/gen_cube.py | cut -c1-16) run640 $(sha256sum $D/run640.sh | cut -c1-16)"
[ -z "$ITEMS" ] && [ -s $D/todo.txt ] && ITEMS=$(tr -s ' \n' ',' < $D/todo.txt | sed 's/,$//')
python3 - "$chunk" "$chunks" "${ITEMS:-}" > out/items_$chunk.txt <<'PY'
import sys
ch, n, spec = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
items = [(f, i) for f in range(7) for i in range(1177)]
if spec.strip(','):
    items = []
    for t in [t for t in spec.split(',') if t]:
        f, _, r = t.partition(':'); a, _, b = r.partition('-'); items += [(int(f), i) for i in range(int(a), int(b or a) + 1)]
for j, (f, i) in enumerate(items):
    if j % n == ch: print(f, i)
PY
echo "chunk $chunk: $(wc -l < out/items_$chunk.txt) items"
start=$(date +%s); export start D
one() {
  set -- $1
  if [ $(( $(date +%s) - start )) -gt $BUDGET ]; then printf 'R640\tF%s_c%s\tNOT-STARTED\n' $1 $2; return; fi
  bash $D/run640.sh F$1_c$2 out/proofs -- $1 --cube2 $2
}
export -f one
tr '\n' '\0' < out/items_$chunk.txt | xargs -0 -P $PAR -I{} bash -c 'one "{}"' | tee out/res_$chunk.txt || true
echo "summary chunk $chunk: $(grep -c $'\tUNSAT\t' out/res_$chunk.txt) unsat-verified, $(grep -c $'\tTIMEOUT\t' out/res_$chunk.txt) timeout, $(grep -c 'NOT-STARTED' out/res_$chunk.txt) not started, $(grep -c $'\tSAT\t' out/res_$chunk.txt) sat, of $(wc -l < out/items_$chunk.txt), $(( $(date +%s) - start )) s"
