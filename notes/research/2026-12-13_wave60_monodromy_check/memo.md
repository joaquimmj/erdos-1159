# W60-monodromy-check: independent verification of Lemmas M1, M2, N, W and Theorem B (constant 5(j+4))

Status: research memo, reviewed (review.md); Lemmas M1/M2/W/N and Theorem B (constant 5(j+4)) correct, third independent pass; char ∤ st(t−s) suffices and is sharp (including p | s, review); verification of the S1 layer only, S2 untouched (= NO_C). Not a route to proof. Cites AGY (arXiv:2510.15332, DCC 94 (2026) 217).

## Errata after review.md (authoritative where they differ from the text below)

1. **Sharpness (§0 remark 1, §5.3, §7).** The failure cases are p | t, p | t − s **and p | s** (w* = 0 through the
   factor s^s; data: (3,4) in characteristic 3, κ = ±1). Proof (solid, review item 12(b)): for gcd(s,t) = 1,
   disc(Aa^t + Ba^s + C) is a monomial times [t^tA^sC^{t−s} − (−1)^t(t−s)^{t−s}s^sB^t]; if p divides one of the
   pairwise coprime s, t, t−s, one term vanishes and disc = c·κ^aγ^b. If b is odd, every N_κ contains the same
   F̄(√γ), so M2 fails for k ≥ 2; if b is even, the geometric group lies in A_t, so M1 fails. The §7 row "data" for
   this failure is superseded: the sharpness is **solid**.
2. **§5.3, Weyl images.** The argument must include the coordinate-permutation images of H_{1,3} (forms (2,3) and
   (−1,2)): t′ ≡ λs′ with λ ∈ {3, 1/3, 3/2, 2/3, −2, −1/2}; if both are ≤ n/3 the congruence becomes an equality,
   forcing 3 | s′t′ or making it impossible. Minimum 3-free width found by enumeration: 11, 29, 83, 250, 731 at
   q = 27, 81, 243, 729, 2187, all > (q−1)/3.
3. **§5.3, index-e subgroups.** Theorem B concerns H^{(e)}-invariant sets; H_{1,3}^{(e)} has 3-free representations
   of width about n/(3e) (q = 27, e = 13: H^{(13)}_{1,3} = H^{(13)}_{1,5}, width 5). The correct bound is width
   > n/(3e), and the error is still ≥ n^{j−1}/(3^j√q), vacuous for j ≥ 2. This replaces "≥ q^{j−1/2}/3^j".
4. **§0 / §8 "step that fails at q = 27".** Second failure mode: the tame H_{1,5}-invariant (1..4)-sets at q = 27
   (W59 deepen.md §7 table) satisfy every lemma; only the quantitative threshold of Theorem B fails (q = 27 <
   (2j+3)², error 5(j+4)5^j/√27 ≫ 1). "The obstruction is t = 3 = p" holds only for the H_{1,3} family stable in r.
   (The W60-torus-narrow review_deepen.md later showed that at q = 27 the H_{1,5} set is the H_{1,3} set in other
   coordinates.)
5. **Attribution (§0, §6.2).** The q = 3^r mechanism (common quadratic resolvent, opposite signs, loads {1,4}) is
   already in `../2026-12-13_wave59_s1_torus_invariant/deepen.md` §7; this memo re-derives it, with new exact
   sign-correlation and TV numerics. "Independently re-proved twice" reads "third independent pass (deepen.md,
   review_deepen.md, this memo)" (applied in §8).
6. **AGY section.** "Ineffective" → "not explicit" (applied). AGY Remark 3.3 (p ∤ d−1, nonsingular curves only) is
   cited (applied); statements re-checked against the arXiv v2 HTML in review.md.
7. **TRIED_LOG draft.** Superseded by the TRIED_LOG entry (adds the repeat of deepen.md §7, the p | s failure and the
   §5.3 completions).
Nits: MK/L is Galois (compositum of N_κ and L(ρ)) before §2.4 takes inertia groups in it; in remark 3, read "all
inertia orders prime to p" for "degree divides s·t!".

Date: 13 December 2026. Directory: `notes/research/2026-12-13_wave60_monodromy_check/`. TRIED_LOG id:
**W60-monodromy-check**. Compute: about 12 minutes on one core at nice 19. Scripts in `scripts/`, outputs in `out/`. Build/run (from
`scripts/`): `gcc -O2 -o cheb cheb.c`, then `CHEB=./cheb python3 run_cheb.py full`, `python3 run_cheb_extra.py`,
`python3 charsum.py`, `python3 symbolic_checks.py`.

Object of the check: `notes/research/2026-12-13_wave59_s1_torus_invariant/deepen.md` §2–§3 (Lemmas M1, M2, W, N,
Theorem B) with the base-point correction of `deepen2.md` §3.2 (curves indexed by κ ∈ F_p^*). These lemmas replace
the sketch-level step W28 K*3 (Goursat step for the S_t^k monodromy of y^s = κx^t over F_p, p > t).

Labels: **solid** = complete proof written here; **data** = computation; **heuristic**; **refuted**.

## 0. Verdict

**The lemmas are correct. A complete proof, written independently, is in §2–§5.** I found no gap in M1, M2, N, W,
or in the constant 5(j+4) of Theorem B. Three precision remarks, none of which changes a statement:

