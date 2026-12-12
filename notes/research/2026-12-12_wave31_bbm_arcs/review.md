# Review of W31-bbm-arcs (adversarial)

Scope: `memo.md`, `scripts/`, `data/`. Every proof was re-derived by hand. Independent checks were run with
new code that shares nothing with `scripts/` except the point ordering and the irreducible polynomials for
q = 9, 25, 27 (needed to read the data files). Compute: about 6 CPU-minutes at nice 19 on one core. The
review scripts were kept outside the repo, and no repo file other than this one was touched.

## Per-claim verdicts

| Claim | Verdict | Evidence |
|---|---|---|
| Lemma 1 (counting mod d, gcd(d,q)=1) | **CONFIRMED, NOT NEW** | Proof is two lines and correct. Independent rank mod d: q=9 (d=2: 1, d=3: 55), q=11 (d=2, 3: 1), q=13 (d=3: 1), q=7 (d=7: 29). All five d \| q values in the memo (16, 29, 55, 426, 541) equal 1 + (q²+q+1 − rank_p), with rank_p = C(p+1,2)^h + 1 (Hamada). The same statement is already in the repo: W28-p1-mod3stab Prop 1 ("mod-r layer for any prime r ∤ q"), W1-A05 Lemma 0, W12-radon P3. |
| Corollary 1 (no load set with gcd(L−L) ≥ 2 at prime p; weighted and dual versions) | CONFIRMED | Follows from Lemma 1. Only the empty set is left (loads all 0), which is trivial. |
| §1 "Frobenius step fails at prime p" | CONFIRMED, NOT NEW | Already W12-radon P5, which the memo cites. |
| Lemma 2 (formal-root propagation, d coprime to p) | **CONFIRMED** | Re-derived: Newton's identities are valid for j ≤ p−2, deg_X e_j ≤ j, and the vertical direction is the top X-coefficient. Independent run at p=11 (line 10, d=3, r=1): D = 4 directions, M = 2, e_3 vanishes at 12/12 points of ℓ∞ (11/11 off S∞, as the memo says). e_j for j ≥ 4 vanishes only on D plus one extra zero (j=6). |
| Theorem P (constant-load propagation, p > C) | **PROOF CONFIRMED; the stated tests are invalid** | The proof is correct. But both "tests" violate the hypothesis p > C: Baer q=9 has p=3 < C=4 (1 ≡ 4 mod 3), and Baer q=25 has p=5 < C=6 (1 ≡ 6 mod 5). They are not tests of Theorem P. Independent test of the core step (deg of the load interpolant ≤ q−1−J for every direction) on graphs of x^e at p = 11, 13, 17, 19, e = (p+1)/2 and e = 3: it holds in all 8 cases and is attained for e = (p+1)/2. |
| Theorem Q | **CONFIRMED** | Re-derived: A/(T^p−T) = Σ g(c)/(T−c), A(c) = −g(c). Independent run at p=11: identity holds at 121/121 pairs; deg Q_m = 8 = p+M−J−1 off D, and Q_m = 0 on D. Minor issues: (i) for fixed m ∉ S∞, g takes at most C values, not C+1, so the text is inconsistent with "S∞-directions allowed"; (ii) the requirement p−M > (C+1)M gives M < p/(C+2), not p/(C+1). |
| Thresholds "about 3p/4" (summary, TRIED_LOG) | IMPRECISE | p(1−1/(C+1)) = Cp/(C+1). That is 3p/4 only for C = 3. It is 4p/5, 5p/6 and 6p/7 for the C = 4, 5, 6 sets in the census. |
| Lemma R (Fourier ridge bound) | **CONFIRMED** | Re-derived: the translation operator kills the Fourier support, and in the counting two of the λ_i are fixed by the point. Exhaustive test over all w with Fourier support on k given lines: p=5 (d=2, k=1..3; d=3, k=2..3; 3.2·10⁷ non-zero w in total) and p=7 (d=2, k=2). **0 violations.** The ridge-sum decomposition itself is classical; only the counting bound can be claimed. |
| Census of pure directions (§7) | CONFIRMED (with a convention caveat) | Independent: p=11: (2,1) 4, (3,1) 4; p=13: 0; p=17, 19: 1; p=29, 31: 0 (d ≤ 3); q=9 Baer: (3,1) 9, const 6; q=9 cap set: 1; q=25 Baer: const 20; q=27: (3,1) 1. These counts use m ∉ S∞. If S∞-directions are counted with affine loads, as Theorem Q allows, p=13 has a (2,0)-pure direction (1) and q=27 has 2. The table says "all 0" at p=13. State the convention. |
| §7 dual sets: "all from mod-2 parity" and "Θ(p²), so out of BBM range by size alone" | **REFUTED as stated** | `data/dual_census.txt`: at p=11, lines of load ≥ 4 (\|T\|=21) give (3,1)-purity in 4 directions, and lines of load ≡ 0 mod 3 (\|T\|=28) give (3,0)-purity in 4. These are mod 3, not mod 2. Sizes: \|T\| = 20 (p=13, load ≥ 5), 21 (p=11), 52–53 (p=17, 19, load ≥ 5). These are O(p), and for them Lemma 2 is within range by size (e.g. p=13, r=0, d=2: M=10, needs 12 directions). The size argument covers only the low-threshold dual sets (load ≥ 2 or 3). The conclusion "no BBM contradiction" survives, because the counts are tiny (≤ 5), but the stated reasons are wrong. |
| "The Frobenius step is the only automatic source of purity; it needs d \| q" (§9, summary, TRIED_LOG) | **REFUTED as stated** | Own data, re-verified independently: at q=27, the dual set T of lines with load ≡ 0 mod 3 (\|T\|=52) is (2,0)-pure in **26** dual directions through one point. Here d=2 is coprime to 27. Purity at prime-power q is therefore not only a d \| q / Frobenius phenomenon. The defensible statement is empirical: no comparable purity has been observed at primes. |
| §8 (0,1,4) reduction to Lemma 2 with d=3, r=1 | CONFIRMED | The algebra (A·B⁴ = (AB)·B³; AB = T^p−T exactly when no 0-line passes through m) is right. The absence of (0,1,4)-sets at p = 5, 7, 11 matches TRIED_LOG (W6-014). |
| B-BBM "(solid as stated)" | **OVERCLAIM** | "Every identity produced by the machinery is one of (i)/(ii)" is a meta-claim with no proof. It is a heuristic barrier. What is solid: Lemmas 1, 2, R and Theorems P, Q, plus the census. |
| Lemma 2 threshold "\|D\| ≳ p/d" | INCOMPLETE | r need not be the least residue. Any r' ≡ r (mod d) with r' ≤ min load through every m ∈ D works, and gives M' = (N − r'p)/d. If no line of load < r' passes through any m ∈ D, M' is smaller by a multiple of p/d. This changes no census row, since \|D\| ≤ 1 for p ≥ 13. The barrier sentence should read "order p, unless the directions are near-constant-load (then Theorem Q's J ≳ Cp/(C+1) applies)". |
| Citation "BARRIERS_INDEX rows 8–14 = 2/3-type barriers" | **WRONG** | Rows 8–14 are LP/Tarski, characteristic filter, proof mining, cross-ratio, BMY, local realisability and random deletion. The 2/3 barrier is row 1, with related rows 3 and 6. |
| Novelty wording | Mostly fine | "Not found in the repo / literature read" is acceptable for Lemma 2's prime-p specialisation, Theorems P and Q, the Lemma R bound and the census. Lemma 1 must be marked as a repo repeat (above). |
| Hygiene | ONE DEFECT | No absolute paths and no tooling or authorship mentions in the memo, scripts or data. **But `scripts/gen_sets.sh` writes `../data/cap_q27_C4.txt`.** `data/gen_log.txt` shows that run producing a 1-word file, so re-running the reproduction step overwrites the W19 54-point set that §7 relies on. |
| Repeat check | Partial repeat | BBM formal roots on A·B⁴ was listed as untried in W6-arith-014, so §8 legitimately closes it. The Frobenius failure at primes is W12-radon P5. The mod-d counting is W28-p1 Prop 1. The new material is Lemma 2 at prime p, Theorems P and Q, the Lemma R bound and the purity census. |

