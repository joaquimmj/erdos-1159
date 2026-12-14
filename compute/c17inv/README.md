# compute/c17inv: involution-invariant cap-4 blocking sets of PG(2,17), long runs with streamed LRAT checks

## What
Question: does PG(2,17) have a cap-4 blocking set (1 <= |S ∩ L| <= 4 for every line L) that is invariant under an
involution? W61-exact (`notes/research/2026-12-13_wave61_exact_c17_c19/`, memo §2 Lemmas 1 and 3, §4) reduces this to
12 CNF cases: every involution of PGL(3,17) is conjugate to g2 = diag(1,1,-1); S ∩ axis is replaced by a
PGL(2,17)-orbit representative T (6 choices), the centre P = (0:0:1) is in S or not (2 choices), and complete
lex-leader clauses for the residual group of each case are added. Locally, 7 cases were run for 900 s each and all
ended UNKNOWN; 5 were never run. This directory runs each case for up to 340 minutes on a GitHub runner.
If all 12 are UNSAT (certified), then the stabiliser of a cap-4 blocking set of PG(2,17) is trivial (W61 Corollary A'
already gives order 1 or 2). One certified SAT case would give a cap-4 set at q = 17, i.e. c(PG(2,17)) = 4.

Chunk index = line of `cases.txt`:

