#!/bin/bash
# compute/c17inv: PG(2,17) cap-4 blocking sets invariant under an involution (12 cases) + controls. See README.md.
# usage (repo root): bash compute/c17inv/run.sh <chunk> <chunks>     chunk i -> line i of cases.txt (chunks ignored)
# Needs $TOOLS/cadical (compute.yml tools=yes), gcc, git, python3. Checkers: pinned lrat-check-strict + lrat-trim, built
# by compute/xcc/tools.sh unless LRAT and TRIM are already set in the environment.
# Env: LIMIT (CaDiCaL wall limit, s; default 20400 = 340 min, capped so the job ends before the 355-min timeout),
#      CADICAL (default $TOOLS/cadical), WORK (default out/c17inv), BUILD_ALLOW (s reserved for the build step, 600).
# Prints one line per case:  CASE <id> <SAT|UNSAT|UNKNOWN|...> <checker verdict> <seconds> <sha256 of proof or witness>
# Evidence: UNSAT only with UNSAT-CERTIFIED (both LRAT checkers); SAT only with src/verify.py OK. Anything else is not
# evidence; UNKNOWN (time limit) is no evidence of anything.
chunk=$1; D=compute/c17inv; T0=$SECONDS
line=$(grep -v '^#' $D/cases.txt | awk -v c="$chunk" '$1==c')
[ -z "$line" ] && { echo "no case for chunk $chunk"; exit 0; }
set -- $line; ID=$2; Q=$3; C=$4; CLS=$5; K=$6; EXP=$7
WORK=${WORK:-out/c17inv}; mkdir -p $WORK
echo "PARAMS chunk=$chunk id=$ID q=$Q C=$C cls=$CLS case=$K expected=$EXP cpus=$(nproc) mem=$(free -g 2>/dev/null | awk '/Mem/{print $2"G"}') disk_free=$(df -h . | awk 'NR==2{print $4}')"
echo "SRC invsat $(sha256sum $D/invsat.py | cut -c1-16) gen $(sha256sum $D/gen.py | cut -c1-16) solve $(sha256sum $D/solve.py | cut -c1-16) verify $(sha256sum src/verify.py | cut -c1-16)"
CNF=$WORK/$ID.cnf
META=$(python3 $D/gen.py cnf $Q $C $CLS $K $CNF) || { echo "CASE $ID ERROR GEN-FAILED 0 -"; exit 0; }
echo "META $ID $META"
if [ -z "$LRAT" ] || [ -z "$TRIM" ]; then
  export XB=${XB:-${TMPDIR:-/tmp}/c17inv_bin}
  source compute/xcc/tools.sh || { echo "CASE $ID ERROR TOOLS-FAILED 0 -"; exit 0; }
fi
export LRAT TRIM
export CADICAL=${CADICAL:-$TOOLS/cadical}
[ -x "$CADICAL" ] || { echo "CASE $ID ERROR NO-CADICAL 0 -"; exit 0; }
echo "TOOLS cadical $($CADICAL --version) bin $(sha256sum $(readlink -f $CADICAL) | cut -c1-16)"
LIMIT=${LIMIT:-20400}
# whole job: 355 min = 21300 s; reserve BUILD_ALLOW for the build step, the time already used here, and 600 s for checks
CAP=$((21300 - ${BUILD_ALLOW:-600} - (SECONDS - T0) - 600))
[ $LIMIT -gt $CAP ] && LIMIT=$CAP
echo "LIMIT $ID cadical wall limit ${LIMIT}s"
R=$(python3 $D/solve.py $CNF $LIMIT $WORK/$ID.model)
echo "SOLVE $ID $R"
st=$(python3 -c "import json,sys;print(json.loads(sys.argv[1])['status'])" "$R")
vd=$(python3 -c "import json,sys;print(json.loads(sys.argv[1])['verdict'])" "$R")
secs=$(python3 -c "import json,sys;print(json.loads(sys.argv[1])['solve_s'])" "$R")
psha=$(python3 -c "import json,sys;print(json.loads(sys.argv[1]).get('proof_sha256') or '-')" "$R")
case "$st" in
  UNSATISFIABLE)
    if [ "$vd" = UNSAT-CERTIFIED ]; then out=UNSAT; else out=UNSAT_UNCHECKED; fi
    echo "CASE $ID $out $vd $secs $psha" ;;
  SATISFIABLE)
    W=$WORK/$ID.witness.txt
    WJ=$(python3 $D/gen.py wit $Q $C $CLS $WORK/$ID.model $W)
    echo "WITNESS $ID $WJ"
    v=$(python3 src/verify.py $W $Q $C 2>&1 | tail -2 | tr '\n' ' ')
    echo "VERIFY $ID src/verify.py: $v"
    wsha=$(sha256sum $W | cut -d' ' -f1)
    if [[ "$v" =~ (^|[[:space:]])OK([[:space:]]|$) ]] && ! [[ "$v" =~ FAIL ]] && [ "$vd" = SAT-UNVERIFIED ]; then
      echo "CASE $ID SAT VERIFY-OK $secs $wsha"
    else
      echo "CASE $ID SAT_UNVERIFIED VERIFY-FAIL $secs $wsha"
    fi ;;
  *) echo "CASE $ID UNKNOWN NONE $secs -" ;;
esac
if [ "$EXP" != open ]; then
  got=$(echo "$st" | sed 's/UNSATISFIABLE/UNSAT/;s/SATISFIABLE/SAT/')
  [ "$got" = "$EXP" ] && echo "CONTROL $ID expected $EXP got $got PASS" || echo "CONTROL $ID expected $EXP got $got MISMATCH"
fi
rm -f $CNF $WORK/$ID.model
exit 0
