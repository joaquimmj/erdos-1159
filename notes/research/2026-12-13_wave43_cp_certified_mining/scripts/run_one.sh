#!/bin/bash
# usage: run_one.sh q C sb timelimit_s workdir RS VERIPB
q=$1; C=$2; sb=$3; tl=$4; W=$5; RS=$6; VP=$7
S=$(cd "$(dirname "$0")" && pwd)
b=$W/q${q}_C${C}_sb${sb}
python3 $S/mkinst.py $q $C $sb $b | tee $b.info
nb=$(sed -n 's/.*base rows \([0-9]*\).*/\1/p' $b.info)
start=$(date +%s.%N)
nice -19 timeout $tl $RS --proof-log=$b.rs.pbp $b.solver.opb > $b.rs.log 2>&1
end=$(date +%s.%N)
grep -E "^s |^c conflicts|^c cpu time" $b.rs.log
echo "rs wall $(echo "$end - $start" | bc)"
if grep -q "^s UNSAT" $b.rs.log; then
  python3 $S/wrap_proof.py $q $C $nb $b.rs.pbp $b.pbp
  ls -la $b.pbp | awk '{print "proof bytes", $5}'
  start=$(date +%s.%N)
  nice -19 $VP $b.base.opb $b.pbp 2>&1 | tail -2
  end=$(date +%s.%N)
  echo "veripb wall $(echo "$end - $start" | bc)"
fi
