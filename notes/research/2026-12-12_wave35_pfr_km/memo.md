# W35-pfr-km: polynomial Freiman–Ruzsa, Kelley–Meka, almost periodicity, arithmetic regularity on (1..C)-sets

Status: research memo, reviewed (review.md); no route to proof ("KM-radius / torsion" barrier, a restatement of Barrier F-energy): positive-radius Bohr structure exists at every scale in F_p², torsion-dependent Marton bounds are vacuous at torsion p, and the search-found prime witnesses are at the random level.

Date: 2026-12-12. Directory: `notes/research/2026-12-12_wave35_pfr_km/` (this memo, `scripts/`, `data/`).
Compute: about 7 CPU-minutes, one core, nice 19.

**Question.** Can one of the recent additive-combinatorics tools act on a (1..C)-set S ⊂ PG(2,q)? The tools are
Marton/PFR (Gowers–Green–Manners–Tao), Kelley–Meka with Bloom–Sisask, Croot–Sisask almost periodicity,
Sanders' Bogolyubov–Ruzsa, and Green–Tao arithmetic regularity. "Act" means: at the window centre
|S| ≈ 2p..Cp, use primality, and do so by producing structure on a coset of a subgroup. In F_p² the only such
cosets are lines. In F_{3^r}² there are many more.

**Overlap check.** I grepped TRIED_LOG and BARRIERS_INDEX for Kelley, Meka, Marton, PFR, Croot, Sisask,
Bogolyubov, Sanders, regularity, almost periodic, Bohr, U², spread and subgroup. Related prior work:
- W30-sumproduct (BSG, Green–Ruzsa and Sanders, giving Theorem F and Barrier F-energy);
- W31-entropy (entropic Freiman);
- W32-vosper (Kneser);
- W3-bohr (Bohr sets used as constructions);
- W1-B01 and W1-B02 (Poisson-load obstruction).

I found no use of Marton/PFR, Kelley–Meka, almost periodicity or arithmetic regularity, and no "fixed-pattern"
argument. (Corrected in review: the char-3 torsion failure is already in W30-sumproduct, with H = graph of x³ and
the two-graph energy e = 0.292, and W32-vosper-critical found the Kneser index-3 subgroups; Prop 1.2 is the
projection–slice / Radon identity of W12-radon, W12-flat T1 and W35-linearforms §3.) Novelty below means "not found in the repo or in the literature I read". I read the
arXiv abstracts of 2302.05537 (Kelley–Meka), 2302.07211 and 2309.02353 (Bloom–Sisask), 2311.05762 and
2404.02244 (GGMT), 2306.13403 (Green–Manners–Tao) and 1011.0107 (Sanders).

**Conventions.** N = |S| = c·p. A ⊂ F_q² is the affine part after a line of minimum load is sent to infinity
(the tested sets all have a tangent line). α = |A|/q² ≈ c/q. All statements are labelled **solid**,
**heuristic** or **refuted**.

---

## 1. Dictionary and where primality enters

**Prop 1.1 (subgroup census; solid, elementary).**
(a) Every subgroup of F_p² is an F_p-subspace, because p is prime. So the subgroups are {0}, the p+1 lines
through 0, and F_p².
(b) Hence, for a (1..C)-set, every coset x+H of a subgroup with 1 < |H| < p² satisfies
|A ∩ (x+H)| ≤ C. The relative increment |A∩(x+H)|/(α|H|) is at most C·p/|A| ≈ C/c.
(c) For q = 3^r the subgroups are the F_3-subspaces of F_3^{2r}. There are 56 630 proper nontrivial ones when
r = 3, and most are not F_q-lines. The known cap-4 sets are unions of such subgroups:
- the Baer subplane, in the chart where a Baer line is at infinity: A = F_3² is a subgroup of order q = 9;
- the two-graph set {(x,x³)} ∪ {(x,−x³)} ∪ {(0:1:0)} at q = 27: A = H ∪ H′ with H, H′ F_3-subspaces of
  order q, so the increment is q/2.

