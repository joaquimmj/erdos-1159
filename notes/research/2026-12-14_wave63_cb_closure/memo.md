# Wave 63, track cb_closure — Cayley–Bacharach for 3×3 grids plus bounded loads: can it force grid closure over F_p?

Status line: **BARRIER.** Cayley–Bacharach (CB) for the 3×3 grid, the cubic pencil through 8 grid points and
Hasse–Weil counts on that pencil carry **no information** about whether a grid closes (Lemmas 1–2, PROVED).
The only quantity that decides closure is where the "CB point" M = AB ∩ C′D lands, which is the
completion-equidistribution problem (Barrier F-energy / W52). Closure forcing on the whole set cannot be turned
into a contradiction more easily than NO_{C−3} (Prop. 3, PROVED). Closure forcing on the dispersed part is
equivalent to NO_C at primes, conditional on the unreviewed external grid theorem (Prop. 4, SKETCH). The q = 3^r
test does **not** obstruct a field-agnostic forcing lemma: a dispersed (1..4)-family exists in characteristic 3
whose dispersed half closes every grid (Prop. 5, PROVED). So the failure is not "the argument also applies at 3^r".
The failure is that CB adds nothing, and the residual forcing statement *is* the problem. No positive closure
rate was obtained.

Literature to respect: Asgarli–Ghioca–Yip, arXiv:2510.15332 (DCC 94 (2026) 217): unions of boundedly many
bounded-degree curves never block for q large, while about c_d log q curves of degree d can. Everything below about
"concentration on curves" sits inside that picture. Inputs used: the external notes (research/alteration, fc1a5e3):
grid_dispersion.md (Theorem: dispersed bounded-cap sets have o(n⁴) grids over prime fields; §5 the char-3
graph), cubic_gap.md, cubic_joint.md and negative_concentration.md (cited from grid_dispersion §4). None of
these has been reviewed. They are used only where marked "conditional".

## 0. Novelty check (TRIED_LOG / BARRIERS_INDEX)

- TRIED_LOG line 2029 (W21-covers, untried variant) proposes a "Pascal / Cayley–Bacharach mechanism forcing rich smooth conics".
  W44-sg-core-bounded-kelly lists "Cayley–Bacharach 3×3-grid pencils" as untried. The present track runs that
  combination, aimed at grid closure (the W5-medial mediality input), rather than at rich conics.
