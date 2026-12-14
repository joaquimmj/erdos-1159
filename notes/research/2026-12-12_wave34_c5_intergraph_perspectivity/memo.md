# Wave 34 (c5): inter-graph perspectivity detector for two-graph witnesses

Status: research memo, reviewed (review.md); no route to a proof — prime two-graph witnesses are at random level
(combined z = 0.65), and the detector is W31-ultra-approx's perspectivity-overlap statistic restricted to centre R;
the one-function shape, including non-involutory homologies, exists at p = 13, 17, 19 (reviewer witnesses); the
Lemma 7.1 exception d = 6 does not exist (δ ≥ 1/9 always, δ = 1/8 for the outer graph); excluding the shape needs a
degree-uniform Chebotarev count (AGY territory). Required review edits 1–8 applied (marked "corrected after review").

Directory: `notes/research/2026-12-12_wave34_c5_intergraph_perspectivity/`. Scripts in `scripts/`, data and outputs
in `data/`. Compute: one core, nice 19, about 33 minutes in total.

Notation as in wave 33 (W33-type1n-primepowers). c(Π) is the least C such that the plane Π has a blocking set S with
every line load in [1, C]. A *two-graph set* is a set S in PG(2,q) whose affine part meets every vertical line
x = c in 1 or 2 points. A *split* of S chooses f, g : F_q → F_q with {f(x), g(x)} = Y_x, the column at x.
R = (0:1:0).

## 0. Summary

