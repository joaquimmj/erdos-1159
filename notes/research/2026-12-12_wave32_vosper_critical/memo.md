# Wave 32 — Inverse sumset theorems in Z_p (Cauchy–Davenport, Vosper, Freiman 2.4, Kneser) on (1..C)-sets

TRIED_LOG id: **W32-vosper-critical**. Direction: NO (lower bound) / barrier. Date: 2026-12-12.

Status: research memo, reviewed (review.md); no route: bounded loads give expansion for sumsets realised in S, near-critical level sets are not seen above the random level, so this restates Barrier F-energy (W30-sumproduct); required review edits applied.

## 0. Summary

The lens asks whether a (1..C)-set S of PG(2,p) at the centre of the window (|S| ≈ 2p..Cp) forces a
near-critical pair A+B in Z_p (|A+B| ≤ |A|+|B|+k), so that Vosper / Freiman 2.4 would give arithmetic
progressions, and then a rigid structure contradicting blocking. Result: **no route**.

1. **Lemma F (solid; premise refuted as stated).** The "convolution constraint along a third parallel class"
   does not exist for general S. Over R, the projections of a function on AG(2,p) to the p+1 parallel classes
   are independent apart from their common total (Fourier slice decoupling). Projections are coupled only through
   0/1-ness of S (discrete tomography). The convolution 1_A * 1_B appears, for instance, when S restricted to two classes is a
   product grid A × B (the converse fails: moving points along the third-class lines preserves that projection).
2. **Lemma R (solid, elementary).** Whenever an additive pair (A, λB) is realised point by point inside S (each sum
   a + λb is a distinct point of S on one line of a fixed class), the representation function is ≤ C. Then
   |A+λB| ≥ |A||B|/C, and a near-critical pair with excess k must satisfy (|A|−C)(|B|−C) ≤ C(C+k−1), so
   min(|A|,|B|) ≤ C + √(C(C+k−1)) ≤ 2C + (k−1)/2 (≈ 2C for bounded k, about 2.4C for a Freiman-2.4 excess
   k ≈ 0.4·min). Bounded loads force *expansion*, not criticality, for sumsets realised in S. Lemma R says nothing
   about level sets of pencil loads. *Heuristic*: Vosper / 2.4 can then only act at bounded scale, where
   configurations extend and nothing is prime-sensitive (Lemma LE of wave 19 proves this only for configurations
   of at most 6 literals at cap 4; its extension to general bounded configurations is itself heuristic).
3. **Lemma N (solid, folklore).** For every q, every point Z and every 1 ≤ c ≤ C, the union of c lines through Z
   meets every other line in exactly 1 or c points. There are only c exceptional lines. Equivalently, for any proper
   subfamily D of the parallel classes of an affine chart, c parallel lines in a direction outside D have constant
   load c on all of D. So any tomography or sumset argument that uses a proper subset of the classes (two classes plus
   a third, say) is satisfied at every size cp in the window, for every q. It cannot use primality.
4. **Prop. K (solid, explicit; a per-class refinement of W30-sumproduct).** The q = 27 two-graph (1..4)-set
   {(x, x³)} ∪ {(x, −x³)} (53 affine points plus one added ideal point) is exactly a Kneser mechanism. For each
   slope m ≠ 0, exactly one of x ↦ x³ ∓ mx has a kernel of order 3, so the {load ≥ 3} level set of that class is the
   index-3 subgroup H_m (|H_m + H_m| = |H_m| = 9, below Cauchy–Davenport), and {load = 4} = H_m ∖ {0}
   (size 8, |U+U| = 9 < 15, still below CD). W30-sumproduct already records H + H = H for H = {(x, x³)}, the
   two-graph (1..4)-set and its additive char-3 structure; Prop. K adds the identification of the level sets. At a prime p, an
   additive map is x ↦ ax, whose graph is a line (load p), so the exact mechanism disappears. Its approximate version
   (graphs with small doubling) is W30 Theorem F ("bounded additive structure"), which is already filed as a barrier.
