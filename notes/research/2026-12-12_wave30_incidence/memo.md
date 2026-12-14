# Wave 30: prime-field incidence bounds on derived configurations of (1..C)-sets (W30-incidence)

Date: 2026-12-12. Direction: NO (lower bound), attempted. Status: no route to a proof.

Status: research memo, reviewed (review.md); no route to a proof — Lemma G and Cor. G1/G2 solid (S-anchored and
bounded-degree configurations never violate Stevens–de Zeeuw); dense configurations have only field-agnostic
bounds, intermediate ones have no tool, and Prop. 5 is data. Required review edits 1–8 applied.

Labels used throughout: **solid** (proved here, or a direct consequence of a cited theorem whose
statement was checked against its arXiv abstract), **heuristic**, **refuted**, **data**.

## 0. Summary

* **Question.** Prime-field incidence bounds (Stevens–de Zeeuw, Rudnev point–plane, Bourgain–Katz–Tao)
  are among the few tools that see that p is prime. Applied to S itself they say nothing (BARRIERS_INDEX,
  "rich-line incidence" row; W24-lowerbound-judgement). This memo applies them to small **derived
  configurations**: sub-samples of S, points of S on lines of a fixed load, tangent pencils, grids cut out
  by two pencils, and level sets of the pencil-load profile among points outside S. The aim was to find an
  exact counting identity for (1..C)-sets that forces many incidences in such a configuration, enough to
  contradict the upper bound for large p.
* **Answer.** No such identity was found, and the lens divides into four regimes. Each is closed for a
  stated reason.
  1. **S-anchored configurations** (point set ⊂ S, e.g. any sub-sample of S, the points of S on j-lines,
     S∩(union of a few pencils)). These are dead by **Lemma G** (solid). A configuration can violate the
     Stevens–de Zeeuw bound only if its average line carries ≳ m^{3/7} of its m points and its average
     point lies on ≳ n^{3/7} of its n lines. Inside S every line carries ≤ C points, so for m ≥ C^{7/3}
     no violation is possible (Cor. G1). The dual statement kills every configuration whose points lie
     on boundedly many of its lines, e.g. the tangents at ≤ C′ points of S (Cor. G2).
  2. **Dense unanchored configurations** (points outside S against load classes of lines, sizes ≍ p²).
     The relevant bound is the Vinh/expander-mixing bound. It holds verbatim in every projective plane
     of order q (Prop. 4, solid), so it cannot use primality. The exact identities of a (1..C)-set
     (Lemmas 1–2, solid) are linear in pencil statistics. They give line sums, and line sums are exactly
     what mixing already controls.
  3. **Intermediate unanchored configurations** (sizes between the Stevens–de Zeeuw range and ≍ p²). No
     prime-field incidence bound is known there, and Vinh is nontrivial only when mn > q³. This regime is
     closed for lack of a tool, not by Vinh.
  4. **Sparse unanchored configurations** (level sets X of the pencil profile, in the SdZ range: m^{7/8} < n
     < m^{8/7} and m^{−2}n^{13} ≪ p^{15}; in the balanced case m ≍ n this is m ≪ p^{15/11}). These are
     the only place where the bounds could act. Here **no identity constrains how X meets lines**:
     the only exact identities are the linear line sums of Lemma 2, and these say nothing about level
     sets (heuristic). Data: on five non-symmetric (1..C)-sets (p = 31..151) every class sits at the
     random level (median kmax/random = 1.00, max 2.18). The number of lines that are rich enough for
     Lemma G is at most 0.53·m^{7/8} for p ≥ 47, and it decreases with p.
* **Field-agnostic test (data; the inference is heuristic).** The two-graph (1..4)-sets of PG(2,27)
  and PG(2,243) were run through the same pipeline, at q = 3^r with r prime and only the subfield F_3.
  Their load-level classes in the tested size range (m ≤ q^{15/11}; extended at q = 27 to m ≤ q^{8/5} by
  the review, max SdZ ratio 0.62 against 0.90 for a random set) are degenerate: each lies on ≤ 3 lines,
  with n_rich/m^{7/8} ≤ 0.066 at q = 27 and ≤ 0.009 at q = 243. So a field-agnostic "structure step"
  ("(1..C)-set ⇒ a load-level class configuration with super-SdZ incidences") fails formally for C = 4
  at q = 27 and 243, for the class families tested. This is constant-free finite data, and the same
  statistic exceeds 1 on some prime witnesses (up to 1.755, small orbit configurations; §5). Heuristic
  inference: the structure step must itself be prime- or characteristic-sensitive; incidence theory
  cannot be the only place primality enters (compare W30-sumproduct Theorem T, the sum-product analogue).
  At q = 9 the Baer configuration (13 lines of load 4 on the 13 points) is S-anchored and covered by
  Cor. G1 (K = 1.21 < C = 4), so it is a constant-level object. The char-3 obstruction at q = 27 and 243
  is additive, not subplane-like (§5). This matches the finding of W30-sumproduct.