| # | Statement | Label |
|---|---|---|
| 1 | The perspectivities with centre R are exactly φ_{a,b,c}(x,y) = (x, ay + bx + c), a ≠ 0, (a,b,c) ≠ (1,0,0). For a fixed φ the best split is chosen column by column. So max over all 2^{#cols} splits and all q²(q−1)−1 maps is computed exactly by one histogram over (a,b,c); no greedy or ILP search is needed. For a ≠ −1, A(φ) = \|φS_aff ∩ S_aff\| − (axis correction ≤ C), so this is W31-ultra-approx's perspectivity-overlap statistic restricted to centre R and optimised over splits (corrected after review) | solid (§1); specialisation of W31 |
| 2 | Data: 717 verified two-graph witnesses (SAT with random renaming, clause order and phases: (7,4), (9,4), (11,5), (11,6), (13,5), (13,6); local search: p = 11, 13, 17, 19, 23, 29, 31). At every prime the largest perspectivity class equals the null value. Mean z ∈ [−0.23, +0.24] at all 14 prime files, mean z ∈ [−0.13, +0.24] at p ≥ 17. The fraction with z > 2 is ≤ 0.10, the null's own rate. No witness at any p ≥ 17 beats the null maximum | data |
| 3 | **KILL criterion met** (z < 2 at every p ≥ 17). Caveat: at p ≥ 17 the caps are 6, 6, 7 and 8, 14, 16 (p = 17, 19, 23, 29, 31), not 5. The files (29,14) and (31,16) have cap ≈ p/2 and are uninformative for bounded C; the bounded-cap evidence at p ≥ 17 is (17,6), (19,6), (23,7), (23,8): 167 witnesses at C = 6–8 (corrected after review). Neither CaDiCaL nor my local search produced a two-graph set with C = 5 at p ≥ 17, or with C = 6 by SAT at p = 17 within 60 s | data |
| 4 | Control q = 9 (C = 4): the detector fires. 15/50 SAT witnesses have a *full* perspectivity class (P = q = 9): 10 are y ↦ −y symmetric, and 5 are non-involutory homology pairs, of which 1 (seed 27) has F_3-additive f (the Construction-A signature) and 4 do not (corrected after review). The group-shift z is 3.83, driven by the involutions, which are prime-compatible. A full class (9) is only one above the null maximum (8). At q = 27, Construction A gives P = 27; generic SAT witnesses at q = 27 were out of reach | data |
| 5 | The one-function shape is *realisable* at primes but not *forced*. Local search with g = φ∘f imposed found sets with translation φ (y ↦ y+1) at p = 13 (C = 5) and p = 17 (C = 6), and with involution φ (y ↦ −y) at p = 13, 17, 19. Non-involutory homologies also exist at primes (corrected after review; the memo's runs used one seed per cell): reviewer witnesses with φ: y ↦ 2y at p = 13 (C = 5, 29 points), p = 17 (C = 6, 40 points), p = 19 (C = 7, 45 points) | data |
| 6 | One-function reformulation: |S ∩ ℓ| = N_f(ℓ) + N_f(φ^{−1}ℓ) − ε_φ(ℓ) + [ℓ∞-point], with τ = φ^{−1} acting on the dual affine plane by (m,b) ↦ ((m−b0)/a, (b−c0)/a). Lemma P / A17p do not apply because φ does not stabilise S, unless a = −1 | solid (§6) |
| 7 | Needed Weil count. For deg f = d with 2 ≤ d < p and both line-section covers having monodromy S_d (Morse genericity) and geometric = arithmetic monodromy: E(f,φ) = #{lines ℓ : N_f(ℓ) = N_f(τℓ) = 0} = δ p² + O_d(p^{3/2}) with δ ≥ 1/9. Then cap ≤ C forces p = O_d(1). Via Goursat, δ ≥ 1/9 holds with no exception (the outer graph at d = 6 has δ = 1/8; corrected after review). At primes "d < p" is automatic, which is the primality-using step. It fails at q = 9, 27, where f = x^p is wild. The error term is useless once d ≫ log p / log log p, and a typical f has d = p − 1 | solid modulo the standard hypotheses (H1)–(H2) (§7); method repeats W1-C01-agyq54; subsumed in substance by AGY for bounded d |

**ROUTE TO PROOF: no.** The structure detector is negative. Prime two-graph witnesses carry no approximate
inter-graph perspectivity beyond the Poisson extremes of a random set with the same column profile (as W31-ultra-approx
found for its overlap statistic on window-centre witnesses). So the one-function reduction is unavailable as a
description of actual witnesses. It is available only as an imposed shape, which exists at primes (including
non-involutory homologies at p = 13, 17, 19), and there it reduces to a Chebotarev count that is effective only for degree ≲ log p / log log p (AGY
territory). Two-graph sets sit at |S| ≈ 2p..2.5p, the lower edge of the window, not its centre. Barrier row drafted
in §8.

## 1. The detector (Proposition 1)

**Lemma 1.1.** In PG(2,p), the collineations fixing every line through R = (0:1:0) are the maps
(x:y:z) ↦ (x : ay + bx + cz : z) with a ≠ 0. Every non-identity one is a perspectivity with centre R:
- a = 1: an elation. Its axis is ℓ∞ (b = 0) or the vertical line bx + c = 0.
- a ≠ 1: a homology with axis y = (bx + c)/(1 − a).

*Proof.* Lines through R are x = λz together with ℓ∞. Fixing each of them forces (x:z) ↦ (x:z), so the matrix has
rows (1,0,0), (b,a,c), (0,0,1) up to scalar. PG(2,p) has no field automorphisms. A collineation fixing all lines
through a point is central (Hughes–Piper 4.9), with centre R. Conversely every perspectivity with centre R fixes
the lines through R. The count of non-identity maps is p²(p−1) − 1. ∎

Such φ preserve every column. The relation graph(g) = φ(graph f) is therefore a column-wise condition: column x
"agrees" with φ iff φ maps one point of Y_x to the other (|Y_x| = 2), or fixes it (|Y_x| = 1). Hence:

**Proposition 1.** max over splits and φ of #{x : g(x) = φ_x(f(x))} = max_φ A(φ), where A(φ) counts agreeing
columns. A(φ) is computed for all φ at once. Column x with points (u,v) contributes 1 to every (a, b, c) with
c = v − au − bx, for both orientations, deduplicated (they coincide iff a = −1).

**Relation to W31 (corrected after review).** For a ≠ −1, |φ(S_aff) ∩ S_aff| = A(φ) + #{points of 2-point columns
fixed by φ}; fixed points lie on the axis, so the correction is ≤ C (proved and checked exactly by the review at
p = 13). The detector is therefore W31-ultra-approx's perspectivity-overlap statistic (W31 Lemma 2, Table 1: max over
all non-trivial perspectivities of |gS ∩ S|, all centres, q = 13..31), restricted to centre R. W31 Cor. 2.1 already
bounds the number of large-overlap perspectivities with a fixed centre and axis by 2C/δ. What is added here is the
two-graph witness family and the exact optimisation over splits.

Classes reported (`scripts/detect.py`), as max A over the class:
- T: translations y ↦ y + c, i.e. g − f constant.
- E: all elations, i.e. g − f affine in x.
- H0: homologies with axis y = 0, i.e. g/f constant in the given coordinates.
- H: all homologies. This equals H0 after the best AGL(1,p) × shear normalisation, because such maps move any
  non-vertical axis to y = 0 and conjugate the class into itself.
- P = max(E, H).
- Hm1: the involutions a = −1. These stabilise S_aff (the Lemma P regime).
- Hn: homologies with a ∉ {1, −1}, and Pn = max(E, Hn). Here φ does not stabilise S.

Self-test: Construction A at q = 9, 25, 27 gives H0 = H = P = q. The wave-33 witness at p = 13, C = 6 gives T = 11/13.
It is a lexicographic solver artefact (columns {y, y+1}) and motivated the randomised generation below.

