# W60-S1-torus-extend: publishable restricted-class form, and the index loss in Theorem B

Status: research memo, reviewed (review_deepen2.md; required edits 1–4 applied); B♭ (index loss e^{(j−2)/2}τ^j) and C♭ solid for the restricted class, not a route to proof. Recorded as wave-59 second-round entry W59b-S1-torus-extend. Cites AGY (arXiv:2510.15332, DCC 94 (2026) 217); bounded e, t is AGY's.

Date: 13 December 2026. Directory: `notes/research/2026-12-13_wave59_s1_torus_invariant/` (extends `memo.md` and
`deepen.md`; answers `review_deepen.md` and the second-round brief in
`notes/research/2026-12-13_wave59_synthesis/plan.md` §4.1). TRIED_LOG id: **W60-S1-torus-extend**.
Scope: point sets of PG(2,p), p prime, invariant (or nearly invariant) under a subgroup of the split torus.
**Restricted-class results only. Nothing here bounds c(PG(2,p)) for general sets.**
Compute: under 2 minutes on one core at nice 19. Scripts: `scripts/deepen2_*.py` (run from `scripts/`); outputs
`out/deepen2_*.txt`.
Labels: **solid** = complete proof here or in deepen.md, outside inputs quoted with references; **solid (numerical
certificate)**; **sketch**; **heuristic**; **data**.

Literature read: Asgarli–Ghioca–Yip, *Blocking sets from a union of plane curves*, arXiv:2510.15332 (v2,
30 Sep 2026), Des. Codes Cryptogr. 94 (2026), Paper 217 ("AGY" below). The v2 HTML was fetched again on 2026-12-13
and Thms 1.2, 1.3, 1.4, 3.1, Thm 3.2 (Entin), eqs. (3.1)–(3.2), Remark 3.3, §5 (Thm 5.1, Remarks 5.2–5.3,
Question 5.4) were read in full. Repo: memo.md, deepen.md, review.md, review_deepen.md here; plan.md (wave-59
synthesis); S2-conjecture memo §5 (Lemma R, R2, Theorem CH); `novelty_log.md`.

Notation as in deepen.md: n = p − 1; D_e = (F_p^*)^e; H_{s,t} = {diag(a^s, a^t, 1)} (1 ≤ s < t, gcd(s,t) = 1);
H = H_{s,t}^{(e)} its subgroup of index e (image of D_e); V = the three vertices; generic line = y = αx + β with
αβ ≠ 0; M_j(S) = mean of (|ℓ ∩ S|)_j over the n² generic lines; ℯ = 2.718…, e = the index. Curves and profiles are
indexed as in §3.2 below (this replaces the "base point (1, c)" notation of deepen.md).

## 0. Results

| # | statement | label | relation to AGY |
|---|---|---|---|
| A | AGY re-read (v2, today). Thms 1.2, 1.3, 1.4, 3.1 as recorded; 0 hits for torus, Singer, subgroup, invariant, cyclic, moment, coset. AGY §5 uses a pencil of vertical translates y = x^d − α (unipotent symmetry, not torus) | data | — |
| F1–F4 | the review's required fixes, written out (§3): M_4 coefficient 3μm_3 (sympy-checked, plus the t = 3 formulas); canonical base points (κ^u, κ^v), sv − tu = 1, curves indexed by κ ∈ F_p^*; Theorem F residual closed by Lemma M2 + Lemma W (density 1/27 + O(p^{−1/2})) or by the *proof* of AGY Thm 3.1; memo Theorem D reads (t−1)/ℯ² | solid | residual = AGY's class, cited |
| L | **sharpness of the triangle-inequality method**: for profiles with one H-orbit per curve, Σ_{curve seqs}Σ_{m⃗≠0}Π\|B̂\| = (e^{j−1} − 1)μ^j exactly. Any gain there needs cancellation between the character sums T(c⃗, m⃗) | solid | — |
| B♭ | **refined Theorem B**: \|M_j − μ^j\| ≤ 5(j+4) t^j (1 + Φ_j) μ^j p^{−1/2}, with Φ_j = Σ_{q=2}^{j} C(j,q) e^{(q−2)/2} τ^q ≤ e^{−1}(1 + √e τ)^j, and τ := Σ_c √(β_c(1−β_c)) / μ ∈ [0, √e]. Loss e^{(j−2)/2}τ^j instead of e^{j−1} | **solid** | not found in the repo / literature read; claimed only where e → ∞ with unboundedly many curves met, or t → ∞ |
| C♭ | if every curve met carries a fraction β_c ≥ e^{−a} of its classes (0 ≤ a ≤ 1), then τ ≤ e^{a/2}, and for C ≤ 7, t ≥ 4: no invariant (1..C)-set when 12 t⁴ e^{1+2a} ≤ p^{1/2−ε}. **a = 1/4 gives \|H\| ≥ p^{2/3+ε}·t^{8/3}**; a = 1 is the old window \|H\| ≥ p^{5/6} | **solid** | a = 0 with t and the number of curves bounded is AGY (Thm 3.1 + subsets); the rest is not |
| D♭, F♭, R*♭ | Theorems D, F, R* of deepen.md with e replaced by (1 + √e τ) (D) or e^{j−1} by 1 + Φ_j (F, R*) | solid (R*♭: solid with the window checked on the Lemma R rounding) | as B♭ |
| SR | **Hypothesis SR_j** (square-root discrepancy of class-tuple counts) ⇒ loss e^{(j−1)/2} for **every** profile, hence \|H\| ≥ p^{2/3+ε} at C ≤ 7 for all invariant sets with t ≥ 4 | implication **solid**, hypothesis **heuristic** | — |
| SR-data | p = 1009, 2521, 4201; (s,t) ∈ {(1,3), (1,4), (2,5)}; j = 3, 4; e up to 63: Var/mean of the class-tuple counts 0.56–2.42 (control 0.88–3.61), max deviation 1.0–8.3 √mean (per (p, s, t, j, e): average over 20 tuples of the max; a single tuple can reach ≈ 10), against a pointwise Weil scale of 378–289 392 √mean | data | — |
| Q | q = 27: the H_{1,3}, H_{1,5} two-curve (1..4)-sets have e = 1, τ = 0, so B♭ = B there; the bound 5(j+4)t^jμ^j/√27 is ≥ 1455 at j = 3 (vacuous); M_3 = 7.385 ≠ μ³ = 8, M_4 = 7.385 ≠ 16 | data (exact) | AGY's p > d fails at q = 27 |

