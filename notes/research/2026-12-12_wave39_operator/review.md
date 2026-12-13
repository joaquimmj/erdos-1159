# Adversarial review — W39-operator (operator assignments / synchronous-game NPA)

Reviewer run: 2026-12-13, nice 19, one core, about 3 CPU-minutes. Independent scripts are in the reviewer
scratchpad and are not committed. They are described in §2 so they can be re-created.

**Verdict: GO as a NO-direction barrier/data entry, after the REQUIRED edits in §3. It is NOT a route to proof.**
No mathematical claim was refuted. The defects are in proof exposition and novelty wording: the R2 implication skips a
step, the type count is wrong for small q, there is a matrix-formula typo, and the pencil witness is the W5-sdp
pseudo-(1,4) witness without saying so.

## 1. Per-claim verdicts

| # | Claim | Verdict | Notes |
|---|---|---|---|
| 1 | Prop 1: Pol(R_{n,C}) = projections for n ≥ 3, 1 ≤ C ≤ n−2, so R pp-defines every Boolean relation | **CONFIRMED** | Post-lattice case check re-derived. Brute force over all 256 ternary operations finds only the 3 projections for (n,C) = (3,1), (4,1), (4,2), (5,3), (6,4), (6,1). |
| 2 | Language has AKS gap instances (arXiv:1704.01736) | **CONFIRMED (as cited)** | The arXiv abstract confirms a complete gap characterisation and gap-preserving pp-gadgets, with no extra power from operator quantifiers. The memo correctly says it read only the abstract and main statement. Consequence: affine relations are pp-definable, and Mermin–Peres gives a gap. |
| 3 | Thm 2.1: in a linear space every AKS operator assignment commutes, and a classical solution exists | **CONFIRMED** | Trivial and correct: any two points share a scope; a character of C(X) gives the solution. |
| 4 | Thm 2.2: game algebra ≅ C(Sol); loc = q = qa = qc = C\* = alg | **CONFIRMED** | E_{L,a} = Π p_P Π(1−p_P) re-derived. Forbidden patterns vanish automatically. Commutative and spanned by idempotents gives ≅ C^{Sol}, without needing the Nullstellensatz. |
| 5 | Thm 2.3: nc NS/PS = commutative; point NPA = Lasserre level by level | **CONFIRMED** | Follows from 4. |
| 6 | "Meta-barrier is vacuous" | **CONFIRMED** | Commutativity is a degree-2 consequence of the scopes. |
| 7 | Game NPA-1 = pairwise line-local SDP | **CONFIRMED** | The (w, J₀, J₁) parametrisation in game_npa1.py is complete for type-constant matrices. |
| 8 | Game NPA-1 implies W5-sdp R2 | **CORRECT BUT PROOF INCOMPLETE** | "The R2 moment matrix is the Gram matrix of the x_T" needs ⟨x_T, x_U⟩ to depend only on T ∪ U (Hankel structure). For a general feasible point, ⟨x_{PQ}, x_{RS}⟩ and ⟨x_{PR}, x_{QS}⟩ come from different two-line laws, and nothing at level 1 forces them equal. Fix: first symmetrise with E_W (allowed by Prop 3), then check Hankel consistency by type. I checked the cases: quadrangle, 3 + 1 collinear, triangle (x_P x_{QR} vs x_{PQ} x_{PR}), and 4 collinear. Each is a single type, so the claim holds. Also note that x_P is line-independent, because the two-line law forces the vectors to coincide. Strictness is confirmed: W5 certified R2 at s± for q = 7, while game NPA-1 excludes s± at q = 7. |
| 9 | Prop 3: exact reduction via the trace-preserving conditional expectation onto a coherent algebra W | **CONFIRMED, with corrections** | E_W is completely positive by Tomiyama, so it needs no Schurian hypothesis. It preserves zeros and marginals; in the averaging argument, class the constraints by (\|a\|, [O ∈ a]), not by (L,a) alone. **Independent check at q = 5, C = 4:** I built my own PG(2,5) with 1736 events and the full type matrix. Two random-combination products A·B were constant on every type (spread ≤ 4e−12). They matched the lead's structure constants p_{ij}^k to 1e−12. The full-space spectrum of a random symmetric type-constant M equalled the reduced spectrum, with extreme eigenvalues equal to 1e−12. This fills a gap: the lead's faithfulness test ran only at C = 2, 3. **Errors:** (i) "110 types for q ≥ 4" is false. The counts are 100 types at q = 4, 106 at q = 5, and 110 only for q ≥ 7, because 's' types need ka + kc − ki ≤ q + 1. (ii) "𝐌 ⪰ 0 ⇔ D^{−1/2}ℒD^{−1/2} ⪰ 0" is wrong as written, since that matrix is not symmetric. The code correctly uses D^{1/2}ℒD^{−1/2} (a similarity) or ℒD^{−1} (congruent to Dℒ, the Gram form of left multiplication). |
| 10 | Polynomiality of the 8,304 structure constants | **PLAUSIBLE / CONFIRMED in substance** | The combinatorial formula is evidently polynomial for q ≥ 2C. The fit uses q = 7 < 2C and still reproduces exactly. Not re-run. |
| 11 | Numerical table: C = 3 infeasible at q = 5, 9, 27; C = 4 windows | **REPRODUCED (q = 5/C = 3, q = 7/C = 4, q = 13 exact)** | The unblocked game_npa1.py at q = 7 gives [10.0587, 22.8001], matching the blocked run, so the block decomposition is not an artefact. q = 5/C = 3 gives t_min = 6.73e−3. C = 3 refutation adds nothing, since the moment window is already empty for q ≥ 5. "Strictly tighter at q = 7, 8" is numerical only (Clarabel, statuses partly optimal_inaccurate, no dual certificate). Label it DATA/heuristic, not solid. |
| 12 | Exact certificate at q = 13, \|S\| = 57/2 | **CONFIRMED** | Re-ran pencil_witness.py 13 4: exactly symmetric, PSD by exact pivoted LDLᵀ (the routine is correct: a max-diagonal pivot and a zero-block test), entries ≥ 0, marginals exact. I re-derived the marginal identity Σ_kc C(q,ka−1)C(q,kc−1)m = w_ka·ka/(q+1). Averaging two feasible conjugates is valid by convexity. **Novelty problem:** this is the W5-sdp pseudo-(1,4) witness at s± = (4q+5 ± √(24q+9))/2, which W5 already certified exactly in Q(√(24q+9)) at q = 7, 11, 13, 17, 19. It is lifted here to two-line laws, with Galois averaging. The memo must cite W5-sdp. |
| 13 | Witness entrywise ≥ 0 iff q ≥ 9 | **CONFIRMED, statement incomplete** | t₀(s₋) ≥ 1 ⇔ q ≥ 9 is correct. The memo omits the second failure: at s₊ one needs t₁(s₊) ≤ q, which is equivalent to √(24q+9) ≤ 2q−3, the same condition q ≥ 9. out/pencil_scan.jsonl shows it: at q = 7 the s₊ witness has min entry −1.7e−3. This explains why both window ends move at q = 7, 8. |
| 14 | Thm 4 (Tarski barrier for game NPA-1, all C ≥ 4) | **CONFIRMED; it is a corollary of W19 Thm 1** | The logic holds: Prop 3 gives a fixed-size LMI with coefficients polynomial in q, and genuine cap-4 sets exist at 3^r (Bruen–Fisher Thm 12, PRIOR_ART.md). It is W19-charfilter-barrier Thm 1 applied to the Prop 3 system, extended from ≤ 6-point types to two-line types. It is not a new barrier; BARRIERS_INDEX row 15 should be amended, not duplicated. For C ≥ 5 the general-C type algebra is only asserted, not computed. That is acceptable, since the argument is generic. |
| 15 | §5 Level 2: Menelaus enters, type partition no longer coherent, ~6·10¹² orbitals | **HEURISTIC (correctly labelled)** | The arithmetic is right: \|PGL(3,13)\| = 810,546,336, 269,010 events, 7.24e10 words, about 6.4e12 orbitals. The "Short answer" says "about 10¹²" while §5 says 6·10¹²; make them consistent. The "Menelaus = field arithmetic" framing is heuristic. Small configurations still have q-polynomial counts (W19 Prop 2, ≤ 6 points), so level 2 escapes Tarski only through types with ≥ 7 points. |
| 16 | ROUTE TO PROOF: no | **AGREE** | |

