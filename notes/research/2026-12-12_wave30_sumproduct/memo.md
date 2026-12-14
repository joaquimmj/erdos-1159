# Wave 30: the sum-product / growth lens on (1..C)-sets in PG(2,p) (W30-sumproduct)

Date: 2026-12-12. Direction: NO (lower bound), attempted. Status: no route to a proof. The memo has one solid
prime/characteristic-sensitive theorem (Theorem F), one solid meta-barrier (Theorem T), an exact identity
(Lemma 2), and numerics on q = 9, 27 and on verified witnesses at p = 7..59.

Status: research memo, reviewed (review.md); Theorem F and Theorem T confirmed modulo citations, no route to
a proof (the witnesses sit at or slightly below the random energy level). Required review edits 1–9 applied.

Labels: **solid** (proved here, or proved from cited theorems whose statements are quoted), **heuristic**,
**refuted**, **data**.

## 0. Summary

* **Question.** Bourgain–Katz–Tao, Bourgain–Glibichuk–Konyagin, Rudnev, Stevens–de Zeeuw and Helfgott-type
  results are the standard tools that see that p is prime. Can one of them be applied to a (1..C)-set S of
  PG(2,p) at the centre of the size window (|S| ≈ 2p..Cp)?
* **Answer.** Not in any form found here. The tools act in one direction only: they show that a structured
  set expands. The only theorem that bounded loads plus primality give in this lens is the following.
  **Theorem F (solid).** Fix C and K. In characteristic ℓ > C·f(K), a set A ⊂ AG(2,q) with at most C points
  on any line and |A+A| ≤ K|A| has |A| ≤ Φ(C,K), a bound independent of q. In energy form: every affine
  part A = S∖ℓ of a (1..C)-set in PG(2,p) has E₊(A) ≤ |A|³/κ_C(p), with κ_C(p) → ∞.
  This fails in characteristic 3. In PG(2,27) the 54-point two-graph (1..4)-set has E₊/|A|³ = 0.29 on its
  special line, and the family keeps a ratio ≥ 1/4 for every 3^r with r odd (solid; the two-graph set is a
  (1..4)-set only for r odd, and it fails at r = 4).
* **What Theorem F says.** A (1..C)-set in large characteristic must be additively unstructured in every
  affine chart. That is the opposite of a contradiction. The verified witnesses at p = 7..59 sit at or
  slightly below the random level: the ratio of max-energy to that of a random set of the same size is
  0.86–0.97 for p ≤ 19 with 20 random samples (review.md), and the witness e_max is below all 20 random
  samples for p = 7..19 (data). The single-sample ratios in §3 (0.78–1.07) are noisier.
