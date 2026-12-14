# Wave 48: closing V\*(8). The last open V = 2 class is UNSAT, the HiGHS-only class is LRAT-certified, and V\*(8) = 4 exactly (LRAT)

Status: research memo, reviewed (review.md); GO as certified data: V\*(8) = 4 exactly, LRAT-certified (44 profiles with V < 4 excluded, 4970 cubes; (0,6,3,0) independently re-checked 126/126); NO-GO as a route, and V\* positivity does not track primality. Review edits R1–R7 applied.

Lens (W45-vstar-arithmetic, untried variant 1): decide the last open q = 8, V = 2 Lemma-P class
(0,6,3,0) ↔ (0,0,6,3) (s = 21/22) by finer cube-and-conquer, LRAT-certify the HiGHS-only class
(0,3,6,0) ↔ (0,0,3,6), and state what V\*(7) > 0, V\*(8) > 0, V\*(9) = 0 say about characteristic 3 versus primes.
I used the remaining budget to go up the ladder (W45 untried variant 2).

Labels: **solid** means a checked LRAT certificate for every cube, plus a proved cube cover and proved symmetry
reductions. **data** means solver or LP output without a certificate. Other labels: **heuristic**, **refuted**.
Novelty is stated only as "not found in the repo / literature read".

Compute: about 130 CPU-min over about 75 min wall (two cores, nice 19). The recorded runs are 4970 Frobenius cubes, 122 CPU-min solve + check (102.3 solve + 19.6 check); UNKNOWN probes account for about 8 CPU-min. Regeneration (`run_all.sh`) costs the recorded 122 CPU-min. Tools: CaDiCaL 3.1.0
(`--lrat --no-binary`) and `lrat-check` from the drat-trim repository (the same binaries as W45). All LRAT proofs
went to a scratch directory outside the repository and were checked there. The repository keeps only the
per-cube CNF sha256 and proof sha256 (`out/*.jsonl`) and one aggregate sha256 per class (`out/aggregates.jsonl`).
Gzipped proofs were kept in the scratch directory (outside the repository) for 45 cubes: the 42 proofs of the
(0,6,3,0) class (about 100 MB) and 3 proofs (cubes c0–c2) of the (0,3,6,0) class. Everything
else was deleted after checking. Total proof volume: 27.7 GB, at most 11.3 MB per cube.

## 0. Summary

1. **(0,6,3,0) ↔ (0,0,6,3) is UNSAT (solid).** The cubes are the loads on the lines x = c (here one placement),
   times the choice of S-points on x = 0, times the choice on x = 1. That gives 126 cubes, which Frobenius
   reduces to 42 (the group acts freely). Every cube is LRAT-verified, in 1–3 s per cube and 100 s in total.
   W45 had the coarse x0 cubes UNKNOWN at 170 s, and its reviewer had UNKNOWN at 240 s. For redundancy, the Lemma-P
   partner σ = 1 (0,0,6,3) was run separately: also 42/42 LRAT-verified.
2. **(0,3,6,0) ↔ (0,0,3,6) is UNSAT (solid).** Before this, only HiGHS (W43 LP) excluded it. The x0 cubes alone
   (40 cubes) are UNKNOWN at 120 s. The x0 × x1 cubes (2520 → 840 after Frobenius) are 840/840 LRAT-verified,
   in 1716 s of solving and 277 s of checking.