- Related prior items: W4-fp-greentao (Conjecture T), W5-medial (mediality ⇔ T; near-STS close at the random rate ≈ 1/m),
  W44-sg-core-bounded-kelly, W52-N3-barrier-theorem (an 8-point completion count Comp(S); "every reorganisation
  returns to completion equidistribution"), W46-curve-incidence-test and W49-proportion-AGY (union lemma),
  Barrier F-energy (BARRIERS_INDEX row 51).
- Not found in TRIED_LOG / literature read: Lemma 2 (pencil blindness) stated for grid closure; Prop. 3 applied to
  grid forcing; Prop. 4 (equivalence of residual forcing with NO_4, conditional); the observation in Prop. 5 that
  the t = 3^j two-graph has a *dispersed* half with full closure. The t = 3^j two-graph itself is a variant of
  the classical char-3 constructions (W33-type1n; Bruen–Fisher). It is probably classical, and no priority is claimed.

## 1. Set-up and notation

U ⊂ PG(2,q), with every line carrying ≤ C points of U. An **open grid** is an ordered (X,Y,Z,W) of distinct points of U
together with completions A ∈ XY, B ∈ ZW, C′ ∈ XZ, D ∈ YW, all in U, with the 8 points distinct (rows XYA, ZWB;
columns XZC′, YWD). The **CB point** is M = AB ∩ C′D. The grid is **closed** when M ∈ U ∖ {8 points}. This is exactly
the count `grids()` of the external grid_checks.py, and "the three column completions C′, D, M′ are collinear"
in the task's formulation. G(U) is the number of closed ordered grids. The closure rate is ρ = G/#open.

## 2. Cayley–Bacharach is a tautology here (PROVED)

**Lemma 1 (PROVED, any field F).** Let the 8 points X,Y,A,Z,W,B,C′,D of an open grid be such that the six lines
L1 = XY, L2 = ZW, L3 = C′D, K1 = XZ, K2 = YW, K3 = AB are distinct. Then:
(i) the 8 points impose independent conditions on plane cubics;
(ii) the cubics through them form exactly the pencil ⟨R, K⟩, with R = L1L2L3 and K = K1K2K3;
(iii) the base locus of the pencil is R ∩ K = {the 8 points} ∪ {M}, M = L3 ∩ K3.
So the CB conclusion ("every cubic through 8 of the 9 passes through the 9th") is the statement that L3 and K3
meet. It holds for every open grid, and closure is the extra event M ∈ U.

*Proof.* At most 8 points impose dependent conditions on cubics only if 5 are collinear or all 8 lie on a conic
(classical; Eisenbud–Green–Harris, "Cayley–Bacharach theorems and conjectures", BAMS 1996, §1). The rank of the linear
conditions does not change under field extension, so it suffices to work over F̄.
Not 5 collinear: a line other than L1, L2, L3 meets each Li in at most one point, so it contains ≤ 3 of the 8 points.
L1 and L2 contain exactly 3 each, and L3 contains C′, D and none of the others: if X ∈ L3 then L3 = XC′ = K1, excluded;
the other cases are the same.
Not on a conic: a conic through X, Y, A contains L1 (Bézout), and one through Z, W, B contains L2, so it would be L1L2.
But C′ ∉ L1 ∪ L2: if C′ ∈ L1 then XC′ = L1, so Z ∈ L1 and L1 = K1.
Hence the cubics through the 8 points form a 2-dimensional space containing R and K, which are not proportional.
This gives (ii). For (iii), R and K have no common component, so R ∩ K is the 9 points Li ∩ Kj. Every Li ∩ Kj
other than L3 ∩ K3 is one of the 8 points by construction. ∎

NUMERICAL check: `scripts/cb_check.py` on random grids over F_13 (30/30), F_31 (20/20) and F_101 (5/5) tests the pencil
dimension, M on every member, an F_p-base locus of exactly 9 points, and the identity of Lemma 2 (`out/cb_check.txt`).

**Lemma 2 (pencil blindness, PROVED).** Let 𝒫 = {E_λ : λ ∈ P¹(F_q)} be the F_q-rational members of the pencil of
Lemma 1 and B its base locus. For every U ⊂ P²(F_q):

    Σ_λ |E_λ(F_q) ∩ U| = |U| + q·|U ∩ B| = |U| + q·(8 + [M ∈ U]).

The family 𝒫 and all its point counts |E_λ(F_q)| (in particular every Hasse–Weil bound |N_λ − q − 1| ≤ 2√q on
smooth members) are functions of the 8 points alone. They are identical for U ∪ {M} and U ∖ {M}.
*Proof.* A rational point outside B lies on exactly one rational member, λ = (−K : R) evaluated there. Points of B
lie on all q + 1 members. The second sentence follows from Lemma 1(ii). ∎

**Consequence (PROVED).** Any inequality built from CB, the pencil through 8 grid points and Hasse–Weil counts on its
members can see closure only through the U-dependent numbers |E_λ ∩ U|. In those numbers closure contributes the
single toggle "M ∈ U", worth exactly q in the identity above. Averaging over configurations gives

    Σ_open Σ_λ |E_λ ∩ U| = |U|·#open + q·(8·#open + G(U)),

which is an identity, not an inequality. A lower bound on G therefore needs a lower bound on how much the
**CB-point measure** μ(x) = #{open grids with M = x} charges U:

    ρ = μ(U)/μ(P²),  where μ is supported on the union of the ≥3-rich lines of U (M ∈ AB).

The trivial (equidistributed) value is ≈ (C−2)/q. Forcing ρ ≥ δ is the statement that μ concentrates on U.
This is the completion-equidistribution problem of W52 / Barrier F-energy in another guise. Weil bounds would enter
only if U ∩ E_λ were controlled, i.e. if U were already known to lie on curves, which is the conclusion one is
trying to reach. *This is exactly where the proposed count fails: the cubic pencil cannot distinguish a closing grid
from a non-closing one.*

## 3. Whole-set forcing is useless; residual forcing is the problem

**Prop. 3 (union sets, PROVED).** Let T be a (1..C)-set of PG(2,q), any q, and E an absolutely irreducible
plane cubic over F_q with N smooth rational points, N ≥ q + 1 − 2√q. Then S = T ∪ E(F_q)_sm is a (1..C+3)-set.
Its all-collinear-triples system has G(S) ≥ N⁴ − O(N³) ≥ c_C |S|⁴ closed ordered grids, with c_C ≍ (C+2)^{−4}.
*Proof.* Lines meet E in ≤ 3 points and T blocks, so S is a (1..C+3)-set. The smooth locus is a group (elliptic, or
G_a / G_m for cuspidal / nodal) in which collinear triples are those summing to 0 (fix a flex or the standard
base point). Given (X,Y,Z,W) on E, the completions on E are A = −(X+Y), B = −(Z+W), C′ = −(X+Z), D = −(Y+W), and
−(A+B) = X+Y+Z+W = −(C′+D) is the third point of E on both AB and C′D. Only O(N³) quadruples have a coincidence
among the 9 entries or a tangency. Finally |T| ≤ 1 + (q+1)(C−1). ∎
(This is the trivial form of the W49 union lemma; W49 Thm 1 also controls S ∩ E.)

**Corollary 3a (PROVED).** Suppose a statement Φ of the form "if S is a (1..C′)-set at prime p ≥ p₀ with
G(S) ≥ δ|S|⁴, then ⊥" is proved with δ ≤ c_{C′−3}. Then NO_{C′−3} holds for p ≥ p₀. So turning many grids
(on the whole set) into a contradiction is at least as hard as NO_{C′−3}. This holds at every q, so it is not a
characteristic artefact. Any useful forcing must produce closed grids **in the dispersed residual**, because the
grids of the union sets all live on the curve part. This matches the data: on T ∪ E at p = 71 and 139 the
all-triples closure rate is at the null level (ratio 0.91, 0.98, `out/rates.tsv`), although E alone has ratio
68 and 136. The structured grids are swamped by C⁵p³ null grids at these p.

**Prop. 4 (residual forcing ⇔ NO_4; SKETCH, conditional on the external notes).** Let F_res(4, δ, c) be:
"for p ≥ p₀, every dispersed T ⊆ S with |T| ≥ cp, inside a (1..4)-set S of PG(2,p), has ≥ δ|T|⁴ closed grids
among its collinear triples". Then, granting (a) the grid_dispersion Theorem (dispersed bounded-cap sets have
o(n⁴) grids over prime fields, for any subfamily of triples) and (b) the removal statement of
negative_concentration.md as used in grid_dispersion §4 (every cap-4 blocker contains a dispersed T of size
p − o(p) with Ω(p²) collinear triples), we get F_res(4, δ, c) for some δ, c > 0 ⇔ NO_4 for large p.
(⇐ is vacuous; ⇒: (b) gives T, F_res gives δ|T|⁴ grids, and (a) gives o(|T|⁴).)
So the residual forcing lemma that the external note §4 says is "open" is a reformulation of the problem at
C = 4, with no reduction. The same holds for C ≥ 5 whenever (b) extends. The external note (§4 "Open") already
says that a geometric input forcing closure is missing; Prop. 4 says that this input is the whole problem.

