# Adversarial review — W43-cp-certified-mining

Reviewer run: 2026-12-13, one core, nice 19, about 6 CPU-minutes. Reviewer scripts are in the session scratchpad (`rev/chk_base.py`, `rev/core.py`, `rev/rank_ind.py`) and were written independently of `scripts/`. I reused only the lead's RoundingSat and VeriPB binaries and `run_one.sh` to regenerate the proofs. No repo files were edited except this one, and nothing was committed.

## Overall verdict

**GO, as a solid data/negative memo, once the required edits R1–R3 are applied. NO as a route to proof.**

- The certificates are real and reproducible, and the core-mining counts are correct.
- Lemma 1, Lemma 2 and Theorem 3 survive re-derivation.
- Three statements are wrong or overreach as written:
  - The "contains the second-moment interval" claim is false.
  - The rank bounds are stated without the needed P_I = ∅ hypothesis.
  - The argument that the moment rows are unused is a non sequitur, although the conclusion itself is true.

## Per-claim verdicts

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | Empty W39 logs came from the OPB header (missing `#equal= intsize=`) | **Plausible, not re-tested** | With the full header, logging works (below). I did not rerun RoundingSat on the old header. |
| 2a | VERIFIED UNSATISFIABLE, C = 3: q = 5 sb0, q = 7/8/9 sb4 | **CONFIRMED** | Regenerated with `run_one.sh`. Conflicts match exactly: 25,062 / 5,366 / 44,724 / 447,861. VeriPB returns `s VERIFIED UNSATISFIABLE` on all four. The SHA-256 of all four wrapped proofs equals `out/proof_sha256.txt`. The stored `out/cert_q5` frame proof re-verifies and its hash matches. |
| 2b | Base formula = PG(2,q) line rows plus frame units | **CONFIRMED** | Independent parser `chk_base.py`: 2 rows per line with rhs 1 and −3; every pair of lines meets in exactly 1 point; every point lies on q+1 lines; the 4 units (x1, x2, x(q+2), x(q+3)) have no 3 collinear. The planes are built over GF(q) by homogeneous coordinates, so they are Desarguesian and PGL(3,q)-frame-transitivity applies. |
| 2c | Pipeline produces no false UNSAT | **CONFIRMED (control)** | q = 4, C = 3 (feasible) returns SATISFIABLE in 5 conflicts. |
| 2d | Lemma 1 (triangle; frame when \|S\| > 3C−3; \|S\| ≥ q+2) | **CONFIRMED** | Re-derived. Hygiene: the `mkinst.py` docstring says "\|S\| > 3C". That is stronger than needed and still true here. "C = 4 and q ≥ 9" could read q ≥ 8. |
| 2e | q = 11 UNKNOWN after 2,766,430 conflicts; growth 8–33× | **CONFIRMED (log)** | Numerical, single runs, as labelled. |
| 3a | Divisor histogram, ÷3 shares 0.20/0.19/0.17, ÷q and ÷(q+1) counts | **CONFIRMED (counts)** | JSON: 215/1053, 1202/6334, 8506/49736. Divisor 7 and 8 counts at q = 7 are 12/12; divisors 8 and 9 at q = 8 are 102/64; divisors 9 and 10 at q = 9 are 649/490. |
| 3b | "÷3 share does not depend on q mod 3" | **HEURISTIC, weak** | There is one proof per residue class, so q mod 3 is fully confounded with proof size. This is not a test of periodicity. See R4. |
| 3c | Moment rows and stars never in a core | **CONFIRMED, but the memo's argument is invalid** | The memo argues from "no core constraint contains all N points", which does not imply the claim. Ancestry is the right test, and cancellations could shrink support. Independent DAG (`core.py`, hints plus pol references; no non-trivial hintless rup): 0 preamble IDs in the core at q = 5 sb0/sb4, 7, 8, 9 sb4. Stronger test: I replaced every preamble row by the trivial `p 1`. VeriPB still returns VERIFIED UNSATISFIABLE at q = 5 sb0, q = 7 sb4 and q = 8 sb4. See R3. |
| 3d | LP-implication about 40–50% not implied; depths 81–4,603 | **Numerical, as labelled** | Not rerun. The logic holds: an underived nonnegative combination is LP-implied, so non-implied constraints required division or saturation. |
| 4a | Lemma 2 (protection step) | **CONFIRMED** | Re-derived case by case, including θ ≤ (r−1)/r, the case where j ∈ T is raised, and the choice of T′ in (iii). An independent implementation found 0 failures in 20,000 random (point, c) pairs. The closure criterion is applied correctly. The chain S_K ⊆ P ⇒ S_0 ⊆ P^(K) is correct. |
| 4b | Theorem 3 | **CONFIRMED** | Max and min line sums re-derived. Independent recomputation of the best-K table (C = 3..8, 13 values of q) matches `out/exact_rank.txt` entry for entry. |
| 4c | "CG rank ≥ 2 for C = 3 at every q" | **OVERCLAIM** | This needs P_I = ∅, which holds for C = 3 only when q ≥ 5 (second moment: discriminant −3q²+12q+4 < 0 iff q ≥ 5). At q = 4 a (1..3)-set exists (the SAT control above). Also r = ⌈q/(C−1)⌉ can be 1 for large C, so it should be max(2, ·). See R2. |
| 4d | "CG rank ≥ ⌈C/2⌉ for large q"; table "rank ≥ K+1" | **OVERCLAIM** | Theorem 3 proves P^(K) ≠ ∅. That is a rank lower bound only when P_I = ∅, which is unknown for every C ≥ 4 and large q (it is the problem itself). It is false as a rank statement wherever c(plane) ≤ C, e.g. C = 4 at q = 9 (c = 4 is known for all order-9 planes, TRIED_LOG) and q = 11 (W39 reports feasible). Most table entries with C ≥ 4 are therefore vacuous. See R2. |
| 4e | "C = 4 survivors k ≈ 2q..3q contain the second-moment interval 2q+5/2 ± √(6q+9/4)" | **REFUTED** | Survivors are k ∈ [N/⌊(q+2)/2⌋, N/⌈q/3⌉] ≈ [2q−2+6/(q+2), 3q+3]. The lower end of the moment interval, 2q+5/2−√(6q+9/4), is below 2q−2 for every q ≥ 4. Containment fails at every q tested (5, 7, 9, 11, 13, 17, 27, 49, 101, 1009). The survivors cover only 36–65% of the interval: q = 13 gives [26.1, 36.6] against [19.5, 37.5]; q = 101 gives [202.0, 303.0] against [179.8, 229.2]. What does hold: the centre 2q+5/2 and the upper part are covered, and by W39 Lemma U (convexity plus invariance) the whole uniform segment between the survivors is in P^(1). See R1. |
| 4f | Exact checks on PG(2,q), q = 5, 7, 9, 13, 27 | **CONFIRMED (code tests)** | `exact_rank.txt` agrees. The memo already says the proofs do not depend on them. |
| 5 | ROUTE TO PROOF: no | **AGREE** | |

