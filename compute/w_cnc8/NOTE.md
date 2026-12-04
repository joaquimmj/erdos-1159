# part W: cube-and-conquer and a cost model for the open q = 13 cases (started 2026-12-04)

Resume notes (read first if interrupted). Directory layout:
- `ext/CnC/` clone of github.com/marijnheule/CnC (commit 705b60c6491ef2b61988b3ce6ac674be1b90571d);
  march_cu built with `make CFLAGS="-O3 -fno-strict-aliasing -DNDEBUG -fcommon"` (plain `make` fails at link time
  with gcc >= 10: multiple definitions; `-fcommon` fixes it).
- `gen/` copies: `gen_cube.py` (= src/gen_cube.py, sha256 df71d9b2…), `gen2.py` (part G copy of part C generator),
  my `knuth.py` (random-probe cost estimator).
- `w/` scratch CNFs and logs (deletable).

## Log
- 10:49 march_cu on the 8-25 (t,K) item `--drop pt,t4 --l1 3 --p0 2,3,4,5,6,7 --size2` (part G: no verdict in
  900 s; its 220 Z items ~5 s each).
- 10:59 march_cu dynamic depth (default) on that item: no cubes in 600 s wall (killed). Fixed depth is cheap:
  -d 6: 64 cubes (0.2 s), -d 8: 256 cubes, -d 10: 1022 cubes (2 refuted leaves, 3.8 s), -d 14: > 600 s (killed).
  Cube times (CaDiCaL, no proof, loaded machine, random samples):
  d6 (4 cubes): 65, 11, 28, 10 s -> est 64 x 28 = ~1800 s;  d8 (4): 2.2, 1.6, 1.9, 3.7 s -> est 256 x 2.4 = ~615 s;
  d10 (6): 3.2, 0.7, 0.8, 18.4, 2.7, 0.8 s -> est 1022 x 4.4 = ~4500 s.
  part G Z split of the same item: 220 items x ~6 s (with --elz) = ~1400 s. So march -d 8 is ~2x cheaper on this
  (easy) item; tiny samples, treat as indicative only. Proof overhead on one d8 cube: solve 2.1 s, drat-trim 1.5 s.
- `gen/cuberun.py` (cube runner with DRAT per cube + coverage check) tested: 3 cubes VERIFIED; coverage of the 256
  d8 cubes: F + negated cubes UNSAT VERIFIED; `--pure` (negated cubes alone) UNSAT VERIFIED; negative control
  (one cube removed): pure check SAT (correct), F + negated cubes still UNSAT (the removed cube is itself F-UNSAT;
  correct and sound, but this variant cannot serve as a negative control).
- `gen/knuth.py` + `gen/test_knuth.py` (its unit splits equal gen2 --lx clause-for-clause; base equals gen2) OK.
- 11:20-11:40 Knuth pilot 9-28 (`knuth.py 9 28 3 1 --maxdepth 3 --caps 300,120 --proof`, loaded machine, ~2.5x slower
  than an idle core): all 3 depth-2 (Z) nodes TIMEOUT at 300 s; depth-3 leaves 2.1-3.4 s solve + 1.5-2.2 s check, all
  s VERIFIED. Per-probe estimates d3 = 3.7e6, 5.7e6, 4.2e6 CPU-s -> ~1260 CPU-h (local) for "every (t,K,Z,Zm) leaf".
  march pilot 9-28 (one (t,K) item t=4 M=2.3.4.5.6.8.9, B=21): -d 8 256 cubes, 4 sampled: 300+ (TIMEOUT), 25, 106,
  122 s (solve+check) -> >= 207 CPU-h; -d 10 1024 cubes: 4.5, 154, 300+, 11.6 s -> >= 700 CPU-h. Heavy-tailed.
  => for 9-28 march -d 8 (+ re-cubing of the hard cubes) beats the hand split by >= 5x, but samples are tiny.
- `gen/cnc_case.py` (adaptive CnC: march -d D per (t,K) item, cube cap, re-cube timeouts with -d D2, coverage per
  split, todo/resume lines) and `gen/check_cnc.py` (independent closure checker: rebuilds cube linkage from the
  logged cube lists, recomputes the sha256 of every pure cover CNF and of cover-F CNFs) tested on 7-22 item 0 (a case
  already excluded by Theorem B, used as a test bed): depth 3, caps 5,300, 2 chunks: 8 cubes, 6 re-cubed into 4,
  all leaves VERIFIED, covers VERIFIED -> "item 0: CLOSED". Negative controls: one chunk's log only -> open; one cube
  line removed -> open; lits tampered -> LINK ERROR and open.