*Proof.* (a) and (b): kH = H for k ∈ F_p because kh = h+…+h; a line meets S in ≤ C points. (c): x ↦ ±x³ is
F_3-linear; the loads were computed in `tests.py`. ∎

**Prop 1.2 (the dense dual is Fourier-uniform; solid, not new: the finite projection–slice / Radon identity,
W12-radon, W12-flat T1, W35-linearforms §3).** Define h(m,b) = |A ∩ {y = mx+b}| on F_q². For
(u,v) ≠ 0 with v ≠ 0,

  ĥ(u,v) = q · Σ_{(x,y)∈A, x = u/v} ψ(−v y),

and ĥ(u,0) = 0 for u ≠ 0 (ψ is the canonical additive character). Hence

  max_{ξ≠0} |ĥ(ξ)|/q² ≤ C/q  and  ‖h−μ‖_{U²}⁴ ≤ (C/q)²·‖h−μ‖₂².

*Proof.* Expand ĥ(u,v) = Σ_{(x,y)∈A} ψ(−vy) Σ_m ψ(−m(u−vx)). The inner sum is q·[vx = u]. Vertical fibres
of A have ≤ C points. The U² bound is Σ|ĥ/q²|⁴ ≤ max|ĥ/q²|²·Σ|ĥ/q²|². ∎

*Consequence (solid modulo the cited theorem).* In the Green–Tao arithmetic regularity lemma (complexity 1),
the structured part of h at any fixed ε is the constant μ once q > C/ε. All complexity-1 counts of h equal
their random values up to o(1). This holds for every A with bounded vertical fibres, so it is the transform that
smooths h, not the blocking condition. It holds equally for random sets, so it does not separate them.

*Data.* ‖h−μ‖_{U²}/‖h−μ‖₂ for witnesses vs random sets: 0.155 vs 0.157 at p = 61, 0.185 vs 0.185 at p = 43,
0.238 vs 0.235 for a cap-6 set at q = 27 (`data/tests_out.txt`).

The two pictures squeeze from both sides. The primal set A has density ≍ 1/q (sparse). The dual function h
has bounded values (dense) and its non-trivial Fourier coefficients are ≤ C/q (uniform). Density-increment
tools need a set that is dense but non-uniform. A and h are each one of these. Caveat (review): Prop 1.2 controls
only the linear function h. The dense objects that KM or regularity would actually act on are level sets {h = k}
or nonlinear functions such as h²; for those, uniformity is only empirical (review probe: max nontrivial
|FT|/√|L_k| of 1_{h=k}, k = 1..C, and max|FT(h²)|/p give |z| ≤ 1.8 at p = 31, 43, 61), not proved.

## 2. Kelley–Meka / Bloom–Sisask / Croot–Sisask: three barriers

**Prop 2.1 (density threshold; solid modulo citations).**
- Kelley–Meka and Bloom–Sisask give a non-trivial 3-AP, or a density increment on a Bohr set of rank
  r = O(log(1/α))^{O(1)} and size ≥ exp(−O(log 1/α)^{O(1)})|G|, as soon as α ≥ exp(−c(log|G|)^{1/9})
  (Z_N; the same holds in odd-order groups).
- In G = F_p² with α = c/p, the guaranteed Bohr-set size is exp(−O(log p)^{O(1)})·p² < 1: the conclusion is
  vacuous.
- No theorem of this type can hold at density |G|^{−1/2}. A conic has p+1 points, no three collinear, and
  therefore no non-trivial 3-AP. (Corrected in review.) Its Fourier coefficients are ≤ √p + 1 (Gauss sums), but
  that alone does not bound Bohr-set increments: one needs Σ|μ̂_B| or a completion / incomplete-sum bound, which
  gives excess ≤ O(√p log²p) per box, hence no increment on Bohr sets of size ≫ p^{3/2}log²p. The threshold is
  sharp up to logs: the parabola y = x² has increment ≈ p/a² on the box [−a,a]×[0,a²], of size ≈ 2a³.

