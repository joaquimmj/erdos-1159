#!/bin/bash
# like measure.sh, but one run per line of measure2_items.txt: "<item fields> <R> <variant: none|R>"
KISSAT=${KISSAT:-kissat}; SC=${SC:-2400}; PAR=${PAR:-4}; export KISSAT SC
one() {
  read k s ty M T B2 B3 t Z R v <<< "$1"
  w=$(mktemp -d); a=(13 $k $s --p0type $ty --l1 $t --l2 $Z --pencil "$M;$T;$B2;$B3"); [ "$M" != "-" ] && a+=(--p0 $M)
  if [ $v = none ]; then python3 gen826allR.py "${a[@]}" > $w/c.cnf; else python3 gen826allR.py "${a[@]}" --t4set $R > $w/c.cnf; fi
  b=$(date +%s.%N); st=$({ timeout $SC $KISSAT -q -n $w/c.cnf 2>&1 || true; } | grep '^s ' | head -1); e=$(date +%s.%N)
  printf 'MEAS\t%s-%s\t%s\t%s;%s;%s;%s\t%s\t%s\tt4set=%s\t%s\t%.0f\n' $k $s $ty $M $T $B2 $B3 $t $Z $v "${st:-s TIMEOUT}" $(echo "$e - $b" | bc)
  rm -rf $w
}
export -f one
grep -v '^#' measure2_items.txt | tr '\n' '\0' | xargs -0 -P $PAR -I{} bash -c 'one "{}"'
