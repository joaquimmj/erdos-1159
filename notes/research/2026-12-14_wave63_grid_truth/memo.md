# Wave 63 — grid_truth: is the "near-Steiner residual ⇒ positive grid density" target even true?

Date: 2026-12-14. Track key: `grid_truth`. Direction: NO (c(PG(2,p)) → ∞ over primes), cubic sub-case of NO_4.
Inputs: the external notes (research/alteration, fc1a5e3) `grid_dispersion.md`, `cubic_joint.md`, `cubic_gap.md` §6,
`cusp_trace.md` (read-only copy); repo memos W4-fp-greentao, W5-medial, W11-green68, W44-sg-core-bounded-kelly, and
the wave-63 reviews `2026-12-14_wave63_review_grid` and `2026-12-14_wave63_review_cubic`.
Literature anchor: S. Asgarli, D. Ghioca, C. H. Yip, arXiv:2510.15332, Des. Codes Cryptogr. 94 (2026) 217: unions of a
bounded number of bounded-degree curves never block for q large. The residual statements below are the
"complement of one cubic" side of that picture and say nothing beyond it about blocking.

Labels: PROVED / SKETCH / HEURISTIC / NUMERICAL / FALSE. "PROVED (given X)" means a complete argument whose only
inputs are the named statements, which are themselves at SKETCH level.

## 0. Bottom line

1. **T has no content of its own (PROVED given GD + CJ1 + budget, §2).** In the residual class (p prime, S a
   (1..4)-set containing all but h ≤ h₀ points of an irreducible cubic X, R = S∖X), T is **logically equivalent to
   "this class is empty for all large p"**. We call that statement NoCubic₄. The reason: the external notes
   prove that every such R is dispersed (cubic_joint Thm 1), and dispersed cap-C sets have o(n⁴) grids
   (grid_dispersion). So T can only hold vacuously. A proof of T *is* a proof of NoCubic₄. NoCubic₄ is the
   conclusion of W4 Theorem 1, a special case of NO_4, and is open.
2. **The standalone (geometry-only) form T′, "every planar near-STS of size ≍ p has G ≥ δn⁴", is the W5
   mediality conjecture at 1% density (PROVED given GD, §2.3).** It sits between two statements: Conjecture T
   (W4) ⇒ T′ ⇒ "near-STS of size ≍ p are never dispersed" (weak Conjecture T). It is **not** an independent
   mechanism. Grid closure at positive density and non-dispersion are the same thing over large characteristic.
3. **There is no evidence that "incidence constraints force closure" (NUMERICAL, §3).** In every non-cubic
   object we could build or find, the closure rate of 2-row partial grids is the random rate: n·κ ≈ 1–1.7,
   against n·κ = n for cubics. The objects were W5's 80 non-medial annealed near-STS (p = 11..31), 22 annealed
   near-STS (p = 11..43), larger annealed systems at p = 53, 71, 101, and the exact planar STS(19) ⊂ PG(2,11),
   which has D = 0 and n·κ = 1.30. Within the W5 table, lower defect D/m goes with only a weak rise in n·κ
   (r = −0.35, confounded with p). No set approaches κ bounded below.
4. **The hypothesis class cannot be sampled at finite p (NUMERICAL + known).** It is empty at p = 13
   (c(PG(2,13)) = 5). At p = 11 the one exact object we found has a 9-point residual. Only 50% of its pairs are
   "near-Steiner" and it has **0** grids, because the O(p) error swamps the C(ρ,2) pairs. With a full cubic
   forced, annealing the (1..4)-violation at p = 17..37 stalls at 24–188 uncovered lines. The residuals it
   produces are 40–58% non-Steiner, with n·κ in 0–5, at the random level.
5. **Verdict.** T is **not plausibly provable as a lemma on the way to NO**. Within the residual class it is
   *equivalent* to the target (NoCubic₄). As a geometry-only statement it is *equivalent in strength to the W5
   mediality conjecture (Conjecture T, 1% form)*, which the data do not support at accessible sizes. It is not
   shown FALSE: no finite computation can falsify an asymptotic statement about a class that is empty or
   unsampleable at small p. The honest label is **EQUIV_NO_C** (cubic case): T ⇔ NoCubic₄ ⊂ NO_4.

## 1. Precise definitions (from the external notes, checked)

