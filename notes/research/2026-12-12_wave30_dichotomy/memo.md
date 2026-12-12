# Wave 30: structure vs randomness with higher-order collinear counts (W30-dichotomy)

Date: 2026-12-12. Direction: NO (lower bound), attempted. Status: no route to a proof.
Status: research memo, reviewed (review.md); no route to a proof — the forced deviation (Lemma 2) is a
field-agnostic moment fact, branch (a) is vacuous because its hypothesis never holds, and branch (b) needs a
bounded-C inverse theorem with no mechanism; the witness data concern C ≍ log p. Required review edits 1–10 applied.
Labels: **solid** (proved here, or from cited theorems), **heuristic**, **refuted**, **data**.
Compute: about 5 minutes of one core at nice 19 (all scripts in `scripts/`, all outputs in `out/`).

## 0. Summary

* **Question (the lens).** A (1..C)-set S has T_j = Σ_L C(x_L, j) = 0 for j > C, while T_0, T_1, T_2 are
  fixed. The proposed dichotomy was: (a) if S is pseudo-random for collinear j-point counts up to order
  C+1, the loads are close to Poisson and some line has load 0 or > C; (b) otherwise S is structured, and
  a density increment ends in a subgeometry or a subfield, which PG(2,p) does not have.
* **Branch (a) is empty because its hypothesis never holds (solid).**
  * Every (1..C)-set is far from Poisson at some order j ≤ C. The exact minimum of
    max_{3≤j≤C} |t_j/(μ^j/j!) − 1| over load laws on {1..C} with the two fixed moments is ε*(C,μ). It
    ranges from 0.31 to 0.99 across the window (Lemma 2, LP table; a quantitative two-sided refinement of
    W26-arith-momentLP and the W28-p5-torusK moment LP).
  * Bonferroni truncation that ignores t_j = 0 for j > C needs order k(μ) > C (k(2) = 7, k(3) = 9,
    k(4) = 13; the W28 Proposition S computation). With the vanishing, h_0 = Σ_{j≤C}(−1)^j t_j exactly, so
    ε-Poisson closeness at orders ≤ C forces |h_0 − P_C(μ)| ≤ εe^μ, where P_C is the degree-C Taylor
    polynomial of e^{−μ} and |P_C(C/2)| ≥ 0.16. That is a contradiction, which is Lemma 2 again (Lemma 3).
    Stated with closeness up to order C+1, branch (a) is trivially true (t_{C+1} > 0 gives a rich line).
  * Order-2 pseudo-randomness is automatic: AAᵀ = qI + J and the moment identities (known).
  * Either way the whole content sits in branch (b). Branch (b) needs an inverse theorem: a deficiency in
    t_{C−2..C} must force structure. No mechanism for one was found.
* **Where the forced deviation lives (solid + data).** For C = 4 the moment window forces μ = 2 and the
  load law {1: 2/3, 4: 1/3}. Then t_3 is exactly Poisson (4/3) and t_4 is exactly half of Poisson. A
  (1..4)-set has the collinear-triple count of a random set (already recorded in W26-arith-momentLP). Only
  collinear 4-tuples are deficient. For C ≥ 5 the verified witnesses show the same pattern: t_3/E_rand ∈ [0.90, 1.13], and the deficit grows
  steadily up to t_C/E_rand ∈ [0.02, 0.71].
* **What the witnesses look like (data, main finding).** The two symmetry-free witnesses are p = 101
  cap 8 (385 points) and p = 151 cap 9 (644 points), both from plain local search. Their load
  histograms match the maximum-entropy law on {1..C} with the two fixed moments,
  h_k ∝ e^{ak+bk²}/k!, to total variation **0.0095 and 0.0049**. Their distance to Poisson is
  0.07 and 0.05.
  * In every structure detector tried they are indistinguishable from uniform random sets of the
    same size, or below them. The detectors were: additive energy maximised over all affine charts for
    N ≤ 1200, else over 1200 sampled charts; multiplicative energy in 30 torus charts; points on curves of
    degree 2, 3, 4, 6 through random subsets of S; Hilbert function (no curve of degree ≤ 12 for s ≥ 91);
    concentration of collinear triples on points.
  * "Below random" is not evidence of absence of structure: unconstrained random sets have heavy lines,
    and capping the loads mechanically lowers τ and E₊ (Lemma 5). The right null is an ensemble of
    independent (1..C)-sets.
  * The data are consistent with "random conditioned on the constraints", not "structured".
