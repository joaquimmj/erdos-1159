# Wave 31 — counting (1..C)-sets modulo primes (group actions, character sums)

Status: research memo, reviewed (review.md); NO ROUTE — every provable congruence is satisfied by N = 0; Theorem D is orbit–stabiliser applied to W14-tangents-A17p and depends on the characteristic, not on primality.

Lens: N(q,C) = number of point sets S of PG(2,q) with 1 ≤ |S∩L| ≤ C for every line L.
Look for congruences or exact formulas for N that prove existence (N ≢ 0 mod something) or
non-existence (N = 0). Check every step numerically at small q, and at q = 9 where a NO argument
must fail.

Labels: **solid** (proved here, or standard with a reference), **solid-std** (standard fact not
re-proved), **heuristic**, **refuted**. Compute used: about 30 CPU-minutes on one core at nice 19.

Scripts are in `scripts/` and outputs in `data/`. Run the scripts from `scripts/` after
`gcc -O2 -o count count.c` and `python3 writeplane.py q ../data/pgq` for q = 2, 3, 4, 5, 7.

## 0. Summary

* Exact values, by exhaustive DFS (`count.c`):

  | q | C=1 | C=2 | C=3 | C=4 | C=5 | C=6 |
  |---|-----|-----|-----|-----|-----|-----|
  | 2 | 0 | 0 | 64 (= all blocking sets) | | | |
  | 3 | 0 | 0 | 468 | 4330 (= all) | | |
  | 4 | 0 | 0 | 640 = 360 Baer + 280 unitals | 370880 | 1234016 (= all) | |
  | 5 | 0 | 0 | 0 | 14 611 075 = 5²·17·31·1109 | 708 297 300 | 1 427 890 474 (= all) |
  | 7 | 0 | 0 | 0 (4.3 min DFS) | not computed | | |

  Size histograms are in `data/counts.txt`. Orbit counts under PGL(3,q), by Burnside: 2 and 16
  (q = 3, C = 3, 4), 2 and 24 (q = 4, C = 3, 4), and 73 (q = 5, C = 4).
* Each of the following congruences was checked against the exact N for every conjugacy class of
  prime-power order in PGL(3,q), q = 3, 4, 5. There were 0 failures (`burnside.py`):
  - the orbit congruence N ≡ Fix(⟨g⟩) (mod r) for g of r-power order;
  - the Sylow congruence;
  - Burnside integrality.
* **Theorem D (solid; not a new theorem).** Let p be a prime with p > C, and assume no regular
  unipotent (J3) element fixes a (1..C)-set. Then **p³ | N(p,C)**. This is orbit–stabiliser applied to
  W14-tangents-A17p (iii) (equivalently Szőnyi 1992 / AGY Thm 1.2). The new content is the exact
  Fix(J3) formula and the effective thresholds p_J(4) = 7, p_J(5) = 11, which replace the W14 constant
  p ≥ 149 for C = 4. The J3 hypothesis holds:
  - for C = 4 at every prime p ≥ 7 (proved: Weil for p ≥ 67, exhaustive scan below 67);
  - for C = 5 at every prime p ≥ 11 (Weil for p ≥ 409, scan below);
  - for C = 6 at 23 ≤ p ≤ 139 (scan here), 140 ≤ p ≤ 1427 (review scan, not in `scripts/`) and
    p ≥ 2713 (Weil). The range 1429 ≤ p ≤ 2711 remains open.

  Check at the boundary: N(5,4) has v₅ = 2, and J3 does fix 10 sets there. At q = 7, C = 4,
  Fix(elation) = Fix(J3) = 0, so 7³ | N(7,4).
* **Where primality is used (q = 9).** At q = 9, C = 4, an elation fixes 7398 (1..4)-sets: Baer
  subplanes (13 points) and Hermitian unitals (28 points) among them. A J3 element fixes 279. The
  elation step of Theorem D fails because the orbit size is p = 3 ≤ C, a statement about the
  **characteristic**. The extension of Theorem D to q = p^h with p > C is **heuristic / conditional**
  on an F_q-analogue of Lemma 3, not proved (over F_q a J3-orbit has size p and meets only p of the q
  lines y = c). Either way, Theorem D does not use primality in the sense a NO proof needs.
