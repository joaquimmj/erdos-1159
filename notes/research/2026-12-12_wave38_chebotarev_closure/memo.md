# Wave 38: explicit and degree-uniform Closure Lemma; escape criterion for transversal lines (W38-chebotarev-closure)

Status: research memo, reviewed (review.md); NO-GO as a route: Theorems A, B, C are solid with explicit but astronomical constants, the k = 1 part is subsumed by Blokhuis / AGY23, conic errors are ≈ p^{3/2} for symmetric families, Prop. E is only a necessary condition (exact for transversal lines), and closure is load-blind and capped by AGY's blocking curves (degree ≥ 4p^{3/4}+1 escapes below p). Review edits 1–7 applied.

It makes the W33 Closure Lemma explicit, extends its kill class (for k ≥ 2), and gives a necessary condition for
curve unions to escape it. All of this concerns algebraic sets only. No route to proof.

Lens: enlarge the class of structured sets that provably fail, with explicit constants.
(1) An explicit p₁(k, D, C) for unions of k reflexive curves of degree ≤ D (full or thinned).
(2) A degree D = p^θ with explicit θ, from an error term that is uniform in the degree.
(3) A statement of which non-reflexive curves escape (after review: a necessary condition, exact for transversal lines).
Numerics are at p = 101..503 for conics and cubics, plus q = 9, 27.

Labels: **solid** (proved here, or a direct consequence of a cited theorem whose statement I read),
**solid mod X**, **heuristic**, **data** (finite computation), **refuted**.

Compute: about 6 CPU-minutes in total, one core, nice 19. Scripts are in `scripts/`, outputs in `out/`.

---

## 0. Summary

1. **Thinning is irrelevant (solid, trivial; §2).** A line skew to Γ(F_p) is skew to every subset of
   Γ(F_p). So the Closure Lemma needs no hypothesis on S beyond S ⊆ Γ(F_p) ∪ E. Loads enter only through line
   components of Γ. The comparison "thinned unions beat m_K" from the W33 review concerns skew *fractions*, not
   closure.
2. **Where Entin's constant is ineffective (read).** In Entin's paper (arXiv:1805.05454, = [Ent21] in AGY), the
   *geometric* monodromy theorem (Thm 1.2: reflexive ⇒ Mon = S_{d₁}×…×S_{d_m}) is qualitative. Only the
   Chebotarev step (Thm 4.1, constants O_{comp(φ)}) is ineffective; Entin says this complexity bound comes from
   ultraproducts and "we will not pursue" an effective one.
3. **Theorem A (explicit Closure Lemma, all bounded degrees; solid mod Entin Thm 1.2 and Cafure–Matera).**
   - Inputs: Entin's qualitative monodromy and the explicit Lang–Weil bound of Cafure–Matera (math/0405302),
     applied to the incidence surfaces W_j of ordered j-tuples on a line.
   - Result: #skew ≥ σp² − A(k,D)p^{3/2} − B(k,D)p, with σ = ∏ der(d_i)/d_i! and A, B explicit.
   - The resulting p₁ (with |E| < σp/2 and C ≤ kD) is: 62 for one conic; 3.7·10¹¹ for 2 conics; 7.8·10¹⁰ for
     one cubic; 4.6·10²⁰ (2 cubics), 2.9·10³⁰ (3), 1.2·10⁵⁰ (5); 5.3·10¹⁵ for one quartic.
   - **Explicit, but vacuous at every computable p.**
4. **Theorem C (conics, small constants; solid; in substance Szőnyi 1992 / AGY Thm 1.1 / repo Lemma W, with
   explicit constants not found in the repo).**
   - #skew ≥ 2^{−k}(p²+p+1) − (k−1+2^{−k})p^{3/2} − (k(k+1)/2+2)p − k(p+1).
   - Closure for k conics holds with |E| < 2·LB/(p+1). Certified |E|: 14 (k = 2, p = 101), 184 (k = 2, p = 503),
     10 (k = 3, p = 503). The bound is non-vacuous at the requested primes only for k ≤ 2, and for k = 3 from
     p = 449.
   - LB > 0 needs p ≥ 62, 431, 2858, 17960 for k = 2, 3, 4, 5 (k ≲ (½ − o(1)) log₂ p asymptotically; 0.34–0.36
     observed for p ≤ 10⁵; the earlier "0.43" was a finite-range fit, corrected in review).
5. **Proposition D (one curve, prime-specific, θ = 1/4; solid but EMPTY: it is AGY23's remark after Thm 3.5
   plus E, and every set it covers has |S| < 3(p+1)/2, so Blokhuis alone kills it; review).**
   - S ⊆ Γ(F_p) ∪ E with Γ irreducible of degree D and loads of S ≤ p cannot block if
     (D−1)(D−2)√p + |E| < (p+1)/2 (Blokhuis 1994 + Aubry–Perret).
   - This is the only statement here that uses primality beyond "p > D". It lives below the window centre
     (|S| < 3(p+1)/2), as the centre filter predicts.
6. **Theorem B (degree-uniform; solid mod Entin Thm 1.2 + Cafure–Matera).**
   - Hypotheses: k curves of degrees in [2, D] and |E| < 3^{−k}p/4. Such a union is not blocking once
     D ≤ ½·min{(p^{1/2}/(12(3e)^k))^{1/(2J₀)}, (p/(72(3e)^k))^{3/(13J₀)}}, where J₀ = J₀(k) is the least odd J
     with k^{J+1}/(J+1)! ≤ 3^{−k}/4.
   - Asymptotically θ_k = 3/(13J₀) = 0.077, 0.033, 0.021, 0.018, 0.014 for k = 1..5 (J₀ = 3, 7, 11, 13, 17;
     J₀ ≈ 3.5k).
   - θ_k ∝ 1/k for any Bonferroni/Lang–Weil route (heuristic).
   - The constants are vacuous in practice: D ≤ 2.3 at p = 10¹², D ≤ 1.5·10⁷ at p = 10¹⁰⁰ for k = 1.
   - **k = 1 is dominated (review):** for k = 1 and |E| < σp/2 ≤ p/4, |S| ≤ p+1+(D−1)(D−2)√p+p/4 < 3(p+1)/2 in
     Theorem B's range (D ≤ p^{0.077}), and in Theorem A from p ≈ 40 for cubics, so Blokhuis kills all of it. AGY23
     Thm 1.1 is explicit for one irreducible curve at any q (q ≥ (d−1)²(d−2)⁴, i.e. θ = 1/6; Thm 1.2: cubics,
     q ≥ 5), which beats θ₁ = 0.077 and p₁ = 7.8·10¹⁰ for one cubic. The content of Theorems A/B beyond Blokhuis is k ≥ 2.
