# W60-torus-note, deepening pass: the final note (version 2, PDF)

Status: research memo, reviewed (review_deepen.md; required edits R1–R4 listed in the errata section below, not yet applied to `paper/torus_note.tex` or the PDF); the final note over F_q under p ∤ st(t−s), with sharpness (including p | s), stabiliser bound and Theorem P as a limiting remark, is a correct restricted-class result (one fixable gap in Prop. 11.2's consequences). Not a route to proof. Cites AGY (arXiv:2510.15332, DCC 94 (2026) 217).

## Errata after review_deepen.md (authoritative where they differ from the text below and from paper/)

- **R1 (gap in Prop. 11.2 "Consequently").** The PDF bounds only 5(j+4)t′^j e^{j−1}/√q; Cor. C's window uses
  min(e^{j0−1}, 1+Φ_{j0}(τ,e)), Thm B♭ has (1+Φ_j) and D♭ has 1+√e·τ in the logarithm, and representations with small
  t′ and large e exist (q = 81: t′ = 2, e = 8; q = 729: t′ = 5, e = 26 or 28). Repair (review_deepen.md §1, verified
  numerically): every orbit of H′ meeting S_0 contains c ∈ {g, 2g} points of S_0, g = gcd(Y′−3X′, n), so
  τ = √(n/c − 1). If c = n, S_0 is H′-invariant, e = 1 and t′ > n/6. If c ≤ n/2, τ ≥ 1 and
  t′^{j0}(1+Φ_{j0}) > (n/6)^{(j0−2)/2}·4³ ≫ κ√q; for D♭, t′(1+√e·τ) ≥ √(n/6) or = t′ > n/6. The conclusion
  (none of B, B♭, D, R*, Cor. C applies at q = 3^r) stands with this paragraph added.
- **R2.** Credit Prop. 11.1 to Bruen–Fisher (rather than "also given by the following self-contained construction")
  and state it with a non-square ν for all r ≥ 2: {y = x³} ∪ {y = νx³} ∪ V is a (1..4)-set for every r (loads at
  q = 9, 27, 81 checked), with Stab_T = H_{1,3} for even r, which closes the even-r consistency check of §1.3/§5 for
  this set (Bruen–Fisher's own even-r set unread).
- **R3.** "Odd q" in the AGY Thm 1.2 paraphrase; "for odd p" in Prop. 4.3's sharpness claim.
- **R4.** Lemma M2: "none of these contains a transposition" refers to the kernels {1, A_t, V_4}, not the quotients;
  Goursat is not needed (A ∩ B = L gives the direct product).
- **Thresholds.** The C = 4 threshold is p ≥ 4.552·10^10 (the brief's "4.55e10" is slightly too small; the PDF's
  "q ≥ 4.56·10^10 suffices" is correct).
- **Nits.** Theorem P's example at q = 27, e = 13 has H = {1, diag(−1,1,1)} (a homology of order 2: legal but
  degenerate); Theorem P's corollary needs k ≥ k0(j, η) with k ≤ (q−2)/t (fixed t, q large). Boros-type sets
  {y = ±x⁵} ∪ V at q = 125 are (1..6)-sets with min et′ = 14 > n/10 (sketch, no conflict with Cor. C).

Date: 13 December 2026. Directory: `notes/research/2026-12-13_wave60_torus_note/`. This pass adds the following; it
does not edit `note.md`, `memo.md` or `review.md`:
- `paper/torus_note.tex` and `paper/torus_note.pdf`: the deliverable, 14 pages, pdflatex;
- `deepen_scripts/` (new code, own finite-field arithmetic) and `deepen_out/`;
- this file.

Compute was about 25 minutes on one core at nice 19. TRIED_LOG id: **W60-torus-note-deep**.

Sources read: OVERVIEW.md; BARRIERS_INDEX (torus and moment rows); TRIED_LOG table of contents and the W59/W60 torus
entries; the wave-59 synthesis plan; W59-S1-torus memo, deepen §6.1 and §7, deepen2 §4.1 and §4.5; W60-torus-note note,
memo and review; W60-monodromy-check memo and review; W60-torus-small memo §2 and review; novelty_log.md AGY entries
(read only, not edited); PRIOR_ART.md (Bruen–Fisher, Béres–Illés, AGY 2022 rows). I re-fetched the AGY v2 HTML
(arXiv:2510.15332v2, 30 Sep 2026).

Labels: **solid** (complete proof in the PDF), **solid (exact certificate)**, **data**, **heuristic**, **refuted**.

## 0. Summary

The note is rewritten as a self-contained PDF over F_q, q = p^r. The only characteristic hypothesis is
**(T): p ∤ st(t−s)**. Every item of the brief is done:

| brief item | what was done | label |
|---|---|---|
| (1) E1 | κ floored to 3 significant digits and recomputed a third time (Stirling numbers, 40-digit critical points): κ(4..14) = 1.20e-3, 6.62e-4, **2.34e-4**, 6.87e-5, 9.76e-5, 3.68e-5, **1.10e-5**, 4.73e-7, 5.99e-6, 2.08e-6, 6.24e-7. New: C = 6 and C = 10 were also rounded up in version 1 (2.35e-4, 1.11e-5), and the review missed them. The C = 4 example threshold is p ≥ 4.552·10^10, so **"p ≥ 4.55e10" in the brief is slightly too small**; the PDF says q ≥ 4.56·10^10 suffices (exact κ gives 4.487·10^10). | solid (exact certificate) |
| (1) E2 | Proposition 11.1: F_3-linear proof that S_r = {y = ±x³} ∪ V is a (1..4)-set for every odd r (generic loads 1 or 4, vertex lines 3, sides 2). Sources for c(PG(2,3^r)) = 4: Bruen–Fisher 1974 Thm 12 (upper bound, all r) and Béres–Illés 1993 Állítás 2.1 / AGY arXiv:2208.13299 Rem. 3.7 (no (1..3)-set for q ≥ 5), as recorded in PRIOR_ART.md | solid (odd r, self-contained); cited (even r) |
| (1) E3 | Lemma M1 now says "inertia groups cyclic of orders 2, s(t−s), t, all prime to p". M1 step 2 says "prime to p". W1 cites this. "Primality used exactly once" is replaced by an explicit list of the uses of (T); primality of q is never used. | solid |
| (2) F_q | The whole note is written over F_q under (T). The proofs follow the monodromy-check §5.3 list of uses. Proposition 4.3 proves sharpness, including p \| s, by the discriminant: disc = c κ^a γ^b. If b is odd, all curves share L(√γ) and M2 fails. If b is even, the group lies in A_t and M1 fails. | solid |
| (3) §5.3 | Proposition 11.2: (i) every tame representation of H_{1,3}^{(e)} (all Weyl permutations, which give the forms (2,3) and (−1,2), all unit multiples and lifts) has t' > n/(3e). (ii) New: every tame representation of every cyclic subgroup of Stab_T(S_r) = {diag(a, ±a³)} has et' > n/6. The relative error is ≥ 5(j+4)n^{j−1}/(6^j√q) ≥ 1, vacuous for j ≥ 2. Two failure modes at q = 27, crediting W59 deepen §7. | solid |
| (4) Thm P | §12: the planted-line barrier (W60-torus-small), with proof and corollary. Cap-free two-sided j-th moment bounds fail for \|H\| ≲ q^{(j−2)/(j−1)}. Credited to W59 deepen2 §4.1 (Prop. L) and §4.5. | solid |
| (5) AGY | §2 rewritten: "not explicit" instead of "ineffective"; Remark 3.3 quoted (p ∤ d−1, nonsingular curves only); re-checked against v2. The curves y^s z^{t−s} = κx^t are singular at a vertex for every t ≥ 3, so Remark 3.3 never covers them. | — |

## 1. New mathematics in this pass

### 1.1 Sharpness of (T) (Proposition 4.3) — solid

Swan's formula (checked with sympy for all 27 coprime pairs with t ≤ 9, `swan_check.py`):

  disc_a(A a^t + B a^s + C) = (−1)^{t(t−1)/2} A^{t−s−1} C^{s−1} [t^t A^s C^{t−s} − (−1)^t (t−s)^{t−s} s^s B^t].

s, t and t−s are pairwise coprime, so p divides exactly one of them, and one bracket term vanishes. So
disc P_κ = c κ^{a0} γ^{b0}, with c ≠ 0 in F_p.
- **b0 odd:** L(√disc) = L(√γ) for every κ. Two curves have equal signs, so their group lies in an index-2 subgroup of S_t², and M2 fails.
- **b0 even:** the group lies in A_t, and M1 fails.

The parities are listed in `deepen_out/disc_sharpness.txt` (Part A, all coprime t ≤ 8, p ∈ {2,3,5,7}). Examples:
- (1,3), p = 3: κγ³ (odd);
- (3,4), p = 3, the case p | s: −κ⁹γ³ (odd);
- (2,5), p = 3: −κ¹²γ⁸ (even);
- (1,6), p = 3: even;
- (1,5), p = 5: odd.

Independent check by distinct-degree factorisation (Part B, data), over F_{3^4}, F_{3^5} and F_{5^3}, 11 pairs:
- every odd-b0 case ((1,3), (1,4), (3,4) in characteristic 3; (1,5), (2,5), (5,6) in characteristic 5) has a sign product that is constant (−1) in γ, while the single signs vary;
- every even-b0 case ((2,5), (3,5), (1,6) in characteristic 3) has a constant single sign.

This completes the monodromy-check review edit 1 (p | s was missing, and the label was solid in one place and data in another).

### 1.2 Representations of the stabiliser (Proposition 11.2) — solid

Proof idea. Write A = s', B = t'−s'. For tame representations the difference triples give yA ≡ xB modulo m (or
modulo m/2 for the stabiliser), with distinct labels x, y ∈ {1, 2, −3}. If t' ≤ m/3 (resp. m/6), this is an
equality of integers, which forces (A, B) ∝ (1,2) or (2,1), and then 3 | t'. Weyl permutations, unit multiples and
lifts are all covered, because only the multiset of differences is used.