3. **Hence V\*(8) > 2 (solid).** Every one of the 22 window profiles with V ≤ 2 is excluded by a certificate, by
   Lemma P, or by the moment window. The W45 conditional ("V\*(8) = 2 iff (0,6,3,0) is realisable, granting HiGHS
   for (0,3,6,0)") resolves to the second alternative. So V\*(8) ≥ 20/9, which is the deliverable.
4. **Going further (solid):**
   - Level 20/9: all 4 Lemma-P classes are LRAT-UNSAT. These are (0,5,4,0) (252 cubes), (0,4,5,0) (630 cubes),
     (4,5,0,0) (5 cubes) and (5,4,0,0) (2 cubes). Three of them were previously only LP-infeasible (HiGHS), and
     (0,5,4,0) was LP-feasible and never run.
   - Level 26/9: both classes, (1,6,2,0) (252) and (2,6,1,0) (210), are LRAT-UNSAT. Both are LP-feasible; W45 had
     0 of 5 coarse cubes at 60 s.
   - Level 32/9: (0,8,0,1) (35), (1,5,3,0) ↔ (0,1,5,3) (252), (3,5,1,0) ↔ σ=1 (0,3,5,1) (280), σ=1 (1,0,8,0) (14) and
     σ=1 (1,5,3,0) (14) are LRAT-UNSAT. Two profiles are excluded by the window and Lemma P (W45). The last
     profile, σ=0 (0,3,5,1) at s = 25 (LP-infeasible, HiGHS), is LRAT-UNSAT as well (2100 cubes, 1427 s solve, 329 s check).
   - The W43 witness (2,5,2,0), |S| = 18, re-checked here, has V = 4, and V = 4 is also its minimum over all 73 points.
   - **Therefore V\*(8) = 4 exactly (solid).** All 44 window profiles with V < 4 are excluded by certificates, Lemma P or the window.
5. **Cube cover and reductions.** The cube generator is code written for this wave (`cnc3.vertical_cubes`). It is exhaustive by
   construction (§2). It was also tested empirically: every model of the base CNF lies in exactly one raw cube,
   and its Frobenius orbit meets a representative. This was checked exhaustively at q = 4, 5 (60 + 60 + 160 models),
   on 300 models at q = 9, and on 100 + 100 models at q = 8 ((2,5,2,0) and its partner); there were 0 failures. The
   encoding, the symmetry breaking and the Frobenius reduction are W43/W45's and were reviewed there. CNF and proof
   hashes reproduce bit for bit (cubes 0 and 41 of (0,6,3,0) were re-run).
6. **Char 3 versus primes (heuristic; §4).** The certified table is V\*(3) = V\*(4) = V\*(5) = 0, V\*(7) = 2,
   V\*(8) = 4, V\*(9) = 0 and V\*(13) = ∞.
   - Positivity of V\* does **not** separate primes from prime powers: V\*(8) > 0 although q = 8 = 2³ is not
     prime (V values are not normalised across q, so 4 > 2 is not a rigidity ranking).
   - The only q ≥ 7 with V\* = 0 is q = 9, where the char-3 additive mechanism (W34-c1 family) supplies the
     witnesses.
   - So in this data, pencil rigidity is generic and the exception is char 3, not "prime". Any primality-specific
     NO argument cannot live at the level of the pencil-variance threshold.
   - "char 3 ⇒ V\* = 0" rests on q = 9 alone (q = 3 is trivial). The parallel wave-48 q = 27 memo, now reviewed
     (W48-char3-q27), shows that the additive (graph-F₃-affine) ansatz has no U2/B0 set at q = 27, 81; the
     elation-invariant model is undecided; V\*(27) is open. So that implication may be a small-q effect
     (heuristic).

ROUTE TO PROOF: no. These are finite-q facts about one restricted shape (low-variance pencils). V\* > 0 holds
equally for a prime (q = 7) and for a power of 2 (q = 8), so the threshold carries no primality information. The only V\* = 0
case beyond q = 5 is an explicit char-3 construction that does not obviously persist.

## 1. Setting (recalled from W43/W45)

S is a (1..4)-set of PG(2,q): every line meets S in 1 to 4 points. Fix O = (0:1:0), and let σ = [O ∈ S] and
a = (a1..a4), where a_k is the number of lines through O of load k. Write s = |S| = Σ k a_k − qσ, the pencil mean
μ = (s + qσ)/(q+1), and V = Σ_{L∋O}(n_L − μ)². V\*(q) is the minimum of V over all (1..4)-sets and all points O.

The moment window at q = 8 is s ∈ [12, 25]. Lemma P (W45) is the bijection S ↦ S ∪ {O}. It pairs
(σ = 0, (a1,a2,a3,0), s) with (σ = 1, (0,a1,a2,a3), s+1) and preserves V. A profile whose partner lies outside
the window is impossible.

## 2. Cubes (solid)

The base CNF is `enc2.py` (W45). It has these parts:
- direct 5-subset clauses on every line;
- one-hot load indicators e_{L,k} on the pencil lines with exact load forcing;
- totalizers "exactly a_k pencil lines have load k".

Symmetry breaking (W43 §2): the three largest loads go on x = 0, x = 1 and l_∞; (0,0), (0,1) ∈ S if k0 − σ ≥ 2;
(1,0) ∈ S if k1 − σ ≥ 1.

**Cube family (`cnc3.vertical_cubes`, option `verts=0,1`).** A cube consists of:
- a placement of the remaining load multiset on the q − 2 lines x = c (c ≠ 0, 1);
- for x = 0 and x = 1, a choice of exactly (load − σ − #known) further affine points of S among the affine points
  of that line not fixed by symmetry breaking, with every other affine point of the line set false.

*Exhaustive.* Every vertical line passes through O. O is its only non-affine point, and O ∈ S iff σ = 1. So a
vertical line of load k carries exactly k − σ affine points of S. The known points are forced true by unit
clauses. Hence every model meets exactly one placement and exactly one point choice on each listed line, and the
cubes partition the models.

*Frobenius (W45 Lemma F).* φ(x:y:z) = (x²:y²:z²) is a collineation. It fixes O, x = 0, x = 1, l_∞, (0,0), (0,1)
and (1,0). It permutes the other lines and points, maps the base CNF to itself, and maps cubes to cubes, so one
cube per ⟨φ⟩-orbit suffices. For x0 × x1 cubes, φ acts freely on the x = 0 choices whenever these avoid
y ∈ {0, 1}, which gives the factor 3 (126 → 42, 2520 → 840).

*Empirical test (`test_cover.py`, `out/test_cover.txt`).* Each model of the base CNF (enumerated with blocking
clauses on the point variables) satisfies exactly one raw cube, and its φ-orbit meets ≥ 1 representative. The proof above carries the claim; the test is a sanity check.
Results:
- exhaustive at q = 4: (0,5,0,0) with verts 0,1,2, and σ=1 (0,0,5,0). The verts 0,1,2 test does not exercise the
  Frobenius reduction ({0, 1, 2} is not φ-closed at q = 4; 18 → 18 cubes);
- exhaustive at q = 5: (0,6,0,0);
- 300 models at q = 9: U2;
- 100 + 100 models at q = 8: (2,5,2,0) / (0,2,5,2).

There were 0 failures. The q = 8 and q = 9 samples are capped MiniSat enumerations, not uniform samples.

## 3. Results at q = 8

Window [12, 25]. Each row is one Lemma-P class (or an unpaired profile). "Cubes" counts Frobenius
representatives with x0 × x1 point cubes unless marked; "load only" means placement cubes only.

| V | class (σ=0 rep ↔ σ=1 partner), s | status before | cubes | verdict here | agg sha256 (prefix) |
|---|---|---|---|---|---|
| 0 | (0,9,0,0) ↔ U3 | W38 DRAT + Lemma P | — | (solid before) | — |
| 8/9, 14/9 | 4 classes + 2 window | W45 LRAT / window | — | (solid before) | — |
| 2 | (1,7,1,0), (3,6,0,0), (6,3,0,0) | W45 LRAT | — | (solid before) | — |
| 2 | **(0,6,3,0) ↔ (0,0,6,3), s = 21** | OPEN | 42 | **UNSAT, LRAT** (100 s solve) | ee17149e… |
| 2 | (same, σ = 1 side, redundant) | OPEN | 42 | UNSAT, LRAT (102 s) | 7c4e5cad… |
| 2 | **(0,3,6,0) ↔ (0,0,3,6), s = 24** | HiGHS only | 840 | **UNSAT, LRAT** (1716 s) | 744159ec… |
| 20/9 | (0,5,4,0) ↔ (0,0,5,4), s = 22 | LP-feasible, not run | 252 | UNSAT, LRAT (486 s) | c4edb903… |
| 20/9 | (0,4,5,0) ↔ (0,0,4,5), s = 23 | HiGHS only | 630 | UNSAT, LRAT (1218 s) | ed838e27… |
| 20/9 | (4,5,0,0) ↔ (0,4,5,0), s = 14 | HiGHS only | 5 (load only) | UNSAT, LRAT (4 s) | cefacd60… |
| 20/9 | (5,4,0,0) ↔ (0,5,4,0), s = 13 | HiGHS only | 2 (load only) | UNSAT, LRAT (1 s) | 92915dbd… |
| 26/9 | (1,6,2,0) ↔ (0,1,6,2), s = 19 | LP-feasible, not run | 252 | UNSAT, LRAT (252 s) | 87a11b16… |
| 26/9 | (2,6,1,0) ↔ (0,2,6,1), s = 17 | 0/5 coarse cubes at 60 s | 210 | UNSAT, LRAT (192 s) | 95c7679a… |
| 32/9 | (0,8,0,1) unpaired, s = 20 | LP-feasible | 35 | UNSAT, LRAT (94 s) | 710cfc32… |
| 32/9 | (1,5,3,0) ↔ (0,1,5,3), s = 20 | LP-feasible | 252 | UNSAT, LRAT (406 s) | b408ae31… |
| 32/9 | (3,5,1,0) ↔ σ=1 (0,3,5,1), s = 16 | 4/8 coarse cubes | 280 | UNSAT, LRAT (132 s) | 9bb6e1a7… |
| 32/9 | σ=1 (1,0,8,0) unpaired, s = 17 | LP-feasible | 14 | UNSAT, LRAT (9 s) | 6d00d2ef… |
| 32/9 | σ=1 (1,5,3,0) unpaired, s = 12 | HiGHS only | 14 | UNSAT, LRAT (1 s) | 4e7a0e2e… |
| 32/9 | σ=0 (1,0,8,0) s = 25; σ=1 (0,8,0,1) s = 12 | — | — | impossible (partner outside window, W45) | — |
| 32/9 | **σ=0 (0,3,5,1) unpaired, s = 25** | HiGHS only | 2100 | UNSAT, LRAT (1427 s) | 9add7f88… |
| 4 | (2,5,2,0), s = 18 | W43 witness | — | SAT (re-checked, `out/witness_V4.txt`) | — |

The full per-class aggregate lines are in `out/aggregates.jsonl`. Per-cube CNF sha256, proof sha256, proof size
and solve/check times are in `out/q8_*.jsonl`.

**Conclusion at q = 8.** V\*(8) = 4 exactly (solid). Before this wave, W45 had V\*(8) ∈ {2, 20/9, 26/9, 32/9, 4}.

**Comparison with q = 7.** At q = 7 the ladder breaks at V = 2, with two realised classes (W43): profiles of the
form "U2 with one 2 split into 1 + 3" ((1,6,1,0) ↔ (0,1,6,1)), and (4,4,0,0) ↔ (0,4,4,0). At q = 8 the same perturbation (1,7,1,0) is UNSAT (W45). The first realised
level is V = 4, at (2,5,2,0) = "U2 with two 2s split into 1 + 3". Every centre-of-window class at q = 8 needed
the x0 × x1 split to become tractable: whole instances run 170+ s with no verdict, while split cubes typically take 1–3 s (max 16 s over 4970 cubes)
each. That is consistent with the W30–W45 picture that the hard instances sit at the window centre (s ≈ 2q + 2 …
2q + 9).

## 4. Characteristic 3 versus primes: what the data say (heuristic, with the solid facts marked)

Certified values (solid):

| q | 3 | 4 | 5 | 7 | 8 | 9 | 11 | 13 |
|---|---|---|---|---|---|---|---|---|
| char | 3 | 2 | 5 | 7 | 2 | 3 | 11 | 13 |
| V\*(q) | 0 (trivial, C ≥ q+1) | 0 | 0 | 2 | 4 | 0 | ? | ∞ (no (1..4)-set) |

What can be said:
- **The rigidity V\* > 0 is not a primality phenomenon (solid as a statement about these two values).** q = 7
  (prime) and q = 8 (char 2, r = 3) both have V\* > 0: V\*(8) > 0 although q = 8 is not prime. (V values are not
  normalised across q, so V\*(8) = 4 > 2 = V\*(7) is not a rigidity ranking; heuristic.) A NO argument that must use "p prime" (BARRIERS: it must act at the window centre
  and use primality) cannot get its primality input from this threshold, because the threshold behaves identically
  or better at q = 8.
- **The only q ≥ 7 with V\* = 0 is char 3 (solid for q ≤ 9; data beyond).** The q = 9 witnesses come from the
  F₃-linear graph construction (W34-c1, W45-b0; the additive x ↦ x³ structure that is compatible with C = 4
  because p = 3 ≤ C). In char 2, additive structure is also compatible with C = 4 (p = 2 ≤ C). Even so, V\*(8) > 0.
  The W45 degree-≤3 pair family gives no U2 set at q = 8 or 16. So "additive structure available" is not enough;
  the q = 9 mechanism is specifically char 3.
- **"char 3 ⇒ V\* = 0" is supported by one non-trivial point (q = 9).** The parallel wave-48 q = 27 memo, now
  reviewed (W48-char3-q27), shows that the additive (graph-F₃-affine) ansatz has no U2/B0 set at q = 27, 81; the
  elation-invariant model is undecided; V\*(27) is open. So the char-3 exception may be a small-q effect of
  q = 9 (heuristic).
- **Small q.** V\* = 0 at q = 4, 5 is consistent with the window being wide relative to q (the W45 reading). With
  q = 7, 8 rigid and q = 9 not, the data fit "rigid unless an explicit algebraic construction exists". This is the
  same "primes look random, structure is the exception" picture as W30–W45. It is not a distinction between primes
  and prime powers (heuristic).
- **What would change this reading:** V\*(16) = 0 (a char-2 exception) or V\*(11) = 0 (a prime exception). Neither
  is decided (q = 11 is hours per class even with x0 × x1 cubes, and there is no Frobenius reduction; heuristic
  extrapolation from W45).

## 5. Labels

- **Solid:** the LRAT exclusions above (every listed class; per-cube hashes in `out/`); the cube cover (proof
  in §2 plus the empirical test); V\*(8) > 2, and more precisely V\*(8) = 4 exactly; the q = 8 witness at V = 4 re-checked; bit-for-bit reproducibility on 2 cubes.
  Independently re-checked in the review: (0,6,3,0) 126/126 cubes UNSAT with a different field modulus, point
  order, symmetry scheme and cube family (no LRAT); (0,3,6,0) 45 sampled cubes UNSAT; hashes reproduced for
  (5,4,0,0) and (0,6,3,0) cube 17; the review also found a second |S| = 18 set with V = 4.
- **Data:** none of the q = 8 verdicts depends on LP any more. (0,3,5,1), (0,3,6,0) and the three HiGHS-only 20/9 classes are now LRAT-certified.
- **Heuristic:** §4 interpretation (char 3 versus primes); cost extrapolation to q = 11.
- **Refuted:** "V\* > 0 marks primes", in both directions: q = 8 refutes "V\* > 0 ⇒ q prime"; q = 3 and q = 5
  refute "q prime ⇒ V\* > 0".

## 6. Files

- `scripts/cnc3.py`: finer cube-and-conquer (`verts=`, `part=`, `only=`, `keep=`), using LRAT per cube.
- `scripts/agg.py`: completeness check and aggregate sha256 per class.
- `scripts/test_cover.py`: empirical cube-cover test.
- `scripts/check_witness.py`: re-check of the W43 V = 4 witness.
- `scripts/run_all.sh BIN WORK`: regenerates everything (about 122 CPU-min, as recorded).
- Copied unchanged from W45: `enc2.py`, `plane.py`, `check.py`, `profiles.py`.
- `out/q8_*.jsonl`: one line per cube (cube index, CNF sha256, solve time, verdict, LRAT status, proof sha256,
  size), plus header and summary lines.
- `out/aggregates.jsonl`: one line per class, with verdict, cube count and aggregate sha256 over
  cnf_sha‖proof_sha in cube order.
- `out/test_cover.txt`, `out/witness_V4.txt`.
- Proofs are not in the repository. They are regenerated deterministically by `cnc3.py` from the same binary and
  CNF.

## TRIED_LOG entry draft

### W48-v8-close — Close V\*(8): finer LRAT cube-and-conquer (x0 × x1 point cubes, Frobenius) on the open and HiGHS-only q = 8 classes, then the whole ladder below V = 4: V\*(8) = 4
- **Wave / dir:** wave 48, `2026-12-13_wave48_v8_close/`
- **Direction:** NO (lower bound), restricted shape. Sequel to W45-vstar-arithmetic; executes its untried variants 1
  and 2.
- **Method & exact parameters:**
  - W45 `enc2` encoding and W43 symmetry breaking.
  - Finer cubes: load placement on x = c (c ≠ 0, 1) × the S-points on x = 0 × the S-points on x = 1. Frobenius orbit
    reduction (factor 3).
  - CaDiCaL 3.1 `--lrat`, with lrat-check per cube. Proofs stay outside the repo; only sha256 values are kept.
  - The cube cover is proved, and tested on all models at q = 4, 5 and on samples at q = 8, 9.
  - About 130 CPU-min, 2 cores, nice 19; 4970 cubes, 27.7 GB of proofs checked and deleted.
- **Outcome (reviewed; independent re-check of (0,6,3,0) 126/126 UNSAT):**
  - (0,6,3,0) ↔ (0,0,6,3) UNSAT: 42/42 cubes on both sides, about 100 s each side.
  - (0,3,6,0) ↔ (0,0,3,6) UNSAT: 840/840 cubes, 1716 s; previously HiGHS-only.
  - Hence V\*(8) > 2 (certified).
  - Also LRAT-UNSAT: all 4 classes at 20/9, both classes at 26/9, and all 6 remaining at 32/9 (σ=0 (0,3,5,1): 2100 cubes).
  - V\*(8) = 4 exactly, certified (V = 4 attained by the W43 (2,5,2,0) witness).
  - Interpretation (heuristic): V\* = 2 at q = 7 (prime), V\* = 4 at q = 8 (char 2; V\*(8) > 0 although q = 8 is
    not prime; V is not normalised across q, so 4 > 2 is not a rigidity ranking), and V\* = 0 at q = 9 (char-3
    additive construction; the additive ansatz is empty at q = 27, 81 by W48-char3-q27, V\*(27) open). q = 8
    refutes "V\* > 0 ⇒ q prime"; q = 3, 5 refute "q prime ⇒ V\* > 0". No primality signal.
  - ROUTE TO PROOF: no.
- **Why it stopped:** the deliverable is reached. The q = 8 ladder below V = 4 is closed (V\*(8) = 4 exactly). The
  threshold is a finite-q fact about a restricted shape and carries no primality information.
- **Untried variants:**
  - q = 16 (Frobenius of order 4, x0 × x1 cubes) as a second char-2 data point.
  - q = 11 U2 ≡ U3 with x0 × x1 × x2 cubes (no Frobenius; hours).
  - A human-readable reason why (1,7,1,0) and (0,6,3,0) die at q = 8 but (1,6,1,0) lives at q = 7 (for example,
    the unsat cores of the 42 (0,6,3,0) cubes).
  - Certified proofs for the remaining W43/W45 LP-only verdicts at q = 11.