**Prop 2.2 (fixed-pattern blindness; solid, elementary).** (Kelley–Meka is a 3-AP theorem; no KM-type theorem
exists for (C+1)-term patterns with C ≥ 4. The point is only that a hypothetical sifting argument on a fixed
pattern family could not see the cap.) Fix C ≥ 4 and a finite family 𝓕 of collinear patterns
(x, x+λ₁d, …, x+λ_C d), where the λ_i are fixed distinct non-zero integers (distinct mod p for large p). Let A
be a uniformly random N-subset of F_p² with N = cp. Then

  E #{𝓕-patterns in A} = |𝓕|·c^{C+1}·p^{3−C}(1+o(1)) → 0,

so whp A contains none. A also has ≈ e^{−c}p² empty lines and maximum load ≍ log p / log log p.

*Proof.* There are p²(p²−1) choices of (x,d), each giving C+1 distinct points, present with probability
(N/p²)^{C+1}(1+o(1)). Load facts: loads are hypergeometric ≈ Poisson(c). ∎

So the hypothesis "zero count of (C+1)-collinear patterns", which is what a hypothetical Kelley–Meka-style sifting
argument would feed on, is satisfied by random sets with no blocking and unbounded loads, for every fixed
finite pattern family. The (1..C) condition is visible only to families of patterns whose number grows with p:
- all p^{C−1} ratio tuples (the cap), or
- whole lines of length p (blocking).

Every fixed-complexity count is O(1)-pattern data. For patterns that do have many copies at this density
(3-term collinear patterns and 2-D patterns), the counts are random-like in the data:
- 3-APs: witness/random = 0.89–1.07 over 19 prime witnesses, p = 7..61. Several deficits are significant
  (q = 53: −3.3σ; q = 23: −2.9σ).
- The 3-AP deviation is explained by the third load moment T₃ = Σ_ℓ k(k−1)(k−2), a whole-line statistic:
  ap3/(T₃/(p−2)) = 0.92–1.09, and T₃/random = 0.95–0.99 (`data/moments_out.txt`). The T₃ deficit is load
  truncation, i.e. the hypothesis itself.
- Additive energy: 0.98–1.02 × random, always within 2σ.

**Prop 2.3 (rank-1 Bohr budget; solid as corrected in review).** A rank-1 Bohr set B = {x : ξ·x ∈ I} (I ⊂ F_p an interval) is a
union of |I| parallel lines. So |A∩B| ≤ C|I| and the relative increment is ≤ C·p/|A|, for every radius. Rank-1
Bohr sets of radius 0 are lines, the only coset structure F_p² has (Prop 1.1). (Corrected in review.) Rank-1 sets do allow
increments up to C·p/|A| ≈ C/c > 1 (KM increments are only 1+ε, and the data show such increments); increments
exceeding C·p/|A| are possible only on Bohr sets of rank ≥ 2, which are 2-D GAPs in F_p². In torsion 3 there is no
long GAP: proper progressions in F_{3^r}² have length ≤ 3, and Bohr sets in F_3^n are subspaces. The F_p versus
char-3 contrast is exactly this.

*Data.* The maximum z-score of A on interval-type rank-1 Bohr sets (all ξ, all intervals) matches random sets
of the same size for p ≥ 17: e.g. 4.41 vs 4.37 ± 0.20 at p = 43 and 4.11 vs 4.19 ± 0.19 at p = 37; range
−2.5σ..+2.2σ. At p = 11 and 13 the witnesses are +2.2σ..+4.2σ above random with a 5-sample sd. Corrected in review:
with 60 random samples the excess persists (z = +2.70, +2.52, +2.75; empirical p = 0.017, < 1/60, < 1/60), so the
cause is not sample size but the normaliser: z divides by the variance of the fibre counts, and bounded loads
shrink it. With a set-independent (Poisson) normaliser z = +0.34, +0.18, +1.77, and the raw excess per line is
below random (−2.3σ to −4.7σ), as the cap forces. So it is a normaliser artefact, not a signal. The only nonrandom
rank-1 feature is the radius-0 case: max line load/(N/p) = 1.6–2.0 for witnesses vs 1.85–3.35 for random sets.

