# Review of deepen2.md (W60-S1-singer-moments)

Date: 13 December 2026. Reviewer: an adversarial pass. I re-derived every proof and wrote my own code, with a different
model of the plane. Scripts: `scripts/review2_ind.py` (library) and `scripts/review2_t1..t5.py`.
- **Model.** F_Q is built from a primitive polynomial with a log table. A point is i mod N, the class is i mod m, and
  ℓ₁ = {i : Tr(g^i) = 0}.
- **Field sizes covered.** q = 4, 8, 9, 16, 25, 27, 32, 49, 64, 81, 121, 125, 128, together with the primes 7..137.

Citation: Asgarli–Ghioca–Yip, *Blocking sets from a union of plane curves*, arXiv:2510.15332 (v2), Des. Codes
Cryptogr. 94 (2026), no. 10, Paper 217 ("AGY"). Any write-up must keep this citation.

## 0. AGY re-check (done first, as the user asked)

I fetched the abstract page and the v2 HTML again today and extracted the text myself.
- **Versions.** The page lists only v1 (17 Oct 2025) and v2 (30 Sep 2026). The journal reference DCC 94 (2026) no. 10,
  Paper 217 and the DOI 10.1007/s10623-026-01958-z are on the abstract page.
- **Thm 1.2** (verbatim). For q an odd prime power, there is c₀ > 0 such that no blocking set of P²(F_q) is a union of
  fewer than c₀ log q geometrically irreducible conics.
- **Thm 1.3** (verbatim). Fix d ≥ 3. For q of characteristic p > d, the least number ℓ(q) of curves with degrees in
  {2..d} whose union is blocking satisfies ℓ(q) → ∞.
- **Thm 3.1** (verbatim). Suppose C has total degree d̃ and every geometrically irreducible component has degree ≥ 2
  and is reflexive. Then C(F_q) is not blocking for q large in terms of d̃. The statement has no parity hypothesis.
  §3 opens with "Throughout the section, we assume that q is odd." **CONFIRMED.**
- **Keyword counts** in my extraction of v2:
  - 0 hits each for Singer, torus, subgroup, invariant, Gauss sum, Jacobi, Fermat, moment, subfield, Baer, cyclic,
    character sum.
  - "orbit": 4 hits.
  - "Weil": 8 hits in my extraction, against 9 in deepen2. This is a counting artefact, not substantive.
- **Separation from AGY.**
  - AGY treat unions of a *bounded* number of curves of bounded degree (Thm 3.1/1.3), and fewer than c₀ log q conics
    (Thm 1.2). deepen2 does not re-prove any of this. **CONFIRMED.**
  - The class K_Singer (d, m → ∞) is outside AGY even as a subset. The reason is Theorem B as sharpened in
    `review.md`: an orbit of size d lies on no curve of degree < √d, so ℓδ ≥ √d → ∞. This was confirmed in the earlier
    review, and I re-checked the argument (hexagon bound a² − ab + b² ≤ e²).
  - deepen2's statements are asymptotic in q, about full line-load laws, and use Gauss sums over F_{q³}. None of
    these is in AGY. **CONFIRMED.**

## 1. Per-claim verdicts

