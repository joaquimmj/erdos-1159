# Adversarial review: W51-multicentre-SA2

Reviewer compute: about 22 CPU-min, 1 core, nice 19. My own scripts and outputs are in the session scratchpad, not in
the repository:
- `rev51/` in the reviewer's session scratchpad (outside the repository): `pg.py`, `prof_badms.py`, `cube0_cp.py`, `cubes_cp.py`,
  `lp_psd.py`, `sdp.py`, plus the logs.

No repository file other than this one was edited. Nothing was committed.

## Verdict: GO as a recorded negative/partial result. NO-GO as a route to proof.

The memo is careful about the open/closed status of the cells. Its main defects are wording:
- The "no degree-2 certificate" claim is wider than what the LP shows.
- It does not cite W5-sdp as a precedent.
- One heuristic is labelled solid.
- The "needs a 180 MB proof" reading is contradicted by an 8 s independent solve.

## Per-claim verdicts

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | Lemma M: C ⊆ C′ ⇒ R(q,C′,d) ⊆ R(q,C,d) | **SOLID** (re-derived) | See note 1. |
| 1b | Units (1,0), (1,1) for k = 2 and (1,1) for the triangle; validity inside every profile cube | **SOLID** (re-derived) | See note 2. |
| 2 | Degree-2 "SA" LP is feasible for k = 1, 2, 3 and for the exact problem | **SOLID as an LP fact; the reading is OVERCLAIMED** | See note 3. |
| 3a | 16 admissible profiles at A | **SOLID** (reproduced) | My own enumeration gives the same 16 profiles, in the same order. |
| 3b | OPB encoding of cube 0 is a valid encoding of the relaxation | **SOLID** (reproduced) | See note 4. |
| 3c | Cube 0 is UNSAT, VeriPB-certified | **SOLID**, and **independently confirmed** | See note 5. |
| 3d | Cubes 1 and 15 TIMEOUT; cubes 2–14 unfinished | **numerical, correct as stated** | My CP-SAT also returns UNKNOWN at 120 s on cubes 1–5 (cubes 6–15 not run). |
| 4 | Hunts UNKNOWN; kill condition neither triggered nor refuted | **numerical, correct** | Logs match. UNKNOWN is correctly called weak evidence. |
| 5a | Bad tier-2 multisets: 5–8 at q = 7, 29–45 at q = 11 | **SOLID** (reproduced) | See note 6. |
| 5b | "The same certificate is weaker by a factor of ~5 at q = 11" | **HEURISTIC, mislabelled as solid** (§0 item 5) | See note 7. |
| 6 | Every relaxation is SAT at q = 9, so failing at q = 9 carries no information | **SOLID** | U2 exists at q = 9 (W48), and the relaxation is implied by the exact problem. Same at q = 4 and 5. q = 27: U2 is unknown (W48-char3-q27), so nothing can be said there. |
| 7 | "Even the most constrained/easiest cube needs a 180 MB cutting-planes proof"; "not local" | **REFUTED as worded** | See note 8. |
| 8 | Novelty: "SA-lift feasibility for the exact q = 7 U2 problem … not found in the repo" | **NEEDS QUALIFICATION** | See note 9. |
| 9 | Hygiene | **minor issues** | See note 10. |

Notes on the table:

1. **Lemma M.** A line that is far for C′ is far for C, so F′_P ⊆ F_P. Each line in F_P \ F′_P passes through a centre in C′ \ C, so it is exact with n ∈ [1,4]. All three tier-2 polynomials are ≥ 0 on [1,4]. The centre-line constraints of C are a subset of those of C′.

2. **Units.** For k = 2, the maps (x,y) ↦ (ax, bx + cy) fix O and A. They act transitively on the affine points with x ≠ 0, and S has 14 such points. The stabiliser of (1,0) is (x,y) ↦ (x, cy). The second point of S on the line x = 1 can then be mapped to (1,1). For the triangle, the line y = 0 is a centre line with at most 4 points, so S has a point with x, y ≠ 0. The groups fix A, so pencil profiles at A are preserved.

