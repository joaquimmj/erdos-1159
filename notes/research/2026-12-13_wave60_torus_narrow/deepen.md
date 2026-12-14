# W60-torus-narrow, deepening: corrected statements, Theorem G′ standalone, Lemma Z uniform in t, merge text

Status: research memo, reviewed (review_deepen.md; required edits 1–4 applied in place); Theorems G (explicit P0), G′ (p ≥ ℯ^{203.3}, every t ≥ 2), G_rob and Lemma Z uniform in t (κ_t ≤ 1.648) solid for the split-torus-invariant class only; new content is e → ∞ (curves met ≫ log p), bounded e is AGY's class. Not a route to proof. Cites AGY (arXiv:2510.15332, DCC 94 (2026) 217).

Date: 13 December 2026. Directory: `notes/research/2026-12-13_wave60_torus_narrow/` (this file; new scripts in
`deepen_scripts/`, outputs in `deepen_out/`; `memo.md`, `scripts/`, `out/` are left unchanged and are corrected by
§1 below). TRIED_LOG id: **W60-torus-narrow** (deepen).
Compute: under 1 CPU-minute in total, one core, nice 19. Every script runs from `deepen_scripts/`.

Scope: point sets of PG(2,p), p prime, that are invariant (or Hamming-close to invariant) under a subgroup conjugate
to H = H_{s,t}^{(e)} (the index-e subgroup of the split-torus group H_{s,t} = {diag(a^s, a^t, 1)}). **Restricted-class
(S1) results only. Nothing here bounds c(PG(2,p)) for general sets, and nothing is claimed outside the
split-torus-invariant class.**

Labels: **solid** = complete proof here or in a cited reviewed file; **data**; **heuristic**; **refuted**.
Outside inputs:
- Lemmas M1, M2, W, N of `../2026-12-13_wave60_torus_note/note.md` §4–5 (= deepen.md of W59-S1-torus, reviewed
  CONFIRMED; re-proved in W60-monodromy-check);
- Lemma R and Lemma H (`../2026-12-13_wave60_torus_note/note.md` §10; S2-conjecture memo §5.1);
- the F_q extension of W60-monodromy-check §5.3.

Read for this file: OVERVIEW.md, BARRIERS_INDEX.md, TRIED_LOG ToC, wave-59 synthesis `plan.md`, the wave-59
directories (S1-torus memo/deepen/deepen2 and reviews, S2-conjecture memo §5), `memo.md` and `review.md` here, the
torus note (`note.md`, `review.md`), W60-monodromy-check §5.3 and §6.2, and AGY (arXiv:2510.15332; Des. Codes Cryptogr.
94 (2026) 217) as recorded in novelty_log.md, PRIOR_ART.md and note.md §2.

## 0. Results of this deepening

| # | statement | label | new here? |
|---|---|---|---|
| E | Review edits 1–6 applied (§1). Most important: the hypothesis is **char ∤ st(t−s)**, not "char > t". The "wild inertia" claim and the "wrong even asymptotically" claim for (1,5) in characteristic 3 are withdrawn. | corrections | — |
| G (explicit p0) | Theorem G with closed-form threshold P0(C,t,e) = max{1002, (2J+3)², etC+2, 25(J+4)²J² ℯ^{2.002κ_tC}(1.001·teC)^{2J}/e²}, and a table of the exact least p (§2.2). | **solid** | explicit P0 is new; the e = 1, 10 entries are AGY's class |
| G′ | **Standalone:** for primes p ≥ 10^{88.3} (p ≥ ℯ^{203.3}), every t ≥ 2, 1 ≤ s < t coprime, e \| p−1, every H_{s,t}^{(e)}-invariant (1..C)-set has C ≥ min{(1/5)·log p / log(te log p), (p−1)/(et)}. Theorem D's (t−1)/ℯ² term is gone (§2.3). | **solid** (explicit absolute p0) | new for e → ∞ |
| Bon | Exact check of the even-Bonferroni identity: polynomial identity for J ≤ 40 (sympy); for C ≤ 60 and J = 2⌈C/2⌉ the sum is 0 on {1..C}, 1 at 0, and ≥ 0 on 0..2000; exact on 2000 random laws (§2.1). | **solid** (proof + exact check) | elementary |
| Z_unif | **ν(0) ≥ exp(−κ_t μ) with κ_t ≤ (3/2)ln 3 = 1.6479 for every t ≥ 2.** The proof is an argument (chord monotonicity of ln, interleaving of the derangement partial sums), not a table (§3). | **solid** | strengthens Lemma Z |
| merge | A "Narrow widths" section ready to paste into the torus note, with the honest AGY comparison (§4). | text | — |
| D′ | Small fields: primes 31, 61, 211, 1009, and q = 9, 27 (§5). At q = 9, 27 the t = 3 sets have loads {1,4}, Bonferroni sums S_4 = S_6 = 0, while the model gives 0.25 and 0.111; this is the hypothesis failure 3 \| t. At q = 27 the (1,5) set also has loads {1,4}, but there the hypothesis holds and the error budget is Err_4 = 4.7·10³, so it is pre-asymptotic. At p = 1009: P(0) = 0.2500 / 0.1131 / 0.1429 against ν(0) = 0.2500 / 0.1111 / 0.1344 (t = 2 / 3 / 5, e = 1). | **data (exact)** | — |

**ROUTE TO PROOF: no.** This is an S1 statement for the torus class. The S2 step (bounded loads ⇒ close to an
invariant set) is equivalent to NO_C and is untouched (§6).

## 1. Corrections to memo.md (review edits 1–6), applied

Below, "memo" is `memo.md` in this directory. These corrected statements supersede the memo wherever they differ.

**(E1) Characteristic hypothesis (memo §7, §8 last bullet, row Q, TRIED_LOG draft, lead summary).**
- Every "char > t" becomes **"char F_q ∤ s·t·(t−s)"**. By W60-monodromy-check §5.3, Lemmas M1, M2, W, N (hence N∞,
  B∞, G, G′, G_rob) hold over F_q under this condition. The characteristic enters only through:
  - simplicity of the branch points;
  - p ∤ deg in the primitivity step;
  - tameness of the inertia orders 2, s, t−s, t.
- The sentence "For t = 5 > char 3 the inertia is wild as well" is **deleted**. For (1,5) in characteristic 3 the
  inertia orders 2, 4, 5 are prime to 3, the covers are tame, and the monodromy is S_5² (monodromy-check §6.2: TV
  decays like q^{−1/2}).
- The sentence "with t > char the S_t model is not the right one even asymptotically" is **deleted** (refuted).
  Replacement: over F_{3^r} the results apply to every (s,t) with 3 ∤ st(t−s), e.g. (1,2), (1,5), (2,7). For (1,5),
  the failures at q = 27 and q = 243 are pre-asymptotic (q ≪ p0; at q = 27, Err_4 = 4.7·10³, §5). They are not a
  failing lemma.