**Prop. 5 (the 3^r test does not obstruct forcing; PROVED).** Let q = 3^{2j+1}, j ≥ 1, t = 3^j, and
S_t = G₊ ∪ G₋ ∪ {(0:1:0)}, with G_± = {(x, ±x^t)}. Then:
(i) S_t is a (1..4)-set of size 2q.
(ii) G₊ is an exact Steiner triple system (every pair of G₊ lies on a line meeting G₊ in exactly 3 points, with triples x + y + z = 0),
and every grid of G₊ closes: G(G₊) = q⁴ − O(q³).
(iii) G₊ is dispersed: a curve of degree d < t meets it in ≤ dt = d·√(q/3) = o(q) points.
*Proof.* x ↦ x^t − λx is F₃-linear with kernel {0} ∪ {x^{t−1} = λ}, and gcd(t−1, q−1) = 3^{gcd(j,2j+1)} − 1 = 2. So a
nonvertical line y = λx + μ meets G₊ in 0, 1 or 3 points, and in 3 only if λ is a nonzero square. For G₋ the relevant
kernel is x^{t−1} = −λ. Since q ≡ 3 (mod 4), −1 is a nonsquare, so at most one of λ, −λ is a square and the
other map is bijective. Nonvertical loads are therefore in {1, 2, 4} (minus 1 when the line passes through the
shared point (0,0), giving {1, 3}). Vertical lines carry 3 points (2 for x = 0) and the line at infinity carries 1.
This gives (i). For x ≠ y in G₊ the slope is (x−y)^{t−1}, a nonzero square, so the line meets G₊ in the coset
x + ker = {x, y, −x−y}. This gives (ii), with grids closing by the computation in Prop. 3 (see also grid_dispersion §5).
Y Z^{t−1} = X^t is absolutely irreducible of degree t, and Bézout gives (iii). ∎
NUMERICAL: `scripts/twograph_t.py` confirms loads in [1,4] for (q,t) = (27,3), (243,3), (243,9). grid_rate gives
ρ = 1 on G₊ at q = 243, t = 9, and ρ − ρ₀ = 0.0082 on the full S_t. This matches the SKETCH lower bound
ρ ≥ 1/128 − O(1/q) (all four base points and all four completions in the same half).
So in characteristic 3 the residual forcing conclusion holds on a dispersed (1..4)-family. A field-agnostic
proof of F_res is therefore **not** excluded by the q = 3^r test. Primality enters only downstream, in the
Green–Ruzsa step of grid_dispersion §3 (which fails at 3^r: H + H = H, cf. Barrier F-energy). The chain
[F_res, field-agnostic] + [grid_dispersion, prime] passes the 3^r sanity check. Its weak link is F_res itself
(Prop. 4), not the characteristic.