**Answer to goal (2).** The loss e^{j−1} is lowered rigorously to e^{(j−2)/2}τ^j by applying Parseval on the e coset
characters to the two "free" positions of the constrained character sum (§4.2). When τ is bounded (thick profiles)
this beats the target e^{(j−1)/2}. When τ ≍ √e (one H-orbit per curve) nothing is gained, and Proposition L shows
that no argument which bounds each character sum separately can gain there. For those profiles e^{(j−1)/2} is
reduced to Hypothesis SR, which the data support at every tested size; SR is not proved.

## 1. AGY re-checked today (arXiv:2510.15332 v2)

Fetched again on 2026-12-13: abstract page (v1 and v2 listed, no v3) and the v2 HTML. Statements, with hypotheses:

- **Thm 1.2.** q odd prime power. There is an absolute c₀ > 0 such that no blocking set of PG(2,q) is a union of fewer
  than c₀ log q geometrically irreducible conics. (q odd is necessary: Illés–Szőnyi–Wettl, q = 2^r.)
- **Thm 1.3.** d ≥ 3; ℓ(q) = least ℓ such that a union of ℓ curves with degrees in {2, …, d} blocks. For q ranging
  over prime powers of characteristic p > d, ℓ(q) → ∞. No rate. p > d is sharp (Bruen–Fisher cubics at q = 3^r,
  c ≤ 5; Boros, two degree-p curves plus a point, c ≤ p + 2).
- **Thm 3.1.** C of total degree d̃ over F_q, every geometrically irreducible component of degree ≥ 2 and reflexive
  ⇒ C(F_q) is not blocking for q large in terms of d̃. The statement has no parity hypothesis; §3 opens with
  "Throughout the section, we assume that q is odd". Every geometrically irreducible curve of degree d < p is reflexive (AGY, citing [17, p. 5]);
  Remark 3.3: for nonsingular curves p ∤ d − 1 suffices (Pardini).
- **Proof of Thm 3.1.** Entin's Chebotarev theorem (Thm 3.2) gives, for the class of full cycles in
  S_{d_1} × ⋯ × S_{d_m}, (Π 1/d_i) q² (1 + O_{d̃}(q^{−1/2})) skew transversal lines (3.1); with the non-geometrically
  irreducible components, (3.2) gives a positive proportion of skew lines. Ineffective in d̃, and the proportion
  Π 1/d_i tends to 0 when the number of components grows.
- **Thm 1.4.** d ≥ 3: about c_d log q curves of degree d do block (c_d = 4 − o(1) randomly, §4; O(d) explicitly, §5).
- **§5.** The explicit family is the pencil C_α: y z^{d−1} = x^d − α z^d, i.e. vertical translates y = x^d − α of one
  curve (symmetry: the unipotent group of translations y ↦ y + const, not a torus). Remark 5.3 uses d′-th power
  residues (d′ = gcd(d, q−1)) to show that this pencil needs ≥ c_{d′} log q members. Question 5.4 asks for the least
  number of members of the pencil that block.
- Text search of the v2 HTML (math stripped of annotations): **0** hits each for torus, Singer, subgroup, invariant,
  cyclic, moment, coset.

## 2. Comparison with AGY (precise)

| | AGY | this note (and deepen.md) |
|---|---|---|
| sets | C(F_q) for a union of curves; Thm 3.1: bounded total degree; Thm 1.2/1.3: bounded number of curves of bounded degree | S ⊂ PG(2,p) invariant (or Hamming-close to invariant) under H = H_{s,t}^{(e)} |
| geometry | arbitrary reflexive curves | S ⊂ V ∪ sides ∪ (union of curves y^s = κ x^t); S ∩ sides ⊂ V when (p−1)/(et) > C. S meets up to ≍ Ce curves of degree t, and need not contain any of them |
| field | q any (Thm 3.1, q odd standing), char p > d (Thm 1.3) | p prime, p > t |
| conclusion | "not blocking" for q ≥ q₀(d̃), ineffective | no (1..C)-set: S is not blocking or has a line with > C points; explicit error terms (Theorems B♭, D♭) |
| uses the bounded cap C? | no | yes. AGY Thm 1.4 shows that unboundedly many curves of bounded degree can block in general (their family is the translate pencil x^d − α, not torus orbits); whether ≍ log p whole torus curves y^s = κx^t can block is not known from AGY (softened after review_deepen2.md) |

