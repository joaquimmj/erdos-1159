# Wave 59, track S1b: sets invariant under a Singer subgroup (Strategy 1, structured class K_Singer)

Status: research memo, reviewed (review.md, required edits 1–5 applied; review_deepen2.md for deepen2.md); Theorem B (no curve of degree < √d) separates the class from AGY (arXiv:2510.15332, DCC 94 (2026) 217) but gives no bound on C; the window d ≤ Cq needs Conjecture J. Not a route to proof.

Date: 13 December 2026. One core, nice 19, about 35 min of compute in total. Scripts are in `scripts/` (run them from
that directory). Raw output is in `data/`. Labels: **solid** (proof given here and checked numerically),
**computed** (exhaustive solver or enumeration output, no certificate), **heuristic**, **refuted**.

## 0. Prior work respected (read first)

- **Asgarli–Ghioca–Yip, arXiv:2510.15332 v2, Des. Codes Cryptogr. 94 (2026) 217 (AGY).** The abstract page and the v2
  HTML were re-read today; a summary is in `novelty_log.md` (entry 2026-12-13).
  - Thm 1.2: no blocking set from fewer than c₀ log q geometrically irreducible conics (q odd).
  - Thm 1.3: ℓ(q) → ∞, where ℓ(q) is the least number of curves of degrees in {2..d} whose union of F_q-points blocks
    (char p > d).
  - Thm 3.1: if C has total degree d̃ and reflexive components of degree ≥ 2, then C(F_q) is not blocking for q large in
    terms of d̃.
  - The words "Singer", "torus", "cyclic" and "subgroup" do not occur in the v2 HTML (checked by text search).
  - So AGY treat sets S = ⋃ C_i(F_q) of bounded total degree, or ℓ curves of bounded degree each. **Nothing below
    re-proves these statements.**
- **Repo.** Read before starting:
  - W1-A16: spectral facts (A); orbit-arc lemma (B); the exclusion d ≤ (C−1)(p+1) (C); MILP for p ≤ 107.
  - W25-singer-S1-S4: |L̂|² = q, the second-moment barrier, no pencil lemma, why the sieve fails.
  - W25b and W56: one/two/≤4-coset censuses up to p = 2003, the lottery threshold C* ≈ e(ln p − 2 ln ln p), and the
    p = 571 set as a twisted Frobenius orbit.
  - W28-P5: Proposition S, conditional on Conjecture J. W29-conjJ-lit: no theorem gives J.
  - W13-kestenband: Θ(log q) for Kestenband unions in PG(2,q²).
  - W34-c7: the q = 81 Baer orbit has φ = 1.
  - BARRIERS_INDEX rows 31, 33, 38, 45, 50, 92.

## 1. Set-up (solid; folklore, as in A16(A) and W56 Prop 1–2)

- The points of PG(2,q) are Z_N with N = q²+q+1. The lines are D + j, where D is a Singer difference set.
- H = mZ_N is the Singer subgroup of order d = N/m (index m). A set is H-invariant iff S = T + mZ_N with T ⊂ Z_m,
  |T| = k.
- Put L(x) = #{δ ∈ D : δ ≡ x mod m}. The load of a line of class j is Λ(j) = Σ_{t∈T} L(t − j).
- Facts used:
  - Σ L = q+1.
  - Σ_x L(x)L(x+h) = d + q·[h = 0], so |L̂(χ)|² = q for χ ≠ 1 (Gauss sums over F_{q³}).
  - The multiplier p maps D to a translate of D.
- Checked by `scripts/test_singer.py` for q = 2,3,4,5,7,8,9,11,13,27 and every m | N: the difference-set property,
  max ||L̂|² − q| = 0.0, and the multiplier p fixing D up to translation. Prime powers are built from a discrete-log
  table with W = F_q + F_q g, primes from the trace form.

## 2. Theorem A (the regime with order ≫ q): solid, elementary, essentially known

**Theorem A.** Let q be any prime power and H ≤ Singer of order d and index m. Let S ≠ ∅ be H-invariant with
1 ≤ |S∩ℓ| ≤ C for every line ℓ. Then:
1. C ≥ max_x L(x) ≥ (q+d)/(q+1).
2. C ≥ min over k of the least C' with (q/(q+1))·λ(1 − λ/(q+1)) ≤ (C'−λ)(λ−1), where λ = k(q+1)/m ≥ d(q+1)/N.
3. Hence C ≥ (1 − o(1))·d/q, and **C → ∞ whenever d/q → ∞**. The index m = N/d may also tend to ∞, e.g.
   d = q·log q, m ≈ q/log q.

