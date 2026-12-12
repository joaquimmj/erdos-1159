# W30-sumproduct, deepening: Theorem F made explicit, the power-saving version, and the characteristic test

Date: 2026-12-12. This continues memo.md and review.md in this directory. §1 lists the 9 required review
edits; they have now been applied to memo.md.

Status: research memo, reviewed (review_deepen.md); Theorem F-explicit, Prop Q and Prop K confirmed, Theorem F
filed as Barrier F-energy, no route to a proof. Review errata E1–E5 applied.
Labels: **solid** (proved here, or proved from a cited theorem whose statement is quoted),
**solid modulo constants** (the cited theorem's statement is quoted, but its numerical constants are
recalled, not checked against the paper), **heuristic**, **refuted**, **data**.
Compute: one core, nice 19, about 28 CPU-minutes in total. Scripts are in `scripts/dq_*.py`; output is in
`out/deepen_*`.

## 0. Summary and verdict

* **Theorem F, explicit (solid modulo constants, §2).** Using Sanders' Bogolyubov–Ruzsa lemma in place of
  Green–Ruzsa: there are absolute constants b ≥ 1 and c > 0 such that for every (1..C)-set S in PG(2,p),
  with p ≥ p₀(C), and every line ℓ, with N = |S∖ℓ|,

      E₊(S∖ℓ) ≤ N³ · exp(−c·(log N/(1+log C))^{1/b}).

  So κ_C(p) ≥ exp(c′(log p)^{1/b}). That is sub-power but faster than any power of log p; it is not
  tower-slow. The Green–Ruzsa route alone gives κ_C(p) ≥ (log p)^{c}. Φ(C,K) and the properness loss are
  written out in §2.
* **Theorem F-quant (power saving): not proved (§3).** What is solid is an *upper limit* on the
  possible exponent saving. Generic projections of the box {0..C−1}^d into F_p² have ≤ C points on every
  line and energy exactly N^{3−δ*_C}, with δ*_C = 3 − log((2C³+C)/3)/log C (0.415, 0.320, 0.270, 0.240
  for C = 2, 3, 4, 5). This was verified exactly at p = 10⁹+7 for N up to 256. So any F-quant has
  δ(C) ≤ δ*_C < 1/2. The Rudnev point–plane route was examined. The energy equation is linear, and the
  "≤ C per line" input is a determinant condition. No encoding was found that is not trivial: the
  midpoint-pencil encoding gives only E ≤ C^{O(1)}N³ (§3.3).
* **KILL criterion 2 holds (solid, §4).** Let A = S∖ℓ be the affine part of any (1..C)-set at the window
  centre, N = Kq. Then E₊(A) ≥ max(2N²−N, N⁴/q² + N²(1−N/q²)²/(1−q⁻²)) ≈ (1+K²)N². The random level is
  (2+K²)N². Any bound N^{3−δ} with δ < 1 lies above the random level by the factor N^{1−δ}/(2+K²) → ∞.
  For example, with the most optimistic admissible δ = δ*_4 = 0.270, the factor is 8 at p = 101 and 6600
  at p ≈ 10⁶ (K = 2). A bound with δ ≥ 1 is impossible. So no energy upper bound of power-saving type can
  ever contradict anything. The only way to use one would be a super-random *lower* bound
  E ≥ N^{3−δ}. Measured energies are at or below random in every chart: q = 25 (cap 5) and q = 49 (cap 6,
  where p = 7 > C) are both below all random samples, as were p = 7..19 in the review. **Theorem F is filed
  as a barrier (Barrier F-energy), not as a route.**
* **Test (ii) passes (solid, §5).** The char-3 subgroup H = {(x,x³)} ⊂ F₂₇² breaks exactly step (i) of
  Theorem F. That is the only step where the characteristic enters, and the inequality ℓ ≤ C·f(K) becomes
  3 ≤ 3·1, an equality.
* **Test (iii), "char > C" or "q prime" (data, §6).** Cap-4 sets in PG(2,25), PG(2,49), PG(2,121)
  (p = 5, 7, 11 > 4) were searched under 54 invariant classes, all new except the q = 25 singer3 class. Results: 38 INFEASIBLE
  (3 of them trivially, through a perspectivity of order > 4), 16 UNKNOWN at 25–150 s, and **no cap-4 set found**. A positive control (q = 25, C = 5, Singer order 7)
  is found in 1 s. KILL criterion 1 was not triggered. The question stays open. Theorem F, being
  characteristic-only, would apply verbatim to PG(2,p^k) with p > C·f(K) (§6.2).

