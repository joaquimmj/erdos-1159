# Journal

## 2026-12-09 (23:00 UTC)

PG(2,13), cap 4. 13 of 24 cases are closed (6-24, 6-25, 6-27, 7-24, 7-25, 8-25, 8-26, 8-27, 9-28, 9-29, 10-31, 10-32,
11-34; `results/q13_cap4_status.md`). 11 are open.

Open cases, cheapest first. Items are the D1o+R11d-kept items (`compute/y<KS>/todo.txt`). Cost is the estimate from
120 calibration items with xccl 1.2 (CPU-h); xccl 1.3 uses about 0.6 of that, and D1o keeps about 0.75 of the items.

| order | case | items | est. CPU-h (1.2, D1 items) | run (xccl 1.3, dispatched 22:58 UTC) |
|---|---|---|---|---|
| 1 | 7-26 | 95,440 | 165 | 48425434935 |
| 2 | 9-30 | 8,620 | 239 | 48425447829 |
| 3 | 8-28 | 33,920 | 251 | 48425459836 |
| 4 | 10-33 | 1,380 | 253 | 48425474078 |
| 5 | 7-28 | 28,280 | 325 | 48425487538 |
| 6 | 9-32 | 5,520 | 765 | 48425500294 |
| 7 | 7-27 | 179,960 | 1,242 | 48425514246 |
| 8 | 9-31 | 14,260 | 1,281 | 48425527450 |
| 9 | 8-29 | 52,080 | 1,291 | 48425540705 |
| 10 | 8-31 | 14,140 | 1,406 | 48425553111 |
| 11 | 8-30 | 39,100 | 1,967 | 48425567189 |