| chunk | id | q | class | case | T = S ∩ axis | P ∈ S | expected |
|---|---|---|---|---|---|---|---|
| 0, 1 | inv17_00, inv17_01 | 17 | inv | 0, 1 | {∞} | no, yes | open |
| 2, 3 | inv17_02, inv17_03 | 17 | inv | 2, 3 | {∞,0} | no, yes | open |
| 4, 5 | inv17_04, inv17_05 | 17 | inv | 4, 5 | {∞,0,1} | no, yes | open |
| 6, 7 | inv17_06, inv17_07 | 17 | inv | 6, 7 | {∞,0,1,2} (harmonic) | no, yes | open |
| 8, 9 | inv17_08, inv17_09 | 17 | inv | 8, 9 | {∞,0,1,3} | no, yes | open |
| 10, 11 | inv17_10, inv17_11 | 17 | inv | 10, 11 | {∞,0,1,4} | no, yes | open |
| 12, 13 | nst3_17_00, nst3_17_01 | 17 | order 3 (g3) | 0, 1 | one ⟨g3⟩-orbit | no, yes | UNSAT (W61, LRAT; 236 s / 150 s) |
| 14 | nst3_11_00 | 11 | order 3 | 0 | | no | SAT (Klein's 21-set) |
| 15 | nst3_11_01 | 11 | order 3 | 1 | | yes | UNSAT |
| 16 | inv13_00 | 13 | inv | 0 | {∞} | no | UNSAT (W61, LRAT, 242 s) |

Chunks 12-16 are controls with known answers; their `CONTROL` line must say PASS.

## How to run
Workflow `compute`, `name = c17inv`, `chunks = 17` (or `only = 0,...,11` for the open cases), `tools = yes`.
Each job: `bash compute/c17inv/run.sh <chunk> <chunks>`. Local run: set `CADICAL`, and either `LRAT` and `TRIM` or let
`compute/xcc/tools.sh` build them (`XB` = build dir); `LIMIT` = CaDiCaL wall limit in seconds (default 20400, and
capped at 21300 - BUILD_ALLOW(600) - elapsed - 600 so the job prints its lines before the 355-minute timeout);
`WORK` = scratch dir (default `out/c17inv`).

## Files
- `invsat.py`: byte-identical copy of the W61 generator (`scripts/invsat.py`, sha256 `1d2033849be8aba9…`). Standard
  library only.
- `gen.py cnf q C cls k OUT.cnf`: writes case k of the lex variant, the same file as W61's `solve_cases.py` with
  `LEX=1`, and prints a META JSON line with its sha256. `gen.py wit q C cls MODEL OUT.txt` expands a solver model
  (orbit variables 1..#orbits) to a point list in the format of `src/verify.py`.
- `solve.py CNF LIMIT MODEL`: CaDiCaL (`--lrat=true --binary=false`, wall limit) writes the LRAT proof into a FIFO;
  `tee` sends it to `sha256sum`, to `lrat-check-strict` and, through a second FIFO, to `lrat-trim --rup -S --no-trim`.
  Adapted from W61's `certify.py`; nothing is archived.
- `run.sh`, `cases.txt`, this README.

## Output (job log; one CASE line per job)
`CASE <id> <status> <checker verdict> <solver seconds> <sha256>` with
- `UNSAT UNSAT-CERTIFIED ... <sha256 of the LRAT proof stream>`: CaDiCaL exit 20; lrat-check-strict exit 0, exactly one
  `c VERIFIED`, no line with NOT VERIFIED/FAILED/ERROR/WARNING/STRICT; lrat-trim exit 20 with `s VERIFIED`.
- `UNSAT_UNCHECKED CHECK-FAIL ...`: solver claim only, not evidence.
- `SAT VERIFY-OK ... <sha256 of the witness file>`: preceded by `WITNESS <id> {"size":..,"points":[...]}` and the
  `src/verify.py` output. `SAT_UNVERIFIED VERIFY-FAIL` is not evidence.
- `UNKNOWN NONE <s> -`: time limit; no evidence of anything.
Also printed: PARAMS, SRC and TOOLS (source/binary hashes, pinned checker commits), META (case, T, P, sizes, CNF
sha256), SOLVE (full JSON, including lrat-check-strict's clause counts), CONTROL for chunks 12-16.

## Evidence standard
UNSAT counts only with UNSAT-CERTIFIED (two independent pinned LRAT checkers on the same proof stream, the same
checkers and pins as `compute/xcc`, see `compute/xcc/NOTE.md` §3; the unpatched lrat-check is not used). SAT counts
only with `src/verify.py` OK on the printed point list (re-run it offline from the WITNESS line). The CNF must have the
sha256 printed by `gen.py`, which is reproducible offline; the reduction from "an involution-invariant cap-4 set
exists" to "some case CNF is SAT" is W61 memo §2 (Lemmas 1, 3), not re-checked by this job.

Why LRAT and not binary DRAT + drat-trim: at q = 17 CaDiCaL writes about 1.4 GB of text LRAT per 4 minutes (W61);
a 340-minute proof would exceed the runner's ~14 GB disk in either format, and drat-trim checks backwards so it needs
the whole file. The streamed LRAT check uses no disk for the proof. Disk use per job: the CNF (< 30 MB) and logs.
Known limits: lrat-check uses C `int` clause ids (about 2·10⁹ ids; the local nst3_17_00 control used 4.0·10⁶ ids in 419 s on one shared core, which extrapolates to well under 10⁹ in 340 min); an
overflow would make the check fail (CHECK-FAIL), not pass. Memory: both checkers keep the live clauses. CaDiCaL is
compute.yml's HEAD build (unpinned, it is not trusted: only the checkers are).

## Reproducing the CNFs
`python3 compute/c17inv/gen.py cnf 17 4 inv K x.cnf` for K = 0..11. Hashes checked on 2026-12-13 against W61's
`out/*.jsonl`: cases 1, 3, 5, 6, 7, 8, 10 (and 9 against W61's working file), nst3 q=17 cases 0, 1, nst3 q=11 cases
0, 1, inv q=13 case 0 all identical. Cases 0, 2, 4, 11 have no W61 record (never run).

## Local test (2026-12-13, 1 core via taskset, nice 19, CaDiCaL 3.1.0)
- chunk 14 nst3_11_00: `CASE nst3_11_00 SAT VERIFY-OK 0.1 81afee0e…` (21 points, src/verify.py OK), CONTROL PASS.
- chunk 15 nst3_11_01: `CASE nst3_11_01 UNSAT UNSAT-CERTIFIED 0.2 e853b447…`, CONTROL PASS.
- chunk 12 nst3_17_00: `CASE nst3_17_00 UNSAT UNSAT-CERTIFIED 419.0 fd8d88a5…`, CONTROL PASS. The proof-stream
  sha256 equals the one W61 recorded for the same CNF (`out/q17_nst3_lex_cert.jsonl`).
- chunk 16 inv13_00 (run from a clean `git archive` checkout plus this directory, checkers built by
  `compute/xcc/tools.sh`): `CASE inv13_00 UNSAT UNSAT-CERTIFIED 291.1 c643ce72…`, CONTROL PASS (1,347,818 added
  clauses). CNF and proof-stream sha256 equal W61's record (`out/q13_inv_lex.jsonl`).
- Tampering: fake solvers claiming UNSAT with an empty proof, an empty clause with a too-small id, or an unjustified
  empty clause (`5639 0 0`) all give CHECK-FAIL from both checkers, and solve.py does not hang when the solver never
  opens the proof FIFO.