* **"Structure ends in a subfield" is false in PG(2,p) at C ≍ log p (refuted, data).** Two witnesses
  carry strong multiplicative structure:
  * the torus witness at p = 197, cap 7, 787 points: with A the 784 points of S in the coordinate
    triangle chart, E_×/|A|² = 784, i.e. E_× = |A|³ exactly (A is a coset of an index-49 subgroup of
    (F_p^*)²);
  * the kr:3 witness at p = 233, cap 8: with A the 928 points in the chart, E_×/|A|² = 406, so
    E_× ≈ 0.44|A|³.

  Random sets give about 17.8 in the same charts. These are valid (1..C)-sets whose structure is a
  subgroup of the torus (F_p^*)², which exists for every prime. They are W9/W23/W24 constructions, built
  to have this structure, and they sit at C ≈ 1.3–1.5 ln p, the regime Theorem K / K* allows. For
  **bounded** C and large p, bounded-index torus structure *is* excluded (Theorem K, K*, AGY). So the
  refutation of "structure ⇒ subfield" applies only at C ≍ log p, not at the bounded C a NO proof needs.
  Its exclusion at unbounded index is the territory of Theorem K and Conjecture J (waves 25 and 28), not
  of primality.
* **Strong additive structure is excluded (solid, but already in W30-sumproduct).** By BSG, Freiman
  (Green–Ruzsa) and "subgroups of F_p² are lines", a (1..C)-set has E₊ = o(|S|³) in every chart. This
  fails at q = 3^r. It is Theorem F of the sibling memo `2026-12-12_wave30_sumproduct`; it was re-derived
  here independently and is not claimed. It excludes only energies at least p^{1−o(1)} times the random
  level. Every witness sits at the random level.
* **Increments along pencils are pinned (solid, small).** Every union of m lines of one pencil (without
  its vertex) contains between m·(1 − [vertex ∈ S]) and Cm points of S. So a single-direction (rank-1,
  band) density increment gains at most a factor C per step (the lower factor is 0 when the vertex is in
  S). A second step in another direction is a rank-2 box, which is unpinned. The first
  unpinned objects are rank-2 Bohr boxes, where the W3-bohr and W2-nondef barriers apply.
* **q = 9, 27 (data).** (1..4)-sets exist at q = 9, 27 and 243 (Baer, unital; Bruen–Fisher at q = 27,
  243, wave 25). The cap-4 examples are exactly subfield/additive objects:
  * Baer subplane of PG(2,9): E₊ 2.5× random, all collinear 4-tuples harmonic.
  * Hermitian unital of PG(2,9): on a quartic, all 63 collinear 4-tuples harmonic.
  * Bruen–Fisher set of PG(2,27): 53 of its 54 points on the sextic y²z⁴ = x⁶, E₊ = 2.9× random
    (E₊/|S|³ = 0.29); the 208 collinear 4-tuples are not harmonic.

  The higher-order profiles: t_3/E_rand = 2.02, 0.86, 1.04 and t_4/E_rand = 2.54, 0.43, 0.58.
  * The profile does not separate these from prime-field witnesses.
  * The structure detectors do. Such detectors are exactly what Theorem F (sumproduct) and AGY rule
    out for p prime, and the prime-field witnesses do not have that structure.

**ROUTE TO PROOF: no.**
* The forced deviation from randomness (Lemma 2) is a moment fact. It holds verbatim at q = 3^r, so it
  cannot use primality.
* The structured alternatives that primality kills (additive subgroups, subplanes) are already
  excluded by Theorem F and AGY.
* The structured alternative that survives in PG(2,p) is multiplicative (torus or Singer subgroups).
  It is not excluded by primality and is realised by witnesses at C ≈ 1.3–1.5 ln p. For bounded C,
  bounded-index torus structure is excluded (Theorem K / K*); this data point does not bear on the
  bounded-C case a NO proof needs.
* The symmetry-free witnesses are maximum-entropy-random given the two moment identities. A NO proof
  along this lens would need an inverse theorem: "deficient (C)-point collinear correlation at density
  ≍ 1/p forces low-complexity structure". The witness data concern C ≍ log p and neither support nor
  refute such a theorem for bounded C. For bounded C there is no mechanism, since rank-1 increments are
  pinned and sparse hypergraph regularity and containers are field-agnostic.

## 1. Setting and notation

* Π = PG(2,q), with N = q²+q+1 points and N lines.
* S ⊂ Π, s = |S|, x_L = |S ∩ L|.
* h_k = #{L : x_L = k}/N, and t_j = T_j/N = Σ_k C(k,j) h_k.
* μ = t_1 = s(q+1)/N and t_2 = s(s−1)/(2N). As q → ∞ with μ fixed, t_2 → μ²/2.
* "Random" reference: E_rand(t_j) = C(q+1,j)·(s)_j/(N)_j (hypergeometric), and the Poisson value μ^j/j!.