Enumeration (`reps.py`, data):

| q | least tame width of H_{1,3} | n/3 | min e·t' over cyclic K ≤ Stab_T(S_r) | n/6 |
|---|---|---|---|---|
| 27 | 11 | 8.67 | 5 (rep (4,5) = permuted H_{1,5}) | 4.33 |
| 81 | 29 | 26.7 | 14 | 13.3 |
| 243 | 83 | 80.7 | 41 | 40.3 |
| 729 | 250 | 242.7 | 122 | 121.3 |
| 2187 | 731 | 728.7 | (not run) | 364.3 |

Part (i) holds for every e | n at q = 9, …, 2187. The bound in (ii) is nearly sharp.

New observation: the q = 27 set S_3 is invariant under a conjugate of H_{1,5}, via the representation (4,5). This
explains why H_{1,5} gives a (1..4)-set at q = 27 with the same load law.

### 1.3 Consistency check, which is new

The F_q version of Corollary C does apply at q = 3^r to tame groups. So it would contradict c(PG(2,3^r)) = 4 if some
tame torus group fixing a known witness fell in the window. Proposition 11.2(ii) proves that none does, for any
cyclic subgroup of the stabiliser of S_r. For example, H_{1,5} reaches the C = 4 window only at q ≥ 2.7·10^11
(r ≥ 24), and the H_{1,5} set already leaves lines empty at q = 243.