**Setting.** p > 3 prime, S ⊂ PG(2,p) with 1 ≤ |S ∩ ℓ| ≤ 4 for all lines ℓ, and s = |S| = 2p + O(√p) by the two
incidence moments. X is a geometrically irreducible cubic over F_p with h = |X(F_p)_sm ∖ S| ≤ 12. The
dichotomy of `cubic_gap.md` (1) says a ≤ 2p/3 + O(p^{3/4}) or h ≤ 12. R = S ∖ X and ρ = |R| = p + O(√p) + h. For a
line ℓ write i = |ℓ ∩ X|, r = |ℓ ∩ R|, y = |ℓ ∩ S|.

**Near-Steiner (`grid_dispersion.md` §4, via `cubic_gap.md` §6).** *All but O(p) of the C(ρ,2) pairs of R lie on a
line with i = 1 and r = 3* (a 4-secant carrying one cubic point and three residual points). Equivalently, the
exact R-triple system {ℓ ∩ R : i(ℓ) = 1, r(ℓ) = 3} misses only O(p) pairs. That is a near-STS with D = O(ρ) in
the W4 sense, plus the extra condition that every block lies on a 1-secant of X. The pair budget, re-derived
(SKETCH, agrees with the notes and the wave-63 cubic review):

| line type | pairs of R on it | reason |
|---|---|---|
| i = 0 | O(p) | U = Σ_{i=0}(r−1) = O(p) (cubic_gap §6) and r ≤ 4 |
| i = 1, r = 2 | O(p) | these are lines with y = 3, and D = #{y ∈ {2,3}} ≤ 3p + 9/8 |
| i = 2 | O(p) | m₂ = O(p) (tangents) and r ≤ 2 |
| i = 3 | 0 | r ≤ 1 by the cap |
| i = 1, r = 3 | C(ρ,2) − O(p) | the rest |

Through each P ∈ R the pencil splits as ~p/3 external, ~p/2 one-point and ~p/6 three-point secants of X (S₃
monodromy). Near-Steiner then says R ∖ {P} sits two-per-line on the one-point secants. The count p/2 · 2 = p is
consistent with ρ ≈ p.

**Dispersion (cubic_joint Thm 1, SKETCH, reviewed GAP_FIXABLE in wave63_review_cubic).** If a_X ≥ (1/2+ε)p, every
degree-d curve contains O_ε(d²√p) points of R. So R is dispersed in the sense of grid_dispersion §1.

**Grids and the density needed.** An ordered grid is a 3×3 array of 9 distinct points of R whose rows and columns
are blocks. For a near-STS the number of 2-row partial grids (the W5 "tot") is n⁴(1 − O(1/n)). The closure
fraction κ = G/tot is therefore G/n⁴ up to 1 + o(1).

* *Needed for a contradiction via grid_dispersion:* **G ≥ δ n⁴ for a fixed δ > 0** along infinitely many primes,
  i.e. κ ≥ δ, i.e. **n·κ → ∞ linearly in n**. Because the theorem is ineffective (o(n⁴) with no rate, review
  item R2), nothing weaker suffices: G ≥ n^{4−ε}, or even n⁴/log log n, gives no contradiction.
* *Needed by W5's group route (M99):* κ ≥ 0.99. grid_dispersion lowers this to any fixed δ (a "1% mediality").
* *Observed:* cubic sets have κ = 1 (n·κ = n). A random STS has n·κ ≈ 1 (review §E: 0.90–0.99). Everything
  else we measured has n·κ ∈ [0.8, 5] (§3).

## 2. Logic

### 2.1 Inputs (all SKETCH, from the external notes)

* **GD** (grid_dispersion §1–3; review: GAP_FIXABLE, needs large characteristic, not primality). If U ⊂ PG(2,p) is
  dispersed with cap C, then G(U) = o(|U|⁴), also for any sub-family of triples.
* **CJ1** (cubic_joint Thm 1). In the residual class with a_X ≥ (1/2+ε)p, R is dispersed.
* **BUD** (cubic_gap §6 budget, table above). In the residual class, R is near-Steiner.

### 2.2 T ⇔ NoCubic₄ (PROVED given GD, CJ1, BUD)

Let T be: "for p ≥ p₀, the residual R of every (1..4)-set containing all but h ≤ h₀ points of an irreducible cubic
has ≥ δ ρ⁴ closed grids" (for some fixed δ > 0).

* (⇐) If the class is empty for p ≥ p₀, T holds vacuously.
* (⇒) Suppose the class is non-empty for infinitely many p. By CJ1 those residuals form a dispersed sequence with
  cap ≤ 3 on blocks. GD gives G = o(ρ⁴), contradicting T along that sequence.