## 2. Exact statements

**Lemma 1 (inclusion–exclusion; solid, standard).** h_m = Σ_{j≥m} (−1)^{j−m} C(j,m) t_j. S is a (1..C)-set
iff t_j = 0 for j > C and Σ_{j=0}^{C} (−1)^j t_j = 0. Every statement about collinear j-point counts of a
(1..C)-set is therefore a linear statement about (h_1, …, h_C). Without input beyond t_0, t_1, t_2, every
such statement is a moment-problem statement and is independent of the field.

**Lemma 2 (forced non-Poisson deviation; solid, LP in exact rational arithmetic up to solver tolerance).**
This is a quantitative two-sided refinement (the ε* table) of the moment LP of W26-arith-momentLP (same LP
on {1..C}, same windows; the C = 4 remark m₃/σ³ = 1) and of W28-p5-torusK (Proposition S: exact Poisson
moments up to j0 = 4 already make the LP infeasible for C ≤ 7, and with 2% slack j0 = C); an elementary
moment-problem computation.
* Let h be a probability law on {1..C} with Σ k h_k = μ and Σ C(k,2) h_k = μ²/2.
* Then ε(h) := max_{3≤j≤C} |t_j/(μ^j/j!) − 1| ≥ ε*(C,μ). Values (`scripts/moment_lp.py`,
  `out/moment_lp.txt`):

| C | μ (5 interior points of the moment window) | ε*(C,μ) |
|---|---|---|
| 4 | 2 (the window is the single point μ = 2) | 0.50 (t_3 = Poisson exactly, t_4 = Poisson/2) |
| 5 | 1.76, 2.13, 2.50, 2.87, 3.25 | 0.31, 0.48, 0.67, 0.77, 0.83 |
| 6 | 1.85, 2.42, 3.00, 3.58, 4.16 | 0.34, 0.49, 0.75, 0.87, 0.92 |
| 7 | 1.97, 2.74, 3.50, 4.26, 5.03 | 0.33, 0.58, 0.83, 0.93, 0.97 |
| 8 | 2.11, 3.06, 4.00, 4.94, 5.89 | 0.38, 0.65, 0.88, 0.96, 0.98 |
| 9 | 2.26, 3.38, 4.50, 5.62, 6.74 | 0.44, 0.73, 0.92, 0.98, 0.99 |

* For μ ≥ C/2 the admissible range of t_3/(μ³/6) contains 1, for example [0.85, 1.11] at C = 6, μ = 3,
  and the deviation is carried by the top orders j ∈ {C−2, C−1, C}. At the lower end of the window this
  fails: the minimax law equioscillates at middle orders (C = 5, μ = 1.755: binding at j = 3 and 5, t_3
  range [1.196, 1.453] excludes 1; C = 6, μ = 2.42: j = 4; C = 7, μ = 2.74: j = 5; C = 8, μ = 2.11–3.06:
  j = 4, 5).
* For C = 4: (X−1)(4−X) ≥ 0 together with E X = 2 and E X² = 6 gives E(X−1)(4−X) = 0. So h is
  supported on {1, 4}, h_4 = 1/3, t_3 = 4/3 = 2³/3! and t_4 = 1/3 = (2⁴/4!)/2.
* Field-agnostic: the table is the q → ∞, μ-fixed limit (t_2 = μ²/2). At finite q, t_2 = s(s−1)/(2N) and
  the constraints depend only on (q, s), not on the field; e.g. the PG(2,9) unital is a (1..4)-set with
  μ = 3.08, outside the C = 4 limit window {2}. (1..4)-sets exist at q = 27 and 243 (Bruen–Fisher; wave 25).
  So Lemma 2 cannot be the primality step.

**Lemma 3 (Bonferroni order; arithmetic solid, not new: the W28 Proposition S computation).** Let k be odd.
Bonferroni gives h_0 ≥ Σ_{j=0}^{k} (−1)^j t_j.
* If |t_j − μ^j/j!| ≤ ε μ^j/j! for all j ≤ k, then h_0 ≥ e^{−μ} − μ^{k+1}/(k+1)! − ε e^{μ}.
* A positive conclusion needs μ^{k+1}/(k+1)! < e^{−μ}/2 and ε < e^{−2μ}/2. The smallest such odd k
  (`out/bonferroni.txt`):

| μ | 2 | 2.5 | 3 | 3.5 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| k(μ) | 7 | 7 | 9 | 11 | 13 | 17 | 21 | 23 |

