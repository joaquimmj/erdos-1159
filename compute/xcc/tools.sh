#!/bin/bash
# Build xccl and the two pinned LRAT checkers into $XB; source it (repo root):  source compute/xcc/tools.sh
# Sets XCCL, LRAT (strict lrat-check), TRIM (lrat-trim), LRAT_UNPATCHED (for the tests only); prints 'TOOLS ...' lines
# (accept.py requires the lrat-check-strict and lrat-trim lines with the pinned commits and source shas).
# 1. lrat-check-strict = lrat-check.c of drat-trim at DRAT_PIN + compute/xcc/lrat-check-strict.patch (NOTE.md §3: the
#    unpatched checker accepts an empty clause whose hints do not reach a conflict).  Source: $TOOLS/drat-trim's checkout
#    if it is at the pin, else a fresh clone checked out at the pin.
# 2. lrat-trim = test/cnf/lrat-trim.c of CaDiCaL at CADICAL_PIN (version 0.2.1-rc3).  Source: $TOOLS/cadical's checkout if
#    it is at the pin, else a fresh clone checked out at the pin.
DRAT_PIN=2e3b2dc0ecf938addbd779d42877b6ed69d9a985        # marijnheule/drat-trim master, 2024-11-25 (compute.yml clones HEAD)
LRAT_SRC_SHA=bf07c2ac96b9035da1ebcc578cb95e956a2b795629d613154cdb307f8a8f4a95   # sha256 of lrat-check.c at DRAT_PIN
STRICT_SRC_SHA=e22e60b14e4232d080619285c6ef1d95e9c1a9e51a84a74b823ee1e2d9c3a5ff # sha256 of the patched source
CADICAL_PIN=e4d9bd93af444c6575a908a24da2c4130cb2a1c7     # arminbiere/cadical master (compute.yml clones HEAD)
TRIM_SRC_SHA=16236d5af885f24a5c2c2838bda3233213fade3f6f6cd5b405a1e91c51a0ccc1   # sha256 of test/cnf/lrat-trim.c at CADICAL_PIN
XB=${XB:-/tmp/xcc_bin}; mkdir -p $XB
_xfail() { echo "TOOLS-ERROR $*"; return 1; }
_xsrc() {  # _xsrc <name in $TOOLS> <pin> <url> <dir>: prints a checkout at the pin
  local d= top
  if [ -n "$TOOLS" ] && [ -e "$TOOLS/$1" ]; then
    top=$(git -C "$(dirname "$(readlink -f "$TOOLS/$1")")" rev-parse --show-toplevel 2>/dev/null)
    [ -n "$top" ] && [ "$(git -C $top rev-parse HEAD 2>/dev/null)" = "$2" ] && d=$top
  fi
  if [ -z "$d" ]; then
    d=$4
    [ -d $d/.git ] || git clone -q "$3" $d
    git -C $d checkout -q $2 2>/dev/null || { git -C $d fetch -q origin && git -C $d checkout -q $2; } || return 1
  fi
  echo $d
}
_xtools() {
  gcc -O2 -std=gnu99 -o $XB/xccl compute/xcc/xccl.c || { _xfail xccl build; return 1; }
  local src csrc commit ssha psha ccommit tsha
  src=$(_xsrc drat-trim $DRAT_PIN https://github.com/marijnheule/drat-trim.git $XB/drat-trim-src) || { _xfail drat-trim checkout; return 1; }
  commit=$(git -C $src rev-parse HEAD); ssha=$(sha256sum $src/lrat-check.c | cut -d' ' -f1)
  [ "$commit" = "$DRAT_PIN" ] && [ "$ssha" = "$LRAT_SRC_SHA" ] || { _xfail lrat-check source $commit $ssha; return 1; }
  patch -s -o $XB/lrat-check-strict.c $src/lrat-check.c < compute/xcc/lrat-check-strict.patch || { _xfail patch; return 1; }
  psha=$(sha256sum $XB/lrat-check-strict.c | cut -d' ' -f1)
  [ "$psha" = "$STRICT_SRC_SHA" ] || { _xfail patched source $psha; return 1; }
  # compiled from a fixed relative file name (assert strings embed it), so the binary sha depends only on source + gcc
  cp $src/lrat-check.c $XB/lrat-check.c
  (cd $XB && gcc lrat-check-strict.c -std=c99 -DLONGTYPE -O2 -o lrat-check-strict 2>/dev/null) || { _xfail lrat-check-strict build; return 1; }  # drat-trim Makefile flags
  (cd $XB && gcc lrat-check.c -std=c99 -DLONGTYPE -O2 -o lrat-check-unpatched 2>/dev/null) || { _xfail lrat-check build; return 1; }
  csrc=$(_xsrc cadical $CADICAL_PIN https://github.com/arminbiere/cadical.git $XB/cadical-src) || { _xfail cadical checkout; return 1; }
  ccommit=$(git -C $csrc rev-parse HEAD); tsha=$(sha256sum $csrc/test/cnf/lrat-trim.c | cut -d' ' -f1)
  [ "$ccommit" = "$CADICAL_PIN" ] && [ "$tsha" = "$TRIM_SRC_SHA" ] || { _xfail lrat-trim source $ccommit $tsha; return 1; }
  cp $csrc/test/cnf/lrat-trim.c $XB/lrat-trim.c
  (cd $XB && gcc -O2 -o lrat-trim lrat-trim.c 2>/dev/null) || { _xfail lrat-trim build; return 1; }
  XCCL=$XB/xccl; LRAT=$XB/lrat-check-strict; TRIM=$XB/lrat-trim; LRAT_UNPATCHED=$XB/lrat-check-unpatched
  export XCCL LRAT TRIM LRAT_UNPATCHED
  local gv=$(gcc -dumpfullversion 2>/dev/null || gcc -dumpversion)
  echo "TOOLS xccl src $(sha256sum compute/xcc/xccl.c | cut -c1-16) bin $(sha256sum $XCCL | cut -c1-16) $($XCCL --version)"
  echo "TOOLS lrat-check-strict $commit src ${psha:0:16} bin $(sha256sum $LRAT | cut -c1-16) base ${ssha:0:16} patch $(sha256sum compute/xcc/lrat-check-strict.patch | cut -c1-16) gcc $gv"
  echo "TOOLS lrat-trim $ccommit src ${tsha:0:16} bin $(sha256sum $TRIM | cut -c1-16) version $($TRIM --version) gcc $gv"
  echo "TOOLS dcnf $(sha256sum compute/xcc/dcnf.py | cut -c1-16) run_item $(sha256sum compute/xcc/run_item.sh | cut -c1-16) mkcaseq $(sha256sum compute/allt4q/mkcaseq.py | cut -c1-16) pencilreps $(sha256sum compute/allt4/pencilreps826.py | cut -c1-16) verify $(sha256sum src/verify.py | cut -c1-16)"
}
_xtools