5. **Data (finite).** Census of all affine level sets of pencil loads, {t : load = j} and {t : load ≥ j}, in every
   affine coordinate on every pencil: 17 test sets, 11 orders (q = 7, 9, 13, 17, 19, 23, 27, 29, 31, 41, 59), each
   compared with a random set of the same size (one random control per set; no significance claimed).
   - Prime witnesses (local-search sets at q = 7..31, repo witnesses at p = 41, 59): the all-size counts of
     Vosper-critical level sets (arithmetic progressions, |U| ≥ 3) and the largest critical size are at the random
     level. The count of critical level sets with |U| ≥ 5 sits above random for q13 (228 vs 141), q19 (138 vs 122)
     and p41 (10 vs 2); with one random control per set this is not significant. For example,
     p = 31, |S| = 80: 3863 AP level sets against 4123 for random, largest critical size 11 against 8. p = 59, |S| = 195:
     316 against 420, largest 5 against 5.
   - q = 27: the two-graph set has exactly 26 level sets that are cosets of a subgroup of order 9. Generic (1..7)-sets at
     q = 27 found by local search have 0, and so do random sets. Generic sets at q = 27 look like generic sets at primes.
   So criticality is neither forced at primes nor present in generic sets at 3^r. It only marks the algebraic 3^r
   construction.

**ROUTE TO PROOF: no.** Upper load bounds give expansion (|A+B| ≥ |A||B|/C). The lower bound (blocking) is a covering
condition (sumset = everything). Neither side ever produces a sumset that is small compared with its summands, except
at bounded scale min ≤ C + √(C(C+k−1)) ≤ 2C + (k−1)/2. Inverse theorems (Vosper, 2.4, Serra–Zémor, Grynkiewicz, Candela–Serra–Spiegel) have no
input. The same holds for Kneser at 3^r: the subgroup level sets come from the specific construction, not from the
(1..C) condition.

## 1. Set-up

PG(2,p), S a (1..C)-set, N = |S|. Choose a line ℓ∞ and affine coordinates. The parallel classes are indexed by
m ∈ F_p ∪ {∞}. For the class of slope m, the lines are y = mx + b, b ∈ F_p, and f_m(b) = |S_aff ∩ {y − mx = b}|.
Then 1 − [m ∈ S∞] ≤ f_m ≤ C − [m ∈ S∞], where m ∈ S∞ means that the point at infinity of the class is in S.

More invariantly: for a point Q and a line L0 ∋ Q, the lines through Q other than L0 carry a coordinate t ∈ F_p that
is canonical up to AGL(1,p). Take a line M ∌ Q and parametrise P(t) = A + tB, with B = M ∩ L0. So every *level set*
U_j(Q, L0) = {t : |S ∩ QP(t)| = j} is a subset of F_p whose additive type (AP, small doubling, coset) is well defined.
Changing L0 acts by a Möbius map, which does not preserve AP-ness. The census therefore runs over all (Q, L0).

## 2. Lemma F — no convolution constraint across classes

**Lemma F.** Let h: F_p² → R. Then f̂_m(ξ) = ĥ(ξ·(−m, 1)) for ξ ≠ 0 (and f̂_∞(ξ) = ĥ(ξ·(1,0))). These p+1
punctured frequency lines partition F_p² \ {0}. Hence, for any set D of classes and any functions g_m (m ∈ D) with a
common sum, there is a real h with f_m = g_m for m ∈ D.

*Proof.* Standard (the finite Fourier slice theorem): every nonzero frequency lies on exactly one line through 0.
Prescribe ĥ on each slice from ĝ_m, arbitrary on the other slices, and ĥ(0) = common sum. ∎

So the only coupling between classes is integrality and 0/1-ness. Already for three directions this is the
NP-complete consistency problem of discrete tomography (Gardner–Gritzmann–Prangenberg 1999; recalled, not re-read).
A "third-class convolution" f_{m3} = 1_A * 1_B (up to dilation) holds if (for instance when) S_aff is a product grid in the
coordinates of the first two classes; the converse fails (moving points along m3-lines preserves f_{m3}). For a grid, the first two classes have loads |B| and |A|, so |A|, |B| ≤ C and
|S_aff| ≤ C². At the window centre a product is impossible, and the lens's premise is **refuted as stated**.
In general, f_{m3}(c) = #{(b1, b2) ∈ S : αb1 + βb2 = c} is a *graph-restricted* sumset along the bipartite graph S,
whose degrees are f_{m1}, f_{m2} ∈ [1, C]. The (1..C) condition says that this restricted sumset is all of F_p with
multiplicities in [1, C].