*Proof.*
- (1) For t ∈ T, Λ(j) ≥ L(t − j) for all j, so C ≥ max L. Also max L ≥ Σ L²/Σ L = (q+d)/(q+1).
- (2) Σ_j(Λ − λ)² = qk(m−k)/m (W56 Prop 2). Since Λ ∈ [1, C], Bhatia–Davis gives Var ≤ (C − λ)(λ − 1). □

**Honest reading.** Theorem A is the size bound in disguise: a (1..C)-set has |S| ≤ CN/(q+1), and an H-invariant set
has |S| ≥ d. This is A16(C) and W56 Cor 2a, sharpened only by the explicit constants (1)–(2). Its range,
d ≥ ω(q)·q, is exactly the range where **no structure is needed**: every set of more than ω(q)·q points has mean load
→ ∞. It is stated here because the plan asks for the cleanest asymptotic statement with order and index both
unbounded. This is it, and it is cheap.

**How it goes beyond AGY (checked with Theorem B below).** An H-invariant S with d ≥ ωq lies on no curve of degree
< √d ≥ √(ωq) (sharpened after review.md from √(d/3)). So S is not ⋃C_i(F_q) for any family of total degree O(log q), and that includes AGY Thm 1.4's
blocking families of c_d log q curves. AGY's statements never apply to this class. Theorem A is still not deep.

**Numbers (computed, `data/p571.txt`, `data/summary.txt`).**
- At p = 571, for the record's subgroup (m = 453, d = 721, d/q = 1.26): maxL = 5, BD = 5. So Theorem A gives C ≥ 5;
  the record has cap 8.
- At p = 571, m = 151 (d = 2163): Theorem A gives C ≥ 8 (maxL).
- At p = 571, m ≤ 103 (d/q ≥ 5.5): Theorem A gives C ≥ 11.
- The model T = {0, 86, 271} of W56 is recovered by `scripts/p571.py`, together with its L-histogram
  {0:135, 1:152, 2:93, 3:61, 4:9, 5:3}.

## 3. Theorem B (Singer orbits avoid low-degree curves): solid, not found in the repo / literature read

**Lemma E.** Let K ≤ G (the Singer group) have order d₁. Suppose some polynomial F ≠ 0 over F̄_q is semi-invariant under
K (F∘τ = cF) and vanishes at a point of PG(2,q). Then d₁ | a² − ab + b² for some (a,b) ≠ (0,0) with |a|, |b| ≤ deg F.
In particular d₁ ≤ (deg F)² (review.md, edit 1: since a = −Δ₀, b = Δ₂, a − b = Δ₁, one has |a|, |b|, |a−b| ≤ deg F,
and on that hexagon a² − ab + b² ≤ (deg F)²; the first version wrote 3(deg F)², using the inadmissible point (e, −e)).

*Proof.*
- Over F_{q³} the Singer cycle is diagonal: z ↦ (z, z^q, z^{q²}) conjugates multiplication by g to
  diag(g, g^q, g^{q²}).
- A real point z ≠ 0 has all three eigen-coordinates nonzero, so F is not a monomial. Take two of its monomials
  I ≠ J, with Δ = I − J and ΣΔ_i = 0.
- A generator τ = diag(ω, ω^q, ω^{q²}) of K has ord ω = (q−1)d₁. Semi-invariance gives ω^E = 1 with
  E = Δ₀ + Δ₁q + Δ₂q² = (q−1)(a + bq), where a = −Δ₀ and b = Δ₂. So d₁ | a + bq.
- Since d₁ | N, b²N ≡ a² − ab + b² (mod d₁). The form a² − ab + b² (the Eisenstein norm) is positive for
  (a,b) ≠ 0 and, on the hexagon |a|, |b|, |a−b| ≤ deg F, at most (deg F)². □

**Theorem B.** If an orbit O of a Singer subgroup H of order d lies on a plane curve X of degree e (over F̄_q), then
d ≤ e². So every H-invariant nonempty set lies on no curve of degree < √d (sharpened after review.md from √(d/3)).
With A16(B)'s binomial curve, √d ≤ e_min ≲ √(4d/3): e_min is pinned within a factor 2/√3 ≈ 1.155.

