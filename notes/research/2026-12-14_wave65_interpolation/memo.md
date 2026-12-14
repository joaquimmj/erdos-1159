# Wave 65 — the interpolation / directional-resultant tool for general C: clean form, reach, and where it stops

Date 2026-12-14. Branch `dev`. Direction: NO (lower bound) for Erdős #1159 at primes.
Input: the external notes (research/alteration, bf806bc), read-only copy, notes `deficit.md`, `triple_defects.md`,
`square_cost.md`, `double_defects.md`, `upper_repair.md`, `mixed_packing.md`; wave 64 reviews
(`2026-12-14_wave64_review_central`, `…_amplification`), wave 63 judge, `STATE.md`. TRIED_LOG rows consulted before
writing: W28-p6-cap4prime, W33-sdp-prime-axioms, W34-c2, W37-mine-blocking, W37-mine-polynomial, W37-recombine,
W40-defect-ilp, W42-coresecant, W43-pencil-variance-ladder, W54-tangent-census, W55-D3-lemma, W61/W62 Rédei rows,
W64-review-central (and BARRIERS_INDEX for Blokhuis / Ball / Rédei / lacunary).
Literature anchor: Asgarli–Ghioca–Yip, arXiv:2510.15332, Des. Codes Cryptogr. 94 (2026) 217.

Labels: **PROVED** (proof written here, tested numerically), **SKETCH**, **HEURISTIC**, **NUMERICAL**, **FALSE**.
Notation: p prime, N = p²+p+1, S ⊂ PG(2,p), s = |S|, α = s/p, y_L = |L ∩ S| (load), t_i = #{L : y_L = i},
τ_i = t_i/N (type), C = cap, T = s − p − 1. U = X^p − X, V = Y^p − Y. D = u∂_X + v∂_Y.

## 0. Bottom line

1. **The tool has a clean general form (Theorem G, §1, PROVED).** For a weighted multiset Γ of n affine lines of AG(2,p)
   that covers every point t times up to deficits d_P, and an auxiliary polynomial A of degree e absorbing the deficits
   (e ≤ ⌊(Σ d_P(d_P+1))^{1/2}⌋), put k = n + e − tp (the *excess*). If k < p, then A·G = Q(X,Y;U,V) for a unique form Q of
   degree t in (u,v) and base degree ≤ k, and every irreducible factor of Q is a pencil (or parallel class), a dual curve
   of degree ≤ t (which costs e ≥ p + 1 − t), or a non-invariant factor (r, j) with Σ_ℓ a_ℓ² ≤ (2r+1)j − r. Consequence
   (Cor. G1): 2t·k ≥ t(p+1) − e when no pencil is available; with weights and one factor (Cor. G2): Σ w_ℓ² ≤ (2t+1)k − t.
   Every lemma was tested directly by computing and factoring Q at p = 5, 7, 11, 13 (`out/qform.txt`, `out/lemma23.txt`).
2. **Primality enters at exactly one place and it defines a window (PROVED, §1.5).** Over F_q, q = p₀^h, everything holds
   verbatim *provided the excess is below the characteristic*: k < p₀. Over a prime field the window is [ (p+1)/2 − e/2t , p ),
   over F_{p₀²} it is empty for blocking sets (k ≥ √q + 1 > p₀): for Baer subplanes DQ = 0 with exponents {0,1,p₀,p₀+1}
   (`out/nonprime_q.txt`). Outside the window the tool is silent even at primes: the natural "golden bound"
   s ≥ 1.618p obtained by applying Cor. G2 to the multiset Σ(y_L − 1)[L] (excess s − 1 ≥ p) is **FALSE** (projective
   triangle, p ≥ 11; `out/golden.txt`).
3. **For a (1..C)-set the tool gives the family A′_t (§2, PROVED)**: with L_t = Σ_L (t − y_L)_+(t − y_L + 1), e = ⌊√L_t⌋,
   if e < p − max(C,t) then 2ts + (2t+1)e ≥ (2t+1)tp + t. This is Theorem A of the external notes with a slightly sharper
   constant (+t) and three variants (pointed, subsets, any dual curve through the low lines instead of generic
   interpolation). Blocking is not needed, only the cap.
4. **Forbidden region in (C, α): only α < 3/2 (§3).** Combined with Σt_i = N, Σ i t_i = s(p+1), Σ i(i−1)t_i = s(s−1),
   the whole family A′_t removes exactly the Blokhuis range. C = 4: the type is forced (τ₁ = 2/3) and every A′_t with
   t ≥ 2 is vacuous on the whole window s = 2p + 5/2 ± √(6p + 9/4) (finite scan, primes p < 200: no size removed).
   C = 5..14: LP on a grid, feasible α-interval = [3/2, α_max(C)]. At the level of types, A′_t is *implied* by the three
   equations for C ≤ 7; it cuts off moment-feasible types only for C ≥ 8 (t = 2, 2.44 ≤ α < 2.5), C ≥ 11 (t = 3),
   C ≥ 14 (t = 4), never a whole α.
