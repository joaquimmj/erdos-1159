# Review: W45-b0-ble2-q9-q11

Reviewer: adversarial review, 2026-12-13. Compute: about 40 min on 1 core at nice 19. Reviewer code is in scratch only
(not in the repo): an independent pysat enumerator with its own F₉ = F₃[t]/(t² − t − 1), G-orbit canonicalisation,
and an elation test; and an independent validity and orbit checker for the memo's own 1200 q = 9 models. No repo
file other than this review was edited.

## Per-claim verdicts

| # | Claim | Verdict | Notes |
|---|---|---|---|
| 1 | Lemma P(i): three columns share δ | **CONFIRMED** (re-derived) | q columns, (q−1)/2 square values, ⌈2q/(q−1)⌉ = 3 for q ≥ 5. |
| 2 | Lemma P(ii): column 0 = column 1 = {0,1} up to G; third column {a, a+1}, c from S₃-orbit reps, a ~ −a | **CONFIRMED** (re-derived) | Every step is in G. After scaling, column 1 is {α, α+1}, and the shear y ↦ y − αx gives {0,1}. The sign discussion in the memo is harmless but unnecessary, because column 1 is a set. y ↦ 1 − y sends a to −a. p = 11: S₃-orbits {2,6,10} and {3,4,5,7,8,9} recomputed; there is no orbit of size 2 because −3 is a non-square mod 11. So 12 cubes is right; it is a covering with some redundancy, which is enough. |
| 3 | Lemma P(iii) (Ble2: two equal-δ 2-point columns) | **CONFIRMED** | q − 2 > (q − 1)/2 for q > 3. The p = 11 remark (9 columns, 5 values, no third column forced) is also correct. |
| 4 | q = 5 calibration: 600 models, 10 G-orbits | **CONFIRMED independently** | My SAT enumerator, with a different encoding and its own group code, gives branch counts {142, 142, 158, 158}, 600 models and 10 orbits (stabilisers 1,1,1,1,1,1,2,4,4,2). |
| 5 | q = 9 B0: 1200 models, exactly 7 G-orbits, \|S\| 19..22, k counts 1/3/1/2, stabilisers 12,6,2,1,12,12,6 | **CONFIRMED (orbits, stabilisers, validity); completeness PLAUSIBLE, not independently re-enumerated** | Checked: all 1200 stored models are distinct, valid B0 (1..4)-sets (my own line-load checker and arithmetic). They fall into exactly 7 G-orbits under my own G (\|G\| = 93312), with stabilisers 12, 2, 1, 6, 12, 6, 12. The stored members per orbit are 48, 288, 576, 96, 48, 96, 48, and each times its stabiliser order is 576. This uniform orbit–stabiliser weight is what a complete enumeration under the 8-branch normalisation must give, so it is a strong internal consistency check. My independent q = 9 SAT re-enumeration with blocking clauses did not finish in my 25-minute slot and was killed, so completeness rests on enum2.c. The q = 5 cross-check and the code reading support it: the pruning in enum2.c is sound (load caps, coverage ⇒ forced slope, cap C − 1 on forced slopes; the bounded fixpoint only weakens pruning). |
| 6 | "Every orbit occurs in v = 1"; W43's partial 7 orbits were already all of them | **CONFIRMED** | This follows from Lemma P and the data. The W43 partial file lists the same 7 (size, k, stab) profiles. |
| 7 | Two k = 2 G-orbits have deg σ = 8 (type O); this corrects W43's "σ linear or x³ + linear" | **CONFIRMED** | W43's own `q9_B0_partial_orbits.txt` has nonzero x⁸ coefficients in orbits 2 and 3. Type O is G-invariant: affine substitution keeps degree 8, and Frobenius sends x⁸ ↦ x²⁴ ≡ x⁸ mod x⁹ − x. |
| 8 | τ_c merges the three k = 2 orbits into one Stab(R)-class; 5 classes in total | **CONFIRMED** (re-derived) | τ_c is a collineation fixing R that sends column c to ℓ∞ (det = −1). G is the full flag stabiliser of (R, ℓ∞) in PΓL(3,9): q³(q−1)²·2 = 93312. For k ≠ 2, ℓ∞ is the unique line through R with load ≠ 2, so G-orbit = Stab(R)-class. For k = 2, the cosets of G in Stab(R) are represented by the τ_c. |
| 9 | Every q = 9 orbit is invariant under an order-3 elation with axis through R | **CONFIRMED** (mechanism re-derived) | unipotent.py searches the full Sylow-3 subgroup {(x,y) ↦ (x+c, y+mx+d)} of the flag (R, ℓ') for all q + 1 lines ℓ' through R. Every unipotent fixing R lies in one of these, so the search is exhaustive for PGL unipotents. The hits are translations (m = 0), i.e. elations with axis through R. Not re-run independently at q = 9 because of time. |
| 10 | q = 5: no unipotent symmetry fixing R in any of the 10 orbits | **CONFIRMED, but largely trivial** | My elation test (144 elations with axis through R) finds none. For elations this is already implied by Fact E (C = 4 < 5). Only the regular-unipotent part is new content, and it is tiny. Say so. |
| 11 | Fact E (no elation-invariant (1..C)-set at prime p > C) | **CONFIRMED; folklore, correctly labelled** | Same as W14-tangents-A17p (i) and W11 L4. Also add **W31-modcount** (Lemma 1 "Sylow U fixes nothing"; at q = 9, C = 4 the elation fixes 7398 sets). It is the closest repo precedent for "elation-invariant sets exist at q = 9 but not at primes", and the memo does not cite it. |
| 12 | "So the q = 9 existence of B0 is entirely a char-3 additive phenomenon … no analogue at any prime" (§2.2 bold, §6, ROUTE line: "fully explained") | **OVERCLAIM — relabel heuristic** | The solid fact is that every q = 9 B0 set has an order-3 elation symmetry. "Existence is explained by" that symmetry is an interpretation. Fact E excludes only elation-*invariant* prime sets, not B0 sets at primes, and q = 5 shows prime B0 sets without any unipotent symmetry. "Has no analogue at any prime" is true only for the symmetry, not for existence. |
| 13 | Ble2 q = 9 partial: 343 models, 37 orbits, 29 without an order-3 unipotent symmetry fixing R | **CONFIRMED as data** (counts recomputed from the stored files: 343 / 37; shape split 23 + 6 + 3 + 2 + 2 + 1; unipotent.py output 8 of 37) | Correctly labelled partial. |
| 14 | "Ble2 at q = 9 is not uniformly additive" | **WRONG AS WORDED** | Only the elation-symmetry test was run on Ble2. No σ-type or additive-chart test was run. §2 itself shows that "additive" (σ-type in some chart) and "elation-invariant" are different properties: orbits 1 and 2 have type O but are elation-invariant, and additive f, g need not give a translation symmetry. Replace with "not uniformly elation-symmetric (no order-3 unipotent symmetry fixing R in 29 of the 37 orbits found)". |
| 15 | p = 7 B0 re-certified with an independent encoding (drat-trim VERIFIED) | **PLAUSIBLE, not reproduced** | gencnf.py reads correctly (loads, columns exactly 2, ℓ∞ in [1, C], fixed columns). Normalising by Lemma P is sound for UNSAT. No proof was kept and I had no cadical or drat-trim binary. This is consistent with the certified W34-c1 / W43 results, so it adds little. |
| 16 | p = 11 undecided; cube 1 unfinished after 8 min; 431 MB proof deleted | **CONFIRMED (honest negative)** | Nothing is claimed. The p = 11 extrapolation is correctly labelled heuristic. |
| 17 | "W34-c1 noted that the q = 9 B0 witnesses all lay in the v = 1 branch" | **UNSUPPORTED** | I found no such statement in W34-c1's memo or review. W43's memo says its 124 partial models were in "column 1 = {0,1}", but that was the only cube it ran. Delete the sentence or re-attribute it. |
| 18 | Novelty: "full classification at q = 9 … not found in the repo / literature read" | **ACCEPTABLE as hedged** | It is a small computational classification of a repo-specific shape. No literature search beyond the repo was possible in budget. The hedge is adequate if claim 12 is relabelled. |
| 19 | Hygiene | **OK** | The directory is 280 KB, with no proofs or binaries. Scripts send binaries and proofs to SCRATCH/WORKDIR outside the repo. CNF hashes are recorded. Minor: the table column "deg σ" for type L reads 0, which is a chart-normalised value (the linear term can be sheared away; W43 lists deg 1 for the same orbit). Add "after shear normalisation". |

## REQUIRED edits

1. **§2.2 bold statement, §6 and the ROUTE line, the lead summary and the TRIED_LOG draft:** replace "the q = 9 existence of B0 is
   entirely / fully explained by char-3 additive (elation) structure" with: "every q = 9 B0 set carries an order-3
   elation fixing R (solid). That this symmetry *explains* existence is a heuristic reading. Fact E excludes only
   elation-invariant sets at primes, not B0 sets at primes, and q = 5 B0 sets exist with no unipotent symmetry."
2. **§3, §6 and the TRIED_LOG "DATA" line:** replace "Ble2 at q = 9 is not uniformly additive" with "not uniformly
   elation-symmetric (29 of the 37 orbits found have no order-3 unipotent symmetry fixing R); σ-type additivity was not tested
   for Ble2".
3. **§2.1 / §6:** add that the q = 5 "no unipotent symmetry" result is implied by Fact E for elations (C = 4 < 5). Only the
   regular-unipotent case is checked by computation.
4. **§2.2:** cite W31-modcount (Lemma 1; elation fixes 7398 C = 4 sets at q = 9) next to W9 and W14 as prior art for the
   char-p-vs-prime unipotent dichotomy.
5. **§1 Consequences:** delete or correct "W34-c1 noted that the q = 9 B0 witnesses all lay in the v = 1 branch"
   (not found in W34-c1).
6. **§2 table:** note that "deg σ = 0" for type L is after shear normalisation (it is 1 in other charts).
7. **§2 Result:** optionally add the orbit–stabiliser check (stored members per orbit × |Stab| = 576 for all 7
   orbits) as the internal completeness cross-check. State that the reviewer re-verified orbits, stabilisers and validity
   independently, but did not independently re-enumerate q = 9.

## GO / NO-GO

- **GO** for logging as a solid calibration result after edits 1–6. The confirmed facts are: Lemma P; q = 9 B0 = 7 G-orbits / 5
  classes; the correction of W43's σ claim; every q = 9 orbit is elation-invariant; q = 5 matches.
- **NO-GO** as a proof route. p = 11 is undecided, B0 exists at the prime 5, and the elation dichotomy is folklore
  (Fact E / W14 / W31). B0 is a special column shape that does not reach general (1..4)-sets.

SURVIVES AS ROUTE TO PROOF: no — the solid content is a q = 9 calibration classification plus the folklore elation exclusion (Fact E), which rules out only elation-invariant sets at primes, not B0 sets at primes (q = 5 has symmetry-free B0 sets), and p = 11 remains undecided.
