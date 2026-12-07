#!/bin/bash
# Cost probe (not evidence): one item of the c826_all-style split for case K-S, with DRAT check.
# usage: TOOLS=<dir with kissat, cadical, drat-trim> bash compute/probe_929_1032/probe.sh K S P0TYPE REPS idx [SOLVER]
#   9-29:  bash compute/probe_929_1032/probe.sh 9 29 4,1,0 compute/probe_929_1032/reps929.txt 0
#   10-32: bash compute/probe_929_1032/probe.sh 10 32 3,1,0 compute/probe_929_1032/reps1032.txt 0
# idx = ((rep-1)*3 + pos(t))*220 + pos(Z), t in {2,3,4}, Z a 3-subset of {1..12} (as compute/c826_all/NOTE.md §1).
# SC / CC: solve / check timeouts in s (default 3000 / 5000). drat-trim prints '\r' before its 's ' line: stripped.
K=$1; S=$2; PT=$3; R=$4; i=$5; SV=${6:-kissat}; SC=${SC:-3000}; CC=${CC:-5000}
read rep l1 Z < <(python3 -c "import itertools; i=$i; g, z = divmod(i, 220); r, j = divmod(g, 3); print(r + 1, (2,3,4)[j], ','.join(map(str, list(itertools.combinations(range(1, 13), 3))[z])))")
read M Tn B2 B3 < <(sed -n "${rep}p" $R)
w=$(mktemp -d); trap 'rm -rf $w' EXIT
python3 compute/c826_all/gen826all.py 13 $K $S --p0type $PT --l1 $l1 --l2 $Z --p0 $M --pencil "$M;$Tn;$B2;$B3" > $w/c.cnf
a=$(date +%s); timeout $SC $TOOLS/$SV -q $w/c.cnf $w/p.drat > $w/s.out 2>&1; b=$(date +%s)
st=$(grep '^s ' $w/s.out | head -1); ver=-
[ "$st" = "s UNSATISFIABLE" ] && ver=$(timeout $CC $TOOLS/drat-trim $w/c.cnf $w/p.drat -t $CC 2>&1 | tr -d '\r' | grep -E '^s (VERIFIED|NOT VERIFIED)' | head -1)
c=$(date +%s)
printf '%s-%s\t%s\tidx=%s rep=%s t=%s Z=%s\t%s\t%s\tsolve=%s check=%s proof=%sMB\n' $K $S $SV $i $rep $l1 "$Z" "${st:-s NO VERDICT}" "${ver:--}" $((b-a)) $((c-b)) $(du -m $w/p.drat | cut -f1)
