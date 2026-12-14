#!/bin/sh
# Reproduce the SAT runs of memo.md (one core, nice 19).  CADICAL must point to a CaDiCaL binary.
# Usage: CADICAL=path/to/cadical sh run_all.sh workdir
W=${1:-work}; mkdir -p "$W"; CAD=${CADICAL:-cadical}
run() { # name timeout cnf q mode A
  t0=$(date +%s); timeout "$2" nice -n 19 "$CAD" -q "$3" > "$W/$1.model"; r=$?
  echo "$1 rc=$r secs=$(( $(date +%s) - t0 ))"
  [ $r = 10 ] && python3 check.py "$4" 6 "$5" "$6" "$W/$1.model"
}
for q in 9 11 13 17 19 23 27; do
  python3 enc.py $q 6 out 0 100000 "$W/a.cnf" - 1 >/dev/null;       run m_${q}_out 60 "$W/a.cnf" $q out 3     # light pencil, V not in S
  python3 enc.py $q 6 in  0 100000 "$W/a.cnf" - 1 >/dev/null;       run m_${q}_in  60 "$W/a.cnf" $q in 4      # V in S, <=1 line of load >=5
  python3 enc.py $q 6 out 0 100000 "$W/a.cnf" - 1 3 >/dev/null;     run me_${q}    60 "$W/a.cnf" $q out 3     # all verticals exactly 3
  python3 enc.py $q 6 out 0 100000 "$W/a.cnf" 3 1 3 0 1 >/dev/null; run mf_${q}_out 60 "$W/a.cnf" $q out 3    # all q+1 pencil lines exactly 3
  python3 enc.py $q 6 in  0 100000 "$W/a.cnf" 4 1 4 0 1 >/dev/null; run mf_${q}_in 60 "$W/a.cnf" $q in 4      # V in S, all q+1 pencil lines exactly 4
done
for q in 29 31 37 41; do python3 enc.py $q 6 out 0 100000 "$W/a.cnf" - 1 >/dev/null; run m_${q}_out 120 "$W/a.cnf" $q out 3; done
for spec in "29 2 1" "29 7 1" "31 3 1" "31 5 1" "37 3 1" "37 4 1" "37 6 1" "37 9 1" "37 6 2" "37 4 3" "37 12 5" \
            "41 5 1" "41 8 1" "41 5 2" "41 5 4" "41 5 0" "41 10 9" "41 10 3" "41 4 3" "41 8 3" "41 20 3" \
            "43 7 1" "43 6 1" "43 7 2" "43 7 6" "43 7 3" "43 14 13" "43 21 3" "43 42 3" "43 14 3" \
            "47 23 3" "53 26 3" "59 29 3" "59 58 3" "59 29 5"; do
  set -- $spec; python3 symenc.py $1 6 $2 $3 "$W/s.cnf" >/dev/null; run ms_$1_$2_$3 30 "$W/s.cnf" $1 out 3
done