## 3. Lemma R — bounded representation forces expansion; criticality only at bounded scale

**Lemma R.** Let A, B ⊆ F_p, λ ≠ 0, and suppose r(x) = #{(a,b) ∈ A × B : a + λb = x} ≤ R for all x. Then
|A + λB| ≥ |A||B|/R. If also |A + λB| ≤ |A| + |B| − 1 + k, then (|A| − R)(|B| − R) ≤ R(R + k − 1). In particular,
min(|A|, |B|) ≤ R + √(R(R+k−1)).

*Proof.* |A||B| = Σ r ≤ R|A+λB| ≤ R(|A|+|B|−1+k). Rearranging gives |A||B| − R|A| − R|B| + R² ≤ R² + R(k−1). ∎

**Where R ≤ C comes from.** Here are the realisations of a sumset inside a (1..C)-set:
- (i) a grid A × B ⊆ S_aff in the coordinates of two classes, with the sums read on a third class;
- (ii) for two vertical lines x = a, a′ with fibres Y, Y′, the secant through (a, y) and (a′, y′) has slope
  (y′ − y)/(a′ − a). Coincidences in Y′ − Y are pairs of parallel secants, and |Y|, |Y′| ≤ C;
- (iii) any family of distinct points of S that lie on one line for each fixed sum.

In all of these cases R ≤ C. (In (ii) the summands have size ≤ C anyway.) Lemma R applies only to sumsets realised
point by point in S in this way; it says nothing about level sets of pencil loads. So a Vosper-critical pair (k = 0)
realised in S has min(|A|,|B|) ≤ C + √(C(C−1)) < 2C, and in general min ≤ 2C + (k−1)/2; a Freiman 2.4 pair
(k ≈ 0.4 min) has min(|A|,|B|) ≈ 2.4C = O(C). Those are bounded configurations. *Heuristic*: bounded local
configurations extend and are blind to the characteristic. Lemma LE (wave 19) proves this only for configurations of
at most 6 literals at cap 4, and W19 itself calls the extension to general bounded local arguments heuristic; sizes
about 2C (14 at C = 7) are outside what LE proves.

**Covering side.** The lower bound says that every projection is surjective: π_m(S) = F_p. Cauchy–Davenport gives
surjectivity only for sumsets; S would have to contain X + Y with X, Y on lines of two directions, and then loads in
those directions are ≥ |X|, |Y|. Covering F_p by X + Y needs |X| + |Y| ≥ p + 1 > 2C. So CD-type covering is
incompatible with the cap as soon as p > 2C − 1. (Solid; this is the product case of Lemma F again.)

## 4. Lemma N — any proper subfamily of directions is satisfiable at every q

**Lemma N.** Let Z be a point and 1 ≤ c ≤ C. The union U_c of c lines through Z (|U_c| = cq + 1) meets every line not
through Z in exactly c points, every line through Z outside the c in 1 point, and the c lines in q + 1 points. In
affine form: for any set D of at most p of the p+1 parallel classes, c parallel lines in a direction ∉ D give
load ≡ c on all of D.

*Proof.* Direct. ∎ (Folklore; it is the c-line version of the "S = a line" remark in wave 26.)

So the two-class tomography plus third-class constraint, and indeed any constraint on all lines except boundedly many,
is met with constant loads at sizes cp across the window, at every prime. A NO proof has to see the loads of every
line (all p+1 directions at every point). A sumset statement about boundedly many classes cannot be prime-sensitive.

## 5. Prop. K — the q = 27 two-graph is a Kneser configuration; its prime analogue is trivial

