# Case 6-27, t4 = 40 of PG(2,13): attempt at a checkable certificate (LRAT route)

Status (2026-12-12): **not certified; 2 of 8,239 cubes certified.** The split is into 7 frames F x 1,177 slope-2
cubes (normalisation (D4) of Lemma 640red). Two cubes, (F, IDX) = (0, 0) and (6, 1176), are refuted by CaDiCaL with LRAT
proofs that both pinned checkers accept (section 4, `results_r640.txt`). The other 8,237 cubes have not been run with
proofs; a third cube, (3, 1146), was refuted without proof logging. Case 6-27 with t4 = 40 therefore still rests on the three exhaustive
search programs of Proposition B627b. The full run (about 2,300 core-hours, section 5) is ready for the generic
`compute.yml` workflow but was not dispatched. No proof is stored here: each proof is about 3.4 GB of LRAT text (0.92 GB
gzip, > 200 MB); their sha256 and lengths are below, and a re-run with the same CaDiCaL binary reproduces them bit for
bit (CaDiCaL is deterministic).

## 1. Files
| file | role |
|---|---|
| `gen640.py` | CNF of the D-frame problem (Lemma 640red) for frame F = 0..6, whole (`gen640.py F`, normalisation unit) or one of the 1,177 slope-2 cubes (`gen640.py F --cube2 IDX`, normalisation (D4)); generic `build()` used by the controls |
| `control640.py` | positive / negative controls on real sets (section 3), output `control640_out.txt` |
| `run640.sh` | one item: gen640.py -> CaDiCaL `--lrat` -> tee into lrat-check-strict (stdin) and lrat-trim `--rup -S --no-trim` (fifo); sha256 and length of the LRAT text from the same stream; gzip copy only with `KEEP_PROOF=1`; one `R640` line |
| `run.sh` | chunk driver for the generic `compute.yml` workflow (builds the pinned tools itself) |
| `accept640.py` | acceptance: every required item has an `R640 ... UNSAT` line with both checker verdicts and the CNF sha256 of the formula rebuilt by gen640.py; `--selftest` (command line == in-process text) |
| `pipeline_test.txt` | end-to-end test of run640.sh on a small UNSAT formula, and two tampered proofs rejected by both checkers |
| `measurements.txt` | all solver measurements of this attempt |
| `results_r640.txt` | the R640 lines of the two cubes refuted with checked LRAT proofs |
| `paper_snippet_627.tex` | proposed replacement of the "no certificate" sentences of the paper (keeps the sub-case uncertified) |

Pinned tools: lrat-check-strict = `lrat-check.c` of drat-trim `2e3b2dc0…` + `compute/xcc/lrat-check-strict.patch`
(patched source sha256 `e22e60b14e4232d0…`), lrat-trim 0.2.1-rc3 (`test/cnf/lrat-trim.c` of CaDiCaL `e4d9bd93…`, sha256
`16236d5af885f24a…`), both built by `compute/xcc/tools.sh`; solver CaDiCaL 3.1.0 at the same commit `e4d9bd93…`.

## 2. The formula (all constraints hold for the set A of Lemma 640red)
Variables: affine point (x, y) is x*13 + y + 1; line (m, c) = {(x, m x + c)}; column x. Per frame F:
- (D1) column x has 4 points for x in F, 1 otherwise (direct encoding, no auxiliary variables);
- (D2) slopes 0, 1: every line has 0..3 points of A and the multiset is {0^3, 1, 2^3, 3^6} (counters over indicators
  E(m,c,n) <-> |line ∩ A| = n, full equivalence, `gen_cube.CNF.counter`, reused unchanged);
- (D3) slopes 2..12: every line has 1, 3 or 4 points (with (D1), |A| = 25, this is exactly the three profiles of (D3));
  selectors s(m, v) <-> slope m has size vector v, over all 15,301 such vectors, with OR_v s(m,v) and
  s(m,v) -> P_k(m) = P_k(v) (k <= 11);
