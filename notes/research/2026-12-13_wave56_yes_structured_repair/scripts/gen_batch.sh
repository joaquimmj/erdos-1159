#!/bin/sh
cd "$(dirname "$0")/../data"
for q in "$@"; do [ -f pg$q.D ] || nice -n 19 python3 ../scripts/gen.py $q pg$q; done
