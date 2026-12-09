#!/bin/bash
# Tests of cnc_item.sh / run_cnc.sh on toy CNFs and fake tools (review fixes A2, A5, A6; NOTE.md §5).
# usage (repo root): TOOLS=<dir with kissat, drat-trim> bash compute/harditems/test_cnc_item.sh     (about 1 min)
H=$PWD/compute/harditems; T=$(mktemp -d ${TMPDIR:-/tmp}/tcnc_XXXXXX); pass=0; fail=0
gcc -O2 -o $T/la $H/la.c || exit 1
python3 - $T <<'PY'
import random, sys
def gen(n, m, seed, fn):
    r = random.Random(seed)
    with open(fn, 'w') as f:
        f.write(f'c toy\np cnf {n} {m}\n')
        for _ in range(m): f.write(' '.join(str(v if r.random() < .5 else -v) for v in r.sample(range(1, n + 1), 3)) + ' 0\n')
gen(120, 600, 1, f'{sys.argv[1]}/unsat.cnf'); gen(120, 300, 2, f'{sys.argv[1]}/sat.cnf')
PY
ok() { if eval "$2"; then pass=$((pass+1)); echo "ok   $1"; else fail=$((fail+1)); echo "FAIL $1: $3"; fi; }
cnc() { local w=$T/w_$RANDOM; r=$(bash $H/cnc_item.sh "$@" $w 2>/dev/null); W=$w; }
# la itself: strict input
printf 'p cnf 3 2\n1 2 0\n-1 4 0\n' > $T/b1.cnf; printf 'p cnf 3 3\n1 2 0\n-1 3 0\n' > $T/b2.cnf; printf 'x\np cnf 3 1\n1 2 0\n' > $T/b3.cnf
for b in b1 b2 b3; do $T/la $T/$b.cnf 2 > /dev/null 2>&1; ok "la rejects $b" '[ $? = 2 ]'; done
printf 'p cnf 3 2\n1 2 0\n-1 3 0\n' > $T/ok.cnf
ok "la clamps candidates to nv=3" '[ "$($T/la $T/ok.cnf 5 2>/dev/null | wc -l)" = 4 ]'
# honest UNSAT, cubed (MONO_T=0)
LA=$T/la DEPTH=3 MONO_T=0 cnc $T/unsat.cnf
ok "UNSAT cubed" '[[ "$r" == "CNC UNSAT-VERIFIED leaves=8 unsat_verified=8 "*cover=s_VERIFIED* ]]' "$r"
ok "cover_sha = sha256 of the cover CNF" '[[ "$r" == *"cover_sha=$(cd $W; { echo "p cnf 120 8"; awk "{s=\"\"; for(i=1;i<=NF;i++) s=s (-\$i) \" \"; print s \"0\"}" leaves; } | sha256sum | cut -c1-64)" ]]' "$r"
# whole item first (MONO_T): s_trivial
LA=$T/la DEPTH=3 MONO_T=5 cnc $T/unsat.cnf
ok "whole item UNSAT: s_trivial" '[[ "$r" == "CNC UNSAT-VERIFIED leaves=1 unsat_verified=1 "*cover=s_trivial* ]]' "$r"
# SAT: verdict SAT, model kept
LA=$T/la DEPTH=3 MONO_T=0 cnc $T/sat.cnf
ok "SAT leaf: verdict SAT, model kept" '[[ "$r" == "CNC SAT "* ]] && grep -q "^v " $W/sat.out' "$r"
LA=$T/la DEPTH=3 MONO_T=5 cnc $T/sat.cnf
ok "SAT whole item: verdict SAT" '[[ "$r" == "CNC SAT leaves=1 "* ]]' "$r"
# strict la output (A2): malformed lines -> OPEN, "a 0" -> the empty cube
for out in 'a 1 x 0' 'a 1 999 0' 'a 1 2' 'a 01 0' ''; do
  printf '#!/bin/bash\nprintf "%%s\\n" "%s"\n' "$out" > $T/fla; [ -z "$out" ] && printf '#!/bin/bash\nexit 0\n' > $T/fla; chmod +x $T/fla
  LA=$T/fla DEPTH=3 MONO_T=0 cnc $T/unsat.cnf
  ok "la output '$out': OPEN, no leaf" '[[ "$r" == "CNC OPEN leaves=0 "* ]]' "$r"