* **The lens cannot decide the problem (solid meta-statements):**
  - (M1) Every group-action congruence has the form N ≡ N^R (mod r): the right side counts
    R-invariant (1..C)-sets. Such a congruence proves existence only by exhibiting invariant sets,
    which is the invariant-set (lsinv) program again.
  - (M2) If p ≥ p_J(C), every non-empty count is at least p³. A congruence modulo p^k with k ≤ 3
    therefore never separates N = 0 from N > 0. A NO proof via counting needs an upper bound
    N(p,C) < p³, which by the same fact is equivalent to N = 0.
  - (M3) Chevalley–Warning, Brink and Schauz need Σ(r−1)d_L < n, and Alon's Combinatorial
    Nullstellensatz allows Σd_L = n. PG(2,q) has as many lines as points and each line constraint has
    degree ≥ 1, so the budget fails except at the borderline parity encoding, where the relevant
    coefficient per(H) ≡ det H ≡ 0 (mod 2) vanishes.
  - (M4) A DP that records the zero/non-zero status of open lines has a state space of size up to
    2^{n−q−1} for every point order (a lower bound on the minimal automaton is not proved).
  - (M5) The exact exponential-sum formula has the first moment as its main term (this is the
    known moment barrier).

**ROUTE TO PROOF: no.** The congruences that are exact and provable (Theorem D = W14-tangents-A17p +
orbit–stabiliser, Sylow, orbit counting) are all satisfied by N = 0. They use the characteristic, not primality. Turning them into
existence (YES) is the same task as finding invariant sets, and turning them into non-existence (NO)
is the same task as the count bound N < p³, which is the problem itself.

---

## 1. Set-up and exact counts

Points and lines come from homogeneous coordinates (`plane.py`). The fields are F_p, F₄ = F₂[x]/(x²+x+1),
F₈, and F₉ = F₃[i]/(i²+1).

`count.c` is an exhaustive DFS over blocks of points, either single points or the cycles of a group
element. It tracks line loads and prunes when a load exceeds C or a completed line has load 0.
Blocks are processed in a greedy line-completion order. The q = 4, C = 3 value 640 = 360 + 280
matches the known numbers of Baer subplanes and Hermitian unitals (a sanity check). The C = q+1
columns count all blocking sets (including sets that contain lines). For example, at q = 5, C = 6 the
count includes the 31 lines (size 6) and the full plane (size 31).

N(5,5) is symmetric about |S| = 15.5 (histogram). This is complementation: for C = q, S ↦ P∖S
maps load k to q+1−k, which preserves [1,q].

## 2. Sylow / orbit congruences

**Lemma 1 (solid, every q = p^h, C < q).** N(q,C) ≡ 0 (mod p).

*Proof.* Let U be the unitriangular Sylow p-subgroup of PGL(3,q). U fixes the flag (P₀, L₀), and
its point orbits are {P₀}, L₀∖{P₀} (size q) and the affine part (size q²). This was checked with
`q9check.py` for q = 7 (orbits 1, 7, 49) and q = 9 (orbits 1, 9, 81).

Suppose S is U-invariant. If S contains L₀∖{P₀}, then L₀ has load ≥ q > C. If S contains the affine
orbit, every line through P₀ other than L₀ has load ≥ q. Otherwise S ⊆ {P₀}, which misses every line
not through P₀. So U fixes no (1..C)-set. The (1..C)-sets split into U-orbits of p-power size, all
non-trivial, hence N ≡ 0 (mod p). ∎

This is field-agnostic and weak: N(9,4) ≡ 0 (mod 3) as well.

**Orbit congruence (solid, standard).** For any r-subgroup R ≤ PΓL(3,q), N ≡ N^R (mod r), where
N^R is the number of R-invariant (1..C)-sets.

`burnside.py` builds PGL(3,q) as a permutation group (q ≤ 5), finds its conjugacy classes, and
computes Fix(g) for each class by DFS over the cycles of g. Results are in `data/burnside_q*_C*.txt`.
Selected rows at q = 5, C = 4:

