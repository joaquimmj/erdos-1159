# Adversarial review: W35-proofcomplexity

Reviewer, 2026-12-12. Compute: about 3 CPU-minutes at nice 19, 1 core. Independent code: `review_scripts/ns_indep.py`. It builds a cyclic (Singer) model from a perfect difference set, which is a different construction from the memo's plane.py/PGL canonical forms. Symmetric dual feasibility is decided by random row compression plus Gaussian elimination mod r.

## Independent recomputation

| instance | memo | reviewer (Singer, independent code) |
|---|---|---|
| C=2, q=3, Q (mod 1000003) | 6 | **6** |
| C=2, q=4, Q | 7 | **7** |
| C=2, q=5, Q | 6 | **6** |
| C=2, q=5, F_3 | 4 | **4** |
| C=2, q=5, F_5 | 5 | **5** |
| C=2, q=5, F_2 | 6 | **6** |
| C=2, q=3, F_2 / F_3 (new data points) | — | 4 / 5 (T3 bound 2C = 4 respected at F_3) |

The memo's T1 checks (`sos_c3.py`) and `frob_c2.py` re-ran and reproduce. The q = 7, C = 3, D = 10 log (306 s) was not recomputed; it is internally consistent (rank 854 < 1696).

## Per-claim verdicts

**T1: CONFIRMED (correct, known content).** Re-derived by hand:
- t² − t = (s−1)(s−2)²(s−3).
- Σt_L = −[k(k−1) − 3(q+1)k + 3N].
- δ_q = 3N − (3q+4)²/4 = (3q²−12q−4)/4.
- g(s_L) = −6·B_L exactly after multilinearisation, so the certificate has degree 4.
- The C = 2 identity also checks: B_L = (s−1)(s−2)/2 exactly, and 2N − (2q+3)²/4 = (4q²−4q−1)/4.

This is the repo's existing variance argument: README "No plane of order q ≥ 5 has cap 3 (ENCODING.md §2)", W12-radon P4, and BARRIERS row "two moment identities give c ≥ 4". REQUIRED: cite these. Also write "SoS degree ≤ 4", since the minimal SoS degree was not determined.

**T2: CONFIRMED on the recomputed entries.** The comparison "positivity is essential" is labelled correctly only for NS. REQUIRED: §2.1 says "A NO proof needs an inequality step; congruence or algebraic-identity steps alone at bounded degree are too weak". That is an extrapolation: polynomial calculus (PC) was not measured, PC can be far below NS, and the C = 3 growth rests on 2 points. Relabel it **heuristic** and restrict it to NS.

**T3: CONFIRMED.** Every case of the dual proof was re-derived:
- U = ∅ uses C(q+1, j) ≡ 0 for 2 ≤ j ≤ C. By Lucas for q = 3^h, and by C(p,j) + C(p,j−1) for q = p.
- u ∉ L gives −q ≡ 0.
- The pairing J ↔ J △ {u₀} works.
- The unpaired terms have size C+1.
- A-axiom rows vanish since |W| > C.

The data are consistent: F_5 gives 5 ≥ 4 at q = 5, and F_3 gives 5 ≥ 4 at q = 3 (reviewer). The bound is weak (8 for C = 4, against 2C ≤ trivial scale), but it is correct.

**T4: CONFIRMED.** k^r ≡ k holds in the multilinear ring over F_r because j!S(r,j) ≡ 0 for 2 ≤ j ≤ r. The discriminant 2 − (2q−1)² checks, and the q = 5/F_3 prediction of 4 is confirmed independently. Minor: the r = 7 and r = 13 classes printed by frob_c2.py are not in the memo's T4 text.

**T5(a), (b): CONFIRMED** as stated, in the ≤ 6-point type range. (b) needs the coefficients to be p-integral, which is implicit; add one sentence.