**Case split.**
1. *e and t both bounded.* S ⊂ V ∪ (≤ Ce + 3 reflexive curves of degree t, p > t). This is AGY's class: Thm 3.1
   (and Thm 1.3), applied to the union W of the curves met, gives a non-blocking W(F_p) ∪ V, and every subset of a
   non-blocking set is non-blocking. **Not claimed here.** (W28 Cor. K*e is the effective version; not new either.)
2. *t bounded, e unbounded, every curve met filled to a fraction ≥ θ (θ fixed).* S meets ≤ μ/θ ≤ C/θ curves, so
   again S ⊂ W ∪ V with W of bounded total degree: **AGY's class through subset monotonicity. Not claimed.** The case
   a = 0 of Corollary C♭ falls here when t is bounded; it is listed only as an effective form.
   The vertex (1:0:0) is not on W; to keep V, use the positive proportion of skew lines from the *proof* of
   Thm 3.1 (Entin), or Lemma M2, not the bare statement (which gives one skew line) (review_deepen2.md, edit 4).
3. *e → ∞ and S meets unboundedly many curves* (e.g. β_c ≥ e^{−a} with a > 0 allows ≍ e^a μ curves), or *t → ∞*.
   AGY's statements do not apply (unbounded total degree), and the proof of Thm 3.1 gives the proportion
   Π 1/d_i → 0. **This is the only case claimed** (not found in the repo / literature read), asymptotically in p prime.

The single place where AGY's class appears inside an argument (Theorem F, t = 3, C = 7: three whole cubics) is
closed by Lemma M2 + Lemma W (§3.3), or equivalently by the proof of AGY Thm 3.1. In both readings AGY is cited.

## 3. The required fixes of review_deepen.md (written out; at recording time they were also applied in place in
## memo.md and deepen.md)

### 3.1 (F1) Profile moment formulas, t = 2 and t = 3

λ_k := [x^k] log e_t(x), e_t(x) = Σ_{i≤t} x^i/i!. `scripts/deepen2_lambda_check.py` (sympy) gives
t = 2: λ_3 = −1/6, λ_4 = 1/8, λ_5 = −1/20; t = 3: λ_4 = −1/24, λ_5 = 1/30, λ_6 = −1/72. With P_k = Σ_c β_c^k = μ m_{k−1}:

- t = 2: M_3 = μ³ − μ m_2; **M_4 = μ⁴ − 4μ² m_2 + 3μ m_3 + Δ_4**, Δ_4 ∈ [−3μ² m_2, 3μ² m_1] (deepen.md §6.1 wrote
  6μm_3). Check: three whole conics, E[(X)_4] = 54 = 81 − 36 + 9 (the "6" version gives 63); measured 55.43 at
  p = 1009 and 53.96 at p = 2017 (review_deepen.md).
- t = 3: M_4 = μ⁴ − μ m_3; M_5 = μ⁵ − 5μ² m_3 + 4μ m_4;
  M_6 = μ⁶ − 15μ³ m_3 + 24μ² m_4 − 10μ m_5 + Δ_6, Δ_6 ∈ [−10μ² m_4, 10μ² m_3].

The LP script of deepen.md builds the series from sympy's log e_t, so Theorem F is unaffected.

### 3.2 (F2) General base points: curves indexed by κ ∈ F_p^*

The map κ̃: T → F_p^*, (x, y) ↦ y^s/x^t, is a surjective homomorphism of the torus T ≅ (F_p^*)² with kernel H_{s,t}
(|H_{s,t}| = n since gcd(s,t) = 1, and κ̃ is onto because gcd(s,t) = 1). So the H_{s,t}-orbits on torus points
are exactly the n curves C_κ = {y^s = κ x^t}, κ ∈ F_p^*. Fix integers u, v with **sv − tu = 1**; the **canonical
base point** of C_κ is (κ^u, κ^v), and a ↦ (κ^u a^s, κ^v a^t) is a bijection F_p^* → C_κ. The class of a point is
[a] ∈ Z_e = F_p^*/D_e; profiles B_κ ⊂ Z_e and β_κ = |B_κ|/e are defined with this parametrisation.

Replacement for deepen.md §2 (Lemma M1) and §3: the line ℓ_0(γ) meets C_κ at the roots of

  P_κ(a) = κ^v a^t − γ^{v′} κ^u a^s − γ^{u′}.

Put a = λY with λ^s = γ^{u′−v′}κ^{−u}, divide by γ^{u′}: σY^t − Y^s − 1 with σ = κ^v λ^t γ^{−u′}, and
σ^s = κ^{vs} γ^{t(u′−v′)} κ^{−tu} γ^{−su′} = κ^{sv−tu} γ^{u′(t−s)−v′t} = **κγ**. So every step of Lemmas M1, M2, W, N
holds verbatim with c^s replaced by κ: branch point γ_κ* = w*/κ (distinct curves have distinct κ, hence distinct
branch points), and in Lemma N the product of the t roots of P_κ is (−1)^{t+1}γ^{u′}/κ^v, so the degenerate
character at j = 2t is the constant (κ′/κ)^{va}. Nothing requires κ to be an s-th power. This is memo.md (B0) made
canonical; for s = 1 it is the old base point (1, κ). The numerics of §5 use these base points for s = 2.