ROUTE TO PROOF: no. Theorem F is a correct characteristic-sensitive statement, but it bounds energy from
above, and any such bound lies above the random level at the window centre (§4).

## 1. Errata to memo.md (the 9 required review edits; applied to memo.md)

1. Replace "for every 3^r" / "for all 3^r" (in §0, §4 and the TRIED_LOG draft) with "for every odd r".
   The two-graph set is a (1..4)-set only for r odd (q = 27, 243). At q = 81 it has max load 6 and 1440
   empty affine lines.
2. In the §4 proof of Theorem F, replace "Tao–Vu, Additive Combinatorics §3.6 (from memory)" with Tao–Vu,
   arXiv math/0701005, Thm 1.17 / Cor 1.18 (proper symmetric coset progressions). Symmetrise the
   Green–Ruzsa progression first (loss 2^d) and use segment length 2N_i+1 in step (ii). Update §9 and the
   TRIED_LOG "constants to check" accordingly. §2 below is the corrected proof.
3. In the §5 proof of Theorem T, "a coset of F₃ or of F_q" becomes "a dilate ξ·F′ of a subfield
   F′ ∈ {F₃, F_q}".
4. In the §5 scale gap, "k ≪ √p, no 3 collinear" becomes "k ≪ p^{1/3} for no collinear triples;
   k ≤ p^{1−2/(C+1)−ε} for ≤ C per line". Justify |A_ℓ| > q by Bruen (s ≥ q+√q+1) together with C ≤ √q,
   or by Blokhuis for prime p.
5. In §6, the Hölder/Parseval bound becomes N⁴/q² + N²(1−N/q²)²/(1−q⁻²) ≈ (1+K²)N², and the window becomes
   [max(2N²−N, N²+N⁴/q²), N³/κ_C(p)]. Relabel "solid: no energy lower bound beyond…" as heuristic, or
   restate it as "the identities fix only Σ_{m,t≠0}|ĝ_m(t)|²".
6. In §0, split "Refinement (solid, small)". "All known obstructions have char ≤ C" is solid (data).
   "A NO proof need not use the absence of subfields" is heuristic. §6 here adds data but does not settle it.
7. In §3, "unique point" becomes "one of two cap-4 completions, (0:1:0) or (1:0:0)".
8. In §3 and §0, note that the random baseline is one sample per row. Quote the corrected range 0.86–0.97
   for p ≤ 19, and replace "at the random level" with "at or slightly below the random level (below all 20
   random samples for p = 7..19)". The same holds for q = 25 and 49 here (§4.2).
9. In §5, Hart–Iosevich–Solymosi becomes "Hart–Iosevich (A·A + A·A ⊇ F_q^* for |A| > q^{3/4};
   attribution not checked against the primary source)".
Nits: keep "up to O(C) exceptions" in the Lemma 1 summary and "char > C·f(K)" in the refinement.

## 2. Theorem F with explicit Φ(C,K), properness loss and κ_C(p)

**Cited inputs.**
* (S) Sanders, arXiv 1011.0107 (abstract quoted): "if A is a finite subset of an abelian group with
  |A+A| < K|A|, then 2A−2A contains an O(log^{O(1)} K)-dimensional coset progression M of size at least
  exp(−O(log^{O(1)} K))|A|." Write d ≤ c₁ log^{a}(K+2) and |M| ≥ exp(−c₁ log^{a}(K+2))|A|, with a, c₁
  absolute.
* (TV) Tao–Vu, arXiv math/0701005, Thm 1.17 / Cor 1.18 (statement recalled; constants to check). A
  symmetric coset progression Q of rank d is contained in a proper symmetric coset progression Q′ of rank
  ≤ d with |Q′| ≤ λ(d)|Q|. The recalled Tao–Vu bound is λ(d) = d^{O(d²)}; below we use the safe
  overestimate λ(d) = exp(O(d³ log(d+1))). Only "λ depends on d alone" is used.
* (R) Ruzsa covering and Plünnecke: |A+M| ≤ |3A−2A| ≤ K⁵|A|, so A ⊂ X + (M−M) with
  |X| ≤ K⁵|A|/|M|.
