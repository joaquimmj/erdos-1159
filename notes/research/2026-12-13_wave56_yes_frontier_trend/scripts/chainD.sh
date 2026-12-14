#!/bin/bash
export TMPDIR=${TMPDIR:-/tmp}
python3 runall.py 701 2003 3 10 2 6 60 ../out/k3c10_701_2003.jsonl