Proposition 11.2 does not cover the even-r Bruen–Fisher sets, which were not constructed here. Whether their torus
stabilisers have small tame representations was not checked. This is the one remaining consistency check (see §5).

## 2. Numbers (data, own code in `deepen_scripts/`)

- **E2** (`e2_check.py`, brute force over all lines):
  - q = 27: loads {1:468, 2:3, 3:78, 4:208}.
  - q = 243: {1:39204, 2:3, 3:726, 4:19360}.
  - q = 2187: generic law {1:3187188, 4:1591408}.
  - Even r: q = 9 has 16 empty lines, q = 81 has 1440.
  - The F_3-linear root-count prediction holds for every (α, β) at r = 1..5 and 7.
- **Theorem B over F_q with p < t** (`moments_q.py`): q = 3^7 with (1,5), (2,7), (4,5); q = 5^4 with (3,7), (1,3), (2,3); q = 7^3 with (3,8), (1,9); e ≤ 6; whole, half and thin profiles. The maximal √q|M_j/μ^j − 1|/t^j is 0.018, against a proved constant ≥ 25.
- **Tame monodromy with p < t** (`disc_sharpness.py`, Part C): the joint cycle-type law of two curves against S_t × S_t has TV / random-sample TV of
  - 0.87 for (1,5) over F_729;
  - 1.26 for (2,7) over F_729;
  - 1.03 for (3,7) over F_625;
  - 0.99 for (3,8) over F_343.

  The sign correlation is ≤ 0.006 in absolute value.