* (BSG) Balog–Szemerédi–Gowers with polynomial bounds: E₊(A) ≥ |A|³/K gives A′ ⊂ A with
  |A′| ≥ |A|/(c₂K^{c₂}) and |A′+A′| ≤ c₂K^{c₂}|A′|.

**Theorem F-explicit (solid modulo constants).** Let A ⊂ F_q² have ≤ C points on every line,
|A+A| ≤ K|A|, and char F_q = ℓ. Put x₀(K) = K⁵exp(c₁log^{a}(K+2)), d = d(K), and
f(K) := x₀(K)·λ(d)·K⁸. If ℓ > C·f(K), then

  |A| ≤ Φ(C,K) := x₀(K)·(C·f(K))^{d(K)} = exp(O(log^{b}(K+2)·(1+log C))), with b = 4a+1 absolute.

*Proof.* By (S) and (R), A ⊂ X + Q, where Q = M − M is a symmetric coset progression of rank d,
|Q| = |M−M| ≤ |4A−4A| ≤ K⁸|A| (Plünnecke; this does not need M proper), and |X| ≤ x₀. By (TV),
Q ⊂ Q′ = P′ + H, proper, of rank ≤ d, with |Q′| ≤ λ(d)K⁸|A|. Some translate x + Q′ contains ≥ |A|/x₀ points of A.
(i) Suppose H ≠ 0. Pick 0 ≠ v ∈ H. Since H is an F_ℓ-subspace, x + Q′ is a disjoint union of |Q′|/ℓ
segments {y + tv : t ∈ F_ℓ}, each contained in a line. So |A∩(x+Q′)| ≤ C|Q′|/ℓ. Hence
|A|/x₀ ≤ Cλ(d)K⁸|A|/ℓ, that is, ℓ ≤ C f(K). This contradicts the hypothesis, so H = 0.
(ii) Now P′ = {x₁ + Σ n_i v_i : |n_i| ≤ N_i} is a proper GAP. For each i, x + P′ is the disjoint union of
|P′|/(2N_i+1) segments in direction v_i, each on a line, so |A|/x₀ ≤ C|P′|/(2N_i+1). Hence
2N_i+1 ≤ C x₀|P′|/|A| ≤ C f(K), and |A| ≤ x₀|P′| ≤ x₀(C f(K))^d. The exponent: log x₀ = O(log^{a}K),
log λ(d) = O(d³ log d) = O(log^{3a+ε}K), and d·log(C f) = O(log^{a}K·(log C + log^{3a+ε}K)). ∎

**Corollary (energy form, solid modulo constants).** For a (1..C)-set S in PG(2,p) and any line ℓ,
with N = |S∖ℓ|: E₊(S∖ℓ) ≤ N³·exp(−c(log N/(1+log C))^{1/b}) once p ≥ p₀(C).
*Proof.* Write E = N³/K and apply BSG. A′ inherits ≤ C points per line. Theorem F-explicit with K′ =
c₂K^{c₂}. Case split on the characteristic hypothesis. If p ≤ C·f(K′) = C·exp(O(log^{3a+1+ε}K)), then
log K ≥ c(log(p/C))^{1/(3a+1+ε)} ≥ c′(log N)^{1/b}, because N ≤ Cp + C. Otherwise Theorem F-explicit
applies and gives N/(c₂K^{c₂}) ≤ Φ(C,K′), so log N ≤ O(log^{b}K·(1+log C)). In both cases the bound
holds for p ≥ p₀(C). ∎
With Green–Ruzsa (d ≤ c K⁴ log(K+2) and f₀ ≤ exp(cK⁴log²(K+2)), recalled) one gets only
κ_C(p) ≥ (log p)^{c}.

## 3. Theorem F-quant (power saving): status

### 3.1 Statement (open)

**F-quant.** For p > p₀(C), every A ⊂ F_p² with ≤ C points per line satisfies E₊(A) ≤ |A|^{3−δ(C)}, with
δ(C) > 0. Not proved here, and no proof was found in the literature read. Over F_p one would need
polynomial-Freiman–type bounds for F_p² with p large. Gowers–Green–Manners–Tao cover bounded torsion and
torsion-free groups, not F_p² with p → ∞ at |A| ≈ p. Even polynomial Freiman bounds, used through the
argument of §2, give only K ≥ exp(c√(log N)). The loss comes from d = O(log K) times the side length.