S = {(x, x³)} ∪ {(x, −x³)} ⊂ AG(2,27). The two graphs share the origin, so S_aff has 53 points; the line at infinity
has load 0, and the script adds one ideal point, giving 54 points in all. Loads ∈ {1, 2, 3, 4}, cap 4 (checked in
review: min 1, max 4). On the line y = mx + b, the graph of ±x³ contributes #{x : x³ ∓ mx = b}. The maps φ±_m(x) = x³ ∓ mx are
F_3-linear with ker φ±_m = {0} ∪ {x : x² = ±m}. Since −1 is a non-square in F_27, exactly one of ±m is a square for
m ≠ 0. So one graph contributes 3·[b ∈ H_m] with H_m = Im φ, a subgroup of order 9, and the other contributes 1.
The line y = mx through the origin has load 3 (the shared origin is counted once). Hence the {load ≥ 3} level set of
class m is exactly H_m, with H_m + H_m = H_m (a Kneser-critical pair, below CD), and {load = 4} = H_m ∖ {0}, of size 8
with |U+U| = 9 < 15, still below CD. The census in §6 finds exactly these 26 = |F_27^*| coset level sets. This refines
W30-sumproduct, which already records H + H = H for H = {(x, x³)}, the two-graph (1..4)-set and its additive char-3
structure.

At prime p: an additive f: F_p → F_p is x ↦ ax. A union of k < p graphs of additive maps contains a line through the
origin with load p. The exact mechanism is therefore impossible at primes for trivial reasons. The approximate
version, graphs Γ_f with |Γ_f + Γ_f| ≤ K|Γ_f|, is W30 Theorem F: every (≤C)-set has bounded additive structure, and
dimension-d progressions P ⊇ S with density δ have side lengths ≤ C/δ, so N ≤ δ(C/δ)^d. That is filed as Barrier
F-energy. The present lens adds nothing beyond it.

## 6. Numerics

Scripts are in `scripts/`; outputs are in `out/`. Everything ran on 1 core at nice 19, under 6 CPU-minutes in total.
- `plane.py`: PG(2,q) for q prime and q = 9, 27 (own GF(3^r) tables).
- `sets.py`, `find_sets.py`, `find_more.py`: local search for (1..C)-sets, the Baer / Hermitian (q = 9) and two-graph
  (q = 27) sets, and a loader for the repo witnesses p41_K5, p59_K7 (2026-12-11_sweep_p41_151/witnesses). Every set
  was checked to have min load ≥ 1 and max load ≤ C.
- `levelsets.py`, `run_levelsets.py`: the level-set census over all (Q, L0) for q ≤ 31 (120 random points Q for
  p = 41, 59). Level sets U = {load = j} and {load ≥ j} with 2 ≤ |U| ≤ q − 2. The excess is |U+U| − min(q, 2|U|−1).
  "crit" means excess ≤ 0 with 3 ≤ |U| and 2|U|−1 ≤ q−2; at primes these are exactly the APs, by Vosper. Each set is
  compared with a uniformly random set of the same size, with the same Q sample.
- `q27_check.py`: counts level sets of order 9 with |U+U| = 9 (subgroup cosets) at q = 27.

Results (`out/levelsets_summary.txt`; columns: largest critical |U|, number of critical U with |U| ≥ 5, number below CD):

| set | N | cap | set: kmax_crit / #crit≥5 / #below CD | random: same |
|---|---|---|---|---|
| q7 local search | 14 | 4 | 3 / 0 / 0 | 3 / 0 / 0 |
| q13 | 26 | 5 | 6 / 228 / 0 | 6 / 141 / 0 |
| q17 | 40 | 5 | 8 / 156 / 0 | 8 / 155 / 0 |
| q19 | 44 | 6 | 9 / 138 / 0 | 9 / 122 / 0 |
| q23 | 52 | 6 | 10 / 103 / 0 | 9 / 109 / 0 |
| q29 | 70 | 6 | 8 / 79 / 0 | 10 / 100 / 0 |
| q31 | 80 | 7 | 11 / 75 / 0 | 8 / 86 / 0 |
| p41 repo (cap 5) | 99 | 5 | 6 / 10 / 0 | 6 / 2 / 0 |
| p59 repo (cap 7) | 195 | 7 | 5 / 2 / 0 | 5 / 2 / 0 |
| q9 Baer | 13 | 4 | 3 / 0 / 104 | 4 / 0 / 111 |
| q9 Hermitian | 28 | 4 | 3 / 0 / 252 | 4 / 0 / 137 |
| q9 local search | 22 | 5 | 4 / 0 / 133 | 4 / 0 / 137 |
| q27 two-graph | 54 | 4 | 9 / 390 / 390 | 13 / 1069 / 1082 |
| q27 local search | 72 | 7 | 13 / 1259 / 1239 | 13 / 1420 / 1319 |
| q27 local search | 80 | 7 | 13 / 1556 / 1158 | 13 / 1539 / 1163 |

