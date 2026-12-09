#!/bin/bash
# Cost measurement (not evidence): sample items solved with kissat -n, without and with --t4set R (R from plan_t4.txt).
# usage: bash measure.sh  (env KISSAT, SC timeout seconds, PAR)
KISSAT=${KISSAT:-kissat}; SC=${SC:-1200}; PAR=${PAR:-4}; export KISSAT SC
one() {
  read k s ty M T B2 B3 t Z R <<< "$1"
  w=$(mktemp -d); a=(13 $k $s --p0type $ty --l1 $t --l2 $Z --pencil "$M;$T;$B2;$B3"); [ "$M" != "-" ] && a+=(--p0 $M)
  for v in none "$R"; do
    if [ $v = none ]; then python3 gen826allR.py "${a[@]}" > $w/c.cnf; else python3 gen826allR.py "${a[@]}" --t4set $v > $w/c.cnf; fi
    b=$(date +%s.%N); st=$({ timeout $SC $KISSAT -q -n $w/c.cnf 2>&1 || true; } | grep '^s ' | head -1); e=$(date +%s.%N)
    printf 'MEAS\t%s-%s\t%s\t%s;%s;%s;%s\t%s\t%s\tt4set=%s\t%s\t%.0f\n' $k $s $ty $M $T $B2 $B3 $t $Z $v "${st:-s TIMEOUT}" $(echo "$e - $b" | bc)
  done; rm -rf $w
}
export -f one
grep -v '^#' measure_items.txt | tr '\n' '\0' | xargs -0 -P $PAR -I{} bash -c 'one "{}"'