**Barrier (KM-radius).** A Kelley–Meka / Croot–Sisask increment has radius exp(−polylog) > 0. In F_p² a
positive-radius Bohr set is never a subgroup. The radius-0 limit, the only place where primality (Prop 1.1)
acts, is exactly the line-load data in the hypothesis. A Kelley–Meka-type route therefore has to turn
positive-radius structure into radius-0 structure. That step is the repo's standard missing step, "bounded
loads ⇒ intermediate-scale structure", now on the Bohr-radius axis.

## 3. PFR / Marton: the torsion dichotomy

**Prop 3.1 (torsion dichotomy; solid modulo citations).**
(a) GGMT (2404.02244): in a group of torsion m, |A+A| ≤ K|A| implies that A is covered by (2K)^{O(m³)}
cosets of a subgroup H with |H| ≤ |A|. Combined with BSG, E(A) ≥ |A|³/K gives A′ ⊂ A of size K^{−O(1)}|A|
with the same conclusion.
- In F_{3^r}² (m = 3) this is polynomial and it sees the cap-4 sets. The two-graph set at q = 27 has
  E(A)/|A|³ = 43421/148877 = 0.29, i.e. K ≈ 3.4, against random E = 15568 ± 220. Its H is the order-27
  subgroup (x,x³).
- In F_p² (m = p) the bound is (2K)^{O(p³)}: vacuous.
(The char-3 failure, H = graph of x³ and two-graph e = 0.292, is already in W30-sumproduct; W32-vosper-critical has
the Kneser index-3 subgroups.)
(b) The prime advantage and the prime disadvantage are the same fact. The subgroup form of Marton is *false* in
F_p² for unbounded p (an AP of length p/10 has K ≤ 2 and needs |A| cosets of {0}). A polynomial-in-K coset conclusion in F_p²
would force H ∈ {0, line, F_p²}. By 1.1(b) a line coset holds ≤ C points of A, so it needs ≥ |A′|/C cosets.
So any such conclusion gives K ≥ (p/C)^{Ω(1)}, which is again an energy upper bound.
(c) Weak PFR over Z (stated in GGMT 2404.02244; 2306.13403 is GMT "Sumsets and entropy revisited", cited earlier
here in error) needs a Freiman isomorphism into Z^D. Rectification
(Bilu–Lev–Ruzsa, Green–Ruzsa) needs |A| ≤ c(K)p with c(K) → 0, which fails at |A| ≍ p.

**Prop 3.2 (collapse lemma; solid, elementary; essentially the "≤ C per line + proper progression" step of W30
Theorem F, Tao–Vu properness).** Let P = {Σ a_i v_i : 0 ≤ a_i < L_i} be a proper d-dimensional GAP in
F_p², and let B ⊂ P have |B| ≥ δ|P| with ≤ C points on every line. Then L_i ≤ C/δ for every i, and so
|P| ≤ (C/δ)^d.

*Proof.* P is the union of Π_{j≠i}L_j progressions in direction v_i, each inside one line. Each line holds
≤ C points of B, so δ|P| ≤ |B| ≤ C|P|/L_i. ∎

**Cor. 3.3 (conditional; solid given the hypothesis).** Assume the PFR conjecture in coset-progression form
over F_p², with properness after Tao–Vu (open for p → ∞): |B+B| ≤ K|B| implies B ⊂ K^{O(1)} translates of
H+P, with dim P = O(log K) and |H+P| ≤ |B|. Then every A ⊂ F_p² with ≤ C points per line has

  E(A) ≤ |A|³·exp(−c·min(√log|A|, log|A|/log C)).

*Proof.* Apply BSG. If H is a line, Prop 1.1(b) gives K ≥ (p/C)^{Ω(1)}. Otherwise H = 0, and Prop 3.2 gives
log|A| ≲ log K·(log C + log K). ∎

This improves W30's Theorem F-explicit exponent (log p)^{1/b} to (log p)^{1/2}, conditionally. It is still an
energy *upper* bound, so it lies on the satisfied side of Barrier F-energy: random level ≈ (2+c²)N², and the
witnesses sit at 0.98–1.02 of random. W30 Prop Q already shows that the truth is polynomial (N^{3−δ}), so the
bound is weak as well as useless.