### 3.2 Upper limit on δ(C) (solid; `scripts/dq_cube.py`, `out/deepen_cube.txt`)

**Proposition Q.** Let C ≥ 2 and d ≥ 1, and let v₁,…,v_d ∈ F_p² be uniform random. The set
B = {Σ n_i v_i : 0 ≤ n_i < C} has, with probability ≥ 1 − 3C^{3d}/p, exactly C^d points, ≤ C points on
every line, and E₊(B) = ((2C³+C)/3)^d = |B|^{3−δ*_C}.
*Proof.* The energy of {0..C−1} is Σ_s r(s)² = C² + 2Σ_{k<C}k² = (2C³+C)/3, and energy is multiplicative
over the coordinates, provided the map Z^d ⊃ {0..C−1}^d → F_p² is a Freiman isomorphism of order 2. This
fails only on a linear event Σε_iv_i = 0 with ε ∈ {−2(C−1)..2(C−1)}^d∖0, which has probability
≤ (4C−3)^d/p² summed, negligible when C^{3d} < p. Three points a, b, c of the box are collinear in F_p² iff
Σ_{i<j}(ε_iη_j − ε_jη_i)·det(v_i,v_j) = 0, where ε = b−a and η = c−a. If ε and η are not parallel in
Z^d, this is a non-zero quadratic polynomial in the coordinates of the v's, with coefficients of size
< 2C² < p. By Schwartz–Zippel it vanishes with probability ≤ 2/p. Union over ≤ C^{3d} triples. If ε and
η are parallel, the three points lie on a lattice line of Z^d, which meets the box in ≤ C points. ∎
Numerics at p = 10⁹+7: (C,d) = (2,6), (2,8), (3,4), (3,5), (4,3), (4,4), (5,3). In every case the energy
equals the formula exactly and the max load is exactly C. Exponents 2.585, 2.680, 2.730, 2.760, so
δ*_C = 0.415, 0.320, 0.270, 0.240. The same sets exist over R, so F-quant is not a characteristic
phenomenon at sizes ≤ p^{1/3}. Characteristic enters only through subgroups (§5).

### 3.3 The Rudnev route (heuristic: no encoding found)

Rudnev (arXiv 1407.0426, abstract quoted): for m points and n planes in P³(F) with m ≥ n and n = O(p²),
the number of incidences is O(m√n + mk), where k is the maximal number of collinear planes. The trivial
bound it improves is mn. To use it, E₊ must be an incidence count whose trivial bound is N³. Attempts:
(a) Midpoints: E = Σ_m s(m)² with s(m) = |A ∩ (2m−A)|. Every symmetric pair lies on a line through m
carrying ≤ C points, so s(m) ≤ C·#(spanned lines through m). Bounding the number of rich midpoints by
point–line incidences with the ≈ N²/2 spanned lines (each 2..C-rich) gives, even with Szemerédi–Trotter
over R, |{m : s(m) ≥ t}| ≪ C³N⁴/t³ + CN²/t. Summed, this is E ≪ C^{O(1)}N³. It is trivial because the
lines carry only O(C) points each.
(b) E₊ = #{a+b−c ∈ A} is a 6-dimensional linear count. It has no bilinear form, so neither point–plane
nor point–line bounds apply to it.
The "≤ C per line" input is the determinant condition det(b−a, c−a) ≠ 0 on (C+1)-tuples. A Rudnev-type
proof would need an inequality "few collinear (C+1)-tuples ⇒ E₊ ≤ N^{3−δ}". By Proposition Q, any such
inequality has δ ≤ δ*_C. No such inequality was found. Label: heuristic.

## 4. The kill: energy upper bounds never contradict (solid)

### 4.1 Proposition K

Let S be a (1..C)-set in PG(2,q), ℓ a line, A = S∖ℓ, N = |A|, and K = N/q. Then
(a) E₊(A) ≥ max(2N²−N, N⁴/q² + N²(1−N/q²)²/(1−q⁻²)) = (1+K²−o(1))N².
(b) The random level is 2N² + N⁴/q² = (2+K²)N².
(c) For every δ < 1, N^{3−δ}/((2+K²)N²) = N^{1−δ}/(2+K²) → ∞ as q → ∞ with K ∈ [1, C] fixed.
(d) No bound E₊(A) ≤ N^{3−δ} with δ > 1 can hold, by (a). With δ = 1 it would assert energy
O(N²) = O(random level), which is the observed behaviour, not a contradiction.