## REQUIRED edits (before commit)

1. **gen_sets.sh**: remove `"27 4 1"` from the loop, or write the q=27 output to a different file. As it
   stands, reproduction overwrites `data/cap_q27_C4.txt`, the W19 set. Do the same for any other output name
   that collides with an imported data file.
2. **Theorem P tests (§4, TRIED_LOG "Consistent on the Baer subplanes")**: state that the Baer subplanes at
   q = 9 and 25 have p ≤ C and so lie outside the hypothesis. They are not tests. Either replace them with
   the Rédei-graph check of the degree step (deg of the load polynomial ≤ q−1−J, attained for x^{(p+1)/2}),
   or drop the claim of a test.
3. **Lemma 1 novelty**: add "same as W28-p1-mod3stab Prop 1 / W1-A05 Lemma 0 / W12-radon P3 (repo); classical
   Tallini Scafati counting".
4. **"Frobenius is the only automatic source of purity, needs d | q"** (§9 bullet, ROUTE line, TRIED_LOG "Why it
   stopped", lead summary): rewrite it. The memo's own q=27 dual data have d=2 ∤ 27 with 26 pure directions.
   Say instead that at primes no purity beyond ≤ 5 directions was observed, and that the Frobenius is the
   only mechanism *known to force* purity of the original set.
5. **§7 dual-set paragraph**: delete "all of these come from mod-2 parity" (p=11 has mod-3 purity in 4
   directions). Restrict "Θ(p²), out of range by size" to dual sets of load ≥ 2 or 3. Dual sets of load ≥ C
   or ≥ C−1 have size O(p), and there the reason is the small number of pure directions, not size.
6. **B-BBM label**: change "(solid as stated…)" to "heuristic barrier; components (Lemmas 1, 2, R, Theorems
   P, Q) solid". Add the r' refinement: M can drop when no low-load line passes through D, so the order-p
   requirement holds unless the directions are near-constant-load, a case Theorem Q covers.