5. **Bootstrap (§4–5): no growth, and a precise reason.** Applying the tool to a load-defined line multiset
   Γ_g = Σ g(y_L)[L] needs its pencil sums c_g(P) to be flat off O(p) points. Lemma F (PROVED, exact, every projective
   plane): SS_within(S) + SS_within(off S) of c_g equals q(q²+q+1)·ρ_τ(g)², ρ_τ(g)² = residual variance of g after
   regression on y under τ. So the only types with flat statistics are the two-load types; for C = 4 the moments force
   the two-load type (1,4) with O(p) defect lines — this is why the external chain exists at C = 4 — and for C ≥ 5 they
   force nothing of the kind except within O(1) of the top of the window. On all 61 stored sets the off-S variance of the
   tangent count equals p·ρ² up to a factor in [0.66, 1.19] (`out/bootstrap.txt`); no iteration S → tangents → … is available.
6. **Reach.** The approach cannot reach all C, and in its present form it does not reach any C ≥ 5 at a generic α. It is
   not contradicted by the witnesses with cap ≈ 1.07 ln p (A′_t is vacuous or satisfied with a factor > 100 on them and on
   every Poisson profile), but for the same reason it says nothing there. Honest odds in §8.

## 1. The tool (PROVED)

### 1.1 Setting
Γ: finite multiset of affine lines ℓ = aX + bY + c over F_p, weights 1 ≤ w_ℓ ≤ p − 1, n = Σ w_ℓ, G = Π ℓ^{w_ℓ}.
Cover c(P) = Σ_{ℓ∋P} w_ℓ for P ∈ F_p². Fold t ≥ 1, deficit d_P = (t − c(P))_+, L_t = Σ_P d_P(d_P+1).
A ∈ F_p[X,Y] ∖ {0} with mult_P(A) ≥ d_P for all P, e = deg A. Such an A exists with e ≤ ⌊√L_t⌋ (the conditions number
L_t/2 < (e+1)(e+2)/2), but any A is allowed (e.g. a product of lines, or a low-degree curve through the deficient
points). Excess k = n + e − tp.

### 1.2 Lemma 1 (grid expansion)
F = A·G has multiplicity ≥ t at every point of F_p². Write F in the basis X^iY^jU^aV^b (i, j < p); this is degree-
preserving since the leading monomials X^{i+pa}Y^{j+pb} are distinct. Then every term has a + b ≥ t. Hence k ≥ 0, and if
k < p then F = Q(X,Y;U,V) with Q = Σ_{a+b=t} Q_{ab}(X,Y)u^av^b, deg Q_{ab} ≤ k, and Q is unique.
*Proof.* At P = (x₀,y₀): U = (X−x₀)^p − (X−x₀), so U^aV^b has order a+b at P with leading form (−1)^{a+b}ξ^aη^b. Let m₀
be the least a+b occurring and suppose m₀ < t. The order-m₀ part of F at P is (−1)^{m₀}Σ_{a+b=m₀}P_{ab}(P)ξ^aη^b = 0, so the
reduced polynomials P_{ab} vanish on F_p², hence are 0. If k < p, a + b > t is impossible because p(a+b) ≤ tp + k. ∎

### 1.3 Lemma 2 (multiplicity transfer) and Lemma 3 (squared multiplicities)
**Lemma 2.** Let R be a form of degree r in (u,v) with coefficients of degree < p in (X,Y), R* = R(X,Y;U,V),
ℓ = Y − mX − c a rational line, 1 ≤ a ≤ p − 1. Then ℓ^a | R* ⇔ R ∈ (ℓ, v − mu)^a (for X − c: (X − c, u)^a).
*Proof.* The substitution Y' = Y − mX − c, v' = v − mu is compatible with (U,V) ↦ (U, V − mU) and with D, so let
ℓ = Y. Write R = Σ γ_{ib}(X)Y^iu^{r−b}v^b. As V = −Y(1 − Y^{p−1}), modulo Y^a (a ≤ p−1):
R* ≡ Σ_m Y^m Σ_{i+b=m}(−1)^bγ_{ib}(X)U^{r−b}. The U-adic expansion with digits of degree < p is unique and the
exponents r − b are distinct, so Y^a | R* ⇔ γ_{ib} = 0 for i + b < a. ∎
For base degree ≥ p the statement fails (the kernel of R ↦ R* is generated by uV(Y) − vU(X)); `out/lemma23.txt` shows
equality of the two spaces for all tested (p, r, j, a) with j < p and strict inclusion for j ≥ p, a ≥ 2.

