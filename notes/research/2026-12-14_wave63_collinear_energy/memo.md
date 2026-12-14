# Wave 63 — collinear_energy: can a prime-field incidence theorem force grid closure at n ≍ p?

Date: 2026-12-14. Track key: `collinear_energy`. Direction: NO only (c(PG(2,p)) → ∞ over primes).
Status: research memo, not yet adversarially reviewed. Labels: PROVED / SKETCH / HEURISTIC / NUMERICAL / FALSE.
Literature anchor (required in every memo): S. Asgarli, D. Ghioca, C. H. Yip, arXiv:2510.15332, Des. Codes Cryptogr.
94 (2026) 217. Unions of a bounded number of bounded-degree curves never block PG(2,q) for q large, while about
c_d log q curves of degree d can. The near-Steiner residuals discussed here are the "complement of a cubic" side of
that picture. Nothing below adds a blocking statement to AGY.

Inputs read: HANDOFF.md; TRIED_LOG entries W4-fp-greentao, W4-steiner, W5-medial, W11-green68, W30-incidence,
W31-ultra-approx, W44-sg-core-bounded-kelly, W62-es-triples (memo §2 literature status); BARRIERS_INDEX (incidence
rows); wave-63 sibling memos `2026-12-14_wave63_grid_truth` and `2026-12-14_wave63_review_grid`; the external notes
(research/alteration, fc1a5e3) `grid_dispersion.md` and `cubic_gap.md` (read only, not modified).

## 0. Question and answer

**Question.** The external notes prove (SKETCH, reviewed GAP_FIXABLE in `wave63_review_grid`) that a *dispersed*
cap-C set U ⊂ PG(2,p) has o(n⁴) closed 3×3 grids (GD). A NO argument along the W4/W5 line would need the converse
lower bound: a near-Steiner set (all but O(n) pairs of U on a 3-point line) of size n ≍ p has ≥ δn⁴ closed grids.
Can a prime-field incidence theorem (Stevens–de Zeeuw, Rudnev point–plane), the Bays–Breuillard form of
Elekes–Szabó, or Tao's algebraic regularity lemma supply that lower bound at n ≍ p, where U has density ≍ 1/p in
the plane?

**Answer: no.** No theorem of these four kinds can force grid closure at n ≍ p. The obstacles are exact and
are listed in the table below. Three of them are independent of any exponent: the direction of the inequality
(§3), the saturation of the field-agnostic bound (§2), and the char-0 transfer (§5). The ranges in §4 make it
quantitative. **ROUTE TO PROOF: no.**