1. (sharpening, solid) Every proof uses p > t only through **p ∤ s·t·(t−s)**. So M1, M2, W, N and Theorem B hold
   verbatim over any finite field F_q of characteristic p ∤ st(t−s), with q in place of p (e | q − 1,
   q ≥ (2j+3)²). The hypothesis p ∤ st(t−s) is sharp: if p divides t or t − s, the transposition branch points
   disappear and M2 fails (numbers in §6).
2. (precision, solid) The primality of p enters the torus programme only through this characteristic condition,
   applied to the **minimal** width t of H. At q = 3^r the counterexample subgroup H_{1,3} has minimal width
   t = 3 = p. Every other representation H_{1,3} = H_{s',t'} with 3 ∤ s't'(t'−s') has max(s', t') > (q−1)/3, which
   makes the error term of Theorem B (≥ t'^j q^{−1/2}) vacuous (§5.3).
3. (precision) The inertia claims over 0 and ∞ (Puiseux cycle types) use that the Galois closure is tame. Under
   p > t this is automatic (degree divides s·t!); under remark 1 it follows because all inertia orders (2, s, t−s, t
   and their lcm's) are prime to p. deepen.md states it in passing; it is written out in §2.2 and §2.5.

Numerical confirmation (independent code, no shared code with the wave-59 scripts):
- **Chebotarev statistics** (`out/cheb_full.txt`, `out/cheb_extra_char3_t5.txt`). Joint law of
  (number of roots, sign of discriminant), which determines the cycle type for t ≤ 5, over all γ ∈ F_q^*.
  - Primes p = 1009, 4001, 10007, 30011; (s,t) ∈ {(1,2), (1,3), (2,3), (1,4), (3,4), (1,5), (2,5)}; k = 1, 2, 3
    curves; random, ±1, order-3 ratios, and non-square κ. Total variation distance to the uniform law on S_t^k is at
    or below the sampling scale (ratio TV/random-baseline between 0.01 and 1.13). Sign correlations are |·| ≤ 0.003
    at p ≥ 4001. The branch point is exactly w*/κ in every run (93 prime-field runs).
  - Characteristic 3, (1,3), q = 9 … 6561: the sign correlation of the pair κ = ±1 is exactly **−1 for r odd** and
    **+1 for r even**. TV to S_3 × S_3 is exactly 0.5, while TV to the predicted index-2 coset is
    0.0256, 0.0028, 0.0003, 0.0001 at q = 27, 243, 2187, 6561. This is the mechanism behind the q = 27 and q = 243
    (1..4)-sets.
  - (1,4) and (2,5) in characteristic 3 (3 | t − s): the pair also collapses (sign correlation ±1, TV 0.5 and 0.75
    constant in q). In characteristic 5, (1,5) collapses even for one curve: TV 0.4167 constant, so the group is not
    S_5.
  - (1,5) in characteristic 3 (3 ∤ st(t−s)): sign correlation 0.000, fixed-point covariance ≤ 0.0012, and TV decays
    like q^{−1/2} (0.28, 0.12, 0.068, 0.035 at q = 243 … 19683). The full S_5 × S_5 holds there, as remark 1
    predicts.
- **Character sums** (`out/charsum.txt`): all m⃗ ∈ Z_e^j with Σm ≡ 0 for 17 patterns at p = 3001, 4001
  (j ≤ 2t, t ≤ 5, e ≤ 8, 2088 sums).
  - The set {|T| > p/2} equals Lemma N's degenerate set exactly in every case.
  - On the degenerate set, |T| = #tuples to 4 decimals (the character is constant).
  - Non-degenerate sums: max |T|/(D√p) = 0.456, against the bound j + 4 ≥ 5. Trivial m⃗: max |T − p|/(D√p) = 0.158.
  - Σ_γ #roots = p − 2 exactly, for every curve (identity in §4).
- **Exact checks** (`out/symbolic_checks.txt`):
  - discriminant linear in γ with root w*/κ;
  - critical values distinct, nonzero, with s-th power w*;
  - Newton-polygon gap 1/t, slope difference 1/(s(t−s)), lowest terms; all coprime (s,t) with t ≤ 8.
  - Lemma N's combinatorial core by brute force over Z_e^j (t ≤ 4, e ≤ 6, j ≤ 2t + 1): 0 mismatches. At
    j = 2t + 1 the only solutions are the j = 2t ones padded with a zero.

How this plugs into the chain (S2 conjecture + S1 class ⇒ NO): it certifies the bottom layer of S1. Theorem B, and
through it Theorems D, E, F, R*, B♭ and Chain Theorem CH, use M1/M2/N/W as black boxes. Those are now checked twice
(review_deepen.md and here), with an independent proof. Nothing here touches the S2 conjecture, which is equivalent
to NO_C (wave 59). **Step that fails at q = 27:** Lemma M1, step "branch points" (§2.4 below). For H_{1,3} at
q = 3^r, t = p = 3, and w* = (−1)^{t−s}s^s(t−s)^{t−s}/t^t has t^t = 0 in the denominator. The finite branch point
goes to ∞, every curve's cover is branched only over {0, ∞}, and the curves share the quadratic subfield F̄_3(√γ).
So M2 fails: the group has index 2 in S_3 × S_3, and the Frobenius coset forces loads in {1, 4}.

## 1. Setting

p a prime (or, §5.2, a prime power q = p^r); n = q − 1; 1 ≤ s < t, gcd(s,t) = 1; H_{s,t} = {diag(a^s, a^t, 1)}.
Fix integers u', v' with u'(t−s) − v't = 1, and u, v with sv − tu = 1.

- **Curves.** κ̃(x,y) = y^s x^{−t} is a surjective homomorphism T → F_q^* with kernel H_{s,t}. So the H_{s,t}-orbits on
  torus points are C_κ = {(κ^u a^s, κ^v a^t) : a ∈ F_q^*}, κ ∈ F_q^*, and a ↦ point is a bijection.
- **Lines.** Generic lines are y = αx + β with αβ ≠ 0, i.e. lines missing the three vertices; there are n² of them.
  - h_λ = diag(λ^s, λ^t, 1) sends (α, β) to (λ^{t−s}α, λ^tβ). This action is free, because λ^{t−s} = λ^t = 1 forces
    λ = 1.
  - The invariant g(α,β) = β^{t−s}α^{−t} is a surjective homomorphism (F_q^*)² → F_q^*. Its kernel has n elements and
    contains the orbit {(λ^{t−s}, λ^t)}, which also has n elements, so each fibre of g is one orbit.
  - ℓ_0(γ) := (γ^{v'}, γ^{u'}) has g = γ^{u'(t−s)−v't} = γ.
  - Hence **every generic line is h_λ ℓ_0(γ) for a unique (λ, γ) ∈ (F_q^*)²**.
- **Intersections.** Since C_κ is h_λ-stable, C_κ ∩ h_λℓ_0(γ) = h_λ(C_κ ∩ ℓ_0(γ)), and h_λ multiplies the parameter
  a by λ. The parameters of C_κ ∩ ℓ_0(γ) are the roots in F_q^* of

  P_κ(a) = κ^v a^t − κ^u γ^{v'} a^s − γ^{u'}.

## 2. Lemma M1 (one curve), proof from scratch

**Lemma M1.** Assume p ∤ st(t−s). Let L = F̄_p(γ) and N_κ the splitting field of P_κ over L. Then:
- Gal(N_κ/L) = S_t on the t roots.
- N_κ/L is unramified outside {0, ∞, γ_κ*}, with γ_κ* = w*/κ and w* = (−1)^{t−s}s^s(t−s)^{t−s}t^{−t}.
- Inertia over γ_κ* is generated by a transposition, over 0 by an element of cycle type (s)(t−s), and over ∞ by a
  t-cycle.
- The Galois closure is tame.

### 2.1 Normal form
Choose ρ ∈ L̄ with ρ^s = κ^{−u}γ^{u'−v'}. Then a = ρY turns P_κ into γ^{u'}(σY^t − Y^s − 1), with σ = κ^vρ^tγ^{−u'}.
Compute σ^s = κ^{sv−tu}γ^{t(u'−v')−su'} = κγ. With Z = 1/Y the equation becomes

  f(Z) := Z^t + Z^{t−s} = σ,

and the roots of P_κ are a_i = ρ/Z_i. Put L_σ = F̄_p(σ), so that [L_σ : L] = s and L_σ/L is Kummer, ramified only over
γ ∈ {0, ∞}. ρ^s is a constant times a power of σ, so K := L_σ(ρ) is Kummer over L_σ, ramified only over σ ∈ {0, ∞}.
Since σ ∈ L(ρ), K = L(ρ). (Exponent identity checked for all coprime (s,t), t ≤ 8: `symbolic_checks.py` §1.)

### 2.2 The polynomial cover f: P¹_Z → P¹_σ
- **Critical points.** f'(Z) = Z^{t−s−1}(tZ^s + (t−s)). Since p ∤ t(t−s), the s roots Z'_i of tZ^s + (t−s) are
  simple, and since p ∤ s they are distinct. Their critical values are f(Z'_i) = Z'^{t−s}_i(1 + Z'^s_i) = (s/t)Z'^{t−s}_i.
  - Distinct: Z'_i = ζ^iZ'_1 with ζ a primitive s-th root of 1, and gcd(t−s, s) = 1.
  - Nonzero: Z'^s_i = −(t−s)/t ≠ −1 because p ∤ s.
  - s-th power: (s/t)^s(−(t−s)/t)^{t−s} = w*.
  - Other finite critical points: Z = 0 only (when t − s ≥ 2), with value 0.
- **Ramification.**
  - Over σ'_i := f(Z'_i): one point of index 2 and t − 2 unramified points.
  - Over 0: Z = 0 with index t − s, and s unramified points (the roots of Z^s = −1).
  - Over ∞: one point of index t.
  - All indices are prime to p, so the cover is tame and its Galois closure M is tame (Abhyankar's lemma: compositum
    of tame extensions is tame).
- **Inertia as permutations.** In a tame extension the inertia group I is cyclic, and its orbits on the fibre
  correspond to the places above, with orbit length equal to the ramification index. So the generator acts as:
  a transposition over σ'_i, cycle type (t−s)(1^s) over 0, and a t-cycle over ∞.
- **Primitivity.** Suppose F̄_p(Z) ⊋ E ⊋ L_σ. By Lüroth, E = F̄_p(h).
  - Only one place of F̄_p(Z) lies over σ = ∞, so only one place of E lies over σ = ∞. Moving it to h = ∞ by a Möbius
    map makes h a polynomial (its poles lie over σ = ∞, so at Z = ∞), and σ = g(h) a polynomial.
  - Then 1 < b := deg h < t. Since p ∤ deg g (deg g divides t), g' is nonconstant and has a root c₀.
  - Every root Z₀ of h − c₀ satisfies f'(Z₀) = g'(c₀)h'(Z₀) = 0, so it is a critical point with value g(c₀).
    Distinct critical points have distinct values, so h − c₀ = c(Z − Z₀)^b.
  - Then ord_{Z₀}f' ≥ (b − 1) + b ≥ 3. Every Z'_i is a simple zero of f', so Z₀ = 0, h = cZ^b + c₀, and b divides
    both exponents t and t − s of f. So b | gcd(t, t−s) = 1, a contradiction.
  - Hence Gal(M/L_σ) is primitive on the t roots. It contains a transposition, so it is S_t (Jordan).

### 2.3 Descent to L
N_κ(ρ) = L(ρ, Z_1..Z_t) = MK, because a_i = ρ/Z_i. K/L_σ is abelian (Kummer, with μ_s ⊂ F̄_p), so M ∩ K is Galois
over L_σ with abelian group S_t/N_0. It is unramified over σ'_1 because K is. If N_0 ≠ S_t, then N_0 ⊇ A_t and N_0 is
proper, so N_0 = A_t. The transposition inertia generator over σ'_1 is not in A_t, so it maps nontrivially and
M ∩ K is ramified there: contradiction. So M ∩ K = L_σ and Gal(MK/K) ≅ Gal(M/L_σ) = S_t.

Restriction Gal(MK/K) → Gal(N_κ/L) is injective (an element fixing all a_i and ρ fixes all Z_i). It is compatible
with a_i ↔ Z_i. Gal(N_κ/L) ⊆ S_t, so Gal(N_κ/L) = S_t.

### 2.4 Branch points and inertia over L
MK/L is unramified outside the images of the branch points of M/L_σ, K/L_σ and L_σ/L, namely γ ∈ {0, ∞} ∪ {σ'^s_i/κ}
= {0, ∞, w*/κ}. The same holds for N_κ ⊂ MK. Over γ* = w*/κ:
- L_σ/L is unramified (s places σ'_1..σ'_s), and so is K.
- The inertia group of a place P of MK over γ* therefore lies in Gal(MK/K), and restricts to the inertia of M at
  P ∩ M, which is a transposition of the Z_i.
- Since this element fixes ρ, it acts on the a_i as the same transposition.

(Exact check: up to a monomial in γ, κ, the discriminant of P_κ is the linear form t^t(−1)^sκγ − (−1)^t(t−s)^{t−s}s^s.
So γ* is a simple zero, which means one double root, i.e. a transposition. See `symbolic_checks.py`; numerically,
the zero set of the discriminant on F_q^* is exactly {w*/κ} in all 93 prime-field runs of `cheb.c`.)

**This is the step that fails when p | t.** The γ-coefficient t^t of the linear form vanishes, so the discriminant
becomes a unit times a monomial in γ. There is no finite branch point besides 0, and the quadratic resolvent is
F̄_p(√(cγ^b)) with the same b for every κ (`symbolic_checks.py` §5).

### 2.5 Inertia over 0 and ∞ (Newton polygon)
Valuations at γ = 0 of the coefficients of a^0, a^s, a^t are u', v', 0. At abscissa s the segment from (0,u') to
(t,0) has height u'(t−s)/t = v' + 1/t, so the point (s,v') lies strictly below it. The Newton polygon has two edges:
- s roots of valuation ν_A = (u'−v')/s;
- t − s roots of valuation ν_B = v'/(t−s).

The difference is ν_A − ν_B = (u'(t−s) − v't)/(s(t−s)) = 1/(s(t−s)). Both fractions are in lowest terms:
- t(u'−v') ≡ 1 (mod s);
- −sv' ≡ −tv' ≡ 1 (mod t−s).

The extension is tame (degree | t!, p ∤ t!; under remark 1, the Galois closure has inertia of order dividing
lcm(s, t−s, t, 2) prime to p). A root of valuation n/d in lowest terms generates an extension of F̄_p((γ)) of degree
divisible by d, so its inertia orbit has length divisible by d. With exactly s (resp. t − s) roots on each edge, the
inertia generator has cycle type (s)(t−s).

At ∞ the middle point lies strictly above the segment, giving one edge of slope with denominator t (gcd(u',t) = 1
since −su' ≡ 1 mod t), hence a t-cycle. ∎

## 3. Lemma M2 (k curves), proof from scratch

**Lemma M2.** Let κ_1..κ_k ∈ F_q^* be distinct and assume p ∤ st(t−s). Then the compositum N of the N_{κ_i} has
Gal(N/L) = S_t^k. Over γ = 0 its ramification index is exactly s(t−s).

*Proof.* Induction on k. Let A = N_{κ_1}⋯N_{κ_{k−1}}, B = N_{κ_k} and E = A ∩ B, which is Galois over L. Then
Gal(AB/L) = Gal(A/L) ×_{Gal(E/L)} Gal(B/L) (fibre product). Suppose E ≠ L.
- Gal(E/L) = S_t/N_0 with N_0 ⊲ S_t proper. The proper normal subgroups of S_t (1, A_t, and V_4 for t = 4) contain
  no transposition.
- So the inertia generator of B over γ_{κ_k}* has nontrivial image in Gal(E/L), and E is ramified over γ_{κ_k}*.
- But A is unramified there, because its branch points are 0, ∞ and the w*/κ_i (i < k), all ≠ w*/κ_k. So E ⊂ A is
  unramified there too. Contradiction.

Hence E = L and the group is S_t^{k−1} × S_t. Over 0, the inertia group of N is cyclic (tame) and surjects onto the
inertia of each N_{κ_i}, which is cyclic of order lcm(s, t−s) = s(t−s). The order of an element of a product is the
lcm of the component orders, so the index is s(t−s).

*Arithmetic group.* All P_κ have coefficients in F_q(γ). The arithmetic group contains the geometric group as a
normal subgroup and embeds in S_t^k, so it equals S_t^k. The constant field of N over F_q(γ) is F_q, so every curve
defined from N below is geometrically irreducible over F_q. ∎

## 4. Lemma W (the tuple curve), proof

For a curve sequence c⃗ = (c_1..c_j) with multiplicities j_c ≤ t on k distinct curves, let G_X ≤ S_t^k be the
stabiliser of an ordered tuple of j distinct roots (j_c from curve c), and X the smooth projective curve over F_q with
function field N^{G_X}. Then π: X → P¹_γ has degree D = Π_c (t)_{j_c} ≤ t^j. X is geometrically irreducible because
S_t^k is transitive on such tuples (M2).

- **(W1)** Riemann–Hurwitz is tame, with branch locus ⊆ {0, ∞, γ*_c}, i.e. k + 2 points. Each contributes
  Σ(e_P − 1) = D − #fibre ≤ D − 1. So 2g − 2 ≤ −2D + (k+2)(D−1) < kD.
- **(W2)** For γ_0 ∉ {0, ∞}, P_κ has unit leading and constant coefficients, so each a_l and 1/a_l is integral at
  every place over γ_0. Hence supp div(Π a_l^{m_l}) ⊆ π^{−1}{0, ∞}, which has at most 2D points, and
  2g − 2 + N ≤ (k + 2)D ≤ (j+2)D.
- **(W3)** Over γ_0 ∈ F_q^* \ {γ*_c} the specialised polynomials are separable. The places over γ_0 correspond, as a
  Frobenius set, to the ordered tuples of distinct roots, so F_q-points correspond to tuples in (F_q^*)^j.
  Exceptional fibres: at most (k+2)D points of X; at most kD tuples over the γ*_c.
- **(W4)** Trivial m⃗: |T − q| ≤ |#X(F_q) − q − 1| + 1 + (2k+2)D ≤ (jD + 2)√q + (2j+2)D + 1 ≤ (j+4)D√q, using
  √q ≥ 2j + 3.
- **(W5)** Non-degenerate m⃗ (F = Π a_l^{m_l} not a constant times an e-th power in F̄_p(X)): χ∘F defines a
  geometrically nontrivial tame rank-one sheaf on X \ supp F, whose H^1_c has dimension 2g − 2 + N and weights ≤ 1
  (Weil). So |Σ_{P ∈ X(F_q) \ supp} χ(F(P))| ≤ (2g−2+N)√q. Passing from that sum to T changes at most 2kD + 2D terms
  (points and tuples over the γ*_c, plus points over 0 and ∞ outside the support). Hence
  |T| ≤ (j+2)D√q + 2(j+1)D ≤ (j+4)D√q.

Identity used as a check: for j = 1, T = q − 2 exactly. Each of the q − 1 points of C_κ lies on q − 2 generic lines,
and the λ-action divides the incidences by n. Equivalently, X ≅ P¹: R–H gives 2g − 2 = −2t + (t−2) + (t−1) + 1 = −2.
Confirmed in every run (`fixsum`).

## 5. Lemma N and Theorem B

### 5.1 Lemma N (bad characters), proof

**Lemma N.** Let j ≤ 2t, j_c ≤ t, Σm_l ≡ 0 (mod e), and suppose F = cG^e in F̄_p(X). Then either all m_l ≡ 0, or
j = 2t and the configuration is two full curves with m ≡ a on one and m ≡ −a on the other. In the latter case F is
constant.

*Proof.* Work in N ⊇ F̄_p(X). Let P be a place of N over 0, so ord_P γ = s(t−s) by M2. For a root a:
- ord_P a = s(t−s)ν_A = (u'−v')(t−s) on the A-edge;
- ord_P a = s(t−s)ν_B = v's on the B-edge;
- the difference is 1.

So ord_P F = v's·Σ_l m_l + Σ_{l ∈ A(P)} m_l ≡ Σ_{l ∈ A(P)} m_l (mod e), and this must be ≡ 0.

For g ∈ Gal(N/L) = S_t^k, A(gP) = g·A(P), so the condition holds for every k-tuple of s-subsets (A_c). Extend m by 0
to unmarked roots. Fixing A_{c'} for c' ≠ c, the sum over A_c is a constant r_c independent of the s-subset A_c, and
Σ_c r_c ≡ 0. Because 1 ≤ s ≤ t − 1, two s-subsets differing in one element exist for any pair x ≠ y of roots of c,
so m(x) ≡ m(y). Thus m is constant on each curve, and zero on every non-full curve. With full curves of values a_i:
- Σ m = tΣa_i ≡ 0 and Σ r = sΣa_i ≡ 0, hence Σa_i ≡ 0 since gcd(s,t) = 1;
- j ≤ 2t − 1 allows at most one full curve, so m ≡ 0;
- j = 2t allows two full curves, with a_2 ≡ −a_1.

In the degenerate case, Π_{roots of P_κ} a = (−1)^{t+1}γ^{u'}κ^{−v}, so F ≡ (κ'/κ)^{va} times e-th powers, and χ∘F
is constant. ∎

Checks:
- Brute force over Z_e^j (`symbolic_checks.py` §4): the combinatorial core has exactly the stated solution set for
  all patterns with j ≤ 2t, t ≤ 4, e ≤ 6 (0 mismatches).
- Analytic side, independent of the proof (`charsum.py`): the set of m⃗ with |T| > p/2 equals the predicted
  degenerate set in all 17 configurations, e.g. (1,2), e = 8: 7 = 7; (1,4), e = 2, pattern (4,4): 1 = 1. On that set
  |T|/#tuples = 1.0000.

### 5.2 Theorem B, constant 5(j+4)

Statement (deepen.md §3.4): for j ≤ t and p ≥ (2j+3)², |M_j − μ^j| ≤ 5(j+4)t^je^{j−1}μ^jp^{−1/2}.

*Proof.*
- **Fourier expansion.** Expand 1[[b] ∈ B_c] = Σ_m B̂_c(m)χ^m(b). Summing over λ gives
  M_j = n^{−1}Σ_{c⃗}Σ_{Σm≡0}ΠB̂_{c_l}(m_l)T(c⃗,m⃗), because Σ_λ χ(λ)^{Σm} = n·1[Σm ≡ 0].
- **Trivial m⃗.** These give n^{−1}μ^j·(q + O((j+4)t^j√q)), and |T/n − 1| ≤ ((j+4)t^j√q + 1)/n.
- **Non-trivial m⃗.** These are non-degenerate by Lemma N (j ≤ t ≤ 2t − 1), so |T| ≤ (j+4)t^j√q. Their weight is
  bounded as follows. With ν(m) = Σ_c|B̂_c(m)| ≤ μ, Parseval gives Σ_m|B̂_c(m)|² = β_c. Cauchy–Schwarz, together with
  #{c : β_c > 0} ≤ eμ, gives Σ_mν(m) ≤ Σ_c√(eβ_c) ≤ eμ. So the weight is ≤ (Σν)^{j−1}max ν ≤ e^{j−1}μ^j.
- **Total.** μ^j[(j+4)t^j√q(1 + e^{j−1}) + 1]/(q−1) ≤ μ^j(j+4)t^je^{j−1}(2√q + 1)/(q−1).
  Since (2√q + 1)/(q−1) ≤ 5/√q for q ≥ 4, this is ≤ 5(j+4)t^je^{j−1}μ^jq^{−1/2}. ∎

The constant is correct, with room to spare (3(j+4) would do for q ≥ 49).

### 5.3 Extension to F_q and why it does not touch q = 3^r

Nothing in §1–§5.2 uses that q is prime. The characteristic enters only through p ∤ s, t, t − s:
- simplicity and distinctness of the Z'_i;
- p ∤ deg g in the primitivity argument;
- tameness of every inertia group (orders 2, s, t − s, t, which also gives p ≠ 2);
- tameness in R–H and Weil.

So **Theorem B holds over F_q whenever char F_q ∤ st(t−s)** (solid).

Consequence for the q = 3^r test. H_{1,3} ≤ T(F_{3^r}) has representations H_{s',t'} with (s',t') ≡ w(1,3)
mod (q−1) and gcd(w, q−1) = 1. If s' ≤ (q−1)/3, then t' ≡ 3s' forces t' = 3s' (divisible by 3) among
representatives in (0, q−1). So every representation with 3 ∤ s't'(t'−s') has max(s',t') > (q−1)/3, and the error
5(j+4)t'^j/√q is ≥ q^{j−1/2}/3^j: vacuous. Example at q = 27: H_{1,3} = H_{17,25}, with 3 ∤ 17·25·8. The class
results therefore say nothing about the q = 3^r examples, as required. The obstruction is the minimal width t = 3 = p,
i.e. §2.4.

## 6. Numerics (all with own code)

### 6.1 Chebotarev, prime fields (`scripts/cheb.c`, `scripts/run_cheb.py`, `out/cheb_full.txt`)
Statistic: the joint law over γ ∈ F_p^* (excluding the k branch points) of (Fix, sign) for each curve, compared with
the uniform law on S_t^k. "Ratio" is TV divided by the mean TV of 30 multinomial samples of the same size from the
predicted law.

| p | k = 1 ratio | k = 2 ratio | k = 3 ratio | max \|sign corr\| |
|---|---|---|---|---|
| 1009 | 0.03–0.72 | 0.04–1.13 | 0.13–0.98 | 0.003 |
| 4001 | 0.02–0.60 | 0.04–1.12 | 0.07–1.01 | 0.001 |
| 10007 | 0.01–0.82 | 0.01–0.97 | 0.29–1.00 | 0.000 |
| 30011 | 0.01–0.62 | 0.01–0.80 | — | 0.000 |

Structured pairs (κ = ±1; κ = g, g³ non-squares, so not s-th powers for s = 2), at p = 4001 and 10007, for
(1,3), (2,3), (1,5), (2,5): ratios 0.18–1.02, sign correlation ≤ 0.001.

Every run: branch locus = {w*/κ}; Σ_γ Fix = p − 2; no (Fix, sign) pair incompatible with S_t. No proper subdirect
product is visible. By Goursat, any such subgroup of S_t × S_t would have to identify a nontrivial quotient (sign,
the S_3 quotient of S_4, or all of S_t), and each of these changes the (Fix, sign) law by ≥ 1/4 in TV.

### 6.2 Characteristic 3 and 5 (`out/cheb_full.txt` Parts 3–5, `out/cheb_extra_char3_t5.txt`)

| field, (s,t) | condition | single curve | pair κ = ±1 | verdict |
|---|---|---|---|---|
| 3^r, (1,3), r = 2..8 | 3 \| t | TV ≤ 0.04, S_3-like (AGL(1,3) ≅ S_3) | sign corr **−1 (r odd), +1 (r even)**; TV(S_3²) = 0.50; TV(index-2 coset) 0.0256 → 0.0001 | M2 fails; loads {1,4} at r odd |
| 3^r, (1,3), random κ pair | 3 \| t | — | sign corr = χ_2(κ_1κ_2) = ±1 exactly | same |
| 3^r, (1,4) | 3 \| t − s | TV → 0 | sign corr ±1, TV = 0.5 constant | M2 fails |
| 3^r, (2,5) | 3 \| t − s | — | sign corr +1, TV = 0.75 constant | M2 fails |
| 5^r, (1,5), r = 2..5 | 5 \| t | TV = 0.4167 constant (not S_5) | sign corr +1, TV = 0.88 | M1 fails |
| 3^r, (1,2) | 3 ∤ st(t−s) | — | TV ≤ 0.0002 | holds |
| 3^r, (1,5), r = 5..9 | 3 ∤ st(t−s) | TV 0.049 → 0.0025 | sign corr 0.000, Fix covariance ≤ 0.0012, TV 0.28, 0.12, 0.068, 0.035 (∝ q^{−1/2}) | holds (S_5²) |
| 5^r, (1,3) | 5 ∤ st(t−s) | — | sign corr → 0, TV 0.068 → 0.011 | holds |

The (1,5) pair at 3^r has TV about twice the sampling scale, while random pairs at 3^r and ±1 pairs at primes of
equal size are at the sampling scale. The excess decays like q^{−1/2}, so it is a secondary term of Chebotarev size,
not a smaller group (a smaller group gives a constant TV ≥ 1/4). Label: data.

**The q = 27 mechanism, concretely.** For s = 1, t = 3 in characteristic 3, f(Z) = Z³ + Z² has disc(f − σ) = 4σ − 27σ²
= σ. So N_κ ⊇ F̄_3(√σ) = F̄_3(√(κγ)) = F̄_3(√γ) for every κ: the two curves share their quadratic subfield. The
arithmetic sign of Frobenius is χ_2(κγ)·const, hence sgn_{+1}·sgn_{−1} = χ_2(−1) = −1 for r odd. One cubic is then
odd (exactly 1 root) and the other even (0 or 3 roots), so the generic loads are 1 or 4. With the vertices this gives
the (1..4)-sets at q = 27 and 243 (deepen.md §7). At primes the same pair has independent signs (corr 0.000), and the
loads 0 + 0 occur with density 1/9.

### 6.3 Character sums (`scripts/charsum.py`, `out/charsum.txt`)
17 configurations, p = 3001 and 4001, s = 1, 2, …; random κ (including non-s-th powers); patterns up to (4,4) and
(3,2) for t = 5; e ∈ {2, …, 8}; 2088 non-trivial m⃗.
- Degenerate set = predicted set in 17/17 configurations.
- Max non-degenerate |T|/(D√p) = 0.456 (bound j + 4).
- Max |T_0 − p|/(D√p) = 0.158 (bound j + 4).

### 6.4 Exact checks (`scripts/symbolic_checks.py`, `out/symbolic_checks.txt`)
Run for all coprime (s,t) with t ≤ 8:
- exponent identities;
- the trinomial discriminant formula (checked against sympy);
- the discriminant is linear in γ with root w*/κ;
- critical values distinct, nonzero, s-th power w*;
- Newton gap 1/t, slope difference 1/(s(t−s)), lowest terms.

Lemma N core: 0 mismatches. For p | t, the γ-term of the discriminant vanishes (cases (1,3), (2,3), (1,6) in
characteristic 3; (1,5), (2,5) in characteristic 5; (1,4) in characteristic 2).

## 7. Claims and labels

| claim | label |
|---|---|
| Lemma M1 (S_t; transposition / (s)(t−s) / t-cycle; branch points 0, ∞, w*/κ) under p ∤ st(t−s) | **solid** (§2) |
| Lemma M2 (S_t^k; ramification index s(t−s) over 0) | **solid** (§3) |
| Lemma W (2g − 2 + N ≤ (j+2)D; \|T − q\|, \|T\| ≤ (j+4)D√q, q ≥ (2j+3)²) | **solid** (§4) |
| Lemma N (classification of bad characters, j ≤ 2t) | **solid** (§5.1) |
| Theorem B with constant 5(j+4) | **solid** (§5.2) |
| Extension of all of the above to F_q, char ∤ st(t−s) | **solid** (§5.3) |
| q = 3^r: every representation of H_{1,3} with 3 ∤ s't'(t'−s') has width > (q−1)/3 | **solid** (§5.3) |
| Failure mechanism at q = 3^r, H_{1,3}: common quadratic subfield F̄_3(√γ), coset forcing loads {1,4} | **solid** (§6.2) + data |
| Failure when p \| t − s ((1,4), (2,5) in char 3) and p \| t ((1,5) in char 5) | **data** (exact counts) |
| (1,5) at q = 3^r: excess TV decays like q^{−1/2} | **data / heuristic** reading |

The deepen.md attribution stands: M1 is classical in substance (S. D. Cohen 1980 for trinomials; not re-read here),
and M2 is a standard Goursat/branch-point argument. Lemma N's exact classification at j = 2t and the exact use of
the ramification index s(t−s) are not found in the repo / literature read.

## 8. Place in the chain, and the route

- **S1 (class theorem).** This memo certifies the monodromy layer under Theorem B. That layer is used by Theorems
  D, E, F, R* (deepen.md), B♭, C♭ (deepen2.md) and by Chain Theorem CH (S2-conjecture memo §5) as a black box.
  Status after this check: M1/M2/W/N/B **solid; third independent pass (deepen.md, review_deepen.md, this memo)**.
- **S2 conjecture.** Untouched. It is equivalent to NO_C (wave 59).
- **q = 27.** The failing step is Lemma M1 §2.4/§2.2 for the minimal width t = 3 = char: no finite branch point
  w*/κ, so the Goursat argument of M2 has no separating ramification, and the group is index 2 in S_3 × S_3. All
  other representations of the same subgroup have width > (q−1)/3 and Theorem B is vacuous there.
- ROUTE TO PROOF: **no**. The lemmas are correct, but they only feed the restricted class S1. The missing link is the
  S2 bridge, which is unproved and equivalent to the problem.

## AGY check (for novelty_log.md)

Asgarli–Ghioca–Yip, *Blocking sets from a union of plane curves*, arXiv:2510.15332 (v2), Des. Codes Cryptogr. 94
(2026) 217. Not re-fetched for this memo (review.md item 17 re-checked the statements against the arXiv v2 HTML); statements as recorded in deepen.md §1, deepen2.md §1 and the two reviews
(Thm 1.2: q odd, < c₀ log q conics never block; Thm 1.3: char > d, ℓ(q) → ∞; Thm 3.1: bounded total degree with
reflexive components is not blocking for q large, via Entin's Chebotarev theorem; Thm 1.4: ≍ c_d log q curves of
degree d can block).

- **Overlap.** AGY's proof of Thm 3.1 also rests on Chebotarev for the full-cycle class in S_{d_1} × ⋯ × S_{d_m},
  i.e. on the monodromy of the incidence cover of lines with a union of curves being the full product. That is
  Lemma M2 in the special case of the curves y^s = κx^t, with explicit branch data. For a bounded number of curves of
  bounded degree, M1/M2 add nothing to AGY.
- **Beyond AGY.** (i) M2 is used with k unbounded, up to ≍ Ce curves, and Lemma W gives explicit, uniform constants
  (j+4)t^j√q. AGY's Chebotarev error is O_{d̃}(q^{−1/2}), with constants not explicit in the total degree. (ii) Lemma N classifies
  the degenerate multiplicative characters on the tuple curves. This is used for the index-e coset statistics of
  Theorem B, which have no counterpart in AGY. (iii) The characteristic condition p ∤ st(t−s), and the exact failure
  for p | t, p | t − s or p | s (review.md item 12), refine AGY's "p > d" for this family. AGY Remark 3.3 relaxes p > d to p ∤ (d−1) for nonsingular curves only; the curves y^s = κx^t are singular for t ≥ 3, so the refinement is not covered by Remark 3.3. At q = 3^r and t = 3 this is consistent with the
  Bruen–Fisher sharpness example cited by AGY.
- **Status for novelty_log.** No new class result is claimed in this memo. It is a verification, plus the remark
  that M1/M2/W/N/B hold over F_q with char ∤ st(t−s). Not found in the repo / literature read in that form.

## TRIED_LOG entry draft

```
### W60-monodromy-check — Independent verification of Lemmas M1, M2, N, W and Theorem B (torus monodromy)
- **Wave / dir:** wave 60, notes/research/2026-12-13_wave60_monodromy_check
- **Direction:** NO (structured class, Strategy 1), verification
- **Method & exact parameters:** proof rewritten from scratch (normal form sigma^s = kappa*gamma, f = Z^t + Z^{t-s},
  Lueroth/critical-value indecomposability, Jordan, descent via M cap K, branch point w*/kappa, Newton polygons,
  Goursat with distinct transposition branch points, tame Riemann-Hurwitz, Weil for Kummer sums, valuation argument
  over gamma = 0 with ramification index s(t-s)); Chebotarev (Fix, sign) statistics with own GF(p^r) code at
  p = 1009..30011 and q = 3^2..3^9, 5^2..5^5; all character sums T(c, m), m in Z_e^j, at p = 3001, 4001 (2088 sums);
  sympy checks of discriminant / critical values / Newton data for t <= 8; brute force of Lemma N core.
- **Outcome:** lemmas CORRECT, no gap; constant 5(j+4) correct (3(j+4) suffices). Sharpening: everything holds over
  F_q with char not dividing s t (t-s). Failure is exact when char | t or char | t-s: at q = 3^r, (1,3), sign
  correlation of the pair kappa = +-1 is -1 (r odd) / +1 (r even), TV to S_3^2 = 0.5, TV to index-2 coset -> 1e-4;
  (1,4), (2,5) in char 3 and (1,5) in char 5 also collapse; (1,5) in char 3 is full S_5^2. Every representation of
  H_{1,3} over F_{3^r} with 3 not dividing s't'(t'-s') has width > (q-1)/3, so Theorem B is vacuous there.
  Primes: TV/random-baseline <= 1.13, |sign corr| <= 0.003, branch locus = {w*/kappa}, sum Fix = p - 2.
  Lemma N: degenerate set = predicted set in 17/17 configurations; max nondegenerate |T|/(D sqrt p) = 0.46.
- **Why it stopped:** finished (verification). Restricted class only; S2 bridge untouched.
- **Untried variants:** exact rational certificate for Theorem F LP; Katz-type monodromy for the Kummer family
  over class tuples (SR hypothesis); Lemma N at j = 2t+1 (brute force: only padded j = 2t solutions).
```