3. **Degree-2 LP.**
   - What holds: I re-ran k1 and k2 from `sa_lp.py`. Both are Optimal, with maximum row violation 3e-14 and 3e-13. The code sets z_aa = x_a, as it should.
   - Problem 1: these LP points are **not** PSD as moment matrices (minimum eigenvalue −1.51 for k1 and −1.58 for k2), so the LP alone says nothing about SOS (Lasserre).
   - Problem 2: the LP is SA level 1 plus pairwise products g·h of centre-line bounds. That is not "Sherali–Adams level 2". SA level 2 multiplies constraints by x_a·x_b and similar, which gives degree 3.
   - My extra check: LP plus a PSD 58×58 moment matrix (Clarabel) returns `optimal_inaccurate` for k2 (28 s) and for exact (31 s). So the conclusion probably survives for degree-2 SOS as well, but only numerically.

4. **OPB encoding.**
   - I regenerated the cube-0 OPB from the scripts and got sha256 prefix f34dd06b6e143958, with 453 variables and 809 rows. This matches the memo.
   - I took 19,000 random sets with U2 at O and every line through O or A of load 1..4. Every non-aggregate row (unary links, Σx = s, per-point identity, pair identity, cube rows) is satisfied, for each of the 16 cubes. So the redundant rows are valid and the cubes partition the space.

5. **Cube 0.**
   - The proof file in W51_WORK has sha256 prefix a7a3b15585444d85, which matches. The VeriPB log reads "s VERIFIED UNSATISFIABLE".
   - I could not re-run VeriPB or RoundingSat: neither binary is present any more (W51_BIN is gone).
   - **Independent check:** my own CP-SAT model (own plane code, U2 at O and A, tier-2 aggregates, the same units, 1 worker) returns INFEASIBLE in **8.4 s and 9.2 s**. This confirmation is not certified.
   - Caveat: the VeriPB log reports "unchecked deletion, weaker guarantee". That is harmless for an UNSAT verdict.

6. **Bad multisets.** My own enumeration gives:

   | q | counts | range |
   |---|---|---|
   | 7 | 8 7 6 5 6 7 7 6 | 5–8 |
   | 11 | 45 38 33 29 35 37 38 39 | 29–45 |
   | 13 | 82 73 63 53 65 70 73 73 | 53–82 |
   | 5 | all 2 | 2 |

   The memo's ranges are exact.

7. **"Factor of ~5".** The number of bad multisets does not measure how strong a certificate is. In addition, the comparison with "0 for a single centre at tier 3" compares tier 2 with tier 3.

8. **"Needs a 180 MB proof".**
   - The 182 MB proof is one solver's output, so it is only an upper bound on certificate size.
   - An independent CP-SAT run closes the same cube in about 9 s.
   - Cube 0 being the "easiest" cube is not established. It is only the cube that finished; it is plausibly the most constrained one.
   - The qualitative point stands: the certificate involves all 57 points and is not a bounded configuration.

9. **Novelty.**
   - W5-sdp (TRIED_LOG l.1566) already found that Level-2 Lasserre/SA (R2/R2+, including PSD) is feasible for the unrestricted (1..4)-set problem at q = 7, 11, 13, which is UNSAT at q = 7. W26-arith-momentLP and W33-sdp-prime-axioms are other moment LP/SDP precedents.
   - What is new here is the U2-restricted q = 7 exact instance with centre-line products. That is a modest variant of W5.
   - The profile-cube split is a W45/W48-style cube-and-conquer applied to a new cell. It is fine to record, but it is not a method novelty.
   - arXiv search: no paper found on SA/Lasserre for (1..4)-sets in projective planes.