*Data on doubling.* |A+A|/|A| matches random to within 1% for all prime witnesses (corrected in review: q = 13,
C = 5 gives 4.611 vs 4.656, −0.97%, −1.8σ; for p ≤ 13, A+A is nearly saturated, so the statistic is uninformative
there). At density c/p both are
saturated at about p²(1−e^{−c²/2})/N.

## 4. A YES probe in the same lens: Boolean-cube images (heuristic negative)

**Construction.** S = {Σ_{i∈I} v_i : I ⊆ [d]}. These are subset-sum images, i.e. projections of {0,1}^d, the
additive-combinatorics analogue of W30's Prop Q. The set is blocking with loads in [1,C] iff, for every linear
functional φ ≠ 0 on F_p², the vector (φ(v_i)) is a "subset-sum basis" of F_p with every residue represented
1..C times. Equivalently, a 2-dimensional subspace of F_p^d all of whose non-zero vectors are such bases.

Digit vectors (1, 2, …, 2^{d−1}) are perfect bases, with multiplicities in [1, ⌈2^d/p⌉]. But a 2-D subspace of
digit-like vectors collapses: the ratio 1 always occurs, which is Prop 3.2 again.

*Data (hill-climb, 30 s each; `data/cube_out.txt`).* The line at infinity is always empty, so the cost is ≥ 1.

| p | d | cap target | cost | empty lines | max load |
|---|---|---|---|---|---|
| 13 | 6 | 6 | 5 | 5 | 6 |
| 31 | 7 | 9 | 17 | 17 | 9 |
| 61 | 9 | 10 | 96 | 44 | 14 |

Unrestricted local search found cap 6 at p = 31 and cap 7 at p = 61 within seconds. Label: **heuristic
negative**, with weak evidence (review): only ~1000 hill-climb iterations at p = 61 in 30 s, the p = 61, d = 9
run repeats the generator (8,24), and no point at infinity is ever added, so the line at infinity is always empty. The family census is exp(O(log² p)), and only digit-type subspaces are structured, but these
collapse.

## 5. Numerical summary (`scripts/tests.py`, `data/tests_out.txt`)

**Witnesses.** 21 sets, all checked by the loads function:
- local search at p = 7..61 (caps 5–8), q = 9 (cap 5) and q = 27 (cap 6);
- the Baer subplane (q = 9, cap 4) and the two-graph set (q = 27, cap 4).

**Baseline.** 20 random sets of the same affine size; 5 for U², subgroup and Bohr statistics.

| statistic | prime witnesses (19) | q=27 cap-6 (search) | q=27 two-graph cap 4 |
|---|---|---|---|
| max Fourier / √N | within 2.3σ (q = 9, C = 5: −2.25σ) except +2.9σ (q=13, C=6) | 2.37 vs 2.36 | 3.57 vs 2.40 |
| 3-AP count | 0.89–1.07 × random (deficits to −3.3σ at q = 53) | 1.13 × | 7.4 × |
| energy E | 0.98–1.02 × | 1.00 × | 2.79 × |
| U² ratio of h | random | random | 0.216 vs 0.237 |
| rank-1 Bohr z (p ≤ 43) | −2.5σ..+2.2σ for p ≥ 17; +2.5..2.75σ at p = 11, 13 (60 samples; normaliser artefact, Poisson-normalised +0.2..+1.8) | n/a | n/a |
| max subgroup increment | lines: 1.6–2.0 (random 1.85–3.35) | d=3: 4.00 vs 4.13 | d=3: 13.75 vs 4.89 |

Reading the table:
- The search-found prime witnesses (min-conflicts from random starts, which is biased toward random-like sets; no
  structured prime (1..C)-set is known that could be tested), and the non-additive cap-6 set at q = 27, are at the
  random level for every fixed-complexity statistic.
- Chart robustness (review, `review_scripts/t2_charts.py`): E and the 3-AP count in all p²+p+1 charts for the 12
  witnesses with p ≤ 31, against 12 random projective N-sets: chart-max energy z from −2.9 to +0.8, chart-max
  3-AP z from −3.1 to +1.0, chart-min 3-AP z from −2.3 to −0.1. No chart reveals additive structure.
