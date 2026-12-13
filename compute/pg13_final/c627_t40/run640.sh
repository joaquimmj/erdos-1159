#!/bin/bash
# One item of the 6-27 / t4 = 40 certificate route (README.md): build the CNF with gen640.py, refute it with CaDiCaL in
# LRAT mode, stream the proof through tee into BOTH pinned checkers (as compute/xcc/run_item.sh): lrat-check-strict
# (stdin) and lrat-trim --rup -S --no-trim (a fifo); sha256 and byte count of the LRAT text are taken from the same
# stream; with KEEP_PROOF=1 a gzip copy is kept as OUTDIR/LABEL.lrat.gz.
# usage (repo root): bash compute/pg13_final/c627_t40/run640.sh LABEL OUTDIR -- <gen640.py arguments>
#   or             : bash compute/pg13_final/c627_t40/run640.sh LABEL OUTDIR --cnf FILE   (a prepared CNF; tests only)
# env: CADICAL (binary), LRAT, TRIM (source compute/xcc/tools.sh), TO (time cap for solve + checks, s; default 3600),
#      KEEP_PROOF=1 to keep the gzip copy
# Output: one line (tab separated)
#   R640 LABEL VERDICT cnf_sha256 lrat_sha256:bytes[,gz_sha256:bytes] checker_verdicts times gen_args
# The LRAT text is deterministic for a given CaDiCaL binary and formula, so its sha256 also lets a re-run be compared.
# VERDICT = UNSAT only if: CaDiCaL exit 20; lrat-check-strict exit 0, exactly one line 'c VERIFIED' and no line with
# NOT VERIFIED/FAILED/ERROR/WARNING/STRICT; lrat-trim exit 20 and 's VERIFIED'; CNF unchanged. Else SAT (exit 10:
# the model is printed as MODEL), TIMEOUT, or CHECK-FAIL-<what>.
label=$1; out=$2; shift 2
: "${CADICAL:?}" "${LRAT:?source compute/xcc/tools.sh}" "${TRIM:?source compute/xcc/tools.sh}"
TO=${TO:-3600}; D=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$out"; w=$(mktemp -d -t r640_XXXXXX)
if [ "$1" = --cnf ]; then cp "$2" $w/c.cnf; args="cnf:$(basename "$2")"
else shift; python3 $D/gen640.py "$@" > $w/c.cnf || { echo "R640 $label ERROR-gen"; exit 1; }; args="$*"; fi
h=$(sha256sum $w/c.cnf | cut -d' ' -f1); chmod a-w $w/c.cnf
mkfifo $w/p1 $w/p2
a=$(date +%s.%N)
export KEEP_PROOF
timeout -k 30 $TO bash -c '
  w=$1; CAD=$2; LRAT=$3; TRIM=$4; out=$5; label=$6
  { "$TRIM" --rup -S --no-trim -q "$w/c.cnf" "$w/p2" > "$w/t.out" 2>&1; echo $? > "$w/t.rc"; } &
  tp=$!
  if [ "$KEEP_PROOF" = 1 ]; then z() { gzip -6 > "$out/$label.lrat.gz"; }; else z() { cat > /dev/null; }; fi
  { cat "$w/p1" | tee "$w/p2" | tee >(sha256sum > "$w/sha") >(wc -c > "$w/bytes") >(z) | { "$LRAT" "$w/c.cnf" > "$w/l.out" 2>&1; echo $? > "$w/l.rc"; }; } &
  cp_=$!
  "$CAD" -q --lrat=true --binary=false "$w/c.cnf" "$w/p1" > "$w/s.out" 2>&1; echo $? > "$w/s.rc"; date +%s.%N > "$w/s.end"
  wait $tp $cp_' _ $w "$CADICAL" "$LRAT" "$TRIM" "$out" "$label"
trc=$?; e=$(date +%s.%N); sleep 1
rd() { cat "$w/$1" 2>/dev/null || echo -; }
src=$(rd s.rc); lrc=$(rd l.rc); mrc=$(rd t.rc)
nlv=$(grep -cx 'c VERIFIED' $w/l.out 2>/dev/null); lbad=$(grep -ciE 'NOT VERIFIED|FAILED|ERROR|WARNING|STRICT' $w/l.out 2>/dev/null)
tv=$(grep -m1 -xE 's (NOT )?VERIFIED' $w/t.out 2>/dev/null || echo -)
h2=$(sha256sum $w/c.cnf | cut -d' ' -f1)
if [ "$trc" = 124 ] || [ "$trc" = 137 ]; then v=TIMEOUT
elif [ "$src" = 10 ]; then v=SAT
elif [ "$src" != 20 ]; then v=ERROR-cadical$src
elif [ "$h2" != "$h" ]; then v=CHECK-FAIL-cnf-changed
elif [ "$lrc" != 0 ] || [ "$nlv" != 1 ] || [ "$lbad" != 0 ]; then v=CHECK-FAIL-lrat-check
elif [ "$mrc" != 20 ] || [ "$tv" != "s VERIFIED" ]; then v=CHECK-FAIL-lrat-trim
else v=UNSAT; fi
ps="$(cut -d' ' -f1 $w/sha 2>/dev/null || echo -):$(tr -d ' ' < $w/bytes 2>/dev/null || echo 0)"
if [ -s "$out/$label.lrat.gz" ]; then ps="$ps,$(sha256sum "$out/$label.lrat.gz" | cut -d' ' -f1):$(stat -c %s "$out/$label.lrat.gz")"; fi
[ "$v" != UNSAT ] && rm -f "$out/$label.lrat.gz"
se=$(cat $w/s.end 2>/dev/null || echo $e)
printf 'R640\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$label" "$v" "$h" "$ps" \
  "lrat-check-strict:$(grep -m1 -xE 'c (NOT )?VERIFIED' $w/l.out 2>/dev/null || echo -)/rc$lrc lrat-trim:$tv/rc$mrc" \
  "$(awk -v a=$a -v s=$se -v e=$e 'BEGIN { printf "solve=%.1fs total=%.1fs", s - a, e - a }')" "$args"
[ "$v" = SAT ] && grep '^v' $w/s.out | tr '\n' ' ' | sed "s/^/MODEL $label /" && echo
chmod -R u+w $w; rm -rf $w
