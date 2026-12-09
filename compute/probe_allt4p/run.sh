#!/bin/bash
# Cost probe of the pruned split (samples.py; not evidence): each sample solved twice with kissat -n (no proof), timeout SC:
# without and with --t4set R. usage (repo root): bash compute/probe_allt4p/run.sh <chunk> <chunks>;  env PAR (4), SC (1800)
D=compute/probe_allt4p; G=compute/typeprune/gen826allR.py; chunk=$1; chunks=$2; export PAR=${PAR:-4} SC=${SC:-1800} D G
echo "repo $(git rev-parse HEAD 2>/dev/null) kissat $($TOOLS/kissat --version 2>/dev/null | head -1)"
awk -v c=$chunk -v n=$chunks '(NR-1) % n == c' $D/samples.txt | while read -r l; do for v in none t4; do echo "$v $l"; done; done > /tmp/probe_items.txt
one() {
  read v k s i ty M T B2 B3 t Z R <<< "$1"
  w=$(mktemp -d); a=(13 $k $s --p0type $ty --l1 $t --l2 $Z --p0 $M --pencil "$M;$T;$B2;$B3"); [ $v = t4 ] && a+=(--t4set $R)
  python3 $G "${a[@]}" > $w/c.cnf
  b=$(date +%s); st=$({ timeout $SC $TOOLS/kissat -q -n $w/c.cnf 2>&1 || true; } | grep '^s ' | head -1); e=$(date +%s)
  printf 'PROBE\t%s-%s\t%s\t%s\t%s;%s;%s;%s\t%s\t%s\t%s\t%s\t%s\t%s\n' $k $s $i $ty $M $T $B2 $B3 $t $Z $R $v "${st:-s TIMEOUT}" $((e-b))
  rm -rf $w
}
export -f one
tr '\n' '\0' < /tmp/probe_items.txt | xargs -0 -P $PAR -I{} bash -c 'one "{}"'