**Null heuristic.** In a random two-graph set with k two-point columns, a fixed φ agrees with each column with
probability ≈ 2/p. So A(φ) ≈ Poisson(2k/p) ≈ Poisson(2), and max_φ A is near the 1 − p^{−3} quantile, of order
log p / log log p. Observed null means of P/p: 0.58 (p = 11), 0.53 (13), 0.45 (17), 0.41 (19), 0.36 (23),
0.30 (29), 0.29 (31). **Consequence:** the absolute "SUCCESS" threshold 0.3p is reached by chance at p ≤ 31, so
only the z-score is meaningful in this range. Genuine structure means a class of size ≍ p, i.e. a *constant* fraction
as p grows.

## 2. Data generation

- `scripts/gen_sat.py`: the wave-33 two-graph encoding (CaDiCaL 1.9.5, sequential-counter cardinalities), over GF(q)
  via `gf.py`. Each seed applies a random renaming of the point variables, a random clause order and random initial
  phases. 50 seeds each for (q,C) = (7,4), (9,4), (11,5), (11,6), (13,5), (13,6). Speed: p = 11 is instant, p = 13,
  C = 5 takes about 4 s each. p = 17, C = 6 gave no answer in 60 s. q = 27, C = 4 or 5 gave no answer in 30 s.
- `scripts/ls.c`: min-conflicts local search in the same shape (pick a random violated line; best move among
  moving, adding or removing an affine point in a column meeting it, or toggling a point at infinity, R included;
  10% random-walk moves). 50 solutions each for (p,C) = (11,5), (13,5), (13,6), (17,6), (19,6), (23,8), (29,14),
  (31,16), and 17 for (23,7) within 200 s. C = 5 at p = 17, C = 7 at p = 23, and C ≤ 12 at p = 29, 31 were mostly
  out of reach.
- Failure mode seen in the search: the residual violations are an overloaded ℓ∞. Too many slopes need a point at
  infinity, because some line of that slope class misses both graphs. This is the empty-line mechanism of §7,
  observed numerically.
- Driver: `scripts/gen_all.sh`. All 717 witnesses were re-verified in `scripts/analyze.py` with the check of
  wave 33's `verify_prime_sets.py`, run in-process: `gf.summary` gives min load ≥ 1 and max load ≤ C, and the
  column sizes are in {1, 2}. 0 failures. Spot checks with the original script on the one-function sets are in §5.

## 3. Results (`data/analysis_table.txt`, `data/analysis.json`; null N0 = 20 random same-profile sets per witness)

| file | n | |S| | mean P/p | max P/p | null mean P/p | null max P/p | mean z(P) | frac z>2 | group z | mean z(Pn) | max Pn/p |
|---|---|---|---|---|---|---|---|---|---|---|---|
| sat (7,4) | 50 | 12–17 | 0.580 | 1.000 | 0.592 | 0.857 | −0.16 | 0.02 | −1.12 | −0.09 | 0.571 |
| sat (9,4) | 50 | 13–22 | 0.584 | **1.000** | 0.516 | 0.889 | **0.54** | **0.38** | **3.83** | −0.55 | **1.000** |
| sat (11,5) | 50 | 25–27 | 0.593 | 0.727 | 0.589 | 0.818 | 0.07 | 0.06 | 0.48 | 0.08 | 0.727 |
| sat (11,6) | 50 | 26–28 | 0.575 | 0.727 | 0.588 | 0.818 | −0.23 | 0.04 | −1.60 | −0.22 | 0.727 |
| sat (13,5) | 50 | 30–31 | 0.525 | 0.615 | 0.531 | 0.769 | −0.11 | 0.00 | −0.81 | −0.11 | 0.615 |
| sat (13,6) | 50 | 31–32 | 0.535 | 0.615 | 0.533 | 0.769 | 0.04 | 0.00 | 0.31 | 0.05 | 0.615 |
| ls (11,5) | 50 | 23–27 | 0.576 | 0.818 | 0.577 | 0.818 | −0.00 | 0.02 | −0.03 | −0.00 | 0.818 |
| ls (13,5) | 50 | 28–31 | 0.535 | 0.692 | 0.526 | 0.769 | 0.19 | 0.02 | 1.37 | 0.20 | 0.692 |
| ls (13,6) | 50 | 27–32 | 0.535 | 0.692 | 0.529 | 0.769 | 0.11 | 0.04 | 0.79 | 0.12 | 0.692 |
| ls (17,6) | 50 | 38–40 | 0.454 | 0.529 | 0.447 | 0.647 | 0.17 | 0.00 | 1.17 | 0.17 | 0.529 |
| ls (19,6) | 50 | 43–44 | 0.409 | 0.474 | 0.415 | 0.579 | −0.13 | 0.00 | −0.95 | −0.16 | 0.474 |
| ls (23,7) | 17 | 53 | 0.363 | 0.391 | 0.366 | 0.478 | −0.10 | 0.00 | −0.43 | −0.10 | 0.391 |
| ls (23,8) | 50 | 54 | 0.367 | 0.435 | 0.362 | 0.522 | 0.15 | 0.10 | 1.10 | 0.15 | 0.435 |
| ls (29,14) | 50 | 72 | 0.306 | 0.379 | 0.304 | 0.379 | 0.06 | 0.04 | 0.44 | 0.06 | 0.379 |
| ls (31,16) | 50 | 78 | 0.296 | 0.387 | 0.291 | 0.387 | 0.24 | 0.06 | 1.70 | 0.16 | 0.387 |