| # | Claim | Verdict |
|---|---|---|
| 1 | Set-up: M_j = m⁻¹Σ_c(Λ(c))_j over all lines; \|g_u\|² = q, g_0 = q+1 | **CONFIRMED.** G is regular on lines, and each class c carries d lines. The difference-set identity Σ_c L(c)L(c+h) = d + q[h=0] was checked exactly in 13 (q, m) cases, including q = 9, 16, 25, 32, 49, 81. |
| 2 | Proposition 1 (exact moment formula, Möbius over set partitions, r-decomposition) | **CONFIRMED.** Re-derived: zero frequencies factor out as ρ^{j−r}(q+1−r)_{j−r}, and the distinct-tuple sum is Σ_π μ(0̂,π)Π g_{u_B}. deepen2's own check summed the full V(u) with no r-split. I implemented the r-split with W_r over *non-zero* u, which is an independent check. Max relative error 9·10⁻¹⁵ over 13 cases, k = 1..3, j = 2..4, including (q,m) = (16,7), (16,13), (32,7), (25,7), (25,31), (49,19), (81,73). |
| 3 | V₂ = −1; V₃ = Πg − q + 2; W₃ = κ₃ − (q−2)ρ(1−ρ)(1−2ρ) | **CONFIRMED** by hand. In V₃, the three pair-partitions give −3q and the full block gives +2(q+1). Σ a a a = E[(1_T − ρ)³], and Σ a a a Πg = κ₃ because Λ − μ = Σ_{u≠0} a_u e(uc) g_u. |
| 4 | M₂ = ρ²q(q+1) − ρ + ρ², exact for all invariant sets | **CONFIRMED.** Algebraically, and asserted to 1e−9 in every case of row 2. |
| 5 | Theorem SM (explicit bound, all j, all prime powers) | **CONFIRMED.** Every step was re-derived. The r=0 and r=2 terms are as stated. For r ≥ 3, each block contributes ≤ (q+1)^{\|B\|/2}, and Σ\|μ(0̂,π)\| = r!. The ℓ¹/ℓ² bound gives A_r ≤ ‖a*‖₁^{r−2}‖a*‖₂² ≤ k^{(r−2)/2}ρ. The final algebra gives exactly (j)_r μ^{j−r/2} m^{r/2−1}. Independent test: 1122 sets over 40 fields, including prime powers 4..128 and q = 9, 27, 81; all m \| N; k ∈ {1, 2, 3, m/3, m/2, m−1, m}; j = 3..6. Worst ratio of actual error to bound: 0.757 / 0.575 / 0.432 / 0.320. No violation. |
| 6 | Cor. SM1: range m ≤ q^{j/(2j−2)−ε}; r = j binding | **CONFIRMED.** (j)_r μ^{−r/2}m^{r/2−1} ≤ (j)_r m^{r−1}(q+1)^{−r/2}, and r/(2r−2) decreases in r. Nit: the short answer says "exactly when". The bound gives a sufficient condition, so it should read "whenever". |
| 7 | Cor. SM2: the range lies inside the size regime, so the j0 certificate excludes nothing new | **CONFIRMED.** (q+1)/m ≥ q^{(j−2)/(2j−2)} → ∞ > C. This is honest and correct, and it generalises W29 §3.1. Nit: the short answer writes the size regime as "d > C(q+1)", while T0 uses d > CN/(q+1). The two are equivalent up to O(1/q), but deepen2 should use one form. |
| 8 | Cor. T0: d > CN/(q+1) ⇒ η_H(S) ≥ 1/(C(C+1)); Hamming bound | **CONFIRMED.** By Lemma R (S2-chain memo §5.1), A is H-invariant with loads ≤ C. A non-empty invariant A has > CN/(q+1) points, hence average load > C, so A = ∅. Then (c) gives N ≤ C(C+1)ηN. Hamming: \|S\| ≤ CN/(q+1) by double counting, and \|S\| ≥ q+1 because S is blocking. It is elementary, and it holds in any plane and for any group, as claimed. |
| 9 | Lemma Z: no 1-dimensional F_q-subtori; no Lemma N analogue | **CONFIRMED** (structural remark). The character lattice of R_{F_Q/F_q}G_m/G_m is the augmentation-zero sublattice, ≅ Z[ζ₃], with Frobenius acting by ζ₃. Since x²+x+1 is irreducible over Q, there are no rank-1 Frobenius-stable sublattices. g_{qu} = g_u because L(qc) = L(c). The Frobenius triples are O(m) in number. |
| 10 | Prop. E: MT_j ⇔ J_{≤j} in the window W1 | **PARTLY CONFIRMED: a gap in the stated equivalence (REQUIRED edit 1).** See §2. MT ⇒ J holds for **distinct-class** patterns, which is J as deepen2 restates it. But "J ⇒ MT" cites W28 Prop. S, and that needs W28's J for **all** patterns, including repeated classes, i.e. C_j(h) counts distinct points with repeated classes. The correct statement is J^full_{≤j} ⇒ MT_j ⇒ J^dist_{≤j}. The negative conclusion survives unchanged: no unconditional MT in W1 without proving at least J^dist, the hard cyclotomic statement. |
| 11 | "J needed for every m ≥ (q+1)/C and j ≥ 3; for j ≤ 2 exact; in W2 even J insufficient" | **CONFIRMED** with the qualification of row 10 (read J as J^dist for "needed"). "For j ≤ 2 exact" follows from row 4. The W2 remark is heuristic: no proof is given that J is insufficient, only that the needed uniformity is stronger. Treat it as an assessment, not a theorem. |
| 12 | §5 window data (118 pairs, p ≤ 68491) | **CONFIRMED on spot check** with my own model at p = 137. m = 37, 73, 259 give D₃ = −0.3163, −1.0844, −0.0123 and D₄ = −4.7559, −5.8669, −0.0806. The k = 2 max\|D₃\| values are 18.5842, 4.9769, 0.3066. All match the file to 4 decimals. Larger p were not re-run. The data are labelled heuristic, which is correct. |
| 13 | Lemma P (no pure / lift / sub at prime q, 1 < m < N) | **CONFIRMED** by hand. ⟨p⟩ = {1, p, p²} mod m, and every case forces m \| 2, while N is odd. Stronger independent check: at primes, purity was tested *directly*, not via the semiprimitive criterion. I tested whether g_u²/q is a root of unity, for all 33384 pairs (p ≤ 127, 1 < m < N, u ≠ 0). There were 0 hits. Controls q = 9, m = 7 and q = 81, m = 73 are all pure, as expected. Nit: as written, "pure" is the sufficient condition −1 ∈ ⟨p⟩. Purity can occur outside it in general (Aoki), so the sentence should say "semiprimitive". The numerics show no accidental purity in range. |
| 14 | char-3 table (q = 9, 81) | **CONFIRMED exactly** with independent code. q=9: m=7 gives M₃ 3.429, M₄ 3.429, maxL 4; m=13 gives M₃ = M₄ = 0, maxL 2. q=81: m=73 gives M₃ 9.863 vs μ³ 1.417 and M₄ 69.041 vs 1.592, maxL 10; m=91 gives 0/0, maxL 2; m=511 gives 0.047/0.047, maxL 4; m=7 gives 1474.286 / 14712.0, maxL 13. |
| 15 | q = 27: N = 757 prime, class empty; ℓ₁ has 28 points | **CONFIRMED** (sympy isprime; own GF(3⁹) model). Wording nit: "the cap-4 sets of PG(2,27) are not Singer-invariant" holds trivially, since the only subgroups are trivial or the whole group. Say "no proper non-trivial Singer subgroup exists". |
| 16 | 3^r flags, r ≤ 12; (14383, 37) at r = 6; (8209, 47197) unflagged at r = 9 | **CONFIRMED** (own flag code). min(m,d) ≥ 20 occurs only for r = 4, 6, 8, 9, 10, 12. r = 4 has every such pair flagged. r = 6 has the single unflagged pair (14383, 37). At r = 9, 3⁹ has N = 109·433·8209 and 8209·47197 = N. ord₃ = 27 for both factors, −1 ∉ ⟨3⟩, no lift, and no sub (t \| 27 with t ∤ 9 forces t = 27). Addition: even r ≥ 8 also has unflagged pairs, e.g. r = 10 (109213, 31927) with λ ≈ 0.54. So "r even ⇒ J fails" holds for the Baer/Kestenband subgroups only, not for every window subgroup. deepen2 does not claim more, but the TRIED_LOG line "For even r, Lemma P fails" should say "Lemma P fails for some window subgroups". |
| 17 | §7 chain CH table | **CONFIRMED**, with the row-10 correction: the W1 row is "conditional on J^full (W28 form)". The j0 values (4/6/8) are W28's grid-scan LP. W28 itself flags them as not a certificate at C = 11, so "exact j0 certificate" overstates their status (nit). |
| 18 | ROUTE TO PROOF: no | **AGREED.** |
| 19 | Novelty wording and AGY citation | **CONFIRMED.** The wording "not found in the repo / literature read" is appropriate. All results are elementary, and Prop. E is a reformulation. AGY is cited. |

