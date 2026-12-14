#!/bin/sh
# Regenerate a CNF, solve with CaDiCaL 3.1.0 writing a binary DRAT proof, check with drat-trim.
# usage: run_sat.sh CADICAL DRATTRIM WORKDIR q C B0|Ble2 [x:y1,y2 ...]
# Proofs are written to WORKDIR (outside the repository) and are not kept.
CAD=$1; DT=$2; W=$3; shift 3
q=$1; C=$2; SH=$3; shift 3
HERE=$(dirname "$0")
python3 "$HERE/gencnf.py" "$q" "$C" "$SH" "$W/inst.cnf" "$@"
sha256sum "$W/inst.cnf"
nice -n 19 "$CAD" -q "$W/inst.cnf" "$W/inst.drat" --binary=true; rc=$?
echo "cadical rc=$rc (20 = UNSAT, 10 = SAT)"
[ $rc -eq 20 ] && nice -n 19 "$DT" "$W/inst.cnf" "$W/inst.drat" | grep '^s'