Per class (T, E, H, Hm1) the mean z-scores lie in [−0.47, +0.44] at every prime. The (23,7) file has n = 17, the
smallest sample. "Group z" is the shift of the sample mean in null standard errors. |group z| ≤ 1.7 at every prime,
with mixed signs, so there is no systematic bias either.

**Reading.** At every prime, with SAT or local search, C from 4 to 16 and p from 7 to 31, the best inter-graph
perspectivity of a witness is distributed like that of a random set with the same column profile. The blocking +
cap-C constraint does not induce approximate perspectivity structure. The kill criterion (z < 2 at every p ≥ 17)
holds with a wide margin: the largest mean z is 0.24. Combined (Stouffer) z = 0.65 over all 14 prime files and 1.24
over the six p ≥ 17 files (review). Scope (corrected after review): (29,14) and (31,16) have cap ≈ p/2 and say
essentially nothing about bounded C; the bounded-cap evidence at p ≥ 17 is the 167 witnesses of (17,6), (19,6),
(23,7), (23,8).

## 4. Controls (where a primality-using step must fail)

- **q = 9, C = 4 (SAT, 50 witnesses).** P hist {3: 30, 6: 1, 8: 4, 9: 15} vs null {3: 149, 4: 379, 5: 195, 6: 235,
  7: 37, 8: 5}. Of the 15 full classes:
  - 10 are involutions (Hm1 = 9): S symmetric under y ↦ −y.
  - 5 are non-involutory homology pairs (Hn = 9): graph(g) = φ(graph f) exactly, with φ: y ↦ a y + …, a ≠ ±1. Of
    these, only 1 (seed 27) has F_3-additive f − f(0), the Construction-A signature; the other 4 (seeds 2, 4, 22, 45)
    do not (corrected after review).

  The group z = 3.83 is driven by the y ↦ −y involutions (mean z Hm1 = 1.19, mean z Pn = −0.55), which Lemma P allows
  at primes and which occur at p = 7 and p = 13..19. So the control shows power against exact symmetry; it does not
  show that the detector isolates characteristic-3 structure.
- **q = 27.** SAT gives no witnesses within 30 s at C = 4, 5. As a sanity check only: Construction A at q = 27
  scores H0 = H = P = 27.
- **p = 7.** One of 50 witnesses has P = 7 (a y ↦ −y symmetric 17-point set). At p = 7 the null maximum is already
  6/7.
- **Why q = 9, 27 differ (§7).** Their structured f = x³ has degree p, so it is *wild*. f(x) − mx has no critical
  points, the line-section monodromy is additive rather than S_d, and the union of the two graphs can block every
  line. At a prime every f has degree ≤ p − 1 < p.

## 5. Imposing the one-function shape (`scripts/ls1.c`, `scripts/run_onefunc.sh`, `data/onefunc.txt`)

The local search over f alone takes S_aff = graph f ∪ φ(graph f) plus free points at infinity. Each cell gives the
number of solutions found in 20 s, with at most 50 requested:

| φ \ (p,C) | (13,5) | (17,6) | (19,6) | (23,8) |
|---|---|---|---|---|
| translation y+1 (elation, axis ℓ∞) | 2 | 2 | 0 | 0 |
| shear y + x (elation, axis x = 0) | 0 | 0 | 0 | 0 |
| y ↦ −y (involutory homology) | 50 | 50 | 1 | 0 |
| y ↦ g y, g a primitive root (2, 3, 2, 5) | 0 | 0 | 0 | 0 |
| y ↦ 2y | 0 | 0 | 0 | 0 |

At p = 13 and 19 the primitive root is 2, so the last two rows are the same run there. At p = 7 (C = 4) and
p = 11 (C = 5), y ↦ 3y, 2y and −y all succeeded within 5 s (no data file; the review could not reproduce 2y at p = 7
with seed 7 in 6 s, while 3y did).

