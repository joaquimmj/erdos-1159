#!/bin/bash
# q=13 case 9-29, all t4: pencil split with the frame-class lex-leader + per-point relaxation (../NOTE.md).
# usage (repo root): TOOLS=<dir with kissat, drat-trim> bash compute/harditems/h929/run.sh <chunk> <chunks>
D=compute/harditems/h929 K=9 S=29 TYPE=4,1,0 exec bash compute/harditems/run_items.sh "$@"