**Lemma 3.** Let R be irreducible over the algebraic closure, of degree r ≥ 1 in (u,v) and base degree j < p, with
DR ≠ 0. Then Δ = Res_{(u,v)}(R, DR) is a non-zero polynomial of degree ≤ (r+1)j + r(j−1) = (2r+1)j − r, and
ℓ^{a_ℓ²} | Δ for every rational line ℓ, a_ℓ = multiplicity of ℓ in R*. Hence **Σ_ℓ a_ℓ² ≤ (2r+1)j − r**.
*Proof.* DR has base degree ≤ j − 1, so R ∤ DR and Δ ≠ 0 (Gauss). For ℓ = Y: R ∈ (Y,v)^a by Lemma 2; ∂_X preserves
(Y,v)^a and v∂_Y maps it into itself, so DR ∈ (Y,v)^a. Over F̄_p(X) the two curves in the (Y,v)-plane have multiplicity
≥ a at the origin, so their intersection number there is ≥ a², and the order of the resultant at Y = 0 is the sum of
the intersection numbers over that fibre. ∎ (This is `square_cost.md` (2); re-derived in wave 64; here tested on
random forms: ord_Y Δ ≥ a² and deg Δ = (2r+1)j − r in 60 cases.)

### 1.4 Lemma 4 (invariant factors — the prime-field step)
Let R be as in Lemma 3 but DR = 0. (R | DR already forces DR = 0 by base degrees.) Then R = Φ(u, v, uY − vX) for an
irreducible ternary form Φ of degree r; the multiplicity of the line Y = mX + c in R* is the multiplicity of Φ at
[1 : m : c]. Consequently
* r = 1: R* is the product of the p + 1 lines through a point (j = 1) or of the p lines of a parallel class (j = 0);
* r ≥ 2: deg R* = rp + j with 1 ≤ j ≤ r, and at most (r−1)(p+1) + 1 rational lines divide R*, counted with
  multiplicity (project the dual curve from a rational point of maximal multiplicity). So R* needs ≥ p + j − r ≥ p + 1 − t
  of its degree from A.
*Proof.* Put R̃(X) = R(X, mX + b; 1, m) over F̄_p(m,b). Then dR̃/dX = (DR)(X, mX+b; 1, m) = 0, so R̃ ∈ F̄_p(m,b)[X^p];
its X-degree is ≤ j < p, so R̃ = φ(m,b). Thus R(X,Y;1,m) = φ(m, Y − mX) and comparing the coefficients of X^l shows
that φ has total degree ≤ r, i.e. R = Φ(u,v,uY − vX). ∎ **This is the only use of p prime**: over F_q the same proof
needs j < char.

### 1.5 Theorem G and corollaries
**Theorem G (PROVED).** In the setting 1.1 assume k < p. Then Q = c(X,Y)·Π R_i^{μ_i} with R_i irreducible of degrees
(r_i, j_i), r_i ≥ 1, Σ μ_i r_i = t, deg c + Σ μ_i j_i ≤ k, and A·G = c·Π (R_i*)^{μ_i}, deg R_i* = r_ip + j_i. Each R_i is
(a) non-invariant, with Σ_ℓ a_{ℓ,i}² ≤ (2r_i+1)j_i − r_i; or (b) a pencil / parallel class; or (c) a dual curve of degree
r_i ≥ 2 using ≥ p + j_i − r_i of the degree of A. For every rational line, w_ℓ + mult_ℓ(A) = mult_ℓ(c) + Σ μ_i a_{ℓ,i}.
Each R_i* vanishes to order r_i on the grid: the decomposition splits A·G into multi-fold covers.