* **Where primality does show up on derived objects, it is not incidence theory.** On dense pencils the
  prime-sensitive fact is Cauchy–Davenport. The load class A = {c : y = x + c has load 4} of the
  two-graph set at q = 27 has |A| = 8 and |A+A| = 9 (a subgroup), i.e. doubling ratio
  |A+A|/(2|A|−1) = 0.6 < 1, so it fails the F_p Cauchy–Davenport bound (impossible in F_p). This is the additive / Rédei lens (repo rows
  W26-construct-redei, the Rédei rows of waves 16–20), not the incidence lens.
* **Missing identity (§7).** A necessary condition (Lemma G) for any argument whose prime-sensitive input
  is SdZ: an identity giving, for some load-definable class X ⊂ PG(2,p)∖S and line set Y in the SdZ range
  (m^{7/8} < n < m^{8/7}, m^{−2}n^{13} ≪ p^{15}), many lines that each contain ≥ |X|^{3/7+δ} points of X,
  with I(X,Y) ≥ ω(1)·(|X||Y|)^{11/15}. It would be sufficient when also m^{−2}n^{13} ≤ p^{15−δ}. The identities available control only full-pencil sums and full-line sums
  (Lemmas 1–2). Selecting a sub-configuration of size p^α loses all of them.

ROUTE TO PROOF: no. Derived configurations with a C-bounded side are killed by Lemma G; dense ones have
only field-agnostic bounds; intermediate ones (between the SdZ range and ≍ p²) have no prime-field
incidence tool. The remaining sparse load-level classes are constrained by no identity, and the two-graph
sets at q = 27, 243 show (as finite data) that the required "rich class" structure step fails in
characteristic 3. So the structure step must itself be prime- or characteristic-sensitive; incidence theory
cannot be the only place primality enters (cf. W30-sumproduct Theorem T).

## 1. Setting and exact identities

S ⊂ PG(2,q) is a **(1..C)-set** if 1 ≤ x_L := |S∩L| ≤ C for every line L. Write s = |S|, t_j = #{L : x_L = j}.
For a point P, the **pencil profile** is ν(P) = (ν_0(P), …, ν_C(P)) with ν_j(P) = #{L ∋ P : x_L = j}
(ν_0 = 0 for a (1..C)-set). τ(P) := ν_1(P) is the number of tangents through P.

**Lemma 1 (pencil identity; solid, standard).** Σ_j ν_j(P) = q+1 and Σ_j (j−1)ν_j(P) = s − q − 1 if P ∉ S,
and = s − 1 if P ∈ S.
*Proof.* The q+1 lines through P partition S∖{P}. ∎

**Lemma 2 (line-sum identity; solid).** For every line L and every j,
Σ_{P∈L} ν_j(P) = t_j + q·[x_L = j].
More generally, for any g, the pencil statistic f(P) = Σ_{M∋P} g(x_M) satisfies
Σ_{P∈L} f(P) = q·g(x_L) + Σ_M g(x_M).
*Proof.* Every line M ≠ L meets L exactly once, and L itself is counted q+1 times. ∎

Lemma 2 is the dual of Lemma 1. Together they are the full content of AAᵀ = qI + J applied to pencil
statistics. They are **linear** in the indicator of S and in functions of the loads.
*Check:* `scripts/checks.py`, columns "line-sum identity" and "pencil identity". All lines, all j, are
exact on the Baer and Hermitian sets (q = 9), the two-graph set (q = 27) and witnesses at
p = 23, 29, 37, 41, 43, 79 (`out/checks.txt`).

Consequence used below: at the centre of the window, s ≈ a·p with 2 < a < C, the identities fix only
averages of order p: Σ_j (j−1)ν_j(P) ≈ (a−1)p. The lower bound on tangents, τ(P) ≥ 2(q+1) − s, is
vacuous for s ≥ 2q+2.

## 2. The incidence toolbox (statements checked against the arXiv abstracts)

* **Stevens–de Zeeuw** (arXiv:1609.06284; abstract checked). m points and n lines in F², with
  m^{7/8} < n < m^{8/7}, satisfy I ≪ m^{11/15} n^{11/15}. In characteristic p this needs m^{−2}n^{13} ≪ p^{15};
  in the balanced case m ≍ n that means m ≪ p^{15/11}. Proof via Rudnev's point–plane bound.
