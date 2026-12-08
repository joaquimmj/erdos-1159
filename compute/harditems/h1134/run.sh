#!/bin/bash
# q=13 case 11-34, all t4: pencil split with the frame-class lex-leader + per-point relaxation (../NOTE.md).
# usage (repo root): TOOLS=<dir with kissat, drat-trim> bash compute/harditems/h1134/run.sh <chunk> <chunks>
D=compute/harditems/h1134 K=11 S=34 TYPE=3,0,0 exec bash compute/harditems/run_items.sh "$@"