| class (order, cycle type) | Fix |
|---|---|
| homology of order 2 (7 fixed points, 12 2-cycles) | 10595 |
| order 3 (1 fixed point, ten 3-cycles) | 142 ≡ N (mod 3) |
| elation (6 fixed points, five 5-cycles) | 0 |
| **J3, regular unipotent (1 fixed point, six 5-cycles)** | **10** |
| Singer of order 31 (all 10 classes) | 0 ⇒ 31 ∣ N |

The orbit count is 27 156 000 / 372 000 = 73.

## 3. Theorem D: p³ | N(p,C) for p > C beyond an explicit threshold

Every element of order p in PGL(3,p), p ≥ 3, lifts to a unipotent matrix (scale by the p-th root of
the scalar g^p). It is therefore an **elation** (Jordan type J₂ ⊕ J₁) or a **regular unipotent J3**
(solid-std).

**Lemma 2 (solid, folklore; = TRIED_LOG W14-tangents-A17p (i)).** If p > C, no elation fixes a
(1..C)-set.

*Proof.* Let the elation have centre P and axis a. Every line m ≠ a through P is fixed, and m∖{P} is
a single orbit of size p. Since C < p, S∩m ⊆ {P}, so S ⊆ a. Every line through a point off a must be
blocked, which forces S = a, a load of q+1 > C. ∎

Numerically, Fix(elation) = 0 at (5,4) and (7,4).

**Lemma 3 (solid; exact form of W14-tangents-A17p (iii)).** Let p > C and g = J3 =
[[1,1,0],[0,1,1],[0,0,1]], with fixed point P = (1:0:0) and fixed line l: z = 0.

(a) The g-invariant (1..C)-sets are exactly {P} ∪ ⋃_{a∈A} Π_a, where each Π_a is a parabola orbit
x = s²/2 − s/2 + c, with a = 8c. The shift set A ⊆ F_p must satisfy 1 ≤ |A| ≤ C−1 and

  1 ≤ Σ_{a∈A} (1 + χ(w−a)) ≤ C for every w ∈ F_p (χ the Legendre symbol, χ(0) = 0).

So Fix(J3) = #{such A}.

(b) This was checked against direct DFS. The two agree at (p,C) = (5,4) → 10, (7,4) → 0,
(7,5) → 28, (7,6) → 56, (11,4) → 0, (11,5) → 0, (11,6) → 165, (13,5) → 0 (`j3fix.py`). The
formula is not valid for C ≥ p: at (5,5) it gives 20 against 40 by direct count, because l∖P is
then admissible. That case is excluded by hypothesis.

(c) A valid A admits **no** w ∉ A with χ(w−a) = −1 for all a ∈ A, because such a w gives a line of
load 0. If |A| = k, the number of such w ∉ A is at least

  2^{−k} [ p − ((k−2)2^{k−1}+1)√p − k·2^k ]

(Weil bound for squarefree products). This is positive for p ≥ 67 (k ≤ 3), p ≥ 409 (k = 4) and
p ≥ 2713 (k = 5), so beyond these thresholds no valid A exists.

(d) Exhaustive scans (reduced modulo A ↦ A+t and A ↦ sA, s a square):
- C = 4: J3-invariant sets exist only at p = 5 among primes 5..257.
- C = 5: only at p = 7 among primes 7..418 (`j3scan5.py`, bitmask covering).
- C = 6: at p = 7, 11, 13, 17, 19 among primes ≤ 139. The last witness is A = {0,1,3,8} at p = 19.
  An independent review scan found none for any prime 140 ≤ p ≤ 1427 (stopped by a time limit; that
  scan is not in `scripts/`).

**Proof of (a).** Lines through P are y = c, and l. l∖P is one orbit of size p, and every affine
orbit is a parabola meeting each line y = c exactly once. So P ∈ S (to block l), and
|S∩{y=c}| = 1+k ≤ C. A line x = αy+β meets parabola c in 1+χ(Δ) points, where
Δ = (1+2α)² + 8β − 8c. Put w = (1+2α)² + 8β, which runs over F_p as β varies. ∎

