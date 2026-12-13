# Review: W43-structured-alignment (adversarial)

Reviewer compute: about 6 CPU-minutes, one core, nice 19. My own scripts are outside the repo (scratchpad: `rv_kr2.py`,
the diagonal-cyclic family check, and `j3.py`, the J3 invariant check). They are described here so they can be re-run. No repo
file other than this one was written. Nothing was committed.

## Per-claim verdicts

| Claim | Verdict | Notes |
|---|---|---|
| Lemma 0 (dual form) | **CONFIRMED** | I re-derived the chart: the chart's line at infinity is the pencil of V, ℓ* = (1:0:0) in it, and the dual line Y = m passes through ℓ*. "Monic in X, total degree d0" is the same as "Γ misses ℓ*". The intersection multiplicity at ℓ* is 0, not "+ multiplicity at ℓ*" as the text suggests. The wording is harmless, but please write "= 0". |
| Prop S1 (a)-(c) | **CONFIRMED** | Uniqueness: the X^j-coefficient of Φ−Φ' has Y-degree ≤ d0−j and vanishes on ≥ d0+1 points. Invariance: gΓ aligns gO_dir = O_dir, then uniqueness. |
| Prop S2 (+ forced criterion) | **CONFIRMED** | The normalisation F∘g = λF ⇒ λ = 1 comes from the γ^{d0} coefficient, as written. Admissible data give polynomials in v^{s'} (∏_{λ∈Λ}(1−v/(λκ)) = 1 − (v/κ)^{s'}). Both directions of "forced ⟺ non-vanishing invariant of degree s'" check out. |
| Theorem SA (forced-alignment ceiling) | **CONFIRMED as stated** (forced = for every admissible datum), with proof-text fixes below | (i) Elations: the conclusion should be S ⊂ a (P ∈ a), not "a ∪ {P}". (ii) J3: the claim "in degrees < p the invariants are polynomials in w" is asserted without proof. I checked it numerically: the invariant space of total degree ≤ d has dimension ⌊d/2⌋+1 for p = 5, 7, 11 and all d < p. A one-line proof should replace the assertion: the top form H of Φ must be invariant under the transvection (m,c) ↦ (m, c−m). With deg < p this forces H ∈ F_p[m], which contradicts the c^{d0} coefficient being 1 unless d0 = 0. (iii)-(iv) are correct (order-p elements of AGL(2,p) are elations or J3; Dickson's minimal orbits are right). (v) The i ≠ j bound is in fact |R̄| ≤ 2 (|i−j| ≤ 2), and "≤ 3" is merely loose. The reflection-in-stabiliser case with s' = 2s is only sketched, but the bound |R̄| ≤ (p−1)/2 does not depend on it. |
| "checked numerically at all 17 primes on all groups of s1" | **REFUTED (overclaim)** | s2b_transport_check.py skips every `singer:*` group and every `kr:r` with r ∉ {2,3,4} (line 27). The numerical confirmation therefore covers only part of the s1 group list. |
| Summary / ROUTE wording "symmetry can make at most (p−1)/2 directions of a line aligned" | **REFUTED as worded** | Theorem SA bounds *forced* alignment only. By Prop S1(c), one coincidence at a single direction aligns the whole orbit, and orbits have size up to p−1 (kr, csd, torus). s2b already shows "ever aligned" above "always aligned": kr:4 at p = 43 has 21 vs 0, and at p = 61, 73, 97 it has 20/24/32 vs 15/18/24. Hesse has 12 vs 6. I also checked this independently, see below: in diagonal-cyclic invariant sets, aligned clean orbits of size p−1 exist (for example p = 29, G = ⟨(x,y)↦(gx, g^{14}y)⟩, R = {1, 28}: an orbit of 28 directions, all aligned, d0 = 27, A2* = 29.0). These examples are degenerate: d0 ≥ p−2, and the sets have affine lines with > 4 points. So they do not threaten the conclusion, but the sentence as written is false. |
| Corollary (centre arithmetic) | **CONFIRMED** | (p−1)/2 < (2p+1)/4 < 5p/9 + 2/9. At d0 = 0 the A2* bound is p/3 + 2e/9, which gives e ≤ 19 (p = 29) and e ≤ 73 (p = 101). |
| Corollary table "largest d0 that ever bites" | **CORRECTION REQUIRED** | The ρ̄ = 0 maxima are attained at e *below* the Blokhuis floor e ≥ ⌊3(p+1)/2⌋ − 4 − p (12, 28, 48 for p = 29, 61, 101). Restricted to feasible e, the largest biting d0 is 0 / 0 (p = 29), 2 / 1 (p = 61) and 3 / 2 (p = 101), for ρ̄ = 0 / d0/2. The memo says d0 ≤ 1 at p = 29 and ≤ 4 at p = 101. The ρ̄ = 0 values are not in data/s3_split_torus.json either: only ρ̄ = d0/2 is stored, so 29 → 0 and 101 → 3 there. The direction of the error is conservative (it overstates A2*'s reach), so the NO conclusion stands. |
| s3 full split torus + Weil | **CONFIRMED** | I reproduced the stdout. The Weil constants Σ(2\|I\|−1) = 1, 5, 17, 49 and the thresholds 10, 58, 393, 2681 check out, and so do the forbidden patterns (all −1 gives load 0; all +1 at k = 4 gives load 8). Distinct a_i ≠ 0 make each product squarefree. "SOLID mod Weil" is a fair label (Weil is a theorem). |
| s3b dihedral half torus | **CONFIRMED (data)**, wording fix | The stdout matches the table. "d0 ≥ 0.30p" is false at p = 37 (d0 = 11, 0.297p). Write 0.29p. |
| s4 / s4b / s5 | not re-run; consistent with stdout | s4b stdout matches (2 lines, 1/1). |
| s6 q = 9, 27 | not re-run independently (time) | The stdout matches the memo (8 vs 4, 24 vs 4). The caveat that SA is proved only for prime q is correctly stated. |

## Independent check (reviewer code)

Family: G_v = ⟨(x,y) ↦ (g x, g^v y)⟩ (cyclic diagonal, O fixed, ℓ at infinity), for every v with gcd(v−1, p−1) ≤ 4.
Sets: S_aff = [O] ∪ ⋃_{c∈R} {y = c x^v}, with 1 ∈ R and |R| ≤ 3, all R. For each direction orbit I checked cleanliness (all
loads 1..4) and ε = (n−1) mod 3. Whole-orbit alignment was checked **directly**: coefficientwise interpolation of E_m over the
transported orbit, without using Props S1/S2. I also computed the A2* bound (k = 3, ρ̄ = ρ of the direction) and the maximum
load over all affine lines.

| p | clean orbits | aligned | aligned, \|orbit\| > (p−1)/2 | A2* violations | aligned orbits in sets with every affine line ≤ 4 |
|---|---|---|---|---|---|
| 29 | 1502 | 1060 | 2 (d0 = 27, 28) | 0 | 0 |
| 31 | 599 | 430 | 2 (d0 = 57, 59) | 0 | 0 |
| 37 | 1575 | 856 | 6 (d0 ≥ 35) | 0 | 4 (orbit 12, \|M'\|/A2* = 0.26) |
| 41 | 759 | 361 | 2 (d0 = 39, 40) | 0 | 0 |
| 43 | 491 | 414 | 2 | 0 | 0 |
| 47 | 212 | 208 | 0 | 0 | 0 |

Many clean orbits are *not* aligned, which is the non-forced case of Prop S2, as predicted. Every orbit aligned beyond half a line comes from v = (p−1)/2 or similar
degenerate exponents: near-horizontal-line sets with d0 ≥ p−2, where A2* is vacuous. This independently supports the
NO conclusion beyond the kr:2 / csd families the memo enumerated. It covers only u = 1 (one exponent equal to 1) and ≤ 3 orbits.

## Repeat / labels / novelty / hygiene
- TRIED_LOG and BARRIERS_INDEX: there is no prior W43-structured entry. W40-defect-ilp measured alignment on sampled lines, not symmetry. W25/W28 (Theorem K, K*) concern caps, not alignment. **Not a repeat.**
- Labels: fine, apart from the overclaimed "all groups" numerical confirmation and the "at most (p−1)/2 aligned" wording.
- Novelty wording: acceptable ("not found in the repo / literature read; routine consequences"). I ran one quick web/arXiv search (Erdős blocking-set literature, AGY 2510.15332 curve unions) and found nothing on symmetry-forced defect alignment. It was not exhaustive.
- Hygiene: scripts/groups_lsinv.py is byte-identical to compute/lsinv/groups.py. Every script writes only to ../data. Nothing outside the directory was touched.

## REQUIRED edits
1. Summary item 4/5, §7, the ROUTE line, the BARRIERS draft and the TRIED_LOG draft: replace "symmetry can make at most (p−1)/2 directions aligned" with "symmetry *forces* alignment (for every defect datum) on at most (p−1)/2 directions". Add the sentence: "data-specific alignment of a whole orbit (size up to p−1) is possible by one coincidence at one direction (Prop S1(c)); it occurs in s2b (kr:4, Hesse) and, in the reviewer's diagonal-cyclic check, only in degenerate sets with d0 ≥ p−2."
2. §3 last paragraph and Summary item 4 (DATA part): state that s2b skips singer:* and kr:r for r ∉ {2,3,4}. Drop "all groups of s1".
3. Theorem SA proof: in (i) write S ⊂ a. In (ii) replace the unproved "invariants are polynomials in w" with the transvection top-form argument, or cite the numerical check. In (v) note |R̄| ≤ 2 in the i ≠ j case.
4. Corollary table: restrict to e ≥ Blokhuis floor (feasible max biting d0 = 0 / 2 / 3 at p = 29 / 61 / 101 for ρ̄ = 0). Store the ρ̄ = 0 table in data, or say where it was computed. Fix "d0 ≤ 1 (p = 29), ≤ 4 (p = 101)" in the summary and the lead text.
5. Lemma 0: write "multiplicity 0 at ℓ*" instead of "+ (multiplicity at ℓ*)".
6. Replace "d0 ≥ 0.30p" with "d0 ≥ 0.29p" (p = 37: 11/37) in the summary, §4.2, §7, the ROUTE line and both drafts.

## GO / NO-GO
GO to file as a barrier (SOLID for Lemma 0, S1, S2 and SA in the forced sense; DATA for the families) once the required edits are made.
NO-GO as a route to proof.

SURVIVES AS ROUTE TO PROOF: no — Theorem SA (verified) caps *forced* alignment at (p−1)/2 < |A|/4 < 5p/9. Data-specific whole-orbit alignment beyond that exists, but in every family checked (memo + reviewer's independent diagonal-cyclic scan, p = 29..47) it appears only in degenerate sets with d0 ≥ p−2 where A2* is vacuous, with 0 A2* violations. No structured family reaches A2*'s hypothesis.