So T ⇔ NoCubic₄ := "for large p, no (1..4)-set contains all but h₀ points of an irreducible cubic". NoCubic₄ is
the conclusion of W4 Theorem 1 (there conditional on Conjecture T) and a special case of NO_4 (c(PG(2,p)) ≥ 5 for
large p). Hence **NO_4 ⇒ T**. T is false iff cap-4 blockers containing a full cubic exist for infinitely many
primes, which would be a YES-type phenomenon. **The step "incidence constraints force positive grid density" is
therefore not a lemma one can prove first and then use. Any proof of it already proves NoCubic₄ directly.**

### 2.3 The geometry-only form T′ and W5 (PROVED given GD; Conjecture-T ⇒ T′ uses W5 Lemma 2 as corrected)

T′: "for all K, c, every near-STS R ⊂ PG(2,p) (cap ≤ 4, |R| = m ≥ cp, D ≤ Km) has G ≥ δ(K,c) m⁴ for p ≥ p₀."

* **Conjecture T (W4) ⇒ T′.** Conjecture T puts R within ηm of a coset x+H on an irreducible cubic with 3x ∈ H. The
  corrected W5 Lemma 2 (with the 3x ∈ κ+H hypothesis) then gives at most C(η + 1/m)m⁴ non-good quadruples.
* **T′ ⇒ weak Conjecture T** ("no dispersed near-STS sequence with m ≍ p"). A dispersed near-STS sequence has
  G = o(m⁴) by GD.
* The converse T′ ⇐ weak-T does **not** follow. A non-dispersed sequence needs only εm points on a bounded-degree
  curve, which does not force δm⁴ closed grids.