## 2. Independent computations (reviewer)

- `pol.py`: brute force over all 256 ternary Boolean operations as polymorphisms of R_{n,C} for six (n,C). Only the
  projections survive.
- `indep.py 5 4`: an independently written PG(2,5) (homogeneous coordinates mod 5) with the full 1736 × 1736
  event-pair type matrix.
  - Coherence check: random α, β; (Σα_iA_i)(Σβ_jA_j) is constant on each of the 106 types, with max spread 4.1e−12.
  - It matches the lead's p_{ij}^k with max error 9.7e−13.
  - Faithfulness: the full eigvalsh of a random symmetric type-constant M has min −396.17450 and max 512.30176. The
    reduced D^{1/2}ℒD^{−1/2} has the same extremes, and the eigenvalue sets agree to 5e−9.
- Re-runs of the lead's code: pencil_witness.py 13 4 (exact PSD, 57/2); game_npa1.py 7 4, unblocked
  ([10.0587, 22.8001]); game_npa1.py 5 3 (t_min = 6.73e−3).
- Literature: the arXiv:1704.01736 abstract was checked. No literature search found prior work on game-NPA for
  projective-plane blocking-type CSPs. Novelty of Thm 2 is folklore-level, as the memo says.
- Repeat check:
  - TRIED_LOG and BARRIERS_INDEX have no earlier operator, NPA or nonlocal-game entry.
  - Thm 4 overlaps W19-charfilter-barrier.
  - The witness overlaps W5-sdp.
  - The "C = 3 refuted for q ≥ 5" result is the BARRIERS_INDEX row 29 moment fact.