**Correction after review: the zeros in the homology rows are seed artefacts.** Each cell above used a single seed.
With `ls1.c` unchanged and other seeds (6–12 s each), the review found and independently verified non-involutory
homology sets (φ: y ↦ 2y, index encoding as in wave 33; `ls1.c` args `p C a 0 0 seed nsol 20000`):
- p = 13, C = 5, seed 7, 29 points (the c(PG(2,13)) = 5 size), Hn = 13:
  `[11,12,20,23,26,40,46,55,58,74,76,84,90,94,97,105,106,128,129,134,138,143,162,168,169,170,171,176,181]`
- p = 13, C = 6, y ↦ 2y: 5 sets.
- p = 17, C = 6, seed 12, 40 points, Hn = 17:
  `[2,4,30,32,39,45,52,60,74,80,93,101,110,118,121,123,145,149,158,164,183,185,188,189,219,220,226,232,253,254,261,267,287,288,289,293,295,298,302,303]`
- p = 17, C = 7, y ↦ 3y, 41 points.
- p = 19, C = 7, seed 11, 45 points, Hn = 19:
  `[9,14,28,33,42,46,66,71,79,87,101,107,118,122,136,139,156,160,174,177,193,196,214,221,236,244,256,261,279,282,292,298,321,322,326,334,348,354,361,362,363,365,375,378,379]`

No C = 5 set was found at p = 17 for φ ∈ {−y, 2y, 3y, y+1} in 10 s each.

Independent re-checks with `verify_prime_sets.py`:
- p = 13, translation, C = 5: 31 points, hist {1:60, 2:60, 3:19, 4:23, 5:21}.
- p = 17, translation, C = 6: 40 points, max 6.
- p = 17, y ↦ −y: 39 points, max 6.
- p = 19, y ↦ −y: 44 points, max 6.

The detector returns T = 17 and Hm1 = 17 on the two p = 17 sets, as it should.

**Reading** (heuristic, since local-search failure is not non-existence). The one-function shape exists at primes
with non-stabilising φ (the translation at p = 13, 17, and the non-involutory homology y ↦ 2y at p = 13, 17, 19, the
prime analogue of the Construction-A relation). So the structure is *available*, and cannot be excluded
structurally. But randomised generators never land there (§3): those sets have P = p, far above every generated
witness. So it is not *forced*.

## 6. The one-function reformulation (Proposition 2)

Let S = graph(f) ∪ φ(graph f) ∪ I with φ = φ_{a,b0,c0} and I ⊂ ℓ∞. For ℓ: y = mx + b, put
N_f(m,b) = #{x : f(x) − mx = b}. Then φ^{−1}ℓ is the line with (m', b') = τ(m,b) = ((m − b0)/a, (b − c0)/a), and

 |S ∩ ℓ| = N_f(m,b) + N_f(τ(m,b)) − ε(m,b) + [(1:m:0) ∈ I],

where ε(m,b) = #{x : f(x) = φ_x(f(x)), f(x) = mx + b} counts the points of graph f on the axis of φ that lie on ℓ.
Vertical lines have load |Y_x| + [R ∈ I], and ℓ∞ has load |I|.

*Proof.* A point (x, φ_x(f(x))) lies on ℓ iff (x, f(x)) lies on φ^{−1}ℓ. Solve a y' + b0 x + c0 = m x + b for y'.
Points counted twice are the fixed points of φ, which lie on the axis. ∎

**So the problem becomes a one-function condition on the dual affine plane.** Find f with
1 ≤ N + N∘τ − ε ≤ C on the slope classes not in I, and 0 ≤ N + N∘τ − ε ≤ C − 1 on the (at most C) slope classes in I
(corrected after review), where τ is the dual perspectivity. It permutes the slope classes
by m ↦ (m − b0)/a: with a fixed slope b0/(1−a) when a ≠ 1, and as a translation of order p when a = 1, b0 ≠ 0.

**Why Lemma P (W15-sq-lemmaP-thmT) and W14-tangents-A17p do not apply.** Both restrict the stabiliser of S.
φ maps graph f to graph g, but φ(graph g) = φ²(graph f) ≠ graph f unless φ² = id, i.e. a = −1 (an involutory
homology, y ↦ −y after normalisation). So φ ∉ Stab(S) in the cases that matter: translations, which have order p, and
non-involutory homologies. The involutory case is in Stab(S), has order 2 ≤ C, and is allowed by Lemma P. It is
the easy row of §5.