*Proof.* Let F' = gcd_{h∈H}(F∘h). Since H permutes the F∘h up to scalars, F' is H-semi-invariant, and {F' = 0} ∩ O
is H-stable, hence ∅ or O.
- **Case O ⊂ {F' = 0}.** Lemma E gives d ≤ (deg F')².
- **Case O ∩ {F' = 0} = ∅.** Write F = F'R. Then O ⊂ {R∘h = 0} for all h, and gcd_h(R∘h) = 1.
  - Choose h₁, h₂, … so that Q_j = gcd(R, R∘h₁, …, R∘h_j) strictly drops in degree, down to Q_J = 1.
  - At each step, the points of O off {Q_{j+1} = 0} that are newly cut out lie on two coprime curves of degrees
    δ_j = deg Q_j − deg Q_{j+1} and ≤ deg R. By Bezout there are at most δ_j·deg R of them.
  - Telescoping gives d = |O| ≤ (deg R)² ≤ e². □

*Numerical check (`scripts/curve_degree.py`, `data/curve_degree.txt`).* The least degree e_min of a curve through one
orbit was computed exactly. The vanishing conditions are F_p-linear, so a rank computation mod p decides this over
F̄_p.
- Range: 40 (p, d) pairs, 13 primes p ≤ 79, d ≤ 250, three cosets each.
- No violation. min e_min/√(d/3) = 1.85 (i.e. e_min/√d ≥ 1.07) and max e_min/√(4d/3) = 1.00. The review added
  (31, 331) → 21 and (43, 631) → 29, both in [√d, √(4d/3) + 0.1].
- So the truth is e_min ≈ √(4d/3), the binomial-curve degree of the orbit-arc lemma A16(B). Theorem B is off only by
  the constant 2/√3 (after the review's sharpening; the first version said 2).

**What Theorem B says against AGY (the check the plan requires).** Suppose S is invariant under a Singer subgroup of
order d and S ⊂ ⋃_{i≤ℓ} C_i(F̄_q) with deg C_i ≤ δ. Then ℓδ ≥ √d. Hence:
- (i) for d → ∞, no member of K_Singer lies in AGY's class (bounded ℓ and δ), even as a subset;
- (ii) members with d ≥ (log q)^{2+ε} are not covered even by Thm 1.3/1.4-type families of O(log q) curves of bounded
  degree.

The contrast with the split torus is sharp. For K_r = {diag(t, t^r, 1)} the orbits are the curves y = c x^r, so the
class with bounded r *is* AGY's class (W25 Theorem K). For Singer subgroups no orbit of size d lies on a curve of degree
o(√d), because q² + q + 1 ≡ 0 (mod d) and a + bq ≡ 0 forces the norm a² − ab + b² ≡ 0.
Novelty: not found in the repo / literature read. A16(B) is the closest statement (lines only).

## 4. Where Strategy 1 stops for Singer subgroups (solid as a statement of what is and is not proved)

- **The window.** Theorem A leaves d ∈ [ω(q), (C−1)(q+1)], i.e. index m ∈ [q/C, N/ω].
- **Second moment.** Inside the window, everything provable from magnitudes |L̂| = √q is the second moment, which gives
  exactly C ≥ 4 (W25 S2, W56 Prop 2).
- **Next layer.** Moment 3 is the cyclotomic-number / Jacobi-sum layer (Conjecture J, W28-P5). No theorem supplies it
  (W29).
- **Proved here.** In the window no NO statement is proved. The Theorem A bounds in the window of the exact table (§6) never exceed 6.
- **Robust form (solid, one line, recorded so nobody retries it).** For *any* (1..C)-set S and any H, the coset
  densities f(c) = |S ∩ (c+H)|/d satisfy (q/m)·Σ_c (f(c) − f̄)² ≤ (C − λ)(λ − 1), with λ = (q+1)|S|/N (same proof
  as Theorem A(2)).
  - For 0/1 densities this is Theorem A(2). For general S it only bounds the coset-density variance by O(C²/q).
  - A density increment of relative size O(1) on a constant fraction of cosets is far inside this bound. So bounded
    loads give no Singer-coset increment through moments ≤ 2.

## 5. The class is empty on many primes (computed for p ≤ 10⁵; heuristic beyond)

The window is non-empty iff N = p²+p+1 has a divisor d with d₀ ≤ d ≤ N/d₀. The smaller factor of a pair is ≤ √N, so the
upper end (C−1)(p+1) never matters. This was checked: the C = 6, 8, 12 columns are identical.

`scripts/window_stats.py`, `data/window_stats.txt`:

| primes in | # | N prime or 3·prime | no divisor in [10, N/10] | no divisor in [100, N/100] | no divisor in [⌊√p⌋, N/⌊√p⌋] (order bound 7(p+1)) |
|---|---|---|---|---|---|
| 10–99 | 21 | 52% | 67% | 100% | 48% (exact √p: 57%, review.md) |
| 100–999 | 143 | 21% | 28% | 64% | 37% |
| 10³–10⁴ | 1061 | 18.5% | 23% | 42% | 38% |
| 10⁴–10⁵ | 8363 | 14.5% | 18% | 31% | 36% |

Consequences:
- On these primes K_Singer is empty. A Strategy-2 conjecture whose structured class is K_Singer alone then says
  "no (1..C)-set at p", which is the whole problem with no structure used.
- The N-prime proportion decays slowly. Bateman–Horn predicts infinitely many primes with p²+p+1 prime (heuristic).
- About 36% of primes ≤ 10⁵ have no Singer subgroup with order and index both ≥ √p.
- **So K_Singer can only be one component of the class K in Strategy 2. It cannot be the whole class.** Examples: 5, 17,
  41, 59, 71, 89, 101, 131 have no index m ≤ 2p+2 at all.

## 6. Exact minimum cap over all coset unions of small index (computed; CP-SAT, one worker, 20–60 s per instance)

`scripts/minC.py` minimises C over all T ⊂ Z_m (any k, 0 ∈ T). Every T found is re-checked by direct load computation.
Lower bounds: maxL, BD (Theorem A) and the solver bound. Range: all primes 5 ≤ p ≤ 400 and all m | N with
2 ≤ m ≤ 2p+2 (175 instances: 163 OPTIMAL, 12 FEASIBLE with a gap), plus q = 9, 27, 81. Full table: `data/summary.txt`.

**Per-prime minimum over m ≤ 2p+2** (exact unless a lower bound is shown):

| p | best m | min C | p | best m | min C | p | best m | min C |
|---|---|---|---|---|---|---|---|---|
| 7 | 3 | 4 | 79 | 21, 147 | 6 | 191 | 169, 217 | 8 |
| 11 | 19 | 4 | 83 | 19 | 8 | 211 | 403 | ≤ 9 (≥ 4) |
| 13 | 3 | 7 | 107 | 91 | 7 | 229 | 181, 291 | ≤ 8 (≥ 5) |
| 29 | 13 | 8 | 137 | 259 | ≤ 8 (≥ 4) | 277 | 57, 133, 193, 399 | ≤ 9 (≥ 6) |
| 37 | 67 | 6 | 149 | 103, 217 | ≤ 8 (≥ 4) | 283 | 73, 219 | ≤ 8 (≥ 5) |
| 47 | 61 | 6 | 163 | 133, 201 | 8 | 359 | 259 | ≤ 8 (≥ 5) |
| 61 | 97 | 7 | 181 | 139, 237 | ≤ 8 (≥ 5) | 373 | 91, 273, 511 | ≤ 9 (≥ 5) |
| 67 | 21 | 6 | | | | | | |

- Agreement with earlier work: (61, m = 13, d = 291) cap 11 = A16; (67, m = 21) cap 6 with 217 points and
  (79, m = 147) cap 6 with 301 points are the known sets; p = 571, m = 453 has the single cap-8 class of W56.
- For d/q ≥ 3 the optimum is a single coset with C = maxL whenever one coset blocks (Theorem A(1) is tight). In 9
  instances L has zeros and the optimum uses k = 2 above maxL, e.g. (23, m = 7): 10 against maxL 5.
- Against the k ≤ 4 census of W56 (`census_{a,b}.jsonl`, 71 comparable (p, m) instances), general k is better at 4:
  (61, 97): 7 vs 9 (k = 6); (163, 201): 8 vs 9 (k = 5); (229, 291): ≤ 8 vs 12; (277, 399): ≤ 9 vs 11. None of these
  beats the repo record for its prime, so no new upper bound arises.
- **Inside the window** (d/q ≤ 1.3, 28 instances) the optima are 4–10 with k = 3..9. The Theorem A lower bounds
  (maxL, BD) there are only 4–6. That gap is the open problem.

**q = 9, 27, 81 (the char-3 control).**

| q | N | m (d) | min C over coset unions | structure |
|---|---|---|---|---|
| 9 | 91 = 7·13 | 7 (13) | **4**, k = 1 | one Baer subplane PG(2,3): loads 1 or 4 |
| 9 | | 13 (7) | **4**, k = 3 | three Kestenband 7-arcs |
| 27 | 757 prime | — | class empty | no subgroup with 1 < d < N |
| 81 | 6643 = 7·13·73 | 7 (949) / 13 (511) | 13 / 9 (k = 1) | Theorem A regime |
| 81 | | 73 (91) | 10, k = 1 | Baer subplanes PG(2,9): cap s+1 = 10 |
| 81 | | 91 (73) | 8, k = 5 | Kestenband (W1-B20 value 8 reproduced) |
| 81 | | 511 (13), 949 (7) | ≤ 8 (lower bound 4, not resolved) | PG(2,3)-subplanes / bounded order |
| 243 | 59293 = 13·4561 | 13 (4561) | ≥ (q+d)/(q+1) → **≥ 20** (Theorem A) | d = 13 is bounded order |

**Through which subgroup does q = 3^r escape?**
- **q = 9:** through both subfield subgroups, of orders s²+s+1 (Baer) and s²−s+1 (Kestenband) with s = 3. Each
  reaches c(PG(2,9)) = 4.
- **q = 81:** the Baer orbits give cap s+1 and the Kestenband unions give 8 (Θ(log q) by W13).
- **q = 27 and q = 243:** no proper Singer subgroup with order and index both > 13 exists.
- So **the cap-4 sets of PG(2,3^r) (Bruen–Fisher, two-graph family) are not Singer-structured for r = 3, 5** (empty
  class); for r = 4 this holds modulo the two unresolved bounded-order indices m = 511, 949 (≥ 8 for m ≤ 91; review.md,
  edit 2). Their
  escape is through the char-3 additive/cubic structure (AGY's p > d hypothesis, Bruen–Fisher cubics), not through
  Singer subgroups.
- The only Singer-type escape is the subfield one, which needs q to be a square or to have a proper subfield. At a
  prime q no subfield subplane or Kestenband subgroup exists. This is the "no proper subfield" input. Theorem A and the
  Baer/Kestenband caps show it only matters at bounded q.

## 7. How this plugs into the chain, and which step fails at q = 27

- **Strategy 1, Singer part.**
  - Proved: Theorem A (C → ∞ for d/q → ∞, any q). Every step holds at q = 27, vacuously, since N = 757 is prime.
  - Proved: Theorem B, which places the class outside AGY.
  - Not proved: the window d ≤ Cq, which is exactly W28's conditional Proposition S (Conjecture J).
- **Strategy 2.** Take the conjecture "every (1..C)-set at prime p has a density increment on a member of K". Its Singer
  component is empty at q = 27, so it is false there for that component alone. More importantly, it is empty at about
  15–36% of primes (§5). The conjecture must therefore carry its full weight through other components (torus, curves)
  at those primes.
- **The step that fails at q = 27 is the Strategy-2 conjecture, not any Singer statement.** PG(2,27) has cap-4 sets and
  no Singer substructure. Any valid S2 must use primality (or "no proper subfield") to rule out q = 27. Singer
  subgroups cannot supply that: at primes they behave like the 3-power case minus the subfield subgroups, and those
  only help at q = 9.
- Under S2 + Conjecture J (W28) the Singer component would close the window λ ∈ [λ₀, C]. Neither is proved, and
  Theorem A adds nothing inside the window.

## 8. Summary by strength

- **Solid:**
  - Theorem A, with explicit constants (essentially A16(C) and W56; cheap).
  - Lemma E and Theorem B: a Singer orbit of size d lies on no curve of degree < √d (sharpened from √(d/3) by the
    review); numerically e_min ≈ √(4d/3).
    Not found in the repo / literature read.
  - The robust-variance remark of §4. It is a no-go, not a result.
  - |L̂|² = q and the multiplier checks at q ≤ 27.
- **Computed:**
  - The exact table for p ≤ 400, m ≤ 2p+2: 163 optimal and 12 gap instances, no certificates.
  - q = 9: Singer min = 4 for both m. q = 27: empty. q = 81: 8 / 10 / 13 / 9, with two unresolved bounded-order
    indices.
  - Window emptiness for p ≤ 10⁵.
- **Heuristic:** infinitely many primes with K_Singer empty (Bateman–Horn).
- **Refuted / closed:**
  - "Singer subgroups explain c(PG(2,3^r)) = 4". False for r = 3, 5; for r = 4 modulo m = 511, 949 (unresolved);
    true at q = 9.
  - "K_Singer can serve as the whole class K of Strategy 2". False on about 1/3 of primes ≤ 10⁵.

**ROUTE TO PROOF: no.**
- The only unconditional NO statement for Singer-invariant sets (Theorem A) lives where the size bound already
  suffices.
- Inside the window d ≤ Cq the problem is the Jacobi-phase Conjecture J, for which no tool exists.
- The class is empty on a large set of primes, so it cannot carry Strategy 2.
- Theorem B is a genuine (small) structural fact separating Singer from AGY's and the torus classes. It does not give
  any lower bound on C.

## 9. TRIED_LOG entry draft

### W59-S1-singer — Singer-subgroup-invariant sets: Theorem A, curve avoidance (Theorem B), window emptiness, exact table
- **Wave / dir:** wave 59, 2026-12-13_wave59_s1_singer_invariant
- **Direction:** NO (Strategy 1, structured class K_Singer), with data
- **Method & exact parameters:**
  - Coset-union model T + mZ_N; AGY (arXiv:2510.15332 v2, DCC 94 (2026) 217) Thms 1.2, 1.3, 3.1 re-read first.
  - Theorem A: maxL ≥ (q+d)/(q+1), plus Bhatia–Davis.
  - Lemma E: the Eisenstein-norm divisibility d₁ | a² − ab + b². Theorem B: gcd/Bezout telescoping.
  - e_min checked by rank mod p: 40 pairs, p ≤ 79, d ≤ 250.
  - CP-SAT min-cap over all T for every m | N with m ≤ 2p+2, primes 5..400 (175 instances, 20 s each), and q = 9, 27, 81
    (60 s).
  - Divisor-window statistics for primes ≤ 10⁵ (sympy).
  - About 35 min, one core.
- **Outcome:**
  - SOLID: Theorem A, i.e. C ≥ (1−o(1))d/q, so C → ∞ for d/q → ∞ with index → ∞. It is the size bound; known in
    substance (A16(C), W56 Cor 2a).
  - SOLID: Theorem B. An orbit of a Singer subgroup of order d lies on no curve of degree < √d (data:
    e_min ≈ √(4d/3)). So K_Singer is disjoint from AGY's bounded-degree class for d → ∞, unlike K_r. Not found in the
    repo / literature read.
  - COMPUTED: exact Singer min caps for p ≤ 400 and m ≤ 2p+2 (163/175 optimal). Inside the window the optima are
    4–10 against Theorem A bounds 4–6. General k beats the k ≤ 4 census at 4 (p, m) instances, but no new record.
  - COMPUTED: q = 9 gives min 4 through both subfield subgroups (Baer m = 7, Kestenband m = 13). q = 27 has an empty
    class (N = 757 prime). q = 81 gives ≥ 8 for m ≤ 91; m = 511, 949 are unresolved and of bounded order. q = 243 has
    an empty class in the window.
  - The window is empty (no divisor of p²+p+1 in [√p, N/√p]) for 36% of primes in 10⁴..10⁵. N is prime or 3·prime
    for 14.5%.
  - REFUTED: "Singer structure explains c(PG(2,3^r)) = 4" (r = 3, 5; r = 4 modulo m = 511, 949; true at q = 9), and "K_Singer alone can be Strategy 2's
    class".
- **Why it stopped:**
  - The proved regime is the trivial size regime.
  - The window d ≤ Cq needs Conjecture J (W28/W29); the robust second-moment form gives nothing.
  - The step that fails at q = 27 is the Strategy-2 conjecture, not any Singer statement.
  - ROUTE TO PROOF: no.
- **Untried variants:**
  - Close the remaining factor 2/√3 in Theorem B (√d ≤ e_min ≲ √(4d/3); lattice minimum of a + bq ≡ 0 mod d).
  - A version of Theorem B for torus subgroups with no short vector (the analogue of the Eisenstein norm is the
    plain lattice), to delimit AGY for K_torus.
  - Resolve q = 81, m = 511 and 949 with a longer or certified run.
  - Combine K_Singer with K_torus and check whether their union is non-empty at every prime (the divisors of p−1,
    p+1 and p²+p+1 together).