- (D5) power sums, k = 1..11: the k-th cyclic difference of P_k(m) = Σ_c n_m(c) c^k equals the constant
  Σ_j (-1)^(k-j) C(k,j) (-(m+j))^k Σ_k, Σ_k = Σ_x ncol(x) x^k (Lemma powersum(a): Q_k(m) = P_k(m) - (-m)^k Σ_k has
  degree <= k-1; the kernel of (shift - 1)^k on functions GF(13) -> GF(13) is the polynomials of degree <= k-1).
  One-hot prefix chains with at-most-one and at-least-one clauses (every chain variable is a function of A);
- (D6) every P in A lies on 4, 5 or 6 four-secants of S: v4 <= k = 6 in case 6-27, and Σ_{P∈S} (6 - v4(P)) =
  6·27 - 4 t4 = 2 with every term >= 0. In the frame the 4-secants through P are: its column if x ∈ F, the slope-0 and
  slope-1 lines through P with 3 points of A (X resp. Y completes them), the lines of slope >= 2 with 4 points of A;
- (D7) Σ_{m=2..12} #{c : n_m(c) = 4} = 24: (E3) for the 2-secant XY gives Σ_{Q∈XY} v4(Q) = t4 = 40; X, Y contribute 6
  each, D contributes 4, and v4((1,m,0)) is the number of slope-m lines with 4 points of A;
- (D8) S-types of affine points. Through an affine point Q the only possible 2-secants are the slope-0 and slope-1
  lines with one point of A (t2 = 3: XY and one 2-secant through X and through Y, Lemma 640red), so v2(Q) <= 2. For
  Q ∉ S: Σ v_i = 14, Σ i v_i = 27, so v2 + 2v3 + 3v4 = 13 and (v2,v3,v4) ∈ {(0,5,1), (0,2,3), (1,6,0), (1,3,2),
  (1,0,4), (2,4,1), (2,1,3)}. For P ∈ A: Σ v_i = 14, Σ (i-1) v_i = 26, so v2 + 2v3 + 3v4 = 26, and with (D6)
  (v2,v3,v4) ∈ {(0,4,6), (2,3,6), (1,5,5), (0,7,4), (2,6,4)}; Σ_{P∈A} (6 - v4(P)) = 2 (X and Y have v4 = 6). One
  selector per listed type, counters on the 2-, 3-, 4-secant indicators through the point.
- Normalisation: whole formula: the single point of column x0 = min(GF(13) \ F) is (x0, 0) (translation y -> y + δ,
  which preserves (D1)-(D8)); cube (F, IDX): the slope-2 vector is the IDX-th of the 1,177 lex-min translates ((D4)).
(D6)-(D8) are consequences of the case; (D5) and (D7) are also consequences of (D1)-(D3). Size of one cube formula:
about 2.8·10^5 variables and 4.9·10^6 clauses (`gen640.py 0 --cube2 0`).

## 3. Controls (`control640.py`, not part of any proof)
For known sets — the five PG(2,7) cap-4 sets of `results/`, Klein's 21-set of PG(2,11) and the (1..5)-set of PG(2,13)
of `results/q13_cap5.txt` (the cap relaxed to 5) — and 2 random frames each (line at infinity, vertical direction
outside S, random coordinates), all parameters of `build()` are read off the affine part A exactly as Lemma 640red reads
them for 6-27 (column sizes, exact multisets on the slopes through S at infinity, size ranges and selectors on the
others, power sums, v4 bounds, 4-line count, the type lists and the deficit sum, the normalisation unit, a slope cube).
Checks: (a) CNF + the point units of A is SAT; (b) the CNF alone is SAT and the model's point set has the read-off
columns, line sizes and multisets; (c) A with one point moved inside its column is UNSAT; (d) one multiset perturbed is
UNSAT. Result: `control640_out.txt`.

