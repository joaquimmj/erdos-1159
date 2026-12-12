#!/bin/bash
# Group-invariant local/complete search for cap-K blocking sets of PG(2,p), one prime per chunk.
# usage (from repo root): bash compute/lsinv/run.sh <chunk> <chunks>   (chunk i -> line i+1 of params.txt; chunks ignored)
# Needs only gcc and python3 (tools=no is enough). Evidence: a witness counts only if the verifiers below print OK;
# its coordinates are printed on the WITNESS line (the job logs are what is collected). The driver's SUMMARY says
# FOUND_UNVERIFIED; the final VERDICT line printed here, after the verifiers, is the one to read.
# src/verify.py runs only for p <= VERIFY_PY_MAXP (default 500). For p > VERIFY_PY_MAXP a witness has only two
# verifiers OK (verify_lines.py, verify_pairs.py) and is NOT solid until src/verify.py has been run offline on the
# coordinates of its WITNESS line (about 1 hour at p ~ 1000, an estimate).
# A search that ends without a witness (NOT_FOUND, timeouts) is no evidence of anything.
chunk=$1; D=compute/lsinv
MAXP=${VERIFY_PY_MAXP:-500}
mkdir -p out
line=$(sed -n "$((chunk+1))p" $D/params.txt)
[ -z "$line" ] && { echo "no params for chunk $chunk"; exit 0; }
set -- $line   # p Klist budget_seconds
echo "PARAMS chunk=$chunk p=$1 Ks=$2 budget=$3 cpus=$(nproc) verify_py_maxp=$MAXP"
gcc -O2 -o $D/orbinc $D/orbinc.c && gcc -O2 -o $D/lsinv $D/lsinv.c || { echo "BUILD FAILED"; exit 1; }
python3 $D/driver.py $1 $2 $3 out/p$1 $(nproc) || echo "DRIVER exit code $?"
isok() { [[ "$1" =~ (^|[[:space:]])OK([[:space:]]|$) ]] && ! [[ "$1" =~ FAIL ]]; }
nwit=0
for f in out/p$1/*.txt; do
  [ -f "$f" ] || continue
  nwit=$((nwit+1))
  K=$(basename $f | sed 's/.*_K\([0-9]*\)_.*/\1/')
  echo "VERIFY $f"
  v1=$(python3 $D/verify_lines.py $f $1 $K 2>&1 | tail -2 | tr '\n' ' ')
  echo "verify_lines: $v1"
  v2=$(python3 compute/sweep/verify_pairs.py $f $1 $K 2>&1 | tail -1)
  echo "verify_pairs: $v2"
  okl=""; bad=0
  if isok "$v1"; then okl="verify_lines.py"; else bad=1; fi
  if isok "$v2"; then okl="$okl verify_pairs.py"; else bad=1; fi
  if [ "$1" -le "$MAXP" ]; then
    v3=$(python3 src/verify.py $f $1 $K 2>&1 | tail -2 | tr '\n' ' ')
    echo "src/verify.py: $v3"
    if isok "$v3"; then okl="$okl src/verify.py"; else bad=1; fi
    note=""; tag=VERIFIED
  else
    echo "src/verify.py: skipped at p=$1 > VERIFY_PY_MAXP=$MAXP (it scans all p^2+p+1 lines against all points)"
    note=" (src/verify.py NOT run: two verifiers OK only; not solid until src/verify.py is run offline on the WITNESS line)"; tag=PARTIAL
  fi
  echo "SHA $(sha256sum $f)"
  if [ $bad -eq 0 ]; then
    echo "VERDICT p=$1 K=$K file=$f $tag by: $okl$note"
  else
    echo "VERDICT p=$1 K=$K file=$f FAILED (OK only from: ${okl:-none})"
  fi
done
[ $nwit -eq 0 ] && echo "VERDICT p=$1 NO_WITNESS (no witness file; a failed search is not evidence)"
exit 0