| # | statement | label |
|---|---|---|
| 1 | **Pinned counts.** For an exact planar STS (D = 0, cap 3) every incidence count of order ≤ 2 between U, the block set L₃ and the off-U points is a function of n alone. This covers \|L₃\|, the degrees, I(U,L₃), the concurrences in U, and Σ_{v∉U} k_v(k_v−1). For a near-STS these counts are pinned up to O(Dn). Grid closure is not a function of these counts: the planar STS(19) ⊂ PG(2,11) has n·κ = 1.30, while U = {(x,x³)} ⊂ PG(2,27) has n·κ = 27 | PROVED (identities) + NUMERICAL (closure values) |
| 2 | **Cauchy–Schwarz saturation.** Every near-STS satisfies I(U,L₃)/(n√\|L₃\| + \|L₃\|) → (1/2)/(1/√6 + 1/6) = 0.8697. Cubic subgroup and coset systems exist at primes for many n ≤ p + 1 + 2√p. So no incidence bound with a power saving over n² can hold at (m, N) = (n, n²/6), and the field-agnostic bound is already sharp up to a factor of 1.15 | PROVED |
| 3 | **SdZ is weaker than Cauchy–Schwarz on (U, L₃), at every n.** N = n²/6 > m^{8/7} is outside the balanced range. There m√N + N < m^{11/15}N^{11/15}. Separately, the char-p hypothesis m^{−2}N^{13} ≪ p^{15} needs n ≤ 6^{13/24} p^{5/8} ≈ 2.64 p^{5/8}. At n ≍ p the overshoot is 3/8 in the exponent of p | PROVED (arithmetic on the cited statement) |
| 4 | **Rudnev at the dense edge.** Every family derived from U by one join has size ≍ n² ≍ p². There Rudnev's bound m√n (n = O(p²) planes) is at least the random count mn/p, by the factor p/√n ≥ 1. With n² ≍ p² planes it gains only O(1). A lift whose points are indexed by a-tuples of U needs n ≪ p^{2/a}: a = 2 gives the edge n ≍ p, a = 3 gives p^{2/3}, a = 4 (a grid's four free points) gives p^{1/2} | PROVED (for the stated lift sizes) / HEURISTIC (that every closure lift has a ≥ 2) |
| 5 | **Vinh is borderline and field-agnostic.** For (U, L₃) the expander-mixing error over the main term is √(6p³/n³) = √6 at n = p. Measured normalised deviations are 0.65–0.81 for all classes, including q = 27 | PROVED + NUMERICAL |
| 6 | **Elekes–Szabó / Bays–Breuillard exponent gap.** Collinearity V ⊂ (P²)³ has dim 5, so the "no power saving" hypothesis on n = N² points in coarse general position is ≳ n^{5/2−η} collinear triples. A cap-C set has ≤ C²n²/6. Gap: n^{1/2}. The 3×3 grid variety (dim 12 in (P²)⁹) has threshold n^{6−η}, against ≤ n⁴ grids. Gap: n². BB is a char-0 theorem. In positive characteristic, ES-type results are known only for n ≤ p^c with c < 1, or over function fields (Bays–Martin, as recorded in W62) | PROVED (exponents) / literature as recorded |
| 7 | **Tao's algebraic regularity lemma: density gap p^{3/4}.** For arbitrary (non-definable) A ⊂ V(F_p) the regularity error is O(p^{−1/4})\|V\|\|W\|. For points × lines this needs \|U\|\|L′\| ≫ p^{15/4}. A cap-C set has \|U\| ≤ C(p+1) and \|L′\| ≤ p² + p + 1, so the product is ≤ (C+o(1))p³, short by p^{3/4}. Definable sets of bounded complexity are bounded unions of curves (the AGY / curve_sieve class): circular | PROVED (given the cited error term) |
| 8 | **Direction barrier.** Closure G ≥ δn⁴ sits a factor n above the pseudo-random level (n·κ ≈ 1). Incidence theorems are upper bounds. By GD, "closure is forced" is equivalent to "no dispersed near-STS exists" (grid_truth §2). An incidence route therefore has to find an incidence *excess* in a hypothetical dispersed near-STS. The first non-pinned derived moments (R3, R4 below) show no excess on closed systems (cubics, q = 27) over unclosed ones (annealed near-STS, STS(19), random) | PROVED (logic, given GD) + NUMERICAL |
| 9 | **Small-set theorems transfer to C.** A closure theorem valid for all primes p and all near-STS with n ≤ p^c (the only regime where SdZ or Rudnev could add content) implies the uniform complex statement "planar near-STS in CP² with D ≤ Kn have ≥ δn⁴ grids". That statement is open: over R it follows from Green–Tao (Melchior), and over C it is of the Urzúa Q3 / bounded-rich SG type (W44, W4 Prop A). Melchior itself is false at primes: STS(19) ⊂ PG(2,11) has t₂ = 0 | PROVED (standard spreading-out; method a REPEAT of W28-p3-char0 / W44) |
| 10 | **q = 27.** Every statement whose only inputs are the counts in rows 1, 2, 5 holds for U = {(x,x³)} ⊂ PG(2,27), an exact STS(27) with full closure (G = q⁴ − O(q³)). The numbers are almost the same as for prime cubics (CS 0.858, Vinh 0.802). SdZ and Rudnev are vacuous there (range n ≪ 3^c). So an incidence route fails at q = 27 by never applying, not by giving a wrong conclusion. Its prime-sensitive input would be the range hypothesis, which is out of reach at n ≍ p (rows 3, 4) | PROVED + NUMERICAL |