The second moment Σ_{(m,b)} N_f(m,b) N_f(τ(m,b)) counts pairs (P, P') ∈ graph f × φ(graph f) with distinct
x-coordinates, each joined by exactly one line, plus diagonal terms. Exactly, it is p(p−1) + pF with
F = #{x : f(x) on the axis of φ} ≤ C (corrected after review: it depends on f only through F). Moments up to order 2
therefore carry essentially no information about f, as in the classical moment argument (c ≥ 4).

## 7. The needed Weil count (Proposition 3)

Fix φ ≠ id with centre R and f ∈ F_p[x] of degree d, 2 ≤ d < p. Over the dual plane A²_{(m,b)} take the two
degree-d covers

 X1: f(x) − mx − b = 0,  X2 = τ*X1: f(x) − m'x − b' = 0 with (m',b') = τ(m,b).

Both are irreducible: they are linear in b. Let G ≤ S_d × S_d be the monodromy group of X1 ⊔ X2, and δ(G) the
proportion of elements that are fixed-point-free on both sets. Put E(f,φ) = #{(m,b) : N_f(m,b) = N_f(τ(m,b)) = 0}.

**(W_d), Chebotarev / Lang–Weil.** E(f,φ) = δ(G) p² + O_d(p^{3/2}), with the implied constant depending on the genus
of the Galois closure, so on d!·d. This assumes geometric = arithmetic monodromy.

**Lemma 7.1 (group theory, solid; corrected after review).** Let G ≤ S_d × S_d be subdirect with both projections
S_d (d ≥ 2). Then δ(G) ≥ 1/9, with no exception.

*Proof.* By Goursat, G = {(x,y) : θ1(x) = ψθ2(y)} with N_i = ker θ_i normal of equal index. In S_d the normal
subgroups are determined by their index (1, A_d, S_d, and V4 when d = 4), so N1 = N2 = N.
- N = S_d (full product): δ = (D_d/d!)² ≥ 1/9, since D_d/d! ≥ 1/3 for d ≥ 2.
- N = A_d (equal signs): δ = (D⁺² + D⁻²)/(d!²/2) ≥ (D_d/d!)² ≥ 1/9.
- N = 1: G = graph of an automorphism ψ. For d ≠ 6 it is inner, and δ = D_d/d! ≥ 1/3.
- d = 4, N = V4: pairs of double transpositions (9) and pairs of 4-cycles with matching images in S3 (12) give
  δ ≥ 21/96.
- d = 6 with an outer ψ (corrected after review): the outer automorphism maps the classes 2 ↔ 2³, 3 ↔ 3²,
  6 ↔ 3·2·1, and fixes 4, 4·2, 2², 5. (Parity: Aut(S_6) preserves A_6, and 4·2 is the unique even class of size 90,
  so the earlier "4·2 ↔ 4·1²" was impossible.) The derangement class 4·2 goes to itself, so δ = 90/720 = 1/8 ≥ 1/9. ∎

**Remark 7.2 (superseded after review; kept for the record).** Since Lemma 7.1 has no exception, this remark and
hypothesis (H3) are no longer needed. Assume both covers have simple generic ramification: over a generic point
of each branch curve, inertia is a transposition on that cover's own fibre. (This holds when the line is a simple
tangent at one point, true for Morse f − mx in odd characteristic p > d.) Then G is not an outer graph.

*Proof.* Under the outer automorphism a transposition goes to a 2³ element. An inertia generator of X1 would then
act on X2 as a fixed-point-free product of three transpositions, so not as a transposition and not trivially. This
contradicts simple ramification of X2. ∎

**Proposition 3.** Assume two things (corrected after review: (H3), simple generic ramification, is no longer needed):
- (H1) for generic m, f − mx is Morse, so each projection of G is S_d (Serre, *Topics in Galois Theory* §4.4);
- (H2) geometric = arithmetic monodromy.

S.D. Cohen (Acta Arith. 1970) on f(x) + tx may make (H1)/(H2) unconditional for p > d (pointer from the review;
unchecked).

Then E(f,φ) ≥ p²/9 − K_d p^{3/2}. Each point (1:m:0) ∈ I rescues only the p lines of one slope class, and
|I ∩ ℓ∞| ≤ C. So every two-graph set of the form graph f ∪ φ(graph f) ∪ I with cap C needs
p²/9 − K_d p^{3/2} ≤ C p, hence √p ≤ (9K_d + √(81K_d² + 36C))/2, in particular p = O_{d,C}(1).

Labels:
- Lemma 7.1: solid (no exception). Remark 7.2: correct but superfluous.
- Proposition 3: solid modulo the standard hypotheses (H1)–(H2), which were not re-proved here.
- Novelty: none in method. Prop. 3 repeats the method of W1-C01-agyq54 (Morse polynomial, S_d monodromy, Goursat,
  Weil on fibre products; also the W25 Theorem K §4 sketch) and is a special case of the bounded-degree kill in AGY
  (arXiv:2510.15332) in substance. The constant 1/9 is elementary (W1-C01 already uses derangement densities with
  Goursat).

