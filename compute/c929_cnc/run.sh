#!/bin/bash
# case 9-29, all t4, --clsvec --drop pt, every item by DRAT-checked cube-and-conquer (compute/harditems/run_cnc.sh).
# Same items and CNFs as ../c929_q (index map = `compute/allt4q/mkcaseq.py 9 29`, sha256/16 in items.sha, checked by
# run_cnc.sh before anything runs). todo.txt (optional): the idx to run (ranges a-b), e.g. those c929_q did not close.
# Acceptance over the job logs of both runs: python3 compute/c929_cnc/accept929.py <logs>   (NOTE.md)
# usage (repo root): TOOLS=<dir with kissat, drat-trim> bash compute/c929_cnc/run.sh <chunk> <chunks>
export D=compute/c929_cnc K=9 S=29 TYPE=4,1,0 FLAGS='--clsvec --drop pt'   # pinned (accept929.py requires them)
exec bash compute/harditems/run_cnc.sh "$@"