* **Rudnev point–plane** (arXiv:1407.0426; abstract checked). m points and n planes in P³ over F, char p ≠ 2,
  m ≥ n, n = O(p²): I = O(m√n + mk), where k is the maximal number of collinear planes.
* **Bourgain–Katz–Tao** (arXiv:math/0301343; abstract checked). Sum-product in Z/qZ (q prime) for
  q^δ < |A| < q^{1−δ}. The abstract says this is then used to prove a Szemerédi–Trotter type theorem
  (I ≪ N^{3/2−ε}).
* **Cauchy–Schwarz (any plane; solid).** I ≤ m√n + n and I ≤ n√m + m.
  *Proof:* Σ_L c_L(c_L−1) ≤ m(m−1), so I² ≤ n·Σc_L² ≤ n(m² + I).
* **Prop. 4 (Vinh / expander mixing; solid, field-agnostic).** In any projective plane of order q
  (N = q²+q+1 points), for every point set X and line set Y,
  |I(X,Y) − |X||Y|(q+1)/N| ≤ √(q|X||Y|).
  *Proof.* The incidence matrix satisfies AAᵀ = qI + J. Its top singular value is q+1, with the
  all-ones vectors as singular vectors; every other singular value is √q. Decompose 1_X and 1_Y into
  their means plus orthogonal parts and apply Cauchy–Schwarz. ∎
  *Check:* 300 random pairs (outside-point class ν_j = v, line class x_L = j) per set. The maximal
  ratio |deviation|/√(q m n) is 0.35–0.66 on all sets, q = 9 and 27 included (`out/checks.txt`).
  Prop. 4 uses only the axioms of a projective plane. It holds in PG(2,9), PG(2,27), PG(2,243) and in
  every non-Desarguesian plane, so no argument whose only incidence input is Vinh can use primality.

## 3. Lemma G: two-sided richness is necessary (solid)

**Lemma G.** Let X be m points and Y be n lines with I = I(X,Y) ≥ K(mn)^{11/15}, K ≥ 1, I ≥ 2n and I ≥ 2m.
Then the average line richness k = I/n and the average point richness r = I/m satisfy
k ≥ 2^{−8/7} K^{15/7} m^{3/7} and r ≥ 2^{−8/7} K^{15/7} n^{3/7}.
If K ≥ 2 and (m,n) is in the Stevens–de Zeeuw range m^{7/8} < n < m^{8/7}, the hypotheses I ≥ 2n and
I ≥ 2m hold automatically.

*Proof.* Cauchy–Schwarz gives kn = I ≤ m√n + n ≤ m√n + kn/2, so √n ≤ 2m/k. Then
k ≥ K m^{11/15} n^{−4/15} ≥ K m^{11/15} (2m/k)^{−8/15}, i.e. k^{7/15} ≥ 2^{−8/15} K m^{1/5}. This proves the
first bound; the second is the dual. If instead I < 2n, then 2n > K(mn)^{11/15} forces
n > (K/2)^{15/4} m^{11/4} > m^{8/7}, outside the range. The case I < 2m is symmetric. ∎

*Check:* `checks.py` (lemma_g_test), 1358 configurations (X = random sets, the Baer subplane and the
two-graph set; Y = lines with ≥ k points of X, k = 2..4) at q = 9, 27, 31, 37. 0 violations. The
largest ratio (bound/actual) was 0.62.

**Cor. G1 (S-anchored configurations; solid).** If every line of Y contains ≤ C points of X (in
particular whenever X ⊆ S), then (X,Y) never violates the Stevens–de Zeeuw bound with K ≥ C in its
range. (K ≥ C is only sufficient: for any fixed K > 0 the conclusion n ≥ (K/C)^{15/4}m^{11/4} leaves the
range once m ≥ (C/K)^{O(1)}; since the SdZ constant is unknown, the corollary is best read asymptotically.) Indeed Cn ≥ I ≥ K(mn)^{11/15} gives n ≥ (K/C)^{15/4} m^{11/4} > m^{8/7}. The k-rich-line form of SdZ
(L_k ≪ m^{11/4}k^{−15/4} + m/k) is then weaker than the trivial L_k ≤ m(m−1)/(k(k−1)) for every k ≤ C. This
disposes of:
* random sub-samples S′ ⊂ S of any size p^α (|S′∩L| ≤ C). For completeness, the scaling: the
  k-rich lines of S′ number ≈ δ^k Σ_L C(x_L,k) ≍ δ^k p² = |S′|^k p^{2−k}, which is the count for a uniformly
  random set of the same size. Sampling cannot create richness;
* the points of S on lines of a fixed load, S∩(a union of pencils), and every other X ⊆ S.

