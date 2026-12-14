# Adversarial review of compute/pg13_final/c627_t40 (goal W2-627t40, case 6-27, t4 = 40)

Reviewer run on 2026-12-12, on the shared machine at nice 19 with at most 2 cores. Tools: the pinned `lrat-check-strict`
(bin sha256/16 6a561f00034d7ae7, patched src e22e60b14e4232d0) and the pinned `lrat-trim` (bin 7e4fd4ad30df1965, src
16236d5af885f24a, 0.2.1-rc3). Both binaries match the `TOOLS` lines that `compute/xcc/tools.sh` prints. CaDiCaL 3.1.0 is a
checkout at e4d9bd93af444c6575a908a24da2c4130cb2a1c7. File hashes at review time: gen640.py 592002927dce9340…,
accept640.py 53b92737c5d4492e…, run640.sh 1abd039a939be1f1…, gen_cube.py df71d9b2c88e2ca0…. No file in the directory was
edited apart from adding this review. A `__pycache__` that my own import created was removed.

## Per-claim verdicts

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | The sub-case is not certified: 2 of 8,239 cubes have checked LRAT proofs | **CONFIRMED** | `accept640.py results_r640.txt` gives 8,237 missing and NOT ACCEPTED. With `--subset 0:0,6:1176` it gives ACCEPTED (SUBSET). |
| 2 | The CNF sha256 of F0_c0 and F6_c1176 equals the gen640.py rebuild | **CONFIRMED** | I regenerated both with `gen640.py 0 --cube2 0` and `6 --cube2 1176`: 97e38726…e1a5 and 1f8ac485…8454. `accept640.py --selftest` OK: command line equals in-process text. |
| 3 | F0_c0 proof: LRAT text sha256 8e33c402…7b, 3,390,511,899 bytes; gzip 7ff627af…7c, 917,759,392 bytes; both checkers accept | **CONFIRMED (re-checked)** | The gzip copy is still in session scratch (`scratchpad/c640/proofs/F0_c0.lrat.gz`) and its gz sha matches. `zcat` gives text sha 8e33c402…7b and 3,390,511,899 bytes. lrat-check-strict: `c VERIFIED`, rc 0. lrat-trim `--rup -S --no-trim`: `s VERIFIED`, rc 20. `accept640.py --subset 0:0 --proofs <dir>` gives ACCEPTED. |
| 4 | F6_c1176 proof: LRAT sha256 4aeef257…19, 3,377,705,694 bytes; both checkers accept | **CONFIRMED (independent re-run)** | No proof was stored, so I re-solved the rebuilt CNF with CaDiCaL e4d9bd93 `--lrat=true --binary=false` (552 s wall). The streamed LRAT text has sha256 4aeef257…19 and 3,377,705,694 bytes, bit-identical to the log, so the determinism claim holds. lrat-check-strict `c VERIFIED` rc 0; lrat-trim `s VERIFIED` rc 20. The proof was deleted after checking. |
| 5 | The proofs are bound to their formulas | **CONFIRMED** | Negative cross-check: the F0_c0 proof run against the F6_c1176 CNF gives `c FAILED … NOT VERIFIED`, rc 1. |
| 6 | Each cube formula has **282,711 variables and 4,896,559 clauses** (summary, README §4 line 80, paper snippet) | **REFUTED** | Both certified formulas (the sha-matching rebuilds) have the header `p cnf 274092 4880335`, and both checkers parsed 274,092 variables and 4,880,335 clauses. The worker's own `measurements.txt` gives 282,711 / 4,896,559 for the formula *before* the final counter resizing. That earlier formula is a different CNF, not the certified one. |
| 7 | Cost per cube ≈ 600 s solver time; whole split ≈ 2,300 core-hours | **PLAUSIBLE** | The (0,0) figure of 588 s was measured on the pre-resize formula (see 6). For the final formula there are (3,1146) at 628 s cpu and my F6_c1176 run at 552 s wall including the streamed checker. 8,239 × ~1,000 core-s ≈ 2,289 core-h, which is consistent. |
| 8 | The encoding covers exactly the case of Lemma 640red, with no silent restriction | **CONFIRMED, by hand** | See below. |
| 9 | Controls 14/14 OK | **CONFIRMED (partial re-run)** | I re-ran `control640.py` on q7_cap4, Klein (q11) and q13_cap5 with seed 7, 1 frame each: 3/3 OK. (a) is SAT for all. (b) is SAT with model-ok for p = 7 and 11, skipped for p = 13 as stated. (c) and (d) are UNSAT. Under this seed Klein's frame has 8 selector slopes, so the selector/power-sum linkage is also positively exercised at p = 11; in the logged run Klein had sel=0, so only p = 7 exercised it. |
| 10 | The pipeline test: small UNSAT verified, tampered proofs rejected | **CONFIRMED (partial)** | `run640.sh neg7 … --cnf neg7.cnf` reproduces the archived R640 line exactly: CNF 651434be…, LRAT e2470d07…:32310, both verdicts. I did not redo the two tampered-proof runs. Instead, test 5 above is a real rejection by lrat-check-strict. |
| 11 | The 1,177 slope-2 cubes and the 7 frames F are complete | **CONFIRMED** | There are 7 AGL(1,13) orbits on 4-subsets and FREPS meets each one once. The size vectors over {1,3,4} with sum 25 number 15,301 (715 + 12,870 + 1,716, exactly the three profiles of (D3)). Their 1,177 cyclic-translate minima equal `slope2_cubes()`. |
| 12 | The paper snippet numbers | **PARTLY WRONG** | Correct: 8,239 = 7 × 1,177; 15,301; F = {0,1,2,3} with the first vector and F = {0,1,3,11} with the last (FREPS[6]); proof sizes 3,390,511,899 and 3,377,705,694; sha prefixes 8e33c402eae1cc80 and 4aeef257e1fe48b5; 14/14 controls; ~2,300 core-hours against ~2 CPU-hours (1.5 + 0.6). **Wrong**: "282,711 variables and 4,896,559 clauses each" must be "274,092 variables and 4,880,335 clauses each". The two sentences the snippet replaces exist verbatim in sec_07 (l. 564–565) and sec_09 item (3). |