- **Theorem P** (`planted_check.py`): M_j ≥ m(k)_j/n² in all 30 checks (q = 9, 27, 211, 1009). The bound is attained exactly at q = 9 and at q = 27, e = 13 (M_4/μ⁴ = 65.675).
- **Constants** (`constants_check.py`): the κ table above. P1 (pass K) is ≤ the printed P1 for every C. Theorem D at L = 80: 6.803. Theorem D♭: 7.496 < 7.92.

## 3. Referee pass

I re-derived the following line by line against the sources:
- M1 steps 1–6 over F_q;
- M2, W1–W4, N;
- B, B♭, C, D, R*;
- Propositions 4.3, 11.1, 11.2 and Theorem P.

Corrections made during the pass:
1. A wrong sentence about AGY Remark 3.3 was rewritten. The curves are singular for t ≥ 3 in every characteristic, not only for p ≤ t.
2. Theorem D now states q ≥ (2J+3)².
3. "Cyclic" was added in the abstract claim about the stabiliser.

**An independent referee pass on the PDF is still required and has not been done here.** Points for the referee:
- the strictness |y|A + |x|B < 3t' in Prop. 11.2;
- the use of Swan's formula with monomial coefficients;
- that Lemma W (W3)/(W4) need nothing beyond (T) over F_q;
- the citations for c(PG(2,3^r)) = 4 with even r. Bruen–Fisher Thm 12 and Béres–Illés are cited as recorded in PRIOR_ART.md, and were not re-read in this pass.

## 4. How this plugs into the chain, and the step that fails at q = 27

Chain: (S2 conjecture) bounded loads ⇒ Hamming-close to an H-invariant set, H ∈ K; (S1) no such set has bounded loads ⇒ NO.

- **What this note supplies.** The S1 link for the split-torus part of K, with explicit constants:
  - Theorem R*, tolerance δ(C) = ξ/(C(C+1));
  - window t^{j0}e^{j0−1} ≤ κ(C)√q/2.

  It now holds over all F_q with (T), not only over primes.