## 4. Results and measurements (`measurements.txt`; shared 4-core machine, nice 19, load 3-12 from other work)
**Certified cubes** (`run640.sh … -- F --cube2 IDX`, CaDiCaL 3.1.0 `--lrat`, both checkers on the streamed proof;
`results_r640.txt`):
```
F0_c0     UNSAT  cnf 97e38726432289c3a242766a6891672c09e1a4c28c8d61914609789da3e3e1a5
          LRAT text 8e33c402eae1cc80f3ca38cf9f649fce2590d553e5e36bbbda31fdbb2ade1e7b (3,390,511,899 bytes)
          gzip -6   7ff627afa99ee5c844820a9cbc71ddc19ea79b348a601e59927aaee1c74b7e7c (917,759,392 bytes)
          lrat-check-strict: c VERIFIED (rc 0)   lrat-trim: s VERIFIED (rc 20)   wall 1,135 s
F6_c1176  UNSAT  cnf 1f8ac485bc073a85a8dc3e56f950cb1a3e8936e8a8cb5eae93cf0ccdc1698454
          LRAT text 4aeef257e1fe48b5f8253499ff6491a0a82cfe2f0cb1fea0e74357838e80c019 (3,377,705,694 bytes)
          lrat-check-strict: c VERIFIED (rc 0)   lrat-trim: s VERIFIED (rc 20)   wall 738 s
```
(wall = solver and both checkers together, on the loaded machine.) `accept640.py results_r640.txt --subset 0:0,6:1176`
rebuilds both CNFs (274,092 variables, 4,880,335 clauses each) and accepts them (SUBSET: does not close the case);
without `--subset` it reports 8,237 items missing, NOT ACCEPTED. `accept640.py --selftest` OK.
**Cost per cube** (CaDiCaL process time, no proof): (0, 0) 588 s, (3, 1146) 628 s; see `measurements.txt` for more.
**Weaker granularities**: the whole formula of a frame and the earlier encodings gave no verdict in 300-900 s; with
the slopes 2 and 3 both fixed a formula takes ~16 s, but there are 1,385,329 such formulas per frame.
For comparison, the search programs of Proposition B627b need 1.5 and 0.6 CPU-hours: their pruning interpolates the
power sums from any chosen slopes, which unit propagation over the difference chains does only for consecutive slopes.

## 5. The full run (prepared, NOT dispatched)
- Dispatch: `gh workflow run compute.yml -f name=pg13_final/c627_t40 -f chunks=128 -f tools=no` (the generic workflow
  of the repository; `run.sh` builds the pinned checkers with `compute/xcc/tools.sh` and CaDiCaL at the pinned commit).
  Before that, set `PAR=4` (default 2) if the runners have >= 8 GB free; a probe can be run by committing a `todo.txt`
  such as `0:1-7` (item list `F:a-b,...`).
- Size: 8,239 cubes x about 1,000 core-seconds (solver + checkers) = about 2,300 core-hours; with 4-core runners and
  the 355-minute job limit about 105-130 jobs, i.e. 6-7 waves of 20 concurrent jobs (about 40 hours of wall time).
- Proofs: about 3.4 GB of LRAT text per cube (28 TB in all), checked as streamed and not stored, as in route C; each
  R640 line logs the sha256 and length of the LRAT text, so any cube can be re-run and compared bit for bit.
- Acceptance: collect the job logs, then `python3 compute/pg13_final/c627_t40/accept640.py <logs>` must print
  `ACCEPTED` (8,239 items, every CNF rebuilt and its sha256 compared).
- What a closure would rest on: Lemma 640red and the derivations of (D5)-(D8) in section 2 (paper proofs), gen640.py
  (the CNF; with gen_cube.CNF.counter), the completeness of the slope-2 split (`slope2_cubes`: all vectors with sizes in
  {1,3,4} and sum 25 that are lex-min among their translates), the two pinned checkers, and the job logs.