**T5(c): WRONG AS STATED. The open-class lists are incorrect.** Per the README, c(PG(2,q)) = 3 for q = 2, 3, 4 and c(PG(2,8)) = 4, so C = 4 is satisfiable at q = 2, 4, 8. The memo's own transfer statement ("valid at every plane order q′ ≡ a") therefore closes more classes:
- **r = 11:** classes 2 (q = 2) and 8 (q = 8) are closed. The open classes are **{6, 10}**, not {2, 6, 8, 10}. In particular **p = 13 ≡ 2 (mod 11) is NOT in an open class**, so the headline "first test: r = 11, p = 13" is void.
- **r = 13:** classes 2, 4 and 8 are closed by q = 2, 4, 8. The open classes are **{0, 6, 10, 12}**.
- Class 0 mod 13 contains p = 13, but there F_13 is the plane's own field: it falls under T3/T5(b) (the order-0 dual), not a fresh niche.
- The first prime in an open class mod 11 is p = 17 ≡ 6, where c(17) ∈ {4,5} is itself open.
- Caveat: q = 2 is degenerate (C ≥ q+1, so the A-axioms are vacuous). It still lies in the type range, because ≤ 6-point counts are polynomials that vanish correctly at q = 2. In any case, q = 8 closes class 8 without any degeneracy.

**Hypothesis test (ULDC at C = 3, r = 3, p = 5): PREMISE FALSE.** The memo says "C = 3 (sat only at q = 3, 4)" and calls the class q ≡ 2 (mod 3) "free of examples". But c(PG(2,2)) = 3 (README), and 2 ≡ 2 (mod 3), so that class contains a satisfiable order. The brute-force recheck of c(PG(2,3)) = 3 concerns class 0 and is irrelevant to it. In fact every residue mod 3 has a C = 3-sat order (2, 3, 4). The F_3 lower bound ≥ 10 at p = 5 stays as a data point, but it is **not a test of ULDC**. The label "refuted" must go: a degree bound at one prime can only refute ULDC with that specific D ≤ 9 anyway. The same applies to the r = 2 variant: class 1 mod 2 contains q = 3, which is sat.

**Novelty:** grep of TRIED_LOG and BARRIERS_INDEX shows no prior NS-degree, order-0 dual or Frobenius-certificate entry. One web search found no paper on NS degree for blocking-set or (1..C) systems (only Ball–Blokhuis-style polynomial-method surveys). The T2–T4 novelty claims stand at "not found". T1 is known in the repo, as stated above.

**Hygiene:** the scripts run and reproduce. The `__pycache__` directory should be removed. The summary's "about 12 CPU-minutes" is plausible.

## REQUIRED edits

1. **T5(c) / §2.3(ii) / §3 / §4 / TRIED_LOG draft:**
   - Add q = 2, 4, 8 to the C = 4-sat orders, and fix frob_c2.py's `known` set to (2, 4, 5, 7, 8, 11, 16) ∪ 3^h.
   - The open classes become r = 11: {6, 10} and r = 13: {0, 6, 10, 12}.
   - Delete "p = 13 ≡ 2 mod 11 lies in an open class" and the "first test r = 11, p = 13".
   - Replace that test with: p = 17 (r = 11, class 6), conditional on c(17) = 5, which is unknown. Note that class 0 mod 13 is the T3 regime.
2. **Hypothesis test section and summary bullet:**
   - Remove "class really is free of examples" and "C = 3 sat only at q = 3, 4". C = 3 is sat at q = 2, 3, 4, so every class mod 3 and mod 2 is closed.
   - Relabel the result as the "data point: F_3-NS degree ≥ 10 at C = 3, q = 5", not as a refutation of ULDC.
   - Consequence: no instance of ULDC's premise exists for C = 3 with r = 2 or 3. The smallest genuine instance needs C = 4.
3. **T1:** cite ENCODING.md §2, W12-radon P4 and BARRIERS row 29 (the moment identities), and write "SoS degree ≤ 4".
4. **§2.1:** downgrade "a NO proof needs an inequality step" to heuristic, and restrict it to NS, since PC was not measured.
5. Remove `scripts/__pycache__`.

## GO / NO-GO

**GO after the required edits.** T1, T3, T4, T5(a,b) and the recomputed T2 entries are sound. T5(c) and the hypothesis-test framing have factual errors, but they only shrink the claimed "remaining niche". They make the negative conclusion slightly stronger: the niche mod 11 is down to classes {6, 10}, and its first prime p = 17 has unknown status.

SURVIVES AS ROUTE TO PROOF: no — the only niche left (hybrid SoS + Frobenius mod r) loses its advertised test case p = 13. Once q = 2, 4, 8 are counted, 13 ≡ 2 (mod 11) is closed, and the remaining open classes (6, 10 mod 11; 0, 6, 10, 12 mod 13) contain either no prime of known status or only p = 13 in the plane's-own-field regime that T3 covers. No certificate for C = 4 was produced.