- **What it does not supply.** The S2 conjecture (S2-AI / RB / X_C) is untouched, and it is equivalent to NO_C (wave 59).
- **Step that fails at q = 27.** There are two modes.
  - (I) H_{1,3}: (T) fails (t = 3 = p). Then disc = κγ³, the curves share the resolvent F̄_3(√γ), and **Lemma M2 fails** (M1 step 2 loses its finite branch point). Every tame representation of every cyclic stabiliser subgroup has et' > n/6, so no theorem applies.
  - (II) H_{1,5}: tame, so M1, M2, W, N and B hold over F_27. **Only the quantitative threshold fails** (q = 27 < (2j+3)², error factor 842 at j = 3; Corollary C needs q ≳ 2.7·10^11).
  - (III) H_{2,5}: b0 even, so M1 fails.

  The minimal width 3 of H_{1,3} is also below j0(4) = 4. At primes, that width is handled by W59 Theorem F (LP, not in the note), which uses M2 for pairs of cubics (M_4 = μ⁴ − μ = 14 for two whole cubics, against 8 at q = 3^r).

## 5. Honest assessment

- The note is a complete, correct-as-far-as-checked restricted-class result: torus-invariant or near-invariant sets with unbounded index or width, over F_q with (T).
- The F_q extension is now solid, and its sharpness is proved.
- The planted-line barrier shows that the cap-free moment method cannot go below |H| ≈ q^{(j−2)/(j−1)}.
- Nothing here bounds c(PG(2,p)) for general sets.
- Remaining check: torus stabilisers of the even-r Bruen–Fisher sets and of the Boros sets, against the F_q window. Corollary C is a theorem, so a conflict would reveal an error. This should be checked before submission.
- Publication estimate for the restricted note: about 40–45%. The F_q generality and the sharpness statement make it more natural.
- Route to proof: about 1%, unchanged.

## 6. Labels and novelty

- **Solid:**
  - Props. A, 4.3, 11.1, 11.2;
  - Lemmas M1, M2, W, N over F_q;
  - Theorems B, B♭, D, R*, P;
  - Corollary C.
- **Solid (exact certificate):** Prop. J and the constants.
- **Data:** §2.
- **Heuristic:** none.
- **Not found in the repo / literature read:**
  - Prop. 4.3 in this two-case form, for this family;
  - Prop. 11.2(ii), the stabiliser bound et' > n/6;
  - the observation that S_3 is invariant under a conjugate of H_{1,5};
  - the F_q statements of Corollary C, Theorem D and Theorem R*.
- **Not new:**
  - Prop. 11.1 is the two-graph family (W25, W33; Bruen–Fisher type). The F_3-linear proof is short, but it is likely folklore.
  - The q = 3^r mechanism is W59 deepen §7.
  - Theorem P is W60-torus-small.
  - M1 is classical in substance (Cohen 1980).

## AGY check (for novelty_log.md)

Source: arXiv:2510.15332v2 (30 Sep 2026), HTML re-fetched on 13 December 2026. Re-read:
- Thms 1.2, 1.3 (with the definition of ℓ(q)), 1.4 and 3.1;
- Entin's Thm 3.2, error q²(1 + O_{d̃}(q^{−1/2}));
- Remark 3.3, in full: "The hypothesis p > d in Theorem 1.3 ensures that the component curves are reflexive. This condition p > d can be relaxed for families of nonsingular curves. By a result of Pardini, a nonsingular curve of degree d is nonreflexive only if d ≡ 1 (mod p). Thus, the weaker condition p ∤ (d−1) is sufficient … The conclusion of Theorem 1.3 therefore holds if each curve C_i is nonsingular and its degree d_i satisfies p ∤ (d_i−1)."

Constants: Thm 3.1 holds "for q sufficiently large with respect to d̃", with **no explicit threshold**. I therefore use "not explicit", not "ineffective".

What the note claims beyond AGY:
1. e → ∞ with unboundedly many curves met, or t → ∞. The total degree is unbounded, AGY's statements do not apply, and the skew-line proportion Π 1/d_i of their proof tends to 0.
2. All constants explicit: κ(C), P1(C), δ(C), q ≥ e^80.
3. The characteristic condition p ∤ st(t−s), which is weaker than p > t, for curves that are **singular** for t ≥ 3. AGY's Remark 3.3 relaxation (p ∤ d−1) covers only nonsingular curves, so it does not reach this family. Proposition 4.3 shows the condition is sharp for the monodromy.
4. Moment, robust (Hamming) and planted-line statements. AGY has no torus, invariance or moment statement.

