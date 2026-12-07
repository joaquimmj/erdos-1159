# compute/c826_all: q=13 case 8-26, all t4 (NOTE.md)

- name `c826_all`, tools `yes` (kissat + drat-trim), chunks = 24, todo.txt = `0-6599` (all items; 275 per job).
  `gh workflow run compute.yml -R joaquimmj/erdos-1159 --ref dev -f name=c826_all -f chunks=24 -f tools=yes`
- items: 6,600 = 10 canonical P0-pencils (reps.txt, P0 of type (5,1,0,8)) x l1 = t in {2,3,4} (Lemma R4) x 220 sets
  Z; idx = ((rep-1)*3 + pos(t))*220 + pos(Z). Same as ../c826_t48, without --t4/--t3/--v4min (NOTE.md §1).
- output: `ITEM idx rep l1 Z verdict drat solve_s check_s sha_cnf16 sha_proof16`, `MODEL idx <points>` on SAT,
  `summary chunk i: ...`. Closed = `s UNSATISFIABLE` + `s VERIFIED` for all 6,600 items:
  `python3 compute/c826_all/accept826all.py <ITEM files>` (exit 0 and ACCEPTED). A MODEL line passing src/verify.py
  would be a cap-4 set of size 26.
- re-runs: put the missing indices (or ranges a-b) in todo.txt, same chunks value or fewer.
- 2026-12-07: run 47643074726 done, 25/25 jobs; accept826all.py ACCEPTED (6,600/6,600); rehash826all.py 6,600/6,600 equal.
