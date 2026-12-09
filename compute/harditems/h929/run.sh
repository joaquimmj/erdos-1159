#!/bin/bash
# q=13 case 9-29, all t4: pencil split (index map of ../../c929_all) with the frame-class lex-leader and the per-point
# relaxation (../NOTE.md §2-§3). MODE=cnc (default): every item by DRAT-checked cube-and-conquer (../run_cnc.sh);
# MODE=mono: one kissat run + drat-trim per item (../run_items.sh).
# usage (repo root): TOOLS=<dir with kissat, drat-trim> bash compute/harditems/h929/run.sh <chunk> <chunks>
export D=compute/harditems/h929 K=9 S=29 TYPE=4,1,0
if [ "${MODE:-cnc}" = mono ]; then exec bash compute/harditems/run_items.sh "$@"; else exec bash compute/harditems/run_cnc.sh "$@"; fi