The case e and t both bounded is AGY Thm 3.1 (with p > t) and is explicitly not claimed. AGY is cited in §2 and the
references of the PDF.

## TRIED_LOG entry draft

```
### W60-torus-note-deep — Final torus note (v2, PDF): F_q under p not dividing st(t-s), sharpness, stabiliser bound
- **Wave / dir:** wave 60, notes/research/2026-12-13_wave60_torus_note (paper/torus_note.pdf, deepen.md,
  deepen_scripts/, deepen_out/)
- **Direction:** NO (structured class, Strategy 1), final restricted-class write-up
- **Method & exact parameters:** rewrite over F_q with hypothesis (T) p | st(t-s) excluded; E1 kappa floored
  (third recomputation, Stirling + 40-digit critical points); E2 F_3-linear proof for S_r = {y=+-x^3} u V, r odd;
  E3 tameness wording; sharpness via Swan's trinomial discriminant (disc = c kappa^a gamma^b; b odd: shared
  sqrt(gamma), M2 fails; b even: A_t, M1 fails; covers p | s); stabiliser representation bound (difference-triple
  argument); Theorem P limiting remark. Own GF(p^r) code: DDF Frobenius signs (11 pairs, q = 81..243, 125),
  tame p < t monodromy and moments (q = 3^6, 3^7, 5^4, 7^3), all-line loads q = 3..243 and generic q = 2187,
  representation enumeration q = 9..2187, planted sets q = 9, 27, 211, 1009.
- **Outcome:** Solid: M1/M2/W/N/B/B-flat/C/D/R* over F_q under (T); sharpness of (T) incl. p | s; Prop. E2;
  H_{1,3}^{(e)} tame width > n/(3e); every cyclic K <= Stab_T(S_r) has tame e t' > n/6 (data: 5, 14, 41, 122 vs
  4.3, 13.3, 40.3, 121.3 at q = 27..729), so no theorem touches the 3^r witnesses. kappa floors 1.20e-3, 6.62e-4,
  2.34e-4, 6.87e-5, 9.76e-5, 3.68e-5, 1.10e-5, 4.73e-7, 5.99e-6, 2.08e-6, 6.24e-7 (C = 6, 10 also corrected);
  C = 4 example threshold q >= 4.552e10. Theorem B over F_q, p < t: normalised error <= 0.018. q = 27 S_3 is also
  H_{1,5}-conjugate-invariant (rep (4,5)).
- **Why it stopped:** finished (writing target). Independent referee pass on the PDF still to be done.
- **Untried variants:** torus stabilisers of even-r Bruen-Fisher and Boros sets vs the F_q window (consistency);
  width t <= 3 LP (W59 Thm F) over F_q; Hypothesis SR in [q^{2/3}, q^{5/6}].
```

## Files

- `paper/torus_note.tex`, `paper/torus_note.pdf`: the note (version 2). Build: `pdflatex torus_note.tex`, run twice.
- `deepen_scripts/ff.py`, `polyff.py`: GF(p^r) arithmetic and distinct-degree factorisation.
- `deepen_scripts/disc_sharpness.py` → `deepen_out/disc_sharpness.txt`; `swan_check.py` → `swan_check.txt`.
- `deepen_scripts/reps.py` → `deepen_out/reps.txt`; `e2_check.py` → `e2_check.txt`.
- `deepen_scripts/moments_q.py` → `moments_q.txt`; `planted_check.py` → `planted_check.txt`.
- `deepen_scripts/constants_check.py ../out` → `deepen_out/constants_check.txt`.

Run everything from `deepen_scripts/`.
