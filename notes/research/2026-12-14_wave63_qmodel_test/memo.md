# Wave 63, track qmodel_test: where the external chain fails at q = 3^r (calibration at q = 27, 81, 243)

Status: research memo, not reviewed. Direction: NO (calibration / barrier bookkeeping). ROUTE TO PROOF: no.

Labels: **PROVED** (argument given here or a short exact verification), **SKETCH**, **HEURISTIC**,
**NUMERICAL** (exact finite computation or Monte Carlo, scripts below), **FALSE** (refuted).

Literature to respect: Asgarli–Ghioca–Yip, arXiv:2510.15332 (DCC 94 (2026) 217). Their theorems say that a bounded
union of bounded-degree curves never blocks for large q, with a hypothesis on the characteristic. The char-3 sets
below are unions of two curves that do block, so they show that this hypothesis cannot be removed (consistent with
AGY; nothing here contradicts them).

Inputs:
- The external notes (research/alteration, fc1a5e3): grid_dispersion, cubic_gap, cubic_joint, conic_mixing,
  defect_support, defect_deletion, cusp_trace, cusp_modes, negative_concentration. Read-only. Not reviewed by their
  author's side.
- Repo items: W25-nondesarguesian §3, W33-type1n-primepowers (Thm A, the set S_A), W48-char3-q27, W54-propO-char3
  (Lemma T3 load counts, Theorem C3), W59b-S2-bridge-weakest (Prop T, Frobenius two-graph sets), W32-program-search
  (disjoint skew-line sets in char 3), W4-steiner, W5-medial, W11-green68, W44-sg-core-bounded-kelly.

Compute: under 1 CPU-min in total (python3 + numpy).

## 0. Summary

The test sets are the char-3 two-graph (1..4)-sets

    SA(q, t, ν) = {(x, x^t)} ∪ {(x, ν x^t)} ∪ {(0:1:0)},   ν a non-square.

- t = 3, for every q = 3^r. This is W33 Thm A with Q = 3. At q = 27 it is the external notes' own example (cusp_trace §6).
- t = 3^j, q = 3^{2j+1}. These are the Frobenius two-graph sets of W59b Prop T. They are the cap-4 completion of the
  grid_dispersion §5 family.

Each step of the external chain was evaluated on these sets.