- What fails at q = 27 is Lemma M1/M2 (geometric monodromy), and only for the t = 3 sets. Those are the sets that
  realise c = 4 there. (Review_deepen.md note 8: the q = 27 (1,5) set is the same point set as the (1,3) set in
  other coordinates, so that cap-4 set also fails, via a conjugate of H_{1,5}, only in the quantitative threshold.)
- By monodromy-check §5.3, any representation H_{s′,t′} of H_{1,3} ≤ T(F_{3^r}) with 3 ∤ s′t′(t′−s′) has width
  t′ > (q−1)/3, where every error term is vacuous.

**(E2) The "q = 27 law" (memo §6, lead summary).** Replace it with "the q → ∞ limit (2/3)δ₁ + (1/3)δ₄ of the
characteristic-3 {1,4} laws". The law at q = 27 itself is (468, 208)/676 = (0.692, 0.308), with M_1 = 1.923.

**(E3) Bounded index is AGY's class; Theorem F comparison (memo §0 row G, §4, lead summary).**
- In the p0 table, the entries with bounded e (e = 1, e = 10) cover configurations of boundedly many curves of
  bounded degree. That is AGY's class (Thm 1.2 for conics, Thms 1.3/3.1 for cubics, char > 3). Those entries are
  only **effective constants**, not new exclusions. In particular "p0 = 10^{12.9} for t = 2, e = 1" is not a headline
  result.
- The new content is **e → ∞**, with the number of curves met ≫ log p (§4.6).
- "For t = 3, F is stronger at C ≤ 7" becomes "**for t = 3, F is stronger at C = 5..7**". At C = 4 both have the
  window e ≤ c p^{1/6}. At C = 5, 6, F has p^{1/6} and G has p^{1/10}; at C = 7, F has p^{1/8} and G has p^{1/14}.

**(E4) Conjugate widths (memo §5, TRIED_LOG).** H_{s,t} is conjugate to H_{t−s,t}. Divide diag(a^s, a^t, 1) by a^t,
permute the coordinates, and substitute b = a^{−1}: diag(a^{s−t}, 1, a^{−t}) ~ diag(b^{t−s}, b^t, 1). So
H_{2,3} ~ H_{1,3}, and the (2,3) runs of memo §5 repeat the (1,3) width class in other coordinates; the
coset_aligned rows agree to four digits. There are **two** independent width classes, (1,2) and (1,3), with
40 runs; the remaining 20 runs are (1,3) in conjugate coordinates. The memo's "60 runs" overstates the independent
coverage.

**(E5) One definition of C′.** Throughout, **C′ := C(p−1)/(p−2)**. Justification:
- a torus point lies on exactly p − 2 generic lines (the three lines through it and a vertex are excluded);
- hence M_1(S_0) = |S_0|(p−2)/(p−1)² and μ = |S_0|/(p−1) = M_1(S_0)(p−1)/(p−2) ≤ C′;
- C′ ≤ 1.001C for p ≥ 1002.

The memo's §0 form C(1+2/p) is dropped.

**(E6) Proof of Theorem B∞, step (1): justification of the uniform r.** Add after "the average over r producing the
constraint Σ a_κ ≡ 0":
- In the actual moment, the γ-sum of a degenerate term carries χ(γ^{u′Σa}). So the true γ-average imposes
  u′Σa ≡ 0 (mod e).
- The λ-average (the filter Σ_l m_l ≡ 0) imposes tΣa ≡ 0.
- Since u′(t−s) − v′t = 1 we have gcd(u′, t) = 1, so the two conditions together are equivalent to Σa ≡ 0 (mod e).
- That is exactly the constraint produced by a uniform r in the model. (r is the class of (−1)^{t+1}β, and β is
  uniform over generic lines.)

No proof labelled solid in the memo changes.

## 2. Theorem G′ as a standalone statement; explicit thresholds; the Bonferroni identity

### 2.1 The even Bonferroni identity (solid, with exact check)

**Lemma Bon.** For every integer J ≥ 0, in Q[x]: Σ_{i=0}^{J} (−1)^i C(x,i) = (−1)^J C(x−1,J).
Consequently, for J even and every integer L ≥ 0, the sum b_J(L) := Σ_{i≤J}(−1)^iC(L,i) equals:
- 1 if L = 0;
- 0 if 1 ≤ L ≤ J;
- C(L−1, J) ≥ 0 if L > J.

*Proof.* Induction on J using C(x,J) = C(x−1,J) + C(x−1,J−1): (−1)^{J−1}C(x−1,J−1) + (−1)^J C(x,J) = (−1)^J C(x−1,J).
At x = L = 0, C(−1,J) = (−1)^J. ∎

**Corollary.** Let P be a law on Z_{≥0} with finite support, with factorial moments M_i = E[(L)_i], and let J be even.
- S_J(P) := Σ_{i≤J}(−1)^i M_i/i! = Σ_L P(L) b_J(L), because M_i/i! = E[C(L,i)].
- If P is supported on {1..C} with C ≤ J, then **S_J(P) = 0 exactly**.
- For every P, S_J(P) ≥ P(0).

With J = 2⌈C/2⌉ (the least even J ≥ C) this is the form used in G, G′ and G_rob.

*Exact check* (`deepen_scripts/bonferroni_exact.py` → `deepen_out/bonferroni_exact.txt`):
- the polynomial identity, verified symbolically for J = 0..40;
- for C = 1..60 and J = 2⌈C/2⌉: b_J(0) = 1, b_J(L) = 0 for L = 1..C, and b_J(L) = C(L−1,J) ≥ 0 for L ≤ 2000, all
  in exact integers;
- 2000 random rational laws (half of them supported on {1..C}): S_J = Σ P(L)b_J(L) exactly, S_J = 0 on the
  {1..C}-laws, and S_J ≥ P(0) always.

### 2.2 Theorem G with an explicit threshold (solid)

**Theorem G.** Let C ≥ 1, J = 2⌈C/2⌉, t ≥ 2, 1 ≤ s < t coprime, p prime, e | p−1, and C′ = C(p−1)/(p−2). Suppose
(i) p > t, p ≥ (2J+3)², C < (p−1)/(et); and
(G) ℯ^{−κ_t C′} > 5 p^{−1/2} Σ_{i=1}^{J} (i+4) t^i e^{i−1} C′^i / i!.
Then no H_{s,t}^{(e)}-invariant point set of PG(2,p) is a (1..C)-set. (Here κ_t = ln(1/d_t)/(1−d_t) ≤ 1.6480; §3.)