Cosets of order 9 at q = 27 (`out/q27_cosets.txt`): two-graph 26; local-search sets 0 and 0; random sets of sizes 54
and 80: 0 and 0.

Reading:
- (a) At primes, the critical level sets of witnesses are as common as for random sets of equal size. The ratio of AP
  counts set/random (`out/levelsets.json`, field vosper_AP) lies in 0.82–1.10 for the 9 local-search prime sets. It is
  0.75 (p = 59) and 0.47 (p = 41) for the group-invariant repo witnesses, which have *fewer* APs. No forced
  criticality is visible.
- (b) "Below CD" at q = 9, 27 is mostly small cosets of F_3 (size 3), equally frequent in random sets. It is not a
  signature of (1..C)-sets.
- (c) The only (1..C)-specific Kneser signal is the algebraic one (Prop. K). Generic (1..C)-sets at q = 27 do not show it.
  A statement of the form "(1..C)-set ⇒ critical level set" would therefore be false at q = 27 for generic sets as well
  as at primes. No primality-sensitive statement can be extracted from these statistics.
- (d) Caveat: these are finite data at small q (q ≤ 59), with one random control per set. They are evidence about
  typical behaviour, not proofs.

## 7. Where the inequality is too weak (precise)

A Vosper-based NO proof would need a step of the form

> (V) for every (1..C)-set S in PG(2,p) with 2p ≤ N ≤ Cp, there are a point Q and subsets A, B of a pencil
> coordinate (or of a projection), each of size ≥ εp, with |A + B| ≤ |A| + |B| + k(C).

*Heuristic* (not a lemma): (V) cannot come from the loads directly. Upper bounds give |A+B| ≥ |A||B|/C (Lemma R), and lower bounds give
covering. The only identities linking pencils are the pencil identity Σ_{L∋Q} x_L = N + p[Q ∈ S] and its sums
(waves 24, 30), which constrain totals, not positions (Lemma F). And (V) is false at small p for actual witnesses at
the random level (§6). So it could at best hold for p > p0(C), where it is vacuously equivalent to NO. This is the same
missing step as in wave 30 ("bounded loads ⇒ intermediate-scale structure"), now in additive form: "bounded loads ⇒
small doubling" is the *opposite* of what bounded loads imply.

Variant considered and rejected: graph-restricted sumsets A +_G B with G = S (bounded degree, N edges). The (1..C)
condition makes A +_G B = F_p with multiplicity ≤ C for all p − 1 dilations. Restricted-sumset inverse theorems
(Balog–Szemerédi–Gowers type) need many representations, i.e. large multiplicity, which is again excluded by the cap.
This is the W30-sumproduct barrier.

## 8. Labels

- Lemma F (Fourier slice decoupling; premise "third class = convolution" refuted as stated; the convolution appears for product grids, not only for them): **solid** (standard).
- Lemma R and the bounded-scale corollary (for sumsets realised point by point in S): **solid** (elementary). The
  bound is min ≤ C + √(C(C+k−1)) ≤ 2C + (k−1)/2.
- Appeal to Lemma LE beyond 6 literals ("bounded configurations extend, blind to the characteristic") and §7's
  "(V) cannot come from the loads": **heuristic**.
- Covering-side incompatibility (X + Y ⊆ S, CD covering ⇒ loads ≥ (p+1)/2): **solid**.
- Lemma N (c concurrent lines, c exceptional lines, every q): **solid**, folklore.
- Prop. K (two-graph at q = 27: {load ≥ 3} level sets are subgroups H_m; trivial prime analogue): **solid** (proof plus
  computation; a per-class refinement of W30-sumproduct).
- "Bounded loads force near-critical pairs": **not observed above the random level** at finite p (data);
  as an asymptotic statement it is equivalent to the problem: **open, no mechanism**.