10. **Hygiene.**
    - The proof and OPB files live only in the session scratchpad, and the RoundingSat/VeriPB binaries are not present. The certificate cannot be re-checked from the repository.
    - The memo header still says "not yet reviewed".
    - The memo says "Sherali–Adams level 2" throughout.
    - TRIED_LOG/BARRIERS do not yet contain the entry. W48 listed "SA level 2 on centre-line pairs" as untried, so this wave executes that item; it is not a repeat.

## REQUIRED edits

- **R1.** Replace "Sherali–Adams level-2 lift" with "degree-2 product LP (SA level 1 plus pairwise products of centre-line bounds)". Do this in the title, §0.2, §2, §4, §5 and §7.
- **R2.** Restrict the conclusion. Change "no degree-2 SA/Positivstellensatz certificate exists for any k" and "the exact UNSAT is not a pairwise-moment effect" to "no certificate in this degree-2 LP cone exists".
  - Add: the LP points are not PSD (minimum eigenvalue about −1.5).
  - Add the reviewer's check: LP + PSD moment matrix is `optimal_inaccurate`-feasible for k = 2 and for the exact problem (Clarabel). Label that check numerical.
  - Remove the word "Positivstellensatz", or qualify it.
- **R3.** Cite W5-sdp (R2/R2+ Lasserre already feasible for the unrestricted problem at q = 7..19), W26-arith-momentLP and W33-sdp-prime-axioms. Reduce the SA-feasibility novelty to "U2-restricted variant of W5-sdp".
- **R4.** In §0 item 5, move "weaker by a factor of ~5 at q = 11" to *heuristic*. Note that the comparison with W48 Lemma E mixes tier 2 with tier 3.
- **R5.** Remove "needs a 180 MB proof", "even its easiest cube" and "most constrained cube". Replace them with: "RoundingSat's proof is 182 MB (an upper bound). An independent CP-SAT model refutes the same cube in about 9 s (reviewer, uncertified). Cube 0 is the only cube closed, not shown to be the easiest." Keep the point that the certificate is global over the 57 points.
- **R6.** Add the reviewer's independent confirmations: the cube-0 INFEASIBLE result above, and the reproduced OPB hash with validity tests of the redundant and cube rows.
- **R7.** Hygiene:
  - Record that the OPB and .pbp live outside the repository and that the solver binaries are no longer available. State the exact regeneration command (`cubes.py 7 k2 2 420 only=0 proof`) and the RoundingSat version and commit used.
  - Update the "not yet reviewed" header.
- **R8.** In the TRIED_LOG draft, state that this executes W48's untried variants "tier 2 at k = 2, 3 with a stronger encoding" and "SA on centre-line pairs". Add the CP-SAT observation as a next step: CP-SAT closes cube 0 in about 9 s against RoundingSat's 67 s, so CP-SAT with per-cube DRAT/LRAT or VeriPB logging is a cheap first pass. The reviewer's 120 s CP-SAT runs on cubes 1–5 were UNKNOWN.

## GO / NO-GO

- **GO** to record, after R1–R8, as a partial negative result: Lemma M, one certified cube, the degree-2 LP feasibility, and the bad-multiset counts.
- **NO-GO** as a route.
  - R(7,{O,A},2) and R(7,triangle,2) remain open. 15 of 16 cubes are open, and the reviewer's CP-SAT also stalls on cubes 1–5.
  - Every relaxation is automatically SAT at q = 4, 5 and 9.
  - The per-point tier-2 slack grows with q: 5–8, then 29–45, then 53–82 bad multisets at q = 7, 11, 13.
  - Nothing in the relaxation uses arithmetic of q.

SURVIVES AS ROUTE TO PROOF: no — both k = 2 and triangle cells at q = 7 are still open (1/16 cubes closed, confirmed independently), the degree-2 product LP (and numerically even with a PSD moment matrix) is feasible for the exact q = 7 problem, the per-point tier-2 slack grows with q (5–8 → 29–45 → 53–82), q = 11 runs are UNKNOWN, and the relaxation cannot separate primes from q = 9; the lemma/claims mostly stand but need the wording fixes R1–R8.