*Proof* (memo §4, with E5).
1. A side orbit of H has ≥ (p−1)/(et) > C points and each side holds ≤ C points of S, so S ∩ sides ⊂ V.
2. Vertices lie on no generic line, so the generic loads of S equal those of S_0 = S ∩ torus and lie in {1..C}. Also
   μ ≤ C′ (E5).
3. Lemma Bon gives S_J(S_0) = 0.
4. S_J(ν) ≥ ν(0) ≥ ℯ^{−κ_t μ} ≥ ℯ^{−κ_t C′} (Lemma Z, §3).
5. By Theorem B∞, |S_J(S_0) − S_J(ν)| ≤ Σ_{i=1}^J 5(i+4)t^ie^{i−1}μ^i p^{−1/2}/i! (M_0 = 1 on both sides). This is at
   most the right side of (G), since μ ≤ C′. Contradiction. ∎

**Closed-form threshold.** Put x = teC′ ≥ 2. The sum in (G) is
(1/e)Σ_{i≤J}(i+4)x^i/i! ≤ (J+4)J x^J/e, because x^i/i! ≤ x^J for x ≥ 1 and i ≤ J. With C′ ≤ 1.001C for p ≥ 1002,
all hypotheses hold for every prime

  p ≥ P0(C,t,e) := max{ 1002, (2J+3)², etC+2, 25(J+4)²J² ℯ^{2.002κ_tC}(1.001·teC)^{2J}/e² }.

Since log P0 = 2J log t + (2J−2) log e + O_C(1), the admissible window is **e ≤ c(C,t) p^{1/(2J−2)}**.

Exact least p (bisection on (G) and (i); monotone in p) and closed-form P0 in brackets, as log₁₀
(`deepen_scripts/p0_explicit.py` → `deepen_out/p0_explicit.txt`):

| t | C | J | e = 1 (AGY's class) | e = 10 (AGY's class) | e = 100 | e = 1000 | e = 10⁴ |
|---|---|---|---|---|---|---|---|
| 2 | 4 | 4 | 12.9 [16.5] | 18.5 [22.5] | 24.5 [28.5] | 30.5 [34.5] | 36.5 [40.5] |
| 2 | 6 | 6 | 18.3 [25.1] | 27.9 [35.1] | 37.9 [45.1] | 47.9 [55.1] | 57.9 [65.1] |
| 2 | 8 | 8 | 23.7 [34.3] | 37.3 [48.3] | 51.2 [62.3] | 65.2 [76.3] | 79.2 [90.3] |
| 3 | 4 | 4 | 15.1 [18.8] | 20.8 [24.8] | 26.8 [30.8] | 32.8 [36.8] | 38.8 [42.8] |
| 3 | 6 | 6 | 21.6 [28.6] | 31.4 [38.6] | 41.3 [48.6] | 51.3 [58.6] | 61.3 [68.6] |
| 3 | 8 | 8 | 28.2 [38.9] | 41.9 [52.9] | 55.9 [66.9] | 69.9 [80.9] | 83.9 [94.9] |
| 5 | 4 | 4 | 16.5 [20.3] | 22.4 [26.3] | 28.4 [32.3] | 34.4 [38.3] | 40.4 [44.3] |

The e = 1 and e = 10 columns are effective constants for configurations that AGY already exclude with non-explicit constants (E3).
The e ≥ 1000 columns, and the e = 100 column for C ≤ 6, are in the regime e > log p0 (natural logarithm, at the
exact least p). Only in that regime can an invariant set meet ≫ log p curves, which is heuristically the part
beyond AGY (§4); since AGY's c₀ is not explicit, no specific column is certified as beyond AGY, and only the
asymptotic regime e/log p → ∞ is certainly outside AGY's class.

### 2.3 Theorem G′, standalone (solid)

**Theorem G′.** Let p ≥ ℯ^{203.3} (≈ 10^{88.3}) be prime, 2 ≤ t < p, 1 ≤ s < t with gcd(s,t) = 1, e | p−1, and let
S ⊂ PG(2,p) be an H_{s,t}^{(e)}-invariant (1..C)-set. Then

  C ≥ min{ (1/5)·log p / log(t e log p),  (p−1)/(et) }.

In particular, the cap of H_{s,t}^{(e)}-invariant sets tends to ∞ along primes whenever log(te) = o(log p). **This
holds for every width t ≥ 2, including t = 2, 3.** Theorem D of the torus note had the additional term (t−1)/ℯ²,
which needs t → ∞.

*Proof.* Write L = log p. Let A = L/(5 log(teL)) and B = (p−1)/(et), and suppose C < min{A, B}.
1. *Reduction to A > 1.* If A ≤ 1, then C ≥ 1 ≥ A (a (1..C)-set has C ≥ 1), which contradicts C < A. So A > 1,
   i.e. log(teL) < L/5. Hence te < p^{1/5}, and in particular p > t.
2. *Hypotheses (i) of G.*
   - C < A ≤ L/(5 log 2L) ≤ L/5, so J ≤ C+1 < L/5 + 1;
   - (2J+3)² ≤ (2L/5+5)² < p;
   - C < B by assumption;
   - p ≥ 1002, so C′ ≤ 1.001C.
3. *Bounds for (G).* With x = teC′:
   - the sum in (G) is ≤ (J+4)J x^J;
   - x ≤ te·1.001·L/5 < teL, so J log x ≤ (C+1)log(teL) = C log(teL) + log(teL) < L/5 + L/5 = 2L/5;
   - κ_tC′ ≤ 1.648·1.001·C < 1.65·L/(5 log(teL)) ≤ 0.330·L/log(2L), using te ≥ 2 and Lemma Z_unif (κ_t ≤ 1.6480).
4. *Condition to check.* (G) holds if κ_tC′ + log 5 + log((J+4)J) + J log x < L/2. By step 3 it suffices that
   g(L) := L/10 − 0.330L/log(2L) − log 5 − log((L/5+5)(L/5+1)) > 0.
5. *Verification of g > 0.* `p0_explicit.py` finds the least root L0 = 203.24 and checks g > 0 on [L0, L0 + 1.1·10⁴]
   (step 0.37) and on a logarithmic grid up to 10⁷. It also checks g′(L) > 0 on [L0, L0 + 10⁵]. Beyond that,
   g′(L) ≥ 0.1 − 0.33/log(2L) − 2/(L+5) > 0.1 − 0.05 − 0.05 > 0, so g > 0 for all L ≥ L0.
6. *Conclusion.* Theorem G applies and gives a contradiction. ∎