* At the centre of the window C ≈ 2μ, and k(μ) > C for μ ≥ 2.5 (for μ = 2 the window is C = 4 < 7).
* This truncation ignores the hypothesis t_j = 0 for j > C. With it, h_0 = Σ_{j≤C}(−1)^j t_j exactly. So
  if |t_j/(μ^j/j!) − 1| ≤ ε for j ≤ C, then |h_0 − P_C(μ)| ≤ εe^μ, where P_C is the degree-C Taylor
  polynomial of e^{−μ}. At the centre P_C(C/2) = 0.333, −0.165, 0.363, −0.369, 0.530, −0.650 for
  C = 4..9. For even C this certifies a skew line once ε ≲ P_C/e^μ (e.g. ε < 0.018 at C = 6, μ = 3); for
  odd C it is a contradiction (h_0 < 0). So pseudo-randomness at orders ≤ C *does* certify: this is
  Lemma 2 again.
* Branch (a) is empty because its hypothesis never holds (Lemma 2), not because it would prove nothing.
  (As originally stated, with closeness up to order C+1, t_{C+1} ≥ (1−ε)μ^{C+1}/(C+1)! > 0 gives a rich
  line at once, so branch (a) is trivially true.) Either way all content is in branch (b).

**Lemma 4 (pinned pencil densities; solid, trivial).**
* Let X be a point and Λ a set of m lines through X. Then
  m·(1 − [X ∈ S]) ≤ |S ∩ (∪Λ ∖ {X})| ≤ Cm.
* In an affine chart, A is the affine part of S. Every band B = {x : u·x ∈ I} (I ⊂ F_p, |I| = m) has
  |A ∩ B| ∈ [m·(1 − [d ∈ S]), Cm], where d is the ideal point of the direction u^⊥.
* A single-direction (rank-1) density-increment step that passes from S to a band therefore changes the
  relative density by a factor in [0, C]·(1+o(1)) (the lower factor is 0 when the ideal point is in S, and
  ≥ 1/C otherwise). This bounds each rank-1 step, not a chain of steps in different directions, which
  produces rank-2 boxes. (Heuristic.) This is the step that, in F_{3^r}, would land on an F_3-subspace (an
  exact subgroup), and in F_p lands on bands.
* The first unpinned objects are intersections of two bands (Bohr boxes of rank 2). These are known
  (W2-nondef, W3-bohr) to force caps ≥ p^{c} when S is a pure Bohr set. Mixed or partially correlated
  ones are not controlled.

**Lemma 5 (pencil form of additive energy; solid; also Lemma 2 of W30-sumproduct).**
* For A ⊂ F_p², E₊(A) = (1/p) Σ_d E_1(y_d) − |A|⁴/p.
* Here d runs over the p+1 directions and y_d(c) = |A ∩ {u_d·x = c}| is the affine load vector of the pencil
  through the ideal point d.
* Checked exactly at p = 13, 31, 101 (`out/energy_identity.txt`).
* Consequence: additive structure is "Fourier bias of the load sequence along a pencil, in the affine
  parametrisation c ↦ line". The two moment identities fix only the multiset of loads, not their
  arrangement along the pencil. This is why the moment barrier and the additive barrier are independent.

**Theorem F (cited, not claimed).** W30-sumproduct Theorem F / Corollary F′: in characteristic > C·f(K),
≤ C points per line and E₊ ≥ |A|³/K force |A| ≤ Φ(C,K).
* The proof was re-derived here (BSG, then Green–Ruzsa coset progression H + P).
  * H ∈ {0, a line through 0, F_p²}.
  * H a line: some line holds ≥ p/O_K(1) > C points.
  * H = 0: each generator direction gives an AP on one line, so N_i ≤ C·O_K(1) and |P| = O_{C,K}(1) <
    |A'|.
  * H = F_p²: |P + H| ≥ p² > O_K(|A|).
* It fails at q = 27: G = {(x, x³)} is additively closed with ≤ 3 points on every non-vertical line
  (`out/energy_identity.txt`), so E(G) = |G|³.
* Strength: with Sanders-type quasi-polynomial Freiman bounds it excludes K up to about exp((log p)^{c})
  (heuristic estimate of the exponent). The witnesses have E₊/|S|³ ≈ (2+μ²)/|S| ≈ 1/p, a factor p^{1−o(1)}
  below the excluded range.

## 3. Data: higher-order correlations and structure detectors

`scripts/corr.py` and `scripts/run_primes.sh`. Full output is in `out/primes.txt`, `out/q9_*.txt` and
`out/q27_bf.txt`. Each row compares S with 3 uniform random sets of the same size (ranges in brackets).