So T′ is the **1% version of the W5 mediality lemma** (W5's forward direction). It is sandwiched between
Conjecture T and its dispersion-only weakening. W5 recorded "mediality lemma ⇔ Conjecture T (mod [L])" at the 99%
level. GD shows that at the 1% level mediality is exactly *non-dispersion*. **The grid-closure formulation adds
no leverage over Conjecture T.** This also settles the W5 untried variant "reconcile 0.04–0.23 (W4) with 1/m (W5)".
They are the same quantity at m = 11..19. The W4 values are m·κ ≈ 1–3 at small m, i.e. the same random rate (§3.1).

### 2.4 Where it must fail at q = 3^r

GD fails at bounded characteristic (review item 22): y = x^{3^j} over F_{3^{2j+1}} is an exact dispersed STS with
q⁴ − O(q³) grids. In char 3 the cap-4 two-cuspidal-cubic families at q = 9, 27 contain full cubics (review_cubic),
and CJ1 fails there (every tangent of y = x³ is a flex tangent). So NoCubic₄ is false at q = 3^r and T fails
exactly where it must. The prime-sensitive inputs are CJ1 and the last step of GD, not the grid mechanism.

## 3. Computations (NUMERICAL)

All scripts are in `scripts/` (python3 + numpy; pysat/CaDiCaL for SAT). Outputs are in `out/` and point sets in
`out/sets/`. `scripts/gridlib.py::grid_stats` reproduces W5's count on the KSTTG STS(19): 4104/60192. The multi-valued
counter `scripts/multi.py` reproduces the external table's 84672 for the W3 p = 11 blocker (all triples), 1296 for
its cubic and 0 for its residual. For E(F_101), y² = x³+x+1, n = 105: κ = 1 and G/n⁴ = 0.79.
Normalisation: n·κ ≈ 1 is the random rate and n·κ = n is cubic.

### 3.1 Re-analysis of W5's 97 annealed near-STS (`scripts/w5_reanalysis.py`, `out/w5_reanalysis.txt`)

* 17 sets are medial (κ > 0.35). All of them are cubic or cubic-plus-one, with D/m ∈ [0.75, 1.17].
* The 80 non-medial sets have D/m ∈ [0, 3.59] and m·κ mean 1.48, sd 0.59. By p: 2.14 (p = 13), 1.33 (17),
  1.36 (19), 1.21 (23), 1.08 (29), 1.19 (31).
* corr(D/m, m·κ) = −0.35. By D/m band: [0,1.5) 1.69; [1.5,2.5) 1.34; [2.5,3.5) 1.11. Most of this trend comes from
  small p (p = 13 sets have both the lowest D/m and the smallest m). Even the best band is a factor ~n/1.7 below
  positive density.
* **Exact planar STS(19) ⊂ PG(2,11) (D = 0): m·κ = 1.30.** At this size an *exactly* Steiner planar system closes
  grids at the random rate. Small, but the cleanest data point against a purely incidence-driven closure mechanism.

### 3.2 Experiment A: new annealing of the W4 objective, m = p (`scripts/exp_anneal.py A`, `out/expA*.jsonl`)

| p | D/m (2–3 seeds) | max on one cubic | n·κ | G/n⁴ |
|---|---|---|---|---|
| 11 | 0.64 | 10/11 | 0.78 | 0.005 |
| 13 | 0.92 | 10–11/13 | 1.30–4.24 | 0.008–0.025 |
| 17 | 1.47 | 12/17 | 1.21–1.46 | 0.007–0.009 |
| 19 | 1.74 | 11–13/19 | 1.47–1.69 | 0.008–0.010 |
| 23 | 2.26–2.39 | 12/23 | 1.16–1.70 | 0.005–0.009 |
| 29 | 3.24–3.45 | 12–13/29 | 1.26–1.47 | 0.005–0.006 |
| 31 | 3.39–3.58 | 13/31 | 1.06–1.28 | 0.004–0.005 |
| 37 | 4.54–4.70 | 13/37 | 1.17 | 0.003 |
| 43 | 5.72 | 13–14/43 | 1.06–1.30 | 0.003 |

(Per-run rows: `out/tables.md`.) This annealer finds neither the cubic nor any near-STS with D/m bounded as p
grows, which matches W4 (D = 3.41m at p = 31). The closure rate stays at the random level throughout.

### 3.3 Experiment C1: larger p (`scripts/exp_large.py C1`, `out/expC1.jsonl`)

| p | D/m | uncovered-pair fraction | max load | max on one cubic | n·κ | G/n⁴ |
|---|---|---|---|---|---|---|
| 53 | 7.60 | 0.29 | 4 | 13/53 | 1.07 | 0.0019 |
| 71 | 11.30 | 0.32 | 4 | 14/71 | 1.08 | 0.0012 |
| 101 | 18.55 | 0.37 | 5 | 14/101 | 1.10 | 0.0006 |

Caveat: these are partial triple systems, not near-Steiner, because D/m grows. They measure the planar random
rate (n·κ → ≈ 1.1, G/n⁴ ∝ 1/n), not T. No near-Steiner non-cubic planar system of size ≍ p is known for large p.
Its existence is exactly what Conjecture T denies.

### 3.4 Experiment C2: perturbed cubic at p = 101 (`out/expC2.jsonl`)

Replace a fraction η of E(F_101) (n = 105) by random points:

| η | 0 | 0.05 | 0.1 | 0.2 | 0.3 | 0.5 | 0.7 | 1.0 |
|---|---|---|---|---|---|---|---|---|
| uncovered pairs | 0.02 | 0.18 | 0.31 | 0.48 | 0.56 | 0.62 | 0.63 | 0.64 |
| n·κ | 105 | 104.5 | 102.3 | 87.1 | 42.5 | 3.1 | 1.3 | 1.2 |
| G/n⁴ | 0.79 | 0.37 | 0.17 | 0.028 | 0.003 | 1e-4 | ~0 | ~0 |

Grid density tracks the fraction on the cubic (roughly faster than (1−η)⁹), and so does the near-Steiner
property. Both are destroyed together. This illustrates §2.3: positive grid density ⇔ a positive fraction on a
cubic.

### 3.5 Experiment B: the actual residual class

* **Exact SAT (`scripts/sat_cubic.py`, `sat_cubic_all.py`, `out/sat_p11.txt`).** At p = 11 the class y² = x³ + x
  (|E| = 12) admits a (1..4)-set S ⊇ E. It has |S| = 21 and ρ = 9, and was re-verified line by line
  (`out/sat_p11_1_0.txt`). Eight classes are UNSAT (solver verdict, no certificate). Two timed out at 120 s. The
  rest were not run for lack of CPU. At p = 13 the two classes tested ((1,0), (2,3)) are UNSAT, as they must be (c(13) = 5).
  Only Weierstrass (rational-flex) cubics were tested.
* **Pair budget of the p = 11 residual (`scripts/pair_budget.py`, `out/pair_budget_p11.txt`).** Of the 36 pairs,
  18 are on (i,r) = (1,3) lines, 15 on (1,2) and 3 on (2,2). The near-Steiner fraction is 0.50. There are 6 blocks
  and **0** 2-row partial grids. So the asymptotic near-Steiner structure is invisible at the only prime where the
  class is known to be non-empty.
* **Annealing E ∪ R against the (1..4) violation (`exp_anneal.py B`, `out/expB.jsonl`).** Two curves per p,
  |S| = 2p+1 and 2p+4, p = 17, 23, 29, 37. Best violations: 24–32 (p = 17), 60–66 (23), 108–113 (29), 179–188 (37)
  uncovered lines, plus 0–16 over-full. Residuals have 40–58% of pairs off any R-block (49–69% off 1-secant
  blocks) and n·κ ∈ {0, 0.33, 1.2–2.4, 5.1}. Near-blockers containing a cubic are **not** near-Steiner. The
  near-Steiner property is a consequence of *exact* blocking plus asymptotics (BUD), not of approximate blocking.
  Hence T cannot be tested on relaxed objects either.

### 3.6 Stored (1..4)- and (1..5)-sets (`scripts/stats_stored.py`, `out/stats_stored.txt`)

Each set is compared with the mean of 3 uniformly random subsets of the same size.

| set | n | ≥ on one cubic | exact-3 grids | n·κ (all collinear triples) | random same size |
|---|---|---|---|---|---|
| q7_cap4 | 16 | 12 | 0 | 1.38 | 2.25 |
| q11_cap4 | 21 | 12 | 0 | 3.64 | 2.39 |
| W3 p = 11 (cubic + residual) | 21 | 12 | 0 | 3.64 | 2.84 |
| q13_cap5 | 29 | 15 | 0 | 4.40 | 3.81 |
| q17_cap5 | 44 | 15 | 0 | 5.43 | 5.12 |
| q19_cap5 | 50 | 15 | 0 | 5.30 | 5.65 |
| test_sets q7 (4 sets) | 16–20 | 12 | 0 | 1.34–2.19 | 2.12–3.66 |

The stored blockers have **no** closed grid in their exact 3-line systems. With all collinear triples, closure is
within ×0.6–1.5 of random. The p = 11 sets contain a full 12-point cubic and owe their slight excess to it. The
lines with 4 or 5 points inflate G/n⁴ (0.09–1.6) through multiplicity, not through mediality.

## 4. Conclusion

* **T is equivalent to NoCubic₄ (the cubic case of NO_4)**, given GD + CJ1 + BUD (all SKETCH). It is a
  reformulation and cannot serve as an intermediate step. Status: **EQUIV_NO_C (cubic case)**.
* **Its geometry-only form T′ is the 1% W5 mediality conjecture**, sandwiched between Conjecture T and its
  dispersion-only weakening. It is open, and implied by Conjecture T.
* **Plausibility (HEURISTIC + NUMERICAL).** NoCubic₄ itself is plausible: it is implied by NO_4, the class is empty
  at p = 13, and near-blockers containing a cubic are far from (1..4) at p = 17..37. But no data support a *grid
  mechanism* for it. Every non-cubic planar triple system measured, including an exact planar STS, closes grids at
  the random rate 1/n, a factor ≍ n short of what GD needs. Pursuing "near-Steiner ⇒ grids" is pursuing Conjecture
  T under another name. Recommend recording it as a reformulation, not a route.
* **What could still be useful.** A direct proof of NoCubic₄ needs a contradiction compatible with vanishing
  closure, i.e. one using the blocking of the ~p²/3 external lines of X, which no grid statement sees. The
  constraint "R ∖ {P} lies two-per-line on the one-point secants through P, for every P" is a strong,
  pencil-local, prime-sensitive condition. It is the natural next object, e.g. via the trace statement
  cubic_gap §6 (4) / cusp_trace (1). Not found in TRIED_LOG / literature read as a stand-alone attack.

## 5. Limitations

* All asymptotic inputs (GD, CJ1, BUD) are SKETCH-level external results. The reviews rate them GAP_FIXABLE with no
  error found.
* The annealers (pure Python, ≤ 2·10⁶ moves) are weak. They do not even find the cubic beyond p ≈ 19. The
  "non-cubic near-STS" at p ≥ 23 have D/m growing with p, so A and C1 measure planar partial systems, not
  near-Steiner ones.
* SAT at p = 11 covered 8 of the Weierstrass classes (+1 SAT, 2 timeouts). p ≥ 17 was not run.
* "Dispersed" has no finite meaning, so small-p numerics can neither confirm nor refute T, T′ or NoCubic₄.

Reference: S. Asgarli, D. Ghioca, C. H. Yip, arXiv:2510.15332, Des. Codes Cryptogr. 94
(2026) 217.
