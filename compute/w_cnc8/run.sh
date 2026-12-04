#!/bin/bash
# part W adaptive cube-and-conquer for q=13 cases (cnc_case.py): march_cu -d $DEPTH cubes per (t,K) item, CaDiCaL +
# DRAT + drat-trim per cube, re-cubing (-d $DEPTH2) of cubes that hit the first cap, coverage checks by drat-trim.
# Cases to run: compute/w_cnc/cases.txt, one line "k s depth depth2 caps" (e.g. "9 28 8 6 900,2400"; the largest cap must stay <= 2400 s: a node started just before the deadline then still ends before the job limit); all its lines
# are processed in order. Each runner runs 4 workers (4 vCPU): worker w of chunk c is global chunk 4c+w of 4*chunks.
# Closure is decided afterwards by check_cnc.py on all logs (see DISPATCH.md); nothing is a proof by itself.
set -u
D=$(dirname "$0"); chunk=$1; chunks=$2
cmp -s $D/gen_cube.py src/gen_cube.py || { echo "ABORT: $D/gen_cube.py differs from src/gen_cube.py"; exit 1; }
python3 $D/test_knuth.py || { echo "ABORT: test_knuth failed"; exit 1; }
if [ ! -x "$TOOLS/march_cu" ]; then  # march_cu (Heule, github.com/marijnheule/CnC); -fcommon needed with gcc >= 10
  git clone -q https://github.com/marijnheule/CnC.git /tmp/CnC && git -C /tmp/CnC checkout -q 705b60c6491ef2b61988b3ce6ac674be1b90571d \
  && { make -s -C /tmp/CnC/march_cu CFLAGS="-std=gnu17 -O3 -fno-strict-aliasing -DNDEBUG -fcommon -Wno-error=implicit-function-declaration -Wno-error=implicit-int -Wno-error=int-conversion -Wno-error=incompatible-pointer-types" > /tmp/march_build.log 2>&1 || { gcc --version | head -1; tail -30 /tmp/march_build.log; }; }
  mkdir -p /tmp/wtools; ln -sf $TOOLS/cadical $TOOLS/drat-trim /tmp/CnC/march_cu/march_cu /tmp/wtools/; export TOOLS=/tmp/wtools
fi
test -x $TOOLS/march_cu || { echo "ABORT: march_cu build failed"; exit 1; }
NW=${WORKERS:-4}; mkdir -p out
TODO=; [ -s $D/todo.txt ] && TODO=$D/todo.txt   # resume run: only the 'todo' nodes listed there (copied from earlier logs)
start=$(date +%s)
while read -r k s depth depth2 caps items; do
  [ -z "${k:-}" ] && continue; case "$k" in \#*) continue;; esac
  left=$(( 19800 - ($(date +%s) - start) ))   # stop starting new cubes ~1 h before the 5 h 45 min job limit
  for w in $(seq 0 $((NW - 1))); do
    python3 $D/cnc_case.py $k $s $((chunk * NW + w)) $((chunks * NW)) --depth $depth --depth2 $depth2 --caps $caps ${items:+--items $items} \
      --checkcap 2400 --deadline $((left - 5400)) --work out/w$w ${TODO:+--todo $TODO} < /dev/null > out/cnc_${k}-${s}_c${chunk}_w$w.txt 2>&1 &
  done
  wait
  cat out/cnc_${k}-${s}_c${chunk}_w*.txt
done < ${CASES_FILE:-$D/cases.txt}
for m in $(find out -name '*.model'); do
  python3 src/extract_model.py 13 "$m" > "${m%.model}.set.txt"; echo "SAT model $m: $(python3 src/verify.py "${m%.model}.set.txt" 13 4 2>&1 | tail -1)"; done
exit 0