**Where primality enters, and why q = 9, 27 escape.**
- Over F_p every function is a polynomial of degree ≤ p − 1. So the hypothesis "d < p" (tame, Morse) is
  *automatic* at primes. That is a genuine primality-using step.
- Over F_{p^r}, Construction A uses f = x^p of degree p. Then f − mx has derivative −m, no critical points, and
  additive monodromy (fibres are cosets of an F_p-line). Proposition 3 fails: in Theorem A, for each m at least one
  of the two covers is a bijection (exactly one when Q = 3, the cases q = 9, 27 used here; corrected after review),
  so δ = 0. This matches the q = 9 control (§4).

**The count actually needed for a NO proof in this shape.** The uniform version of (W_d) for 2 ≤ d ≤ p − 1:

 (W) for every f: F_p → F_p and every φ ≠ id with centre R: E(f,φ) + #{(m,b) : N_f + N_f∘τ − ε > C} > C p.

(W) is the NO statement restricted to the one-function shape. The error K_d grows like a power of d!, so (W_d) gives
(W) only for d ≲ log p / log log p. A typical f has d = p − 1. Polynomial-in-d error terms for "no root"
densities (value-set type counts) are not known. (W) is also false at small p: the §5 sets at p = 13, 17 satisfy
its negation, and so do the reviewer's non-involutory homology sets at p = 17 (C = 6) and p = 19 (C = 7). So nothing here reaches the generic, high-degree f. That is exactly the "bounded loads ⇒
intermediate-scale structure" gap, now in one-function form.

## 8. Barrier row draft (for BARRIERS_INDEX.md; not inserted)

| id | barrier | evidence | scope |
|---|---|---|---|
| W34-c5-intergraph (parent: W31-ultra-approx) | Prime two-graph witnesses carry no approximate inter-graph perspectivity. The statistic is W31's perspectivity-overlap statistic restricted to centre (0:1:0) and optimised over splits. The max agreement of graph(g) with φ(graph f), over all splits and all p²(p−1) perspectivities with centre (0:1:0), equals that of random same-profile sets: mean z ∈ [−0.23, 0.24] across 14 prime files (p = 7..31, C = 4..16, SAT and LS, 667 prime witnesses; combined z = 0.65); 0 witnesses above the null maximum at p ≥ 17; bounded-cap evidence at p ≥ 17 is 167 witnesses at C = 6..8. The detector fires at q = 9 (15/50 full classes, group z = 3.8, driven by involutions). So the one-function reduction is not a description of actual prime witnesses. Imposed as a shape it exists at primes (non-involutory homologies at p = 13, 17, 19), and excluding it reduces to a line-section Chebotarev count (Prop. 3) that is effective only for deg f ≲ log p / log log p (AGY range) | `data/analysis_table.txt`, `scripts/detect.py`, `scripts/analyze.py` | two-graph shape only (|S| ≈ 2p..2.5p, lower edge of the window); C = 5 not reachable at p ≥ 17 in this shape |

## 9. Novelty and literature

- The detector (Proposition 1) is a specialisation of W31-ultra-approx's perspectivity-overlap statistic to
  two-graph witnesses (centre R, up to an additive O(C)); the exact optimisation over splits was not found in the
  repo / literature read (corrected after review).
- The negative statistic is additional data. It extends W31-ultra-approx and the repo-wide finding "prime witnesses
  look random" (W30–W33) to two-graph witnesses.
- Lemma 7.1 is elementary group theory (Goursat; outer automorphism of S_6, classical). Derangement densities with
  Goursat already appear in W1-C01-agyq54. The related notion of
  "intersective" polynomial unions (roots modulo every prime) is classical; not checked in a source here.
- Proposition 3 repeats the method of W1-C01-agyq54 and is subsumed in substance by Asgarli–Ghioca–Yip
  (arXiv:2510.15332; abstract-level knowledge from the repo) for bounded degree. Hypotheses (H1)–(H2) are standard
  (Serre, Topics in Galois Theory, Morse polynomials) but not re-proved; S.D. Cohen (1970) is a possible
  unconditional source (unchecked).
- No new arXiv search was run for this memo.

## 10. Files

- `scripts/gf.py`: copy of wave 33's GF(p^r) tables and load counter.
- `scripts/gen_sat.py`: randomised SAT generator. `scripts/ls.c`: two-graph local search.
- `scripts/ls1.c`: one-function local search. `scripts/gen_all.sh` and `scripts/run_onefunc.sh` are the drivers.
  Compile with `gcc -O2 -o ls ls.c` and `gcc -O2 -o ls1 ls1.c` in `scripts/`.