### Claim 8 in detail: the encoding against Lemma 640red (paper/pg13/sec_07_cases.tex l. 475–531)

- **(D1).** The direct cardinality encoding gives 4 points on the columns in F and 1 elsewhere. D ∉ S, so the S-size of a column equals its A-size. Matches the lemma.
- **(D2).** Slopes 0 and 1 get sizes 0..3 with the exact multiset {0^3, 1, 2^3, 3^6}, enforced by counters over full-equivalence E indicators. Matches.
- **(D3).** Slopes 2..12 get sizes {1,3,4}. With |A| = 25 this gives 2n3 + 3n4 = 12, i.e. exactly the three profiles. The selector disjunction ranges over all 15,301 vectors. Matches.
- **(D4).** The cube mode drops the unit and fixes the slope-2 vector to a lex-min translate. Every set A has a y-translate with this property, and y → y+δ preserves (D1)–(D3) and Σ_k. Matches, with no restriction.
- **(D5).** P_k(m) = Σ_{(x,y)∈A} (y − m x)^k. Its j = 0 term is (−m)^k Σ_k, and the rest has degree ≤ k−1 in m. The k-th difference of P_k therefore equals Σ_j (−1)^{k−j} C(k,j) (−(m+j))^k Σ_k. This is exactly `target`, accumulated with weights `co[j]` over P_k(m+j). Only k ≤ 11 is used (the lemma has k ≤ 12), which is a sound weakening.
- **(D6).** The paper proof states v4 ≤ 6 on S and Σ (6 − v4) = 2, hence v4 ≥ 4. The 4-secants through an affine P are counted as:
  - its column if x ∈ F;
  - slope-0 and slope-1 lines with 3 points of A;
  - slope ≥ 2 lines with 4 points of A.

  This is correct because XY does not pass through affine points.