*Proof.* (a) 2N²−N counts the trivial solutions. Parseval in F_q² gives Σ_{ξ≠0}|Â(ξ)|² = q²N − N².
Cauchy–Schwarz over the q²−1 non-zero ξ and E₊ = q⁻²Σ_ξ|Â(ξ)|⁴ give the second term. (b) is the
expectation for a uniform N-set, up to lower-order terms. (c) and (d) are arithmetic. ∎

Note: (a) is a universal Parseval bound, valid for *every* N-subset of F_q², not only for (1..C)-sets.

**Consequence (solid).** An energy upper bound proved from "≤ C per line" alone is satisfied by every
actual ≤C-per-line set of size N (for example, unions of ⌊C/2⌋ translated parabolas give K = ⌊C/2⌋), so it
can never fall below (a). An energy route can contradict only if its upper bound uses the blocking
condition (≥ 1 point per line); such a bound would itself be a direct non-existence proof, and nothing here
supplies one. This is what Barrier F-energy records. In particular, an argument "upper bound on E₊ from Theorem F or F-quant, combined with a lower
bound on E₊ from bounded loads" yields a contradiction only if the lower bound is ≥ N^{3−δ}, that is,
super-random by a factor N^{1−δ}. The only lower bound provable from the moment identities is (a). The
judge's test (i), "the exponent must beat the trivial 3 and the random level 2+o(1)", therefore fails for
every admissible δ ≤ δ*_C < 1. Numerically (`out/deepen_window.txt`), the factor N^{1−δ*}/(2+K²) is 8
(p = 101), 229 (p ≈ 10⁴) and 6600 (p ≈ 10⁶) for C = 4 and K = 2, and similarly for C = 5 and 8.
**Theorem F/F-quant can never contradict anything; it is filed as Barrier F-energy.**

### 4.2 Energy of sets found in characteristic > C (data; `out/deepen_energy.jsonl`)

All q²+q+1 lines were scanned. The random baseline is the max over lines, for 10 samples (q = 25) or 5
samples (q = 49).

| set | q, p | s | loads | e_max | E/N² at e_max | random level /N² | lower bound /N² | random e_max (range) |
|---|---|---|---|---|---|---|---|---|
| Singer-7 invariant | 25, 5 | 63 | 1..5 | 0.1257 | 7.79 | 8.15 | 6.96 | 0.1288–0.1327 |
| Singer-19 invariant | 49, 7 (p > C) | 152 | 1..6 | 0.0747 | 11.28 | 11.50 | 10.38 | 0.0755–0.0760 |

Both sets have max-energy charts *below every random sample*, and E/N² lies between the lower bound of
4.1(a) and the random level. The q = 49 set is a bounded-cap set in characteristic p = 7 > C = 6. It is
additively unstructured, as Theorem F predicts, and is indistinguishable in energy from the prime
witnesses. Validation of the energy code: the two-graph set at q = 27 gives e(z=0) = 0.2917
(`out/deepen_validation.txt`), matching memo.md and review.md.

## 5. Test (ii): where the char-3 example breaks Theorem F (solid; `scripts/dq_char3_step.py`)

H = {(x,x³)} ⊂ F₂₇². Computed: H+H = H, |H| = 27, ≤ 3 points of H on every line, E₊(H) = 27³, and every
F₃-segment {h, h+v, h+2v} (v ∈ H∖0) lies on a line meeting H in exactly 3 points. In step (i) of §2 with
K = 1, X = {0}, Q′ = H: |A∩Q′| = 27 ≥ |H|/f = 27 and ≤ C|H|/ℓ = 3·27/3 = 27. The derived inequality
ℓ ≤ C·f(K) reads 3 ≤ 3, which is true, so there is no contradiction. Step (ii) is never reached
(H ≠ 0). Steps (S), (TV), (R), (BSG) and (ii) are characteristic-free. So the counterexample breaks
**exactly** the one step that uses ℓ > C·f(K). The same holds for the two-graph sets for every odd r:
A ⊂ H ∪ H′, two cosets of subgroups with ≤ 3 per line.