- `scripts/detect.py`: the exact perspectivity detector, with a self-test on Construction A.
  `scripts/analyze.py`: verification, null model, z-scores.
- `data/*.jsonl`: all witnesses (index encoding as in wave 33). `data/analysis_table.txt`, `data/analysis.json`:
  results. `data/onefunc*.txt`: §5.

## 11. TRIED_LOG entry draft

### W34-c5_intergraph_perspectivity — Inter-graph perspectivity detector on two-graph witnesses (structure detector for the one-function reduction)
- **Wave / dir:** wave 34, 2026-12-12_wave34_c5_intergraph_perspectivity
- **Direction:** NO (structure detector; prerequisite for c1/c3)
- **Method & exact parameters:**
  - Exact detector (a specialisation of W31-ultra-approx's overlap statistic to centre (0:1:0), optimised over
    splits): max over all splits {f,g} = columns and all p²(p−1)−1 perspectivities with centre (0:1:0)
    (φ(x,y) = (x, ay+bx+c)) of #columns with g = φ∘f. Computed by one (a,b,c) histogram; classes are translation,
    elation, homology (axis y = 0 and all), involution, non-involutory.
  - Witnesses:
    - CaDiCaL with random renaming, clause order and phases: 50 each at (q,C) = (7,4), (9,4), (11,5), (11,6),
      (13,5), (13,6).
    - Min-conflicts local search: 50 each at (11,5), (13,5), (13,6), (17,6), (19,6), (23,8), (29,14), (31,16), plus
      17 at (23,7).
    - All 717 verified (min ≥ 1, max ≤ C, columns of size 1–2).
  - Null: 20 random same-profile two-graph sets per witness; per-witness z and group z.
  - One-function local search with φ ∈ {y+1, y+x, −y, primitive-root homology, 2y} at (13,5), (17,6), (19,6), (23,8).
- **Outcome:**
  - KILL criterion met. At every prime the best perspectivity class equals the null: mean z ∈ [−0.23, 0.24], group
    z ∈ [−1.6, 1.7] (combined z = 0.65; 1.24 for p ≥ 17), frac(z>2) ≤ 0.10, none above the null maximum at p ≥ 17.
    Bounded-cap evidence at p ≥ 17: 167 witnesses at C = 6..8 ((29,14), (31,16) are uninformative).
  - Control q = 9: 15/50 witnesses with a full class (10 involutions; 5 non-involutory homology pairs, only 1 of
    them F_3-additive, the Construction-A signature), group z = 3.83 driven by the involutions.
  - The one-function shape is realisable at primes (translation at p = 13, 17; involution up to p = 19;
    non-involutory homology y ↦ 2y at p = 13 (C = 5, 29 points), 17 (C = 6), 19 (C = 7), reviewer witnesses with
    other seeds) but never produced spontaneously.
  - SOLID: Lemma 1.1 / Prop. 1 (exactness); Prop. 2 (one-function load formula; Lemma P / A17p inapplicable unless
    a = −1); Lemma 7.1 (Goursat: δ ≥ 1/9 with no exception; the S_6 outer graph has δ = 1/8).
  - CONDITIONAL on (H1)–(H2): Prop. 3 (bounded-degree kill of graph f ∪ φ(graph f); uses d < p, automatic at
    primes; fails at q = 9, 27 since x^p is wild). Method repeats W1-C01-agyq54; subsumed in substance by AGY.
  - Data: C = 5 two-graph sets not reachable at p ≥ 17 (SAT and LS).
- **Why it stopped:** Structure detector negative (as in W31-ultra-approx): there is no intermediate-scale
  perspectivity structure in prime witnesses, while the imposed shape does exist at p = 13, 17, 19. The imposed one-function shape needs a Chebotarev count uniform in degree up to p − 1, which is not
  available (the error is a power of d!).
- **Untried variants:**
  - Perspectivities with centres other than (0:1:0) for witnesses of non-two-graph shape: needs a column
    decomposition with respect to each centre, p² + p + 1 centres.
  - Approximate *non-projective* column maps y ↦ ψ_x(y) of bounded algebraic complexity.
  - Exhaustive SAT for the one-function shape with non-involutory homology at C = 5, p = 17 (p = 13, C = 5 and
    p = 17, C = 6 are SAT by the reviewer witnesses).
  - Polynomial-in-d effective Chebotarev for "no root on two line-section covers" via Bonferroni truncation.
  - Running the detector on the centre-of-window witnesses (|S| ≈ Cp/2) after projecting from each point.