- Only the additive char-3 sets (two-graph; Baer in its Baer chart) carry the subgroup / energy structure that
  PFR and Kelley–Meka detect.
- The q = 9 Baer set in a tangent chart (minimum-load line at infinity) shows no excess (incH d2: 3.00 vs 3.60).
  Subgroup structure depends on the chart; the Baer-line chart gives A = F_3², with increment 9 = 1/α (|A| = 9,
  α = 1/9; corrected in review: 6.75 is the d1 value in the tangent chart, which equals the random value).

## 6. Verdict

- **Solid:** Prop 1.1, 1.2 (known: projection–slice, W12-radon), 2.2, 2.3 (as corrected), 3.2 (W30 Theorem F
  step); Cor 3.3 conditional on the PFR coset-progression conjecture (correct but useless: satisfied side of
  Barrier F-energy).
- **Solid modulo cited theorems:** Prop 2.1 (with the completion bound, log²p cost) and Prop 3.1 (char-3 part
  known from W30).
- **Heuristic:** the cube-image family is non-competitive.
- **Refuted, as data, within the tested range:**
  - "(1..C)-sets at primes have super-random energy, 3-APs or Bohr-set increments" (19 search-found witnesses,
    p = 7..61; all charts checked for p ≤ 31 in review);
  - the KM-style hope "few collinear (C+1)-patterns ⇒ coset increment", by Prop 2.2 and random sets.

What a NO proof in this lens would need: a theorem producing, from (1..C), an increment of factor > C/c on a
radius-0 rank-1 Bohr set, i.e. a line. This is itself the contradiction, so the lens reduces to the problem.
Every current tool produces either:
- positive-radius structure, which F_p² has at every scale; or
- coset structure with torsion-dependent bounds, which are vacuous exactly when the group is F_p².

ROUTE TO PROOF: no. The tools need a dense, non-uniform object. A is sparse (density ≍ 1/q, where 3-AP-free
conics already live), and its dual h is uniform with all nonzero coefficients ≤ C/q (Prop 1.2); its level sets and
h² are uniform on the data (empirical only). Fixed-pattern
counts cannot see the cap (Prop 2.2). PFR's coset structure is exactly the char-3 phenomenon, and at primes it
degenerates through unbounded torsion (Prop 3.1).

## 7. Files

- `scripts/ff.py`: GF(p), GF(9) (t² = t+1) and GF(27) (t³ = t+2); PG(2,q) incidence; charts.
- `scripts/search.py q C secs seed`: min-conflicts search; outputs `data/set_q*_C*_s*.json`.
- `scripts/tests.py`: all statistics of §5; Baer and two-graph builders.
- `scripts/moments.py`: 3-AP vs third-load-moment check.
- `scripts/cube.py p d C secs seed`: cube-image YES probe.

## 8. TRIED_LOG entry draft

### W35-pfr-km — PFR/Marton, Kelley–Meka/Bloom–Sisask, Croot–Sisask, Bogolyubov–Ruzsa, arithmetic regularity
- **Wave / dir:** wave 35, `2026-12-12_wave35_pfr_km/` (memo.md; scripts/ff.py, search.py, tests.py, moments.py, cube.py; data/)
- **Direction:** NO (structure from deficits), with a small YES probe (cube images)
- **Method & exact parameters:**
  - Subgroup census (F_p²: lines only; F_{3^r}²: 56 630 F_3-subspaces at r = 3).
  - Dual load function h(m,b) and its Fourier identity ĥ(u,v) = q·(transform of the vertical fibre at x = u/v).
  - Fixed-pattern first moment; rank-1 Bohr budget.
  - Torsion dichotomy for GGMT bounded-torsion PFR; collapse lemma for GAPs; conditional PFR ⇒ energy bound.
  - Data: 21 sets (local search p = 7..61, caps 5–8; q = 9 cap 5 and Baer; q = 27 cap 6 and two-graph) against
    20 random sets each. Statistics: Fourier max, 3-APs, energy, doubling, U² of h, subgroup increments (all
    F_3-subspaces), rank-1 Bohr z-scores (p ≤ 43).
  - Cube-image hill-climb at p = 13, 31, 61.
  - arXiv abstracts read: 2302.05537, 2302.07211, 2309.02353, 2311.05762, 2404.02244, 2306.13403, 1011.0107.