## 6. Test (iii): "char > C" versus "q prime" (data)

### 6.1 Cap-4 searches at q = 25, 49, 121 (`scripts/dq_cap4.py`, `out/deepen_cap4_q*.jsonl`, `out/run_q*.log`)

Method: CP-SAT (one worker), Boolean variable per orbit of a collineation group G, and
1 ≤ Σ(orbit weights) ≤ 4 for every line. The plane is built from coordinates with an independent field
implementation (GF(25) mod x²+x+1, GF(49) and GF(121) mod x²+1). Sanity checks: lines meet in exactly one
point, checked on random pairs. The table also records the largest perspectivity order in G (an order > 4
forces infeasibility trivially). Positive control: q = 25, C = 5, Singer subgroup of order 7, found in
1.1 s (63 points, loads 1..5).

Classes ("torus m": block (A,1) with A ∈ GL(2,q) of order m; "diag m a": diag(1,ζ,ζ^a), ζ of order m;
"baer": coordinate Frobenius; "psl2p/pgl2p": PSL(2,p)/PGL(2,p) acting on the conic XZ = Y²;
"frob·g": Frobenius composed with g).

| q (p) | INFEASIBLE | UNKNOWN (time limit) |
|---|---|---|
| 25 (5) | torus 13, 26, 52, 78, 8, 12*, 24*; diag 8a3, 12a5, 24a5; psl2p, psl2p+frob, pgl2p; frob·torus13, frob·torus26, frob·singer7, frob·singer31, frob·singer3 | diag3a2, baer, singer3 (each 150 s) |
| 49 (7) | singer 43, 19, 57, 129; torus 25, 50, 5, 10; diag 16a3, 48a5; psl2p (168), pgl2p (336); frob·singer43 | singer3, diag3a2, diag8a3, baer, frob·singer19, frob·torus25 (30 s) |
| 121 (11) | singer 111, 133; torus 61, 122; psl2p (660), pgl2p (1320); frob·singer37* | singer37, singer19, singer7, diag3a2, diag5a2, diag8a3, frob·torus61 (25 s) |

(* contains a perspectivity of order 6, 12 or 11, so trivially infeasible.) In the 40 s first pass at
q = 25 (`deepen_cap4_q25_run1.jsonl`), every class listed INFEASIBLE was infeasible in ≤ 4 s.
Prior work (W15-sq-cap4Q25) excluded the Singer classes of order 7 and ≥ 21 and some multiplier classes at
q = 25. The classes above are new except singer3 at q = 25.
**Result: no cap-4 set at q = p^k with p > 4.** Every class with large symmetry is infeasible, and the
classes with small symmetry are open at these limits. Group-free local search at q = 25 already sits at
cost 153–162, between the neighbouring primes (W29-violcost). That is consistent with both hypotheses
(it is algorithmic). Label: data; KILL criterion 1 not triggered, and nothing is decided.

### 6.2 What the hypotheses predict (heuristic)

* Theorem F, and everything in §§2–5, uses only char > C·f(K). So it applies verbatim to PG(2,p^k) with
  p > C·f(K). If an argument's only prime-sensitive input is of this kind, it would also prove
  c(PG(2,p^k)) → ∞ for every sequence of such p^k with p → ∞. It would therefore be refuted by any
  bounded-cap family at q = p^k with p → ∞. None is known.
* Known structured bounded-cap sets all contain an additive subgroup or a subline of size ≤ C: the Baer
  subplane, the unital, the two-graph sets and Bruen–Fisher. In char p > C, any set containing a coset of
  a non-zero additive subgroup has a p-secant (F_p·v ⊂ subgroup), so p ≤ C is forced (Prop. L of
  W12-otherfamily). The obvious char-5 objects at q = 25 (Baer, unital, F₅-linear graphs) have 6-secants.
  This explains why no "free" cap-4 set at q = 25 is expected from algebra. It does not exclude a
  non-algebraic one.
* Neither the data at q = 49 (cap 6 with p = 7 > 6, energy at random level) nor the pattern
  (47, 49, 53) → (6, 6, 7) separates PG(2,49) from the neighbouring primes. Label: the correct
  hypothesis is undetermined; "char > C" is consistent with all data gathered.

## 7. What would change the verdict