* **Theorem T (meta-barrier, solid modulo Tao's ring theorem).** The sum-product theorem is equally true in
  F_{3^r} with r prime, for |A| ∈ [q^ε, q^{1−ε}]. So a proof of the shape "(1..C)-set ⇒ an intermediate-size
  set with small sum- and product-set, contradicting sum-product" must contain a structure step that is
  false in PG(2,3^r). All the prime-sensitivity has to sit in that structure step, not in the sum-product
  theorem. The structure step ("bounded loads force small doubling or large energy") is not provable by
  the energy/Parseval route (§6). It is also contrary to the data.
* **Refinement of the brief's constraint.** (Data, solid.) The obstruction family c(PG(2,3^r)) = 4 has
  characteristic 3 ≤ C, and the data on PG(2,16) (cap 4), PG(2,32), PG(2,64) and PG(2,25) (cap 5; witnesses
  in `2026-12-12_wave25_nondesarguesian/witnesses`) all have characteristic ≤ C. Theorem F uses only
  "char > C·f(K)", not "q prime". (Heuristic.) So a NO argument has to fail in small characteristic, and it
  may not need the absence of subfields: large characteristic might be enough. This is not proved; no
  large-characteristic non-prime plane has been tested.
* **Refuted along the way.** "Every 4-point line section of a Frobenius-built (1..4)-set is an
  F₃-subline." This holds for the Baer subplane and the Hermitian unital in PG(2,9): all cross-ratios are
  −1. It is false for the two-graph set in PG(2,27): 208 collinear 4-tuples and 24 distinct cross-ratios,
  none equal to −1. The characteristic-3 structure of that set is additive (the graph of x ↦ x³ is an
  F₃-subspace), not a set of sublines.

ROUTE TO PROOF: no. Every sum-product, energy and growth statement available constrains structured sets.
Bounded loads in characteristic > C force S to be unstructured (Theorem F). The missing inverse step,
"bounded loads ⇒ structure at an intermediate scale", would carry the whole problem, and no mechanism for
it was found.

## 1. Setting

S ⊂ PG(2,q) is a **(1..C)-set** if 1 ≤ x_L := |S∩L| ≤ C for every line L. Then q+1 ≤ s := |S| with s(q+1) ≤ C(q²+q+1), and
Σ_L x_L = s(q+1), Σ_L x_L(x_L−1) = s(s−1). For a line ℓ, A_ℓ := S∖ℓ ⊂ AG(2,q) = PG(2,q)∖ℓ, with the affine
structure that ℓ defines. E₊(A) = #{(a,b,c,d) ∈ A⁴ : a+b = c+d}, and e(ℓ) := E₊(A_ℓ)/|A_ℓ|³ ∈ (0,1].

## 2. Reformulations (solid)

**Lemma 1 (chart / pencil form).** Choose ℓ and a point V ∈ ℓ∖S as the vertical direction. Then S
corresponds to A ⊂ F_q² (plus ≤ C points on ℓ) such that:
* for every direction m ∈ ℓ∖S, the parallel class of m meets A with fibre counts r_m(b) ∈ [1, C] for all b;
* for m ∈ ℓ∩S, the counts are r_m(b) ∈ [0, C−1].

With three non-collinear points P, Q, R ∉ S as the triangle of reference, S∖(triangle sides) is a set
A ⊂ (F_q^*)² on which the maps x, y and y/x are ≤ C-to-1 and onto (up to O(C) exceptions). Adding a fourth
point (1:1:0) ∉ S makes y − x ≤ C-to-1 and onto as well. This is a "simultaneously additive and
multiplicative" covering structure, and it is the natural home for sum-product.
*Proof.* Direct from the definitions. ∎

**Lemma 2 (projection identity, solid; checked numerically).** For A ⊂ AG(2,q) with |A| = N,

  E₊(A) = (1/q) Σ_{m ∈ ℓ} E(r_m) − N⁴/q,  where E(r) = Σ_{b₁+b₂=b₃+b₄} r(b₁)r(b₂)r(b₃)r(b₄).

Write g_m = r_m − 1 (the "excess", values in [0, C−1] for m ∉ S, total mass N − q). Then
E(r_m) = N⁴/q + (1/q) Σ_{t≠0} |ĝ_m(t)|⁴. So the 2-D energy of A is exactly the average over directions of
the non-trivial 1-D Fourier 4th moment of the excess multisets.
*Proof.* E₊(A) = q^{-2} Σ_ξ |Â(ξ)|⁴. Group the ξ ≠ 0 by the q+1 lines through 0 in the dual. On each such
line, Â is the 1-D transform of r_m, and Σ_t |r̂_m(t)|⁴ = q·E(r_m). The term ξ = 0 is counted q+1 times;
subtract q of them. ∎

*Check:* `scripts/identity_check.py` gives exact agreement for q = 27 (two-graph set, 2 lines) and q = 13
(cap-5 witness, 2 lines). Output is in `out/identity_check.txt`.

## 3. Where the characteristic-3 constructions carry their structure (data, solid for the sets checked)

`scripts/constructions.py` builds three sets.
* The Baer subplane PG(2,3) ⊂ PG(2,9): 13 points, loads 1..4.
* The Hermitian unital x⁴+y⁴+z⁴ = 0 in PG(2,9): 28 points, loads 1..4.
* The two-graph set {(x,x³)} ∪ {(x,−x³)} ∪ {(0:1:0)} in PG(2,27): 54 points, loads 1..4. This reproduces
  the 54-point set of W25-nondesarguesian. The only missed line of H ∪ H′ is z = 0, and the added ideal
  point is one of the two cap-4 completions ((0:1:0) or (1:0:0); review.md).

All three use the Frobenius map x ↦ x³ (or x^{√q}). Its graph {(x, σ(x))} is a subring of F_q×F_q. The only
such graph in F_p×F_p is the diagonal, which is a line. This is the precise form of "F_p has no proper
subfield" that is relevant here.

| set | q | s | e_max (best line ℓ) | e_max for a random set of size s | ratio |
|---|---|---|---|---|---|
| Baer | 9 | 13 | **1.000** (A = F₃², a subgroup) | 0.314 | 3.19 |
| Hermitian | 9 | 28 | 0.407 | 0.375 | 1.09 |
| two-graph | 27 | 54 | **0.292** (ℓ: z = 0) | 0.111 | 2.62 |
| witness p = 7 (cap 4) | 7 | 16 | 0.378 | 0.407 | 0.93 |
| witness p = 11 (cap 4) | 11 | 21 | 0.225 | 0.288 | 0.78 |
| witness p = 13 (cap 5) | 13 | 29 | 0.222 | 0.228 | 0.97 |
| witness p = 17 (cap 5) | 17 | 44 | 0.187 | 0.191 | 0.98 |
| witness p = 19 (cap 5) | 19 | 50 | 0.169 | 0.180 | 0.94 |
| witness p = 41 (cap 5, G48-invariant) | 41 | 99 | 0.083 | 0.078 | 1.07 |
| witness p = 59 (cap 7) | 59 | 195 | 0.068 | 0.066 | 1.03 |

Source: `out/energy.txt`, all q²+q+1 lines ℓ for each set, with **one random set per row** as baseline.
With 20 random samples (review.md) the ratios are 0.93, 0.86, 0.96, 0.97, 0.96 for p = 7, 11, 13, 17, 19,
and 3.06 / 1.08 for Baer / Hermitian; the 0.78 at p = 11 is sampling noise. For p = 7..19 the witness e_max
is below all 20 random samples, so the witnesses sit at or slightly below the random level.
Witness files: `results/q{7,11}_cap4.txt`, `results/q{13,17,19}_cap5.txt`, and
`2026-12-11_sweep_p41_151/witnesses/p{41_K5,59_K7}.txt`. All loads were re-verified in the script.

Line sections (`out/sections.txt`; fraction of collinear 4-tuples, in one fixed order, with cross-ratio −1;
the reference value for uniform cross-ratios is about 1/(q−2)):
* Baer, Hermitian (q = 9): 1.000. Every 4-section is a Baer subline.
* two-graph (q = 27): 0.000, with 24 distinct values. **Refutes** the "sections are sublines" picture for
  that set.
* prime witnesses: 0.095, 0.109, 0.085, 0.072, 0.014 against 0.111, 0.091, 0.067, 0.059, 0.026 (p = 11..41).
  This is consistent with XR-crossratio (not re-claimed here).

## 4. Theorem F: a characteristic-sensitive Freiman lemma (solid, modulo the cited theorems)

**Theorem F.** For all C, K ≥ 1 there are Φ(C,K) and f(K) with the following property. If F_q has
characteristic ℓ > C·f(K), and A ⊂ F_q² has at most C points on every line and |A+A| ≤ K|A|, then
|A| ≤ Φ(C,K).

*Proof.* Green–Ruzsa (arXiv math/0505198; "Freiman's theorem in an arbitrary abelian group") gives
A ⊂ P+H, where H is a subgroup, P is a progression of dimension d(K), and |P+H| ≤ f₀(K)|A|. By the standard
properness reduction for coset progressions (Tao–Vu, "John-type theorems for generalized arithmetic
progressions and iterated sumsets", arXiv math/0701005, Thm 1.17 / Cor 1.18; stated for symmetric coset
progressions, so first symmetrise the Green–Ruzsa progression, at a loss 2^d), we may take P+H proper and
symmetric, of dimension ≤ d(K), with |P+H| ≤ f(K)|A| := f₀(K)·2^{d(K)}·d(K)^{O(d(K)²)}·|A|.

(i) H = 0. Suppose H ≠ 0. H is an F_ℓ-subspace of F_q². For 0 ≠ v ∈ H, H is partitioned into |H|/ℓ
segments {h + tv : t ∈ F_ℓ}, each contained in a line. Since A is covered by |P| cosets of H, some coset
x+H has |A∩(x+H)| ≥ |A|/|P| ≥ |H|/f(K). On the other hand |A∩(x+H)| ≤ C|H|/ℓ. So ℓ ≤ C f(K), a
contradiction.

(ii) Now P = {x₀ + Σ n_i v_i : −N_i ≤ n_i ≤ N_i} is proper and symmetric; write L_i = 2N_i+1 for the
segment length. For each i, P is a disjoint union of |P|/L_i segments in direction v_i, each on one line.
So |A| ≤ C|P|/L_i, hence L_i ≤ C|P|/|A| ≤ C f(K). Therefore |A| ≤ |P| ≤ (C f(K))^{d(K)} =: Φ(C,K). ∎

**Corollary F′ (energy form; solid modulo Balog–Szemerédi–Gowers).** If A ⊂ F_q² has ≤ C points per line,
char F_q > C·f(K^{O(1)}), and E₊(A) ≥ |A|³/K, then |A| ≤ K^{O(1)}·Φ(C, K^{O(1)}).
Hence for a (1..C)-set S in PG(2,p) and every line ℓ: e(ℓ) ≤ 1/κ_C(p), where κ_C(p) → ∞ as p → ∞.
The rate is only quasi-polylogarithmic in p with the best Freiman bounds (heuristic estimate of the rate;
not worked out).

**Failure in characteristic 3 (solid; `scripts/lemmaF_q27.py`).** H = {(x,x³)} ⊂ F₂₇² satisfies H+H = H,
|H| = 27, and has at most 3 points on any line. The two-graph sets A = H ∪ H′ (H′ = {(x,−x³)}) satisfy
E₊(A) ≥ 2q³ and |A| ≤ 2q, so e ≥ 1/4 for every q = 3^r with r odd (the two-graph set is a (1..4)-set
only for r odd; it fails at r = 4, where q = 81 gives max load 6). Measured: 0.292 at q = 27.

**Reading.** Theorem F is the one place where the lens gives a genuine, characteristic-sensitive statement
about (1..C)-sets. Its content is negative for a NO proof: it forbids exactly the additive structure that
the char-3 examples use. It says nothing against additively quasi-random S, and the prime witnesses are
quasi-random, at or slightly below the random level (ratios 0.86–0.97 for p ≤ 19 with 20 samples, §3).

Novelty: not found in the repo or in the literature read. It is a short combination of Green–Ruzsa with the
line condition, and is probably folklore-level.

## 5. Theorem T: transfer barrier for sum-product arguments (solid modulo Tao 2009)

Tao, "The sum-product phenomenon in arbitrary rings" (arXiv 0806.2497, Contrib. Discrete Math. 2009):
a finite A in a ring with few zero-divisors that has |A+A|, |A·A| ≤ K|A| is K^{O(1)}-controlled by a
finite subring, with polynomial losses.

In F_q with q = 3^r and r prime, the subrings are F₃ and F_q.

**Theorem T.** Let 𝓜 be an argument with the following shape.
* (a) From any (1..4)-set S in PG(2,q), it produces a set X ⊂ F_q with q^ε ≤ |X| ≤ q^{1−ε} and
  |X+X| + |X·X| ≤ |X|^{1+δ}.
* (b) It then invokes the sum-product theorem.

If step (a) is valid for q = 3^r, r prime and large, then 𝓜 proves c(PG(2,3^r)) > 4, which is false. Hence
step (a) itself must fail in characteristic 3. All of the prime- or characteristic-sensitivity must sit in
step (a); the sum-product theorem contributes none of it.

*Proof.* For small enough δ = δ(ε), Tao's theorem would put X within |X|^{O(δ)} of a dilate ξ·F′ of a
subfield F′ ∈ {F₃, F_q}.
Both are impossible for q^ε ≤ |X| ≤ q^{1−ε}. So (a)+(b) gives a contradiction whenever (a) holds. ∎

The same holds for the dense-regime results, and these are moreover field-uniform: Vinh-type spectral
incidence bounds and the Hart–Iosevich-type result (A·A + A·A ⊇ F_q^* for |A| > q^{3/4}; attribution not
checked against the primary source) hold verbatim in every F_q.
This is consistent with the existing spectral barrier in BARRIERS_INDEX (AAᵀ = qI+J).

**Scale gap (solid items; the conclusion is heuristic).** In a (1..C)-set, the canonical objects suggested
by the lens are all bounded or dense:
* line sections have ≤ C points;
* a pencil at P ∉ S partitions S into q+1 parts of size [1,C];
* through P ∈ S there are ≥ (s−1)/(C−1) secants;
* the number of secant lines is ≥ s(s−1)/(C(C−1)) ≥ q²/C²;
* the direction set of A_ℓ is all of ℓ, because |A_ℓ| = s − x_ℓ > q (by Bruen, s ≥ q+√q+1, together with
  C ≤ √q; or by Blokhuis for prime p).

None of them lives at an intermediate scale q^ε..q^{1−ε}. Heuristic consequence: an intermediate-scale X in
step (a) has to be manufactured non-canonically (a sub-sample or a level set). Such constructions keep the
upper bound C but lose the covering condition, which is the only global input. With the upper bound alone,
random sets satisfy everything (a random k-set has ≤ C points on every line for k ≤ p^{1−2/(C+1)−ε}; it
has no 3 collinear points only for k ≪ p^{1/3}, since the expected number of collinear triples is ≈ k³/(6p)).

## 6. The missing inverse step and why the energy route cannot supply it

To contradict Corollary F′, bounded loads would have to force e(ℓ) ≥ 1/K for some ℓ and some bounded K.
Lemma 2 turns this into a statement about the excess multisets g_m: the bounded-load condition must force
large non-trivial Fourier 4th moments on average.

The only general lower bounds available come from the moment identities:
* Parseval: Σ_{m, t≠0} |ĝ_m(t)|² = q²N − N² ≈ Kq³ when N = Kq. This is fixed by Σ x_L².
* Parseval plus Cauchy–Schwarz then gives E₊(A) ≥ N⁴/q² + N²(1 − N/q²)²/(1 − q^{−2}) ≈ N² + N⁴/q²
  = (1+K²)N² when N = Kq. The trivial bound is E₊ ≥ 2N² − N.

The window [max(2N²−N, N²+N⁴/q²), N³/κ_C(p)] is wide, and the random level ≈ 2N² + N⁴/q² sits inside it,
within a constant factor of the lower end.
* **solid:** the identities fix only Σ_{m,t≠0}|ĝ_m(t)|²; Cauchy–Schwarz then gives only the bound above.
* **heuristic:** no energy lower bound beyond this follows from the two moment identities (no construction
  meeting the identities at the lower bound is given).
* **data:** the witnesses are at or slightly below the random level.
* **heuristic:** no mechanism found that turns the upper bound C into a higher-moment lower bound. This is
  the same wall as the "moments give c ≥ 4 and nothing more" row of BARRIERS_INDEX.

**Multiplicative / torus side (heuristic + pointer).** In the triangle chart of Lemma 1, the relevant
group is (F_p^*)² ≅ Z_{p−1}², which has many subgroups (μ_d × μ_e, graphs of x ↦ x^k). So Freiman alone does
not exclude multiplicatively structured (1..C)-sets. Exact invariance under such subgroups is the K_r
family, which is already settled by W25-Kr-theoremK / AGY (cap → ∞). The sum-product theorem says a set
cannot be structured in both ways at once. Each side is already excluded or limited separately (additive by
Theorem F, exact multiplicative by K_r), so sum-product adds nothing beyond them.

**Helfgott-type growth (heuristic).** Growth in SL₂(F_p)/SL₃(F_p) concerns sets of group elements. The
natural ones are stabilisers of S, which are small and data-dependent (W25-structure-stabilisers), and
perspectivity groups between sections, which have bounded sections. Neither is a large generating set
whose growth could be controlled. No usable input was found.

## 7. Status of the lens's suggested objects

| object | scale | status |
|---|---|---|
| slopes/intercepts of 2-secants | ≥ q²/C² lines (dense) | dense regime is field-uniform (Theorem T, spectral barrier) |
| S∩L, pencil parts | ≤ C (bounded) | bounded-scale prime fact = Cauchy–Davenport-type; nothing to amplify |
| cross-ratio sets of sections | bounded per line; aggregate uniform (XR) | char-3 examples are not uniformly subline-like (§3, refuted) |
| direction set of A_ℓ | all of ℓ (|A_ℓ| > q) | trivial |
| additive energy of A_ℓ | between max(2N²−N, N²+N⁴/q²) and N³/κ_C(p) | Theorem F (upper bound, solid); no lower bound (§6) |
| (F_p^*)²-structure (triangle chart) | any | exact invariance: K_r barrier; approximate: no tool |

## 8. What would change the verdict

A theorem of the form "if 1 ≤ r_m ≤ C for all m ∉ S, then Σ_m Σ_{t≠0}|ĝ_m(t)|⁴ ≥ q⁴·ω(1)" (super-random
excess energy), valid in characteristic > C. Combined with Corollary F′ (an upper bound o(N³)), this alone
would not contradict anything. It would need to reach Θ(N³) energy to contradict Theorem F. That amounts
to saying the excess multisets are interval-like or Bohr-like in a positive proportion of directions. The
data contradicts this at the sizes where (1..C)-sets exist. Labelled heuristic: these are small p and C
grows with them.

## 9. Reproduction and compute

All scripts are in `scripts/`, pure Python + numpy, run with `nice -n 19` on one core. Total compute about
5 minutes (well under the 60-minute budget).
* `gf.py`: GF(3²), GF(3³), GF(p) and PG(2,q) incidence.
* `constructions.py`: the Baer, Hermitian and two-graph sets, with load checks.
* `energy.py`: e(ℓ) for every line; writes `out/energy.txt`.
* `identity_check.py`: Lemma 2; writes `out/identity_check.txt`.
* `sections.py`: cross-ratios of 4-sections; writes `out/sections.txt`.
* `lemmaF_q27.py`: the char-3 counterexample to Theorem F; writes `out/lemmaF_q27.txt`.

Literature read: Tao, arXiv 0806.2497 (abstract and statement); Green–Ruzsa, arXiv math/0505198 (abstract
and statement); Tao–Vu, arXiv math/0701005, Thm 1.17 / Cor 1.18 (properness of symmetric coset
progressions; constants recalled, not checked line by line).

## 10. TRIED_LOG entry draft

```
### W30-sumproduct — Sum-product / Freiman / growth lens on (1..C)-sets
- **Wave / dir:** wave 30, 2026-12-12_wave30_sumproduct
- **Direction:** NO (attempted) + barrier
- **Method & exact parameters:**
  - Chart/pencil reformulation (Lemma 1); exact identity E₊(S∖ℓ) = (1/q)Σ_m E(r_m) − N⁴/q (Lemma 2), checked at q = 13, 27.
  - Theorem F: Green–Ruzsa + proper symmetric coset progressions (Tao–Vu math/0701005 Thm 1.17/Cor 1.18) + "≤ C per line" ⇒ in char ℓ > C f(K), |A+A| ≤ K|A| forces |A| ≤ Φ(C,K); energy form via BSG: e(ℓ) = E₊(S∖ℓ)/|A|³ → 0 for (1..C)-sets in PG(2,p).
  - Theorem T: Tao's arbitrary-ring sum-product holds in F_{3^r} (r prime) on [q^ε, q^{1−ε}], so any "structure + sum-product" proof needs a structure step false in char 3.
  - Numerics: e(ℓ) over all lines for Baer/Hermitian (q = 9), two-graph 54-set (q = 27), witnesses p = 7, 11, 13, 17, 19, 41, 59 vs one random set each; cross-ratios of 4-sections for the same sets.
- **Outcome:** Theorem F SOLID (modulo cited Freiman/properness/BSG; Tao–Vu math/0701005 Thm 1.17/Cor 1.18 constants to check). Fails in char 3: H = graph of x³ in F₂₇² is a subgroup with ≤ 3 per line; two-graph sets have e ≥ 1/4 for all 3^r with r odd (they are (1..4)-sets only for r odd; measured 0.292 at q = 27). Witnesses at or slightly below random level (max-e ratio 0.86–0.97 for p ≤ 19 with 20 random samples; below all 20 samples for p = 7..19). Theorem T SOLID modulo Tao 2009. "Char-3 sections are F₃-sublines" REFUTED for the two-graph set (0/208 harmonic; true for Baer/Hermitian at q = 9). The lens constrains only structured sets; the inverse step "bounded loads ⇒ large energy or small doubling" is unsupported (Parseval/Cauchy–Schwarz give only max(2N²−N, N²+N⁴/q²)) and contrary to the data.
- **Why it stopped:** barrier: sum-product/Freiman results are expansion statements and push in the same direction as the hypothetical quasi-random (1..C)-set; the needed inverse step is the whole problem.
- **Untried variants:** multiplicative-energy profile of witnesses in triangle charts (torus), the analogue of the e(ℓ) table; a power-saving (incidence-based, Rudnev point–plane) version of Theorem F; checking whether c(PG(2,p^k)) for p > C behaves like the prime case (Theorem F uses only large characteristic); higher-moment (6th, 8th) Fourier statistics of the excess multisets g_m on the witnesses.
```
