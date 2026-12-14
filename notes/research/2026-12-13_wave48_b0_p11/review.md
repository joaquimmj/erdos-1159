# Review: W48-b0-p11 (B0 at p = 11, C = 4, Lemma-P cubes with CaDiCaL + LRAT)

Reviewer budget: 1 core, nice 19, about 35 min (shared machine). Reviewer scripts are in a scratch directory outside the
repository (`rvw48b0/indep.py`, `lemmap.py`, `p11sample.py`, `mom.py`, `php.py`); nothing in the repository was edited
except this file, and nothing was committed.

## Verdict

**GO as certified partial data** (cubes 0–6 of 12 refuted, cube 7 41/55), once the required edits below are made.
**NO-GO as a route to proof.** I found no mathematical error and no counterexample. All the required edits are
about labels, citations and naming.

## Per-claim verdicts

| # | Claim (memo §) | Verdict | How checked |
|---|---|---|---|
| 1 | Lemma P (W45 pigeonhole on δ = (f − g)²) and the 12 cubes at p = 11 (§1) | **CONFIRMED** | Re-derived by hand. Pigeonhole: q columns, (q − 1)/2 nonzero squares, so 3 columns share δ. Normalisation: x-affine map, then y ↦ by + d, then a shear. The third column becomes {a, a ± 1} = {a', a'+1}, and y ↦ 1 − y gives a ~ −a. Permuting the three columns gives the S₃ action on c (I checked x ↦ x/c followed by the shear y ↦ y − a x). At p = 11 the orbits are {2, 6, 10} and {3, 4, 5, 7, 8, 9}, there is no size-2 orbit (11 ≢ 1 mod 3), and the a-classes are 0..5. The cube file is identical to W45's. |
| 2 | Lemma P loses no orbit at q = 5 and q = 9 (§1) | **CONFIRMED at q = 5; consistent at q = 9 (partial)** | Own projective encoding, with all lines generated from PG(2,q) incidences (totalizer cardinality, cadical195 via pysat, own GF(9) = F₃[i]). I enumerated the G-complete slice "column 0 = {0,1}, 0 ∈ column 1" and normalised every model to a Lemma-P cube constructively, brute-forcing over all equal-δ column triples and all y-maps. **q = 5: 600 models (matches W43/W45), 0 not reducible, all 3 cubes hit. q = 7: 0 models. q = 9: only branch v = i finished in budget, with 144 models, 0 not reducible, 6 of the 10 cubes hit.** q = 27 was not attempted because it is out of reach. |
| 3 | Cubes 0–6 UNSAT, 385/385 subcubes LRAT-verified (§2) | **CONFIRMED as certified (proof files not retained)** | (a) `lrat_cubes.jsonl` has 426 records, no duplicate (cube, pair), every rc = 20, every `lrat_check` = VERIFIED, every `empty_clause_line` = true, 426 distinct CNF and proof hashes, 27.46 GB. (b) The cover is right: B0 forces exactly 2 points per column, so the 55 pairs on an unfixed column cover the cube. `summarize.py` asserts this. (c) The CNFs are reproducible: 4 random subcube CNFs regenerated with `cnf_text` match the recorded sha256. (d) The acceptance rule is sound: on a pigeonhole test instance, `lrat-check` prints `c NOT VERIFIED` for a proof with one hint removed and for a truncated proof (no empty clause), and the lead's parser rejects both (the `"NOT" not in o` guard matters, because the corrupted run also prints `c SUCCESS`). (e) Independent sample: 20 subcubes split on **column 10**, using the reviewer's projective encoding and cadical195 (no certificate). At least 2 come from each of cubes 0–7, and 4 cubes get a third. **All 20 are UNSAT**, in 1.6–16 s each. |
| 4 | W45 encoding is unchanged; CNF hash prefix 5f45064532d696bc (§2) | **CONFIRMED, with a labelling slip** | `gencnf.py` and `gf.py` are byte-identical to W45's. The prefix 5f45… is the unsplit CNF of **this memo's cube 0** (columns 0, 1, 2 = {0,1}), which W45 calls "cube 1 of 12" (1-indexed). The memo writes "cube-1 CNF", which in its own 0-indexed table means (c, a) = (2, 1), whose hash is 7847c1624e83eb6a. See R1. |
| 5 | Independent re-check of cube 0 (binomial encoding, column-10 split, kissat + drat-trim) (§3) | **CONFIRMED** | Read the script: no pysat, no auxiliary variables, its own numbering and mod-p lines. The jsonl has 55/55 records, all `s VERIFIED`, with the exact-match parse. The reviewer's own sample (claim 3e) adds a third encoding. |
| 6 | Cube 7 41/55; cubes 8–11 not run; no SAT anywhere (§2) | **CONFIRMED** | The 14 missing pairs of cube 7 are all the pairs inside {5..10}. 234 = 14 + 4·55 is right. The "1–2 CPU-h" estimate is heuristic, as labelled. |
| 7 | Pencil form ⇔ B0; conditional consequences (a)–(c) (§0, §4) | **CONFIRMED as conditionals** | Pencil equivalence: PGL(3,11) is transitive on flags (R, ℓ), so ℓ∞ can be taken to be the non-load-2 line. (a) follows: p + 1 = 12 lines through R, so "at most 10 of load 2" is the contrapositive. (b) c_B(11) ≤ 5 is the W34-c3 C = 5 witness. (c) U2 = B0 with k = 2, and U3 follows via the **W45-vstar pairing lemma**. That is a different "Lemma P" from §1 (R2). |
| 8 | B0 at p = 13 empty since c(PG(2,13)) = 5 (§4, TRIED draft) | **CORRECT, NOT NEW** | W45-vstar (§0 item 6 and §3.3) already states that no (1..4)-set exists at q = 13, which makes every pencil profile, B0 included, vacuous. The TRIED draft lists it as an outcome without that citation (R3). |
| 9 | Second-moment per-slope deficit: 2q (3 ∤ q), 4q (3 ∣ q) (§5) | **CONFIRMED** | Re-derived. The maximum of Σa(a−1) under Σa = 2q with a ∈ [1,4] or [0,3] is 4q − 2 when 3 ∤ q and 4q when 3 ∣ q. With 4q(q − 1) needed, the total deficit is 2q or 4q. Numerically, 50 q = 5 models give deficit 10 = 2q and Σ_nonvert (4 − x)(x − 1) = 20 = 4q (the W34-c1 identity) every time. Correctly labelled as bookkeeping that is not new. |
| 10 | "24% fewer nodes at q = 9" (§5) | **WEAKLY SUPPORTED** | The 88.5M vs 116.7M comparison sets the new enumerator (`enum_mom.c`, rule on) against a *different* program (W45 `enum2`), so branching order and implementation are confounded. Only the q = 7 figures (122677 → 119324) look like a same-program on/off comparison. See R4. |
| 11 | ROUTE TO PROOF: no (§6) | **AGREE** | A finite special shape at the lower edge of the window, with no use of primality. |