Only a super-random lower bound E₊(S∖ℓ) ≥ N^{3−δ} for some line, forced by bounded loads. Proposition K
and §4.2 show that this is contrary to every measured set, including the characteristic-p > C set at
q = 49. A proof of F-quant would sharpen a barrier, not open a route.

## 8. Reproduction

`scripts/dq_plane.py` (fields, plane, energy), `dq_groups.py` (Singer, torus, diagonal, Sym² of
PGL(2,p), Frobenius), `dq_cap4.py q C seconds jobs` (invariant CP-SAT, perspectivity check),
`dq_energy_witness.py q file nrand`, `dq_cube.py`, `dq_char3_step.py`. Outputs: `out/deepen_*.jsonl|txt`,
`out/run_q25_long.log`, `out/run_q49.log`. Found sets: `out/deepen_found_q25_C5_singer7.txt`,
`out/deepen_found_q49_C6_singer19.txt` (point indices in the `dq_plane.Plane` ordering).
Literature read (arXiv abstracts): Green–Ruzsa math/0505198; Tao–Vu math/0701005; Rudnev 1407.0426;
Sanders 1011.0107. The constants of Tao–Vu Thm 1.17 and of Green–Ruzsa Thm 1.1 are recalled, not
checked.

## 9. TRIED_LOG entry draft

```
### W30-sumproduct-deepen — Theorem F explicit, F-quant limits, energy kill, cap-4 at q = 25, 49, 121
- **Wave / dir:** wave 30, 2026-12-12_wave30_sumproduct (deepen.md, scripts/dq_*.py, out/deepen_*)
- **Direction:** NO (attempted) → barrier
- **Method & exact parameters:**
  - Theorem F re-proved with Sanders (1011.0107) + Ruzsa covering + Tao–Vu math/0701005 Thm 1.17 properness: Φ(C,K) = exp(O(log^b K (1+log C))); energy form E₊(S∖ℓ) ≤ N³exp(−c(log N/(1+log C))^{1/b}) (constants recalled).
  - Prop Q: generic projections of {0..C−1}^d into F_p² have ≤ C per line and E = N^{3−δ*_C}, δ*_C = 3 − log((2C³+C)/3)/log C (0.415/0.320/0.270/0.240 for C = 2..5); verified exactly at p = 10⁹+7, N ≤ 256.
  - Prop K: at window centre E₊ ≥ (1+K²)N², random (2+K²)N²; any bound N^{3−δ}, δ < 1, exceeds random by N^{1−δ}/(2+K²) (8 at p = 101, 6600 at p ≈ 10⁶ for C = 4).
  - Rudnev point–plane route examined: midpoint-pencil encoding gives only C^{O(1)}N³; energy is linear (no bilinear form).
  - Char-3 test: H = {(x,x³)} ⊂ F₂₇² breaks exactly step (i) (ℓ ≤ C f(K) becomes 3 ≤ 3).
  - CP-SAT cap 4 under 54 collineation classes at q = 25 (21), 49 (19), 121 (14), 25–150 s each; control q = 25 C = 5 Singer-7 found in 1 s. Energies over all lines of a q = 25 cap-5 (63 pts) and q = 49 cap-6 (152 pts, p = 7 > C) set vs 10/5 random sets.
- **Outcome:** Theorem F-explicit SOLID modulo recalled constants (κ_C(p) ≥ exp(c(log p)^{1/b}), not tower-slow). F-quant (power saving) NOT PROVED; δ(C) ≤ δ*_C SOLID. Prop K SOLID: KILL criterion 2 holds; Theorem F filed as barrier ("Barrier F-energy": energy upper bounds lie above the random level at the window centre; only a super-random lower bound could use them, and all measured sets are at or below random, incl. q = 25, 49). Cap-4 at q = 25/49/121: 38 INFEASIBLE (3 trivially, perspectivity > 4), 16 UNKNOWN, none found; "char > C" vs "q prime" undecided.
- **Why it stopped:** barrier: power-saving or not, energy upper bounds cannot contradict at |S| ≈ 2p..Cp.
- **Untried variants:** longer/exhaustive runs on the open small-symmetry classes (q = 25 singer3/diag3a2/baer; q = 49 singer3, diag8a3; q = 121 singer37, singer19); cap 5 at q = 49 and q = 121 (p > 5) by the same classes; F-quant via polynomial Freiman in F_p² at |A| ≤ p^{1/3} (barrier-only value).
```