*Numerical content* (from (G) directly, `deepen_out/p0_explicit.txt`). At p = 10^{100}, t = 2: no invariant
(1..C)-set for C ≤ 36 (e = 1), 20 (e = 10), 11 (e = 10³), 6 (e = 10⁶). At t = 3: C ≤ 29, 18, 10, 6. These are
asymptotic statements. At computable p (≤ 10⁴), (G) is far from true; see §5.

### 2.4 Theorem G_rob (unchanged except constants)

The statement and proof are as in memo §4, with C′ as in E5 and κ_t ≤ 1.6480 from §3. The tolerance is therefore
uniform in t: **η(C) = ℯ^{−1.648C′}/(5C(C+1))**. This gives η(4) ≥ 1.3·10⁻⁵, and t = 2 gives the better value
3.9·10⁻⁵ via κ_2 = 1.386.

## 3. Lemma Z uniformly in t (solid)

Recall the model ν (memo Definition 2):
- r is uniform in Z_e;
- given r, the curves are independent, and on each curve σ_κ ∈ S_t is uniform;
- non-identity σ_κ: its f ≤ t−2 fixed points get iid uniform classes;
- σ_κ = id: the t classes are uniform on {x_1+…+x_t = r − v[κ]};
- Y_κ = number of fixed points with class in B_κ, L = Σ_κ Y_κ, ν = law(L), μ = Σ_κ β_κ, β_κ = |B_κ|/e.

Let d_t = Σ_{k=0}^t (−1)^k/k! (the probability that a uniform σ ∈ S_t is a derangement), and for d ∈ (0,1) put
κ(d) = ln(1/d)/(1−d), so that κ_t = κ(d_t).

**Lemma Z_unif.** For every t ≥ 2, every e ≥ 1 and every profile, ν(0) ≥ Π_κ max(d_t, 1−β_κ) ≥ exp(−κ_t μ), and
**κ_t ≤ κ(1/3) = (3/2)·ln 3 = 1.64792 for every t ≥ 2**. Hence ν(0) ≥ exp(−1.6480·μ) uniformly in t and e.

*Proof.*

(a) *Per curve.* Fix r. The event {σ_κ has no fixed point} has probability d_t, because σ_κ is independent of r, and
it forces Y_κ = 0. So P(Y_κ = 0 | r) ≥ d_t. Also E[Y_κ | r] = β_κ E[Fix σ_κ] = β_κ: given σ_κ, each fixed point's
class is uniform on Z_e. This holds even when σ_κ = id, because for t ≥ 2 any single coordinate of a vector uniform
on the hyperplane {Σx_i = R} ⊂ Z_e^t is uniform, and E[Fix σ] = 1. By Markov's inequality,
P(Y_κ ≥ 1 | r) ≤ β_κ. So P(Y_κ = 0 | r) ≥ max(d_t, 1−β_κ).

(b) *Product.* Given r the Y_κ are independent, so ν(0) = E_r Π_κ P(Y_κ = 0 | r) ≥ Π_κ max(d_t, 1−β_κ).

(c) *Exponential bound.* Let d ∈ (0,1) and β ∈ [0,1]. If β ≤ 1−d, then β ↦ ln(1−β) is concave on [0, 1−d] and lies
above its chord through (0,0) and (1−d, ln d). So ln(1−β) ≥ β ln d/(1−d) = −κ(d)β. If β > 1−d, then
ln d = −κ(d)(1−d) ≥ −κ(d)β. In both cases max(d, 1−β) ≥ exp(−κ(d)β). Multiplying over κ gives exp(−κ_t μ).

(d) *κ is decreasing.* κ(d) = (ln 1 − ln d)/(1 − d) is the slope of the chord of ln between d and 1. Since ln is
strictly concave, this slope decreases strictly as d increases. So κ_t ≤ κ(min_{t≥2} d_t).

(e) *min_{t≥2} d_t = d_3 = 1/3.* The terms 1/k! of the alternating series for ℯ^{−1} decrease strictly for k ≥ 1.
- For odd t: d_{t+2} − d_t = 1/(t+1)! − 1/(t+2)! > 0, so the odd partial sums increase.
- For even t: d_{t+2} − d_t = −1/(t+1)! + 1/(t+2)! < 0, so the even partial sums decrease.
- Both converge to ℯ^{−1}, so the odd sums stay below ℯ^{−1} and the even sums above it.
- Hence min over odd t ≥ 3 is d_3 = 1/3, and min over even t ≥ 2 is > ℯ^{−1} > 1/3.

(f) *Conclusion.* κ_t ≤ κ(1/3) = ln 3/(2/3) = (3/2)ln 3. Steps (a)–(c) never used a bound on t, so the constant is
uniform. ∎

*Remarks.*
- κ_t → 1/(1−ℯ^{−1}) = 1.5820. The extreme value 1.6479 occurs only at t = 3, and κ_2 = 1.3863 is the smallest.
- Uniformity in e: (a) uses only that single coordinates are uniform, which holds for every e ≥ 1. For e = 1 the
  profile has β_κ ∈ {0,1} and the bound reads ν(0) ≥ d_t^{μ}.

*Exact checks* (`deepen_scripts/kappa_uniform.py` → `deepen_out/kappa_uniform.txt`):
- (e), verified in exact rationals for t = 2..80: the interleaving, and min = d_3 = 1/3.
- (d), verified on a 10⁻⁴ grid.
- (a), verified in exact rationals for all t = 2..6, e = 1..6 (e^{t−1} ≤ 8000), every B ⊂ Z_e and every R: 3210
  cases. This includes E[Y|r] = β exactly. The minimum slack is 0, attained at B = Z_e (β = 1, P(Y=0) = d_t) and at
  B = ∅.
- 300 random multi-curve profiles (t = 2..5, e = 2..5, up to 8 curves): ν(0) ≥ exp(−κ_tμ) ≥ exp(−1.648μ) always,
  with min ν(0)/exp(−κ_tμ) = 1.105.

## 4. Merge text: section "Narrow widths" for the torus note

*Paste-ready for `../2026-12-13_wave60_torus_note/note.md`, as a new section after §10 (Robust form), with the §13
label table extended by the rows at the end. It uses the notation and Lemma numbering of note.md (Lemma W items
(W3) = point count, (W4) = non-degenerate sum bound). The note itself is not edited from here.*

---

## 10A. Narrow widths: the full root-product law — solid

Corollary C and Theorem R$^*$ need $t\ge j_0(C)$, and Theorem D needs $t\to\infty$. For $t=2,3$, Theorem B gives
only two or three Poisson moments, while every $C\ge4$ needs $j_0(C)\ge4$. This section removes the width
restriction by computing **all** factorial moments of the generic-load law. They are those of an explicit non-Poisson
law $\nu$, up to the error of Theorem B.