7. **Ceilings for any load-blind closure (solid, from AGY23 Thm 1.4 and AGY Thm 1.4).**
   - k = 1: false for θ > 3/4 at infinitely many primes (irreducible blocking curves of every degree
     ≥ 4p^{3/4}+1).
   - D = 3: false for k ≥ c₃ log p.
   - Proven kill region: {k = 1, θ < 1/4} ∪ {θ < θ_k} (the k = 1 part is already Blokhuis / AGY23). Heuristic
     ceiling for k = 1: θ ≈ 1/2 (irreducible interpolants of small-load blocking sets; this dimension-count
     heuristic and the bracket C₀p^{1/4} ≤ d_min ≤ C₁p^{3/4} are in AGY23's introduction).
8. **Proposition E (necessary condition for escape, exact for transversal lines; solid mod Entin Thm 4.1, which
   needs no reflexivity; each Γ_i defined over F_q).**
   - Statement: if the Frobenius coset Φ of the line-section monodromy contains a *joint derangement*, then
     Γ(F_q) ∪ E (|E| = o(q)) fails to block for all large q in a bounded-complexity family; so escape ⇒ Φ "jointly
     intersective". Conversely, if Φ has none, every *transversal* line meets Γ(F_q); the ≍ q non-transversal lines
     must still be blocked, which in general costs ≳ q/deg(Γ*) extra points, so the converse is not proved (the
     earlier "⇔ / exact criterion" wording was overstated; review).
   - Consequences: reflexive unions never escape (Φ = ∏S_{d_i}). A single component with Φ = G⁰ never escapes
     (Jordan).
   - The two escape mechanisms are coupled geometric monodromy (char-2 conics y = c_i x², c₁+c₂+c₃ = 0) and a
     constant-field twist (Boros / Bruen–Fisher pairs y = cx^Q, y = c′x^Q with c′/c ∉ (F_q^*)^{Q−1}).
   - The coset prediction for the pair at q = 9 and 27 (patterns (0,1), (1,0), (1,3), (3,1) with frequencies
     1/3, 1/3, 1/6, 1/6, and 0 skew lines exactly for non-square ratio) is matched exactly (data).
   - **At primes (corrected in review):** for each fixed D, no union of degree ≤ D escapes at p ≫_D 1 (explicitly
     for D ≤ p^{θ_k}, Thm B). For D growing with p, escape does occur below degree p: AGY23 Thm 1.4 gives reflexive
     geometrically irreducible blocking curves of every degree ≥ 4p^{3/4}+1 at infinitely many primes, and AGY23 also
     gives degree (p−1)/r+1. Frobenius-type curves are invisible, since y = Σ a_i x^{p^{e_i}} has the F_p-points of
     a curve of degree < p. Every subset of AG(2,p) is the F_p-point set of a curve of degree ≤ 2(p−1) (trivial).
9. **Numerics (data).**
   - *Random* conic unions at p = 101..503: |skew − σN| ≤ 1.3p (no p^{3/2} term visible). Not in general (review):
     concentric (x²+y² = c_i z²) and pencil (yz = x²+a_i z²) conic unions show err ≈ 0.1–0.4·p^{3/2} (reviewer
     data, p ≤ 3001; err/p up to 12.2 at p = 2003, k = 4), likely from torus symmetry.
   - Cubic unions: |skew − σN| ≤ 12.4·σp^{3/2}, and the normalised error grows roughly linearly in k on k ≤ 7
     (2.75, 4.22, 5.78 at k = 2, 3, 5; heuristic, random curves only; the true threshold may be polynomial in k,
     not the exponential p₁ of Theorem A).
   - Random curves up to D = 40 = p^{0.59} at p = 503 (k ≤ 5): skew/σN ∈ [0.83, 1.23].
   - The extra set needed to block all skew lines is far above the lemma's σp/2. For example, cubics need
     |E| ≥ 0.72p (k = 1) and 0.09p (k = 5), against σp/2 = 0.17p and 0.002p.

**ROUTE TO PROOF: no.**
- The kill class grows from "bounded degree" to "degree p^{θ_k}" for k ≥ 2 curves, with explicit but
  astronomically large constants (the k = 1 part adds nothing beyond Blokhuis).
- Escape now has a necessary condition (exact for transversal lines); at primes nothing of bounded degree escapes
  for p ≫_D 1, but AGY23's blocking curves of degree ≥ 4p^{3/4}+1 do escape below degree p.
- But the class is still algebraic, closure is load-blind (its ceiling is set by the AGY blocking-curve
  constructions), and the missing step "bounded loads ⇒ S ⊆ Γ ∪ E with (k, θ) in the kill region" is untouched.

---

## 1. Inputs read

- A. Entin, *Monodromy of hyperplane sections of curves and decomposition statistics over finite fields*,
  arXiv:1805.05454 (TeX source read: §1, §2 reflexivity/quasireflexivity, §3 statement, §4 Chebotarev, §5 proof
  of Thm 1.1, §6.1 Cor 1.3 case (iii)). Key quotes:
  - Thm 1.2: "Assume that C is reflexive … Then Mon(PSec(C)/Sec(C)) = S_{d₁}×…×S_{d_m}" (geometric, over an
    algebraically closed field, no constants).
  - Thm 4.1 (uniform Chebotarev for finite étale φ: X → Y) has error O_{comp(φ)}(q^{−1/2}). On the complexity
    bounds: "The easiest way to show this is by using ultraproducts … which gives an ineffective (but finite)
    bound. In principle … it is possible to obtain an effective bound … but we will not pursue this here."
  - Prop 2.1: in char ≠ 2, quasireflexive ⇔ reflexive ⇔ the generic point is not a flex. Hefez: a non-reflexive
    plane curve that is not a line has degree ≥ char.
- Asgarli–Ghioca–Yip, arXiv:2510.15332 (TeX read in full for §1–§3 and the end of §5): Thm 1.1 (conics,
  c₀ log q, via Slavov's explicit square-value lemma), Thm 3.1, Thm 3.2 (Entin as quoted), Thm 1.4 (blocking
  families of ≈ c_d log q curves of degree d), Remark (Pardini: smooth nonreflexive ⇒ d ≡ 1 mod p).
- Asgarli–Ghioca–Yip, *Plane curves giving rise to blocking sets over finite fields*, arXiv:2208.13299 (§1–3
  read): Thm 1.1 (irreducible degree d, q ≥ (d−1)²(d−2)⁴ ⇒ not blocking), the Remark after Thm 3.5 (q = p via
  Blokhuis), Thm 1.4 (irreducible nontrivially blocking curves of every degree d ≥ 4p^{3/4}+1 for infinitely
  many p), Frobenius-nonclassical constructions.
- Cafure–Matera, arXiv:math/0405302 (statement read): for an absolutely irreducible F_q-variety V ⊂ A^n of
  dimension r and degree δ, if q > 2(r+1)δ², then |#V(F_q) − q^r| ≤ (δ−1)(δ−2)q^{r−1/2} + 5δ^{13/3}q^{r−1}.
- Repo: W1-A01-defin, W33-synthesis memo and review (Closure Lemma, Theorem E), W22A-curvefam (the
  "intersective monodromy" heuristic and its untried variant), W13-kestenband Lemma W, Theorem PS (W30-yes-recursive),
  W1-C01-agyq54, W25-Kr-theoremK. Grep of TRIED_LOG for "Closure Lemma", AGY, Entin, reflexive, intersective.

Search: the arXiv API query "au:Entin" returned the Entin papers above, plus 1810.07512 and 1409.0846
(restricted specialisations; Bateman–Horn); only the abstracts of those two were seen. I found no effective
version of Entin's Thm 1.1 in the literature I read.

---

## 2. Set-up and the trivial reduction

Notation. p is an odd prime. Γ = Γ₁ ∪ … ∪ Γ_m are distinct geometrically irreducible curves over F_p of
degrees d_i ∈ [2, D], with D < p. Write σ = ∏ der(d_i)/d_i!, where der(d)/d! = Σ_{j≤d}(−1)^j/j! ≥ 1/3
(W33 Lemma 3.1). A line is *skew* to a set if it misses it.

**Remark 2.1 (solid, trivial).** If S ⊆ Γ(F_p) ∪ E, every line skew to Γ(F_p) that avoids E is skew to S. So
"S is not blocking" follows from #{lines skew to Γ(F_p)} > |E|·M, where M ≤ p+1 is the maximum number of
Γ-skew lines through a point of E. The hypothesis "loads of S ≤ C" is used only for line components of Γ
(put S ∩ ℓ, at most C points, into E). Components that are not geometrically irreducible have at most D²/4
rational points (AGY23 Lemma 3.1); put them into E as well. So **thinning is irrelevant to the Closure Lemma.**

**Remark 2.2 (solid).** A point of E covers at most M skew lines, and M ≤ p+1 − ⌈(|Γ_i(F_p)|−1)/d_i⌉ for every i
(lines through P meeting Γ_i(F_p) number at least (|Γ_i(F_p)|−1)/d_i). For a union of nondegenerate conics,
M ≤ (p+1)/2 (an interior point of Q₁ lies on (p+1)/2 external lines of Q₁, an exterior point on (p−1)/2, and a
point of Q₁ on none). This gains a factor of about D/(D−1) in the E-threshold, and a factor of 2 for conics.

---

## 3. Theorem A: explicit closure for unions of bounded degree

Coordinates. Choose coordinates with (0:1:0) ∉ Γ (possible because |Γ(F_p)| ≤ kD(p+1) < p²+p+1). Count only
non-vertical lines L_{α,β}: y = αx + β, and only *affine* points. The at most kD rational points of Γ at infinity
are moved into E (they lie on at most kDp non-vertical lines). For a non-vertical line, N_i(L) =
#(Γ_i^{aff}(F_p) ∩ L) ≤ d_i, because Γ_i is not a line.

**Exact expansion (solid).** Since 0 ≤ N_i ≤ d_i,
1[N_1 = … = N_m = 0] = ∏_i Σ_{j_i=0}^{d_i} (−1)^{j_i} C(N_i, j_i). Hence
skew_nv = Σ_{0 ≤ j ≤ d} (−1)^{|j|} S_j, with S_j = Σ_L ∏_i C(N_i(L), j_i).

The model value is S_j ≈ p²/j!, with j! = ∏ j_i!. Since Σ_j (−1)^{|j|}/j! = σ, the main term is σp².

**Lemma A.1 (the incidence surfaces; solid mod Entin Thm 1.2).** For j ≠ 0 let
V_j ⊂ A^{2+|j|} = {(α, β, (u_{i,a})_{i, a ≤ j_i}) : f_i(u_{i,a}, αu_{i,a} + β) = 0}. Then
V_j = W_j ∪ (components inside the diagonals u_{i,a} = u_{i,b}), where W_j is geometrically irreducible, defined
over F_p, of dimension 2 and degree δ_j ≤ ∏(2d_i)^{j_i}. Moreover
j!·S_j = #W_j(F_p) − Bad_j with 0 ≤ Bad_j ≤ Σ_i d_i²(p+1)·∏ d_i^{j_i}.

*Proof.*
- Every component of V_j has dimension ≥ 2 (|j| equations in |j|+2 variables). Fibres over (α, β) are finite,
  because no Γ_i is a line. So every component has dimension 2 and dominates the (α, β)-plane.
- Over the dense open set Sec′ (lines meeting each Γ_i in d_i distinct affine points), the part of V_j off the
  diagonals is the finite étale cover of component-wise injective tuples. Its geometric monodromy is
  ∏S_{d_i} (Entin Thm 1.2; restriction to a dense open subset of the normal base does not change it), which is
  transitive on such tuples. So this cover is geometrically connected, hence (étale over smooth) irreducible.
- Its closure W_j is the unique non-diagonal component, so it is Galois-stable and defined over F_p.
- Degree: each equation has total degree ≤ 2d_i in (u, α, β). Apply the Bézout inequality.
- A rational tuple with distinct entries lies on no diagonal component, so it lies on W_j. A rational point of
  W_j on a diagonal lies over a line outside Sec′: a tangent line, at most d_i(d_i−1)(p+1) of them per
  component (the dual curve has degree ≤ d(d−1)); or a line through a point of Γ_i at infinity, at most d_i·p of
  them; also the (p+1) lines through each rational singular point, which the count Σd_i²(p+1) still covers by
  Plücker, since the class drops by ≥ 2 per node and ≥ 3 per cusp (nit from review). Each such line carries
  ≤ ∏ d_i^{j_i} tuples. ∎

**Theorem A (solid mod Entin Thm 1.2 and Cafure–Matera).** Under §2 notation, with ε_i = (d_i−1)(d_i−2)√p +
d_i + 1 (Weil bound for the affine part, as quoted by Cafure–Matera):

  #{lines skew to Γ(F_p)} ≥ σp² − Σ_{0<|j|≤2} R_j − Σ_{|j|≥3} [(δ_j−1)(δ_j−2)p^{3/2} + 5δ_j^{13/3}p + Bad_j]/j! − kDp,

valid when p > 6δ_j² for every j used. The elementary terms are:
- j = e_i: R_j = pε_i (S_j = p·N_i^{aff}).
- j = e_i + e_l: R_j = p(ε_i+ε_l) + ε_iε_l + d_l(p+ε_i) + (p−1)d_id_l (vertical pairs and Bézout coincidences).
- j = 2e_i: R_j = pε_i + ε_i²/2 + (p+ε_i)d_i/2.

*Proof.* Apply Cafure–Matera with r = 2 to each W_j with |j| ≥ 3 and combine with Lemma A.1. The cases |j| ≤ 2
are direct incidence counts. ∎

**Corollary A.2 (explicit Closure Lemma).** If S ⊆ Γ(F_p) ∪ E, loads of S ≤ C, and the right-hand side of
Theorem A exceeds (|E| + k(C + D²))(p+1), then S is not blocking. `scripts/consts.py` computes the least real
p₁ beyond which this holds with |E| = σp/2 and C = kD (all degrees equal to D):

| D \ k | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| 2 (conics) | 62 | 3.7·10¹¹ | 5.7·10¹⁶ | 8.9·10²¹ | 1.4·10²⁷ |
| 3 (cubics) | 7.8·10¹⁰ | 4.6·10²⁰ | 2.9·10³⁰ | 1.8·10⁴⁰ | 1.2·10⁵⁰ |
| 4 | 5.3·10¹⁵ | 2.5·10³⁰ | 1.3·10⁴⁵ | 6.3·10⁵⁹ | 3.1·10⁷⁴ |

Reading (solid as arithmetic): explicit, but vacuous at p = 101..503 except for a single conic, which is
trivial anyway. The k = 1 column is dominated by Blokhuis (|S| < 3(p+1)/2) and by AGY23 Thm 1.1–1.2 (review). The size comes from the δ²-term of Cafure–Matera with δ = (2D)^{|j|} for |j| up to kD, and from
the 5δ^{13/3}p term. The novelty is only the explicitness. AGY §2 already runs Cafure–Matera explicitly
(through Slavov's lemma) for conic unions; the extension to degree ≥ 3 via Entin's monodromy on the tuple surfaces
W_j was not found in the repo / literature read.

**Heuristic A.3 (true size of the error; data §8.1).** For *random* conic unions the observed error is O(p). The
suggested explanation "b₁ = b₃ = 0 for the double covers of the dual plane branched along products of dual conics"
is REFUTED in general (review): concentric and pencil conic unions show err ≈ 0.1–0.4·p^{3/2}. For random cubics the observed error grows roughly linearly in k times σp^{3/2} (heuristic):
each elliptic component contributes its Frobenius trace, weighted by the skew probability of the others. So the
true threshold may be polynomial in k (p ≳ (2k)² for |E| ≤ σp/2), not exponential (heuristic). A proof would need H³_c(W_j) as a
∏S_{d_i}-representation. Not attempted.

---

## 4. Theorem C: conics with small explicit constants

**Lemma 4.1 (solid; checked per line at p = 101, 103, 151, `out/check_conic_char.txt`).** Let Q(x) = xᵀMx be a
nondegenerate conic over F_p, p odd, and Q*(ℓ) = ℓᵀ adj(M) ℓ. Then the line ℓ·x = 0 is external
⇔ χ(−Q*(ℓ)) = −1, tangent ⇔ Q*(ℓ) = 0, and secant ⇔ χ(−Q*(ℓ)) = 1.
*Proof.* For a basis v, w of ℓ^⊥, Binet–Cauchy gives (vᵀMv)(wᵀMw) − (vᵀMw)² = (v×w)ᵀadj(M)(v×w), and v×w is a
nonzero multiple of ℓ. A binary quadratic form has a nontrivial rational zero iff −det is a square. ∎

**Theorem C (solid).** For k distinct nondegenerate conics over F_p, p odd:

  #{lines skew to all} ≥ 2^{−k}[(p²+p+1) − Σ_{t=1}^{k} C(k,t)((2t−1)p^{3/2} + (2t²+1)p + 1)] − k(p+1)
                    = 2^{−k}p² − (k−1+2^{−k})p^{3/2} − O(k²p).

*Proof.*
- Let Z be the union of the dual conics (|Z(F_p)| ≤ k(p+1)). Then
  #skew = Σ_{ℓ∉Z} ∏(1−χ(−Q_i*(ℓ)))/2 = 2^{−k}Σ_T (−1)^{|T|} Σ_{ℓ∉Z} χ(F_T(ℓ)), with F_T = ∏_{i∈T}(−Q_i*).
  Restoring ℓ ∈ Z costs at most |Z| in total.
- F_T is homogeneous of degree 2t and squarefree (dual conics of distinct conics are distinct irreducible
  conics), so χ(F_T) is well defined on P²(F_p).
- Choose (0:1:0) ∉ Z. On the chart z = 1, for each x₀ the polynomial g(y) = F_T(x₀, y, 1) has degree exactly 2t.
  Unless the vertical line x = x₀ is tangent to some Q_i* (≤ 2t lines) or passes through some Q_i* ∩ Q_l*
  (≤ 4C(t,2) lines), g has a simple root, so it is not c·h². Weil then gives |Σ_y χ(g)| ≤ (2t−1)√p.
- The bad x₀ (≤ 2t²) and the line at infinity contribute ≤ 2t²p + p + 1. ∎

**Corollary C.1 (explicit Closure Lemma for conics; solid).** Let S ⊆ Γ(F_p) ∪ E, where Γ is k nondegenerate
conics plus line components (≤ C points each) plus conjugate line pairs (≤ 1 point each). By Remark 2.2, S is not
blocking if |E| + k(C+1) < 2·LB_C/(p+1). Certified |E| (floor(2·LB/(p+1)); −1 = vacuous; `out/consts.txt`):

| k | 101 | 151 | 199 | 251 | 307 | 401 | 503 | 1009 | 10007 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 86 | 133 | 179 | 230 | 284 | 376 | 475 | 972 | 9901 |
| 2 | 14 | 33 | 52 | 74 | 98 | 139 | 184 | 413 | 4741 |
| 3 | −1 | −1 | −1 | −1 | −1 | −1 | 10 | 97 | 2056 |
| 4 | −1 | … | | | | | −1 | −1 | 608 |

LB > 0 first at p = 62, 431, 2858, 17960, 106687 for k = 2..6, i.e. k ≤ (½ − o(1)) log₂ p asymptotically (from
2^{−k}√p ≈ k; 0.34–0.36 observed for p ≤ 10⁵). In substance this is
Szőnyi's suggested proof (the remark after AGY's proof of Thm 1.1) and repo Lemma W (W13-kestenband) / Theorem PS (W30-yes-recursive; ½ log₂ q). New here are only the explicit
constants and the E-robust form with the factor-2 gain. The observed error is ≤ 1.3p for *random* conics (§8.1), but
≈ 0.1–0.4·p^{3/2} for concentric and pencil families (review), so "b₃ = 0 ⇒ k ≈ log₂ p − O(log log p)" is REFUTED
for symmetric families.

---

## 5. Proposition D: one curve, using that p is prime

**Proposition D (solid, but adds no new non-blocking set: review).** Let Γ be an F_p-irreducible curve of degree D ≥ 2 (p prime), let S ⊆ Γ(F_p) ∪ E, and
suppose every line meets S in ≤ p points. If (D−1)(D−2)√p + |E| < (p+1)/2, then S is not blocking.
*Proof.*
- If Γ is not geometrically irreducible, |Γ(F_p)| ≤ D²/4; otherwise |Γ(F_p)| ≤ p+1+(D−1)(D−2)√p (Aubry–Perret,
  arithmetic genus ≤ (D−1)(D−2)/2).
- A blocking S containing no full line has |S| ≥ 3(p+1)/2 (Blokhuis 1994). ∎

So one curve fails up to D ≈ p^{1/4}/√2, with |E| up to ≈ p/2. This is AGY23's remark after their Thm 3.5,
extended by E. It is empty as a kill statement: every set it covers has |S| < 3(p+1)/2, so Blokhuis alone kills it,
whatever curve it lies on. It is the only statement here whose proof uses primality beyond p > D, and it applies only when
|S| < 3(p+1)/2, below the window centre. For k ≥ 2 curves, |Γ(F_p)| ≈ kp ≥ 3(p+1)/2, so size arguments are void.
This is the centre filter (W33 Lemma 2.2) in action.

---

## 6. Theorem B: degree uniformity, θ_k = 3/(13J₀(k))

**Theorem B (solid mod Entin Thm 1.2 and Cafure–Matera; constants computed by `scripts/consts.py`,
reproduced in review; the Bad_j terms are absorbed by the slack from 5 to 6 in the Δ^{13/3} condition).** Fix k. Let J₀ be the least odd integer with k^{J₀+1}/(J₀+1)! ≤ 3^{−k}/4, and put
Δ = (2D)^{J₀}. Suppose:
- Γ consists of k geometrically irreducible F_p-curves of degrees in [2, D], with D < p;
- p > 6Δ²;
- e^kΔ²p^{3/2} ≤ 3^{−k}p²/12, 6e^kΔ^{13/3}p ≤ 3^{−k}p²/12, and 4k²D²p^{3/2} ≤ 3^{−k}p²/12.

Then Γ(F_p) ∪ E is not blocking for |E| < 3^{−k}p/4 − k(C+D²) − kD.

*Proof.*
- Bonferroni with odd J₀ applied to N = ΣN_i gives 1[N=0] ≥ Σ_{J≤J₀}(−1)^J C(N,J).
- The model value of the right side is β(J₀) = Σ_{|j|≤J₀}(−1)^{|j|}/j!. Bonferroni for the uniform model on
  ∏S_{d_i} gives β ≥ σ − e_{J₀+1} ≥ σ − k^{J₀+1}/(J₀+1)! ≥ (3/4)σ, because σ ≥ 3^{−k}.
- Theorem A's error terms, restricted to |j| ≤ J₀, use Σ_{|j|=J} 1/j! ≤ k^J/J!, so Σ_J ≤ e^k, and δ_j ≤ Δ.
  The three displayed conditions make the total error ≤ 3^{−k}p²/4. ∎

Asymptotically D ≤ ½(p/(72(3e)^k))^{3/(13J₀)}: θ_k = 3/(13J₀).

| k | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| J₀ | 3 | 7 | 11 | 13 | 17 | 21 |
| θ_k | 0.0769 | 0.0330 | 0.0210 | 0.0178 | 0.0136 | 0.0110 |
| admissible D at p = 10¹⁰⁰ | 1.5·10⁷ | 749 | 50 | 24 | 9 | 5 |

At p = 10¹² no D ≥ 3 is admissible for any k (D ≤ 2.3 for k = 1). **Explicit, vacuous at every computable p.**

Remarks.
- (i) (Heuristic.) The 1/k appears intrinsic to this route. Bonferroni needs J₀ ≍ k terms, each costing δ² ≍ D^{2J}. A
  genus-based fibre count would give D^{J+1} instead of D^{2J} (θ ≈ 1/(2J₀) ≈ 0.14/k), but it needs per-centre
  monodromy control (uniform position of projections from every point), which I could not make explicit.
- (ii) Data: random unions keep skew/σN ∈ [0.83, 1.23] up to D = 40 = p^{0.59} at p = 503 (§8.2). Random curves
  have a_p = O(√p), not O(g√p) (Katz–Sarnak heuristic). The worst-case curves are what force θ ≤ 1/4 for the
  J = 1 term.
- (iii) **Ceilings (solid).** A closure statement that ignores loads ("Γ(F_p) ∪ E not blocking") is *false*:
  - for k = 1 and every D ≥ 4p^{3/4}+1, at infinitely many primes (AGY23 Thm 1.4);
  - for D = 3 and k ≥ c₃ log p (AGY Thm 1.4).

  Heuristic ceiling for k = 1: every set S of s points lies on a curve of degree ⌈√(2s)⌉ (dimension count). A
  blocking set B with max load < √(2|B|) has no forced line components, and a generic member of the linear system
  through B is plausibly geometrically irreducible (Bertini; not checked). Then closure fails at k = 1,
  θ ≈ 1/2. So the load-blind kill region is contained in {θ < 3/4 for k = 1 (≈ 1/2 heuristically)} ∩ {k ≤ c log p},
  and the proven part is {k = 1, θ < 1/4} ∪ {θ < θ_k}. (This ceiling map, p^{1/4} from Blokhuis + Hasse–Weil,
  p^{3/4} from Thm 1.4, and the ½ dimension-count heuristic, is in AGY23's introduction; here it is only assembled
  for the load-blind closure question.)
- (iv) Bridge to NO (solid, elementary). Every (1..C)-set S lies on a curve of degree ≤ √(2Cp)+1, i.e.
  θ = 1/2 + o(1), but possibly with ≍ √p components. So NO_C would follow from closure at (k unbounded, θ = 1/2),
  a region where load-blind closure is false by (iii). Any NO proof through algebraic covering must use the
  loads of S on Γ, i.e. must handle thinning, and that is exactly the S\* missing step.

---

## 7. Proposition E: exactly which curves escape

Setting. Γ ⊂ P² over F_q, with no line components and geometrically irreducible components Γ_i of degree
d_i ≥ 2, **each Γ_i defined over F_q** (otherwise G sits in a wreath product, Entin Thm 5.2). The cover PSec(Γ) → Sec(Γ) (transversal lines with a marked intersection point) is finite étale for every
reduced curve, reflexive or not. Its geometric monodromy is G⁰ and its arithmetic monodromy is G, with
G⁰ ⊴ G ⊆ ∏S_{d_i} and G/G⁰ cyclic, generated by Frobenius. Let Φ ⊆ G be the Frobenius coset, and
Der = {g : g fixes no point of any block H ∩ Γ_i}.

**Proposition E (solid mod Entin Thm 4.1 — Chebotarev for any finite étale cover with geometrically irreducible
base; complexity O_d(1)). A necessary condition for escape, exact for transversal lines.**

  #{L ∈ Sec(Γ)(F_q) skew to Γ(F_q)} = q²·|Φ ∩ Der|/|G⁰| + O_d(q^{3/2}),

and the non-transversal lines number O(d²q). Hence, in any family of bounded total degree:
- (a) if Φ ∩ Der ≠ ∅, then Γ(F_q) ∪ E is not blocking for |E| < (|Φ∩Der|/|G⁰|)q/2 and q ≥ q₀(d);
- (b) if Φ ∩ Der = ∅ (Φ *jointly intersective*), every transversal F_q-line meets Γ(F_q), and blocking reduces to
  the ≍ q tangent lines and lines through singular points; if those are skew, blocking them needs ≳ q/deg(Γ*)
  extra points, so (b) does not by itself give escape.

*Proof.* Entin's Thm 4.1: the density of a class 𝒞 ⊆ Φ is ν|𝒞|/|G| = |𝒞|/|G⁰|, with ν = [G : G⁰]. A transversal
line is skew iff its Frobenius element lies in Der. ∎

Consequences.
1. **Reflexive unions never escape (solid).** G⁰ = ∏S_{d_i} by Entin Thm 1.2, so G = G⁰ = Φ, and
   (d₁-cycle, …, d_m-cycle) ∈ Der.
2. **One component with Φ = G⁰ never escapes (solid).** Jordan: a transitive group on ≥ 2 points contains a
   derangement. An escape therefore needs ≥ 2 components, or a twist Φ ≠ G⁰.
3. **Mechanism I: coupled geometric monodromy (solid, example).** In char 2 take y = c_ix², i = 1, 2, 3, with
   c₁+c₂+c₃ = 0 (the conics of W33-type1n Construction B / Illés–Szőnyi–Wettl type). A line y = ax+b, a ≠ 0,
   meets y = c_ix² iff Tr(c_ib/a²) = 0. Then G⁰ = {(ε₁,ε₂,ε₃) ∈ C₂³ : ε₁ε₂ε₃ = 1} contains no joint
   derangement (1,1,1). An abstract model of the same mechanism: S₃ acting on 3 points and, via the sign, on 2
   points. Every element fixes a point in one of the two actions, so a cubic coupled to a conic through its
   discriminant field would block every transversal line. Entin forbids this for reflexive curves.
4. **Mechanism II: constant-field twist (solid; verified exactly at q = 9, 27).**
   - Γ = {y = cx^Q} ∪ {y = c′x^Q}, Q = p^e ≥ p, F_Q ⊆ F_q. The roots of cx^Q − ax − b form a coset of
     V_a = ker(x ↦ cx^Q − ax), so G⁰ ⊆ AGL-type groups, with linear parts coupled through (c′/c)^{1/(Q−1)}.
   - If c′/c ∉ (F_q^*)^{Q−1}, Frobenius acts on (c′/c)^{1/(Q−1)} by a nontrivial ω ∈ F_Q^*. Every element of Φ
     then has the form (x ↦ ζx+t, x ↦ ζωx+t′), and either ζ ≠ 1 or ζω ≠ 1, so some component has a fixed point.
   - For Q = 3 at q = 9 and 27 (`out/fq_tests.txt`):
     - non-square ratio: 0 skew non-vertical lines and max load 4;
     - square ratio: 16 (q = 9) and 156 (q = 27) skew lines;
     - the joint root-count patterns on lines with a ≠ 0 are exactly (0,1): 1/3, (1,0): 1/3, (1,3): 1/6,
       (3,1): 1/6, as the coset predicts.

     This is the Boros / Bruen–Fisher / two-graph mechanism, and the "intersective monodromy" heuristic of
     W22A-curvefam, made exact.
5. **At primes (solid).**
   - (a) Degree < p: every geometrically irreducible curve is reflexive (Hefez). For each *fixed* D, nothing of
     degree ≤ D escapes once p ≫_D 1 (explicitly for D ≤ p^{θ_k}, Theorems A and B). This does **not** extend to all
     degree < p: AGY23 Thm 1.4 gives reflexive geometrically irreducible blocking curves of every degree
     ≥ 4p^{3/4}+1 at infinitely many primes, and AGY23 also gives degree (p−1)/r+1 for p > r⁴ (corrected in review;
     the earlier "nothing of degree < p escapes" contradicted §6(iii)).
   - (b) Frobenius-type curves are invisible. On F_p, x^{p^e} = x, so y = Σa_i x^{p^{e_i}} + g(x) has the
     F_p-points of y = Σa_i x + g(x). More generally, Γ(F_p) depends only on f mod (x^p − x, y^p − y), so it is the
     F_p-point set of a curve of degree ≤ 2(p−1).
   - (c) Every subset T ⊆ AG(2,p) is the zero set on F_p² of
     h_T = Σ_{(a,b)∉T}(1−(x−a)^{p−1})(1−(y−b)^{p−1}), of degree ≤ 2(p−1). So in degree ≥ 2p−2 the curve class
     contains every point set, and "which curves of degree in [p, 2p) escape" is the original problem.
     Geometric irreducibility of a generic perturbation h_T + (x^p−x)r₁ + (y^p−y)r₂ is plausible by Bertini
     (heuristic).

   So at primes: no bounded-degree escape for p ≫_D 1, escape by AGY23 curves from degree ≈ 4p^{3/4}, and trivially
   every point set at degree 2p−2 (5(c)). The non-reflexive char-p mechanisms (I, II) cannot occur at primes in
   degree < p. This is the precise sense in which "every known
   bounded-cap family is non-reflexive" (W33 Obs. 3.4) predicts nothing beyond Theorems A/B.

---

## 8. Numerics

### 8.1 Error terms for conic and cubic unions, p = 101..503 (`out/skew_conics.txt`, `out/skew_cubics.txt`)

Setup: k *random* curves (rejecting line components and point counts outside the Weil range), 5 seeds,
p ∈ {101, 151, 199, 251, 307, 353, 401, 449, 503}. err = skew − σ(p²+p+1).

| family | k | max abs(err)/p | max abs(err)/p^{1.5} | max abs(err)/(σp^{1.5}) | M/(σp) (p ≤ 251) |
|---|---|---|---|---|---|
| conics | 1 | 1.00 | 0.100 | 0.20 | 1.00–1.01 |
| | 2 | 1.30 | 0.127 | 0.51 | 1.12–2.02 |
| | 4 | 1.01 | 0.070 | 1.12 | 1.85–2.38 |
| | 8 | 0.18 | 0.014 | 3.68 | 6.8–12.7 |
| cubics | 1 | 10.5 | 0.598 | 1.79 | 1.15–1.27 |
| | 2 | 5.35 | 0.306 | 2.75 | 1.61–2.05 |
| | 3 | 3.51 | 0.156 | 4.22 | 2.58–2.71 |
| | 5 | 0.42 | 0.024 | 5.78 | 6.8–9.7 |
| | 7 | 0.07 | 0.006 | 12.4 | 26–43 |

Readings (data / heuristic):
- Random conic errors are O(p) (max abs(err)/p is flat in p: 1.27, 1.30, 1.26, 1.27, 1.25, 1.24, 1.25, 1.25, 1.27).
  REFUTED beyond random conics (review, p = 101..3001, k = 3, 4, 6, 20 trials per cell): concentric conics
  x²+y² = c_i z² and pencil conics yz = x²+a_i z² give err/p^{1.5} ≈ 0.15–0.40, stable (rms 0.11 at p = 2003 and
  3001), err/p up to 9.1 (p = 503, k = 4) and 12.2 (p = 2003, k = 4). These are the Abbott–Liu / Szőnyi blocking
  constructions; the likely cause is a torus of order p ± 1 acting on the lines.
- Cubic errors scale like p^{3/2}; the normalised error grows roughly linearly in k on k ≤ 7 (heuristic; max over
  5 random seeds, worst-case curves not sampled).
- Theorem A/C constants overestimate the true error by factors of 10³ to 10¹⁵.
- M, the maximum number of skew lines through one point, is much larger than σp for large k (special points),
  so Remark 2.2 cannot give more than a constant factor in general.

### 8.2 Degree uniformity at p = 503 (`out/deg_uniform_503.txt`)

skew/(σN) for k random curves of degree D (3 seeds each):

| D (θ) | k = 1 | k = 2 | k = 3 | k = 5 |
|---|---|---|---|---|
| 4 (0.22) | 0.96–1.02 | 0.91–0.99 | 1.05–1.10 | 0.89–1.07 |
| 10 (0.37) | 0.96–0.99 | 1.02–1.09 | 0.99–1.10 | 0.83–0.95 |
| 22 (0.50) | 0.97–1.00 | 0.97–1.03 | 0.94–1.23 | 0.91–1.01 |
| 40 (0.59) | 0.99–1.03 | 0.87–0.94 | 0.98–1.00 | 0.92–1.20 |

Random curves are Chebotarev-uniform far beyond θ_k. The provable θ is limited by worst-case curves (maximal
point counts) and by the Bonferroni/Lang–Weil bookkeeping, not by the typical behaviour.

### 8.3 How large must E be? (`out/cover_conics.txt`, `out/cover_cubics.txt`, p = 101..251)

The minimum number of points needed to block all lines skew to a union of k curves lies between ⌈skew/M⌉ and a
greedy cover:

| | k = 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| conics: lower/p | 0.99–1.00 | 0.49–0.89 | 0.45–0.66 | 0.34–0.51 | 0.28–0.40 |
| conics: greedy/p | 0.99–1.07 | 1.6–2.1 | 1.2–1.6 | 0.8–1.2 | 0.5–0.8 |
| conics: lemma σ/2 | 0.25 | 0.125 | 0.062 | 0.031 | 0.016 |
| cubics: lower/p | 0.72–0.82 | 0.48–0.58 | 0.28–0.43 | 0.18–0.24 | 0.09–0.14 |
| cubics: greedy/p | 1.8–2.3 | 1.1–1.5 | 0.5–0.9 | 0.3–0.5 | 0.15–0.24 |
| cubics: lemma σ/2 | 0.17 | 0.056 | 0.019 | 0.006 | 0.002 |

The 3^{−k}p/2 exceptional-set threshold is pessimistic by a factor of 4 (k = 1) to 50 (k = 5). The true
threshold decays slowly in k, roughly like p/k^{1.5} on this range. For one conic the minimum observed is ≈ p−1 (data; the
comparison with the literature on sets blocking the external lines of a conic, e.g. Aguglia–Korchmáros, was
cited from memory and is not checked, so it is not used).

### 8.4 Fixed characteristic, q = 9 and 27 (`out/fq_tests.txt`)

- k random nondegenerate conics: one conic gives exactly (q²−q)/2 skew lines. For k = 2..5, skew ≈ 0.7–0.9 of
  2^{−k}N. Theorem C's bound is positive only for k = 1 (LB = 8 at q = 9, 239 at q = 27).
- k random cubics (smooth cubics in char 3 are reflexive, since 3 ≢ 1 mod 3, Pardini): skew ≈ 3^{−k}N with large
  scatter. q is far below any p₁.
- Non-reflexive pairs y = x³ ∪ y = c′x³: Proposition E's prediction is matched exactly (§7.4).

---

## 9. Assessment

- (1) is done: p₁(k, D, C) is explicit (Theorem A; Theorem C for conics). The constants are useless for D ≥ 3
  (≥ 7.8·10¹⁰), and for conics they are useful only for k ≤ 2–3 at p ≤ 503. The k = 1 column adds nothing
  beyond Blokhuis / AGY23 Thm 1.1 (θ = 1/6 at any q).
- (2) is done with θ_k = 3/(13J₀(k)) ≈ 0.066/k (Theorem B); θ = 1/4 for k = 1 (Prop. D) is Blokhuis. A
  k-independent θ needs either a k-uniform square-root error (true for random curves by the data, unproved) or a
  non-Bonferroni argument.
- (3) is done in one direction (Proposition E): escape ⇒ jointly intersective Frobenius coset, and the converse
  holds for transversal lines only. The two mechanisms are coupled geometric monodromy and constant-field twists,
  both impossible for reflexive unions. At primes nothing of bounded degree escapes for p ≫_D 1, but AGY23 blocking
  curves of degree ≥ 4p^{3/4}+1 escape; Frobenius-type curves reduce to degree < p.
- What this means for #1159. The kill class of the Closure Lemma is now
  {≤ k components of degree ≤ p^{θ_k}}, with E up to 3^{−k}p/4 (for k = 1 this is already covered by Blokhuis;
  Prop. D adds no non-blocking set). The class cannot grow past the load-blind ceilings (k ≈ c log p at D = 3, θ = 3/4 at k = 1). Any
  NO proof through curves must exploit the loads of S *on* Γ (thinning). Whether bounded loads force such
  structure is still the S\* missing step (W33), untouched here. The prime witnesses were not re-tested: W33 found
  no k ≤ 2, D ≤ 3 structure.

**ROUTE TO PROOF: no.** The work enlarges and quantifies the algebraic kill class (k ≥ 2) and gives a necessary
condition for escape, but it says nothing about non-algebraic (1..C)-sets.

---

## 10. Labels

| Item | Label |
|---|---|
| Remark 2.1 (thinning irrelevant), Remark 2.2 (M bounds) | solid |
| Lemma A.1, Theorem A, Cor A.2 | solid mod Entin Thm 1.2 + Cafure–Matera (Lemma A.1 with the singular-point lines justified by Plücker); constants reproduced in review; k = 1 dominated by Blokhuis / AGY23 |
| p₁ table | arithmetic from Theorem A (solid as computation) |
| Heuristic A.3 (error O(p) for random conics; ≈ linear-in-k·σp^{3/2} for random cubics) | heuristic + data; "O(p) for all conic unions / b₃ = 0" REFUTED (concentric, pencil families ≈ p^{3/2}) |
| Lemma 4.1, Theorem C, Cor C.1 | solid (in substance known: Szőnyi / AGY Thm 1.1 / repo Lemma W) |
| Proposition D | solid but empty (AGY23 remark + E; subsumed by Blokhuis) |
| Theorem B, θ_k table | solid mod Entin Thm 1.2 + Cafure–Matera; constants reproduced in review |
| §6 remark (i) (1/k intrinsic) | heuristic |
| §6 (iii) ceilings from AGY23 Thm 1.4, AGY Thm 1.4 | solid (cited) |
| §6 (iii) θ ≈ 1/2 ceiling via interpolation | heuristic (irreducibility unproved) |
| Proposition E (necessary condition; exact for transversal lines) and consequences 1, 2, 4, 5(b) | solid mod Entin Thm 4.1 |
| Consequence 5(a) as first stated ("nothing of degree < p escapes") | REFUTED (AGY23 Thm 1.4); corrected to fixed D, p ≫_D 1 |
| Consequence 3 (char-2 example) | solid (elementary); abstract S₃ example solid |
| Consequence 5(c) irreducible perturbation | heuristic |
| §8 tables | data |

Novelty (softened in review): the explicit constants of Theorems A and B for degree ≥ 3 (Entin's monodromy on the
tuple surfaces W_j plus Cafure–Matera) and the transversal-line form of Proposition E were not found in the repo /
literature read. AGY §2 already runs Cafure–Matera explicitly for conic unions; the ceiling map of §6 is AGY23's
introduction plus AGY Thm 1.4, only assembled here for the load-blind closure question. The ingredients are all
known (Entin, AGY, Cafure–Matera, Blokhuis, Szőnyi), and Theorem C and Proposition D are known in substance.

---

## TRIED_LOG entry draft

### W38-chebotarev-closure — Explicit / degree-uniform Closure Lemma and escape criterion (transversal lines)
- **Wave / dir:** wave 38, `2026-12-12_wave38_chebotarev_closure/` (memo.md; scripts/plane.py, skew_stats.py,
  deg_uniform.py, cover.py, consts.py, fq_tests.py, check_conic_char.py, summarize.py; out/*.txt)
- **Direction:** NO (enlarging the class of structured sets that provably fail), with explicit constants
- **Method & exact parameters:**
  - Read Entin arXiv:1805.05454 (TeX), AGY 2510.15332 §1–3, AGY23 2208.13299 §1–3, and the Cafure–Matera
    statement (math/0405302).
  - Theorem A: Entin's qualitative monodromy (Thm 1.2) makes the ordered-tuple incidence surfaces W_j
    geometrically irreducible, then Cafure–Matera explicit Lang–Weil (δ_j ≤ ∏(2d_i)^{j_i}) gives an exact
    inclusion–exclusion count.
  - Theorem B: Bonferroni at odd J₀(k).
  - Theorem C: conics via χ(−Q*(ℓ)) and 1-D Weil sums.
  - Prop D: Blokhuis + Aubry–Perret.
  - Prop E: Entin Thm 4.1 (no reflexivity) on PSec → Sec.
  - Numerics: k ≤ 8 conics and k ≤ 7 cubics at p = 101..503 (5 seeds); degree D ≤ 40 at p = 503; greedy /
    ⌈skew/M⌉ E-covers at p = 101..251; q = 9, 27 (conics, cubics, Boros/BF pairs). About 6 CPU-min.
- **Outcome:**
  - SOLID: thinning is irrelevant to closure (only line components use loads).
  - SOLID mod Entin + Cafure–Matera:
    - explicit p₁ (|E| < σp/2): 62 (1 conic), 3.7·10¹¹ (2 conics), 7.8·10¹⁰ (1 cubic), 4.6·10²⁰ (2 cubics),
      1.2·10⁵⁰ (5 cubics), 5.3·10¹⁵ (1 quartic);
    - degree-uniform θ_k = 3/(13J₀), J₀ = 3, 7, 11, 13, 17 → θ = 0.077, 0.033, 0.021, 0.018, 0.014;
      admissible D at p = 10¹⁰⁰ is 1.5·10⁷ (k = 1), 749 (k = 2), 50 (k = 3).
  - SOLID: conics #skew ≥ 2^{−k}p² − (k−1+2^{−k})p^{3/2} − O(k²p). Certified |E| is 14 (k = 2, p = 101) and
    10 (k = 3, p = 503); vacuous for k ≥ 3 at p ≤ 401 and for k ≥ 4 at p ≤ 1009.
  - SOLID but empty (one curve, uses p prime): not blocking if (D−1)(D−2)√p + |E| < (p+1)/2 (θ = 1/4); every
    set covered has |S| < 3(p+1)/2, so Blokhuis kills it; the whole k = 1 content is dominated (AGY23 Thm 1.1:
    θ = 1/6 at any q).
  - SOLID mod Entin Thm 4.1: escape ⇒ jointly intersective Frobenius coset (necessary condition; exact only for
    transversal lines, the ≍ q non-transversal lines need ≳ q/deg(Γ*) further points). Reflexive unions and single
    untwisted components never escape. The mechanisms are coupled geometric monodromy (char-2 conics,
    c₁+c₂+c₃ = 0) and constant-field twist (y = cx^Q, y = c′x^Q, c′/c ∉ (F_q^*)^{Q−1}). The coset prediction is
    matched exactly at q = 9, 27 (patterns 1/3, 1/3, 1/6, 1/6; 0 skew lines iff the ratio is a non-square).
  - At primes: for each fixed D nothing of degree ≤ D escapes at p ≫_D 1 (explicitly D ≤ p^{θ_k}); escape does
    occur below degree p (AGY23 Thm 1.4: degree ≥ 4p^{3/4}+1; also degree (p−1)/r+1); Frobenius-type graphs reduce
    to degree < p; every set is a curve's point set in degree ≤ 2(p−1).
  - Ceilings for load-blind closure: k = 1 fails at D ≥ 4p^{3/4}+1 (AGY23); D = 3 fails at k ≍ log p (AGY);
    heuristic k = 1 ceiling θ ≈ 1/2 (this ceiling map is AGY23's introduction).
  - DATA: random conic-union errors ≤ 1.3p, but concentric and pencil conic unions give ≈ 0.1–0.4·p^{3/2}
    (review, p ≤ 3001). Random cubic errors grow roughly linearly in k times σp^{3/2} (heuristic). Random curves stay within 0.83–1.23 of σN up to D = p^{0.59} at p = 503. The extra set
    needed to block the skew lines is 0.72p (1 cubic) to 0.09p (5 cubics), against the lemma's σp/2 = 0.17p to
    0.002p.
  - ROUTE TO PROOF: no.
- **Why it stopped:** finished. The kill class is algebraic and load-blind, with ceilings set by AGY's
  constructions. The constants are vacuous for D ≥ 3, and the S\* step (bounded loads ⇒ algebraic covering) is
  untouched.
- **Untried variants:**
  - (Dropped after review: a 2-D Deligne bound giving O(k²p) for all conic unions is false for concentric and
    pencil families.) Load-aware closure on those symmetric conic families at primes (judge's next-wave item).
  - H³_c(W_j) as a ∏S_{d_i}-representation, for a k-uniform relative error ≈ ck/√p (data say c ≈ 1.8).
  - Per-centre uniform position for projections (explicit count of bad centres), which would give θ ≈ 1/(2J₀).
  - An irreducible interpolant through a small-load blocking set (e.g. the p = 461 cap-8 set): it would make the
    θ ≈ 1/2 ceiling for k = 1 rigorous.
  - Classify jointly intersective subgroups G⁰ ⊆ S_{d₁}×S_{d₂} with transitive projections for small d (which
    coupled pairs could exist in char p ≤ d).
  - E-threshold via the exact covering number of skew lines (data: ≈ p/k^{1.5}, not 3^{−k}p).