**Main finding (NUMERICAL + PROVED).** Every step whose conclusion fails at 3^r fails because of the
**characteristic** (p = 3 divides the degree, so there is wild ramification and the cusp is a strange curve; or p is
small compared with C). It never fails because the field is non-prime. The steps that use the prime field explicitly
(the Lenstra count in cusp_trace §4, prime-field generation in conic_mixing, "a nontrivial subgroup contains an
F_p-line" in grid_dispersion §3) are not where q = 27 breaks.

**The load-bearing step is pencil independence for several curves.** It appears as the product monodromy in
cubic_joint and in the negative_concentration pencil estimate. At q = 3^r, two complete cuspidal cubics give, on every
pencil through an off-curve centre:
- joint split frequency **0**, where independence predicts 1/36;
- joint empty frequency **≈ 0**, where independence predicts 1/9.

At primes 307..503 the same formula gives means close to 1/36 and 1/9.

### Table: step → status at q = 27 (and 81, 243) → reason

| # | Step (external note) | Conclusion at q = 3^r | Which hypothesis fails at 27 | Discriminates p vs 3^r? |
|---|---|---|---|---|
| 1 | Incidence identity 8D = 24q+9−(2s−4q−5)² (defect_support (2)) | **holds** exactly (632 = 632 at 27) | none (char-free counting) | no |
| 2 | D ≥ 5q/3 − O(√q) (defect_support (1)) | **holds**: D = 3q−2 (79, 241, 727) | the proof's hypotheses fail: 3 \| q, s ≡ 0 mod 3, all three W1-A05 residue classes collapse to s ≡ 1, Z = ∅ | no (char-3 sets sit at the centre D ≈ 3q; W54 Thm C3: s ∈ [2q, 2q+5] for h ≥ 4) |
| 3 | Deleting one colour (defect_deletion) | vacuous (no edge sets) | 3 \| q (the red colour c = s−1−q is defined mod 3 and the pencil residues on/off S coincide) | no |
| 4 | Conic power saving \|S∩C\| = O(p^{1−δ}) (conic_mixing) | **holds**: max sampled 12 at 27 and 81 (Bézout ≤ 13); 11 at 243, t = 9 (Bézout ≤ 37) | the generation lemma as written ("order divisible by p ⇒ full translation group") is false at 27 (unipotent subgroups of order 3, 9), but by Dickson's list the conclusion plausibly survives for q = 3^r with r prime (SKETCH) | no |
| 5 | Cubic gap (1)–(3), §4 (cubic_gap) | **holds**: a = q (α = 1), h = 0; key count [r(4−y)] = 0 = prediction; Σ_L kr = (q−1)(q−3)/2 vs a\|R\|/2 = q²/2 (error ≈ 2q = O(p)) | p > 3 is used (simple tangency, tameness), yet the conclusions hold, because the S-load structure is exact | no |
| 6 | Cubic gap §6 trace concentration (4) | degenerate: Δ_P ∝ m³; with root counts, b_P = 2·13 − 28 = −2 vs ρ−p−2 = −2 (cusp in R) | char 3: the discriminant collapses (the 27-term vanishes) | no |
| 7 | **Multi-cubic bound** (cubic_joint Thm 2): M ≤ 2p/3 + O(p^{3/4}) for k = 2 | **FALSE**: M = 2q (54, 162, 486) vs 2q/3; LHS of (1) = 4q³ vs q^{5/2}, ratio 4√q → ∞ | **char 3**: the cusp y = x³ is strange (all tangents through (1:0:0)); projection has wild ramification of index 3 = p, so there is no simple tangent and no transposition; F_q-splitting is decided by χ(m) on one graph and χ(m/ν) on the other, which are complementary | **yes** |
| 8 | cubic_joint Thm 1 (a_X ≥ (1/2+ε)p ⇒ any degree-d curve has O(d²√p) points of S off X) | **FALSE**: the second cubic carries q−1 points off X (26, 80, 242) vs 9√q | same as 7 (setting-1 independence) | **yes** |
| 9 | Pencil estimate / dispersed removal (negative_concentration; grid_dispersion §4 "generic centre") | **FALSE** for the t = 3 family: every point lies on 2 cubics, so no dispersed T of size p − o(p) exists asymptotically; lines missing both cubics: frequency 0 vs μ = 1/9 | char 3: product monodromy fails, the same mechanism as 7. This is exactly AGY's characteristic hypothesis, and the W32 "disjoint skew sets" phenomenon | **yes** |
| 10 | Grid dispersion: dispersed ⇒ G = o(n⁴) (grid_dispersion Thm) | at 27: hypothesis fails (S is on two cubics, not dispersed). On the t = 3^j family (q = 3^{2j+1}, dispersed by Bézout): **FALSE**, each graph closes all grids (closure 1.0 at q = 27, 81, 243), grid density ≥ 1/8 − o(1) | char 3 small relative to C: additive F_3-subspaces carry ≤ 3 points per line. The written proof uses "prime field"; a large-characteristic version seems to suffice (SKETCH, §5) | **yes** (via char) |
| 11 | Cusp orbits: max n_t = O(√((h+1)p)) (cusp_trace (2)) | **FALSE**: one orbit carries all of R, n_ν = q−1 | char 3: E_t: w² = 4m³−27(t−m)² becomes w² = m³ (singular); H_t = t(z−1)⁶ is not squarefree, so Weil (6) is unavailable; (8) fails (25 > 24.39) | **yes** |
| 12 | Near-Steiner / mediality (W5) | R is near-Steiner (96.0%, 98.7%, 99.6% of R-pairs on exact R-triples) and **medial**: closure → 1 (0.944 at 27) | none: it is the cubic (AG(r,3) Hall) triple system, not the non-cubic case W5 measured at rate ≈ 1/m | no |

Profile of each set (q = 27 / 81 / 243): near-Steiner yes; medial yes.
- t = 3: dispersed no; cubic-rich yes (100%, two complete cuspidal cubics).
- t = 9 at q = 243: dispersed yes (asymptotically); cubic-rich no; grid-dense yes.

## 1. The sets (PROVED; NUMERICAL check)

Let q = 3^r and t = 3^j with gcd(j, r) = 1, and let ν be a non-square. Then gcd(t−1, q−1) = 2. Take a line
y = mx + b with m ≠ 0.
- It meets graph 1 in a coset of ker(x ↦ x^t − mx). That kernel has size 3 if m is a square and 1 otherwise.
- It meets graph 2 in a coset of ker(x^t − (m/ν)x), which has size 3 exactly when m is a non-square.

So every nonzero slope is "3-or-0" on one graph and "exactly 1" on the other, and the load is 1 or 4. Slope 0, the
verticals and the line at infinity give loads 1–2. For t = 3 the load counts are exactly
t₂ = q, t₃ = 2q−2, t₄ = (q−1)(q−3)/3 (W54 Lemma T3), so D = 3q−2 and s = 2q.

Computed with `qsets.py`. All four sets (q = 27, 81, 243 with t = 3, and q = 243 with t = 9) are (1..4)-sets with
profile t₂ = q, t₃ = 2q−2, t₄ = (q−1)(q−3)/3 (with t₁ the remaining lines, no empty line). At q = 27 this is {1: 470, 2: 27, 3: 52, 4: 208}, matching
the external histogram. Z = ∅ in all cases.

Caveat (PROVED): for q = 81 the set needs ν a non-square, and −1 is a square there, so ±x³ fails (W30 review). For
t = 3 every r works. For t = 3^j it is the odd q = 3^{2j+1} family.

## 2. The failing mechanism: anti-correlated splitting (PROVED in char 3; NUMERICAL at primes)

**Prop 1 (PROVED).** In characteristic 3, let X₁: y = x³ and X₂: y = νx³ with ν a non-square. On every non-vertical,
non-horizontal affine line, (|ℓ∩X₁|, |ℓ∩X₂|) is one of (1,0), (1,3), (0,1), (3,1). So no line splits both cubics, and
no affine line misses both.

Geometric reason:
- X₁ is strange. Its tangent at (x₀, x₀³) is y = x₀³, all tangents pass through (1:0:0), and the contact is
  (x−x₀)³.
- Projection from any centre therefore has only wild ramification of index 3, so the "simple smooth tangent ⇒
  transposition" step of cubic_gap §1, cubic_joint and negative_concentration has nothing to act on.
- Over F_q the splitting of x³ − mx − b is decided by χ(m) alone (Artin–Schreier-type additive cubic). The two
  quadratic resolvents are F_q(√m) and F_q(√(m/ν)), which are complementary.

Measured over 400 off-curve centres (`pencils.py`):

| q | P(split X₁) | P(split both) | pred. | P(empty both) | pred. |
|---|---|---|---|---|---|
| 27 | 0.143 | **0** | 0.0278 | 0.0017 (line at infinity only) | 0.111 |
| 81 | 0.159 | **0** | 0.0278 | 0.0003 | 0.111 |
| 243 | 0.163 | **0** | 0.0278 | 0.00002 | 0.111 |

Prime control (`prime_control.py`, the same two cusps, exact over all p² non-vertical lines, 6 values of ν per p):
- At p = 307, 401, 503 the split-both values lie in 0.019–0.034 (mean ≈ 0.028) and the empty-both values in
  0.100–0.126 (mean ≈ 0.11). This is consistent with independence up to O(p^{−1/2}).
- At small primes (29–61) a few ν give split-both = 0. These are finite-size effects: none occur at p = 101, 103.

## 3. cubic_gap and cubic_joint on S_A (PROVED counts)

Take X = X₁ (smooth locus, a = q), and let R = S \ X (graph 2 minus the origin, plus the cusp; |R| = q).
- The lines with three points of X are the q(q−1)/6 lines with square slope (117, 1080, 9801; prediction q²/6).
- Each such line has k = 3 and r = 1, except the (q−1)/2 lines through the origin, where r = 0.
- Hence Σ_L kr = (q−1)(q−3)/2, against a|R|/2 = q²/2. The difference is 2q − 3/2 = O(p), well inside the
  O(p^{7/4}) of cubic_gap (3).
- [r(4−y)] = 0 = 2 − 5α + 3α² at α = 1.

So cubic_gap's dichotomy and key count **hold** at 3^r, in the top branch (h = 0).

cubic_joint Thm 2 with k = 2: a₁ = a₂ = q, M = 2q > 2q/3. Its inequality (1) has
LHS = q·(2q)² = 4q³ against O(p^{5/2}). So it **fails** along q = 3^r, by a factor 4√q. Theorem 1 fails as well:
X₂ is a cubic with q−1 points of S off X₁.

The Corollary "for the central window" is reached through its second alternative (X₁ complete). It then fails at the
invoked step, which is Theorem 1.

## 4. Conic mixing and defect support (holds; hypotheses fail harmlessly)

- **Conic.** Bézout gives |S ∩ conic| ≤ 2·2t + 1. The sampled maximum is 12 (q = 27, 81) and 11 (q = 243, t = 9)
  (`misc.py`, 3000/600/150 random 5-subsets). So the conic step holds at 3^r.
  - The written generation argument does use primality: a subgroup of PSL(2,27) of order divisible by 3 can be an
    order-3 or order-9 unipotent group.
  - Such subgroups fix a point, so they fall under the first coset bound anyway.
  - The only other subgroups of order divisible by 3 not fixing a point are bounded (A₄ ≅ PSL(2,3)) or the whole
    group (Dickson).
  - So for q = 3^r with r prime the step is plausibly fine (SKETCH). For square q, subfield subgroups give conics
    with √q + 1 points, which is still O(p^{1−δ}).
  - Not a discriminating step.
- **Defect support / deletion.** At 3 | q the three residue classes 1, 1−q, 1+q mod 3 coincide. S_A has s ≡ 0, so it
  lies in none of them. All points lie on defect lines (Z = ∅). D = 3q − 2 ≥ 5q/3, so the conclusion holds.
  W54 Theorem C3 (solid modulo Szőnyi–Weiner Thm 4.3) gives s ∈ [2q, 2q+5] for every (1..4)-set at q = 3^h, h ≥ 4.
  So D ≥ 3q − 2 − O(1) for **all** char-3 examples there: they sit at the centre, which the external chain itself
  leaves open. Not discriminating.

## 5. Grid dispersion (the t = 3^j family; NUMERICAL + SKETCH)

Grid counts (`grids.py`):
- The exact count on graph 1 at q = 27 (exact 3-point lines) is **320112**, reproducing the external §6 table.
  Density 0.602 and closure rate 1.0.
- For S_A at 27 with all collinear triples: 5,878,080 ordered grids (density 0.69 of n⁴, n = 54). Closure 0.083
  overall, because mixed grids close at a near-random rate (0.033 at 81, 0.017 at 243).
- R at 27: 213,408 grids, closure 0.944.
- At q = 81 and 243 (t = 3, 9) graph-internal closure is exactly 1.0 (20,000 samples each).

So for the dispersed family t = 3^j the graph-internal grids alone give at least 2(q⁴ − O(q³)) = (1/8 − o(1))n⁴
ordered grids. This is a **dispersed (1..4)-set with positive grid density**. It refutes the extension of the
grid_dispersion theorem, and of its §4 "generic centre" corollary, to F_{3^r}. The family itself is in the repo
(W59b Prop T; W25 §3); the grid statement is the external §5 one, lifted from the cap-3 graph to the blocking set.

**Where primality enters (SKETCH).** grid_dispersion §3 ends with a vector-part set T ⊂ F_q³ of bounded doubling, at
most C points on any affine line.
- Green–Ruzsa puts T inside a coset progression P + H of size O_K(n).
- If H ≠ 0, then H ⊇ F_p v for some v. The cosets of F_p v cover P + H, so some coset contains ≥ p|T|/|P+H| ≫_K p
  points of T on one affine line.
- This contradicts the cap as soon as p > C·K'(K). So the step needs **char p > p₀(C, δ)**, not a prime field.
- It fails at 3^r because 3 is small. The F_3-subspace ker(x^t − mx) has exactly 3 points per line.
- Prime-specific wording should therefore be read as a large-characteristic requirement. That is still enough to
  fail at 3^r.

## 6. cusp_trace / cusp_modes (fails at 3^r: char 3)

At q = 27 the residual R is one complete multiplicative orbit {(x, νx³)}: n_ν = q − 1 = 26 against √q ≈ 5.2. So (2)
fails (and also at 81, 243: 80, 242).

In F_27:
- Δ_t(m) = 4m³ − 27(t−m)² = m³ for all m, and the constant 27 is 0 (`misc.py`), so E_t is the cuspidal curve
  w² = m³.
- H_t(z) = t(1+z+z²)³ = t(z−1)⁶.
- With t = ν = −1 all 25 ratios z ≠ 0, 1 have negative character, against (8)'s bound 24.39. This reproduces
  cusp_trace §6.

cusp_modes' matrices are built on the same orbit decomposition and trace lists, so its Theorem 1 inherits the
degeneration. It was not run separately.

## 7. What this calibrates

1. **Characteristic, not primality, at every failing step.**
   - The chain fails at 3^r exactly where it uses p > 3: tameness, simple tangency, separability, and the
     non-vanishing of 3 and 27 in the cubic discriminant.
   - In the grid step it uses char p ≫_C 1.
   - None of the failing steps needs "no proper subfield".
   - If completed for C = 4, the chain would therefore prove a statement for all q of large characteristic (q = p²
     included). That is not contradicted by any known construction: the known bounded families have char ≤ C−1. A
     reader should still be aware of it.
2. **General C.**
   - S_A(Q = p) at q = p^r has cap p + 1 (W33 Thm A). So a cap-C version of any of these steps must fail in every
     characteristic p ≤ C − 1.
   - The C = 4 hypothesis "p > 3" is the C = 4 instance of "char > C − 1". A cap-C analogue of cubic_joint would need
     tame pencils for degree-p strange curves, which is excluded exactly when p ≤ C − 1.
   - So the generalisation to c → ∞ must carry char > C − 1 (or more), and the multi-curve independence step is
     where that hypothesis is spent.
3. **The q = 27 set is near-Steiner, medial and cubic. It is not dispersed.**
   - It realises the cubic branch, which at primes cubic_joint Thm 2 claims to kill. Primes allow at most 2p/3 on
     two cubics. Char 3 puts 2p there.
   - The dispersed char-3 family (t = 3^j) realises the dispersed + grid-dense branch, which grid_dispersion claims
     to kill at primes.
   - So both branches of the chain have a char-3 model, each failing at exactly one step: rows 7–9 and row 10.
4. **The steps that do not discriminate** (rows 1–6, 12) cannot carry the weight of a NO proof. Any argument built
   only from them is refuted at 3^r, because their conclusions hold for the S_A sets.

Novelty:
- The S_A / Frobenius two-graph sets, their profiles and the char-3 failure of (8) are in the repo or in the external
  notes.
- Not found in TRIED_LOG / literature read:
  - the step-by-step calibration table;
  - Prop 1 phrased as the exact failure of joint-splitting independence (joint split frequency 0, against 1/36);
  - the observation that the grid step needs only large characteristic.
- W32-program-search already observed the disjoint-skew-set phenomenon (the empty-both half of Prop 1).

## 8. Reproduction

From `scripts/` (all `python3 -B`, no third-party packages beyond numpy):
- `qsets.py`: sets, profiles, identity, Z. Output in `out/profiles.json`. About 3 s.
- `pencils.py`: joint pencil statistics, cubic_gap and cubic_joint quantities, cusp orbits. Output in
  `out/pencils.json`. About 6 s. Its small-prime rows (29–61) are non-blocking controls only.
- `prime_control.py`: exact two-cusp statistics at p = 101..503. Output in `out/prime_control.json`.
- `grids.py`: exact grid counts at 27 and closure sampling at 81, 243. Output in `out/grids.json`. About 45 s.
- `misc.py`: conic sampling, near-Steiner fractions, cusp_trace (8) in F_27. Output in `out/misc.json`.
- `gf.py`: GF(p^r) tables and PG(2,q) helpers.

Untried variants:
- A punctured or "class B" q = 27 cap-4 set (W38), to see whether any char-3 example is neither two complete cubics
  nor a Frobenius two-graph.
- Exact grid counts at q = 81.
- A written large-characteristic version of grid_dispersion §3.
- The cap-C analogue of Prop 1 for y = x^p strange curves at q = p^r.