## 2. The Prop. E gap, made concrete

- W28 defines C_j(h), h ∈ Z_m^{j−1}, as the number of ordered j-tuples of **distinct points** of ℓ₀ with prescribed
  class differences. Repeated classes are allowed, e.g. A(h) := C₃(0, h) with two points in the same class, which
  equals Σ_c (L(c))₂ L(c+h).
- W28 Prop. S's Vandermonde step uses these repeated-class counts. deepen2 §4 restates J for distinct patterns only,
  with C_i(h) = Σ_x Π L(x+h_l).
- Möbius inversion over subsets of T only recovers, for |U'| < i, the composition-weighted sums Φ_i(U'). For i = 3 and
  U' = {0, h}, this is 3m⁻¹(A(h) + A(−h)), the symmetrisation of A.
- Frobenius gives A(qh) = A(h). But −1 ∉ ⟨q⟩ at primes (Lemma P), so A(h) and A(−h) are not forced to be equal.
- Numerically (`review2_t3.py`): at p = 211, max_h |A(h) − A(−h)| is 256, 262, 154, 174, 44 for m = 37, 39, 93, 111,
  403, against main terms 6862, 6176, 1086, 762, 58. So MT really does not see A(h) individually.

**Fix.** State Prop. E as J^full_{≤j} ⇒ MT_j ⇒ J^dist_{≤j}. Alternatively, add to MT the repeated-class correlations
of order ≤ j, and then claim equivalence with W28's J. The negative conclusion is unaffected.