This extends the BARRIERS_INDEX row "rich-line upper bounds … cannot force a long secant when applied to
S directly" from S to all of its subsets, with a proof.

**Cor. G2 (bounded dual richness; solid).** Dually, if every point of X lies on ≤ C′ lines of Y, there is
no violation for K ≥ C′. For pencils the centres must be treated separately: the centre of a pencil lies on
*all* lines of Y, so either exclude the ≤ C′ centres from X, or use I ≤ C′(m + n); the conclusion survives
asymptotically. This disposes of:
* the tangent lines at a point Q ∈ S (a pencil: C′ = 1), and the tangents at ≤ C′ points of S;
* every line set inside a bounded number of pencils.

So any useful derived configuration has **points outside S** and a **line class with unbounded dual
richness**. Moreover its lines must carry ≳ m^{3/7} of its points and its points must lie on ≳ n^{3/7} of
its lines.

## 4. Unanchored configurations

### 4.1 Dense regime (sizes ≍ p²): field-agnostic (solid)

The natural unanchored configurations are X = all points outside S (or a class ν_j = v of positive
density) against Y = the lines of load j. They have m, n ≍ p², beyond the SdZ range, and the only bound is
Prop. 4. The identities of Lemmas 1–2 are exactly line and pencil sums. They give
I(X,Y) = Σ_{P∈X} ν_j(P), which Prop. 4 places within √(q m n) of its mean in every plane of order q. A
contradiction would need an identity-forced deviation larger than the spectral error. Spectrally that
cannot happen, because AAᵀ = qI + J (this agrees with the BARRIERS row "spectral/Fourier data add
nothing").

### 4.2 Grids from two or three pencils (the "intersection points of 2-secants inside a pencil")

Take P₁, P₂ ∉ S and let A_i be the set of j-lines through P_i (in the chart where P₁, P₂ are at
infinity, these are x = a, a ∈ A, and y = b, b ∈ B). The grid A × B has |A||B| ≍ p² points, which is
beyond the SdZ range. A third pencil (P₃ on P₁P₂, lines x + y = c) cuts it in #{a + b = c} points, an
additive-energy count of the dense sets A, B, A₃ ⊂ F_p. Two consequences:
* Incidence bounds do not act on dense grids. Pigeonholing down to p^{α/2} × p^{α/2} sub-grids selects
  arbitrary subsets of the pencils, and Lemmas 1–2 say nothing about subsets of a pencil. Only the
  whole-pencil sums are fixed (heuristic, but see §4.3).
* The prime-sensitive input on dense pencil sets is **Cauchy–Davenport**, |A+B| ≥ min(p, |A|+|B|−1). The
  known (1..4)-sets in characteristic 3 fail the F_p bound (the F_q analogue fails). `checks.py` reports the minimal doubling
  |A+A|/(2|A|−1) over the affine pencils (directions m, loads j) of the chart z = 0:
  * 0.600 for Baer at q = 9 (A = F₃);
  * 0.600 for the two-graph set at q = 27 (|A| = 8, A+A an F₃-subspace of size 9);
  * ≥ 1.000 at every prime witness, as the theorem requires.

  This is the additive lens (W30-sumproduct; W26-construct-redei; the Rédei rows of waves 16–20), not a
  new route.

### 4.3 Sparse regime: load-level classes (heuristic + data)

The only configurations left are level sets X = {P ∉ S : ν(P) = v} (fine) or {P ∉ S : ν_j(P) = v} (coarse),
and their duals (line classes by load and by Σ_{Q∈S∩L} τ(Q)), in the SdZ range (balanced case |X| ≤ p^{15/11}).

*Heuristic H1.* By Lemma 1 the fine profile has C−2 free coordinates, each fluctuating on scale √p. So a
generic set has about p^{(C−2)/2} profiles, with classes of size about p^{2−(C−2)/2}. For C ≥ 6 almost all
classes are singletons.
*Data.* On the non-symmetric sets of §6 the fine classes are indeed mostly singletons: for
p = 31, 47, 61, 101, 151 the median class size is 1 and the largest is 11, 6, 5, 4, 3
(`scripts/profile_sizes.py`-type count, printed in §6). On the group-invariant witnesses of the repo
(Singer, Klein, torus) the classes are unions of orbits, with sizes 60 and 216 at p = 101 and 139, so H1
does not apply to them.

*Heuristic H2 (no identity constrains level sets).* Lemma 2 gives the only linear line identities for
pencil statistics that were found. A level set {ν = v} is a nonlinear function of the profile. No exact
identity was found that bounds |X ∩ L| from below for many L, and the per-line second moments
Σ_{P∈L} ν_j(P)(ν_j(P)−1) are not fixed by the identities: only their sum over all L is fixed, and it equals
(q+1)·Σ_P ν_j(P)(ν_j(P)−1). Concentration of a class on many lines is therefore not forced by anything
known.

## 5. Field-agnostic test at q = 9, 27, 243 (data; solid logic)

`scripts/classes.py` computes, for every class X (coarse and fine; outside points, inside points, and line
classes) with 8 ≤ |X| ≤ q^{15/11}:
* m = |X|;
* kmax = max_L |X∩L|;
* T3 = number of collinear triples;
* n_rich = #{L : |X∩L| ≥ max(3, ⌈m^{3/7}⌉)};
* the ratio I_rich/(m·n_rich)^{11/15} on those rich lines.

All are compared with the same statistics on uniformly random m-subsets of the same ambient set
(4 samples).

| set | q | C | classes in range | max n_rich/m^{7/8} | classes in SdZ balanced range | comment |
|---|---|---|---|---|---|---|
| Baer subplane | 9 | 4 | 2 | 1.378 | 2 | the 13 Baer lines (load 4) on the 13 points: S-anchored, covered by Cor. G1 (K = 1.21 < 4) |
| Hermitian unital | 9 | 4 | 0 | – | 0 | no class with 8 ≤ m ≤ q^{15/11} = 20 |
| two-graph | 27 | 4 | 16 | 0.066 | 0 | rich classes are collinear: 26 points on one line (kmax/random = 5.5); ≤ 3 rich lines per class |
| two-graph | 243 | 4 | 16 | 0.009 | 0 | the same: kmax = 242 on 1–2 lines; nothing in the balanced range |

**Proposition 5 (data; the inference is heuristic).** Let Φ_C be the statement: "every (1..C)-set S in a
Desarguesian plane PG(2,q) has a coarse or fine load-level class X (§4.3), in the SdZ size range, whose rich
lines number > |X|^{7/8}." Then Φ_4 fails at q = 27 and at q = 243 (two-graph sets), for the coarse and
fine profiles and the line classes tested. Caveats:
* Φ_C is a constant-free finite statement: its threshold (n_rich > m^{7/8} with k₀ = ⌈m^{3/7}⌉) is a
  normalised necessary condition from Lemma G with K = 1, the constant 2^{−8/7} dropped. A random set reaches
  SdZ ratio ≈ 0.9 at these sizes, so "false at q = 27" says little about an asymptotic structure step, and
  the trend q = 27 → 243 (0.066 → 0.009) is weak evidence.
* Φ_C as written holds formally at prime witnesses p = 29, 37, 41, 43, 53, 101, 139 (n_rich/m^{7/8} up to
  1.755, SdZ ratio up to 1.16; `out/classes_all.txt`, §6). These are small group-orbit configurations
  (m ≤ 65, k₀ ≤ C), so they do not count as a growing phenomenon; but the statistic separates the tested
  prime witnesses from char 3 in the direction opposite to vacuity.
* The q = 243 test used m ≤ q^{15/11}; q = 27 was re-checked by the review to m ≤ q^{8/5} with all k ≥ 2
  (max SdZ ratio 0.62, against 0.90 for a random 3q-set at p = 31).
Heuristic inference: any proof of a statement of the form Φ_C must use a property that fails in PG(2,3^r)
for odd r (primality, or at least large characteristic). The structure step must itself be prime- or
characteristic-sensitive, so incidence theory cannot be the only place primality enters; a prime-sensitive
structure step combined with SdZ is not excluded. This is the incidence analogue of W30-sumproduct
Theorem T.

*Remark (heuristic).* For r prime, F_{3^r} has no subfield other than F₃. One expects a
Bourgain–Katz–Tao-type bound I ≪ N^{3/2−ε} for N ≤ q^{2−δ} to hold there too: the BKT reduction from
sum-product to incidences is algebraic, and sum-product holds in F_{3^r}, r prime, by W30-sumproduct
Theorem T / Tao 2009. This extension was not checked in a primary source. If it holds, any argument whose
only prime-sensitive input is such a qualitative ε-gain incidence bound would also prove c(PG(2,3^r)) > 4,
which is false; only the specific SdZ exponent
and range (whose proof needs n = O(p²) with p the characteristic, through Rudnev) could separate p
from 3^r.

The q = 9 Baer configuration (a (13₄) configuration with SdZ ratio 1.21, against a random baseline of 2.25
rich lines) is S-anchored: its rich points are the points of S. Cor. G1 applies with K = 1.21 < C = 4, so it
is a constant-level object, not an instance of the sparse unanchored regime and not evidence for it. The
cap-4 sets at q = 3^r, r ≥ 3, are additive, not subplanes.

## 6. Data at primes

Non-symmetric (1..C)-sets were built by plain local search (`scripts/anneal.py`; no group imposed; all
lines verified in [1, C]; files `out/anneal_p*_C*.txt`). Results for these and for repo witnesses:

| set | p | C | s | classes | median kmax/rand | max kmax/rand | max n_rich/m^{7/8} | in balanced range |
|---|---|---|---|---|---|---|---|---|
| anneal | 31 | 6 | 93 | 109 | 1.00 | 1.41 | 1.023 | 1 (m = 12, k₀ = 4 ≤ C) |
| anneal | 47 | 7 | 161 | 163 | 1.00 | 1.41 | 0.682 | 0 |
| anneal | 61 | 7 | 209 | 197 | 1.00 | 2.18 | 0.491 | 0 |
| anneal | 101 | 8 | 385 | 304 | 1.00 | 2.00 | 0.533 | 0 |
| anneal | 151 | 9 | 644 | 401 | 1.00 | 1.60 | 0.324 | 0 |
| p23 Singer-orbit | 23 | 5 | 56 | 63 | 0.80 | 1.07 | 0.975 | 0 |
| p29 Singer-orbit | 29 | 5 | 78 | 122 | 0.62 | 1.00 | 1.581 | 3 |
| p37 w2 | 37 | 5 | 77 | 42 | 0.79 | 1.00 | 1.463 | 8 |
| p41 sweep (symmetric) | 41 | 5 | 99 | 87 | 0.91 | 2.67 | 1.061 | 3 |
| p43 Klein | 43 | 5 | 101 | 52 | 0.80 | 1.27 | 1.463 | 7 |
| p53 w2 | 53 | 6 | 168 | 239 | 0.75 | 1.41 | 1.463 | 5 |
| p79 Singer | 79 | 6 | 301 | 12 | 0.50 | 0.51 | 0.0 | 0 |
| p101 sweep (classes = orbits of size 60) | 101 | 7 | 327 | 408 | 0.78 | 2.00 | 1.326 | 1 |
| p139 sweep (classes = orbits of size 216) | 139 | 7 | 453 | 233 | 0.86 | 3.51 | 1.755 | 17 |
| p149 torus | 149 | 7 | 595 | 84 | 0.51 | 12.6 | 0.014 | 0 (the 12.6 is a class on the 3 triangle sides) |

Every class that reaches the balanced range has m ≤ 65 and threshold k₀ = max(3, ⌈m^{3/7}⌉) ≤ 6 ≤ C. These
are small group-orbit configurations, e.g. 21 points and 21 lines with 4 points per line at p = 37, 43, 53
(order-21 symmetry). They sit at SdZ ratio 0.75–1.16, and they are not a growing phenomenon: on the
non-symmetric sets the maximum of n_rich/m^{7/8} falls from 1.02 (p = 31) to 0.32 (p = 151). The
statistics are asymptotic and p ≤ 151 is small, so this is evidence about the absence of a mechanism, not
a test of any bound. Note (Prop. 5 caveat): on these prime witnesses the Φ_C statistic n_rich/m^{7/8}
exceeds 1 (p = 29..139, up to 1.755) through such small orbit configurations.

## 7. The missing identity

The following condition is necessary (Lemma G) for any argument whose prime-sensitive input is SdZ, and
sufficient when also m^{−2}n^{13} ≤ p^{15−δ}. (It is not an "if and only if": other prime-field tools, such
as Rudnev point–plane bounds on 3-D configurations or BKT-type bounds, are not covered.)

> **(MI)** There are δ > 0 and, for every (1..C)-set S of PG(2,p), p large, a point set X and a line set
> Y, each definable from the loads of S, with m = |X|, n = |Y|, m^{7/8} < n < m^{8/7},
> m^{−2}n^{13} ≤ p^{15−δ} (balanced case: m ≤ p^{15/11−δ}) and I(X,Y) ≥ p^δ·(mn)^{11/15}. In particular X ∩ S = ∅ up to O(1) points, Y has unbounded dual richness,
> and Y contains ≳ |X|^{8/7−O(δ)} lines carrying ≥ |X|^{3/7+Ω(δ)} points of X each.

What the identities give: Lemma 1 (full pencils), Lemma 2 (full lines), and the two moments. All are linear
in pencil statistics and control only sums over complete pencils or complete lines, i.e. sizes ≥ p. No
identity of a (1..C)-set controls a proper sub-pencil or a sub-range of a line, and (MI) needs control at
scale p^{α}, α < 1, on both sides. Proposition 5 (data) shows moreover that (MI), stated for load-level
classes, fails for the two-graph (1..4)-sets at q = 27 and 243. So the identity that would give (MI) cannot be
characteristic-free (heuristic): the structure step must itself be prime- or characteristic-sensitive, and
incidence theory cannot be the only place primality enters.

## 8. Claims and labels

| claim | label |
|---|---|
| Lemma 1, Lemma 2 (pencil and line-sum identities) | solid (checked exactly on 9 sets, q = 9, 27 included) |
| Prop. 4 (Vinh/mixing, any projective plane) | solid (checked, max ratio 0.66) |
| Lemma G, Cor. G1, Cor. G2 | solid (elementary; 0 violations in 1358 configurations) |
| Sub-samples of S have random-level rich-line counts | solid (exact expectation computation) |
| Dense grids reduce to additive counts; the char-3 sets fail the F_p Cauchy–Davenport bound on pencil classes | solid (doubling 0.6 at q = 9, 27) |
| H1 (profile-class sizes ≈ p^{2−(C−2)/2}) | heuristic; consistent with the non-symmetric sets; false for group-invariant witnesses |
| H2 (no identity constrains level sets on lines) | heuristic |
| Prop. 5 (field-agnostic structure step fails at q = 27, 243 for load-level classes) | data (finite, constant-free; holds formally at prime witnesses p = 29..139 via small orbit configurations); the inference "structure step must be prime-sensitive" is heuristic; other derived families not excluded |
| Intermediate unanchored configurations (between the SdZ range and ≍ p²) | closed for lack of a prime-field tool (not by Vinh) |
| BKT-type bound in F_{3^r}, r prime | heuristic, not verified in a primary source |
| Non-symmetric (1..C)-sets at p ≤ 151 have random-level classes | data |
| ROUTE TO PROOF | no |

Novelty: the regime split repeats W30-sumproduct §5 (Theorem T and the scale gap) for incidences. The new
content is Lemma G with Cor. G1/G2, which upgrades the BARRIERS rich-line row from heuristic to proved for all
subsets of S, and the data substitute (Prop. 5) for the missing char-3 transfer of SdZ (unlike sum-product,
Tao 2009, SdZ has no known char-3 version, so the transfer is not automatic). Lemma G is elementary (Cauchy–
Schwarz plus the form of the SdZ bound) and was not found in the literature read. Prop. 4 is standard
(expander mixing / Vinh); Lemmas 1–2 are standard.

## 9. Scripts and reproduction

All runs used one core at nice 19; total compute was under 3 minutes. Run from `scripts/`:

* `plane.py`: GF(p) and GF(3^r) (r ≤ 5), PG(2,q) line→point lists, witness reader, Baer/Hermitian/two-graph
  constructions. `python3 plane.py` self-tests the incidence (q = 7, 9, 27) and the loads of the
  constructions.
* `classes.py <label> <q> <witness|baer|herm|twograph> [--fine]`: the class statistics of §§5–6
  (`out/classes_all.txt`, `out/classes_tg243.txt`, `out/classes_anneal.txt`). Example:
  `python3 classes.py p23 23 ../../2026-12-10_wave9_construct_triangle/W9-construct/wit/p23_K5_draft.txt --fine`.
* `checks.py`: Lemmas 1–2, Prop. 4, Cor. G1 on half of S, Cauchy–Davenport doubling on pencils, and the
  Lemma G test (`out/checks.txt`). By default it reads repo witnesses relative to `../../../..`.
* `profile_sizes.py`: heuristic H1 on the repo witnesses and the two-graph sets (`out/profile_sizes.txt`).
* `anneal.py p C seed steps`: plain local search for non-symmetric (1..C)-sets. Seed 1 found
  (31,6), (47,7), (61,7), (101,8), (151,9) within 14,000 steps. It failed (cost > 0 after 400,000 steps)
  at (31,5), (61,6), (101,7), (151,7) and (199,8); these failures are not evidence.

Fine-profile class sizes on the non-symmetric sets (§4.3):
p = 31: 448 profiles for 900 outside points; p = 47: 1686/2096; p = 61: 2959/3574; p = 101: 9625/9918;
p = 151: 22224/22309.

## 10. TRIED_LOG entry draft

```
### W30-incidence — Prime-field incidence bounds (Stevens–de Zeeuw, Vinh, Rudnev) on derived configurations
- **Wave / dir:** wave 30, 2026-12-12_wave30_incidence (memo.md; scripts/plane.py, classes.py, checks.py, profile_sizes.py, anneal.py; out/)
- **Direction:** NO (lower bound) / barrier
- **Method & exact parameters:** Derived configurations of a (1..C)-set S at sizes p^α where SdZ is nontrivial: sub-samples of S, points of S on j-lines, tangent pencils, two- and three-pencil grids, and load-level classes (coarse ν_j = v, fine full pencil profile ν, line classes (x_L, Σ_{Q∈S∩L} τ(Q))). Identities: Lemma 1 (pencil), Lemma 2 (line sum Σ_{P∈L} ν_j(P) = t_j + q[x_L = j]). Lemma G: an SdZ violation (I ≥ K(mn)^{11/15}, m^{7/8} < n < m^{8/7}) needs average line richness ≥ 2^{−8/7}K^{15/7}m^{3/7} and average point richness ≥ 2^{−8/7}K^{15/7}n^{3/7} (Cauchy–Schwarz). Prop. 4: Vinh = expander mixing, valid in every plane of order q. For every class with 8 ≤ m ≤ q^{15/11} (SdZ balanced case; true SdZ condition m^{−2}n^{13} ≪ p^{15}, m^{7/8} < n < m^{8/7}): kmax, collinear triples, n_rich (lines with ≥ max(3, ⌈m^{3/7}⌉) points), SdZ ratio, against 4 random m-subsets. Sets: Baer and Hermitian (q = 9), two-graph (q = 27, 243), repo witnesses p = 23..149 (mostly group-invariant), non-symmetric local-search sets (31,6), (47,7), (61,7), (101,8), (151,9). Cauchy–Davenport doubling of pencil load classes. 1 core, nice 19, under 3 CPU-min.
- **Outcome:** Solid: Lemmas 1–2 (exact on 9 sets), Prop. 4 (max ratio 0.66), Lemma G with Cor. G1 (X ⊆ S, or any C-bounded line side, never violates SdZ for K ≥ C: covers all sub-samples and subsets of S) and Cor. G2 (tangent pencils, boundedly many pencils); 0/1358 violations in tests. Dense configurations are governed by mixing (field-agnostic). Grids reduce to additive counts; primality there is Cauchy–Davenport (char-3 sets fail the F_p bound, doubling 0.6 at q = 9, 27: A+A a subgroup), which is the additive/Rédei lens. Intermediate unanchored configurations (between the SdZ range and ≍ p²): no prime-field incidence tool (closed for lack of a tool, not by Vinh). Sparse load-level classes: no identity constrains them (heuristic). Data: non-symmetric sets at random level (median kmax/rand 1.00, max 2.18; max n_rich/m^{7/8} falls from 1.02 at p = 31 to 0.32 at p = 151); group-invariant witnesses show only small orbit configurations (e.g. 21 points/21 lines, 4 per line; m ≤ 65, k₀ ≤ C). Prop. 5 (DATA, finite and constant-free): the field-agnostic structure step "a load-level class with > m^{7/8} rich lines" fails for the two-graph (1..4)-sets at q = 27 (max n_rich/m^{7/8} = 0.066; review extended to m ≤ q^{8/5}, max SdZ ratio 0.62 vs 0.90 random) and q = 243 (0.009); their rich classes are collinear; the same statistic exceeds 1 (up to 1.755) on prime witnesses p = 29..139 via small orbit configurations. Heuristic inference: the structure step must itself be prime- or characteristic-sensitive; incidence theory cannot be the only place primality enters (cf. W30-sumproduct Theorem T). The q = 9 Baer configuration is S-anchored, covered by Cor. G1 (K = 1.21 < 4). (MI) restated: necessary (Lemma G) for any argument whose prime-sensitive input is SdZ; sufficient when also m^{−2}n^{13} ≤ p^{15−δ} (not "iff"). Novelty: the regime split repeats W30-sumproduct §5 for incidences; new are Lemma G with Cor. G1/G2 (upgrading the BARRIERS rich-line row from heuristic to proved for all subsets of S; elementary) and Prop. 5 as a data substitute for the missing char-3 SdZ transfer. ROUTE TO PROOF: no.
- **Why it stopped:** barrier. One-sided configurations die by Lemma G; dense ones have only field-agnostic mixing; intermediate ones have no prime-field tool; sparse load-level classes are constrained by no identity, and the needed concentration fails in char 3 (Prop. 5, data).
- **Untried variants:** derived families beyond load-level classes (e.g. classes defined by second-order data such as loads of the lines PQ for Q in a fixed tangent set, or intersection patterns of two classes), run through the same Prop. 5 test at q = 27, 243 first; checking whether the BKT incidence theorem holds in F_{3^r}, r prime, in a primary source (if it does, the qualitative ε-gain version is refuted by the two-graph family); point–plane (Rudnev) configurations in F_p³ built from triples of pencils, which reduce to additive energy (W30-sumproduct) and were not computed separately.
```