- **(D7).** Σ_{Q∈XY} v4 = 40, with X = Y = 6 and D = 4 (type (9,1,0,4)). This leaves 24 for the points (1,m,0), m ≥ 2, and v4((1,m,0)) is the number of slope-m lines with 4 points of A. Correct.
- **(D8), affine Q ∉ S.**
  - In the frame no line has 0 points of S: slopes 0 and 1 carry X or Y, slopes ≥ 2 have ≥ 1 point, and columns have ≥ 1. So v0 = 0 and v2 + 2v3 + 3v4 = 13.
  - The only 2-secants through affine points are the slope-0 and slope-1 lines with one point of A, so v2 ≤ 2.
  - This gives exactly the 7 listed types.
- **(D8), P ∈ A.**
  - v2 + 2v3 + 3v4 = 26 with 4 ≤ v4 ≤ 6 and v2 ≤ 2 gives exactly the 5 listed types. These are the paper's type list restricted to v2 ≤ 2.
  - The weights 6 − v4 are [0,0,1,2,2].
  - The deficit total over A is 2, since X and Y have type (3,2,3,6) in both 2-secant-graph cases.
- **Soundness direction.** Every auxiliary variable can be set from a real A, because selectors are set iff the actual type holds. Non-exclusive selectors only weaken the formula. So UNSAT of all cubes would exclude the case. `gen_cube.CNF.counter` was re-read; it is Sinz-style with full equivalence, and j > i+1 is forced false. It is correct.
- **What a closure still needs.** (D6)–(D8) are consequences derived in README §2, not statements of Lemma 640red. My derivations above agree with them, but a closure through this route needs them written in the paper.

## Other findings (not blocking the "not certified" status)

1. **Wrong formula size.** README §4 (line 80), the worker summary and `paper_snippet_627.tex` (line 20) state 282,711 / 4,896,559. The certified formulas have 274,092 / 4,880,335. The README §2 "about 2.8·10^5 / 4.9·10^6" is loosely acceptable.
2. **Checker identity is not bound by acceptance.** `accept640.py` checks only the verdict string in the R640 line. Unlike `compute/xcc/accept.py`, it does not require the `TOOLS` lines with the pinned commits and source shas in the logs. This should be added before any full run is accepted.
3. **`NOT-STARTED` lines block acceptance.** `run.sh` writes 3-field `NOT-STARTED` lines, which `accept640.py` rejects as "malformed". This is conservative, but it would block ACCEPTED even after those items are re-run, unless the logs are filtered.
4. **Untested derivations and selectors in the logged controls.** The controls read (D6)–(D8) off the test sets, so the 6-27-specific derivations of the type lists are covered only by the hand check above. In the logged control run, selectors were exercised only at p = 7.
5. **Pre-resize cost figure.** The "Cost per cube (0,0) 588 s" figure in README §4 belongs to the pre-resize formula.
6. **The F0_c0 gzip proof is ephemeral.** It lives only in session scratch (as the worker said). It was re-checked here but will not persist.

## Conclusion

The two certified cubes are genuine:
- I rebuilt both CNFs to the logged sha256.
- I re-checked the stored F0_c0 proof with both pinned checkers.
- I independently regenerated the F6_c1176 proof, bit-identical, and re-checked it with both checkers.

The encoding matches Lemma 640red plus correctly derived consequences, with no silent restriction, and the cube split is complete. The status "not certified (2/8,239)" is accurate.

The paper snippet, however, carries wrong formula sizes (282,711 / 4,896,559 instead of 274,092 / 4,880,335), and so do README §4 and the summary. It must be corrected before it is pasted into sec_07/sec_09.

ACCEPT: no — the proofs, hashes, encoding and split check out, but the paper snippet (and README §4) state the wrong variable and clause counts (282,711 / 4,896,559 vs the certified 274,092 / 4,880,335); fix these numbers (and preferably bind the TOOLS lines in accept640.py) and the deliverable is acceptable as an uncertified-status report.