No result of the lead was refuted. No SAT assignment turned up in any reviewer run. I found no instance of B0 at
q = 7, and the q = 5 calibration (600) matches.

## REQUIRED edits

- **R1 (labelling).** §2: replace "the cube-1 CNF has sha256 prefix 5f45064532d696bc" with "the unsplit CNF of
  cube 0 (W45's 'cube 1 of 12', columns 0, 1, 2 = {0,1}) has sha256 prefix 5f45064532d696bc, as in W45". The memo's
  cubes are 0-indexed; its cube 1 has prefix 7847c1624e83eb6a.
- **R2 (name collision).** The repo has two different "Lemma P"s: W45-b0's pigeonhole cube reduction and
  W45-vstar's pairing bijection S ↔ S ∪ {O}. §4(c), the lead summary and the TRIED draft ("via the W45-vstar Lemma P
  bijection") must name them apart, e.g. "Lemma P (W45-b0, pigeonhole)" and "pairing lemma (W45-vstar)".
- **R3 (citation / not new).** §4 and the TRIED draft "Remark (solid, trivial): B0 empty at p = 13" should cite
  W45-vstar §0 item 6 / §3.3, which already records that PG(2,13) has no (1..4)-set. Move it out of "Outcome" into
  context.
- **R4 (side claim).** §5, §6 and the TRIED draft: either measure the node count at q = 9 with the moment cut on and
  off *in enum_mom.c*, or reword to "88.5·10⁶ nodes vs 116.7·10⁶ for W45's enum2 (different program; the reduction
  is not attributable to the cut alone)". The "24% fewer nodes" figure must not be stated as the cut's effect.
- **R5 (label definition).** The memo defines solid as "verified certificate **and** a cross-check", but only cube 0
  has an independent cross-check. Either relax the definition for cubes 1–6 to "LRAT-verified certificate + proved
  cover + proved symmetry reduction" (the W45-vstar standard), or record the reviewer's 20-subcube
  independent-encoding sample (all UNSAT, data) as the cross-check for cubes 0–7. Keep "proof files not retained;
  CNF hashes reproducible, re-run ≈ 2.2 CPU-h" explicit in §6.
- **R6 (q = 9 Lemma-P wording, optional).** §1 says the Lemma-P check at q = 9 "loses nothing". Note that this
  uses the lead's own enumerator. The reviewer's independent check covered only one column-1 branch (144 models,
  all reducible).

## Hygiene

- Nothing in git, no other repo file touched (consistent with the summary). No proofs in the repo. Scripts run from
  the memo directory. `regen.sh` references the binaries by path argument.
- The scratch work directories `w48b0/lw` and `w48b0/bw` are empty, so the proofs were deleted as claimed.
- Literature: the memo makes no external-novelty claim, only "not found in repo / literature read". The reviewer
  did no new arXiv search. The repo's PRIOR_ART and BARRIERS_INDEX hold no B0 p = 11 result, and the TRIED_LOG has
  only W45's undecided cube-1 run. So this is not a repeat; it is the W45 untried variant, executed.

## GO / NO-GO

GO as certified partial data after R1–R5. NO-GO as a route.

SURVIVES AS ROUTE TO PROOF: no — only 7 of 12 cubes are certified and p = 11 is undecided; even a full UNSAT would be one more finite fact about a special lower-edge shape (|S| = 2p + k), with no primality input and nothing about the centre of the size window.