- "Generic (1..C)-sets at 3^r carry Kneser structure": **refuted on data** (q = 27, 2 sets; finite).
- Novelty: Lemmas F, R and N are standard or folklore. The level-set census was not found in the repo / literature
  read; Prop. K refines W30-sumproduct (H + H = H, two-graph (1..4)-set). The inverse-theorem literature (Vosper 1956; Freiman 2.4; Serra–Zémor; Grynkiewicz;
  Candela–Serra–Spiegel; Kneser) was recalled, not re-read in this wave.

## 9. TRIED_LOG entry draft

### W32-vosper-critical — Inverse sumset theorems in Z_p (CD, Vosper, Freiman 2.4, Kneser) on (1..C)-sets
- **Wave / dir:** wave 32, 2026-12-12_wave32_vosper_critical (memo.md; scripts/plane.py, sets.py, find_sets.py,
  find_more.py, levelsets.py, run_levelsets.py, q27_check.py; out/)
- **Direction:** NO (lower bound) / barrier
- **Method & exact parameters:** affine tomography of S on parallel classes and pencils, and the search for
  near-critical pairs. Lemma F: Fourier slice decoupling, so projections are independent over R and the third-class
  convolution appears for product grids (the converse fails). Lemma R: representation ≤ R ⇒ |A+λB| ≥ |A||B|/R, and near-critical
  (excess k) ⇒ (|A|−R)(|B|−R) ≤ R(R+k−1). Lemma N: c concurrent lines, c exceptional lines, every q. Prop. K: the
  q = 27 two-graph (53 affine points plus one added ideal point; loads {1,2,3,4}) has {load ≥ 3} level sets equal to
  the index-3 subgroups H_m = Im(x³ ∓ mx), and {load = 4} = H_m ∖ {0}. Census of all affine level sets of
  pencil loads over all (Q, L0): 17 sets (local search at q = 7..31 including 9, 27; Baer, Hermitian, two-graph;
  repo witnesses p41_K5, p59_K7), each against a random set of equal size; subgroup-coset count at q = 27. 1 core,
  nice 19, < 6 CPU-min.
- **Outcome:** Lemmas F, R, N and Prop. K are solid (Lemmas F, R, N standard / folklore; Prop. K a per-class
  refinement of W30-sumproduct; the census not found in the repo / literature read). Lemma F's convolution appears
  for product grids, but not only for them. Near-critical pairs realised point by point in S have
  min size ≤ C + √(C(C+k−1)) ≤ 2C + (k−1)/2, i.e. bounded scale; that bounded scale is field-agnostic is heuristic
  (Lemma LE proves it only up to 6 literals at cap 4). Census over 11 orders: at primes the all-size AP
  (Vosper-critical) level-set counts are at the random level (set/random 0.82–1.10 for local-search sets, 0.47 and
  0.75 for the repo witnesses; p = 31: 3863 vs 4123; p = 59: 316 vs 420); #crit ≥ 5 sits above random for q13, q19
  and p41 (228/141, 138/122, 10/2); one random control per set, no significance claimed. At q = 27 the two-graph set has
  exactly 26 order-9 coset level sets, while generic local-search (1..7)-sets at q = 27 and random sets have 0.
  The premise "third class = convolution" is refuted as stated. "Bounded loads force criticality" is not observed
  above the random level at finite p; asymptotically it is equivalent to NO. Reviewed (review.md), required edits
  applied. ROUTE TO PROOF: no.
- **Why it stopped:** barrier. Bounded loads imply expansion (|A+B| ≥ |A||B|/C), and blocking implies covering.
  Neither produces small sumsets realised in S except at scale O(C), so inverse theorems (Vosper, 2.4, Serra–Zémor, Grynkiewicz,
  Candela–Serra–Spiegel) get no input. The Kneser structure at 3^r belongs to the algebraic construction, not to
  generic (1..C)-sets. The approximate (small-doubling graph) version is W30 Theorem F / Barrier F-energy. This wave's barrier is the
  additive-combinatorics restatement of W30-sumproduct's "Why it stopped" (Barrier F-energy).
- **Untried variants:** criticality of level sets under Möbius-invariant notions (projective APs / cross-ratio orbits
  on PG(1,p)) rather than affine charts; restricted sumsets along the bipartite graph S with the *joint* constraint over
  all p − 1 dilations (a Kakeya/direction-type count, close to W31-directions); the census at q = 243 and on more
  repo witnesses (p ≥ 101) with several random controls.
