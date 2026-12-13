# Wave 60, torus narrow widths: the full root-product law for widths t = 2, 3 at large index

Status: research memo, reviewed (review.md; review_deepen.md for deepen.md); Lemma N∞, model ν, Theorems B∞, G, G′, G_rob solid for the split-torus-invariant class only (new content: e → ∞, i.e. curves met ≫ log p; bounded e is AGY's class); the §7 characteristic claims ("char > t", "wild inertia", "wrong even asymptotically") are false. Not a route to proof. Cites AGY (arXiv:2510.15332, DCC 94 (2026) 217).

## Errata after review.md (authoritative where they differ from the text below)

The corrected statements are written out in `deepen.md` §1 (E1–E6); summary:
1. **Characteristic (§0 row Q, §7, §8, TRIED_LOG draft).** The hypothesis is char ∤ s·t·(t−s), not "char > t"
   (W60-monodromy-check §5.3). "For t = 5 > char 3 the inertia is wild" and "with t > char the S_t model is not the
   right one even asymptotically" are **false** and withdrawn: (1,5) in characteristic 3 is tame (inertia orders
   2, 4, 5), and its q = 27/243 failure is pre-asymptotic (P(0) = 0.165 at q = 243, 0.115 at q = 2187, against
   ν(0) = 0.134; q ≪ p0). Over F_{3^r} the results apply to (1,2), (1,5), (2,7), …; only the t = 3 = char sets fail
   a lemma (M1/M2). Review_deepen.md adds: at q = 27 the {y = ±x⁵} set is the {y = ±x³} set in other coordinates
   (coordinate cycle), so the same cap-4 set fails via H_{1,3} (M1/M2) and via a conjugate of H_{1,5} (threshold
   only).
2. **§6.** "The q = 27 law" means the q → ∞ limit (2/3)δ₁ + (1/3)δ₄ of the char-3 {1,4} laws; q = 27 itself has
   (468, 208)/676 = (0.692, 0.308), M_1 = 1.923.