**Theorem D (solid; orbit–stabiliser applied to W14-tangents-A17p (iii), equivalently Szőnyi 1992 /
AGY Thm 1.2 — not a new theorem; new are the exact Fix(J3) formula and the effective thresholds
7 and 11, replacing W14's p ≥ 149 for C = 4).** Let p be a prime, p > C, and suppose no A as in Lemma 3 exists. Then the
stabiliser of every (1..C)-set has order prime to p (Cauchy and Lemmas 2–3), so every PGL-orbit has
size divisible by |PGL(3,p)|_p = p³. Hence **p³ | N(p,C)**. Unconditionally this gives:
- C = 4: every prime p ≥ 7;
- C = 5: every prime p ≥ 11;
- C = 6: 23 ≤ p ≤ 139 and p ≥ 2713 (and 140 ≤ p ≤ 1427 by the review scan; 1429..2711 open).

Consistency checks:
- N(5,4) = 5²·…, where J3 fixes sets: v₅ = 2 < 3.
- N(5,5) = 708 297 300 = 2²·3²·5²·31·53·479: C = p, outside the theorem.
- At p = 7, C = 4 the two p-element classes fix nothing (`q9check.py`), so 7³ | N(7,4) even though
  N(7,4) itself was not computed.

**Where the argument breaks at q = 9 (and 27).** Lemma 2 transfers to q = p^h with p > C (orbits of
size p on m∖P). Lemma 3 does not transfer verbatim: over F_q a J3-orbit has size p, not q, and meets
only the p lines y ∈ c + F_p, so the parabola parametrisation and the reduction to shift sets change.
So "q³ | N(q,C) for q = p^h of large characteristic" is **heuristic / conditional on an F_q-analogue of
Lemma 3, not proved** (a direct test at q = 25, C = 4 did not finish in the review's time budget).

At q = 9, C = 4 the elation has ten fixed points and 27 orbits of size 3 ≤ C. It fixes 7398 sets
(histogram by size: 13: 108 (Baer), 19: 648, 20: 1944, 21: 1944, 22: 2592, 28: 162 (unitals)). J3
fixes 279. So the step that fails at q = 9 is "orbit size p > C". This is a statement about the
characteristic. Theorem D does **not** use primality in the sense a NO proof needs: the only step that
fails at q = 9 is a characteristic statement (whether it fully extends to p² is conditional, above).

## 4. Why congruences cannot decide existence

**(M1) Transfer principle (solid, trivial).** The only congruences that group actions yield are
N ≡ N^R (mod r) for r-groups R, and the chains N^R ≡ N^{R'} for R ⊴ R'.

- *YES side:* to prove N ≢ 0 (mod r) one must prove N^R ≢ 0 (mod r). That is stronger than the
  existence of an R-invariant (1..C)-set, and those are exactly what the repo's invariant-set
  searches look for. They are limited by family barriers (Theorem K / K*, W25 Singer conditional).
- *Modulo p:* for p ≥ p_J(C), N^R = 0 for every non-trivial p-group R (Theorem D), so mod-p
  information is blind.
- *Small-r data:* N(5,4) is odd, so some Sylow-2-invariant (1..4)-set of PG(2,5) exists. N(3,3) and
  N(3,4) are even. There is no pattern to exploit.

**(M2) Gap principle (solid).** For p ≥ p_J(C), each non-empty orbit has size |G|/|Stab| with
p ∤ |Stab|, so N(p,C) ∈ {0} ∪ [p³, ∞). With Mitchell's list of subgroups of PGL(3,p) (solid-std, not
re-checked here), p'-subgroups have order O(p²), which strengthens this to N ∈ {0} ∪ [c·p⁶, ∞) (solid-std sketch, not
re-checked against Mitchell's full list).

Consequently a congruence N ≡ 0 (mod p^k), k ≤ 3, holds for N = 0 and for every positive N alike.
A NO proof from counting would need an upper bound N(p,C) < p³ (or < c·p⁶). By the gap that bound
is *equivalent* to N = 0. The congruence adds no information.

At (5,4): N / |G| ≈ 39.3 and there are 73 orbits, against the gap scale p⁶/6 ≈ 2600.

**(M3) Polynomial-method budget (solid, field-agnostic).** Encode x ∈ {0,1}^n (n = q²+q+1 points)
and give each line a polynomial h_L over F_r of degree d_L ≥ 1 in the variables of L that detects
"load admissible". Any non-constant function of the load has d_L ≥ 1.

Chevalley–Warning, Brink and Schauz, with variables restricted to {0,1}, conclude divisibility or
non-vanishing only when Σ_L (r−1)·d_L < Σ_P (|{0,1}|−1) = n; Alon's Combinatorial Nullstellensatz
allows Σ_L d_L = n (equality). Here Σ_L (r−1)d_L ≥ n because there are as many lines as points, so the
strict inequality fails for every r and every q. The cheapest encoding (r = 2, h_L = load mod 2,
Σd_L = n) is not excluded by degree in Alon's CN. It is excluded because the relevant coefficient is
per(H) ≡ det(H) (mod 2), and det(H) = ±(q+1)q^{(q²+q)/2} is always even. (That encoding describes
sets of odd type, which for q odd do not exist, by a parity count over the pencil of a point.) For
exact encodings over F_r with r > q+1, h_L must vanish at the q+2−C forbidden loads, so
d_L ≥ q+2−C, and the budget fails by a factor of about q.

Mod p (r = p) one also loses the integrality of the loads (this repeats the wave-26 BARRIERS_INDEX
row "Mod-p codes / Schur powers"): Lucas gives C(k,m) ≡ C(k mod p, m) for
m < p, so loads 0 ≡ p and 1 ≡ p+1 merge. The mod-p weighted count Σ_S Π_L f(|S∩L| mod p) counts
sets with all loads in [1,C] ∪ {p+1}, which include every line.

**(M4) Transfer matrix (cut-width solid; state bound only for naive DP).** Order the points in any way and cut after the first ⌊n/2⌋ of
them, giving a set X. A line lying inside X and a line lying inside X^c would have to meet, which is
impossible. If k lines lie inside X, then |X| ≥ k(q+1) − C(k,2), so k ≤ q+1. Hence at least n−q−1
lines are open at that cut. A DP that records the zero/non-zero status of open lines (load 0 versus
≥ 1) has a state space of size up to 2^{n−q−1}; a lower bound on the minimal automaton size (all
patterns reachable and pairwise inequivalent) is not proved.

Measured maximum number of open lines (`cutwidth.py`):

| q | 3 | 5 | 7 | 11 | 13 |
|---|---|---|---|---|---|
| best Singer order (over all multipliers) | 12/13 | 31/31 | 57/57 | 133/133 | 183/183 |
| greedy order | 12 | 30 | 56 | 132 | 182 |

The naive "transfer matrix along a Singer cycle" is exponential in q² for every q.

**(M5) Exponential-sum formula (solid identity; heuristic evaluation).** For M > q+1,

  N = Σ_{θ ∈ (Z/M)^{lines}} Π_L ĉ(θ_L) · Π_P (1 + e((Hᵀθ)_P / M)),   ĉ(t) = M^{−1} Σ_{a=1}^{C} e(−at/M),   (F)

where H is the incidence matrix. This was checked exactly at q = 2, M = 4: it gives 0, 0, 64 for
C = 1, 2, 3 (`fourier_check.py`). The θ = 0 term 2^n(C/M)^n is the first-moment term: 17.09
against the true 64 at C = 3. The error terms Π_P |1+e(·)| = Π 2|cos(π(Hᵀθ)_P/M)| have no available
cancellation theorem. This is the moment/spectral barrier already listed in BARRIERS_INDEX.

## 5. Status of claims

| claim | label |
|---|---|
| Exact N(q,C), q ≤ 5 (table §0) | solid (exhaustive; q = 4, C = 3 matches known orbit sizes) |
| Lemma 1: N ≡ 0 (mod p) for C < q | solid, field-agnostic |
| Orbit congruences, 0 failures over all prime-power-order classes, q = 3, 4, 5 | solid (numerical) |
| Lemma 3 formula for Fix(J3), p > C | solid; checked at 8 (p,C) pairs |
| Theorem D: p³ ∣ N(p,4), p ≥ 7; p³ ∣ N(p,5), p ≥ 11 | solid (Weil + exhaustive scan); = W14-tangents-A17p (iii) + orbit–stabiliser, new only in the thresholds |
| Theorem D for C = 6 | 23 ≤ p ≤ 1427 (scan here to 139, review scan 140..1427) and p ≥ 2713; 1429 ≤ p ≤ 2711 open |
| Theorem D extends to q = p^h, p > C | heuristic / conditional on an F_q-analogue of Lemma 3, not proved |
| Theorem D uses primality | the only step that fails at q = 9 is orbit size p ≤ C (a characteristic statement); extension to q = p^h, p > C, is conditional |
| M1, M2 (gap N ∈ {0} ∪ [p³,∞)) | solid (elementary) |
| M3 | solid in conclusion (strict budget for CW/Brink/Schauz; borderline Alon CN case killed by per(H) ≡ det H ≡ 0 mod 2) |
| M4 | cut-width solid; state lower bound only for naive DP (heuristic for general DP) |
| Gap N ∈ {0} ∪ [c·p⁶, ∞) | solid-std sketch, not re-checked against Mitchell's full list |
| A route from Chevalley–Warning / Ax–Katz / Lucas to N ≠ 0 or N = 0 | refuted by M3 (degree budget and parity of det H) |
| Transfer matrix along a Singer cycle | barrier for naive DP (M4; heuristic for general DP) |

Novelty: the exact values N(5,4) = 14 611 075 and N(5,5), the exact Fix(J3) formula, and the
thresholds p_J(4) = 7, p_J(5) = 11 (improving the W14-tangents-A17p constant 149) were not found in the
repo or in the literature read. Theorem D itself is W14-tangents-A17p + orbit–stabiliser; the M3 mod-p
part repeats the wave-26 mod-p-codes barrier; M5 is the known moment barrier. The
literature read was two arXiv API searches on counting blocking sets modulo primes, which returned
nothing relevant. Lemma 2 and the qualitative form of Lemma 3 are in the repo (W14-tangents-A17p) and
in AGY (arXiv:2510.15332, Thm 1.2).

## 6. Possible continuations (none of them a route to proof)

* Scan C = 6 for 1429 ≤ p ≤ 2711 (140..1427 done by the review scan) to finish Theorem D there. This is cheap: about p² candidate
  shift sets per prime with k = 4, and about p³ with k = 5.
* Compute N(7,4) exactly by orbit enumeration over PGL(3,7) with canonical forms, then check
  7³ | N(7,4) as an independent test of Theorem D.
* Mod-2 and mod-3 values of N(p,C) through Sylow-2/3-invariant counts. By M1 this is invariant-set
  search under another name.

## TRIED_LOG entry draft

Index line:

- W31-modcount — Counting (1..C)-sets modulo primes (Sylow/orbit congruences, weighted counts, Chevalley–Warning, transfer matrix) — p³ ∣ N(p,C) for p > p_J(C) (p_J(4) = 7, p_J(5) = 11; = W14-tangents-A17p + orbit–stabiliser) but uses only the characteristic; congruences are existence-blind (gap N ∈ {0} ∪ [p³,∞)); CW/Brink budget fails since #lines = #points (Alon borderline killed by det H even).

### W31-modcount — Counting (1..C)-sets modulo primes via group actions and character sums
- **Wave / dir:** wave 31, 2026-12-12_wave31_modcount (memo.md, scripts/, data/)
- **Direction:** both (YES via N ≢ 0 mod r; NO via an exact formula N = 0); attempted, data
- **Method & exact parameters:**
  - Exhaustive DFS counts N(q,C) for q = 2, 3, 4, 5, all C, and q = 7 for C ≤ 3 (`count.c`).
  - Conjugacy classes of PGL(3,q), q ≤ 5, with Fix(g) per class; checked Burnside integrality and
    N ≡ Fix(⟨g⟩) mod r for every class of r-power order.
  - Lemma 1 (Sylow U fixes nothing, any q, C < q).
  - Lemma 3: exact parametrisation of J3-invariant sets by shift sets A ⊆ F_p with
    1 ≤ Σ_A(1+χ(w−a)) ≤ C. Checked against direct DFS at 8 (p,C) pairs. Weil thresholds
    p ≥ 67 / 409 / 2713 for |A| ≤ 3 / 4 / 5. Exhaustive scans: C = 4 to 257, C = 5 to 418,
    C = 6 to 139 (review scan extends C = 6 to 1427).
  - q = 7 and q = 9 checks of Fix(elation) and Fix(J3) at C = 4.
  - Exact exponential-sum formula (F), checked at q = 2.
  - Cut-width of Singer and greedy orders, q ≤ 13.
  - Polynomial-method (Chevalley–Warning / Brink / Alon on {0,1}^n) degree budget.
- **Outcome:**
  - Values: N(2,3) = 64; N(3,3) = 468; N(3,4) = 4330; N(4,3) = 640 (= 360 Baer + 280 unitals);
    N(4,4) = 370880; N(5,3) = 0; N(5,4) = 14 611 075 = 5²·17·31·1109 (73 PGL-orbits);
    N(5,5) = 708 297 300; N(7,3) = 0.
  - Congruence checks: 0 failures.
  - SOLID Theorem D: p > C and no J3-invariant set ⇒ p³ | N(p,C). Not a new theorem: orbit–stabiliser
    applied to W14-tangents-A17p (iii) (Szőnyi 1992 / AGY Thm 1.2); new are the exact Fix(J3) formula
    and the thresholds. This holds for C = 4, p ≥ 7 and C = 5, p ≥ 11 (W14 gave p ≥ 149 for C = 4); for
    C = 6 on 23..1427 (140..1427 by the review scan) and p ≥ 2713, with 1429..2711 open. Fix(J3) = 10 at
    (5,4), giving v₅(N(5,4)) = 2.
  - The only step that fails at q = 9 is orbit size p ≤ C, a characteristic statement; the extension
    to q = p^h with p > C is conditional on an F_q-analogue of Lemma 3 (not proved). At q = 9, C = 4 the elation fixes 7398 sets (Baer, unitals, …) and J3 fixes 279.
  - Meta (solid): (M1) all group congruences are N ≡ N^R, so YES is equivalent to invariant-set
    existence. (M2) gap N ∈ {0} ∪ [p³,∞), so a mod-p^k congruence can never separate 0 from
    positive, and NO needs N < p³ ⇔ N = 0. (M3) Chevalley–Warning / Brink / Schauz need Σ(r−1)d_L < n, which fails since
    #lines = #points; Alon's CN allows Σd_L = n, but the borderline parity encoding has coefficient
    per(H) ≡ det H ≡ 0 mod 2; exact encodings over F_r, r > q+1, need d_L ≥ q+2−C; the mod-p part
    repeats the wave-26 mod-p-codes barrier. (M4) any DP order has a cut with ≥ n−q−1 open lines
    (state bound 2^{n−q−1} only for naive DP). Gap c·p⁶ refinement: sketch, not re-checked against
    Mitchell's list. (M5) formula (F) has the first moment as its main term.
  - ROUTE TO PROOF: no.
- **Why it stopped:** Every exact congruence is satisfied by N = 0 and is field-agnostic beyond the
  characteristic. Upgrading to existence or non-existence reduces to invariant-set search or to the
  bound N < p³ (equivalent to the problem).
- **Untried variants:**
  - C = 6 J3 scan for 1429 ≤ p ≤ 2711.
  - Exact N(7,4) via orbit enumeration (independent test of 7³ | N).
  - Weighted counts with weights not polynomial in the loads (e.g. depending on the pair-load
    profile), evaluated through the Sylow congruence. Likely blocked by M1/M2 as well.
