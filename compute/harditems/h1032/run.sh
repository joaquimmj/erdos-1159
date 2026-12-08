#!/bin/bash
# q=13 case 10-32, all t4: pencil split with the frame-class lex-leader + per-point relaxation (../NOTE.md).
# usage (repo root): TOOLS=<dir with kissat, drat-trim> bash compute/harditems/h1032/run.sh <chunk> <chunks>
D=compute/harditems/h1032 K=10 S=32 TYPE=3,1,0 exec bash compute/harditems/run_items.sh "$@"