- 15:30 (session 2, after machine restart; state: 24 open cases, 6-23 and 7-23 closed by part O certificates).
  `check_cnc.py` hardened: recomputes each item CNF with the generator (t, M, sha256 must match), each solved cube's
  CNF sha256 (F + units of its literals), besides covers and linkage. Tests on the 7-22 item-0 logs: real logs -> item 0
  CLOSED; cube cnf hashes tampered in one chunk log -> 4/8 top cubes open with "cnf sha mismatch"; item lines tampered
  -> INCONSISTENT. Resume path (`todo.txt` in the compute dir -> `--todo`) tested: todo lines from a deadline-0 run,
  resumed by run.sh, check_cnc on both logs -> item 0 CLOSED.
- compute/w_cnc split into `w_cnc825` (8-25, chunks 2) and `w_cnc928` (9-28, chunks 20), each with DISPATCH.md;
  run.sh uses `D=$(dirname $0)`; tested in fakerepo (7-22 item 0, depth 3, caps 5,20, WORKERS=2): CLOSED.
- w_cost: 24 cases (6-23, 7-23 removed); summarize.py prints `items` and `feasible` columns (feasible = 90% CI upper end
  <= 1,400 CPU-h ~ 3 full dispatches, no cap hit). Recommended chunks = 12.
- Pilot 8-25 item 17 (t=2, M=2.3.4.5.8.10), march -d 8 = 256 cubes, cap 300, all solved cubes s VERIFIED; times below.
  Result: 122 of 256 cubes done before the 1,000 s deadline (rest 'todo'), all UNSAT s VERIFIED, solve+check mean 8.2 s,
  median 2.7 s, max 111 s (load ~9 on 4 cores) -> ~2,100 s per item (bootstrap 90% CI 1,500-2,800), ~18 CPU-h for 30.
- Pilot 10-31 (marchsample, item t=3 M=2..9, march -d 8 = 256 cubes): 4/4 sampled cubes TIMEOUT at 300 s
  -> >= 9 x 256 x 300 s = 192 CPU-h (lower bound only). Tight (s = 3k+1) does not mean easy.
- Pilot 8-26 (item t=2 M=2.3.4.5.6.7, march -d 8 = 256 cubes): 8/8 sampled cubes UNSAT s VERIFIED, solve+check
  0.8-177 s, mean 66 s -> 17,000 s per item, ~141 CPU-h for 30 items. drat-trim time ~ solve time.
- compute/w_cnc825 renamed `w_cnc8`: cases 8-25 then 8-26, chunks 12 (48 workers). `w_cnc928`: 9-28, chunks 20.

## Cost table (2026-12-04; local pilots, machine loaded, 1 item per case: indicative, heavy tails)
CPU-h include drat-trim. "feasible" = within ~3 full dispatches (20 runners x 4 vCPU x 5.75 h = 460 CPU-h each).
| case | method | #leaves | median leaf | est. CPU-h | feasible |
|---|---|---|---|---|---|
| 8-25 | march -d 8 per (t,K) item | 30 x 256 | 2.7 s | ~18 (CI 13-23) | yes |
| 8-25 | part G Z split (--l2 --elz) | 30 x <=220 | ~6 s | ~12 | yes |
| 8-26 | march -d 8 | 30 x 256 | 6 s (mean 66) | ~140 | yes |
| 9-28 | march -d 8 | 21 x 256 | ~110 s | >= 207 (1/4 cap) | maybe |
| 9-28 | march -d 10 | 21 x 1024 | ~80 s | >= 703 (1/4 cap) | maybe |
| 9-28 | knuth d2 = every Z item (--l1 --p0 --l2) | 21 x 220 | > 300 s (3/3 cap) | >= 385 | maybe |
| 9-28 | knuth d3 = Z + one --lx line | ~1.0e6 | ~4.5 s | 1,258 (CI 1,070-1,445) | maybe |
| 10-31 | march -d 8 | 9 x 256 | > 300 s (4/4 cap) | >= 192 | unknown |
| other 20 cases | | | | | pending w_cost |
Ranking for dispatch: 8-25 (cheap, pipeline check) < 8-26 < 9-28. Everything else: run w_cost first.
