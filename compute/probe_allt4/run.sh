#!/bin/bash
# Cost probe (samples.py): one line of samples.txt per item, kissat -n (no proof), timeout SC. Not evidence.
# usage (repo root): bash compute/probe_allt4/run.sh <chunk> <chunks>;  env PAR (4), SC (1800)
D=compute/probe_allt4; chunk=$1; chunks=$2; export PAR=${PAR:-4} SC=${SC:-1800} D
echo "repo $(git rev-parse HEAD 2>/dev/null) kissat $($TOOLS/kissat --version 2>/dev/null | head -1)"
awk -v c=$chunk -v n=$chunks '(NR-1) % n == c' $D/samples.txt > /tmp/probe_items.txt
one() {
  read k s ty M T B2 B3 t Z <<< "$1"
  w=$(mktemp -d)
  python3 $D/gen826all.py 13 $k $s --p0type $ty --l1 $t --l2 $Z --p0 $M --pencil "$M;$T;$B2;$B3" > $w/c.cnf
  a=$(date +%s); st=$({ timeout $SC $TOOLS/kissat -q -n $w/c.cnf 2>&1 || true; } | grep '^s ' | head -1); b=$(date +%s)
  printf 'PROBE\t%s-%s\t%s\t%s;%s;%s;%s\t%s\t%s\t%s\t%s\n' $k $s $ty $M $T $B2 $B3 $t $Z "${st:-s TIMEOUT}" $((b-a))
  rm -rf $w
}
export -f one
tr '\n' '\0' < /tmp/probe_items.txt | xargs -0 -P $PAR -I{} bash -c 'one "{}"'