## 1. Objects

U ⊂ PG(2,p), |U| = n, at most C points on a line. The blocks are L₃ = lines meeting U in exactly 3 points, and
D is the number of pairs of U on no block. U is a near-STS if D = O(n). F(x,y) is the third point of the block
through x and y. A 2-row partial grid is (x,y,z,w) with a = F(x,y), b = F(z,w), c = F(x,z), d = F(y,w) all
defined, the 8 entries distinct, and e₁ = F(a,b), e₂ = F(c,d) defined. It is closed if e₁ = e₂ (the 9th entry,
distinct from the other 8). κ = closed/tot. n·κ ≈ 1 is the random rate, and n·κ = n holds for cubics (cosets
x + H with 3x ∈ H). Closure ⇔ the W5 medial law (x·y)·(z·w) = (x·z)·(y·w) at that quadruple. For a cubic it is
Cayley–Bacharach for the two cubics "three rows" and "three columns".

Closure in incidence language: (x,y,z,w) closes iff the point AB ∩ C′D (row-3 line ∩ column-3 line) lies in U and
is the third point of both. G is therefore a *matched* incidence count: each quadruple prescribes one point and one
line. It is not a Cartesian count I(P,L) = Σ_{P,ℓ} 1[P ∈ ℓ]. Point–line and point–plane theorems bound only
Cartesian counts, possibly weighted.

## 2. Pinned counts and saturation (rows 1–2)

**Prop 1 (PROVED).** Let U be an exact STS in a projective plane of order q (D = 0, cap 3). Write N₃ = |L₃| and
k_v = #{blocks through v} for v ∉ U. Then N₃ = n(n−1)/6, every u ∈ U lies on (n−1)/2 blocks, I(U,L₃) = n(n−1)/2,
and the ordered pairs of distinct blocks meeting in U number conc = n(n−1)(n−3)/4. Since two distinct lines meet in
exactly one point, Σ_{v∉U} k_v(k_v−1) = N₃(N₃−1) − conc, and Σ_{v∉U} k_v = N₃(q+1−3). All of these depend on
(n, q) only. For a near-STS each count moves by O(Dn).
*Proof.* Pair counting, plus the line-intersection axiom. The identity Σ k(k−1) + conc = N₃(N₃−1) is asserted
in `scripts/dual_moments.py` on every set run. ∎

So any argument whose inputs are order-≤2 incidence counts of (U, L₃, off-U points) cannot tell a medial system
from a non-medial one. The two exact planar systems in hand show both behaviours: STS(19) ⊂ PG(2,11) has
n·κ = 1.30, and {(x,x³)} ⊂ PG(2,27) has n·κ = 27 (§6).

**Prop 2 (PROVED).** For a near-STS, I = 3N₃ = n²/2 − O(n) and N₃ = n²/6 − O(n). So
I/(n√N₃ + N₃) → 0.8697. Cauchy–Schwarz (I ≤ m√N + N, valid in every plane) is therefore sharp up to a factor of
1.15. Cubic near-STS exist at primes: E(F_p), or a subgroup/coset of order n of an elliptic curve whose group order
is divisible by n. For n | #E with #E in the Hasse interval, every valid incidence bound B(n, n²/6) in PG(2,p)
satisfies B ≥ n²/2 − O(n). ∎
Measured CS ratios: 0.77–0.86 on all 26 sets (cubic 0.80–0.86, annealed 0.73–0.80, STS(19) 0.853, q = 27 0.858).

Consequence: (U, L₃) has no room for any incidence theorem. W30-incidence Lemma G (S-anchored configurations never
violate SdZ) is the same phenomenon on the point side. Prop 2 is the line-side statement in the near-Steiner case.

## 3. Direction barrier (row 8)

Closed grids are a lower-bound target, and incidence theorems give upper bounds. By GD (dispersed ⇒ o(n⁴) grids)
the statement "near-Steiner ⇒ G ≥ δn⁴" is equivalent to "no dispersed near-STS with n ≍ p". This is
PROVED given GD in `wave63_grid_truth` §2.3. An incidence proof of it must exhibit, in a hypothetical dispersed
near-STS, a derived configuration whose incidences exceed a valid bound. Three facts make that implausible
(HEURISTIC, supported by NUMERICAL):