**Corollary G1 (deficit-tolerant Blokhuis–Ball bound; = Theorem A of `deficit.md`, constant sharpened).** Let
c₀ = max(max_P #{ℓ ∈ supp Γ : P ∈ ℓ}, 1 + max over parallel classes of #{ℓ ∈ supp Γ in the class}). If
e < p − max(c₀ − 1, t), no factor of type (b), (c) exists and
      **2t(n + e − tp) ≥ t(p+1) − e,   i.e.   n ≥ (t + ½)p + ½ − e(2t+1)/(2t).**                              (G1)
*Proof.* If k ≥ p there is nothing to prove. Otherwise every factor is non-invariant; with e_i the degree of A used by
R_i*, r_ip + j_i − e_i ≤ Σ_ℓ a_{ℓ,i} ≤ Σ_ℓ a_{ℓ,i}² ≤ (2r_i+1)j_i − r_i, so 2r_ij_i ≥ r_i(p+1) − e_i. One factor: r = t and
(G1). Two or more: k ≥ p + 1 − e/2, which is stronger. ∎ In particular **k ≤ p − e/2 forces Q = c·R with R irreducible
of degree t**.

**Corollary G2 (weights).** Under the hypotheses of G1, if k ≤ p − e/2 and all w_ℓ ≤ t, then **Σ_ℓ w_ℓ² ≤ (2t+1)k − t**.
*Proof.* a_ℓ ≥ w_ℓ − mult_ℓ(c), so Σ w_ℓ² ≤ Σ a_ℓ² + 2t·deg c ≤ (2t+1)(k − deg c) − t + 2t·deg c. ∎

**Window (PROVED).** Over F_q, q = p₀^h, Lemmas 1–3 hold with U = X^q − X for base degree < q, and Lemma 4 for base
degree < p₀. So Theorem G holds over F_q in the window k < p₀ and nowhere else: for k ≥ p₀ a factor with DR = 0 may be
any Φ(u,v,uY−vX; X^{p₀},Y^{p₀}). Blocking sets of PG(2,p₀²) have k ≥ p₀ + 1 (Bruen), so the window is empty there.
NUMERICAL (`out/nonprime_q.txt`): Baer subplanes of PG(2,9), PG(2,25): DQ = 0, exponents of X, Y in Q are
{0, 1, p₀, p₀+1}, the 13 (31) dual lines are not a pencil and s ≤ 3k − 1 fails; projective triangle of PG(2,9), k = 6:
DQ ≠ 0. Prime controls p = 7, 11: window non-empty, DQ ≠ 0, all exponents occur.

**Outside the window at primes: the "golden bound" is FALSE.** The multiset W = Σ(y_L − 1)[L] of a blocking set covers
every point off S exactly T times (and S T + p times), with n = Tp + s − 1, so t = T, e = 0, k = s − 1 ≥ p. If Cor. G2
applied, Σ(y_L − 1)² ≤ (2T+1)(s−1) − T would give s ≥ (p + 2 + √(5p² − 4p))/2 ≈ 1.618p for every blocking set without a
full line (no content, and no pencil because every point lies on a tangent). The projective triangle, s = 3(p+1)/2,
violates it for p ≥ 11 (and the multi-factor version (2T+3)(s−1) for p ≥ 31): `out/golden.txt`. Reason: for base degree
≥ p Lemma 2 only holds modulo a line-dependent multiple of uV(Y) − vU(X), and Lemma 4 admits factors in X^p, Y^p. The same
remark disposes of every "affine in y" weighting a(y − 1) + b: its excess is a(s − 1) ≥ p (this is the reason behind
W37-mine-blocking Lemma W "vacuous").

**Direct tests (NUMERICAL, `scripts/qform.py`, needs python-flint).** 94 instances: duals of blocking sets with s < 2p
(projective triangles p = 7, 11, 13; the stored (1..4)-set at p = 11 in three frames; 36 wave-64 (1..4)-sets at
q = 5, 7), annealed near-covers with t = 2, 3 (with and without a cap on pencils, with repeated lines), and a pencil
glued to a blocking dual. In every in-window instance: grid expansion, Σ r_i = t, Σ j_i ≤ k, deg R* = rp + j, invariant
factors are exactly pencils / parallel classes, Σ a² ≤ (2r+1)j − r, ℓ^{a²} | Δ and deg Δ = (2r+1)j − r, and (G1), (G2)
hold. Observation: uncapped annealing always returns pencils and parallel classes (the cheap covers); with pencils capped
at 4–7 lines, every near-cover found has k ≥ p − 1 (one irreducible factor of degree t, base degree p − 1), far above
the (p+1)/2 − e/2t that (G1) requires — see §8.

## 2. What a (1..C)-set gives (PROVED)

Dualise: fix a point O ∉ S and a chart of the dual plane in which O is the line at infinity. A point P ∈ S becomes an
affine line, a line L ∌ O an affine point covered y_L times, a line through O a parallel class with y_L members. So
n = s, c₀ ≤ C + 1 and (G1) reads:

**Theorem A′.** Let S ⊂ PG(2,p), p prime, with all loads ≤ C (blocking is *not* assumed), O ∉ S, t ≥ 1,
L_t^O = Σ_{L∌O}(t − y_L)_+(t − y_L + 1), and let e be the degree of any dual curve having multiplicity ≥ (t − y_L)_+ at
every L ∌ O (e = ⌊√L_t^O⌋ always works). If e < p − max(C,t), then

      2ts + (2t+1)e ≥ (2t+1)tp + t.                                                                          (A′_t)

Variants, all instances of (G1): **(pointed)** the lines through O are exempt, which changes L_t by O(p);
**(subsets)** any S′ ⊂ S satisfies the same with its own loads — for t = 1, with m₀ lines missed by S′ and
e = ⌊√(2m₀)⌋ < p − C: 2|S′| + 3e ≥ 3p + 1, i.e. m₀ ≥ (2/9)(3p/2 + 1/2 − |S′|)²; **(weights)** w: S → {1..t}, with (G2);
**(curve form)** the tangent lines of S, as points of the dual plane, lie on no curve of degree
e < min(p − C, (4/5)(5p/2 + 1/2 − s)); similarly for t ≥ 3 with multiplicities.
Limit form: E_t := (Σ_i (t−i)_+(t−i+1)τ_i)^{1/2} ≥ min(1, (2t/(2t+1))(t + ½ − α)_+) − o(1).

What replaces "t-fold blocking" for loads in 1..C is therefore exactly this: *the low-load lines must be numerous
enough, in the quadratic sense L_t ≥ ((2t/(2t+1))((t+½)p − s))², or else numerous enough to make the statement void
(L_t ≥ (p − C)²).* Consequences for tangents: t = 2 gives t₁ ≥ min((p−C)²/2, (8/25)(5p/2 − s)₊²); t = 3 gives
6t₁ + 2t₂ ≥ min((p−C)², (36/49)(7p/2 − s)₊²); in general a lower bound for the low-load moment L_t on the range
(t − ½)p < s < (t + ½)p.

Remarks.
* (PROVED) Random subsets carry no information: for a ρ-random S′ the t = 1 statement reads
  2Σ_iτ_i(1−ρ)^i ≥ (4/9)(3/2 − ρα)², and Σ τ_i x^i ≥ x^α ≥ (2/9)(3/2 − (1−x)α)² on the whole range by Jensen.
* (HEURISTIC) The deficit trade is quadratic (e ≈ √(2·#deficient points)), whereas adding points to S repairs tangents
  linearly. The curve form shows what would be needed to gain: tangent sets lying on dual curves of degree ≈ t₁/p. No
  mechanism forces this; W30-stepanov found the complement curve generic on prime witnesses.

## 3. Combination with the standard equations: the forbidden region

Type-level system: τ ≥ 0 on {1..C}, Στ_i = 1, Σ iτ_i = α, Σ i(i−1)τ_i = α² (so Var_τ(y) = α), plus (A′_t) for all t.
Moment window: α ∈ [α_min, α_max], α_{max/min} = (C ± √(C² − 4C))/2.

**Result 3.1 (C = 4; PROVED for the limit, NUMERICAL exact scan).** The type is forced: τ = (2/3, 0, 0, 1/3), α = 2.
t = 1: void (α > 3/2). t ≥ 2: L_t ≥ 2t₁ ≈ (4/3)p² > (p − 4)², so e ≥ p − C and (A′_t) is vacuous. Exact scan over all
integer types (t₁..t₄) for every s and every prime 5 ≤ p < 200 (`out/lp_region.txt`, part (c)): 1986 moment-feasible
sizes, 2 removed, both with s < (3p+1)/2. **Nothing is removed in the window s = 2p + 5/2 ± √(6p + 9/4).**

**Result 3.2 (C ≥ 5; NUMERICAL, LP on the grid α ∈ 0.005·Z, C = 5..14).** The system is feasible exactly for
α ∈ [3/2, α_max(C)] (grid values 1.5 … 3.615, 4.73, 5.79, 6.825, 7.85, 8.87, …). **Forbidden region = { α < 3/2 }**,
i.e. Blokhuis; it removes the bottom [α_min, 3/2) of every window with C ≥ 5 (known: W33). Mechanism (SKETCH): a type
with many tangents, e.g. supported on {1, a, a+1}, makes every A′_t with t ≥ 2 void or satisfied; the moments never
bound L_t from above. Exact scan for C = 5: primes 5 ≤ p < 48 (`out/lp_region.txt`): 830 moment-feasible sizes, 52 removed, all with s < (3p+1)/2.

**Result 3.3 (where A′_t says anything about types; NUMERICAL, LP).** min over moment-feasible types of E_t² is below
the bound β_t(α) only for: t = 2 and C ≥ 8 (C = 8: 2.44 ≤ α < 2.5, depth 0.002; C = 14: 2.135 ≤ α < 2.5, depth 0.06);
t = 3 and C ≥ 11 (C = 11: 3.46 ≤ α < 3.5); t = 4 and C ≥ 14. For C ≤ 7 the inequality A′_t is a consequence of the three
equations at the level of types. This confirms and delimits the "separation from the moments" example of `deficit.md`
(C = 8, α = 49/20, loads 2, 7, 8).

**Result 3.4 (the only other place where the moments hand the tool a sparse object; PROVED identity, known in
substance: W28-p6, W37-recombine A1).** Σ_L (y_L − 1)(C − y_L) = Φ(s) := −s(s−1) + C·s(p+1) − C·N. Φ ≥ 0 is the
moment window; Φ = O(p) holds on the whole window for C = 4 (then 8D = 24p + 9 − u²) and only for
α_max·p − s = O(1) when C ≥ 5. There the intermediate lines, with weights C − y, cover every point off S a number
≡ −T (mod C−1) of times and Theorem G applies to them as in the external C = 4 chain (`square_cost.md` Results 2–4);
the output is the removal of O(1) sizes at the top of each window, not a region.

## 4. Derived line multisets: the window principle (PROVED)

Let Γ be any weighted line multiset attached to S and t a fold for which Theorem G is non-void: e ≤ p − t and
n + e − tp < p. Then, summing over the p² affine points,
      Σ_P (t − c(P))_+ ≤ L_t/2 < p²/2,     Σ_P (c(P) − t) = p(k − e) < p²,     hence   Σ_P |c(P) − t| < 2p².          (4.1)
**The cover function must be within mean absolute distance 2 of one integer t.** Upper deviations are free in the
quadratic cost but not in (4.1). So a non-void application needs c(P) = t + O(1) for all but O(p) "heavy" points
(points with c(P) − t ≥ εp; there are fewer than 2p/ε of them).
Examples. Γ = dual of S: (4.1) is "almost all lines have load t or t ± O(1) on average 2", possible only for a type
concentrated near one load — for C ≤ 7 the moments (Var_τ(y) = α) forbid it, which is Result 3.3 again.
Γ = U = {y ≥ 2} at C = 4: flat off S because t₂ + t₃ = O(p); this is the external chain (W28-p6; `deficit.md` §3).
A sparse random-like family of νp lines (Poisson(ν) cover) is in the window only for ν ≲ 1.5 and then satisfies (G1)
with room (ν + (3/2)√(2e^{−ν}) ≥ 2.1 > 3/2).

## 5. Bootstrap S → i-secants → points: Lemma F and the rigidity dichotomy

**Lemma F (fluctuation identity; PROVED, exact, every projective plane of order q; elementary — not found in TRIED_LOG
in this form, closest rows W43-pencil-variance-ladder, W54-tangent-census, W33 one-point identity).**
Let S be any point set, g a real function of the load, c_g(P) = Σ_{L∋P} g(y_L), n_g = Σ g_it_i. Then
   (F1) Σ_P c_g(P) = (q+1)n_g,   (F2) Σ_P c_g(P)² = n_g² + qΣ g_i²t_i,   (F3) Σ_{P∈S} c_g(P) = Σ i·g_it_i,
and, with μ_S, μ_off the means of c_g over S and over its complement,
      **Σ_{P∈S}(c_g − μ_S)² + Σ_{P∉S}(c_g − μ_off)² = q(q²+q+1)·ρ_τ(g)²,   ρ_τ(g)² = Var_τ(g) − Cov_τ(g,y)²/Var_τ(y).**
*Proof.* (F2): two distinct lines meet in one point, a line has q+1 points. So the total sum of squares about the mean is
qN·Var_τ(g). By (F3), μ_S − mean = (N/s)Cov_τ(g,y), and Var_τ(y) = sq(N−s)/N² (the two standard equations), so the
between-group sum of squares is qN·Cov_τ(g,y)²/Var_τ(y). ∎ Verified in exact rational arithmetic on 116 (set, weight)
pairs (`out/lemmaV_check.txt`).

Consequences (PROVED).
* ρ_τ(g) = 0 for every g ⇔ τ has at most two loads m < n (then α² − (m+n−1)α + mn = 0: (1,4) at α = 2;
  (1,C) at α_max; (2,6) at α = 3, 4; (2,7); (3,8); …). Otherwise every g that is not affine on supp τ has pencil sums
  with total within-group fluctuation qN·ρ², i.e. root-mean-square √(qρ²) per point.
* **Dichotomy.** If Theorem G is non-void for (Γ_g, t) with g not affine on supp τ, then by (4.1) the fluctuation is
  carried by O(p) heavy points: Σ over points with |c_g − t| ≥ εp of (c_g − t)² ≥ (ρ² − 2ε‖g‖_∞ − o(1))p³. Either the
  points of S have pencil types that differ from one another at scale p, or there are Ω(p) points off S whose pencils
  are abnormal at scale p. For g affine on supp τ the multiset is a(y−1) + b up to o(p²) lines and its excess is ≥ p
  (§1.5) unless those lines are O(p) — the two-load case.
* For C = 4 the two-load type (1,4) is forced with t₂ + t₃ = O(p): the only C where the equations alone put the tool in
  its window on the whole size range. For C ≥ 5 this happens only for α_max·p − s = O(1) (Result 3.4). A hypothetical
  set of quasi-two-load type (m,n) ≠ (1,C) would in addition need t_i = O(p) for i < m and i > n, which the equations do
  not give.

**NUMERICAL (`out/bootstrap.txt`, 61 stored sets, p = 7..499, caps 4..13).** For g = tangents, U, top class, lower half:
Var_offS(c_g) / (p·ρ_τ(g)²) lies in [0.66, 1.19] (median ≈ 1.0), Var_S(c_g) is of the same order p (no heavy points),
and the observed eigenvalues of the covariance matrix of the pencil vector (a_i(P))_i off S match the predicted
p·M, M = diag(τ) − diag(τ)(11ᵀ + zzᵀ/α)diag(τ), z = y − α, to within 10 % for p ≥ 47 (rank |supp τ| − 2). So on every
witness the tangent count through an exterior point fluctuates like √(ρ²p), e.g. variance 11.2 at p = 139 (C = 8),
6.8 at p = 499 (C = 13, where tangents are already sparse: t₁ ≈ 7.3p). Applicability of Theorem G to the four
multisets, over all folds: see the summary in §6. Control in characteristic 3: for S_A(27) the tangent count takes only
the values {2, 18, 19} off S (variance 0.44) — the rigid (1,4) type with O(q) defects, which exists there.

**Answer to the bootstrap question.** Iterating between S and the dual set of i-secants does not force growth. Step 1
(S → low lines) is Theorem A′ and yields a lower bound for L_t only when α < t + ½. Step 2 (low lines → points) needs
the pencil counts to be flat, and Lemma F shows that they are not, in any set whose type has three loads of positive
density, unless the fluctuation sits on O(p) points; nothing in the first step produces such points. For C = 4 step 2
is available and is the external chain, which ends in the interval 0.2713 ≤ z₂/p² ≤ 3/4 (wave 64). FORMALISED: (4.1) +
Lemma F. TESTED: `bootstrap.py`.

## 6. Numerical tests (all scripts in `scripts/`, outputs in `out/`)

| Test | Data | Result |
|---|---|---|
| Lemmas 1–4, Theorem G, G1, G2 by explicit factorisation (`qform.py`) | 94 line multisets, p = 5, 7, 11, 13, t = 1, 2, 3 | all pass; non-invariant factors with r = 1, 2, 3 occur; invariant factors = pencils / parallel classes only |
| Lemma 2 dimension count, Lemma 3 on random forms (`lemma23.py`) | p = 3, 5, 7 (dimension), p = 5, 7, 11 (resultant) | equal for j < p; strictly larger for j ≥ p, a ≥ 2; ord_Y Δ ≥ a² always |
| A′_t, t = 1..C (`tests_sets.py` §1) | 61 stored prime sets, p = 7..499 | 0 violations; for t ≥ 2 the statement is void (e ≥ p − max(C,t)) or applies only with s > (t+½)p, where it is trivially true; no binding instance |
| A′_t (`tests_sets.py` §2) | 431 wave-64 (1..4)-sets at q = 5, 7, 11 | t = 1: 431 ok; t ≥ 2: all void |
| subsets, t = 1 (`tests_sets.py` §3) | greedy deletions in 25 sets, p ≤ 47 | always satisfied; least margins 8..64 (never tight) |
| Baer unions q = 25, 49 (`tests_sets.py` §4a) | k = 1, 2, 3 subplanes | A′_k VIOLATED for k = 1 (q = 25, 49), k = 2 (q = 25, 49), k = 3 (q = 49), as in wave 64; the tool fails there because the window k < char is empty |
| S_A(27) (`tests_sets.py` §4b, `bootstrap.py`) | char 3 | A′: t = 1 ok, t ≥ 2 void; D = {2,3-secants}, n = 79: prime-field inequality for t = 3 holds numerically (72 ≥ 70) but is meaningless (window empty); pencils rigid |
| binary family q = 32 (`tests_sets.py` §4c) | s = 157, loads {1: 2, 2: 311, 5: 31, 6: 682, 10: 31} | A′: no violation (s ≈ 4.9q, t ≤ 2 trivially true, t ≥ 3 void); note the near two-load profile (2, 6) with O(q) other lines: flat pencils, and the tool is silent because char = 2 |
| golden bound (`golden.py`) | projective triangles p = 7..61 | FALSE for p ≥ 11 |
| Baer / triangle forms over F_9, F_25 (`nonprime_q.py`) | t = 1 | DQ = 0 for Baer subplanes, ≠ 0 for triangles |
| LP region (`lp_region.py`) | C = 4..14 | forbidden region α < 3/2 only; type cuts from C = 8 |
| Lemma F exact (`lemmaV_check.py`), fluctuations (`bootstrap.py`) | 116 pairs; 61 sets | identity exact; Var_offS / (p·ρ²) ∈ [0.66, 1.19] |
| Poisson profiles (`poisson_check.py`) | α ∈ [1.5, 15], t = 2..19 | A′_t applicable only for t = 2, 2.38 ≤ α < 2.5, satisfied with E₂² ≈ 0.9–1.0 against β₂ ≤ 0.009 |

Applicability of Theorem G to the load-defined multisets (tangents, U, top class, lower half; all folds): on the 61 stored
sets it is non-void in 3 instances only, all of them the sparse top class with t = 1 (p = 11, C = 4: k = 10, margin 8;
two C = 7 sets: k = 37 and 70, margins 62 and 113 in 2tk − t(p+1) + e). No instance is binding; tangents, U and the
lower half are never in the window.

## 7. Against the witnesses with cap ≈ 1.07 ln p, and where the approach stops

* The stored witnesses (cap 5..13, p ≤ 499, α up to 6.2) and every Poisson profile satisfy all A′_t; in the only
  applicable range (t = 2, α slightly below 5/2) the margin is a factor > 100. So the inequalities are consistent with
  the logarithmic witnesses, as any true statement must be, and they are consistent *for every C*, not only for
  C ≳ ln p: they never come close to a contradiction for any type that the equations allow. (PROVED for C = 4,
  NUMERICAL-LP for 5 ≤ C ≤ 14.)
* The tool sees a set only through (i) S itself when a type is concentrated within mean distance 2 of one load
  (impossible for C ≤ 7, cut region tiny for C ≥ 8), or (ii) a derived cover with excess < p, which needs flat pencil
  sums. Lemma F shows (ii) requires a two-load type or O(p) heavy points. Random-like witnesses have neither, and a
  bounded cap forces a two-load type only at C = 4 (and at the top O(1) sizes of each window).
* Hence: **the approach stops at "C = 4, or quasi-two-load sets"**, and inside C = 4 it stops where wave 64 located it
  (class C with p ≡ 2 mod 3 unconstrained; z₂ interval not closed). A proof for all fixed C along these lines would need
  a replacement of the quadratic deficit cost by one that tolerates pencil fluctuations of size √p at p² points; in the
  window formalism this is impossible (the excess would have to stay below p while L_t ≈ ρ²p³).

## 8. Best next step, odds

1. *Cap-sensitive form of (G1)* (HEURISTIC, from the direct tests). In every capped near-cover found by annealing
   (pencils ≤ 4..7 lines, p = 7, 11, 13, t = 2, 3) the excess was ≥ p − 1, not ≈ p/2; for t = 1 the stored data give
   k = s − p = p − 1 (q = 5, 11, cap 4), p − 2 (q = 7, cap 4), p − 5 (p = 43, cap 8, s = 81). A statement
   "t-fold cover up to deficit e with all pencils ≤ C ⇒ n + e − tp ≥ p − c(C)" would say, for t = 1, that blocking sets
   with bounded cap have s ≥ 2p − c(C) (true for C = 4 by the moments up to √(6p); open for C ≥ 5, where the repo has
   witnesses at 2p − 7), and for t ≥ 2 it would turn A′_t into E_t ≥ (t + 1 − α) − o(1), a linear-size statement. It is
   testable now: SAT/ILP for the least excess of capped double covers at p = 7, 11, 13, and for the least size of a
   cap-C blocking set of PG(2,p) below 2p. It needs an idea beyond Lemma 3 (the cap must enter the factor analysis, e.g.
   through the cofactor of Π ℓ in Δ, of degree (2t+1)k − t − n). Odds that a provable version exists: 10–15 %; that it
   leads to NO_C for some C ≥ 5: < 2 %.
2. *Quasi-two-load types for C ≥ 5* ((1,C) at the top of the window; (2,6), (2,7), (3,8) conditionally): the external
   C = 4 chain transfers with residues mod n − m (`square_cost.md` Results 2–4 already do the top end). Routine, removes
   O(1) sizes per window. Odds of anything beyond bookkeeping: < 5 %.
3. Do not pursue: more weightings of S or of load classes inside the present tool (§1.5, §4, §5 close them), and the
   iteration S ↔ secant classes (§5).

Overall odds that the interpolation tool, in any form reachable from here, proves NO_C for all fixed C: < 1 %.
For C = 4 alone the assessment of wave 64 is unchanged by this memo.

## 9. Reproduction and suggested TRIED_LOG rows

`cd scripts; python3 -B <name>.py > ../out/<name>.txt` for `qform` (1 min, needs python-flint), `lemma23`,
`nonprime_q`, `golden`, `lp_region` (≈ 15 min), `tests_sets`, `lemmaV_check`, `poisson_check`, `bootstrap` (≈ 10 min).
`core.py` holds the loaders. Nothing outside this directory was modified; the external copy was only read.

Suggested rows: `W65-theorem-G` (general weighted, deficit-tolerant form; window k < char; direct factorisation tests);
`W65-golden-false` (Σ(y−1)[L], excess s − 1 ≥ p: squared-multiplicity inequality FALSE on the projective triangle);
`W65-region` (A′_t + equations: forbidden region α < 3/2 only; type cuts from C = 8); `W65-lemma-F` (exact fluctuation
identity; two-load rigidity; bootstrap void); `W65-capped-excess` (open heuristic: capped near-covers have excess ≥ p − c).