Column legend:
* t_j/E_rand, j = 3..C: the profile of collinear j-point counts relative to random.
* τ: max/mean of the number of collinear triples through a point of S.
* E₊: max over charts of E₊(A)/|A|². All N charts for N ≤ 1200, otherwise 1200 sampled.
* E_×: multiplicative energy /|A|² in the coordinate triangle chart, A the points of S in the torus chart.
* curves: max number of extra points of S on the curve of degree 2/3/4/6 through m−1 random points of S
  (200 trials, 60 for degree 6).
* Hilbert: dimension of the degree-D forms vanishing on S. `hilbert()` stops at the first D with
  C(D+2,2) > s, so "0" means no curve of degree ≤ D_max contains S, with D_max = 6, 6, 8 for s = 29, 44, 50
  (p = 13, 17, 19) and D_max = 12 for s ≥ 91. By dimension count the p = 13, 17, 19 sets do lie on curves of
  degree 7, 8, 9.

| set (search shape) | p | C | s | μ | t_3..t_C / E_rand | τ | E₊ | E_× coord | curves 2/3/4/6 | Hilbert |
|---|---|---|---|---|---|---|---|---|---|---|
| q13_cap5 | 13 | 5 | 29 | 2.22 | 1.13, 1.14, 0.71 | 1.20 [1.29–1.39] | 6.11 [6.40–6.93] | 5.42 | 5/6/5/1 [6/6/5/0] | 0 |
| q17_cap5 | 17 | 5 | 44 | 2.58 | 1.01, 0.84, 0.40 | 1.17 [1.22–1.25] | 8.02 [8.33–8.55] | 7.22 | 5/6/6/4 [8/9/5/3] | 0 |
| q19_cap5 | 19 | 5 | 50 | 2.63 | 0.98, 0.76, 0.34 | 1.11 [1.20–1.30] | 8.28 [8.56–8.74] | 6.62 | 5/6/7/4 [9/8/6/4] | 0 |
| singer:37:1 | 47 | 6 | 148 | 3.15 | 0.98, 0.82, 0.51, 0.17 | 1.02 [1.15–1.22] | 11.57 [11.76–11.78] | 11.05 | 9/9/8/5 [11/13/7/6] | 0 |
| W4 sweep | 79 | 6 | 301 | 3.81 | 0.91, 0.65, 0.33, 0.09 | 1.00 [1.11–1.17] | 16.30 [16.38–16.41] | 15.64 | 10/13/10/7 [11/13/10/10] | 0 |
| anneal, no symmetry | 101 | 8 | 385 | 3.81 | 0.99, 0.91, 0.74, 0.48, 0.22, 0.05 | 1.09 [1.11–1.15] | 16.36 [16.42–16.46] | 16.15 | 9/10/9/7 [13/9/9/8] | 0 |
| anneal, no symmetry | 151 | 9 | 644 | 4.27 | 0.99, 0.93, 0.80, 0.59, 0.35, 0.14, 0.03 | 1.06 [1.08–1.10] | 20.07 [20.10–20.11] | 19.38 | 13/12/12/9 [14/12/9/8] | 0 |
| torus r = 19 | 197 | 7 | 787 | 4.00 | 0.90, 0.66, 0.35, 0.12, 0.02 | 1.00 [1.08–1.09] | 17.84 [17.90–17.92] | **784** [≤ 17.9] | 11/11/12/8 [12/10/8/9] | 0 |
| singer:39:1 | 211 | 8 | 819 | 3.88 | 1.00, 0.96, 0.81, 0.55, 0.26, 0.06 | 1.02 [1.08] | 17.00 [17.01–17.04] | 16.49 | 11/10/10/9 [10/13/10/9] | 0 |
| kr:3 | 233 | 8 | 930 | 3.99 | 0.97, 0.86, 0.65, 0.39, 0.17, 0.04 | 1.01 [1.08–1.09] | 17.84 [17.88–17.89] | **406** [≤ 17.8] | 11/11/10/8 [10/12/9/9] | 0 |
| singer:571:1 | 461 | 8 | 1713 | 3.72 | 1.00, 0.93, 0.76, 0.50, 0.23, 0.06 | 1.00 [1.06] | 15.77 [15.78–15.79] | 15.67 | 10/8/10/8 | 0 |
| 2 random conics (arc, not blocking; control) | 101 | 4 | 204 | 2.02 | 0.76, 0.39 | 1.01 | 6.06 [6.07–6.09] | 6.04 | **97/95/190**/– | **1 at D = 4** |
| Baer PG(2,3) | 9 | 4 | 13 | 1.43 | 2.02, 2.54 | 1.00 | **9.0** [3.9–4.1] | – | – | – (s too small) |
| Hermitian unital | 9 | 4 | 28 | 3.08 | 0.86, 0.43 | 1.00 | 11.0 [10.6] | – | 3/3/**14** | **1 at D = 4** |
| Bruen–Fisher two graphs | 27 | 4 | 54 | 2.00 | 1.04, 0.58 | 1.02 | **15.5** [5.9–6.2] | – | 4/4/16/**26** | 5 at D = 8 (53 points on a sextic) |

Harmonic fraction of collinear 4-tuples: Baer 1.0 (13 tuples), unital 1.0 (63), Bruen–Fisher 0.0 (208),
random 0.04–0.15. For prime p every cross-ratio lies in the prime field, so this statistic does not exist
there (XR-crossratio already showed uniformity).

Readings (data):
1. **Higher-order profile.** For every prime witness, t_3 is within 10% of random (13% at p = 13). The
   ratio decreases monotonically to t_C/E_rand ∈ [0.02, 0.71] and then to 0 at C+1. This is the shape
   Lemma 2 forces. It is shared by the q = 27 Bruen–Fisher set (1.04, 0.58), so the profile carries no
   primality information.
2. **Local triple concentration.** τ_max/τ_mean is *below* the random range for every witness
   (1.00–1.20 vs 1.06–1.39). Collinear triples are not concentrated on a few points ("centres"). Not
   evidence of absence of structure: the random comparison sets are unconstrained and have heavy lines,
   and capping the loads mechanically lowers τ; the right null is independent (1..C)-sets.
3. **Additive structure.** The maximum over charts (all for N ≤ 1200, else 1200 sampled) of E₊/|A|² is
   below the random range for every prime witness (by 0.1–5%; the 0.1% margins at p = 211, 461 are inside
   what 3 samples resolve). As in reading 2, capping mechanically lowers E₊ (Lemma 5), so this is not
   evidence of absence of structure. At q = 9, 27 it is 2.3–2.9 times random.
4. **Algebraic structure.** No prime witness with s ≥ 91 (p ≥ 47) lies on a curve of degree ≤ 12, the
   generic expectation. For p = 13, 17, 19 only D ≤ 6, 6, 8 was tested, and by dimension count those sets
   do lie on curves of degree 7, 8, 9. Their richest conics, cubics,
   quartics and sextics are at the random level. The control (two conics) and the q = 9, 27 sets are
   detected at once.
5. **Multiplicative structure.** It is present exactly where the search imposed it: the torus and kr
   families in the coordinate triangle. It is absent in 29 random triangles. The Singer-family witnesses
   show nothing in a fixed Singer cycle, because the energy depends on which of the conjugate Singer
   groups is used. That detector is chart-dependent and is not conclusive (not pursued).

**Load laws (data, `scripts/trunc_poisson.py`, `out/trunc_poisson.txt`).** The law is fitted on {1..C}
as h_k ∝ e^{ak+bk²}/k! with a, b chosen to match Σ k h_k and Σ k² h_k exactly. This is the
maximum-entropy law relative to Poisson under the two moment identities.

| witness | p | C | TV(hist, max-ent) | TV(hist, Poisson) | b |
|---|---|---|---|---|---|
| anneal | 101 | 8 | **0.0095** | 0.074 | 0.040 |
| anneal | 151 | 9 | **0.0049** | 0.050 | 0.024 |
| q19_cap5 | 19 | 5 | 0.022 | 0.228 | 0.249 |
| q13 / q17 cap5 | 13, 17 | 5 | 0.064 / 0.067 | 0.229 / 0.223 | 0.21 / 0.23 |
| singer:37:1 / W4 | 47, 79 | 6 | 0.062 / 0.088 | 0.18 / 0.30 | 0.14 / 0.25 |
| singer:39:1 / kr:3 / singer:571:1 | 211, 233, 461 | 8 | 0.066 / 0.067 / 0.112 | 0.09 / 0.14 / 0.15 | ≈ 0.05 |
| torus r = 19 | 197 | 7 | 0.297 (h_4 = 0 exactly) | 0.366 | 0.11 |

**Heuristic.** A set found without imposed symmetry looks like a sample from the "random set conditioned
to be a (1..C)-set" ensemble. Its load law is the least-informative law compatible with the moment
identities. Symmetric witnesses deviate because orbit sizes quantise the loads: the torus witness has no
line of load 4. In the structure-vs-randomness language, the witnesses are on the randomness side, with
the randomness measured relative to the constrained ensemble, not to Poisson.

## 4. Why branch (b) does not close (assessment)

1. **What would be needed.** An inverse theorem of the following shape. If S ⊂ PG(2,p) has density
   ≍ 1/p, no C+1 collinear points, and |S| ≥ μp with μ in the window, then S correlates with an object
   from a finite list of "structures", and each item of the list is excluded in PG(2,p) for blocking.
   The list must contain:
   * additive subgroups and Bohr sets (bands, boxes);
   * bounded-degree curves;
   * torus and Singer subgroup orbits.
2. **Status of each item.**
   * Additive subgroups: excluded (Theorem F, uses large characteristic).
   * Bands: pinned, so harmless (Lemma 4).
   * Boxes and pure Bohr sets: excluded only in pure form (W3-bohr).
   * Bounded-degree curves: excluded (AGY / W1-A01).
   * Torus and Singer subgroups: excluded only for bounded index (Theorem K), otherwise conditional on
     Conjecture J. Witnesses with this structure exist at caps 7–8 for p ≈ 200–461, i.e. C ≈ 1.3–1.5 ln p
     (refutes "structure ⇒ subfield" at C ≍ log p only, consistent with K*).
3. **The inverse step itself (heuristic: no mechanism).** Lemma 2 forces a deficiency in the order-C
   collinear count. This is a statement about a sparse (C)-uniform hypergraph pattern at density 1/p.
   * Level-2 statistics are rigid (AAᵀ = qI + J).
   * Rank-1 (single-direction) increments are pinned per step (Lemma 4).
   * Sparse hypergraph regularity, transference and containers are field-agnostic (W30-lit_typeset
     containers entry; BARRIERS_INDEX Tarski row). They cannot distinguish PG(2,p) from PG(2,3^r), where
     the conclusion is false for C = 4.
   * The data concern C ≈ log p and do not bear on an inverse theorem for bounded C.
4. **Gap with the strongest solid statement.** Theorem F excludes E₊ ≥ |S|³ exp(−(log p)^{c}). Witnesses
   sit at E₊ ≈ |S|³/p. Closing this gap would need a polynomial Freiman–Ruzsa theorem in F_p² with
   unbounded torsion, and even then it would only exclude structure the witnesses do not have.

## 5. Scripts (all run with `nice -n 19`, one core)

* `scripts/moment_lp.py`: Lemma 2 table → `out/moment_lp.txt`.
* `scripts/bonferroni.py`: Lemma 3 table → `out/bonferroni.txt`.
* `scripts/geom.py`: GF(p^h) tables (h ≤ 3), PG(2,q) incidence, file reader.
* `scripts/corr.py q h C setspec [nrand] [seed]`: profiles and detectors. setspec is a coordinate file, or
  `baer`, `unital`, `bf`, `conics:k`. Examples: `python3 corr.py 27 3 4 bf 1`,
  `python3 corr.py 101 1 8 <file> 3`. On PG(2,9), `bf` stops, because the lines skew to the two graphs
  are not concurrent (`out/q9_bf.txt`).
* `scripts/run_primes.sh <repo root>`: the 12 prime rows → `out/primes.txt`.
* `scripts/trunc_poisson.py p C file`: max-ent / Poisson TV → `out/trunc_poisson.txt`.
* `scripts/energy_identity.py`: Lemma 5 check and the GF(27) subgroup with ≤ 3 per line →
  `out/energy_identity.txt`.

Novelty: Lemma 2 is a quantitative two-sided refinement (the ε* table) of W26-arith-momentLP and the
W28-p5-torusK moment LP; the C = 4 "t_3 exactly Poisson" remark is already in W26; it is an elementary
moment-problem computation (Markov–Krein / Chebyshev literature not searched). Lemma 3 is the W28
Proposition S computation and is not new. The max-entropy fit of witness load laws was not found in the
repo (data). Lemmas 1, 4, 5 are elementary or standard. Theorem F is from W30-sumproduct.

## 6. TRIED_LOG entry draft

### W30-dichotomy — Structure vs randomness via higher-order collinear counts T_j
- **Wave / dir:** wave 30, 2026-12-12_wave30_dichotomy (memo.md, scripts/, out/)
- **Direction:** NO (lower bound), attempted; data
- **Method & exact parameters:**
  - Lemma 1: inclusion–exclusion, h_m = Σ(−1)^{j−m}C(j,m)t_j.
  - Lemma 2: LP over load laws on {1..C} with the two fixed moments (q → ∞), giving min/max of
    t_j/(μ^j/j!) and the least worst deviation ε*(C,μ) for C = 4..9 at 5 interior μ each.
  - Lemma 3: Bonferroni order k(μ) needed to certify a skew line from Poisson-close moments.
  - Lemma 4: pinned pencil densities.
  - Lemma 5: E₊ as an average of 1-D energies of pencil load vectors (checked at p = 13, 31, 101).
  - Theorem F of W30-sumproduct re-derived (not claimed).
  - corr.py on 11 verified witnesses (p = 13, 17, 19, 47, 79, 101, 151, 197, 211, 233, 461; caps 5–9),
    2 random conics at p = 101, and the Baer subplane and Hermitian unital of PG(2,9) and the
    Bruen–Fisher set of PG(2,27), each against 3 random sets of the same size. Detectors:
    - t_j/E_rand for j ≤ C+1;
    - triple concentration τ;
    - E₊ maximised over all charts for N ≤ 1200, else 1200 sampled;
    - E_× in the coordinate triangle and 29 random triangles;
    - Singer-cycle energy (one Singer group);
    - curve richness for degrees 2/3/4/6;
    - Hilbert function to degree 12;
    - harmonic 4-tuples (q = 9, 27).
  - Max-entropy fit h_k ∝ e^{ak+bk²}/k! of witness load laws.
- **Outcome:**
  - Lemma 2 SOLID: ε* ∈ [0.31, 0.99] (quantitative two-sided refinement of W26-arith-momentLP and the W28-p5-torusK
    moment LP; not new in substance). For C = 4, t_3 is exactly Poisson and t_4 is exactly Poisson/2 (already in
    W26); for μ ≥ C/2 the deviation sits at orders C−2..C, at the lower end of the window at middle orders.
    Field-agnostic: the table is the q → ∞ limit; at finite q the constraints depend only on (q, s).
  - Lemma 3: Bonferroni truncation ignoring t_j = 0 (j > C) needs k(μ) = 7, 9, 13, 17 for μ = 2, 3, 4, 5 (the W28
    Proposition S computation, not new). With the vanishing, h_0 = Σ_{j≤C}(−1)^j t_j exactly and ε-Poisson closeness
    at orders ≤ C forces |h_0 − P_C(μ)| ≤ εe^μ with |P_C(C/2)| ≥ 0.16, a contradiction (Lemma 2 again). Branch (a)
    is empty because its hypothesis never holds; stated with order C+1 it is trivially true. All content is in (b).
  - Data: witnesses have t_3/E_rand ∈ [0.90, 1.13], decreasing to t_C/E_rand ∈ [0.02, 0.71]. τ and E₊ are
    at or below unconstrained random sets (capping mechanically lowers both, so not evidence of absence of
    structure; the right null is independent (1..C)-sets); there are no rich curves; no curve of degree ≤ 12
    contains a witness with s ≥ 91 (p = 13, 17, 19 tested only to D ≤ 6, 6, 8, and they lie on curves of degree
    7, 8, 9 by dimension count).
  - Data: the symmetry-free witnesses (p = 101 cap 8, p = 151 cap 9) match the 2-moment max-entropy law
    to TV 0.0095 and 0.0049.
  - REFUTED at C ≍ log p only, "structure ⇒ subfield/subgeometry" in PG(2,p): the torus p = 197 cap-7 witness
    has E_× = |A|³ exactly (A the 784 chart points) and kr:3 p = 233 cap 8 has E_× ≈ 0.44|A|³ (A the 928 chart
    points); both are built constructions at C ≈ 1.3–1.5 ln p, consistent with Theorem K*; for bounded C,
    bounded-index torus structure is excluded (K, K*, AGY).
  - q = 9, 27 examples are additive/algebraic (E₊ 2.3–2.9× random; unital on a quartic, Bruen–Fisher on
    a sextic).
- **Why it stopped:** barrier. The forced deviation is a moment fact valid at q = 3^r. The structured
  alternatives killed by primality (additive, Theorem F; algebraic, AGY) are not what the witnesses have.
  The surviving structure (torus/Singer subgroups) exists for every p at C ≍ log p, but is excluded at
  bounded index for bounded C (Theorem K / K*). The needed bounded-C inverse theorem ("deficient order-C
  collinear correlation at density 1/p ⇒ structure") has no mechanism; the witness data concern C ≍ log p
  and neither support nor refute it.
- **Untried variants:**
  - Chart-free multiplicative detector: maximise E_× over all triangles, or over Singer conjugates via the
    stabiliser.
  - Max-entropy fit on more symmetry-free witnesses at p ≥ 200, to test whether TV → 0.
  - A local Gibbs model with h_k ∝ e^{ak+bk²}/k! per line as a first-moment count (compare W22C models).
  - The joint law of loads on pairs of concurrent lines (second-order line correlations) against the
    max-ent product law.
  - An inverse theorem for (k,C)-arcs of size ≥ εp in PG(2,p) for bounded C: "ε-close to a union of
    bounded-degree curves or torus orbits". Unknown, and false at q = 3^r.