**Lemma N$_\infty$ (degenerate characters for every $j$).** Let $p\nmid st(t-s)$, let all $j_\kappa\le t$, and let
$\sum_lm_l\equiv0\pmod e$. Then $F=\prod_la_l^{m_l}$ is a constant times an $e$-th power in $\overline{\mathbb F}_p(X)$
if and only if:
(i) $m$ is constant, $\equiv a_\kappa$, on the marked roots of each curve;
(ii) $a_\kappa\equiv0$ unless the curve is full ($j_\kappa=t$);
(iii) $\sum_{\kappa\text{ full}}a_\kappa\equiv0\pmod e$.
Then $F=\prod_{\kappa\text{ full}}\big((-1)^{t+1}\gamma^{u'}/\kappa^v\big)^{a_\kappa}$ and $\chi(F)$ is constant on $X$.

*Proof.* "Only if" is the proof of Lemma N verbatim. At a place above $\gamma=0$ (ramification $s(t-s)$, Lemma M2),
$\mathrm{ord}(F)\equiv\sum_{A(P)}m_l$; exchanging one root inside one curve gives (i), and unmarked roots give (ii).
Then $t\sum a_\kappa\equiv0$ and $s\sum a_\kappa\equiv0$ give (iii), since $\gcd(s,t)=1$. Nothing bounds the number
of full curves. "If" follows from Vieta: the product of the $t$ roots of $P_\kappa$ is
$(-1)^{t+1}\gamma^{u'}/\kappa^v$. ∎

**Definition ($\nu$).** Let $r$ be uniform in $\mathbb Z_e$. Given $r$, the curves are independent. On $C_\kappa$,
$\sigma_\kappa\in S_t$ is uniform. If $\sigma_\kappa\ne\mathrm{id}$, its fixed points get iid uniform classes. If
$\sigma_\kappa=\mathrm{id}$, the $t$ classes are uniform on $\{x_1+\dots+x_t=r-v[\kappa]\}$. Let
$Y_\kappa=\#\{\text{fixed points with class in }B_\kappa\}$ and $\nu=\mathrm{law}(\sum_\kappa Y_\kappa)$. Here $r$
models the class of $(-1)^{t+1}\beta$ for the line $y=\alpha x+\beta$, and $\sigma_\kappa$ its Frobenius on $C_\kappa$.

**Theorem B$_\infty$.** Let $p\nmid st(t-s)$, $e\mid p-1$, $j\ge1$, $p\ge(2j+3)^2$, and let $S_0$ be $H^{(e)}_{s,t}$-invariant. Then
$|M_j(S_0)-M_j(\nu)|\le5(j+4)\,t^je^{j-1}\mu^jp^{-1/2}$.

*Proof.* Expand as in (6.1) and split $\vec\psi$ into degenerate and non-degenerate tuples (Lemma N$_\infty$).

1. *Degenerate tuples.* For these, $T=\chi(\text{const})\,T_0$. The $\gamma$-sum carries $\chi(\gamma^{u'\sum a})$,
   so it imposes $u'\sum a\equiv0$. Together with $t\sum a\equiv0$ and $\gcd(u',t)=1$ (from $u'(t-s)-v't=1$), this is
   equivalent to $\sum a\equiv0$. That is the constraint produced by averaging over the uniform $r$. Their total is
   $M_j(\nu)\,T_0/n$, where
   $$M_j(\nu)=\sum_{\vec\kappa}\prod_{\kappa\text{ not full}}\beta_\kappa^{j_\kappa}\sum_{\sum a_\kappa\equiv0}\prod_{\kappa\text{ full}}\hat B_\kappa(\chi^{a_\kappa})^t\chi^{a_\kappa}(\varepsilon_t-v[\kappa]).$$
2. *Non-degenerate tuples.* By (W4), $|T|\le(j+4)t^j\sqrt p$.
3. *Errors.* The Parseval estimate $\sum\prod|\hat B|\le e^{j-1}\mu^j$ is as in Theorem B and does not use $j\le t$.
   By (W3), $|T_0/n-1|\le((j+4)t^j\sqrt p+1)/n$. ∎

**Lemma Z.** $\nu(0)\ge\prod_\kappa\max(d_t,1-\beta_\kappa)\ge\exp(-\kappa_t\mu)$, where $d_t=\sum_{k\le t}(-1)^k/k!$
and $\kappa_t=\ln(1/d_t)/(1-d_t)\le\tfrac32\ln3=1.6480$ for every $t\ge2$.

*Proof.* Given $r$ the $Y_\kappa$ are independent. $P(Y_\kappa=0\mid r)\ge d_t$ because $\sigma_\kappa$ is independent
of $r$, and $P(Y_\kappa\ge1\mid r)\le E[Y_\kappa\mid r]=\beta_\kappa$. Next, $\max(d,1-\beta)\ge e^{-\kappa(d)\beta}$
by the chord of $\ln(1-\beta)$ on $[0,1-d]$. The function $\kappa(d)$ is the slope of a chord of $\ln$ ending at $1$,
so it is decreasing. Finally, the partial sums $d_t$ interleave around $\mathrm e^{-1}$ (odd $t$ increasing, even $t$
decreasing), so $\min_{t\ge2}d_t=d_3=1/3$. ∎

**Lemma Bon.** For even $J$, $\sum_{i\le J}(-1)^i\binom Li$ equals $1$ if $L=0$, $0$ if $1\le L\le J$, and
$\binom{L-1}J\ge0$ if $L>J$. Hence, with $S_J(P)=\sum_{i\le J}(-1)^iM_i(P)/i!$: $S_J(P)=0$ for every law $P$ on
$\{1,\dots,C\}$ with $C\le J$, and $S_J(P)\ge P(0)$ for every law $P$.

**Theorem G.** Let $C\ge1$, $J=2\lceil C/2\rceil$, $C'=C(p-1)/(p-2)$, $p\nmid st(t-s)$, $p\ge(2J+3)^2$ and
$C<(p-1)/(et)$. If
$$\mathrm e^{-\kappa_tC'}>5p^{-1/2}\sum_{i=1}^J(i+4)\,t^ie^{i-1}C'^i/i!,$$
then no $H^{(e)}_{s,t}$-invariant set is a $(1..C)$-set. This holds in particular for every prime
$$p\ge P_0(C,t,e)=\max\{1002,(2J+3)^2,etC+2,\,25(J+4)^2J^2\mathrm e^{2.002\kappa_tC}(1.001\,teC)^{2J}/e^2\},$$
i.e. in the window $e\le c(C,t)\,p^{1/(2J-2)}$.

*Proof.* The generic loads of $S_0$ lie in $\{1,\dots,C\}$ and $\mu\le C'$ (Corollary C, step 1), so $S_J(S_0)=0$ by
Lemma Bon. On the other hand $S_J(\nu)\ge\nu(0)\ge\mathrm e^{-\kappa_tC'}$ by Lemmas Bon and Z. By Theorem
B$_\infty$, $|S_J(S_0)-S_J(\nu)|$ is at most the right-hand side. ∎

**Theorem G$'$.** For primes $p\ge\mathrm e^{203.3}$, $2\le t<p$, $\gcd(s,t)=1$, $e\mid p-1$: every
$H^{(e)}_{s,t}$-invariant $(1..C)$-set has
$$C\ \ge\ \min\Big\{\tfrac15\,\frac{\log p}{\log(te\log p)},\ \frac{p-1}{et}\Big\}.$$
*Proof.* As in deepen.md §2.3 of W60-torus-narrow. Theorem G is applied with the bounds $J\le C+1$,
$\sum\le(J+4)J(teC')^J$, $J\log(teC')<\tfrac25\log p$ and $\kappa_tC'<0.33\log p/\log(2\log p)$. ∎

**Theorem G$_{\rm rob}$.** Fix $C$ and $\varepsilon>0$, and let $J=2\lceil C/2\rceil$. For $p\ge p_1(C,\varepsilon)$, every
$H$ conjugate to $H^{(e)}_{s,t}$ with $t\ge2$ and $t^Je^{J-1}\le p^{1/2-\varepsilon}$, and every $(1..C)$-set $S$:
$|S\,\triangle\,A'|>\eta(C)\,p$ for every $H$-invariant $A'$, where $\eta(C)=\mathrm e^{-1.648C'}/(5C(C+1))$.
*Proof.* Combine Lemma R, Lemma H, Lemma Bon (with $P_A(0)$ small), Theorem B$_\infty$ and Lemma Z, as in Theorem R$^*$. ∎

**Comparison inside the note.**
- $t=2$, $C=4$: same window as the W59 LP Theorem F ($e\le p^{1/6}$), but exact and with explicit $P_0$.
- $t=3$: F is stronger at $C=5..7$ (windows $p^{1/6}$ and $p^{1/8}$ against $p^{1/10}$ and $p^{1/14}$); G covers every $C$.
- $t\ge j_0(C)$: Corollary C has the better window for $C\ge5$.
- Theorem G$'$ replaces Theorem D. Its constant is better ($1/5$ against $1/25$), and the $(t-1)/\mathrm e^2$ term is gone.

**Comparison with AGY (honest).** A $(1..C)$-set invariant under $H^{(e)}_{s,t}$ lies, off the triangle, on the
$K\le e\mu\le eC'$ curves $y^s=\kappa x^t$ that it meets.
- **$t=2$.** AGY Thm 1.2 shows that a union of **fewer than $c_0\log p$ conics** is never blocking ($q$ odd; $c_0$
  absolute, not explicit). Configurations with $K<c_0\log p$ are therefore AGY's class, except that passing from the
  conics to conics plus vertices needs more than their statement. We do not claim them. **The new content is
  configurations meeting $K\gg\log p$ conics.** Since $K\le eC'$, this forces $e\gg\log p/C$, and it is reached
  inside the window of Theorem G up to $K\approx C\,p^{1/(2J-2)}$. AGY Thm 1.4 shows that $\Theta(\log q)$ curves of
  bounded degree can block, so no general non-blocking statement holds in this regime. Our exclusion uses the cap
  $C$ (through Lemma Bon) and the invariance.
- **$t=3$.** AGY Thms 1.3/3.1 (char $>3$) exclude a bounded number of cubics, or fewer than $\ell(q)$ with an
  unspecified $\ell(q)\to\infty$. By Thm 1.4, $\ell(q)\le c_3\log q$. The new content is again $K\gg\log p$, with
  $e\to\infty$.
- **Bounded $e$ and $t$.** This is AGY's class; there G, G$'$ are only effective versions (as is W28 Cor. K\*e).
- **Not claimed.** Anything outside split-torus-invariant (or Hamming-close to invariant) sets.

**Where the hypothesis $p\nmid st(t-s)$ enters.** It enters only through M1/M2 inside N$_\infty$ and B$_\infty$
(W60-monodromy-check §5.3; the statements extend verbatim to $\mathbb F_q$ with $\mathrm{char}\nmid st(t-s)$).
Lemmas Bon and Z are field-free. Over $\mathbb F_{3^r}$ the cap-4 sets are $H_{1,3}$-invariant with $t=3=\mathrm{char}$.
Their generic loads are $\{1,4\}$, so $S_4=S_6=0$ exactly, while $\nu$ would give $S_4=1/4$ and $S_6=1/9$. Every
representation of $H_{1,3}$ that satisfies the hypothesis has width $>(q-1)/3$ (vacuous bounds). The same set is
also invariant under a conjugate of $H_{1,5}$ (width 5, $e=1$, $3\nmid 1\cdot5\cdot4$); there M1/M2/W/N hold and only
the quantitative threshold fails ($q=27\ll P_0$, $\mathrm{Err}_4\approx4.7\cdot10^3$). So the $q=27$ cap-4 set has two
failure modes, and nothing here passes $q=27$.

*Label rows for §13:* Lemma N$_\infty$, Theorem B$_\infty$, Lemma Z (uniform $\kappa_t\le1.648$), Lemma Bon,
Theorems G (explicit $P_0$), G$'$ ($p\ge\mathrm e^{203.3}$), G$_{\rm rob}$ — **solid**.

---

## 5. Numerical tests (small primes and q = 9, 27; own code)

`deepen_scripts/field_check.py` (prime fields and GF(3^r) from a primitive element, exact load histograms over all
(q−1)² generic lines; model ν exact by convolution over curves for each r) → `deepen_out/field_check.txt`.
Columns:
- "hyp" = char ∤ st(t−s);
- S_J = Σ_{i≤J}(−1)^iM_i/i!;
- Err_J = the B∞ budget Σ_{i≤J}5(i+4)t^ie^{i−1}μ^i/(i!√q).

| field | set (s = 1) | hyp | loads | P(0) | ν(0) | S_4 / S_4(ν) | S_6 / S_6(ν) | Err_4 |
|---|---|---|---|---|---|---|---|---|
| q = 9 | y = ±x² | yes | {0,2,3} | 0.2500 | 0.2500 | 0.250 / 0.250 | 0.250 / 0.250 | 380 |
| q = 9 | y = x³, gx³ | **no** (3 \| t) | **{1,4}** | 0 | 0.1111 | **0** / 0.250 | **0** / 0.111 | 1.4·10³ |
| q = 27 | y = ±x² | yes | {0,1,2,4} | 0.2308 | 0.2500 | 0.231 / 0.250 | 0.231 / 0.250 | 219 |
| q = 27 | y = ±x³ | **no** | **{1,4}** | 0 | 0.1111 | **0** / 0.250 | **0** / 0.111 | 791 |
| q = 27 | y = ±x⁵ | yes | {1,4} | 0 | 0.1344 | 0 / 0.333 | 0 / 0.153 | 4.7·10³ |
| q = 27 | e = 2, six conics, B = {0} | yes | 0..6 | 0.0192 | 0.0968 | 0.231 / 1.406 | 0.019 / 0.453 | 4.5·10³ |
| p = 31 | y = ±x³ | yes | 0..4 | 0.1333 | 0.1111 | 0.133 / 0.250 | 0.133 / 0.111 | 738 |
| p = 211 | y = ±x³ | yes | 0..4, 6 | 0.0857 | 0.1111 | 0.276 / 0.250 | 0.086 / 0.111 | 283 |
| p = 1009 | y = ±x² | yes | {0,2,3,4} | 0.2500 | 0.2500 | 0.250 / 0.250 | 0.250 / 0.250 | 36 |
| p = 1009 | y = ±x³ | yes | 0..4, 6 | 0.1131 | 0.1111 | 0.242 / 0.250 | 0.113 / 0.111 | 129 |
| p = 1009 | y = ±x⁵ | yes | 0..6, 8 | 0.1429 | 0.1344 | 0.304 / 0.333 | 0.157 / 0.153 | 763 |
| p = 1009 | e = 3, nine conics | yes | 0..8 | 0.0794 | 0.0819 | 1.298 / 1.500 | 0.325 / 0.621 | 2.3·10³ |
| p = 1009 | e = 3, nine cubics | yes | 0..8 | 0.0532 | 0.0497 | 1.173 / 1.370 | 0.202 / 0.356 | 1.1·10⁴ |

Reading (data):
1. *q = 9, 27 with t = 3.*
   - Exactly the predicted failure: the loads are {1,4}, so the even Bonferroni sums of length 4 and 6 vanish
     identically, while every law satisfying Lemma Z has S_J ≥ ν(0) ≥ 1/9.
   - The failing step is "the law is ν" (M1/M2 under 3 | t). Lemmas Bon and Z are not the failing steps.
2. *q = 27, (1,5).* The hypothesis holds, the loads are still {1,4}, and the generic-load histogram (468, 208) is
   identical to that of the (1,3) pair.
   - The groups H_{1,5} and H_{1,3} are not conjugate in PGL(3,27) (review_deepen.md `conj.py`), but the point
     sets are: as point sets, {y = ±x⁵} = π{y = ±x³} for the coordinate cycle π: (x:y:z) ↦ (z:x:y) at q = 27,
     because the ±-pair stabiliser {b ≡ ta mod 13} has a Weyl class that depends only on t mod 13, and
     5 ∈ {3, 9, 11, 6, 8, 5}. The histogram is also forced by M_1 on the support {1,4}. (Corrected after
     review_deepen.md note 8; the earlier "not conjugate (checked) / coincidence not explained" is withdrawn.)
   - It contradicts nothing, because Err_4 = 4.7·10³. This is the pre-asymptotic effect of review edit 1, now
     reproduced with independent code. At p = 31 the same pair is not a (1..4)-set (P(0) = 0.2).
3. *Primes.*
   - The zero mass tracks ν(0) for whole curves (p = 1009: 0.2500/0.2500, 0.1131/0.1111, 0.1429/0.1344) and for
     index-3 profiles (0.0794/0.0819, 0.0532/0.0497).
   - The higher moments, and hence S_4, S_6 of the index-3 profiles, are still far from ν (S_6 = 0.32 against 0.62).
     This is inside Err_6 ≫ 1.
   - At computable p the moment identity is not in force for J ≥ 4. The theorems are asymptotic (P0 ≥ 10^{12.9}).

## 6. How this plugs into the chain; the step that fails at q = 27

Chain (wave-59 synthesis §1):
- (S2 conjecture) a (1..C)-set is Hamming-close to an H-invariant set for some H in a class K;
- (S1) no (1..C)-set is Hamming-close to an invariant set of a group in K;
- together: NO_C, i.e. c(PG(2,p)) → ∞.

This file supplies **S1 only**:
- G_rob puts into K every split-torus subgroup with t ≥ 2 and t^Je^{J−1} ≤ p^{1/2−ε}, with an explicit tolerance
  η(C) = ℯ^{−1.648C′}/(5C(C+1)) that is now uniform in t;
- G′ gives the growth form for log(te) = o(log p).

Theorem CH (S2-conjecture memo §5), with Theorem B replaced by B∞ + Lemma Z + Lemma Bon, gives the corresponding
conditional statement for this enlarged class. The S2 conjecture is equivalent to NO_C (S2-AI ⇔ NO_C, wave-59
synthesis, BARRIERS_INDEX), and it is untouched. The class also excludes itself for the same reason random sets do:
its law ν has zero mass ≥ ℯ^{−1.65μ}.

**Fails at q = 27:** Lemma M1/M2 (geometric monodromy S_t^k), inside N∞ and B∞, for the t = 3 = char sets that
realise c(PG(2,27)) = 4. Every representation of H_{1,3} over F_{27} that satisfies char ∤ st(t−s) has width
> 26/3, where the error terms are vacuous. The same cap-4 set has a second failure mode (review_deepen.md note 8): it
is also invariant under a conjugate of H_{1,5} (hypothesis holds, e = 1), and for that representation M1/M2/W/N hold
and only the quantitative threshold fails (q = 27 ≪ P0, Err_4 ≈ 4.7·10³). Lemma Bon and Lemma Z are field-free and hold at q = 27; the measured
S_4 = 0 is consistent with Bon and is exactly what the false model forbids.

## 7. Labels and novelty

- **Solid:** Lemma Bon (with exact check); Lemma Z_unif (κ_t ≤ (3/2)ln 3 for all t, by argument); Theorem G with
  closed-form P0(C,t,e); Theorem G′ standalone with absolute p0 = ℯ^{203.3}; G_rob with tolerance uniform in t.
  The corrections E1–E6 are applied.
- **Data:** §5 and the p0 table (exact least p from (G)).
- **Refuted (withdrawn):** the memo's "wild inertia for (1,5) in char 3" and "the S_t model is wrong even
  asymptotically for t > char".
- **Novelty.** Not found in the repo / literature read:
  - the uniform-in-t form of Lemma Z;
  - the explicit thresholds P0(C,t,e) and p0 = ℯ^{203.3} for G′;
  - G′ without the (t−1)/ℯ² term.
  
  The ingredients (Bonferroni, chord inequalities, derangement series) are standard.

**ROUTE TO PROOF: no.** These are restricted-class S1 statements. Nothing reduces a general (1..C)-set to a
split-torus-invariant one: the S2 step is NO_C in disguise. The small-|H| range (|H| ≤ p^{1−1/(2J−2)}, where the
class becomes everything) is untouched.

## Files (this deepening)

- `deepen_scripts/bonferroni_exact.py` → `deepen_out/bonferroni_exact.txt`: Lemma Bon, exact.
- `deepen_scripts/kappa_uniform.py` → `deepen_out/kappa_uniform.txt`: Lemma Z_unif, exact checks (d_t interleaving,
  per-curve bound in 3210 cases, 300 random profiles).
- `deepen_scripts/p0_explicit.py` → `deepen_out/p0_explicit.txt`: exact least p and closed-form P0 for G;
  L0 = 203.24 for G′; growth table.
- `deepen_scripts/field_check.py` (+ `kappa_uniform_lib.py`) → `deepen_out/field_check.txt`: q = 9, 27 and
  p = 31, 61, 211, 1009.

## AGY check (for novelty_log.md)

AGY = S. Asgarli, D. Ghioca, C. H. Yip, *Blocking sets from a union of plane curves*, arXiv:2510.15332 (v2),
Des. Codes Cryptogr. 94 (2026) 217. The statements below are as recorded in novelty_log.md, PRIOR_ART.md and
torus-note §2; the theorem numbering was not re-checked against the full text here.
- Thm 1.2: q odd; no blocking set is a union of fewer than c₀ log q conics.
- Thm 1.3: d ≥ 3, char > d; the least number of curves of degree ≤ d forming a blocking set tends to ∞, with no
  rate.
- Thm 3.1: unions of reflexive curves of degree ≥ 2 are non-blocking for q large in terms of the total degree.
- Thm 1.4: about c_d log q curves of degree d do block.

How this file goes beyond AGY:
- An invariant (1..C)-set meets K ≤ eC′ torus-orbit curves of degree t.
- For K below c₀ log p (conics) or below ℓ(q) (degree ≤ d; ℓ(q) ≤ c_d log q by Thm 1.4), the configuration is AGY's
  class and is **not claimed**. This includes every bounded-e entry (e = 1, 10) of the P0 table, which are effective
  constants only.
- New: exclusion (Theorem G) and cap growth (Theorem G′) for configurations meeting **K ≫ log p** curves (requires
  e → ∞). Neither non-blocking statement of AGY applies there, and AGY Thm 1.4 shows such numbers of curves can block
  in general. The cap C is used essentially (Lemma Bon).
- New: the explicit constants (P0, p0 = ℯ^{203.3}, κ_t ≤ 1.648, η(C)).
- AGY v2 contains no torus, subgroup, invariance or moment content.

Suggested novelty_log line: "W60-torus-narrow deepen: Lemma Z uniform (κ_t ≤ (3/2)ln 3, all t ≥ 2); Theorem G with
explicit P0(C,t,e); Theorem G′ standalone (cap ≥ min{(1/5)log p/log(te log p), (p−1)/(et)}, p ≥ ℯ^{203.3}, every
t ≥ 2). Beyond AGY only for curves met ≫ log p (e → ∞); the bounded-e entries are AGY's class. Not found in the repo /
literature read."

## TRIED_LOG entry draft

```
### W60-torus-narrow (deepen) — explicit G, standalone G', Lemma Z uniform in t, corrections
- **Wave / dir:** wave 60, notes/research/2026-12-13_wave60_torus_narrow (deepen.md, deepen_scripts/, deepen_out/)
- **Direction:** NO (structured class, Strategy 1)
- **Method & exact parameters:** applied review edits 1-6 to memo.md (hypothesis char !| st(t-s), not char > t;
  (1,5) in char 3 is tame, its q = 27/243 failure is pre-asymptotic; bounded-e p0 entries = AGY class; F stronger
  only at C = 5..7 for t = 3; H_{2,3} ~ H_{1,3}; C' = C(p-1)/(p-2); u'Sum a = 0 with gcd(u',t) = 1 in B-infinity).
  Lemma Bon: sum_{i<=J}(-1)^i binom(x,i) = (-1)^J binom(x-1,J); exact check J <= 40 symbolic, C <= 60 integer,
  2000 random exact laws. Lemma Z uniform: kappa(d) = chord slope of ln (decreasing), derangement partial sums
  interleave around 1/e, min d_t = d_3 = 1/3, so kappa_t <= 1.5 ln 3 = 1.6479 for all t; exact per-curve check
  (t <= 6, e <= 6, 3210 cases) and 300 random profiles. Explicit P0(C,t,e) for Theorem G (closed form + exact least
  p table, t = 2,3,5, C = 4..8, e = 1..1e4). G' threshold L0 = 203.24. Field tests q = 9, 27, p = 31, 61, 211, 1009.
- **Outcome:** Solid: Theorem G' standalone: for p >= e^{203.3}, every t >= 2, every H_{s,t}^{(e)}-invariant
  (1..C)-set has C >= min{(1/5) log p / log(te log p), (p-1)/(et)} (Theorem D's (t-1)/e^2 term removed); Theorem G
  for p >= P0 = max{1002, (2J+3)^2, etC+2, 25(J+4)^2 J^2 e^{2.002 kappa_t C}(1.001 teC)^{2J}/e^2}; least p e.g.
  10^{24.5} (t=2, C=4, e=100), 10^{26.8} (t=3, C=4, e=100); e = 1, 10 entries are AGY's class. Data: q = 9, 27 t = 3
  sets have loads {1,4}, S_4 = S_6 = 0 vs model 0.25/0.111 (M1/M2 fail, 3 | t); q = 27 (1,5) also {1,4} with
  identical histogram (468,208) although hyp holds (Err_4 = 4.7e3, pre-asymptotic; review: the two point sets are
  projectively equivalent via a coordinate cycle, so the same cap-4 set fails via H_{1,3} (M1/M2) and via a
  conjugate of H_{1,5} (threshold only));
  p = 1009 P(0) vs nu(0): 0.2500/0.2500 (t=2), 0.1131/0.1111 (t=3), 0.1429/0.1344 (t=5), 0.0794/0.0819 (e=3 conics).
  Merge-ready section "Narrow widths" (10A) for the torus note in deepen.md section 4.
- **Why it stopped:** finished for the class; S1 only. S2 (= NO_C) untouched; |H| <= p^{1-1/(2J-2)}, widths
  >= p^{1/(2J)}, Singer subgroups untouched. Fails at q = 27 in Lemma M1/M2 (t = 3 = char) and, for the same set
  via H_{1,5}, only in the quantitative threshold.
- **Untried variants:** minimal J at t = 2, 3
  (is J = 4 enough for C = 5?); B-flat applied to B-infinity for spread profiles.
```