7-27 has the most items, but its items are cheap; 8-30 is the most expensive case.
Solver for every run: xccl 1.3 (`compute/xcc/xccl.c`, sha16 in each log's TOOLS line), flags as in
`compute/xcc/run_item.sh`, deterministic (no seed). Every UNSAT carries an LRAT proof checked by lrat-check-strict and
lrat-trim; acceptance `python3 compute/xcc/accept.py K S <logs> --drop d1or11d`.

## 2026-12-10 03:50 UTC: 7-26 closed
- Run 48425434935 (y726), xccl 1.3, deterministic (no seed), flags as in `compute/xcc/run_item.sh`.
- 95,440/95,440 D1o+R11d-kept items UNSAT, each LRAT proof checked by lrat-check-strict and lrat-trim.
- `python3 compute/xcc/accept.py 7 26 <logs> --drop d1or11d`: ACCEPTED, 0 sha mismatches (local acceptance 7 min CPU).
- Certificates: `results/q13_726/xcc_48425434935/` (job logs with per-item proof hashes), `results/q13_726/acceptance_xcc.txt`.
- 14 of 24 cases closed; 10 open.

## 2026-12-10 04:50 UTC: 9-30 closed
- Run 48425447829 (y930), xccl 1.3, deterministic (no seed), flags as in `compute/xcc/run_item.sh`.
- 8,620/8,620 D1o+R11d-kept items UNSAT, each LRAT proof checked by lrat-check-strict and lrat-trim.
- `python3 compute/xcc/accept.py 9 30 <logs> --drop d1or11d`: ACCEPTED, 0 sha mismatches (local acceptance 77 s).
- Certificates: `results/q13_930/xcc_48425447829/`, `results/q13_930/acceptance_xcc.txt`.
- 15 of 24 cases closed; 9 open.

## 2026-12-10 07:00 UTC: 8-28 and 10-33 closed
- Runs 48425459836 (y828) and 48425474078 (y1033), xccl 1.3, flags as in `compute/xcc/run_item.sh`.
- 8-28: 33,920/33,920 and 10-33: 1,380/1,380 D1o+R11d-kept items UNSAT, each LRAT proof checked by lrat-check-strict and lrat-trim.
- `accept.py ... --drop d1or11d`: both ACCEPTED, 0 sha mismatches (local acceptance 6 min and 20 s).
- Certificates: `results/q13_828/`, `results/q13_1033/`.
- 17 of 24 cases closed; 7 open (7-27, 7-28, 8-29, 8-30, 8-31, 9-31, 9-32).

## 2026-12-10 09:05 UTC: 7-28 closed
- Run 48425487538 (y728), xccl 1.3: 28,280/28,280 D1o+R11d-kept items UNSAT, each LRAT proof checked by lrat-check-strict and lrat-trim.
- `accept.py 7 28 <logs> --drop d1or11d`: ACCEPTED, 0 sha mismatches (local acceptance 2 min). Certificates: `results/q13_728/`.
- 18 of 24 cases closed; 6 open (7-27, 8-29, 8-30, 8-31, 9-31, 9-32).

## 2026-12-10 13:15 UTC: 9-32 closed
- Run 48425500294 (y932), xccl 1.3: 5,520/5,520 D1o+R11d-kept items UNSAT, each LRAT proof checked by lrat-check-strict and lrat-trim.
- `accept.py 9 32 <logs> --drop d1or11d`: ACCEPTED, 0 sha mismatches. Certificates: `results/q13_932/`.
- 19 of 24 cases closed; 5 open (7-27, 8-29, 8-30, 8-31, 9-31).

## 2026-12-10 23:10 UTC: 7-27 closed
- Run 48425514246 (y727), xccl 1.3: 179,960/179,960 D1o+R11d-kept items UNSAT, each LRAT proof checked by lrat-check-strict and lrat-trim.
- `accept.py 7 27 <logs> --drop d1or11d`: ACCEPTED, 0 sha mismatches. Certificates: `results/q13_727/`.
- 20 of 24 cases closed; 4 open (8-29, 8-30, 8-31, 9-31).

## 2026-12-11 03:05 UTC: queue timeout, re-dispatch
- GitHub cancelled every job still queued 24 h after dispatch (02:18 UTC on 11 December): runs 48425540705 (8-29, 83/83
  chunks), 48425553111 (8-31), 48425567189 (8-30) and 24 of the 87 chunks of 48425527450 (9-31: chunks 55, 64-86).
  No item result is lost: a cancelled chunk never started.
- Re-dispatched the 24 cancelled 9-31 chunks: run 48702702722 (`name=y931 chunks=87 only=55,64-86 tools=no`, ref dev;
  compute/xcc, compute/allt4q and compute/y931 unchanged since the first dispatch).
- 8-29, 8-31, 8-30 will be re-dispatched one case at a time once the queue is short, so no job waits 24 h.

## 2026-12-11 08:13 UTC: 8-29 re-dispatch, first half
- Run 48742847970: `name=y829 chunks=83 only=0..41 tools=no`, ref dev (compute/xcc, compute/allt4q, compute/y829
  unchanged since the first dispatch except compute/xcc/NOTE.md). Chunks 42..82 follow when the queue is short, so no
  job waits 24 h. 9-31 re-dispatch 48702702722: 12 running, 12 queued at 08:12.
- Sweep run 48454282389 also lost chunks 0, 4, 15 to the 24 h queue limit; to be re-dispatched.

## 2026-12-11 12:25 UTC: 9-31 closed
- Runs 48425527450 + 48702702722 (y931), xccl 1.3: 14,260/14,260 D1o+R11d-kept items UNSAT, each LRAT proof checked by lrat-check-strict and lrat-trim.
- `accept.py 9 31 <logs> --drop d1or11d`: ACCEPTED, 0 sha mismatches. Certificates: `results/q13_931/`.
- 21 of 24 cases closed; 3 open (8-29, 8-30, 8-31).

## 2026-12-11 12:30 UTC: 8-29 re-dispatch, second half
- Run 48780365436: `name=y829 chunks=83 only=42..82 tools=no`, ref dev (same code). With 48742847970 (chunks 0..41) this covers all 83 chunks of 8-29.

## 2026-12-11 17:22 UTC: 8-31 re-dispatch, first half
- Run 48835383528: `name=y831 chunks=90 only=0..44 tools=no`, ref dev at 2ffbfc9 (compute/xcc, compute/allt4q, compute/y831, .github unchanged since 41376327 except compute/xcc/NOTE.md). Queue had 5 jobs waiting. Chunks 45..89 follow when the queue is short.
- 8-29: run 48742847970 (chunks 0..41) finished: 26,373 items, all UNSAT, all checked by both checkers. Run 48780365436 (chunks 42..82): 19 done, 18 running, 5 queued.
- Sweep run 48752251757: chunk 0 (p = 41) gave a cap-5 blocking set of size 99, verified (2ffbfc9). Chunks 4 and 15 still running.

## 2026-12-11 20:40 UTC: 8-29 closed
- Runs 48742847970 + 48780365436 (y829), xccl 1.3: 52,080/52,080 D1o+R11d-kept items UNSAT, each LRAT proof checked by lrat-check-strict and lrat-trim; 0 duplicate item indices.
- `accept.py 8 29 <logs> --drop d1or11d`: ACCEPTED, 23,160 of 75,240 dropped, 0 sha mismatches. Certificates: `results/q13_829/`.
- 22 of 24 cases closed; 2 open (8-30, 8-31). 8-31 first half (run 48835383528) running; 8-30 not yet re-dispatched.
- Sweep run 48752251757 finished: p = 109 gives a verified cap-7 set (2494929); p = 61 no witness.

## 2026-12-11 21:34 UTC: 8-31 re-dispatch, second half
- Run 48880495418: `name=y831 chunks=90 only=45..89 tools=no`, ref dev at 45f753e (same code; only compute/xcc/NOTE.md differs from 41376327). With 48835383528 (chunks 0..44: 19 done, 20 running, 7 queued) this covers all 90 chunks of 8-31.

## 2026-12-12 01:41 UTC: 8-30 re-dispatch, first third
- Run 48914447463: `name=y830 chunks=126 only=0..41 tools=no`, ref dev at c76e646 (compute/xcc, compute/allt4q, compute/y830, .github unchanged since 41376327 except compute/xcc/NOTE.md). The first 8-30 run (48425567189) was cancelled by the 24 h queue limit before any job started. Chunks 42..83 and 84..125 follow when the queue is short.
- 8-31: run 48835383528 (chunks 0..44) finished: 7,075 items, all UNSAT, all checked by both checkers. Run 48880495418 (chunks 45..89): 17 done, 20 running, 9 queued.

## 2026-12-12 05:00 UTC: 8-31 closed
- Runs 48835383528 + 48880495418 (y831), xccl 1.3: 14,140/14,140 D1o+R11d-kept items UNSAT, each LRAT proof checked by lrat-check-strict and lrat-trim; 0 duplicate item indices.
- `accept.py 8 31 <logs> --drop d1or11d`: ACCEPTED, 6,320 of 20,460 dropped, 0 sha mismatches. Certificates: `results/q13_831/`.
- 23 of 24 cases closed; 1 open (8-30, run 48914447463 chunks 0..41 running; 42..125 to follow).
- Wave 23 committed (17966a9); wave 24 lead A (K_r census) running locally.

## 2026-12-12 05:48 UTC: 8-30 re-dispatch, second third
- Run 48938198124: `name=y830 chunks=126 only=42..83 tools=no`, ref dev at 2fde5b1 (compute/xcc, compute/allt4q, compute/y830, .github unchanged since 41376327 except compute/xcc/NOTE.md). Run 48914447463 (chunks 0..41): 15 done, 20 running, 7 queued. Chunks 84..125 follow when the queue is short.

## 2026-12-12 09:54 UTC: 8-30 re-dispatch, last third
- Run 48960238666: `name=y830 chunks=126 only=84..125 tools=no`, ref dev at f02260a (compute/xcc, compute/allt4q, compute/y830, .github unchanged since 41376327 except compute/xcc/NOTE.md). With 48914447463 (chunks 0..41, finished: 13,060 items, all UNSAT, both checkers VERIFIED) and 48938198124 (chunks 42..83: 14 done, 20 running, 8 queued) this covers all 126 chunks of 8-30.

## 2026-12-12 17:12 UTC: 8-30 closed
- Runs 48914447463 + 48938198124 + 48960238666 (y830, chunks 0..41, 42..83, 84..125), xccl 1.3: 39,100/39,100 D1o+R11d-kept items UNSAT, each LRAT proof checked by lrat-check-strict and lrat-trim; 0 duplicate item indices.
- `accept.py 8 30 <logs> --drop d1or11d`: ACCEPTED, 17,000 of 56,100 dropped, 0 sha mismatches. Certificates: `results/q13_830/`.
- 24 of 24 cases closed. Human-review items (Lemma Delta, Lemma T, lex-leader, D1/D1o/R11d corollaries) remain before stating c(PG(2,13)) = 5 as a theorem.

## 2026-12-12 17:14 UTC: lsinv dispatch (wave 24 lead B)
- Run 49002426202: `name=lsinv chunks=40 tools=no`, ref dev at c5dcf2d (compute/lsinv unchanged since 17966a9). Invariant search for cap-7/cap-8 sets at the 40 primes 199..997 of `compute/lsinv/params.txt`; outputs `VERDICT … VERIFIED/PARTIAL/FAILED/NO_WITNESS` per prime.