* the order-≤2 counts are pinned (Prop 1) and equal those of closed systems;
* the closed systems are the structured ones (cubic, char 3). Structure raises incidences, not lowers them, yet
  they satisfy every valid bound by definition;
* the first free derived moments do not separate the classes. For v off U, R3 = Σ k(k−1)(k−2)/(#off·λ³) and R4
  are the normalised third and fourth factorial moments of the dual pencil loads. They are exactly the
  "derived point–line energies" an SdZ/Rudnev bound would control. At matched λ they agree across cubic,
  annealed, STS(19), char-3 and random sets, and the cubics are *not* higher (table §6). Example: λ ≈ 4–5 gives
  R3 = 0.55 (E, p = 23), 0.62–0.67 (annealed p = 37, 43), 0.46 (STS19), 0.50 (q = 27).

A pseudo-random sparse incidence structure predicts n·κ ≈ 1 (sparse counting heuristic). Closure is an anomaly
above that level. Only an *inverse* theorem can produce it: extremal count ⇒ structure. The only extremality a
near-STS has is the CS/pair-count equality (Prop 2), which is field-agnostic and shared by the q = 27 system. Over R
the inverse step is Green–Tao, through Melchior's inequality t₂ ≥ 3 + Σ_{k≥4}(k−3)t_k (topological). Melchior is
FALSE over F_p at n > p: the exact STS(19) ⊂ PG(2,11) has t₂ = 0 (W4 data, re-checked: D = 0, cap 3, 57 blocks).

## 4. Exact ranges (rows 3–7)

Statements of the tools are as recorded and abstract-checked in W30-incidence §2 and W62-es-triples §2. They were
not re-read here.

**Stevens–de Zeeuw** (arXiv:1609.06284). For m points and N lines in F_p², with m^{7/8} < N < m^{8/7} and
m^{−2}N^{13} ≪ p^{15}: I ≪ m^{11/15}N^{11/15}.
* (U, L₃): m = n, N = n²/6. Unbalanced for n ≥ 9 or so (n²/6 > n^{8/7}). In the regime N > m^{8/7},
  m√N < m^{11/15}N^{11/15} ⇔ N > m^{8/7}, so Cauchy–Schwarz is stronger. **SdZ adds nothing on (U, L₃) at any n.**
  The char-p hypothesis would read n^{24} ≤ 6^{13}p^{15}, i.e. n ≤ 2.64·p^{5/8}. At n = p the measured exponent
  (13 log N − 2 log n)/(15 log p) is 1.03–1.30 (it tends to 8/5), so the hypothesis fails (PROVED).
* Balanced sub-configurations of size ≍ n are either U-anchored (W30 Lemma G: never violated for K ≥ C) or built
  from L₃ and off-U points. Those have size ≍ p² > p^{15/11}, outside the range by the exponent 7/11 (PROVED).

**Rudnev point–plane** (arXiv:1407.0426). m points, n ≤ m planes in F³, n = O(p²): I ≪ m√n + km.
* The random count of a dense family is mn/p. The ratio (bound)/(random) is p/√n. A gain of a factor K needs
  n ≤ p²/K². Families obtained from U by one join (lines of L₃, their dual points, intersection points) have size
  ≍ n² ≍ p²·(n/p)². The measured dual density N₃/(p²+p+1) is 0.09–0.26 at n ≈ p. So at n ≍ p **the gain is
  O(1): this is exactly the edge of Rudnev's range** (PROVED for these sizes).
* Lifts indexed by a-tuples of U (energy-type lifts as in SdZ or Aksoy-Yazici–Murphy–Rudnev–Shkredov) have ≍ n^a
  points and need n^a ≪ p², i.e. n ≪ p^{2/a}. A 3×3 grid has 4 free points. A lift recording ≥ 3 of them is out of
  range at n ≍ p by the exponent 1/3 (a = 3) or 1/2 (a = 4). That every closure-detecting lift has a ≥ 2 is
  HEURISTIC: closure is a 4-point condition, and a 2-point lift sees only the pinned data of Prop 1.

**Vinh / expander mixing** (any plane of order q; W30 Prop 4): |I(X,Y) − |X||Y|(q+1)/N| ≤ √(q|X||Y|). For (U, L₃)
the error over the main term is √(6q³/n³) (PROVED). It is informative only for n ≥ 6^{1/3}q ≈ 1.82q, i.e. only
near the top of the cap-3 range n ≤ 2q+3 (pencil count through one point of U), not at n ≍ p with n ≤ 1.8p (the
cubic residuals have n = p + O(√p)). Measured normalised deviations are
0.65–0.81 everywhere, q = 27 included.

**Elekes–Szabó / Bays–Breuillard** (BB: arXiv:1806.03422, char 0). For V ⊂ ∏X_i with dim X_i = d and sets of
size N^d in coarse general position, |V ∩ ∏A_i| ≤ N^{dim V − η} unless V is special (a commutative algebraic
group). In the plane, d = 2 and n = N².
* Collinearity, dim V = 5: the threshold is n^{5/2−η/2}. A cap-C set has ≤ C²n²/6 collinear triples, so the
  deficit is n^{1/2} (PROVED). Coarse general position also asks for ≤ N^{dim W} = n^{1/2} points on each curve W.
  Dispersion gives only o(n), and cubic near-STS violate it by design.
* Grid variety (3 rows + 3 columns, dim 12 in (P²)⁹): the threshold is n^{6−η/2}, and G ≤ n⁴. Deficit n² (PROVED).
* The only regime where ES/BB is tuned to the near-Steiner count is d = 1 (U on a curve): Coll restricted to a curve
  has dim 2, threshold n², and this is the Elekes–Szabó curve theorem (W62 Thm 2.2 citation). That regime is the
  *conclusion* (curve concentration, the W62 arc-rigidity step), not the hypothesis.
* Positive characteristic: Bays–Martin (arXiv:2104.04339, intro, as recorded in W62) note that ES-type results are
  known only for sets small compared with the characteristic (through BKT and SdZ), and over function fields.

**Tao's algebraic regularity lemma** (Contrib. Discrete Math. 2015). It applies to definable E ⊂ V × W of bounded
complexity, with pieces ε-regular for ε = O(p^{−1/4}). For arbitrary subsets A ⊂ V_i and B ⊂ W_j, this controls
|E(A,B)| only if |A||B| ≫ p^{−1/4}|V_i||W_j|. For points × lines of PG(2,p) that is |A||B| ≫ p^{15/4}. A cap-C set
gives |U|·|L′| ≤ C(p+1)(p²+p+1). **Gap p^{3/4}** (PROVED given the cited ε). The dense counterpart Tao proves
(expanding polynomials) needs |A|, |B| ≥ p^{1−1/16} in F_p, i.e. density p^{−1/16} in the ambient variety. U has
density ≤ C/p in the plane, a gap of p^{15/16} in density. Applying the ARL to U itself needs U definable, i.e. a
bounded union of curves: the AGY / curve_sieve class, which is circular.

## 5. Small-set theorems imply a complex statement (row 9)

**Prop 3 (PROVED; method REPEAT of W28-p3-char0 / W44).** Suppose that for some c > 0, K, δ > 0, n₀: for every
prime p and every near-STS U ⊂ PG(2,p) with D ≤ Kn and n₀ ≤ n ≤ p^c, G ≥ δn⁴. Then every planar near-STS
U ⊂ CP² with D ≤ Kn, n ≥ n₀, has G ≥ δn⁴.
*Proof.* Let U ⊂ CP² be a counterexample. Its incidence structure is the set of collinear and non-collinear triples,
which determines blocks, D and G. That structure is a finite system of polynomial equations and inequations over
Q, and it is solvable over C, hence over Q̄, hence over a number field K. For all but finitely many primes 𝔭 of K,
reduction mod 𝔭 preserves every equation and inequation. Primes of degree 1 have positive density (Chebotarev),
which gives U_p ⊂ PG(2,p) with the same incidence structure for infinitely many p, in particular with
p ≥ n^{1/c}. ∎

The complex statement is open. It is a uniform-in-n form of the bounded-rich Sylvester–Gallai question (W44: (B)
⇒ M_C(ℂ) < ∞ open, and for C = 3 Urzúa's Question 3 via W4 Prop A). Over R it holds (Green–Tao + W5 Lemma 2 with the
3x ∈ κ + H correction). So any route "SdZ/Rudnev (small sets) ⇒ closure" proves at least that open complex
statement. It would still not reach n ≍ p: Prop 3 does not reverse, and at n ≍ p the tools have no range (§4).

## 6. Data (NUMERICAL; `out/table.tsv`, `out/dual_moments.tsv`, `out/char3_control.txt`)

Scripts: `scripts/incstats.py` (library), `scripts/run_table.py`, `scripts/dual_moments.py`,
`scripts/char3_control.py`. They are pure python3 + numpy and run in under 20 s in total. Input sets are read in
place: the W4 exact STS(19) `ksttg_p11_19.txt`, and the grid_truth annealed sets `A_p*_m*_s1`, `C1_p{53,71,101}`.
The cubics are E: y² = x³ + ax + b over F_p (the full E(F_p), cap 3). Closure counts reproduce known values:
STS(19) 4104/60192 (W5) and q = 27 320112 (external notes table).

| set | p | n | D/n | CS | Vinh | dual dens. | R3 | n·κ |
|---|---|---|---|---|---|---|---|---|
| STS(19) exact | 11 | 19 | 0 | 0.853 | 0.671 | 0.429 | 0.46 | 1.30 |
| E cubic | 23 | 28 | 0.96 | 0.836 | 0.761 | 0.212 | 0.55 | 28 |
| E cubic | 53 | 64 | 0.98 | 0.855 | 0.785 | 0.227 | 0.80 | 64 |
| E cubic | 101 | 105 | 0.97 | 0.861 | 0.805 | 0.173 | 0.86 | 105 |
| annealed A | 37 | 37 | 4.7 | 0.771 | 0.692 | 0.117 | 0.62 | 1.18 |
| annealed A | 43 | 43 | 5.7 | 0.768 | 0.688 | 0.116 | 0.67 | 1.06 |
| annealed C1 | 101 | 101 | 18.5 | 0.731 | 0.645 | 0.103 | 0.85 | 1.10 |
| random n = p | 101 | 101 | — | — | — | 0.006 | 0.85 | — |
| (x, x³), char 3 | 27 | 27 | 0 | 0.858 | 0.802 | 0.155 | 0.50 | 27 |

Every incidence-type column has the same order of magnitude on closed and unclosed systems. Only n·κ separates
them, by the factor n. The formal SdZ range exponent is > 1 on every set with n ≥ 23 (`out/table.tsv`).

## 7. Where it fails at q = 27, and what would be needed

* At q = 27 the inputs of rows 1, 2, 5 are identical (exact STS(27), CS 0.858, Vinh 0.802). SdZ and Rudnev
  never apply in characteristic 3 beyond bounded n, and BB is char 0. No incidence route can be *refuted* at
  q = 27 because none applies there. Its only prime-sensitive ingredient would be the range hypothesis
  n ≪ p^{c}, and n ≍ p violates it.
* What would be needed: an *inverse* incidence theorem over F_p at n ≍ p, of the form "a near-equality case of
  Cauchy–Schwarz/pair counting with ≤ C per line is algebraic". This is Conjecture T (W4) / weak Conjecture T
  (grid_truth §2.3). It has no proved analogue over C, and is false in characteristic 3.

## 8. Novelty check

Searched TRIED_LOG / BARRIERS_INDEX for Elekes, Bays, Breuillard, Stevens, de Zeeuw, point-line, Rudnev,
regularity, Melchior, Lefschetz. Prior entries: W30-incidence (SdZ/Rudnev/Vinh on derived configurations, Lemma G),
W30-sumproduct (Rudnev as a Theorem F power saving), W31-ultra-approx (tool screen including BB and ARL),
W62-es-triples (triple counts information-free at n ≍ p; literature status of BB, Bays–Martin and ARL), W28-p3-char0
and W44 (Lefschetz transfer), and the wave-63 grid_truth (T ⇔ NoCubic₄, closure at the random rate).
Not found in TRIED_LOG / literature read: Prop 1 applied to closure (pinned order-≤2 counts versus closure on the
two exact planar systems); Prop 2 (CS saturation constant 0.8697 for near-STS, and SdZ being weaker than CS on
(U, L₃) at every n); the Rudnev-edge computation for one-join families and the a-tuple range n ≪ p^{2/a}; the
BB exponent gaps n^{1/2} (collinearity) and n² (grid variety); the ARL gap p^{3/4}; the derived-moment comparison
R3/R4; Prop 3 specialised to grid closure (the method is a REPEAT).

## 9. TRIED_LOG entry (proposed)

### W63-collinear-energy — Prime-field incidence (SdZ, Rudnev), Bays–Breuillard, Tao ARL as a grid-closure mechanism at n ≍ p
- **Wave / dir:** wave 63, `2026-12-14_wave63_collinear_energy/` (memo.md; scripts/incstats.py, run_table.py, dual_moments.py, char3_control.py; out/)
- **Direction:** NO / barrier
- **Method & exact parameters:** pinned-count identities for planar STS; Cauchy–Schwarz saturation; exact ranges of SdZ, Rudnev, Vinh, BB, ARL for the configurations encoding closure; Lefschetz transfer of small-set closure theorems. Data on 26 sets (STS(19) at p = 11, E(F_p) p = 11..101, grid_truth annealed near-STS p = 11..101, the q = 27 (x,x³) STS, random controls): CS ratio, Vinh deviation, dual density, R3/R4, n·κ. Under 20 s.
- **Outcome:** no incidence-type theorem can force closure at n ≍ p. Order-≤2 counts pinned (PROVED); CS sharp to a factor of 1.15 (PROVED); SdZ weaker than CS on (U, L₃) at every n and out of range beyond 2.64 p^{5/8}; Rudnev at the edge (gain O(1)) for one-join families, a-tuple lifts need n ≪ p^{2/a}; BB gaps n^{1/2} and n²; ARL gap p^{3/4}; Melchior false at primes (STS(19), t₂ = 0); small-set closure theorems imply the open complex uniform statement (REPEAT method). Data: all incidence statistics are at one level across closed and unclosed systems; only n·κ separates them.
- **Why it stopped:** direction (upper bounds vs needed lower bound) plus range; closure needs an inverse theorem = Conjecture T.
- **Untried variants:** an inverse "near-equality in pair counting ⇒ algebraic" theorem in the sparse range n ≤ p^{1/2} over F_p (a char-p analogue of Green–Tao without Melchior), which would at least settle the complex question via Prop 3's converse direction (it does not reach n ≍ p); a higher-order matched-incidence (hypergraph) version of Rudnev; R3/R4 at larger p for genuine near-STS (D/n bounded), which current annealing cannot produce beyond p ≈ 43.

## References (cited, not copied)

S. Asgarli, D. Ghioca, C. H. Yip, arXiv:2510.15332, DCC 94 (2026) 217. S. Stevens, F. de Zeeuw, arXiv:1609.06284
(BLMS 2017). M. Rudnev, arXiv:1407.0426. M. Bays, E. Breuillard, arXiv:1806.03422. M. Bays, J.-F. Martin,
arXiv:2104.04339. T. Tao, "Expanding polynomials over finite fields of large characteristic, and a regularity lemma for
definable sets", Contrib. Discrete Math. 2015. G. Elekes, E. Szabó, JAMS 2012. B. Green, T. Tao, DCG 50 (2013).
E. Aksoy Yazici, B. Murphy, M. Rudnev, I. Shkredov, "Growth estimates in positive characteristic via collisions"
(IMRN 2017; cited from memory, statement not re-checked). Tool statements as abstract-checked in W30-incidence §2 and
W62-es-triples §2.