3. **§0 row G, lead summary.** The bounded-e entries of the p0 table (e = 1, e = 10; e.g. "p0 = 10^{12.9} for
   t = 2, C = 4, e = 1") are AGY's class (effective constants only), not new exclusions; the new content is e → ∞.
   "Theorem F is stronger for C ≤ 7" reads "for C = 5..7 (same window at C = 4)".
4. **§5.** H_{2,3} is conjugate to H_{1,3} (coordinate permutation and inversion), so the (2,3) runs are not an
   independent width class; "60 runs" overstates the independent coverage (two width classes, (1,2) and (1,3)).
5. **§0 / §4.** Single definition C′ = C(p−1)/(p−2).
6. **Proof of B∞, step (1).** Add: the true γ-average imposes u′Σa ≡ 0, which together with tΣa ≡ 0 is equivalent
   to Σa ≡ 0 since gcd(u′, t) = 1 (u′(t−s) − v′t = 1); this justifies the uniform r.

Date: 13 December 2026. Directory: `notes/research/2026-12-13_wave60_torus_narrow/`. TRIED_LOG id: **W60-torus-narrow**.
Scope: point sets of PG(2,p), p prime, invariant (or Hamming-nearly invariant) under H = H_{s,t}^{(e)}, the
index-e subgroup of the split-torus group H_{s,t} = {diag(a^s, a^t, 1)}, with the width t small (t = 2, 3; the
results hold for every t ≥ 2) and the index e large (e ≫ log p). **Restricted-class results only. Nothing here bounds
c(PG(2,p)) for general sets.**
Compute: about 6 minutes on one core at nice 19 in total. Scripts in `scripts/` (run from that directory), outputs
in `out/`.
Labels: **solid** = complete proof here, every outside input quoted with a reference (outside inputs: Lemmas M1, M2,
W of `../2026-12-13_wave59_s1_torus_invariant/deepen.md` §2–3, reviewed CONFIRMED in `review_deepen.md` there, and
Lemma R of `../2026-12-13_wave59_s2_conjecture_chain/memo.md` §5.1); **data**; **heuristic**; **open**.

Read for this note: OVERVIEW.md; BARRIERS_INDEX.md; TRIED_LOG ToC; wave-59 synthesis `plan.md`; the S1-torus
directory (memo.md, deepen.md, deepen2.md, the three reviews); S2-conjecture memo §5 (Lemma R, R2, Theorem CH);
W28-p5-torusK (Theorem K*, Corollary K*e); Asgarli–Ghioca–Yip, arXiv:2510.15332, Des. Codes Cryptogr. 94 (2026) 217
("AGY"), Thms 1.2, 1.3, 1.4, 3.1 as recorded in `novelty_log.md` and in deepen2.md §1.

Notation (as in deepen2.md §3.2). n = p − 1, D_e = (F_p^*)^e, Z_e = F_p^*/D_e. For coprime 1 ≤ s < t fix u, v with
sv − tu = 1. Curves C_κ = {(κ^u a^s, κ^v a^t) : a ∈ F_p^*}, κ ∈ F_p^* (these are the H_{s,t}-orbits on torus points).
The class of the point with parameter a is [a] ∈ Z_e. An H-invariant set S_0 of torus points has profile
B_κ ⊂ Z_e, β_κ = |B_κ|/e, μ = Σ_κ β_κ = |S_0|/(p−1). Generic line: y = αx + β, αβ ≠ 0. M_j(·) = mean over the n²
generic lines of the j-th falling factorial of the load. ℯ = 2.718… (Euler); e = the index. d_t = probability that a
uniform permutation of S_t has no fixed point (d_2 = 1/2, d_3 = 1/3), κ_t := ln(1/d_t)/(1 − d_t) (κ_2 = 1.386,
κ_3 = 1.648, κ_t ≤ 1.648 for all t ≥ 2).

## 0. Results

| # | statement | label | regime | relation to AGY / repo |
|---|---|---|---|---|
| N∞ | **Lemma N for every j.** The character χ(Π a_l^{m_l}) on the curve of j marked intersection points is degenerate (constant × e-th power) iff m is constant on the marked roots of each curve, zero on every curve that is not full (j_κ < t), and the constants a_κ of the full curves satisfy Σ a_κ ≡ 0 (mod e). Then it is constant on the curve | **solid** | p > t, any j (all j_κ ≤ t) | deepen.md Lemma N had j ≤ 2t (at most two full curves); the proof is the same, the classification is new here |
| ν | **The root-product model ν** (Definition 2): line class r uniform in Z_e; per curve an independent uniform σ_κ ∈ S_t; classes of rational roots iid uniform, except that the t classes of a fully split curve are uniform on {x_1 + … + x_t = r − v[κ]} | definition | — | the coupling through r is the exact form of "product of roots = ±β/κ^v"; non-Poisson, computable |
| B∞ | \|M_j(S_0) − M_j(ν)\| ≤ 5(j+4) t^j e^{j−1} μ^j p^{−1/2} for **every** j ≥ 1 (p > t, p ≥ (2j+3)²) | **solid** | widths t ≥ 2, all j | extends Theorem B (j ≤ t) and Prop. B+ (j ≤ 2t) of deepen.md |
| Z | ν(0) ≥ exp(−κ_t μ) for every profile; ν(0) ≥ 4^{−μ} (t = 2), ≥ 3^{−1.5μ} (t = 3) | **solid** | — | the model never sits on {1..C} |
| G | **Fixed C, every width t ≥ 2.** J := 2⌈C/2⌉. If p > t, p ≥ (2J+3)², C < (p−1)/(et) and √p > 5ℯ^{κ_t C'} Σ_{i=1}^{J} (i+4) t^i e^{i−1} C'^i / i! (C' = C(p−1)/(p−2), errata E5), there is no H_{s,t}^{(e)}-invariant (1..C)-set. In particular for t = 2, 3 and fixed C: none when e ≤ c(C) p^{1/(2J−2)}; explicit p0 (e.g. C = 4, t = 2, e = 1: p ≥ 10^{12.9}) | **solid** (exact, explicit p0, no LP) | t = 2, 3 with e ≫ log p; C = 4: e ≤ c p^{1/6} | t = 2: matches Theorem F2 window (p^{1/6}) and makes it exact; t = 3: weaker window than F3 for C ≤ 7, but covers every C; beyond AGY Thms 1.2/1.3 when the number of curves met is ≫ log p |
| G′ | **Growth for every width.** For p ≥ p0 (absolute), 2 ≤ t < p, e \| p − 1: every H_{s,t}^{(e)}-invariant (1..C)-set has C ≥ min{ (1/5) log p / log(t e log p), (p−1)/(et) } | **solid** | log(te) = o(log p): cap → ∞, **including bounded t** | Theorem D of deepen.md needed the extra term (t−1)/ℯ² (t → ∞); W28 K*e needs e·t = o(log p) |
| G_rob | **Robust form.** For p ≥ p1(C, ε) and t^J e^{J−1} ≤ p^{1/2−ε}: no (1..C)-set S with \|S Δ A'\| ≤ δ(C)p for an H-invariant A' (H conjugate to H_{s,t}^{(e)}, any t ≥ 2), with explicit δ(C) = ℯ^{−1.65C'}/(5C(C+1)) | **solid** | widths 2, 3 now included | R* of deepen.md needed t ≥ j0(C) and a compactness constant |
| T | truncated problem J < 2⌈C/2⌉: explicit feasible sequences: J = 3, any C ≥ 4 (Poisson μ = 2 = law (2/3)δ₁ + (1/3)δ₄, moments (2, 4, 8)); t = 3, C = 7, J ≤ 5 (three whole cubics, moments (3, 9, 27, 78, 210) = law (1/3, 0, 1/4, 1/3, 0, 0, 1/12)), killed exactly at J = 6 (510 ≠ 420). Otherwise no match inside the tested families for J ≥ 4, C ≤ 7 (smallest violation 1.1·10⁻³, t = 2, C = 7, J = 4) | **data / heuristic**; whether J = 4 suffices for all C at t = 2, 3 is **open** | — | deepen.md outer LP: t = 2, C = 5, j ≤ 4 relaxation feasible |
| D | ν against exact load laws: p = 1009, 2521, (s,t) ∈ {(1,2), (1,3), (2,3)}, e ∈ {12, 36, 60}, five profile types: total variation 0.002–0.029 (p = 1009), 0.002–0.018 (p = 2521); the r-coupling is visible (t = 2 aligned cosets: P(load 0) = 0.0962–0.0987 measured, 0.0968 coupled model, 0.0596 uncoupled model) | **data (exact counts)** | — | — |
| Q | q = 9, 27, 243: the cap-4 two-curve sets have t = 3 = char (or t = 5 > char = 3); model ν(0) = 1/9 (0.134 for t = 5), measured P(load 0) = 0; factorial moments (1.923, 3.692, 7.385, 7.385) against model (2, 4, 8, 14) | **data (exact)** | — | failing step: Lemma M1/M2 for t = 3 = char only (S_t^k monodromy needs char ∤ st(t−s)); t = 5 is tame and pre-asymptotic (errata) |

**Answer to the brief.** The exact low moments plus the root-product relations do not need an LP: they determine
*all* factorial moments of the generic-load law up to an error t^j e^{j−1} μ^j p^{−1/2}, namely those of the explicit
law ν (Definition 2), a mixture over the line class r of sums of independent per-curve variables. This law always
gives mass ≥ ℯ^{−1.65μ} to the load 0. An even Bonferroni truncation of length J = 2⌈C/2⌉ is *exactly zero* on every
law supported on {1..C}, and is ≥ ν(0) on ν. So the law excludes (1..4)-sets (J = 4) and (1..C)-sets for every C
(J = 2⌈C/2⌉), for every width t ≥ 2, as soon as t^J e^{J−1} ≤ p^{1/2−ε} and p ≥ p0(C) (explicit). There is no
feasible moment sequence at primes; the only obstruction found is the characteristic-3 one (moments (2, 4, 8, 8)),
where the model itself is false.

## 1. Where this sits

- Theorem B (deepen.md §3.4) gives Poisson moments for j ≤ t. For t = 2, 3 this is two or three moments, and every
  C ≥ 4 needs j0(C) ≥ 4 Poisson moments (memo §4 certificate), so Corollary C says nothing.
- Proposition B+ (deepen.md §3.4) gives the moments up to j = 2t in terms of the profile, with an additive-energy
  term Δ_{2t} at j = 2t coming from the two-full-curve degeneracy of Lemma N. Theorem F (deepen.md §6.1) feeds these
  into an outer LP over profiles: t = 2 excludes C ≤ 4 (e ≤ p^{1/6−ε}), t = 3 excludes C ≤ 6 (e ≤ p^{1/6−ε}) and
  C ≤ 7 (e ≤ p^{1/8−ε}), with a floating-point grid certificate. C = 5 at t = 2 is LP-feasible for μ ∈ [2.28, 3.15].
- Theorem D (deepen.md §4) gives growth only for t → ∞, because Bonferroni needs J ≈ ℯ²C Poisson moments.
- Open in the S1-torus memo's "Untried variants": the exact model moments beyond 2t. This note does that, for every j.

## 2. Lemma N∞ and the model ν

**Setting** (deepen.md §3.1). For a curve sequence κ⃗ = (κ_1..κ_j) (curve κ used j_κ times, k distinct curves) and
exponents m⃗ ∈ Z_e^j (χ a character of exact order e of Z_e),

  M_j(S_0) = n^{−1} Σ_{κ⃗} Σ_{m⃗ : Σ m_l ≡ 0} Π_l B̂_{κ_l}(χ^{m_l}) · T(κ⃗, m⃗),  T = Σ_{γ∈F_p^*} Σ_{a⃗} χ(Π_l a_l^{m_l}),

a⃗ over ordered tuples of distinct roots of the line ℓ_0(γ) on the curves (j_κ of them on C_κ). T is a character sum
over the F_p-points of the curve X = X_{κ⃗} (geometrically irreducible of degree D = Π (t)_{j_κ} ≤ t^j over the
γ-line when all j_κ ≤ t, by Lemma M2; empty, T = 0, if some j_κ > t).

**Lemma N∞ (solid).** Let p > t, all j_κ ≤ t, Σ_l m_l ≡ 0 (mod e). Then F = Π_l a_l^{m_l} is a constant times an
e-th power in F̄_p(X) if and only if
 (i) m is constant on the marked roots of each curve κ, say ≡ a_κ;
 (ii) a_κ ≡ 0 unless the curve is full (j_κ = t);
 (iii) Σ_{κ full} a_κ ≡ 0 (mod e).
In that case F is constant on X, equal to Π_{κ full} ((−1)^{t+1}/κ^v)^{a_κ} (integer lifts of the a_κ) times
γ^{u′ Σ a_κ}, whose χ-value is constant since Σ a_κ ∈ eZ.

*Proof.* "Only if": verbatim the proof of deepen.md Lemma N (valid for any j): at a place P above γ = 0 of the
Galois closure (ramification index exactly s(t−s) over 0, Lemma M2), ord_P(F) ≡ Σ_{l ∈ A(P)} m_l (mod e), where A(P)
is the set of marked roots that are "A-roots" at P (s of them per curve); by S_t^k-transitivity A(P) runs over all
k-tuples of s-subsets; exchanging one root inside one curve (1 ≤ s ≤ t − 1) gives (i), and an unmarked root carries
exponent 0, which gives (ii). With f full curves, Σ_l m_l = t Σ a_κ ≡ 0 and the A-condition gives s Σ a_κ ≡ 0, so
Σ a_κ ≡ 0 since gcd(s,t) = 1: (iii). Nothing in this argument bounds f; deepen.md used j ≤ 2t only to get f ≤ 2.
"If": the product of the t roots of P_κ(a) = κ^v a^t − γ^{v′}κ^u a^s − γ^{u′} is (−1)^{t+1}γ^{u′}/κ^v (deepen2.md
§3.2), so F = Π_κ((−1)^{t+1}γ^{u′}/κ^v)^{a_κ} = const · γ^{u′Σa_κ}, and γ^{u′ e k} is an e-th power. ∎

*Check* (`scripts/charsum_threefull.py`, `out/charsum_threefull.txt`): p = 1009, e = 6, three full conics
(t = 2, j = 6 = 3t, beyond deepen.md's range). Over the 126 000 lines on which all three conics split:
exponents (1,2,3), (1,1,4), (2,2,2), (1,5,0) (sum ≡ 0): |T|/N = 1.0000 (constant character, as predicted);
(1,1,1), (2,3,4), (3,3,3) (sum ≡ 3: these pass the λ-filter since Σ_l m_l = 2Σa_κ ≡ 0, but violate (iii)):
|T|/N = 0.072, i.e. |T|/n = 9.0 < √p = 31.8 (non-degenerate, Weil size); non-constant exponents on one full curve:
|T|/N = 0.0000.

**Definition 2 (the root-product model ν).** Given (t, s, e) and a profile (B_κ), let r be uniform in Z_e and, given
r, let the curves be independent; on curve κ let σ_κ be uniform in S_t; if σ_κ ≠ id, its f = Fix(σ_κ) ≤ t − 2
rational roots get iid uniform classes; if σ_κ = id, the t classes (x_1..x_t) are uniform on
{x_1 + … + x_t = r − v[κ]}. Y_κ := number of rational roots on C_κ whose class lies in B_κ, L := Σ_κ Y_κ, ν := law(L).
(For e = 1 this is Σ_κ Bin(Fix σ_κ, β_κ) with β_κ ∈ {0, 1}; the uncoupled variant, with an independent r per curve,
is the law with factorial moments j![z^j]Π_κ e_t(β_κ z) for j ≤ 2t − 1, i.e. Prop. B+ without Δ.)

Interpretation: [r] is the class of (−1)^{t+1}β for the line y = αx + β (Vieta: the classes of the t roots on C_κ
add up to [(−1)^{t+1}β/κ^v]); σ_κ is the Frobenius of the line on C_κ. ν is not Poisson: it is a mixture (over r) of
sums of independent bounded variables, and the mixture couples all fully split curves.

**Theorem B∞ (solid).** p > t prime, e | p − 1, S_0 H_{s,t}^{(e)}-invariant, j ≥ 1, p ≥ (2j+3)². Then

  |M_j(S_0) − M_j(ν)| ≤ 5(j+4) t^j e^{j−1} μ^j p^{−1/2},  M_j(ν) = E_ν[(L)_j].

*Proof.* (1) *Model moments.* E[(L)_j] = Σ_{κ⃗} E[#ordered tuples of distinct rational roots, j_κ on C_κ, all with
class in B_κ]. Given the σ's, the number of ordered j_κ-tuples of distinct fixed points of σ_κ has expectation
(t)_{j_κ}/(t)_{j_κ} = 1 if j_κ ≤ t (0 otherwise), independently over κ. Given that the tuple consists of fixed points,
the classes of a non-full curve are iid uniform (any t − 1 coordinates of the hyperplane-uniform vector are iid
uniform), and those of a full curve are hyperplane-uniform. Hence, with 1_B(x) = Σ_ψ B̂(ψ)ψ(x) and
Σ_{x_1+…+x_t = R} Π 1_B(x_i) = e^{t−1} Σ_a B̂(χ^a)^t χ^a(R),

  M_j(ν) = Σ_{κ⃗ : j_κ ≤ t} Π_{κ not full} β_κ^{j_κ} · Σ_{(a_κ)_{full}: Σ a_κ ≡ 0} Π_{κ full} B̂_κ(χ^{a_κ})^t χ^{a_κ}(−v[κ] + ε_t),

the average over r producing the constraint Σ a_κ ≡ 0 (ε_t the class of (−1)^{t+1}, which cancels in the sum).
(2) *Actual moments.* Split the m⃗-sum of the Setting into degenerate m⃗ (Lemma N∞) and the rest. Degenerate m⃗ are
exactly the tuples in (1) (constant exponent a_κ on each full curve, 0 elsewhere, Σ a_κ ≡ 0; for non-full curves
B̂_κ(1) = β_κ), and for them χ(F) is the constant χ(Π_κ((−1)^{t+1}/κ^v)^{a_κ}), so T = (that constant)·T_0 with
T_0 = #{(γ, a⃗)} = p + O((j+4)D√p) by Lemma W (W4). Hence the degenerate part equals M_j(ν)·T_0/n. Non-degenerate
m⃗ have |T| ≤ (j+4)D√p by Lemma W (W5). (3) *Errors.* As in the proof of Theorem B (deepen.md §3.4):
Σ_{κ⃗}Σ_{m⃗}|Π B̂| ≤ (Σ_ψ ν(ψ))^{j−1} max ν ≤ e^{j−1}μ^j (Parseval; this step never used j ≤ t), and
|T_0/n − 1| ≤ ((j+4)t^j√p + 1)/n. Collecting, |M_j(S_0) − M_j(ν)| ≤ μ^j[(j+4)t^j(1 + e^{j−1})√p + 1]/(p − 1)
≤ 5(j+4)t^j e^{j−1}μ^j p^{−1/2}. ∎

For j ≤ 2t − 1 at most one curve is full, the hyperplane constraint is invisible, and B∞ reduces to Prop. B+; for
j = 2t the r-average of two full curves is the energy term Δ_{2t} of B+ (exactly, with κ_{cc′} = v([κ′] − [κ])).
For j > 2t, three or more full curves interact through the common r; this is the "product of roots" relation in
general, and it is what the uncoupled model misses (§5).

## 3. The zero mass of ν

**Lemma Z (solid).** For every profile, ν(0) ≥ Π_κ max(d_t, 1 − β_κ) ≥ exp(−κ_t μ).
*Proof.* Given r the Y_κ are independent, so ν(0) = E_r Π_κ P(Y_κ = 0 | r). P(Y_κ = 0 | r) ≥ P(Fix σ_κ = 0) = d_t
(σ_κ is independent of r). Also P(Y_κ ≥ 1 | r) ≤ E[Y_κ | r] = β_κ E[Fix σ_κ] = β_κ (every single class coordinate,
also on the hyperplane when t ≥ 2, is uniform). For β ≤ 1 − d, ln(1 − β) ≥ β ln d/(1 − d) by concavity (chord from
0 to 1 − d); for β > 1 − d, ln d = −κ_t(1 − d) ≥ −κ_t β. Multiply. ∎

Numbers (`out/certificate.txt`): κ_2 = 1.3863, κ_3 = 1.6479, κ_4 = 1.5693, κ_t → 1/(1 − 1/ℯ) = 1.5820. Inside the
tested families (whole curves, aligned coset curves of index 2, 3, 4, Poisson part) the smallest ν(0) at μ = 2..5 is
ℯ^{−μ} for t = 2 (Poisson part only) and 3^{−μ} for t = 3 (whole cubics), so Lemma Z loses a factor
≈ ℯ^{−0.39μ} (t = 2) and ℯ^{−0.55μ} (t = 3) there; only positivity matters below.

## 4. Theorems G, G′, G_rob

**Bonferroni identity.** For an integer L ≥ 0 and J ≥ 0: Σ_{i=0}^{J} (−1)^i C(L, i) = 1 if L = 0, and
= (−1)^J C(L − 1, J) if L ≥ 1. So for J even:
- on any law supported on {1..C} with C ≤ J the sum Σ_{i≤J} (−1)^i M_i/i! is **exactly 0**;
- on any law on {0, 1, 2, …} it is ≥ the mass at 0.
(Checked symbolically for J = 4, 6, L ≤ 12 in `scripts/certificate.py`.)

**Theorem G (solid).** Let C ≥ 1, J = 2⌈C/2⌉, t ≥ 2, 1 ≤ s < t coprime, p > t prime with p ≥ (2J+3)², e | p − 1,
C < (p − 1)/(et), and C′ = C(p−1)/(p−2). If

  ℯ^{−κ_t C′} > 5 p^{−1/2} Σ_{i=1}^{J} (i+4) t^i e^{i−1} C′^i / i!,     (G)

then no H_{s,t}^{(e)}-invariant set of PG(2,p) is a (1..C)-set.
*Proof.* Side orbits of H have ≥ (p−1)/(et) > C points and a side holds ≤ C points of S, so S ∩ sides ⊂ V
(deepen.md §4); vertices are on no generic line, so the generic loads of S are those of S_0 = S ∩ torus and lie in
{1..C}. A torus point lies on p − 2 generic lines, so μ = |S_0|/(p−1) = M_1(S_0)(p−1)/(p−2) ≤ C′. By the identity,
Σ_{i≤J}(−1)^i M_i(S_0)/i! = 0, while Σ_{i≤J}(−1)^i M_i(ν)/i! ≥ ν(0) ≥ ℯ^{−κ_t C′} (Lemma Z). By Theorem B∞ the
two sums differ by at most the right side of (G). ∎

Consequences for t = 2, 3 (`out/certificate.txt`, log₁₀ of the least p satisfying (G)):

| t | C | J | e = 1 | e = 10 | e = 100 | e = 1000 | window in e |
|---|---|---|---|---|---|---|---|
| 2 | 4 | 4 | 12.9 | 18.5 | 24.5 | 30.5 | e ≤ c p^{1/6} |
| 2 | 5, 6 | 6 | 16.3, 18.3 | 25.8, 27.9 | 35.7, 37.9 | 45.7, 47.9 | e ≤ c p^{1/10} |
| 2 | 7, 8 | 8 | 21.7, 23.7 | 35.2, 37.3 | 49.1, 51.2 | 63.1, 65.2 | e ≤ c p^{1/14} |
| 3 | 4 | 4 | 15.1 | 20.8 | 26.8 | 32.8 | e ≤ c p^{1/6} |
| 3 | 5, 6 | 6 | 19.3, 21.6 | 29.0, 31.4 | 39.0, 41.3 | 49.0, 51.3 | e ≤ c p^{1/10} |
| 3 | 7, 8 | 8 | 25.9, 28.2 | 39.6, 41.9 | 53.5, 55.9 | 67.5, 69.9 | e ≤ c p^{1/14} |

So for e ≫ log p (e.g. e = p^{1/7}): no invariant (1..4)-set at widths 2 and 3 for p large, with an explicit p0;
e = p^{1/12}: also no (1..6)-set. Compared with Theorem F (deepen.md): same window for t = 2, C = 4, now exact and
with explicit p0 instead of a floating-point grid; for t = 3, F is stronger at C = 5..7 (p^{1/6}, p^{1/8}), G covers
all C. For t ≥ 4, Corollary C (window p^{1/(2j0−2)}, j0(C) ≈ C/2 + O(1)) is stronger than G for C ≥ 5; G is the
statement for t < j0(C).

**Theorem G′ (growth; solid).** There is an absolute p0 such that for primes p ≥ p0, 2 ≤ t < p, 1 ≤ s < t coprime,
e | p − 1, every H_{s,t}^{(e)}-invariant (1..C)-set satisfies

  C ≥ min{ (1/5) · log p / log(t e log p),  (p − 1)/(et) }.

*Proof.* Suppose C is below both. If te > p^{1/5} the first term is < 1 ≤ C, so te ≤ p^{1/5}. Apply Theorem G:
J ≤ C + 1, teC′ ≥ 1, so the right side of (G) is ≤ 5(J+4)J(teC′)^J p^{−1/2}, and (G) holds once
κ_t C′ + log(5(J+4)J) + (C+1) log(teC′) < ½ log p. Here C′ ≤ 2C ≤ log p for p large, so
(C+1)log(teC′) ≤ (C+1) log(te log p) ≤ (1/5)log p + log(te log p) ≤ (2/5) log p + log log p, and
κ_t C′ ≤ 3.3·(1/5) log p / log log p = o(log p), log(5(J+4)J) = O(log log p). Total (2/5 + o(1)) log p < ½ log p
for p ≥ p0. Also p ≥ (2J+3)² and p > t hold. ∎

Hence the cap of H-invariant sets tends to ∞ whenever log(te) = o(log p), **for every width, including t = 2, 3**.
Numerically (`out/certificate.txt`, from (G) directly): t = 2, p = 10^{100}: no invariant (1..C)-set for C ≤ 35
(e = 1), C ≤ 20 (e = 10), C ≤ 10 (e = 10³); t = 3: C ≤ 28, 18, 10. These are asymptotic statements; at
computable p (≤ 10⁴) (G) is far from true.

**Theorem G_rob (robust; solid).** Fix C ≥ 1, J = 2⌈C/2⌉, ε > 0. There is p1(C, ε) such that for primes p ≥ p1,
every H conjugate to H_{s,t}^{(e)} with t ≥ 2 and t^J e^{J−1} ≤ p^{1/2−ε}, and every (1..C)-set S of PG(2,p):
η_H(S) > η(C) := ℯ^{−κ_t C′}/(5C(C+1)); in particular |S Δ A′| > η(C)·p for every H-invariant A′.
*Proof.* If η_H(S) ≤ η(C), Lemma R (S2-conjecture memo §5.1; field-free) gives an H-invariant A with all loads
≤ C missing ≤ C(C+1)η(C)N lines, N = p² + p + 1. Sides: as in Theorem G, A ∩ sides ⊂ V. So the generic loads of
A_0 = A ∩ torus lie in {0..C} and P_A(load 0) ≤ C(C+1)η(C)N/n² ≤ (1.01)ℯ^{−κ_tC′}/5. By the identity (J ≥ C,
J even) Σ_{i≤J}(−1)^iM_i(A_0)/i! = P_A(load 0) exactly. Theorem B∞ and Lemma Z give this sum ≥ ℯ^{−κ_t C′} − o(1)
(the window makes the error p^{−ε}·O_C(1)). Contradiction for p ≥ p1. The Hamming form follows from Lemma H of
deepen.md §5 (η_H(S) ≤ |S Δ A′|/|S| and |S| ≥ p + 1). ∎

η(C): 1.4·10⁻⁵ (C = 4, t = 3), 3.9·10⁻⁵ (C = 4, t = 2); explicit, unlike δ(C) of R* (compactness).

## 5. Numerical tests of ν (exact load laws)

`scripts/torus_model.py` (exact load histograms over all n² generic lines; exact ν by convolution over curves for
each r), `scripts/run_compare.py`, outputs `out/compare_p1009.txt`, `out/compare_p2521.txt`. Profiles (μ ≈ 3):
random fractional; one class per curve (β = 1/e, 3e curves: the worst case of the e^{j−1} loss); coset_aligned
(B_κ = index-d subgroup of Z_e, d = t or 2, all [κ] ≡ 0 mod e, so all fully split curves see the same R);
coset_random (same B, random κ); two whole curves plus e one-class curves.

| p | (s,t) | e | profile | P(0) measured | P(0) model ν | P(0) uncoupled | TV(measured, ν) |
|---|---|---|---|---|---|---|---|
| 1009 | (1,2) | 12 | coset_aligned | 0.0977 | 0.0968 | 0.0596 | 0.023 |
| 1009 | (1,2) | 36 | coset_aligned | 0.0987 | 0.0968 | 0.0596 | 0.029 |
| 2521 | (1,2) | 12 | coset_aligned | 0.0986 | 0.0968 | 0.0596 | 0.018 |
| 2521 | (1,2) | 60 | coset_aligned | 0.0962 | 0.0968 | 0.0596 | 0.010 |
| 2521 | (1,2) | 12 | coset_random | 0.0746 | 0.0710 | 0.0596 | 0.013 |
| 2521 | (1,2) | 60 | oneclass | 0.0489 | 0.0498 | 0.0498 | 0.003 |
| 2521 | (1,3) | 60 | oneclass | 0.0498 | 0.0498 | 0.0498 | 0.003 |
| 2521 | (1,3) | 60 | two_whole_plus | 0.0383 | 0.0409 | 0.0409 | 0.006 |
| 2521 | (2,3) | 60 | random | 0.0260 | 0.0262 | 0.0262 | 0.009 |

All 60 runs: TV(measured, ν) ∈ [0.0018, 0.0289]; the largest values are coset-structured sets at p = 1009, and
they drop with p (e.g. (1,3), e = 12, coset_aligned: 0.024 at p = 1009, 0.010 at p = 2521). For t = 2 with aligned
cosets the uncoupled model is off by TV 0.22–0.25, the coupled ν by ≤ 0.03: the r-coupling (product of roots) is
real and of order 1 in the zero mass. For t = 3 the coupling acts only on fully split cubics (probability 1/6) and is
numerically small at μ ≈ 3. Higher moments (j ≥ 5) of coset-structured t = 3 sets at e = 12 deviate strongly at
p = 1009 (+35 % to +630 % for j = 5..8); this is inside the error term of B∞ (t^j e^{j−1}/√p ≫ 1 there) and the
zero mass is still within 0.009. These sets are in fact invariant under the index-3 subgroup (B_κ is a union of
D_3-classes), so e is effectively 3, and t^j·3^{j−1}/√p is still ≫ 1 for j ≥ 4 at p = 1009. Nothing here tests the asymptotic regime of G; the window needs p ≥ 10^{13}.

## 6. The truncated moment problem (J below 2⌈C/2⌉)

`scripts/lp_truncation.py`, `out/lp_truncation.txt`. For limiting profile families (w whole curves, h, h₂ aligned /
shifted coset curves of index d ∈ {2, 3, 4}, a Poisson part λ ∈ [0, C] step 0.05), compute M_1..M_J of ν exactly
and the least uniform relative violation of the moment equations by a law on {1..C} (LP).

- J = 3, any C ≥ 4, t = 2: the Poisson profile λ = 2 (μ = 2) is matched **exactly** by (2/3)δ₁ + (1/3)δ₄ —
  the q → ∞ limit of the char-3 {1,4} laws (q = 27 itself has (0.692, 0.308), M_1 = 1.923). This is an explicit feasible moment sequence (2, 4, 8): three moments never suffice.
- t = 3, C = 7, J = 4 and 5: **exact match** by three whole cubics (μ = 3, e = 1): ν has M_1..M_5 =
  (3, 9, 27, 78, 210), equal to those of the law (1/3, 0, 1/4, 1/3, 0, 0, 1/12) on {1..7} (the residual of Theorem
  F). This is an explicit feasible moment sequence for J = 5. At J = 6 it fails exactly: M_6(ν) = 720·(17/24) = 510,
  while that law has M_6 = 420. (deepen.md reported this point feasible with j ≤ 6; that used the Δ-band relaxation,
  which is loose here: for e = 1 the energy term is exact.) So for this profile the exact model closes the Theorem F
  residual with six moments, without the zero-density argument; G itself uses J = 8 for C = 7.
- Otherwise, J ≥ 4: no exact match in the families (minimum violation at J = 4: t = 2: 0.040 (C = 4), 0.018 (C = 5),
  0.0069 (C = 6), 0.0011 (C = 7); t = 3: 0.057 (C = 4), 0.019 (C = 5), 0.0063 (C = 6)). The violation shrinks with C,
  so for larger C a richer profile may well be feasible at J = 4.
- Label: **data / heuristic**. The families are not all profiles (deepen.md's outer relaxation at t = 2, C = 5,
  j ≤ 4 is feasible). Whether J = 4 already excludes (1..5)-sets at t = 2 is **open**. Theorem G does not need it.

## 7. Characteristic 3: where it fails at q = 9, 27 (and 243)

`scripts/control_char3.py`, `out/control_char3.txt` (own GF(3^r) arithmetic; e = 1; S = C_1 ∪ C_k ∪ V with
C_k = {(a, k a^t)}):

| q | t | S | generic-load histogram | P(0) | model ν(0) | M_1..M_4 measured | model |
|---|---|---|---|---|---|---|---|
| 9 | 3 | y = x³, y = g x³ (g non-square) | {1: 48, 4: 16} | 0 | 1/9 | 1.75, 3, 6, 6 | 2, 4, 8, 14 |
| 27 | 3 | y = ±x³ | {1: 468, 4: 208} | 0 | 1/9 | 1.923, 3.692, 7.385, 7.385 | 2, 4, 8, 14 |
| 27 | 5 | y = ±x⁵ | {1: 468, 4: 208} | 0 | 0.134 | 1.923, 3.692, 7.385, 7.385 | 2, 4, 8, 16 |
| 243 | 3 | y = ±x³ | {1: 39204, 4: 19360} | 0 | 1/9 | 1.992, 3.967, 7.934, 7.934 | 2, 4, 8, 14 |
| 243 | 5 | y = ±x⁵ | 9680 lines with load 0 | 0.165 | 0.134 | 1.992, 3.967, 7.19, 10.9 | 2, 4, 8, 16 |
| 1009 (prime) | 3 | y = ±x³ | 114 912 lines with load 0 | 0.113 | 1/9 | 1.998, 3.98, 7.85, 13.38 | 2, 4, 8, 14 |
| 3001 (prime) | 3 | y = ±x³ | 966 000 lines with load 0 | 0.107 | 1/9 | 1.999, 3.99, 8.07, 14.43 | 2, 4, 8, 14 |

**Failing step at q = 27:** Lemma M1/M2 (geometric monodromy S_t^k, needs char ∤ st(t−s), W60-monodromy-check §5.3; corrected from "char > t"). For t = 3 = char the pair
y = ±x³ has monodromy of index 2 in S_3 × S_3 (deepen.md §7: AGL(1,3), common quadratic resolvent); the model ν
is then false, the coupling forces loads {1, 4}, and the even-Bonferroni sum Σ_{i≤4}(−1)^iM_i/i! is exactly 0
(1 − 1.923 + 1.846 − 1.231 + 0.308 = 0) instead of ≥ 1/9. [Corrected after review.md: the earlier sentences
"for t = 5 > char 3 the inertia is wild", "over F_{3^r} it applies only to t = 2" and "with t > char the S_t model is
not the right one even asymptotically" are withdrawn as false.] The proof uses char ∤ st(t−s) (not primality as
such): over F_{3^r} it applies to (s,t) with 3 ∤ st(t−s), e.g. (1,2), (1,5), (2,7), and the c = 4 sets of
PG(2, 3^r) have t = 3. For (1,5) the covers are tame (inertia orders 2, 4, 5), and the q = 27/243 failure
(P(0) = 0.165, M_3 = 7.19 at q = 243; P(0) = 0.115 at q = 2187 against ν(0) = 0.134) is a pre-asymptotic effect
(q ≪ p0), not a failing lemma. Nothing in this note
passes q = 27 unduly. (The q = 9, t = 4 set {y = x⁴} ∪ {y = g x⁴} has 8 empty lines; the q = 9 cap-4 sets of the
S1-torus memo use other representatives.)

## 8. How this plugs into the chain

Chain (wave-59 synthesis §1): (S2 conjecture) bounded loads ⇒ S Hamming-close to an H-invariant set, H ∈ K;
(S1 theorem) no (1..C)-set is close to an H-invariant set with H ∈ K; together ⇒ c(PG(2,p)) → ∞.

- **S1 output of this note.** Theorem G_rob enlarges the torus part of K from {t ≥ j0(C), t^{j0}e^{j0−1} ≤
  p^{1/2−ε}} (R*) to {t ≥ 2, t^J e^{J−1} ≤ p^{1/2−ε}}, J = 2⌈C/2⌉, with an explicit tolerance η(C) =
  ℯ^{−1.65C}/(5C(C+1)) in place of the compactness constant ξ(C)/(C(C+1)). Theorem CH (S2-conjecture memo §5)
  takes Theorem B as a black box; replacing it by Theorem B∞ + Lemma Z gives CH for the enlarged class with the
  same proof. In growth form (G′ + Lemma R) the tolerance is explicit and the class is every split-torus subgroup
  with log(te) = o(log p).
- **What stays open.** (i) The S2 conjecture itself (equivalent to NO_C, wave-59 synthesis §1.2) — untouched.
  (ii) |H| ≤ p^{1−1/(2J−2)} (index e ≥ p^{1/(2J−2)}), in particular |H| ≤ p^{5/6} at C = 4: the e^{j−1} loss of
  Theorem B is unchanged here (B♭ of deepen2.md applies verbatim to B∞, since only the Parseval step is used, giving
  e^{(j−2)/2}τ^j; not re-derived). (iii) Widths t ≥ p^{1/(2J)} (typical cyclic subgroups have width ≍ √p).
  (iv) Singer subgroups.
- **Step that fails at q = 27:** Lemma M1/M2 inside Theorem B∞ (char ∤ st(t−s) fails for t = 3), see §7 and the errata. The Bonferroni and Lemma-Z steps
  are field-free; the failure is entirely in "the law is ν".

## 9. Labels and novelty

- Solid: Lemma N∞, Theorem B∞, Lemma Z, Theorems G, G′, G_rob (given Lemmas M1, M2, W of deepen.md and Lemma R).
- Data: §5 (exact laws), §7 (exact counts), §6 tables. Heuristic: §6 reading. Open: minimal J at t = 2, 3.
- Novelty: the classification of degenerate characters for all j (Lemma N∞), the coupled law ν, and Theorems G, G′,
  G_rob are **not found in the repo / literature read** (AGY v2 as recorded in novelty_log.md and deepen2.md §1;
  W28, W59 S1-torus memo/deepen/deepen2, S2-conjecture memo). The ingredients (Weil, trinomial monodromy (Cohen
  1980), Vieta, Bonferroni) are standard; the observation that an even Bonferroni sum of length ≥ C vanishes
  identically on {1..C}-laws is elementary.
- Not claimed: any statement for |H| ≤ p^{5/6} at C = 4, for widths t ≥ p^{1/8}, for Singer subgroups, or for
  general (1..C)-sets.

**ROUTE TO PROOF: no.** The note closes the narrow-width gap of the torus class (widths 2, 3 at index e ≫ log p,
every C, explicit) and makes the torus S1 statement uniform in the width, but the class still excludes itself for
the same reason random sets do (its law is ν, with zero mass ≥ ℯ^{−1.65μ}), and nothing reduces a general
(1..C)-set to it: the S2 conjecture is NO_C in disguise, and the small-|H| range (where the class becomes all sets)
is untouched.

## Files

- `scripts/torus_model.py` — exact generic-load histograms of H_{s,t}^{(e)}-invariant sets; the model ν (coupled and
  uncoupled); factorial moments.
- `scripts/run_compare.py` — §5; `out/compare_p1009.txt`, `out/compare_p2521.txt`.
- `scripts/charsum_threefull.py` — Lemma N∞ check at j = 3t; `out/charsum_threefull.txt`.
- `scripts/certificate.py` — κ_t, Bonferroni identity, explicit p0 of Theorem G, growth table, ν(0) family minima;
  `out/certificate.txt`.
- `scripts/lp_truncation.py` — §6; `out/lp_truncation.txt`.
- `scripts/control_char3.py` — §7 (GF(3^r) arithmetic, q = 9, 27, 243; primes 1009, 3001); `out/control_char3.txt`.

## AGY check (for novelty_log.md)

AGY = Asgarli, Ghioca, Yip, *Blocking sets from a union of plane curves*, arXiv:2510.15332 (v2), Des. Codes Cryptogr.
94 (2026) 217. Statements used for the comparison (as recorded in novelty_log.md and re-extracted in deepen2.md §1 /
review_deepen.md item 1): Thm 1.2 (q odd: no blocking set is a union of fewer than c₀ log q conics); Thm 1.3
(d ≥ 3, char > d: the least number of curves of degrees in {2..d} forming a blocking set tends to ∞); Thm 3.1
(curves all of whose components have degree ≥ 2 and are reflexive are not blocking for q large in terms of the
degree); Thm 1.4 (about c_d log q curves of degree d do block).

- An H_{s,t}^{(e)}-invariant (1..C)-set lies, off the triangle, on the K curves C_κ it meets; K can be as large as
  e·μ ≤ e·C′.
- **t = 2 (conics).** If K < c₀ log p, AGY Thm 1.2 already shows the union of those conics (hence S) is not
  blocking, for every e. Theorems G, G′ say something beyond AGY only when K ≥ c₀ log p, i.e. e ≫ log p / C: then
  S is a 1/e-fraction (per curve, a union of H-orbits) of unboundedly many conics, a configuration that AGY's
  statements do not cover and that AGY Thm 1.4 shows can block when the cap is not used (Θ(log q) conics block).
  The bounded cap enters through the Bonferroni identity (loads ≤ C ⇒ the length-J sum is 0).
- **t = 3 (cubics y^s = κx³, s ∈ {1, 2}; reflexive for p > 3).** For K bounded, AGY Thm 1.3 / Thm 3.1 apply (the
  three-whole-cubics residual of Theorem F is AGY's class, closed by the proof of Thm 3.1 or Lemma M2). G and G′
  concern K → ∞ (e → ∞), beyond the statements of Thm 1.3 / 3.1 (bounded number of curves).
- **Growth G′.** AGY give non-blocking with non-explicit constants for a bounded number of bounded-degree curves; G′ gives an
  explicit cap bound (1/5) log p / log(te log p) for invariant sets on up to e·C curves of degree t, uniform in
  e = p^{o(1)} and t = p^{o(1)}. W28 Corollary K*e (cap ≥ κ_t(p)/e) needs e·t = o(log p); Theorem D of deepen.md
  needs t → ∞.
- AGY v2 contains no torus, subgroup, invariant, cyclic, moment or coset content (word counts in review_deepen.md).
  Nothing in this note is in AGY's statements for e → ∞; for bounded e and bounded t it is AGY's class and is not
  claimed.
- Suggested novelty_log line: "W60-torus-narrow: Lemma N for all j (degenerate characters = constant exponents on full
  curves with zero sum), coupled root-product law ν, Theorems G/G′/G_rob (invariant (1..C)-sets excluded for every
  width t ≥ 2 when t^J e^{J−1} ≤ p^{1/2−ε}, J = 2⌈C/2⌉; cap ≥ (1/5)log p/log(te log p)). Beyond AGY Thms 1.2/1.3/3.1
  only for e → ∞ (number of curves met ≫ log p). Not found in the repo / literature read."

## TRIED_LOG entry draft

```
### W60-torus-narrow — Split-torus invariant sets of width 2, 3 at large index: full root-product law
- **Wave / dir:** wave 60, notes/research/2026-12-13_wave60_torus_narrow
- **Direction:** NO (structured class, Strategy 1)
- **Method & exact parameters:** extended Lemma N (deepen.md, j <= 2t) to all j: degenerate characters on the
  marked-root curve are exactly "constant exponent a_k on each full curve, 0 elsewhere, sum a_k = 0 mod e" (Vieta:
  product of roots = (-1)^{t+1} gamma^{u'} / kappa^v); hence all factorial moments of the generic-load law equal those
  of an explicit coupled model nu (line class r uniform; per curve uniform Frobenius in S_t; split curves carry
  classes uniform on a hyperplane sum = r - v[kappa]) up to 5(j+4) t^j e^{j-1} mu^j p^{-1/2}; nu(0) >= exp(-kappa_t mu)
  (kappa_2 = 1.386, kappa_3 = 1.648); even Bonferroni of length J = 2 ceil(C/2) vanishes on laws on {1..C}. Tests:
  exact load laws p = 1009, 2521, (s,t) in {(1,2),(1,3),(2,3)}, e in {12,36,60}, 5 profile types (60 runs);
  three-full-conic character sums p = 1009, e = 6; truncated LP over profile families (J = 3..C, C <= 7);
  char-3 control q = 9, 27, 243 and primes 1009, 3001.
- **Outcome:** Solid: Lemma N-infinity, Theorem B-infinity, Lemma Z, Theorem G (no invariant (1..C)-set for every
  width t >= 2 when C < (p-1)/(et) and an explicit inequality holds; t = 2, 3: e <= c p^{1/(2J-2)}, e.g. C = 4 at
  e <= c p^{1/6}, p0 = 10^{12.9} at t = 2, e = 1), Theorem G' (cap >= min((1/5) log p / log(te log p), (p-1)/(et)),
  every t >= 2: removes the t -> infinity condition of Theorem D), Theorem G_rob (Hamming-robust, explicit tolerance
  e^{-1.65C}/(5C(C+1))). Data: TV(measured law, nu) 0.002-0.029; root-product coupling visible (t = 2 aligned cosets:
  P0 0.096-0.099 measured, 0.097 coupled, 0.060 uncoupled). Three moments never suffice (Poisson mu = 2 = law
  (2/3)d1 + (1/3)d4); three whole cubics match a {1..7}-law up to J = 5, fail exactly at J = 6 (510 vs 420);
  otherwise J = 4 not matched inside the tested families for C <= 7 (heuristic). q = 27: y = +-x^3, +-x^5
  have P0 = 0 vs model 1/9, 0.134 (monodromy not S_t^k: char <= t). Beyond AGY only for e -> infinity.
- **Why it stopped:** finished for the class; the index loss e^{j-1} (|H| <= p^{5/6} at C = 4), widths >= p^{1/(2J)},
  Singer subgroups and the S2 conjecture are untouched.
- **Untried variants:** minimal J at t = 2, 3 (exact model moment space instead of families; is J = 4 enough for
  C = 5?); B-flat (deepen2.md) applied to B-infinity for thick profiles; the analogue of nu for Singer subgroups
  (needs a Singer Lemma N); F_q with char ∤ st(t−s) (the proof uses char ∤ st(t−s), not primality: e.g. (1,2), (1,5), (2,7) over F_{3^r}; done in W60-monodromy-check §5.3).
```
