# Wave 59, track S2-bridge: the increment bridge "bounded loads ⇒ structure in K"

Status: research memo, reviewed (review.md; required edits in the errata section below); RB(C) ⇔ X_C is a conditional reformulation (same vacuity), Prop P repeats W2-amplif, Theorem A is an elementary barrier; the claim "the bridge need not use primality" is refuted (RB is false at q = 3^r). Not a route to proof. Cites AGY (arXiv:2510.15332, DCC 94 (2026) 217).

## Errata after review.md (authoritative where they differ from the text below)

1. **Primality (§5.1, §8 "Plug into the chain" (4) and "Step that fails at q = 27", row Q, summary (iv), TRIED_LOG
   draft).** Withdrawn: "the bridge need not use primality / the q = 27 escape sits in Strategy 1 / for the 99% chain
   the same step". Corrected: for the 100% bridge with the full class K, the q = 3^r failure is the bounded-t branch of
   Strategy 1 (AGY reflexivity, t = 3 = p). RB as used in Prop R (class K^{(1)}) is **false** at q = 3^r: the two-graph
   (1..4)-sets are ≈ 2q from every K^{(1)}-invariant set (computed d_1 ≈ 1.992q at q = 243). So any proof of RB must be
   prime-sensitive. "S1's t < p, t ≥ j0(4) fail" is not the failing step (H_{1,3} is outside S1's range by hypothesis).
2. **Prop R label.** Solid (reduction), conditional on W59-S1-robust S1(i) ⇐ W59-S1-torus Theorem B ⇐ W28 K*3 (K*3
   later completed in the torus deepen.md). RB ⇔ X_C is the same vacuity as W59-S1-robust (review item 7), W33 S* and
   W38 X_K. "Robust enough for regularity-type losses" is heuristic.
3. **Prop P** is a repeat in substance of W2-amplif (rearrangement of c ≤ K(⌊ln N/ln(N/e_K)⌋ + 1)); it is removed from
   the "not found in the repo" list.
4. **H2.** Read: degenerate mass ≤ 3C/(p−1) times the total mass of f, i.e. a fraction ≤ 3C/((p−1)(1 − E_H)) of the
   H-variance. The torus version of Cor B is a sketch. (deepen2.md F1 later shows that the transfer identity holds for
   any collineation group acting on all lines, so the torus degenerate correction is unnecessary.)
5. **Lemma W.** The sentence "density increment on a coset of ker(j)" is withdrawn: Parseval's large coefficient can
   have trivial kernel. The automatic correlation with H ∈ K is E_H ≥ 1/|H| (identity term).
6. **Theorem A.** In the proof of (c) read (10e ln²q/√q)^{√q}. Cor A1: p₀ ≥ e^{C/12}/2, or quantify over primes in
   [p₀, 2p₀]. The argument is elementary (first moment plus union bound).
7. **§7 N2.** d1_lower is certified only for subgroups of the scanned groups (Singer, coordinate torus, perspectivity
   groups), not for the random PGL samples.
8. **Small.** AGY Thm 1.3 is stated for d ≥ 3. §5 S: "split or mixed torus".

Date: 13 December 2026. TRIED_LOG id: **W59-S2-bridge**. Scripts in `scripts/` (run from that directory), raw
outputs in `out/`. Compute: about 6 CPU-minutes, one core, nice 19.
Labels: **solid** = complete proof here (steps proved or quoted with reference); **solid (reduction)** = a proved
implication that does not by itself make progress; **computed** = exact computation, no certificate; **data**;
**heuristic**; **refuted**.

Read first: Asgarli–Ghioca–Yip, arXiv:2510.15332 v2 (Des. Codes Cryptogr. 94 (2026) 217; "AGY"), Thms 1.2, 1.3,
1.4, 3.1 and Remark 3.3 (v2 text re-read for this note on 2026-12-13, see `novelty_log.md`); the wave-59 Strategy-1
notes W59-S1-torus, W59-S1-singer, W59-S1-robust (`notes/research/2026-12-13_wave59_s1_*`); in the repo W2-amplif,
W12-flat, W12-radon, W28-p5-torusK, W30-sumproduct / W30-incidence / W30-dichotomy, W31-ultra-approx, W33-synthesis,
W35-pfr-km, W35-linearforms, W38-thinning-extremal.

Notation. q a prime power, p a prime, N = q² + q + 1. For S ⊂ PG(2,q): L(ℓ) = |S ∩ ℓ| (the *load colouring* of
the lines); for a group H of collineations, E_H(S) = mean_{h∈H} |S ∩ hS| / |S| (energy) and
d_1(S,H) = min{|S Δ S'| : S' H-invariant} (Hamming distance to the H-invariant sets). The class **K** (as fixed by the
wave-59 plan and by `novelty_log.md`): subgroups of a split torus, of a Singer group (or of the other maximal tori)
whose order **and** index both tend to ∞ with q. e_C(q) = least number of skew lines of a set with all loads ≤ C
(W1-A13, W2). X_C: e_C(p) ≥ σ N for some σ = σ(C) > 0 and all large primes p (W38-thinning "X_K").

## 0. Results

| # | statement | label | relation to AGY and to the repo |
|---|---|---|---|
| H1 | Singer model: loads = correlation of 1_S with a perfect difference set D; FFT(L) = FFT(S)·conj(FFT(D)), \|FFT(D)\|² = p off 0; **transfer identity** Σ_ℓ (L − P_H L)² = p·\|S\|(1 − E_H(S)) for every subgroup H of the Singer group | solid (elementary) | flatness known (W12-flat T1, Hughes–Piper); the identity as a bridge tool not found in the repo / literature read |
| H2 | torus model: on generic lines L = f ⋆ K with Jacobi multipliers J(χ,ψ) (\|J\|² = p, or 1 on the 3n−3 degenerate characters); two-sided transfer, degenerate mass ≤ 3C/(p−1) of the total for loads ≤ C | solid (standard Jacobi sums) | Jacobi sums of H_{s,t} appear in W28 (cyclotomic numbers); the transfer form is not found in the repo |
| B | **the bridge restated**: d_1(S,H) ≍ p · (fraction of pairs (ℓ, h) with L(ℓ) ≠ L(hℓ)), constants 1/2 and 2(C−1)² | solid | — |
| W | weak bridges are vacuous at both ends: correlation at level \|S\|^{−1/2} is automatic (Parseval); fixed level η is useless (W59-S1-robust R3) | solid | completes W59-S1-robust R1–R3 |
| A | **Theorem A.** For q ≥ q₀ there is a (1..⌈12 ln q⌉)-set S ⊂ PG(2,q) with d_1(S,H) ≥ (3/4 − o(1)) q ln q for **every** subgroup H ≠ 1 of PGL(3,q). So any bridge "(1..C)-sets at p ≥ p₀(C) are δp-close to some H-invariant set" needs p₀(C) ≥ e^{C/12} | **solid** (new) | AGY say nothing on symmetry; the random existence part is Erdős–Silverman–Stein |
| P | log-rate NO ⇒ positive skew fraction: if c(p) ≥ a ln p for large p, then e_K(p) ≥ N·exp(−(2+o(1))K/a) for every K | solid (corollary of W2-amplif) | the log-rate form is not found in the repo |
| R | **99% bridge** RB(C) (loads ≤ C and ≤ εN skew lines ⇒ δp-close to an H-invariant set, H in the Strategy-1 class) + W59-S1-robust Theorem S1(i) ⇒ X_C ⇒ NO_C; and X_C ⇒ RB(C) (vacuity). So RB(C) ⟺ X_C, and the conjectured truth (c ≍ ln p) implies both | solid (reduction) | X_K is the W38-thinning heuristic; the link to Strategy 1 and to P is not found in the repo |
| Q | q = 9, 27: every known (1..4)-set of the extreme sizes is in K_q (Baer 13, 21-point sets, unital 28 = unions of Singer-subgroup cosets; the q = 27 two-graph set has E = 1 for H_{1,3}); the bridge does not have to see primality; at q = 27 the chain fails in Strategy 1 (t = 3 = char, non-reflexive y = cx³) and X_4 is false | computed + solid | consistent with W59-S1-robust §8, W38-fixedchar |
| S | the Singer part of K is empty when p² + p + 1 is prime: 704 of 9590 primes < 10⁵ (p = 5, 17, 41, 59, 71, 89, …); there the bridge must output a torus | computed | — |
| N | numerics: identities H1, H2 to 10⁻¹³; Theorem A at p = 31..151 (max overlap over a full Singer group, the full coordinate torus, all perspectivities of two types and 2·10⁴ random PGL elements); stored prime witnesses p = 7..19 | data | §7 |

**ROUTE TO PROOF: no.** The bridge is not proved, even in a weak form that would be useful. What this note adds:
(i) the bridge is exactly "the load colouring is 99%-periodic" (B); (ii) it cannot hold for C ≳ 12 ln p, so any proof
must be quantitatively non-uniform in C/ln p (A); (iii) its robust form RB is equivalent to the positive-skew-fraction
statement X_C, which the conjectured truth c(p) ≍ ln p implies (P, R), so RB is a correct target, robust enough for
regularity-type losses; (iv) [withdrawn, errata 1] the bridge need not use primality: the q = 27 escape sits in Strategy 1 (Q).

## 1. Prior work and the line drawn by AGY

- **AGY (arXiv:2510.15332, DCC 94 (2026) 217).** Thm 1.2: for q odd, fewer than c₀ log q geometrically irreducible
  conics never block. Thm 1.3: ℓ(q) → ∞ for unions of curves of degrees in {2..d}, char p > d. Thm 3.1: if every
  geometrically irreducible component has degree ≥ 2 and is reflexive, C(F_q) is not blocking for q large in terms of
  the total degree (proof: Entin's Chebotarev theorem, a positive fraction of skew lines). Remark 3.3: p ∤ d − 1
  suffices for nonsingular curves. Thm 1.4: about c_d log q curves of degree d do block. A text search of the v2 HTML
  finds no "Singer", "torus", "cyclic", "subgroup", "invariant", "Jacobi", "Fourier", "incidence"; "orbit" occurs only
  for Frobenius orbits on L ∩ C.
- **Already treated, not re-proved here.** Everything about unions of boundedly many bounded-degree curves (and their
  o(p)-perturbations, by AGY's positive skew fraction) is AGY's. This note does **not** work on Strategy 1 at all; it
  works on the bridge (Strategy 2), which AGY do not address: AGY start from a set that *is* a union of curves; the
  bridge has to *produce* the structure from bounded loads.
- **How this note goes beyond AGY.** Theorem A, Proposition P and the reduction R concern arbitrary sets with bounded
  loads (no curve hypothesis); the target class K consists of sets invariant under torus or Singer subgroups of
  unbounded order and index, which are not unions of boundedly many bounded-degree curves (W59-S1-singer Theorem B:
  a Singer orbit of order d lies on no curve of degree < √(d/3); W59-S1-torus: e or t unbounded). Where AGY enter, it
  is as one input of Strategy 1 for bounded width t < r(C) (Section 5), with their hypothesis p > d.
- **In the repo.** The flat Singer multiplier and phase blindness (W12-flat T1, T2), the projection–slice identity
  (W12-radon, W35-pfr-km Prop 1.2), Barrier F-energy (W30), the incidence row (W30-incidence Lemma G), the
  structure-vs-randomness dichotomy (W30-dichotomy), approximate stabilisers (W31-ultra-approx), the inverse step S\*
  (W33-synthesis), and amplification (W2-amplif). W59-S1-robust shows the bridge must deliver Hamming closeness
  d_1 ≤ δ0(C)p (or one-sided almost-containment); correlation does not suffice (its R3).

## 2. Harmonic models in which the bridge is a periodicity statement

**Proposition H1 (Singer model; solid, elementary).** Label the points of PG(2,q) by Z_N through a Singer cycle,
so that the lines are the translates D + a of a perfect difference set D (|D| = q + 1, λ = 1). For S ⊂ Z_N,
L(a) = |S ∩ (D + a)| = Σ_x 1_S(x) 1_D(x − a). With the unnormalised transform f̂(j) = Σ_x f(x) e(−jx/N):
(a) L̂(j) = Ŝ(j)·conj(D̂(j)) and |D̂(j)|² = q for j ≠ 0;
(b) for every subgroup H ≤ Z_N, with P_H the H-average,
  Σ_lines (L − P_H L)² = q·‖1_S − P_H 1_S‖² = q·|S|·(1 − E_H(S)).
*Proof.* (a) is the convolution theorem and the difference-set identity D ∗ D^{(−1)} = q·δ₀ + 1. (b) P_H is the
Fourier projection onto H^⊥ = {j : j·H ≡ 0}; 0 ∈ H^⊥, so by (a) and Parseval
Σ(L − P_H L)² = (1/N)Σ_{j∉H^⊥}|Ŝ(j)|²|D̂(j)|² = q(1/N)Σ_{j∉H^⊥}|Ŝ(j)|² = q‖1_S − P_H1_S‖²; and
‖1_S − P_H 1_S‖² = |S| − Σ_x (P_H1_S)(x)·1_S(x) = |S|(1 − E_H(S)) (W59-S1-robust L1(a)). ∎
For q = p prime, D̂(χ) = G(χ)/p with G a Gauss sum of F_{p³} (D = {Tr = 0}); this is the phase information of W1-A16,
W12-flat T2 and W28 (Conjecture J). Checked numerically (`scripts/identities.py`, `out/identities.txt`): p = 5, 7, 11,
13, 23, all proper subgroups, errors ≤ 5·10⁻¹³.

**Proposition H2 (torus model; solid, standard).** Let T = (F_p^*)² ≅ C_n² (n = p − 1) act on the torus points
(x:y:1), f = 1_{S∩T}, f̂(χ,ψ) = n^{−2}Σ f(x,y) conj(χ(x)ψ(y)), and for a generic line ℓ_{a,b}: ax + by = 1
(a, b ≠ 0) let L_T(a,b) = |S ∩ T ∩ ℓ_{a,b}|. With J(χ,ψ) = Σ_{x+y=1, xy≠0} χ(x)ψ(y):
(a) L_T(a,b) = Σ_{χ,ψ} f̂(χ,ψ)·J(χ,ψ)·conj(χ(a)ψ(b)), i.e. L_T is a multiplicative convolution of f with the
  line K = {x + y = 1}, with multiplier J;
(b) |J|² = p unless (χ,ψ) is degenerate (χ = 1, ψ = 1 or χψ = 1, not both trivial), where |J| = 1; J(1,1) = p − 2;
(c) for every subgroup H ≤ T: mean_{a,b} |L_T − P_H L_T|² = p·M_nd + M_deg, where M_nd, M_deg are the masses of
  f − P_H f on the non-degenerate and degenerate characters; hence M_tot ≤ mean|L_T − P_H L_T|² ≤ p·M_tot, where
  M_tot = M_nd + M_deg = mean_T |f − P_H f|² = |S∩T|(1 − E_H(S∩T))/n²;
(d) if every line through a vertex of the coordinate triangle has load ≤ C, then M_deg ≤ 3C|S∩T|/n³, so
  mean|L_T − P_H L_T|² ≥ p·(M_tot − 3C|S∩T|/n³): the transfer is exact up to a factor 1 − O(C/(p(1 − E_H))).
*Proof.* (a) substitute u = ax, v = by in Σ_{ax+by=1} χ(x)ψ(y). (b) is the classical evaluation of Jacobi sums.
(c) Parseval on C_n²; H-averaging is the projection onto H^⊥ and (1,1) ∈ H^⊥. (d) The degenerate family χ = 1 has
f̂(1,ψ) = n^{−2}Σ_y r(y)ψ̄(y) with r(y) = |S ∩ T ∩ {y = const}| ≤ C (a line through (1:0:0)); so
Σ_ψ|f̂(1,ψ)|² = n^{−3}Σ_y r(y)² ≤ C|S∩T|/n³; the families ψ = 1 and χψ = 1 are the pencils of (0:1:0), (0:0:1). ∎
Checked at p = 7, 11, 13 for six subgroups H_{s,t}^{(e)} (errors ≤ 2·10⁻¹⁴). The three degenerate families are the
characters invariant under the homology groups with the triangle's vertices as centres; Lemma P (W15) already limits
those.

**Corollary B (the bridge as a periodicity statement; solid).** In the Singer model, let F_H(S) be the fraction of
pairs (ℓ, h) ∈ lines × H with L(ℓ) ≠ L(hℓ). If all loads lie in [1, C], then
  N·F_H/(2q) ≤ d_1(S,H) ≤ 2(C − 1)²·N·F_H/q.
*Proof.* mean_h Σ_ℓ (L(ℓ) − L(hℓ))² = 2Σ_ℓ(L − P_H L)² = 2q|S|(1 − E_H), and 1[L(ℓ) ≠ L(hℓ)] ≤ (L(ℓ) − L(hℓ))²
≤ (C − 1)²·1[L(ℓ) ≠ L(hℓ)]; combine with |S|(1 − E_H) ≤ d_1 ≤ 4|S|(1 − E_H) (W59-S1-robust L1(b)). ∎
Since N/q ≈ q, **S is δq-close to an H-invariant set iff its load colouring is H-invariant on all but an O(δ)
fraction of the pairs (line, h)** (constants 1/2 and 2(C−1)²). The torus version holds with the same constants up to
the O(C/p) degenerate correction of H2(d) and the O(Cp) lines through the triangle's points. So the bridge says:
*a colouring of the lines with colours 1..C whose pencil sums Σ_{ℓ∋x} L(ℓ) take only the two values |S| and |S| + q
is 99%-periodic under a subgroup of a torus or Singer group of unbounded order and index.* At q = 27 the two-graph set
has F_H = 0 for H = H_{1,3} and F_H = 0.38 for H_{1,2}, H_{1,5}, H_{2,3} (`out/char3_controls.txt`).

## 3. How strong must the bridge's conclusion be?

**Lemma W (weak correlation is automatic; solid).** For every S ⊂ Z_N with 0 < |S| < N there is j ≠ 0 with
|Ŝ(j)| ≥ (|S|(N − |S|)/(N − 1))^{1/2} ≈ |S|^{1/2}; and E_H(S) ≥ 1/|H| for every H.
*Proof.* Parseval: Σ_{j≠0}|Ŝ(j)|² = N|S| − |S|². ∎
A large Fourier coefficient at j is a density increment on a coset of ker(j), a subgroup of index N/gcd(j,N). So
"S correlates with K at level p^{−A}" holds for every set when A ≥ 1/2 (if N has a divisor in the K-range), and by
W59-S1-robust R3 a NO theorem for sets correlating at any fixed level η > 0 already contains the full problem.
**Conclusion:** the only useful output of the bridge is Hamming closeness at linear scale (d_1 ≤ δ0(C)p, W59-S1-robust
S2) or one-sided almost-containment (its S1); by Corollary B this is 99%-invariance of the load colouring.

## 4. Quantitative and robust forms

**Theorem A (random (1..C)-sets are far from every symmetric set; solid).** There is q₀ such that for every prime
power q ≥ q₀ there is S ⊂ PG(2,q) with
(a) 1 ≤ |S ∩ ℓ| ≤ C := ⌈12 ln q⌉ for every line ℓ;
(b) 1.5 q ln q ≤ |S| ≤ 6 q ln q;
(c) |S ∩ gS| ≤ C + 1 + 6√q for every g ∈ PGL(3,q), g ≠ 1;
(d) hence, for every subgroup H ≤ PGL(3,q) with |H| ≥ 2: E_H(S) ≤ 1/2 + O(q^{−1/2}) and
  d_1(S,H) ≥ |S|/2 − C − 1 − 6√q ≥ (3/4 − o(1)) q ln q.

*Proof.* Choose each point independently with probability π = κ/q, κ = 3 ln q.
(a) P(some line empty) ≤ N(1 − π)^{q+1} ≤ N e^{−κ} ≤ 2q^{−1}. A load is Bin(q + 1, π) with mean μ ≤ 3.1 ln q
(q ≥ 30), and P(Bin ≥ m) ≤ (eμ/m)^m; for m ≥ 12 ln q, eμ/m ≤ 0.703 and (0.703)^{12 ln q} = q^{−4.24}, so
P(some line ≥ C + 1) ≤ 2q^{−2.2}.
(b) |S| ~ Bin(N, π) with mean in [κq, κq + 2κ]: Chernoff.
(c) Fix g ≠ 1 and a lift M ∈ GL(3,q). The fixed points of g are the projectivised F_q-eigenspaces of M; these are
independent, none has dimension 3, so Fix(g) ⊆ ℓ₀ ∪ {P₀} for a line ℓ₀ and a point P₀, and |S ∩ Fix(g)| ≤ C + 1 on
the event (a). On the other points g is a permutation with cycles of length ≥ 2; the simple graph formed by the pairs
{x, gx} has maximum degree 2, so its edges split into three matchings M₁, M₂, M₃, and
#{x ∉ Fix(g) : x ∈ S, gx ∈ S} ≤ 2Σ_i Y_i, Y_i = Σ_{{x,y}∈M_i} 1_S(x)1_S(y) ~ Bin(|M_i|, π²) (disjoint pairs, so
independent). With Nπ² ≤ 10 ln²q: P(Y_i ≥ √q) ≤ (5e ln²q/√q)^{√q} ≤ e^{−√q} for q ≥ q₀. A union bound over
|PGL(3,q)| ≤ q⁸ elements and three matchings costs 3q⁸e^{−√q} → 0. So whp |{x ∈ S : gx ∈ S}| ≤ C + 1 + 6√q for all
g ≠ 1, and |S ∩ gS| is the same count for g^{−1}.
(d) E_H(S) = (|H||S|)^{−1}Σ_{h∈H}|S ∩ hS| ≤ 1/|H| + (C + 1 + 6√q)/|S|, and d_1(S,H) ≥ |S|(1 − E_H(S)) (for S'
H-invariant, |S Δ hS| ≤ 2|S Δ S'|; average over h). ∎

**Corollary A1.** Call Bridge(C, δ, p₀) the statement "for every prime p ≥ p₀, every (1..C)-set S ⊂ PG(2,p) has
d_1(S,H) ≤ δp for some H ≤ PGL(3,p), H ≠ 1". If Bridge(C, δ, p₀) holds with δ < (3/4 − o(1)) ln p₀, then
p₀ > e^{C/12}. In particular no bridge holds uniformly for C = C(p) ≥ 12 ln p, whatever the class K and whatever
"structure" means (even non-torus, non-Singer groups). Any increment or regularity proof must therefore lose at least
exponentially in C (tower-type losses, as in Roth–Meshulam iterations, are allowed). The observed random-like
witnesses at C ≈ 1.07 ln p (OVERVIEW; small p) suggest heuristically p₀(C) ≳ e^{C/1.07}.

**Proposition P (log-rate NO implies a positive skew fraction; solid, corollary of W2-amplif).** For every K and q,
c(q) ≤ K·m whenever N·(e_K(q)/N)^m < 1 (W2-amplif: union of m independent uniformly random PGL-images of a set with
loads ≤ K and e_K skew lines; PGL(3,q) is transitive on lines, so E[#skew lines] = N(e_K/N)^m). Consequently, if
c(p) ≥ a ln p for all large p, then for every fixed K
  e_K(p)/N ≥ exp(−ln N /⌊(a ln p − 1)/K⌋) = exp(−(2 + o(1))K/a).
*Proof.* Take m = ⌊(a ln p − 1)/K⌋, so Km < c(p); the first statement forces N(e_K/N)^m ≥ 1. ∎
So the conjectured truth (c ≍ ln p) implies X_K for every K with σ(K) ≥ e^{−2K/a − o(1)}; with the heuristic slope
a ≈ 1.07, σ(5) ≳ 9·10⁻⁵, σ(8) ≳ 3·10⁻⁷. Conversely X_K for all K gives only c(p) → ∞. The local-search floors of
W38-thinning (0.20 at K = 5, 0.016–0.028 at K = 8, p = 307..503) lie far above these values, and the true minimisers
found there are structured (kr:3 at (307, 8), μ4 at (401, 10)) — consistent with the robust bridge below (data).

**Proposition R (the 99% bridge; solid, reduction).** Fix C and let K^{(1)} be the Strategy-1 class of W59-S1-robust
Theorem S1 for K = C + 1 (split-torus subgroups H_{s,t}^{(e)} with t ≥ r(K), t^r e^{r−1} ≤ p^{1/2−ε}; Z := Z_r(K)).
Let RB(C; ε₁, δ₁) be: for p ≥ p₀, every S ⊂ PG(2,p) with all loads ≤ C and at most ε₁N skew lines has
d_1(S, H) ≤ δ₁p for a conjugate of some H ∈ K^{(1)}. Then:
(i) RB(C; ε₁, δ₁) with δ₁ < Z (≤ 1) implies X_C with σ = min(ε₁, Z − δ₁) − o(1), hence NO_C;
(ii) X_C with constant σ implies RB(C; ε₁, δ₁) for every ε₁ < σ and every δ₁ (vacuously);
(iii) by Proposition P, "c(p) ≥ a ln p" implies X_C, hence RB(C).
*Proof.* (i) Let S have loads ≤ C and fewer than σN skew lines, and take H, S' from RB. Replace S' by its trace S''
on the torus points (still H-invariant); |S''| ≤ |S| + δ₁p ≤ (C + 1)(p − 1) for large p, since |S|(p+1) = ΣL ≤ CN.
S1(i) gives ≥ (Z − o(1))(p − 1)² generic lines missing S''. S has at most δ₁p points outside S'' in the torus and at
most 3C on the triangle, each on ≤ p + 1 lines, so S has ≥ (Z − δ₁ − o(1))p² skew lines, a contradiction.
(ii), (iii) are immediate. ∎
So RB(C) ⟺ X_C at large p: like S\* (W33) it is a reformulation, but a **robust** one. Its hypothesis tolerates ε₁N
violations and its conclusion tolerates δ₁p errors, which is the regime where regularity / energy-increment arguments
can in principle operate (they cannot certify 100% statements such as "no skew line"). By (iii) it is not a false
target if the truth is c ≍ ln p. The covering of the rest of K (t < r(K): bounded-degree curves, AGY Thm 3.1 with
p > t in robust form via their positive skew fraction; e or t beyond the S1 range: W59-S1-torus Theorem D, W28 K\*e;
Singer subgroups: conditional, W59-S1-robust T) is Strategy 1's task and is not claimed here.

## 5. Where primality enters, and why q = 27 escapes

**Computed controls (`scripts/char3_controls.py`, `out/char3_controls.txt`).**
- q = 9 (N = 91 = 7·13): the (1..4)-sets that are unions of cosets of a Singer subgroup are exactly: 7 Baer subplanes
  (order-13 subgroup, |S| = 13), 13 sets of size 21 (three cosets of the order-7 subgroup; loads 1, 3, 4) and 13
  unitals (four cosets, |S| = 28, loads 1, 4). So the extreme sizes of the spectrum {13, 18, …, 23, 28} (W47) are
  realised inside K_9. (Not every (1..4)-set of PG(2,9) is known to be symmetric: the size-23 witness tABB has
  linear-stabiliser count 1 in W47 `data/stab9.txt`; this is small q, where δ0(4)·q < 1.)
- q = 27 (N = 757 prime, so the Singer part of K is empty): the two-graph set {y = x³} ∪ {y = g x³} ∪ {(1:0:0),
  (0:1:0)} is a (1..4)-set of size 54 with E_{H_{1,3}} = 1 and F_{H_{1,3}} = 0; E = 1/9 for H_{1,2}, H_{1,5}, H_{2,3};
  max_{g≠1} |S ∩ gS| = 11 over its Singer group (random level).
- Primes with N = p² + p + 1 prime (`scripts/singer_prime.py`): 704 of the 9590 primes below 10⁵ (7.3%), among them
  59 and 71, where the record cap-6 witnesses are torus-type. At such p the bridge must output a torus subgroup.
  Below 3000, 258 of 428 primes have a Singer subgroup with order and index both ≥ √p.

**Where primality must enter (solid as stated; mostly known).**
1. *Not in the bridge.* The known YES sets at q = 9, 27 lie in K_q, so they do not force the bridge to use primality.
   A field-agnostic proof of RB or of the 100% bridge is not excluded by any data in the repo.
2. *In Strategy 1, three places.* (a) Reflexivity / tameness: the orbits of H_{s,t} are the curves y^s = c x^t; AGY
   Thm 1.3 needs p > d, W59-S1-torus Theorem B needs t < p (tame S_t monodromy). At q = 27 the YES set is
   H_{1,3}-invariant with t = 3 = char: the cubics y = cx³ are non-reflexive (the tangent at (a, ca³) is
   y = ca³, with contact order 3, since x³ − a³ = (x − a)³), t = 3 < j0(4) = 4, and the monodromy is wild. **This is the step of the chain that fails at q = 27**; X_4
   itself is false there (e_4(27) = 0). (b) Subfield Singer subgroups: the Baer and unital orbits at q = 9 have orders
   q ± √q + 1, which exist only for square q; at primes, a Singer orbit of order d lies on no curve of degree
   < √(d/3) (W59-S1-singer Theorem B), but the Singer case of S1 is still conditional (W28 Conjecture J).
   (c) Additive structure: at prime p every subgroup of (F_p², +) is {0}, a line through 0, or F_p²; so additive
   (Roth–Meshulam) increments are onto lines and are capped by the loads (W35-pfr-km Prop 2.3: ≤ Cp/|A|); at q = 27
   the YES set contains the additive subgroups {(x, cx³)} ≅ F_27 (Barrier F-energy, W30). An additive bridge is
   therefore prime-sensitive but empty at primes; the multiplicative (torus/Singer) bridge is the only remaining kind.
3. *Why increments have no sub-instances at prime order (classical).* A quadrangle of PG(2,p), p prime, generates the
   whole plane, so PG(2,p) has no proper subplanes: a density-increment iteration cannot pass to a smaller copy of the
   problem (Roth–Meshulam passes to a subspace, which is again F_3^m). At q = 9 the Baer subplane is such a copy and is
   itself a YES set. At primes, increments must land on non-plane objects (torus or Singer orbits, curves), on which
   the restricted problem is a different one; this is what Strategy 1 handles, one class at a time.

## 6. The standard bridge tools, checked against the window |S| ≈ 2p..Cp

- **Energy / density increment (Roth–Meshulam).** Needs a counting lemma "uniform ⇒ (C+1)-collinear tuples exist".
  In both models the k-th load moment is a convolution sum Σ_{χ₁⋯χ_k = 1} Π Ŝ(χ_i)·m(χ_i) with |m| = √p (H1, H2),
  so it is controlled by ‖Ŝ‖_1-type norms, not by ‖Ŝ‖_∞ (for k = 3 the multiplier product is a Jacobi sum of
  F_{p³}). A line is Fourier-flat in the Singer model (|D̂| = √p), and unions of conics are arcs with small Fourier
  coefficients, so no ℓ^∞-uniformity counting lemma exists for this pattern (phase blindness: W12-flat T2; sparse
  threshold: W35-linearforms). Known in substance; not re-proved.
- **Arithmetic regularity over F_p² (Green–Tao).** S has density κ/p; the dual load function is dense but
  Fourier-uniform (W35-pfr-km Prop 1.2), so the additive regularity partition is trivial. The relation between S and
  L (pencil sums, (p+1)-term patterns) has unbounded complexity; a bounded-complexity regularity lemma cannot see it.
  Known in substance (W35).
- **Incidence bounds (Stevens–de Zeeuw, Rudnev).** S-anchored configurations never violate them (W30-incidence
  Lemma G); intermediate ones have no tool. Known.
- **Eigenvalues of the restricted incidence graph.** B_S B_Sᵀ = pI + J on S (any two points are on one line), so the
  restricted spectrum is rigid; the line Gram matrix B_SᵀB_S has diagonal L and the same nonzero spectrum.
  Bounded loads say exactly that the row space of B_S has all line leverage scores in [1/p, C/p] (incoherence); no
  known incoherence theorem produces periodicity. Known in substance (W24: AAᵀ = qI + J).
- **What remains open.** The only form of the bridge that is (a) strong enough for Strategy 1 and (b) robust enough for
  regularity-type losses is RB(C) (Proposition R). Proving it needs an inverse theorem for the *load distribution*
  (bounded loads force a non-Poisson load law, W30-dichotomy / W26 moment LP; the inverse step "non-Poisson load law
  ⇒ 99%-periodic load colouring" has no mechanism). Theorem A shows any such inverse theorem must fail once
  C ≥ 12 ln p.

## 7. Numerics (data)

**N1** (`scripts/identities.py`, `out/identities.txt`): H1 at p = 5, 7, 11, 13, 23 and H2 at p = 7, 11, 13 hold to
≤ 5·10⁻¹³ (random sets, all proper Singer subgroups; H_{s,t}^{(e)} for six (s,t,e)).

**N2** (`scripts/theorem_a_check.py`, `out/theorem_a_check.txt`): random sets with κ = 3 ln p. Columns: |S|, load range,
max_{g≠1}|S ∩ gS| over (i) a full Singer group, (ii) the full coordinate torus (plus triangle points), (iii) all
elations x ↦ x + tz, x ↦ x + ty and homologies diag(t,1,1), (iv) 2·10⁴ (p ≤ 101) or 5·10³ random PGL elements;
d1_lower = |S|/2 − max overlap (valid for every subgroup of the groups scanned).

| p | \|S\| | loads | max overlap / \|S\| | d1_lower / p | max load / ln p |
|---|---|---|---|---|---|
| 31 | 335, 337 | 2..20 | 0.47 | 0.34–0.37 | 5.5–5.8 |
| 61 | 775, 782 | 2..25 | 0.28 | 2.75–2.82 | 6.1 |
| 101 | 1429, 1471 | 3..30 | 0.19–0.20 | 4.39–4.42 | 6.3–6.5 |
| 151 | 2325, 2340 | 3..32 | 0.14 | 5.55–5.59 | 6.2–6.4 |

The maximum overlap is at the random level |S|²/N plus fluctuation (|S|/N = 0.33, 0.20, 0.14, 0.10); the distance
to every subgroup-invariant set in these groups grows like p ln p, as Theorem A predicts (its proof bound 6√p + C + 1
is far from sharp). Stored prime witnesses (p = 7..19, sizes 16–50): max overlap / |S| = 0.39–0.69, uninformative at
this size (W59-S1-robust §8.3 has the coordinate-torus energies of 58 witnesses up to p = 103).

**N4, N5**: Section 5.

## 8. Assessment and place in the chain

- **Plug into the chain.** The chain is: Bridge (Strategy 2) ⇒ S is δ0(C)p-close (or one-sided close) to an
  H-invariant set, H ∈ K ⇒ Strategy 1 (W59-S1-*) ⇒ contradiction. This note: (1) restates the bridge as 99%-periodicity
  of the load colouring (Cor B), so Strategy 2 can be attacked on the line side; (2) proves the bridge must be
  non-uniform, p₀(C) ≥ e^{C/12} (Thm A); (3) replaces the 100% bridge by the robust RB(C), which with W59-S1-robust
  S1(i) gives X_C and NO_C (Prop R), and which is implied by the conjectured truth (Prop P); (4) places the q = 27
  failure in Strategy 1 (reflexivity / tameness, t = 3 = char), not in the bridge.
- **Step that fails at q = 27.** For the 100% chain: Strategy 1 for H_{1,3} (t = 3 = char: AGY's p > d and S1's
  t < p, t ≥ j0(4) fail). For the 99% chain: the same step, and X_4 is false (e_4(27) = 0). The bridge itself
  (either form, with the full class K_27) is consistent with the q = 27 two-graph set.
- **Not achieved.** No partial bridge with a non-trivial conclusion: every weak conclusion (correlation, density
  increment) is either automatic (Lemma W, W59-S1-robust R2) or insufficient (R3). RB(C) is equivalent to X_C, which
  is open; its proof needs an inverse theorem from "non-Poisson load law" to "99%-periodic load colouring", for which
  none of the standard tools (Section 6) supplies a mechanism.
- **Novelty.** Theorem A, Corollary B, Proposition P (log-rate form) and Proposition R (link of X_C with Strategy 1):
  not found in the repo / literature read. H1, H2: standard harmonic analysis (flatness known, W12-flat; Jacobi sums
  classical). Section 6: known in substance. AGY (arXiv:2510.15332, DCC 94 (2026) 217) treat unions of boundedly many
  bounded-degree curves; nothing here re-proves their results, and none of the statements above concerns such unions.

**ROUTE TO PROOF: no** — the bridge is reduced to its robust form RB(C) ⟺ X_C, a correct but open target; no
mechanism turns bounded loads into 99%-periodicity, and any mechanism must break at C ≈ 12 ln p.

## 9. Files

- `scripts/pgp.py` — PG(2,p) for prime p (vectorised loads), primitive cubic, Singer labelling and difference set.
- `scripts/ff.py` — finite fields GF(q) and PG(2,q) tables (copy of the helper of W59-S1-robust, unchanged).
- `scripts/identities.py` — N1. `out/identities.txt`.
- `scripts/theorem_a_check.py` — N2. `out/theorem_a_check.txt`.
- `scripts/char3_controls.py` — q = 9, 27 controls. `out/char3_controls.txt`.
- `scripts/singer_prime.py` — primes with p² + p + 1 prime. `out/singer_prime.txt`.

## 10. TRIED_LOG entry draft

### W59-S2-bridge — The increment bridge "bounded loads ⇒ structure in K": periodicity form, threshold, robust form
- **Wave / dir:** wave 59 (Strategy 2), `2026-12-13_wave59_s2_increment_bridge/` (memo.md; scripts/pgp.py, ff.py,
  identities.py, theorem_a_check.py, char3_controls.py, singer_prime.py; out/)
- **Direction:** NO (Strategy 2 bridge), reduction + barrier + data
- **Method & exact parameters:**
  - Singer model (loads = correlation with a perfect difference set, flat multiplier √p) and torus model (Jacobi
    multipliers, 3n−3 degenerate characters); exact transfer identities between H-energy of S and H-variance of L.
  - Weak-correlation calibration (Parseval) against W59-S1-robust R2/R3.
  - Theorem A: random sets with κ = 3 ln q, Chernoff, fixed-point structure of PGL(3,q), 3-matching decomposition,
    union bound over q⁸ elements.
  - Proposition P from W2-amplif; Proposition R from W59-S1-robust Theorem S1(i).
  - Controls: q = 9 Singer-coset unions, q = 27 two-graph set under H_{s,t}, primes with p² + p + 1 prime (< 10⁵).
  - Numerics: identities at p = 5..23; overlaps at p = 31, 61, 101, 151 (full Singer group, full torus,
    perspectivities, random PGL samples) and on 6 stored witnesses p = 7..19. About 6 CPU-min.
  - AGY arXiv:2510.15332 v2 re-read (Thms 1.2, 1.3, 1.4, 3.1, Remark 3.3; text search for Singer/torus/subgroup).
- **Outcome:**
  - SOLID: transfer identity Σ(L − P_H L)² = p|S|(1 − E_H) (Singer), two-sided torus version (degenerate mass
    ≤ 3C/(p−1)); Corollary B: d_1(S,H) ≍ p·F_H (fraction of (line, h) pairs with unequal loads), constants 1/2 and
    2(C−1)². The bridge = 99%-periodicity of the load colouring.
  - SOLID: Lemma W, correlation at level |S|^{−1/2} automatic; with W59-S1-robust R3, weak bridges are vacuous at both
    ends.
  - SOLID (new): Theorem A, for q ≥ q₀ a (1..⌈12 ln q⌉)-set with d_1(S,H) ≥ (3/4 − o(1)) q ln q for every
    nontrivial H ≤ PGL(3,q); any bridge needs p₀(C) ≥ e^{C/12}.
  - SOLID: Proposition P, c(p) ≥ a ln p ⇒ e_K(p)/N ≥ e^{−(2+o(1))K/a} (log-rate form of W2-amplif).
  - SOLID (reduction): Proposition R, RB(C) (99% bridge) + S1(i) ⇒ X_C ⇒ NO_C, and X_C ⇒ RB(C): RB ⟺ X_C,
    implied by the conjectured truth c ≍ ln p.
  - COMPUTED: q = 9 Singer-coset (1..4)-sets = Baer (13), 21-point sets, unitals (28); q = 27 two-graph set
    H_{1,3}-invariant (E = 1, F = 0), N = 757 prime; 704/9590 primes < 10⁵ have N prime (Singer part of K empty).
  - DATA: Theorem A sets at p = 31..151 have max overlap at the random level, d1_lower/p = 0.35, 2.8, 4.4, 5.6.
  - q = 27: the chain fails in Strategy 1 (H_{1,3}, t = 3 = char, non-reflexive cubics), not in the bridge.
  - ROUTE TO PROOF: no.
- **Why it stopped:** finished; the bridge reduces to X_C (positive skew fraction at cap C), which needs an inverse
  theorem "non-Poisson load law ⇒ 99%-periodic load colouring" with no known mechanism.
- **Untried variants:**
  - Test RB directly: near-optimal (low skew fraction) cap-C sets at p ≈ 300–1000 from a stronger optimiser; are they
    all close to torus/Singer-invariant sets (W38-thinning found kr:3 and μ4 minimisers)?
  - Improve the constant 12 in Theorem A (alteration instead of pure random) towards the data slope 1.07.
  - A robust (skew-fraction) form of Strategy 1 for Singer subgroups and for the t < r(K), e → ∞ range.
  - Line-side increment: energy increments for the load colouring L under torus subgroups (Corollary B), using the
    two-valued pencil-sum constraint.