## 3. REQUIRED edits

1. **§3 "Contains W5-sdp R2":** insert the symmetrisation step. Apply E_W first, then show that the type-constant
   Gram matrix of {x_T : |T| ≤ 2} is Hankel by listing the configuration types: quadrangle, 3 + 1 collinear,
   triangle, and collinear. Also state that x_P is independent of the line chosen. Without this the
   "Gram = moment matrix" sentence is unjustified.
2. **Prop 3:** replace "For C = 4 and q ≥ 4 there are 110 types" with "110 types for q ≥ 7 (100 at q = 4, 106 at
   q = 5)".
3. **Prop 3:** replace "D^{−1/2}·ℒ(m)·D^{−1/2} ⪰ 0" with "D^{1/2}ℒ(m)D^{−1/2} (symmetric, similar to ℒ) ⪰ 0,
   equivalently ℒ(m)D^{−1} ⪰ 0, with D = diag(|A_t|)". Fix the marginal-preservation sentence: the counts depend on
   (|a|, [O ∈ a]) for the pair (L, M), not on (L, a) alone.
4. **Faithfulness checks:** add the reviewer's C = 4 check at q = 5. The lead's own checks were C = 2, 3 only.
5. **Novelty / attribution:**
   - State that the hypergeometric-pencil witness is the W5-sdp pseudo-(1,4) witness at the same s±, which W5 already
     certified exactly at q = 13 for R2. What is new is its lift to two-line laws and the Galois-average rational
     certificate.
   - Delete "nor the pencil certificate was found in the repo".
   - Thm 4: say "corollary of W19-charfilter-barrier Thm 1 applied to the Prop 3 system".
6. **Witness nonnegativity:** add the s₊ condition t₁(s₊) ≤ q ⇔ q ≥ 9 (pencil_scan q = 7: min entry −1.7e−3 at
   s₊).
7. **Labels:** change "strictly tighter at q = 7, 8" to DATA/heuristic everywhere it is implied to be solid. It is
   solver output with optimal_inaccurate statuses and no dual certificate.
8. **Consistency:** in the Short answer, change "about 10¹² orbitals" to "about 6·10¹²".
9. **Hygiene:**
   - out/exact_certificates.txt contains a sympy traceback from a failed q = 19 run (radsimp produced a non-rational)
     before the successful rerun. Either remove the stale block or note it.
   - out/npa1_runs.jsonl was produced by an earlier unscaled version of game_npa1.py. The current script gives
     lam_max ≈ 16 at q = 7. Say so, or regenerate.
10. **TRIED_LOG draft:**
    - Mark Thm 4 as "SOLID (corollary of W19)".
    - Mark the witness as "W5-sdp witness lifted".
    - Amend BARRIERS_INDEX row 15 (W19) with "extends to synchronous-game NPA level 1 (two-line types)" instead of
      adding a separate barrier row. A separate row is acceptable only for the commutativity collapse (Thm 2).

## 4. GO / NO-GO

**GO** for filing as a NO-direction barrier/data entry once edits 1–10 are made. **NO-GO** as a proof route.

SURVIVES AS ROUTE TO PROOF: no — commutativity is automatic in any linear space, so operator/game certificates are commutative SoS/NS; the only new relaxation (game NPA level 1) is exactly feasible at q = 13 (|S| = 57/2, a lift of the W5-sdp witness) and Tarski-blind by W19 Thm 1.
