#!/bin/bash
# One item of the xcc route (compute/xcc/NOTE.md).  usage (repo root): bash compute/xcc/run_item.sh K S IDX TYPE M T B2 B3 t Z
# env: XCCL, LRAT, TRIM (binaries; source compute/xcc/tools.sh), XC (time cap for search + checks, s; default 3600),
#      P (prime, default 13), KEEP=1 keeps the work directory.
# 1. dcnf.py writes the direct CNF (the file whose sha is logged; acceptance rebuilds it);
# 2. xccl checks that the file is the canonical CNF of its header and streams an LRAT refutation through tee into BOTH
#    checkers, which read the same file: lrat-check-strict (stdin) and lrat-trim --rup -S --no-trim (a fifo).
# Output (tab separated, 14 fields):
#   XITEM case idx type M;T;B2;B3 t Z verdict sha16_cnf nodes lrat_verdict trim_verdict search_s check_s
#   verdict UNSAT only if ALL of (NOTE.md §3, guards):
#     no timeout; xccl exit 0 and its stderr has 'CNF matches the canonical CNF' and 'refuted (empty clause emitted)';
#     lrat-check-strict exit 0, exactly one line 'c VERIFIED', no line NOT VERIFIED / FAILED / ERROR / WARNING / STRICT /
#     failed; lrat-trim exit 20 and a line 's VERIFIED';
#     lrat-check-strict 'Added clauses' - CNF clauses = xccl nodes and 'Deleted clauses' = nodes - 1 (one lemma per node,
#     every lemma but the root deleted after use).
#   Otherwise TIMEOUT, RELAXED-SAT (xccl exit 4), ERROR-xccl<rc>, ANOMALY-xccl<rc> (a checker verified but xccl did not
#   exit 0), CHECK-FAIL-<what> (xccl exit 0 but a guard failed); then an XGUARD line with the raw exit codes.
#   search_s = wall time until xccl exits, check_s = wall time until the later checker exits (both from the start).
#   RELAXED-SAT: also 'RSOL case idx <points>' (projective points of S = P0 + the solution), the src/verify.py verdict,
#   and 'MODEL case idx <points>' if verify.py says OK (a cap-4 blocking set: a discovery).
K=$1; S=$2; i=$3; ty=$4; M=$5; T=$6; B2=$7; B3=$8; t=$9; Z=${10}
P=${P:-13}; XC=${XC:-3600}; case="$K-$S"
: "${XCCL:?source compute/xcc/tools.sh first}" "${LRAT:?source compute/xcc/tools.sh first}" "${TRIM:?source compute/xcc/tools.sh first}"
w=$(mktemp -d "${TMPDIR:-/tmp}/xi_${K}${S}_${i}_XXXXXX")
out() { printf 'XITEM\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$case" "$i" "$ty" "$M;$T;$B2;$B3" "$t" "$Z" "$@"; }
if ! python3 compute/xcc/dcnf.py --p $P $K $S "$ty" "$M" "$T" "$B2" "$B3" "$t" "$Z" > $w/c.cnf 2> $w/d.err; then
  out ERROR-dcnf - - - - 0 0; cat $w/d.err >&2; rm -rf $w; exit 1
fi
h=$(sha256sum $w/c.cnf | cut -c1-16)
chmod a-w $w/c.cnf; cp $w/c.cnf $w/x.cnf
mkfifo $w/p2
a=$(date +%s.%N)
timeout -k 30 $XC bash -c '
  w=$1; XCCL=$2; LRAT=$3; TRIM=$4
  { "$TRIM" --rup -S --no-trim -q "$w/c.cnf" "$w/p2" > "$w/t.out" 2>&1; echo $? > "$w/t.rc"; date +%s.%N > "$w/t.end"; } &
  tp=$!
  { "$XCCL" "$w/x.cnf" 2> "$w/x.err"; echo $? > "$w/x.rc"; date +%s.%N > "$w/x.end"; } | tee "$w/p2" |
    { "$LRAT" "$w/c.cnf" > "$w/l.out" 2>&1; echo $? > "$w/l.rc"; date +%s.%N > "$w/l.end"; }
  wait $tp' _ $w "$XCCL" "$LRAT" "$TRIM"
trc=$?
e=$(date +%s.%N)
rd() { cat "$w/$1" 2>/dev/null || echo -; }
xrc=$(rd x.rc); lrc=$(rd l.rc); mrc=$(rd t.rc)
lv=$(grep -m1 -xE 'c (NOT )?VERIFIED' $w/l.out 2>/dev/null || echo -)
nlv=$(grep -cx 'c VERIFIED' $w/l.out 2>/dev/null); nlv=${nlv:-0}
lbad=$(grep -ciE 'NOT VERIFIED|FAILED|ERROR|WARNING|STRICT|failed' $w/l.out 2>/dev/null); lbad=${lbad:-0}
tv=$(grep -m1 -xE 's (NOT )?VERIFIED' $w/t.out 2>/dev/null || echo -)
nodes=$(grep -oE 'nodes [0-9]+' $w/x.err 2>/dev/null | cut -d' ' -f2); nodes=${nodes:--}
xok=0; grep -q 'CNF matches the canonical CNF' $w/x.err 2>/dev/null && grep -q 'refuted (empty clause emitted)' $w/x.err && xok=1
ncl=$(grep -m1 '^p cnf' $w/c.cnf | awk '{print $4}')
added=$(grep -oE 'Added clauses = [0-9]+' $w/l.out 2>/dev/null | grep -oE '[0-9]+$'); added=${added:--}
deleted=$(grep -oE 'Deleted clauses = [0-9]+' $w/l.out 2>/dev/null | grep -oE '[0-9]+$'); deleted=${deleted:--}
h2=$(sha256sum $w/c.cnf | cut -c1-16)
cnt=0
if [ "$nodes" != - ] && [ "$added" != - ] && [ "$deleted" != - ] && [ $((added - ncl)) = "$nodes" ] && [ "$deleted" = $((nodes - 1)) ]; then cnt=1; fi
if [ "$trc" = 124 ] || [ "$trc" = 137 ]; then v=TIMEOUT
elif [ "$xrc" = 4 ]; then v=RELAXED-SAT
elif [ "$xrc" != 0 ]; then
  if [ "$lv" = "c VERIFIED" ] || [ "$tv" = "s VERIFIED" ]; then v=ANOMALY-xccl$xrc; else v=ERROR-xccl$xrc; fi
elif [ "$h2" != "$h" ]; then v=CHECK-FAIL-cnf-changed
elif [ $xok != 1 ]; then v=CHECK-FAIL-xccl-stderr
elif [ "$lrc" != 0 ] || [ "$nlv" != 1 ] || [ "$lbad" != 0 ] || [ "$lv" != "c VERIFIED" ]; then v=CHECK-FAIL-lrat-check
elif [ "$mrc" != 20 ] || [ "$tv" != "s VERIFIED" ]; then v=CHECK-FAIL-lrat-trim
elif [ $cnt != 1 ]; then v=CHECK-FAIL-counts
elif [ "$trc" != 0 ]; then v=CHECK-FAIL-pipeline$trc
else v=UNSAT
fi
xe=$(cat $w/x.end 2>/dev/null || echo $e)
ce=$(cat $w/l.end $w/t.end 2>/dev/null | sort -g | tail -1); ce=${ce:-$e}
out "$v" "$h" "$nodes" "$lv" "$tv" $(awk -v a=$a -v x=$xe -v e=$ce 'BEGIN { printf "%.1f %.1f", x - a, e - a }')
[ "$v" != UNSAT ] && printf 'XGUARD\t%s\t%s\ttimeout_rc=%s xccl_rc=%s xccl_msgs=%s lrat_rc=%s lrat_verified_lines=%s lrat_bad_lines=%s trim_rc=%s added=%s deleted=%s cnf_clauses=%s\n' \
  "$case" "$i" "$trc" "$xrc" "$xok" "$lrc" "$nlv" "$lbad" "$mrc" "$added" "$deleted" "$ncl"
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
[ "$v" != UNSAT ] && grep -m3 -iE 'STRICT|failed|ERROR|NOT VERIFIED' $w/l.out | sed "s/^/XERR\t$case\t$i\tlrat-check: /"
[ "$v" != UNSAT ] && grep -m2 -vE '^s VERIFIED$' $w/t.out | sed "s/^/XERR\t$case\t$i\tlrat-trim: /"
[ "$KEEP" = 1 ] && echo "KEPT $w" >&2 || { chmod -R u+w $w; rm -rf $w; }
exit 0