### 3.3 (F3) Theorem F residual (t = 3, C = 7): c·p² empty lines

Setting: S_0 is within o(p) points of W = C_{κ1} ∪ C_{κ2} ∪ C_{κ3} (three whole cubics, distinct κ), and S ∩ sides ⊂ V.
**Claim (solid).** The proportion of generic lines meeting no point of W is 1/27 + O(13 · 216 · 64 · p^{−1/2}).
*Proof.* For a generic line let F_i ∈ {0, 1, 2, 3} be the number of points on C_{κi}. For an integer 0 ≤ F ≤ 3,
1[F = 0] = Σ_{i=0}^{3} (−1)^i C(F, i). Hence 1[F_1 = F_2 = F_3 = 0] = Σ_{i⃗ ∈ {0..3}³} (−1)^{|i⃗|} Π_l C(F_l, i_l).
The average of Π_l C(F_l, i_l) over generic lines is (Π_l i_l!)^{−1} times the mixed factorial moment for the curve
sequence with j_{κl} = i_l ≤ 3 = t, which by Lemma W (W4) and Lemma M2 (group S_3³) equals
(Π i_l!)^{−1}(1 + O((j+4)·D·p^{−1/2})), D = Π (3)_{i_l} ≤ 216, j ≤ 9. Summing the 64 terms:
Π_l (Σ_{i≤3} (−1)^i/i!) = (1/3)³ = 1/27. ∎
The o(p) points of S_0 \ W lie on o(p²) lines, and removing points only lowers loads, so for p large some generic
line misses S. Equivalently: the *proof* of AGY Thm 3.1 (Entin's Thm 3.2, eqs. (3.1)–(3.2)) gives the same
(1/27)p²(1 + O(p^{−1/2})) full-cycle lines; the *statement* of Thm 3.1 gives only one empty line and does not
suffice. Measured: 0.036 at p = 2521 (deepen.md §8).

### 3.4 (F4) Smaller errata

- memo.md, Theorem D (table and text): read **(t − 1)/ℯ²** (deepen.md §4 proves (t − 1)/ℯ²; (t − 2)/ℯ² was weaker,
  not wrong).
- deepen.md §9, last sentence: read "Its analogue over q = 3^r fails for the two-graph family (H_{1,3}), where
  p > t is violated; the lemma is asymptotic in p prime and says nothing at q = 27."
- deepen.md §7 table: at q = 27, −1 is a non-square, so the column "{y² = ±νx⁵}, ν non-square" is the same set as
  the column c = ±1.

## 4. The index loss: from e^{j−1} to e^{(j−2)/2}τ^j, and where it stops

### 4.1 Anatomy of e^{j−1}

From deepen.md §3.1: M_j = n^{−1} Σ_{c⃗} Σ_{m⃗ : Σm_l ≡ 0} Π_l B̂_{c_l}(χ^{m_l}) T(c⃗, m⃗), with |T| ≤ (j+4)t^j√p for
m⃗ ≢ 0 (j ≤ t, Lemmas W, N). The proof of Theorem B bounds the error by max|T| · W_j, where

  W_j := Σ_{c⃗} Σ_{m⃗ ≠ 0, Σm = 0} Π_l |B̂_{c_l}(m_l)| = (ν^{*j})(0) − μ^j,  ν(m) := Σ_c |B̂_c(m)|  (convolution on Z_e),

and then uses W_j ≤ e^{j−1}μ^j.

**Proposition L (solid).** If every curve met carries exactly one class (β_c = 1/e, eμ curves), then ν ≡ μ on Z_e
and W_j = (e^{j−1} − 1)μ^j exactly.
*Proof.* |B̂_c(m)| = 1/e for every m, so ν(m) = (eμ)/e = μ, and ν^{*j}(0) = e^{j−1}μ^j. ∎
Check (`out/deepen2_bflat_check.txt`): e = 12, 3e single-class curves, j = 3: W = 3861 = (144 − 1)·27.
So for these profiles the bound max|T|·W_j cannot be improved: a better exponent must come from cancellation among
the T(c⃗, m⃗) themselves.

### 4.2 Theorem B♭ (orthogonality over the coset characters)

**Lemma C (solid).** For each curve sequence c⃗ (j ≥ 2), with σ_c := (β_c(1 − β_c))^{1/2},

  Σ_{m⃗ ≠ 0, Σm = 0} Π_l |B̂_{c_l}(m_l)| ≤ Σ_{Q ⊂ [j], |Q| ≥ 2} e^{(|Q|−2)/2} Π_{l∉Q} β_{c_l} Π_{l∈Q} σ_{c_l}.

*Proof.* Let Q be the set of l with m_l ≠ 0; |Q| ≥ 2 because Σm = 0 and m⃗ ≠ 0. Positions outside Q contribute
B̂_c(0) = β_c. On Q, write B̂′_c for B̂_c restricted to nonzero characters: by Parseval on Z_e,
‖B̂′_c‖_2² = β_c − β_c² = σ_c², and by Cauchy–Schwarz over the e − 1 nonzero characters, ‖B̂′_c‖_1 ≤ √e σ_c.
Sum over the |Q| − 2 first positions of Q freely (ℓ¹ norms), then over the second-to-last position; the last one is
determined by Σm = 0, and Cauchy–Schwarz gives Σ_m |B̂′_a(m)||B̂′_b(−m − r)| ≤ σ_a σ_b for every r. ∎

Summing over c⃗ (each position independently): Σ_{c⃗} Π_{l∉Q}β_{c_l}Π_{l∈Q}σ_{c_l} = μ^{j−|Q|}(Σ_cσ_c)^{|Q|}.
Define the **spread** τ := Σ_c σ_c / μ. Then τ ≤ Σ_c √β_c / μ ≤ (N/μ)^{1/2} ≤ √e (N = number of curves met,
N ≤ eμ), τ = 0 iff every curve met is whole, and

  W_j ≤ μ^j Φ_j(τ, e),  Φ_j := Σ_{q=2}^{j} C(j, q) e^{(q−2)/2} τ^q ≤ e^{−1}(1 + √e τ)^j.

**Theorem B♭ (solid).** p > t prime, e | p − 1, S_0 an H_{s,t}^{(e)}-invariant set of torus points, μ = |S_0|/n,
1 ≤ j ≤ t, p ≥ (2j+3)². Then

  |M_j(S_0) − μ^j| ≤ 5(j+4) t^j (1 + Φ_j(τ, e)) μ^j p^{−1/2}   (and also ≤ 5(j+4)t^je^{j−1}μ^jp^{−1/2}, Theorem B).

*Proof.* As Theorem B (deepen.md §3.4), with W_j bounded by Lemma C: the total error is
≤ μ^j[(j+4)t^j√p(1 + Φ_j) + 1]/(p − 1) ≤ 5(j+4)t^j(1 + Φ_j)μ^j p^{−1/2}. ∎

The same replacement (e^{j−1}μ^j → Φ_jμ^j) is valid in Proposition B+ for t < j ≤ 2t (the non-degenerate
characters are bounded the same way; the degenerate ones at j = 2t form Δ_{2t} and are not touched).

Size of Φ_j: for τ ≤ e^{−1/2}, Φ_j ≤ 2^j/e (no loss at all); for 1 ≤ τ ≤ √e the top term dominates,
Φ_j ≤ 2^j e^{(j−2)/2}τ^j; at τ = √e it is ≍ e^{j−1}, as Proposition L requires. Numerically (`out/deepen2_bflat_check.txt`,
exact W_j by convolution) the bound μ^jΦ_j is within a factor 1.0–2.2 of the true W_j (corrected after review_deepen2.md: the output gives
refined/exact from 1.01 to 2.13) for all tested profiles (single-class,
random density 1/2, thick, mixed; e = 12, 36, 101; j = 3, 4), while e^{j−1}μ^j overshoots by up to 4.5·10⁵ for thick
profiles.

### 4.3 Consequences (windows)

**Corollary C♭ (solid).** Fix C ≤ 14, j0 = j0(C), ε > 0. For p ≥ p0(C, ε), no H_{s,t}^{(e)}-invariant (1..C)-set
exists when t ≥ j0 and t^{j0}(1 + Φ_{j0}(τ, e)) ≤ p^{1/2−ε}, τ the spread of S ∩ torus.
*Proof.* deepen.md Cor. C / memo §4 with Theorem B♭ in place of Theorem B. ∎

**Profile form.** If every curve met has β_c ≥ e^{−a} (0 ≤ a ≤ 1), then Σ_c √β_c ≤ e^{a/2} Σ_c β_c, so τ ≤ e^{a/2}
and 1 + Φ_4 ≤ 1 + 6e^a + 4e^{(1+3a)/2} + e^{1+2a} ≤ 12 e^{1+2a}. At C ≤ 7 (j0 = 4): no invariant (1..C)-set if
12 t⁴ e^{1+2a} ≤ p^{1/2−ε}, i.e. |H| = n/e ≥ p^{1 − (1/2−ε)/(1+2a)}·(12t⁴)^{1/(1+2a)}:

| a (each curve met carries ≥ e^{−a} of its e classes) | 0 | 1/4 | 1/2 | 3/4 | 1 (any profile) |
|---|---|---|---|---|---|
| e up to (t fixed) | p^{1/2} | **p^{1/3}** | p^{1/4} | p^{1/5} | p^{1/6} |
| \|H\| from | p^{1/2} | **p^{2/3}** | p^{3/4} | p^{4/5} | p^{5/6} |
| number of curves met can be | ≤ μ | ≤ e^{1/4}μ | ≤ e^{1/2}μ | ≤ e^{3/4}μ | ≤ eμ |

AGY status (§2): for t bounded, the column a = 0 lies in AGY's class (bounded number of curves; Thm 3.1 + subsets);
for a > 0 the number of curves met may grow like e^a, and those sets are outside AGY. For t → ∞ every column is
outside AGY.

**Theorem D♭ (solid).** For p ≥ p0 (absolute), every H_{s,t}^{(e)}-invariant (1..C)-set has
C ≥ min{(t−1)/ℯ², (1/25) log p / log(t(1 + √e τ) log p), (p−1)/(et)}.
*Proof.* deepen.md §4, with 1 + Φ_i ≤ 2(1 + √eτ)^i in the error sum: Σ_{i≤J}|M_i − μ^i|/i! ≤
10(J+4)ℯ(tC(1 + √eτ))^J p^{−1/2}; the constant 10 instead of 5 changes only the O(log log p) term. ∎
(1 + √eτ ≤ 1 + e, so D♭ contains D up to p0.)

**Theorem F♭ (solid, numerical certificate as F).** Theorem F holds with "e ≤ p^{1/6−ε}" replaced by
"(1 + Φ_4(τ, e)) ≤ p^{1/2−ε}" (t = 2, C = 4 and t = 3, C = 6) and "e ≤ p^{1/8−ε}" by "(1 + Φ_5) ≤ p^{1/2−ε}"
(t = 3, C = 7). Same proof: the LP inputs are the B+ moments with the error of B♭.

**Theorem R\*♭ (solid, with the window checked on the rounding).** In Theorem R* replace "t^{j0}e^{j0−1} ≤ p^{1/2−ε}"
by "t^{j0}(1 + Φ_{j0}(τ(A), e)) ≤ p^{1/2−ε}", where A = {P : m_S(P) > C|H|/(C+1)} is the H-invariant rounding of
Lemma R (S2-conjecture memo §5.1). Same proof (Lemma R, then Lemma R2 with Theorem B♭ in its step 3). The spread
must be read on A, not on the approximating set A′: adding δp points as single orbits on new curves raises τμ by up
to ≍ δ√e·C, so τ is not Hamming-stable.

### 4.4 What does not lower the loss (reasons)

- **j = 2 is free and carries no information (solid).** Every pair of points lies on one line, so for every
  (1..C)-set Σ_{generic ℓ}(|ℓ ∩ S_0|)_2 = |S_0|(|S_0| − 1) − O(C²p); hence M_2 = μ² + O(C²/p) with no invariance
  at all. Two moments are compatible with bounded loads (e.g. (2/3)δ₁ + (1/3)δ₄), so the window is set by j0 ≥ 4.
- **Mean square over the characters (sketch).** Cauchy–Schwarz in m⃗ plus Σ_m |T(c⃗, m⃗)|² (a surface count) gains
  at most √D = t^{j/2} on average (|T|² ≈ (2g − 2 + N)p), never a power of e; summing over curves then costs
  (Σ_c √β_c)^j, so the net e-exponent is no better than in B♭.
- **Full torus Fourier (sketch).** Writing M_j through characters of T/H (|T/H| = ne) and Jacobi sums J(η) of
  modulus √p loses p^{j/2−1}; the one-variable Weil step on X (which uses the free λ-action) is what makes
  Theorem B possible.
- **Averaging the loads over the e cosets (solid, but no exclusion).** For a generic line ℓ the mean
  L̄(ℓ) = e^{−1}Σ_{λ ∈ H_{s,t}/H} load(λℓ) equals Σ_c β_c · #(ℓ ∩ C_c), lies in [1, C] for a (1..C)-set, and its
  moments are e-free (only trivial class characters occur). But for profiles with many thin curves L̄ concentrates
  at μ, and a law on [1, C] with mean μ and variance ≈ Σβ_c² is feasible: nothing is excluded.

### 4.5 Hypothesis SR and the conditional e^{(j−1)/2}

For a curve sequence c⃗ (j_c ≤ t) and d⃗ ∈ Z_e^{j−1} let N_{c⃗}(d⃗) be the number of pairs (γ, a⃗), γ ∈ F_p^*, a⃗ an
ordered tuple of distinct intersection parameters (a_l a root of P_{κ_l}(γ) in F_p^*), with [a_l] − [a_1] = d_l
(l ≥ 2). Let T_0(c⃗) = Σ_{d⃗} N_{c⃗}(d⃗) (= p + O(t^j√p), Lemma W).

**Exact formula (solid).** Summing the λ-action over the cosets of D_e,
M_j(S_0) = (ne)^{−1} Σ_{c⃗} Σ_{d⃗} N_{c⃗}(d⃗) R_{c⃗}(d⃗), R_{c⃗}(d⃗) := #{x ∈ Z_e : x ∈ B_{c_1}, x + d_l ∈ B_{c_l} (l ≥ 2)},
Σ_{d⃗} R = e^j Π β_{c_l}. With N = T_0/e^{j−1} + err, the main term is Σ_{c⃗}(T_0/n)Πβ = μ^j + O(t^jμ^j/√p) and

  |M_j − μ^j| ≤ e^{j−1} μ^j · max_{c⃗, d⃗} |err_{c⃗}(d⃗)| / n + O(t^j μ^j p^{−1/2}).

Pointwise Weil gives |err| ≤ (j+4)t^j√p and recovers Theorem B (loss e^{j−1}). Moreover
err(d⃗) = e^{−(j−1)} Σ_{m⃗ ≠ 0} χ̄(m⃗·d⃗) T(c⃗, m⃗) (characters on the differences), a sum of e^{j−1} − 1 Frobenius traces
with phases.

**Hypothesis SR_j(δ) (heuristic).** There is A_j such that for all primes p > t, e | p − 1, all j ≤ t, all c⃗ with every j_c ≤ t,
and all d⃗ ∈ Z_e^{j−1}: |N_{c⃗}(d⃗) − T_0/e^{j−1}| ≤ A_j t^j p^δ ((p/e^{j−1})^{1/2} + 1).

**Proposition SR ⇒ B½ (solid implication).** Under SR_j(δ), |M_j − μ^j| ≤ A′_j t^j μ^j (e^{(j−1)/2}p^{δ−1/2} +
e^{j−1}p^{δ−1}). At C ≤ 7 (j0 = 4, t ≥ 4) this excludes invariant (1..C)-sets for t⁴e^{3/2} ≤ p^{1/2−δ−ε}, i.e.
**|H| ≥ p^{2/3+δ′}·t^{8/3}, for every profile.** This is the target of the brief, conditional on SR_4.

*Meaning of SR.* It says the e^{j−1} − 1 twisted sums T(c⃗, m⃗) cancel in square-root fashion when combined with the
phases χ̄(m⃗·d⃗), i.e. the class tuples of intersection points are distributed with Poisson-scale discrepancy. A proof
would need joint equidistribution (Deligne–Katz) of the Kummer sheaves L_{m⃗} on X_{c⃗}, uniformly in a number of
twists that grows with p; this is beyond the tools used here. SR must fail once e^{j−1} ≫ p^{1+2δ} (integer
counts), and the class K must stop below |H| = O(1), where it contains every set; SR_4 is only used for e ≤ p^{1/3}.

**Data (`scripts/deepen2_sr_dispersion.py`, `out/deepen2_sr_dispersion.txt`).** Exact counts over all γ, random
distinct κ⃗, canonical base points. "disp" = Var/mean of N_{c⃗}(·) over the e^{j−1} keys (Poisson ⇒ ≈ 1);
"control" = same root structure with independent uniform logarithms; Weil scale = (j+4)t^j√p / √mean.

| p | (s,t) | j | e range | mean N | disp | control | max dev / √mean (average over 20 tuples of the max; single tuples up to ≈ 10) | Weil scale / √mean |
|---|---|---|---|---|---|---|---|---|
| 1009 | (1,3) | 3 | 2..63 | 248 → 0.3 | 0.72–1.01 | 1.04–1.81 | 1.2–6.0 | 381–11 998 |
| 2521 | (1,3) | 3 | 2..63 | 630 → 0.6 | 0.86–1.14 | 1.05–1.74 | 1.3–5.6 | 378–11 906 |
| 4201 | (1,3) | 3 | 2..60 | 1046 → 1.2 | 0.76–1.09 | 1.04–1.84 | 1.1–4.8 | 379–11 362 |
| 2521 | (1,4) | 3 | 2..63 | 623 → 0.6 | 0.65–1.07 | 0.88–1.74 | 1.1–5.8 | 901–28 380 |
| 2521 | (2,5) | 3 | 2..63 | 624 → 0.6 | 0.56–1.19 | 1.04–1.46 | 1.0–5.8 | 1759–55 407 |
| 1009 | (1,4) | 4 | 2..14 | 131 → 0.4 | 1.29–2.18 | 1.36–3.61 | 2.3–8.3 | 5695–105 467 |
| 2521 | (1,4) | 4 | 2..15 | 311 → 0.7 | 1.26–2.23 | 1.26–2.61 | 2.5–7.5 | 5830–119 746 |
| 2521 | (2,5) | 4 | 2..15 | 318 → 0.8 | 1.27–2.42 | 1.28–2.67 | 2.3–8.2 | 14 089–289 392 |

(The run (2,3) gives output identical to (1,3): H_{2,3} = σH_{1,3}σ^{−1} for the collineation σ swapping y and z,
which maps C_κ of one family to C_κ of the other; it is not an independent test and is not listed.)
Reading: the dispersion stays O(1) and does not grow with e (for j = 4 it decreases from about 2.2 to 1.3, as for
the control; the excess over 1 comes from tuples sharing a line), and the largest deviation over e^{j−1} keys grows
like √(log #keys), as for Gaussian maxima. The worst case allowed by pointwise Weil is 10³–10⁵ times larger.
At these sizes SR_3 and SR_4 hold with A_j·t^j·p^δ replaced by about 8. **Data only**: p ≤ 4201, e^{j−1} ≤ 4000.

## 5. Plug-in to the chain (S2-conjecture §5, Theorem CH)

CH needs a robust S1 statement for a class K. Theorem R*♭ widens the torus part of K from
{t ≥ j0, t^{j0}e^{j0−1} ≤ p^{1/2−ε}} to {t ≥ j0, t^{j0}(1 + Φ_{j0}(τ(A), e)) ≤ p^{1/2−ε}}. Concretely, at C ≤ 7 the
S2 conjecture may now output an invariant rounding A of any of the following kinds:
- |H| ≥ p^{2/3+ε}t^{8/3} with every curve met filled to ≥ e^{−1/4} (spread τ(A) ≤ e^{1/8}); or
- |H| ≥ p^{5/6+ε}t^{4/3} with any profile (as before); or, under SR_4, |H| ≥ p^{2/3+ε}t^{8/3} with any profile.
The conjecture itself is untouched and remains equivalent to NO_C (plan.md §1.2); the widening only lowers what it
has to deliver. **Step that fails at q = 27 (c = 4):** Lemma M1 needs char > t and a prime field (indecomposability
and tameness), which is AGY's reflexivity/p > d hypothesis; at q = 27 the H_{1,3}, H_{1,5}, H_{2,5} two-curve sets
are (1..4)-sets. They are whole-curve profiles (e = 1, τ = 0), so B♭ coincides with B for them, and B is vacuous:
5(j+4)t^jμ^j/√27 = 1455 (t = 3) and 6736 (t = 5) at j = 3 (`out/deepen2_q27.txt`). Measured at q = 27, own GF(27)
code: torus points 52 (55 with V), generic loads {1: 468, 4: 208}, M_1..M_4 = 1.923, 3.692, 7.385, 7.385 against
μ^j = 2, 4, 8, 16; M_2 = μ² up to O(1/q) as §4.4 predicts, M_3 and M_4 are far from Poisson. SR is irrelevant
there (e = 1); the dispersion test over GF(9), GF(27) has mean counts ≤ 5 and is uninformative.

## 6. Labels, novelty, route

- **Solid:** Lemma C, Theorem B♭, Proposition L, Corollary C♭ (all profiles; profile form), Theorems D♭, R*♭ (window
  on the rounding), the exact formula of §4.5, the implication SR ⇒ B½, F1–F4.
- **Solid (numerical certificate):** Theorem F♭ (as Theorem F).
- **Sketch:** the two negative remarks "mean square over characters" and "full torus Fourier" of §4.4.
- **Heuristic:** Hypothesis SR_j.
- **Data:** §4.5 dispersion table; q = 9, 27, 31 moments; B♭ coefficient checks.
- **Open:** e^{(j−1)/2} (or better) for thin profiles, i.e. SR; |H| ≤ p^{5/6} for single-orbit-per-curve profiles;
  Singer subgroups (not advanced here).
- **Novelty:** Lemma C / Theorem B♭ (spread τ), Proposition L, Corollary C♭ beyond the AGY case, and Hypothesis SR
  with its data are **not found in the repo / literature read**. The case e, t bounded (and t bounded with a bounded
  number of curves met) is AGY's (arXiv:2510.15332, DCC 94 (2026) 217, Thms 1.2, 1.3, 3.1; Thm 1.4 for why the cap
  matters) and is not claimed. The moment-LP/Bonferroni scheme is W28 §4 Prop. S; Lemma M1 is classical in
  substance (S. D. Cohen 1980).
- **ROUTE TO PROOF: no.** B♭ widens the structured class (|H| ≥ p^{2/3} for profiles of spread ≤ e^{1/8}), but the
  bridge from general (1..C)-sets to near-invariant sets (S2-AI) is still unproved and is equivalent to NO_C; the
  thin profiles that the bridge would most plausibly produce (one orbit per curve) are exactly those where B♭ gains
  nothing and only the unproved SR helps.

## Files

- `scripts/deepen2_lambda_check.py` → `out/deepen2_lambda_check.txt` (F1).
- `scripts/deepen2_bflat_check.py` → `out/deepen2_bflat_check.txt` (Lemma C, Proposition L).
- `scripts/deepen2_sr_dispersion.py` → `out/deepen2_sr_dispersion.txt` (Hypothesis SR data; usage `p s t j ntuples`).
- `scripts/deepen2_q27.py` → `out/deepen2_q27.txt` (q = 9, 27, 31: moments, bound values, dispersion).

## TRIED_LOG entry draft

```
### W60-S1-torus-extend — Split-torus invariant sets: publishable form, index loss e^{j-1} -> e^{(j-2)/2} tau^j
- **Wave / dir:** wave 60, notes/research/2026-12-13_wave59_s1_torus_invariant (deepen2.md)
- **Direction:** NO (structured class, Strategy 1), restricted-class result
- **Method & exact parameters:** AGY arXiv:2510.15332 v2 re-read (Thms 1.2, 1.3, 1.4, 3.1, Entin 3.2, §5);
  review fixes (M_4 = mu^4 - 4mu^2 m2 + 3mu m3 + Delta; canonical base points (kappa^u, kappa^v), sv - tu = 1,
  sigma^s = kappa*gamma; residual 1/27 via Lemma M2 + W or the proof of AGY Thm 3.1). Index loss: Parseval on the
  coset characters for the two free positions of the constrained sum (Lemma C), spread tau = sum sqrt(b(1-b))/mu.
  Hypothesis SR (Poisson-scale discrepancy of class-tuple counts) tested by exact counts at p = 1009, 2521, 4201,
  (s,t) in {(1,3),(1,4),(2,5)}, j = 3,4, e <= 63; q = 9, 27, 31 controls.
- **Outcome:** Solid: |M_j - mu^j| <= 5(j+4) t^j (1 + Phi_j) mu^j p^{-1/2}, Phi_j = sum_{q>=2} C(j,q) e^{(q-2)/2}
  tau^q <= (1 + sqrt(e) tau)^j / e; sharp for the method (single-orbit profiles give exactly (e^{j-1}-1)mu^j).
  At C <= 7: profiles with beta_c >= e^{-a} have window 12 t^4 e^{1+2a} <= p^{1/2-eps}; a = 1/4 gives |H| >=
  p^{2/3}. D, F, R* updated likewise. Conditional: SR_4 => |H| >= p^{2/3} for all profiles. Data: dispersion
  0.56-2.42 (Poisson-like, flat in e), max deviation <= 8.3 sqrt(mean) (average of maxima; single tuples up to ~10) vs Weil scale 10^3-10^5. q = 27: e = 1,
  tau = 0, bound vacuous (>= 1455), M_3, M_4 = 7.385 vs 8, 16. AGY cited; bounded e,t (and bounded t with
  boundedly many curves) not claimed.
- **Why it stopped:** thin (one orbit per curve) profiles need cancellation between different twisted character
  sums (SR), i.e. uniform joint equidistribution of growing families of Kummer sheaves; not available.
- **Untried variants:** prove SR_3 for j = 3 via a second-moment/sheaf-independence argument on X x X; Katz-type
  monodromy of the Kummer family; Singer analogue of Lemma C (needs a Singer Theorem B first).
```
