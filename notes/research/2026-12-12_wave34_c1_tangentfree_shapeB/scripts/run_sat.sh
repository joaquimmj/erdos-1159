#!/bin/bash
# usage (env CADICAL, LRATCHECK, DRATTRIM = binaries): run_sat.sh q shape [cube]
# shape in {B0, Ble2, A}; writes the CNF to a temp dir, runs CaDiCaL with an LRAT proof; UNSAT -> lrat-check and a
# DRAT re-run checked by drat-trim; SAT -> independent witness check (checkmodel.py).
set -u; q=$1; sh=$2; D=$(cd "$(dirname "$0")" && pwd); W=$(mktemp -d)
python3 "$D/gencnf.py" "$q" "$sh" "$W/f.cnf" ${3:+--cube $3} >/dev/null
"$CADICAL" -q --lrat "$W/f.cnf" "$W/f.lrat" > "$W/out"; v=$(grep '^s' "$W/out")
if [ "$v" = "s UNSATISFIABLE" ]; then
  l=$("$LRATCHECK" "$W/f.cnf" "$W/f.lrat" 2>&1 | tail -1)
  "$CADICAL" -q "$W/f.cnf" "$W/f.drat" >/dev/null; d=$("$DRATTRIM" "$W/f.cnf" "$W/f.drat" | grep -ao 's [A-Z ]*VERIFIED' | head -1)
  echo "$q $sh ${3:-} UNSAT lrat:[$l] drat:[$d] cnf=$(sha256sum < "$W/f.cnf" | cut -c1-16)"
else python3 "$D/checkmodel.py" "$q" "$sh" 4 "$W/out" | head -1; fi
rm -rf "$W"