## 4. Data (NUMERICAL; `scripts/grid_rate.py`, `scripts/run_rates.py`, `out/rates.tsv`, 3·10⁵ importance samples each)

ρ is the closure rate. ρ₀ = E[(k_AB − 2)/(q − 1)] is the null in which the third points of AB are placed
uniformly on the line. Standard error on ρ is ≈ 1–2% relative.

| set | q | n | C | ρ | ρ₀ | ρ/ρ₀ |
|---|---:|---:|---:|---:|---:|---:|
| half graph x³ (exact STS) | 27 / 243 | 27 / 243 | 3 | 1.000 | 0.038 / 0.004 | 26 / 242 |
| two-graph x³ | 27 / 243 | 54 / 486 | 4 | 0.078 / 0.0164 | 0.072 / 0.0082 | 1.08 / 2.00 |
| two-graph x⁹ (dispersed) | 243 | 486 | 4 | 0.0164 | 0.0082 | 1.99 |
| smooth cubic E(F_p) | 71 / 101 / 139 | 64–131 | 3 | 0.94–0.97 | ≤ 0.014 | 68–136 |
| prime witnesses (results/) | 7, 11, 17, 19 | 16–50 | 4–5 | — | — | 0.29, 1.09, 0.71, 0.74 |
| anneal (1..6), wave 30 | 31 | 93 | 6 | 0.075 | 0.090 | 0.83 |
| K7 witnesses (sweep) | 59–139 | 189–453 | 7 | — | — | 0.91–1.01 |
| asymmetric witnesses (W52) | 59–139 | 208–589 | 7–9 | — | — | 0.89–0.98 |
| witness ∪ cubic (Prop. 3) | 71 / 139 | 307 / 712 | 10 / 12 | — | — | 0.91 / 0.98 |
| random sets | 101 / 139 | 202 / 420 | 8 / 12 | — | — | 0.92 / 0.95 |
| q = 9 Baer / unital | 9 | 13 / 28 | 4 | — | — | 0.45 / 0.30 |