done
printf '#!/bin/bash\nexit 3\n' > $T/fla; LA=$T/fla DEPTH=3 MONO_T=0 cnc $T/unsat.cnf
ok "la exit status 3: OPEN" '[[ "$r" == "CNC OPEN leaves=0 "* ]]' "$r"
printf '#!/bin/bash\necho "a 0"\n' > $T/fla; LA=$T/fla DEPTH=3 MONO_T=0 cnc $T/unsat.cnf
ok "la 'a 0': one empty cube, s_trivial" '[[ "$r" == "CNC UNSAT-VERIFIED leaves=1 "*cover=s_trivial* ]] && [ "$(cut -f3 $W/cubes.log)" = "" ]' "$r"
# whole item UNSAT but drat-trim NOT VERIFIED -> cubed (A6 a)
mkdir -p $T/ft; ln -sf $TOOLS/kissat $T/ft/kissat
printf '#!/bin/bash\ngrep -qx "p cnf 120 600" "$1" && { echo "s NOT VERIFIED"; exit 0; }; exec %s "$@"\n' "$TOOLS/drat-trim" > $T/ft/drat-trim; chmod +x $T/ft/drat-trim
TOOLS=$T/ft LA=$T/la DEPTH=3 MONO_T=5 cnc $T/unsat.cnf
ok "whole item not verified: cubed, 8 leaves verified" '[[ "$r" == "CNC UNSAT-VERIFIED leaves=8 unsat_verified=8 "* ]]' "$r"
# re-cubing with a stalling solver and CSC = CT (A6 b: explicit split flag, terminates)
mkdir -p $T/fs; ln -sf $TOOLS/drat-trim $T/fs/drat-trim
printf '#!/bin/bash\nu=$(grep -cE "^-?[0-9]+ 0$" "$2"); [ $u -lt 3 ] && sleep 3; exec %s "$@"\n' "$TOOLS/kissat" > $T/fs/kissat; chmod +x $T/fs/kissat
TOOLS=$T/fs LA=$T/la DEPTH=2 DEPTH2=2 CT=1 CSC=1 MONO_T=0 cnc $T/unsat.cnf
ok "re-cubed leaves (CT = CSC = 1) terminate, cover verified" '[[ "$r" == *"recubed=4 "*"cover=s_VERIFIED"* ]] && [[ "$r" == "CNC UNSAT-VERIFIED "* ]]' "$r"
# run_cnc.sh on a SAT item (fake kissat: whole CNF SAT): MODEL + MODELCHECK lines in the block, verdict SAT (A5)
mkdir -p $T/fsat $T/d; ln -sf $TOOLS/drat-trim $T/fsat/drat-trim; cp $H/h929/reps.txt $T/d/; echo 1235 > $T/d/todo.txt
printf '#!/bin/bash\necho "s SATISFIABLE"; echo "v $(seq -s " " 1 183) 0"\nexit 10\n' > $T/fsat/kissat; chmod +x $T/fsat/kissat
D=$T/d K=9 S=29 TYPE=4,1,0 TOOLS=$T/fsat OUT=$T/out PAR=1 bash $H/run_cnc.sh 0 1 > $T/sat.log 2>&1
ok "run_cnc SAT item: LEAF, MODEL, MODELCHECK, ITEM SAT in one block" '[ "$(grep -E "^(LEAF|MODEL|MODELCHECK|ITEM)	1235	" $T/sat.log | cut -f1 | tr "\n" " ")" = "LEAF MODEL MODELCHECK ITEM " ] && grep -q $'"'"'^ITEM\t1235\t9-29\t2\t4\t3,11,12\tSAT\t'"'"' $T/sat.log' "$(tail -5 $T/sat.log)"
ok "run_cnc SAT item: ITEM line has 17 fields" '[ "$(grep "^ITEM" $T/sat.log | awk -F"\t" "{print NF}")" = 17 ]'
rm -rf $T
echo "$pass passed, $fail failed"; [ $fail = 0 ]