- **Outcome:**
  - SOLID, KNOWN (projection–slice, W12-radon, W12-flat T1; level sets and h² uniform only empirically): Prop 1.2, the dual is Fourier-uniform (max|ĥ|/q² ≤ C/q, so ‖h−μ‖_{U²}⁴ ≤ (C/q)²‖h−μ‖₂²) for any A
    with bounded fibres. Arithmetic regularity is trivial.
  - SOLID: Prop 2.2, every fixed finite family of collinear (C+1)-patterns (C ≥ 4) has expected count
    c^{C+1}p^{3−C} → 0 in random N-sets, which are non-blocking with unbounded loads. KM-type sifting
    hypotheses (hypothetical: KM is a 3-AP theorem) cannot see the cap.
  - SOLID (corrected): Prop 2.3, rank-1 Bohr increments are ≤ Cp/|A| ≈ C/c at every radius (up to C/c is
    possible); larger ones need rank ≥ 2 (2-D GAPs); no long GAPs in torsion 3 (proper progressions have length ≤ 3).
  - SOLID modulo citations: Prop 2.1, KM/BS vacuous at α = |G|^{−1/2} (conic); needs the completion bound
    (excess O(√p log²p) per box), sharp up to logs by the parabola box.
  - SOLID modulo citations: Prop 3.1, torsion dichotomy. GGMT is polynomial in char 3, where it detects the
    two-graph set (E/|A|³ = 0.29, H = graph of x³; already W30-sumproduct), and gives (2K)^{O(p³)} in F_p²; the
    subgroup form of Marton is false in F_p² for unbounded p.
  - SOLID: Prop 3.2 (collapse lemma; the W30 Theorem F step).
  - Conditional: Cor 3.3, PFR coset-progression conjecture ⇒ E(A) ≤ |A|³exp(−c√log|A|) for ≤ C per line.
    Correct but useless: satisfied side of Barrier F-energy (W30 Prop Q: truth is N^{3−δ}).
  - Data: search-found prime witnesses at random level on every fixed-complexity statistic (3-AP 0.89–1.07×, explained by
    the third load moment, ratio 0.92–1.09; energy 0.98–1.02×; doubling within 1%; U² random; Bohr z
    random for p ≥ 17, z ≈ +2.5 at p = 11, 13 with 60 samples, a normaliser artefact (Poisson-normalised +0.2..+1.8); review: all
    p²+p+1 charts for p ≤ 31 (chart-max energy z ≤ +0.8, 3-AP z ≤ +1.0) and level sets of h and h² (|z| ≤ 1.8)
    also at random level). Only additive char-3 sets deviate (two-graph: 3-AP 7.4×, E 2.8×, d=3 subgroup increment 13.75 vs
    4.89).
  - Cube images non-competitive (weak evidence: ~1000 iterations at p = 61, duplicate generator, no points at
    infinity): 17 empty lines at p = 31 with C = 9; 44 at p = 61 with C = 10.
- **Why it stopped:** barrier ("KM-radius / torsion"). Increment tools give positive-radius Bohr structure,
  which F_p² has at all scales. Coset structure comes with torsion-dependent bounds, which are vacuous exactly
  in F_p². The radius-0 / subgroup case where primality acts is the hypothesis itself. A is sparse and h is
  uniform, so there is no dense non-uniform object.
- **Untried variants:**
  - Relative (sparse) Kelley–Meka with the incidence measure on flags as majorant: needs a pseudorandom
    majorant of density 1/p containing A; none is known.
  - U³ of h and correlation of the level sets {h = k} with quadratic phases (not computed; O(q⁶)). The U² test of the level sets was done
    in review (uniform).
  - PFR in coset-progression form for F_p² (open), which would make Cor 3.3 unconditional.
  - Cube images with structured (non-digit) subspaces.
