#!/bin/bash
# One item of the xcc route (compute/xcc/NOTE.md).  usage (repo root): bash compute/xcc/run_item.sh K S IDX TYPE M T B2 B3 t Z
# env: XCCL, LRAT (binaries; source compute/xcc/tools.sh), XC (time cap for search + check, s; default 3600),
#      P (prime, default 13), KEEP=1 keeps the work directory.
# 1. dcnf.py writes the direct CNF (the file whose sha is logged; acceptance rebuilds it); 2. xccl checks that the file is
# the canonical CNF of its header and streams an LRAT refutation into lrat-check, which reads the same file.
# Output (tab separated):
#   XITEM case idx type M;T;B2;B3 t Z verdict sha16_cnf nodes lrat_verdict search_s check_s
#   verdict UNSAT only if lrat-check printed 'c VERIFIED' (and xccl exited 0); RELAXED-SAT / TIMEOUT / ERROR-... otherwise.
#   search_s = wall time until xccl exits, check_s = wall time until lrat-check exits (both from the start; they run piped).
#   RELAXED-SAT: also 'RSOL case idx <points>' (projective points of S = P0 + the solution), the src/verify.py verdict,
#   and 'MODEL case idx <points>' if verify.py says OK (a cap-4 blocking set: a discovery).
K=$1; S=$2; i=$3; ty=$4; M=$5; T=$6; B2=$7; B3=$8; t=$9; Z=${10}
P=${P:-13}; XC=${XC:-3600}; case="$K-$S"
: "${XCCL:?source compute/xcc/tools.sh first}" "${LRAT:?source compute/xcc/tools.sh first}"
w=$(mktemp -d "${TMPDIR:-/tmp}/xi_${K}${S}_${i}_XXXXXX")
out() { printf 'XITEM\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$case" "$i" "$ty" "$M;$T;$B2;$B3" "$t" "$Z" "$@"; }
if ! python3 compute/xcc/dcnf.py --p $P $K $S "$ty" "$M" "$T" "$B2" "$B3" "$t" "$Z" > $w/c.cnf 2> $w/d.err; then
  out ERROR-dcnf - - - 0 0; cat $w/d.err >&2; rm -rf $w; exit 1
fi
h=$(sha256sum $w/c.cnf | cut -c1-16)
a=$(date +%s.%N)
timeout $XC bash -c '{ "$0" "$1/c.cnf" 2> "$1/x.err"; echo $? > "$1/x.rc"; date +%s.%N > "$1/x.end"; } | "$2" "$1/c.cnf" > "$1/l.out" 2>&1' "$XCCL" $w "$LRAT"
trc=$?
e=$(date +%s.%N)
lv=$(grep -m1 -xE 'c (NOT )?VERIFIED' $w/l.out 2>/dev/null || echo -)
xrc=$(cat $w/x.rc 2>/dev/null || echo -)
nodes=$(grep -oE 'nodes [0-9]+' $w/x.err 2>/dev/null | cut -d' ' -f2); nodes=${nodes:--}
if [ "$trc" = 124 ] || [ "$trc" = 137 ]; then v=TIMEOUT
elif [ "$lv" = "c VERIFIED" ] && [ "$xrc" = 0 ]; then v=UNSAT
elif [ "$lv" = "c VERIFIED" ]; then v=ANOMALY-xccl$xrc
elif [ "$xrc" = 4 ]; then v=RELAXED-SAT
else v=ERROR-xccl$xrc
fi
xe=$(cat $w/x.end 2>/dev/null || echo $e)
out "$v" "$h" "$nodes" "$lv" $(awk -v a=$a -v x=$xe -v e=$e 'BEGIN { printf "%.1f %.1f", x - a, e - a }')
if [ "$v" = RELAXED-SAT ]; then
  sol=$(grep -m1 '^RELAXED-SAT SOL' $w/x.err | cut -d' ' -f3-)
  { echo 0 0 1; for q in $sol; do echo 1 ${q/,/ }; done; } > $w/m.txt
  pts=$(tr '\n' ';' < $w/m.txt)
  printf 'RSOL\t%s\t%s\t%s\n' "$case" "$i" "$pts"
  vr=$(python3 src/verify.py $w/m.txt $P 4 2>&1 | tr '\n' ' ')
  printf 'RSOL-VERIFY\t%s\t%s\t%s\n' "$case" "$i" "$vr"
  case "$vr" in *" OK "*|*" OK") printf 'MODEL\t%s\t%s\t%s\n' "$case" "$i" "$pts";; esac
fi
grep -v '^RELAXED-SAT SOL' $w/x.err | grep -v 'nodes\|matches the canonical' | sed "s/^/XERR\t$case\t$i\t/" | head -5
[ "$KEEP" = 1 ] && echo "KEPT $w" >&2 || rm -rf $w
