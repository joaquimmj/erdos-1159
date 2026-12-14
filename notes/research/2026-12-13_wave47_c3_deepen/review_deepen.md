# Adversarial review of deepen.md (lead W47-C3-deepen)

Date 2026-12-13. Reviewer files:
- `scripts/review_deepen_chk.c`: an independent C program. It builds GF(9) = F_3[x]/(x² − x − 1) and PG(2,9) itself, does
  its own F_3 elimination and its own information sets, and uses a random frame (not the standard one). It shares no
  code with deepen_*.
- `scripts/review_deepen_lem.py`, `review_deepen_t9.py`, `review_deepen_t27.py`: own GF(3^h), PG(2,q) and F_3 rank code.
- Logs are in `data/review_deepen_runs.txt`. About 20 CPU-minutes, nice 19.

**Verdict: SURVIVES.** Every mathematical claim checks out, and the two decisive computations were reproduced
independently. I found no counterexample. There are three nits (N1–N3), none of which affects the theorem.

## Per-claim verdicts

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | Lemma A(a): 𝟙 ∈ C* via Σ_{X∈ℓ0} X*, so v ∈ C*. Only 3 ∣ q is needed. | **CONFIRMED (proof re-derived)** | The ℓ0 coordinate is q + 1 ≡ 1. Numerically, v ∈ C* for all 13 q = 9 witnesses and for 4 random sets at q = 27. |
| 2 | Lemma A(b): the pencil sum is 1 − s, and v ∈ hull ⟺ s ≡ 1 (mod 3). | **CONFIRMED** | Re-derived: (q+1) − s − q[X∈S]. Numerically the pencil sums were constant and equal to (1 − s) mod 3 at q = 9 (witnesses) and at q = 27 (random S). |
| 3 | Lemma A(c): F(s) = (−s(s−1) + 4s(q+1) − 4N)/2. | **CONFIRMED** | Re-derived from Σ(x−1)(4−x)/2. wt(v) = F(s) exactly for all 13 witnesses. F on 13..28 matches the table. |
| 4 | Lemma A(d): the incidence matrix is symmetric, so C* is literally C. | **CONFIRMED** | Symmetric in my coordinates at q = 9 and at q = 27. The polarity sends pencils to lines. |
| 5 | Lemma A′: v = P1* − P2* forces s ∈ {19, 22}. | **CONFIRMED** | Re-derived: the loads are 3 on P1's lines, 2 on P2's lines, and {1, 4} on m. The pencil sums give 9 = 9(ε1 − ε2), so s = 18 + x_m. |
| 6 | Lemma B: |T| ≥ q + 3 implies T contains a frame. | **CONFIRMED** | Case check redone: {d, e, b, c} has no collinear triple. If the extra points lie on one side only, then |T| ≤ q + 2. |
| 7 | rank C = 37, hull [91, 36]; [757, 217] at q = 27. | **CONFIRMED** | Own ranks: 37 at q = 9 and 217 at q = 27 (= 6³ + 1). |
| 8 | C has A_10 = 182, all of them lines, and nothing of weight 11–17. | **CONFIRMED (independent exhaustive)** | `chk U 17`: two disjoint information sets, ≤ 8 nonzeros each. This covers every word of weight ≤ 17, since 9 + 9 > 17. Result: only the 91 lines (up to scalar), 2 × 1.14e10 nodes. |
| 9 | Every weight-18 word of C (and so of the hull) is ±(ℓ1 − ℓ2), A_18 = 8190, one PΓL orbit, stabiliser 10368. | **CONFIRMED** | `chk F 22`: with a random frame, exactly 3 words up to scalar, all ℓ1 − ℓ2. Frame normalisation plus PGL invariance then gives all weight-18 words. 91·90 = 8190, and 84,913,920 / 8190 = 10368. |
| 10 | C has no words of weight 20, 21 or 22; the weight-19 words are ℓ1 + ℓ2. | **CONFIRMED (independent exhaustive)** | `chk F 22`: 1.40e10 + 1.40e10 nodes plus 3^20 subcode words (rank on R = 17). Only 3 words of type ℓ1 − ℓ2 (weight 18) and 3 of type ℓ1 + ℓ2 (weight 19). The node counts coincide with deepen's, as expected for the same combinatorics. The coverage logic (KMAX = 10, WMAX = 22) was checked by hand. |
| 11 | Audit of deepen_bz2.c / prep. | **NO BUG FOUND** | The DFS depth allows exactly KMAX − 2 = 8 extra nonzeros. The fixed frame positions are excluded from the DFS. I1 ∌ F1, F2 and I2 ∌ F0, F3 by construction. Phase 3 enumerates the whole kernel. The "hits" are with repetition (6 hits for 3 words), which is harmless. |
| 12 | Exclusion of s = 16, 25 (weight-18 ⇒ ±(P1* − P2*) ⇒ contradiction with A′) and of s = 17, 24 (no weight 22). | **CONFIRMED given 8–10** | The logic is complete. Both signs are covered. Membership in the hull is not even needed, because all weight-18 words of C are differences. |
| 13 | Corollary: the spectrum is {13, 18, …, 23, 28}. | **CONFIRMED** | 7 and 13 are below the gap or inside it (#8). Existence checked with my own field code: Baer (13, loads {1, 4}), Hermitian x⁴ + y⁴ + z⁴ = 0 (28, loads {1, 4}), and the wave-42 witnesses tAAB 18, tAAA / cBBB1 19, cABB 20, cAAB 21, tBBB / cAAA / cBBB4 / tBBB_cyc 22, tABB 23. All have loads in {1..4}, no 0-lines. Consistency check: F = 25, 27, 28 are exactly the weights of 3-line combinations (triangle 24 + #{equal coefficient pairs} ∈ {25, 27}; concurrent 27 or 28). |
| 14 | Literature: LSV arXiv:1201.3290 Thm 4 (gap [p²+2, 2p²−1] for q = p²), Thm 5 (hull minimum weight 2q), Lemma 4 (hull = ⟨H1 − H2⟩), Remark 2 (classification only for q prime). | **CONFIRMED (read in the PDF)** | All quoted accurately. |
| 15 | Novelty: the q = 9 weights 20–22 and the spectrum are not in the literature read. | **PLAUSIBLE** | Szőnyi–Weiner, JCTA 157 (2018), arXiv:1901.09649: Thm 4.2 needs q > 17 and Thm 4.3 needs q > 27, so neither covers q = 9 (that theorem would give the same answer: < 28 ⇒ ≤ 3 lines). Result 4.5(3) (Fack et al. 2008) excludes only some weights in [q+2, 2q−1] for h > 1. The weight distribution of a [91, 37] ternary code may still be tabulated somewhere. |
| 16 | Errata E1–E7 to memo.md. | **ACCEPTED** | These are wording-level corrections consistent with review.md. They were not re-derived beyond E4's symmetry claim (Var is symmetric under s ↔ N − s, correct). |
| 17 | ROUTE TO PROOF: no. | **AGREE** | The mechanism needs the loads to collapse mod p (4 ≡ 1 mod 3) and the code to have a small-weight structure. At primes p ≥ C the load vector has weight Θ(p²) (Prop 3.1, BARRIERS rows 35 and 121). The method is a finite-window closer only. Nothing is claimed or obtained at q = 27. |

## Nits

- **N1 (internal inconsistency).** §4 "What the argument uses" says "only χ1 … χ2 …". But Lemma A(c) and Lemma A′ decode
  residues (v = 0 ⟺ x ∈ {1, 4}; v = 1 ⇒ x = 3; v = 2 ⇒ x = 2). That is exactly χ4 as defined in the document's own
  erratum E1. The list should read χ1, χ2 and χ4.
- **N2.** Summary item 4 says "C has no words of weight 11–17" as if Method 3 had shown it. Method 3 starts at weight 12;
  the range 11–17 comes from Method 2. (The full-text wording "Together with Method 2" is correct.)
- **N3.** The Method 2 text says "every word is counted exactly once". The logged phase counts do not let a reader check
  that, and the claim is unnecessary: the counts are derived from the deduplicated classification. Suggest rewording to
  "covered at least once".

## Bottom line

Theorem 9 stands, modulo two independently reproduced exhaustive enumerations. The status is COMPUTED, with no formal
certificate, and the labels in deepen.md are accurate. PG(2,9) has no (1..4)-set of size 16, 17, 24 or 25. Its
(1..4)-spectrum is {13, 18, 19, 20, 21, 22, 23, 28}.

SURVIVES AS ROUTE TO PROOF: no — the q = 9 result is correct and independently reproduced, but it closes only a finite characteristic-3 window via 4 ≡ 1 (mod 3) and small-weight structure of the ternary code; at prime orders the load codeword has weight Θ(p²), so nothing transfers.