## Repeat and novelty check

- TRIED_LOG W39-cuttingplanes lists exactly two untried variants: a certified refutation with mining, and an exact rank-1 separation at q = 5, 7. This lead executes both, so it is **not a repeat**.
- No barrier in BARRIERS_INDEX is rediscovered under a new name. The negative conclusion is consistent with W39 Prop. D′ and does not add a new barrier.
- Literature: the protection technique goes back to Chvátal–Cook–Hartmann (1989) and was refined by Eisenbrand–Schulz (2003) and Pokutta–Stauffer (optimization-online 2010/09/2748; "Lower bounds for Chvátal-Gomory style operators", 2011/09/3151). The memo's wording ("standard technique; application not found") is acceptable, but it should cite ES03 and PS.
- The rank ≤ n bound when P_I = ∅ (Bockmayr–Eisenbrand–Hartmann–Schulz) is cited correctly.

## REQUIRED edits

- **R1 (refuted claim).** Applies to §0 item 4, §4 Cor. (b) and the TRIED_LOG draft. Replace "contains the second-moment interval" with: "contains the centre 2q+5/2 and the upper part of the second-moment interval (36–65% of its length for q = 5..1009); its lower end 2q+5/2−√(6q+9/4) < 2q−2 is not covered by Theorem 3". Also qualify "rank-1 cuts remove nothing at the window centre" as "at the uniform points of the centre". The supporting argument is Lemma U convexity.
- **R2 (missing hypothesis).**
  - §0 item 4, Cor. (a), (c), the exact-rank table caption, §5 and the TRIED_LOG draft: state that Theorem 3 proves P^(K) ≠ ∅, and that this gives CG rank ≥ K+1 only when P has no integer point.
  - For C = 3 that hypothesis holds exactly when q ≥ 5. Write "for every q ≥ 5", not "every q".
  - For C ≥ 4 the rank statements are conditional on infeasibility, which is open, and they are vacuous where (1..C)-sets exist (e.g. C = 4, q = 9, 11). Reword "CG rank ≥ ⌈C/2⌉ for large q" as "P^(⌊(C−1)/2⌋) ≠ ∅ for large q; hence rank ≥ ⌈C/2⌉ if P_I = ∅".
  - Use r = max(2, ⌈q/(C−1)⌉) in Cor. (a).
- **R3 (invalid inference, true conclusion).** In §3 finding 2 and the summary, replace "No core constraint contains all N points … therefore never in a core" with the direct ancestry check (`preamble_rows_in_core = []` in mine_*.json). Add the reviewer confirmation: proofs with all preamble rows replaced by `p 1` still verify at q = 5 sb0, 7 sb4, 8 sb4. Keep the support statistics as a separate observation.
- **R4 (label).** In §3 finding 1 and the TRIED_LOG draft, state that the q mod 3 comparison has one proof per residue class and is confounded with proof size, so it is heuristic and weak. Do not say the share "does not depend on q mod 3". Say "no evidence of dependence (3 data points, confounded)".
- **R5 (hygiene, minor).**
  - `mkinst.py` docstring: change "|S| > 3C" to "|S| > 3C−3".
  - §1.3: change "q ≥ 9" to "q ≥ 8".
  - Note the VeriPB warning at q = 9 ("unchecked deletion"). It is harmless for an UNSAT conclusion.
  - The summary's "rhs ≤ 447 before division" should point to the JSON field `div_rhs_before_max` (55 / 229 / 414 for the sb4 proofs at q = 7, 8, 9).
  - Add ES03 and Pokutta–Stauffer to the novelty sentence.

## GO / NO-GO

**GO** for merging the memo and TRIED_LOG entry once R1–R4 are applied. The solid content is the certified C = 3 refutations at q = 5, 7, 8, 9 (the q = 5 sb0 one unconditional), the confirmed absence of moment rows from the cores, and Theorem 3 as a P^(K) ≠ ∅ statement. **NO-GO** as a proof route.

SURVIVES AS ROUTE TO PROOF: no — the certified refutations are C = 3 local case analyses that never use the global counting rows (re-verified with those rows removed), their divisions by 3 are generic normalisations, and Theorem 3 only shows P^(K) ≠ ∅ independently of q. That is a rank bound only under the open infeasibility hypothesis, and it does not cover the whole C = 4 moment interval, so nothing here produces or points to the mod-3 arithmetic needed at C = 4.