7. **Thresholds**: replace "about 3p/4" with "Cp/(C+1) (≥ 2p/3; 4p/5 to 6p/7 for the census sets)" in the
   summary and TRIED_LOG. In §5 use M < p/(C+2).
8. **Theorem Q wording**: choose one convention. Either m ∉ S∞, with g taking ≤ C values (so drop "C+1"), or
   allow S∞ directions with affine loads and C+1 values, and then remove "m ∉ S∞".
9. **Census convention**: state that D ⊆ ℓ∞ \ S∞. With S∞-directions included, p=13 has 1 and q=27 has 2.
10. **Citation**: "BARRIERS_INDEX rows 8–14" should be "BARRIERS_INDEX row 1 (2/3 barrier; see also rows 3,
    6)".

Optional: say "12/12 points of ℓ∞ (11/11 off S∞)" for e_3, and add the exhaustive Lemma R check above as
supporting evidence.

## GO / NO-GO for commit

**GO, conditional on required edits 1–10.** No mathematical statement labelled solid is false. Edits 4 and 5
fix false explanatory claims, edit 6 fixes an over-label, edit 2 removes invalid tests, and edit 1 fixes a
reproduction step that destroys data. The NO-route conclusion is unaffected.

SURVIVES AS ROUTE TO PROOF: no — at prime p, Lemma 1 (a repeat of W28-p1 Prop 1) kills every global mod-d structure, and Lemma 2 / Theorems P and Q need many pure directions, of order Cp/(C+1) for a contradiction. That number is not forced, and independent recomputation finds 0–1 for every tested set from p = 13 on (≤ 5 on derived dual sets).
