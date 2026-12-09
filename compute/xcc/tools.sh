#!/bin/bash
# Build xccl and the pinned lrat-check (drat-trim distribution) into $XB; source it (repo root):  source compute/xcc/tools.sh
# Sets XCCL, LRAT; prints 'TOOLS ...' lines (accept.py requires the lrat-check line with the pinned commit and source sha).
# lrat-check source: $TOOLS/drat-trim's checkout if it is at the pinned commit, else a fresh clone checked out at the pin.
DRAT_PIN=2e3b2dc0ecf938addbd779d42877b6ed69d9a985        # marijnheule/drat-trim master, 2024-11-25 (compute.yml clones HEAD)
LRAT_SRC_SHA=bf07c2ac96b9035da1ebcc578cb95e956a2b795629d613154cdb307f8a8f4a95   # sha256 of lrat-check.c at DRAT_PIN
XB=${XB:-/tmp/xcc_bin}; mkdir -p $XB
gcc -O2 -std=gnu99 -o $XB/xccl compute/xcc/xccl.c || { echo "TOOLS-ERROR xccl build"; return 1 2>/dev/null || exit 1; }
src=
if [ -n "$TOOLS" ] && [ -e "$TOOLS/drat-trim" ]; then
  d=$(dirname "$(readlink -f $TOOLS/drat-trim)")
  [ "$(git -C $d rev-parse HEAD 2>/dev/null)" = "$DRAT_PIN" ] && src=$d
fi
if [ -z "$src" ]; then
  src=$XB/drat-trim-src
  [ -d $src/.git ] || git clone -q https://github.com/marijnheule/drat-trim.git $src
  git -C $src checkout -q $DRAT_PIN || { echo "TOOLS-ERROR drat-trim checkout"; return 1 2>/dev/null || exit 1; }
fi
commit=$(git -C $src rev-parse HEAD); ssha=$(sha256sum $src/lrat-check.c | cut -d' ' -f1)
[ "$commit" = "$DRAT_PIN" ] && [ "$ssha" = "$LRAT_SRC_SHA" ] || { echo "TOOLS-ERROR lrat-check source $commit $ssha"; return 1 2>/dev/null || exit 1; }
gcc $src/lrat-check.c -std=c99 -DLONGTYPE -O2 -o $XB/lrat-check 2>/dev/null || { echo "TOOLS-ERROR lrat-check build"; return 1 2>/dev/null || exit 1; }  # drat-trim Makefile flags
XCCL=$XB/xccl; LRAT=$XB/lrat-check; export XCCL LRAT
echo "TOOLS xccl src $(sha256sum compute/xcc/xccl.c | cut -c1-16) bin $(sha256sum $XCCL | cut -c1-16) $($XCCL --version)"
echo "TOOLS lrat-check $commit src ${ssha:0:16} bin $(sha256sum $LRAT | cut -c1-16) gcc $(gcc -dumpfullversion 2>/dev/null || gcc -dumpversion)"
echo "TOOLS dcnf $(sha256sum compute/xcc/dcnf.py | cut -c1-16) run_item $(sha256sum compute/xcc/run_item.sh | cut -c1-16) mkcaseq $(sha256sum compute/allt4q/mkcaseq.py | cut -c1-16) pencilreps $(sha256sum compute/allt4/pencilreps826.py | cut -c1-16) verify $(sha256sum src/verify.py | cut -c1-16)"