## 3. REQUIRED edits

1. **Prop. E (§4, §7, §8, §9).** Either replace "equivalent to Conjecture J_{≤j}" by "J^full_{≤j} ⇒ MT_j ⇒ J^dist_{≤j}
   (sandwiched)", or define J with W28's repeated-class counts and add those correlations to MT. Also make the §4
   definition of J match W28: h ∈ Z_m^{j−1}, distinct points.
2. **Lemma P wording.** "pure" means the semiprimitive condition −1 ∈ ⟨p⟩ mod m. Add that direct purity tests at
   p ≤ 127 found no accidental pure Gauss sums.
3. **TRIED_LOG / §6.** Change "for even r, Lemma P fails" to "for even r, the Baer and Kestenband window subgroups are
   flagged, and J fails there". At r = 10 some window subgroups are unflagged.
4. **Nits.**
   - "exactly when" → "whenever" (short answer).
   - Use one form of the size regime: d > CN/(q+1).
   - "exact j0 certificate" → "W28 grid-scan j0".
   - q = 27 wording.
   - "Weil" count: 8 in my extraction.

## 4. Verdict

Every proof survives. Prop. 1, Theorem SM, SM1, SM2, T0, Lemma Z and Lemma P are correct, and all numerical claims I
re-ran match exactly. They were re-run with independent code covering q = 9, 27, 81 and other prime powers.
- Prop. E overstates an equivalence: one direction needs W28's repeated-class J. This does not change any conclusion.
- The AGY check is accurate, and the class (d, m → ∞, asymptotic in q) is genuinely outside AGY Thms 1.2, 1.3 and 3.1.
- Nothing here excludes any (1..C)-set beyond the size bound.

SURVIVES AS ROUTE TO PROOF: no — Theorem SM is unconditional only where μ → ∞, i.e. in the size regime, where nothing needs proving. In the window W1, any moment theorem implies the distinct-pattern Conjecture J, for which no tool exists (Prop. E, corrected to J^full ⇒ MT ⇒ J^dist). For d = o(q) nothing is available. The class is empty at q = 27.