Readings:
- (NUMERICAL) Every prime witness is at or slightly **below** the null (0.89–1.01 for p ≥ 59). This repeats W5-medial
  ("random rate ≈ 1/m") for the all-triples system of actual (1..C)-sets. Sub-null rates at small q (q = 7, 9,
  17, 19) are HEURISTIC: a blocking-type anti-correlation that the one-line null ignores.
- (NUMERICAL) Structured grids are invisible in the whole-set rate even when present (K7 and witness ∪ cubic), so
  whole-set closure statistics cannot detect the curve part. This illustrates Prop. 3.
- (NUMERICAL) Two-graph excess ρ − ρ₀ ≈ 0.0082 at q = 243 for both t = 3 and t = 9, against 1/128 ≈ 0.0078
  (SKETCH bound). The char-3 family has positive grid density, consistent with forcing.
- The data cannot test a fixed-C forcing statement: for the witnesses C grows like ln p, and the null grid density
  G/n⁴ ≈ C⁵/p is still ≥ 1 at p ≤ 139 (G/n⁴ = 2–8 in `rates.tsv`).

## 5. Exactly where the proposed argument fails

1. **CB step:** the 9th point of the grid is always L3 ∩ K3 (Lemma 1). CB yields no constraint, in any characteristic.
2. **Pencil + Weil step:** Hasse–Weil controls |E_λ(F_p)|, which depends only on the 8 points. The U-sensitive pencil
   statistics differ between "closed" and "open" by one point (Lemma 2). Summed over configurations, they give the identity
   of §2, never an inequality. Weil becomes U-sensitive only if U ∩ E_λ is controlled, i.e. if U is already
   known to concentrate on cubics. That is circular (and the curve-concentration hypothesis H of W46 is vacuous
   under NO and at the random level on witnesses, W46/W52).
3. **Counting step:** closure ⇔ μ(U) ≥ δ μ(P²) for the CB-point measure μ. Bounded loads give an upper bound
   μ-mass ≤ C per line, which is a sparsity condition, and no lower bound. This is Barrier F-energy ("only an
   upper bound using the blocking condition, or a super-random lower bound, could contradict").
4. **Logical position:** whole-set forcing cannot be converted into a contradiction more cheaply than NO_{C−3}
   (Prop. 3, Cor. 3a). Residual forcing is NO_4 (Prop. 4, conditional). 3^r is not the obstruction (Prop. 5), so
   no "fails at 3^r" barrier exists for the forcing step. The obstruction is that the forcing step *is* the problem.

Answer to the track question: **no positive closure rate is obtained, and none can come from CB / cubic pencils /
Weil**. The required input is equivalent (conditionally) to NO_4.

## 6. Untried variants (for the log)

- Higher-degree analogue: the 4×4 grid / quartic pencils (Chasles–CB for complete intersections of type (4,4)).
  The same tautology argument applies (the 16th point is determined), so it is expected to be dead. Not run.
- A μ-concentration statement that uses the **blocking** condition (not only the cap): e.g. the dual load on the CB
  points of the dual grids. This is the only door Barrier F-energy leaves open. No mechanism found.
- Exact (not sampled) G(S) for C = 4 sets at p ≤ 19 against Steiner-type nulls (random S(2,4,v)-like designs). This would quantify
  the sub-null anti-correlation. Not run.

## 7. Files

- `scripts/ff.py` — GF(p), GF(3^r) arithmetic and plane helpers.
- `scripts/cb_check.py` — Lemma 1 / Lemma 2 checks over F_p (`out/cb_check.txt`, < 1 min).
- `scripts/grid_rate.py` — importance-sampled closure rate, null, Δ and G/n⁴ for a set (witness file or a named family).
- `scripts/run_rates.py` — the table of §4 (`out/rates.tsv`, about 1.5 min).
- `scripts/twograph_t.py` — line-load check of S_t (`out/twograph_t.txt`).
Reproduce: `cd scripts && python3 -B run_rates.py && python3 -B cb_check.py 31 20 && python3 -B twograph_t.py 5 9`.
