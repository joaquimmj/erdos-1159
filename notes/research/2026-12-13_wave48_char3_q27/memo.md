# Wave 48: does characteristic 3 force V\* = 0? The additive ansatz at q = 27 and 81, the elation orbit model, and the failed proof

Status: research memo, reviewed (review.md); NO-GO as a route: the additive (graph-F_3-affine) ansatz gives 0 B0
sets at q = 27 and q = 81 (independently reconfirmed), the wider elation-invariant model is undecided at q = 27,
and V\*(27) stays open. Review edits R1–R7 applied.

Verdict: NO-GO as a route. The additive (F_3-linear) mechanism behind the type-L q = 9 witnesses provably dies at
q = 27 and q = 81. The wider elation-invariant model at q = 27, which covers all q = 9 B0 classes, was not decided
within budget.

Lens. Test the open statement "q = 3^h implies V\*(q) = 0" (some (1..4)-set has a point whose pencil is uniform,
i.e. U2 ≡ U3 is realisable; U2 ≡ U3 by W45 Lemma P). Method:
1. Search U2 sets at q = 27 with an F_3-linear additive ansatz: graph-type sets {y = f(x)} ∪ {y = g(x)} ∪ I, with
   f and g in the span of {1, x, x^3, x^9}.
2. Search the elation-invariant orbit model (S invariant under an order-3 unipotent element fixing R).
3. Positive controls at q = 9.
4. Try to prove "char 3 ⇒ V\* = 0" with an additive construction, and name the step that fails at primes.

Sources read: W45-vstar-arithmetic, W45-b0-ble2-q9-q11 (memo + review), W34-c1 (memo), W46-yes-outside-char3
(Props A–D), and the BARRIERS_INDEX / TRIED_LOG rows for V\*, B0, the additive two-graph and Fact E.

Labels: **solid** = proved here, or an exhaustive computation with an independent re-check. **data** = solver
output without a certificate. **heuristic**. **refuted**.
Novelty is stated only as "not found in the repo / literature read".

Compute: about 31 CPU-min, 1 core, nice 19. Everything ran in Python, using numpy and pysat (CaDiCaL 1.9.5 and
Glucose 4 bindings). No DRAT/LRAT proof was produced, because no UNSAT verdict was reached on a SAT instance.
The UNSAT-type statements below come from exhaustive enumeration, not from SAT solving.

## 0. Summary

- **Lemma A (solid; reduction).** Let f = F + a and g = G + b with F, G F_3-linear (this is exactly
  f, g ∈ F_q-span{1, x, x³, …, x^{3^{h−1}}}). Then S = graph f ∪ graph g ∪ I is a B0(k) set at R = (0:1:0) if and
  only if all of the following hold:
  - F and G are *scattered*: dim ker(F − m) ≤ 1 for all m. So M_F := {F(x)/x : x ≠ 0} is a maximum scattered
    F_3-linear set of rank h in PG(1, 3^h), with |M_F| = (q−1)/2.
  - G − F is singular. After normalising, F(1) = G(1) = 0.
  - For m ∈ M_F ∩ M_G: Im(F − m) = Im(G − m) =: W_m, b − a ∉ W_m, and m ∈ I.
  - For m ∈ M_F △ M_G: m ∉ I.
  - |I| = k.
  In particular |M_F ∩ M_G| ≤ k ≤ 4. U2 is the case k = 2.
- **Exhaustive additive search (solid):**

  | q | scattered F with F(1)=0 | min \|M_F ∩ M_G\| (Im F = Im G) | B0(k) solutions, k = 1, 2, 3, 4 |
  |---|---|---|---|
  | 9 | 8 | 1 | 48, 96, 48, 0 |
  | 27 | 390 | **5** | **0, 0, 0, 0** |
  | 81 | 70560 | **8** | **0, 0, 0, 0** |

  So the F_3-linear additive ansatz gives **no U2 set (and no B0 set at all) at q = 27 or q = 81**. This covers the
  literal lens family (F_3 coefficients) and the full F_q-span. The review reproduced the zero results at q = 27
  and q = 81 independently, by direct line loads and without Lemma A (at q = 81 over all ordered pairs with
  Im F = Im G, no orbit reduction). "Graph-additive" is chart-independent among charts with the same R:
  collineations fixing R are semilinear-affine and preserve F_3-affine graphs, so this covers all charts at R.
- **Positive controls at q = 9 (solid):**
  - The 192 additive solutions re-check with an independent projective load checker.
  - They fall exactly into W45 G-orbits 4, 5, 6 (the type-L classes, k = 1, 2, 3). Via τ_c the k = 2 ones reach
    orbits {1, 2, 5}.
  - The W34-c1 family f = x³, g = c x³ + d x + e is recovered: **24 triples** (all with c = −1), 48 (triple, I) pairs.
  - The elation orbit model (translation-invariant) at q = 9 finds 6/12/6/18 solutions for k = 1/2/3/4. These hit
    all 5 Stab(R)-classes, i.e. all 7 W45 B0 orbits (orbits 1, 2 via τ_c).
  - A brute-force enumerator reproduces the counts 6/12/6/18.
  - The Frobenius-invariant model at q = 9 (U2): 12 solutions, all in the class {1, 2, 5}.
- **Prop W (solid modulo the Weil bound; a routine Hasse-bound computation, standard in method).** Suppose M_F and M_G are both of pseudoregulus type
  (PGL(2,q)-images of the nonzero squares □). This holds for **every** scattered F at q = 9 and q = 27, checked by
  computation. Then for every h, |M_F ∩ M_G| ≥ (q − 2√q − 10)/4. So for q ≥ 81 pseudoregulus pairs never satisfy
  Lemma A.
  - Check at q = 81: the nondegenerate spectrum of |□ ∩ φ(□)| has minimum 14 ≥ 13.25.
  - The q = 81 pairs with intersection 8 have both members non-pseudoregulus (review: 3360 of the 70560 scattered
    maps are pseudoregulus; pseudo–pseudo and mixed pairs have min 14, non–non pairs min 8). Their family was not
    identified.
- **Elation orbit model at q = 27, U2 (data, undecided).**
  - Lemma E (solid): 0 ∈ I, and the 2-sets Y_r are pairwise disjoint. With m₁ cubes, the instance is 23.7k
    variables and 52.8k clauses.
  - Cube m₁ = 1 was still unknown after 9.7 CPU-min of CaDiCaL.
  - One sub-cube (also fixing the second coset, Y₃ = {2, 3}) was unknown after 1M conflicts (71 s).
  - The review's independent CP-SAT run on the full τ-model (no cubes) was UNKNOWN after 600 s.
  - The other 4 cubes were not run.
  - The Frobenius-invariant model at q = 27 was unknown at 90 s.
- **The proof attempt fails inside characteristic 3** (§5), for the additive graph ansatz. The failing step is "two scattered F_3-linear sets of
  rank h through a common point can be almost complementary". This is false for h = 3, 4 (exhaustive) and for
  pseudoregulus pairs at every h ≥ 4 (Weil). It has nothing to do with primality.
- **The prime-specific step** is earlier and folklore (Fact E / W46 Prop B): at q = p every additive map is x ↦ ax,
  and every nontrivial unipotent orbit is p ≥ 5 > 4 collinear points. So the mechanism "load 4 = |kernel orbit| + 1"
  needs p ≤ 3.
- **Consequence for the open statement (weakened in review R1):** the additive (graph-F_3-affine) mechanism for
  "char 3 ⇒ V\* = 0" is dead at q = 27, 81 (and for pseudoregulus pairs at all q ≥ 81). The wider elation-invariant
  mechanism, which covers all q = 9 B0 classes (including the non-additive types X3/O), is undecided at q = 27, so
  one known mechanism is still alive. The type-L q = 9 witnesses are a small-h effect of the additive construction
  (h = 2: Baer sublines, where a near-complementary pair exists); for the q = 9 class as a whole this reading is
  **heuristic**. V\*(27) stays open.

ROUTE TO PROOF: no.

## 1. Lemma A (additive reduction), with proof

Coordinates: R = (0:1:0), ℓ∞ = {z = 0}. The columns x = c and ℓ∞ are the lines through R. B0(k) means:
- R ∉ S;
- every column holds exactly 2 affine points;
- |S ∩ ℓ∞| = k;
- every line has load in [1, 4].
U2 = B0(2).

Let f = F + a and g = G + b with F, G F_3-linear on F_q = F_3^h, and let I ⊆ ℓ∞ \ {R}.

1. **Columns.** Column x has 2 points iff f(x) ≠ g(x) for all x, i.e. a − b ∉ Im(F − G). Hence G − F is singular.
   Pick x₀ ≠ 0 with F(x₀) = G(x₀) =: μ x₀. The collineation (x, y) ↦ (x/x₀, y − μ x) fixes R and ℓ∞, maps graphs of
   F_3-linear maps to graphs of F_3-linear maps, and gives F(1) = G(1) = 0. A y-translation then gives a = 0. Put
   c = b.
2. **Line y = mx + t.** It meets graph f in |ker(F − m)| = 3^d points if t − a ∈ Im(F − m), and in 0 points
   otherwise. So load ≤ 4 forces d ≤ 1 (F scattered, and likewise G). Write M_F = {m : d_F(m) = 1}.
   - Counting x ≠ 0 by the ratio F(x)/x, each m ∈ M_F is hit by exactly the 2 vectors ±x of the kernel.
     So |M_F| = (q − 1)/2.
   - For d = 1 the image Im(F − m) is an F_3-hyperplane of F_q (Q := q/3 values), and its cosets carry 3 points each.
3. **Cases per slope m** (i_m = [m ∈ I]):
   - m ∉ M_F ∪ M_G: every line has load 2 + i_m ∈ {2, 3}. No condition.
   - m ∈ M_F \ M_G: lines in a + Im(F − m) have load 3 + 1 + i_m. So i_m = 0. The other lines have load 1.
   - m ∈ M_F ∩ M_G: if the affine hyperplanes a + Im(F − m) and b + Im(G − m) met, the load would be 6. So they are
     parallel and disjoint: Im(F − m) = Im(G − m) = W_m and b − a ∉ W_m. The third coset then has load i_m, so
     i_m = 1, and the occupied cosets have load 3 + 1 = 4.
4. **ℓ∞** has load k = |I| ∈ [1, 4].

Conversely, these conditions give a B0(k) set. ∎

Remarks.
- 0 ∈ M_F ∩ M_G after normalising. So Im F = Im G = W₀ (a hyperplane), c ∉ W₀, and 0 ∈ I. This implies c ∉ Im(G − F),
  since Im(G − F) ⊆ W₀.
- M_F is the point set of the F_3-linear set L_U, U = {(x, F(x))}, in PG(1, q). "Scattered" is the standard notion.
  L_U never contains the vertical direction.
- **Additive ⊂ elation-invariant:** after the normalisation F(1) = G(1) = 0, S is invariant under τ: (x, y) ↦ (x+1, y).

`scripts/additive.py` (q = 9, 27) enumerates all normalised pairs and every I. `scripts/additive_h.py` (q = 27, 81)
uses orbit representatives of F under y-scaling and Frobenius, and restricts G to Im G = Im F (necessary by the
remark). For q = 27, `scripts/additive_diag27.py` gives the reasons for failure: among all 390² pairs the minimum is
|M_F ∩ M_G| = 4, but all 11232 such pairs have Im F ≠ Im G. Given Im F = Im G the minimum is 5.

## 2. Results of the additive search (solid)

- **q = 9.** 8 scattered F with F(1) = 0. Pair histogram of |M_F ∩ M_G|: {1: 8, 2: 48, 4: 8}. Solutions: 48 / 96 / 48 / 0
  for k = 1..4 (`out/additive_q9.jsonl`). Checks:
  - All 192 re-check with `plane_check.py` (independent incidence matrix, projective normalisation).
  - `orbits_q9.py`, using the W45 group of order 93312 and W45's orbit representatives (`out/w45_q9_B0_orbits.json`,
    copied), gives: k = 1 → orbit 4; k = 2 → orbit 5 (Stab(R)-class {1, 2, 5}); k = 3 → orbit 6. These are exactly
    the type-L classes of W45. The k = 4 classes (orbits 0, 3, type X3) are not graph-additive: their f, g are not
    both F_3-affine, which agrees with W45's "addpair = False".
  - `control_q9.py` recovers the W34-c1 family f = x³, g = c x³ + d x + e: 24 triples, all with c = −1, each with
    2 choices of I.
- **q = 27.** 390 of 729 maps with F(1) = 0 are scattered.
  - All 390 direction sets are PGL(2,27)-images of □ (`pgl_squares.py`). This is consistent with the recalled
    classification of maximum scattered linear sets of rank 3 in PG(1, q³) as pseudoregulus type
    (Lavrauw–Van de Voorde). That classification is not used.
  - Same-image pair histogram: {5: 2184, 6: 4992, 7: 3744, 13: 780}.
  - **No B0(k) set for any k ≤ 4.**
- **q = 81.** 70560 scattered maps with F(1) = 0, 222 orbit representatives.
  - Same-image pair histogram: min 8 (40 pairs), bulk 15–23, 40 for equal direction sets.
  - **No B0(k) set for any k ≤ 4.**
  - The search took 8 s.

So for the additive ansatz, |M_F ∩ M_G| ≥ 1, 5, 8 at q = 9, 27, 81, while ≤ 4 is required. The growth matches the
heuristic |M_F ∩ M_G| ≈ q/4 (a random half-set against a random half-set).

## 3. Prop W (Weil; all h, pseudoregulus pairs)

**Prop W.** Let q = 3^h. Let M = ψ(□) and M' = ψ'(□) for ψ, ψ' ∈ PGL(2, q), viewed in PG(1, q), where □ is the
set of nonzero squares. Suppose 1 ≤ |M ∩ M'| < (q−1)/2. Then |M ∩ M'| ≥ (q − 2√q − 10)/4.

*Proof.*
- Put φ = ψ^{−1}ψ', so |M ∩ M'| = |□ ∩ φ(□)|.
- If φ fixes {0, ∞} setwise (φ(s) = λs or λ/s), then φ(□) is □ or ν□, and the intersection has size (q−1)/2 or 0.
  Both are excluded.
- Otherwise write t = φ^{−1}(s) = (as + b)/(cs + d), and let η be the quadratic character. (Prop W is a direct
  Hasse/Weil count of points on the curve y² = s(as+b)(cs+d).) Let
  Ω = F_q \ {0, φ(0), φ(∞)}, so |Ω| ≥ q − 3. Then

  |□ ∩ φ(□)| ≥ ¼ Σ_{s∈Ω} (1 + η(s))(1 + η(t)) = ¼ [ |Ω| + Σ_Ω η(s) + Σ_Ω η(t) + Σ_Ω η(s(as+b)(cs+d)) ].

  - The first two character sums are ≥ −2 each: they are complete sums with at most 2 terms removed.
  - Consider g(s) = s(as+b)(cs+d). Since φ moves {0, ∞}, either g is a squarefree cubic, or a or c is 0 and g is a
    squarefree quadratic. In both cases g is not a constant times a square, and Weil's bound gives
    |Σ_{F_q} η(g)| ≤ 2√q.
  - Missing cases (added in review R3): b = 0 (φ(0) = 0) or d = 0 (φ(∞) = 0). Then g = s²·(linear), the η-sum is a
    linear character sum of absolute value ≤ 1, and the bound below holds a fortiori.
  - Removing ≤ 3 terms costs ≤ 3.
  - Hence |□ ∩ φ(□)| ≥ (q − 3 − 4 − 3 − 2√q)/4. ∎

**Corollary.** For h ≥ 4, no additive B0(k) set (k ≤ 4) has both F and G of pseudoregulus type.
- Lemma A needs 1 ≤ |M_F ∩ M_G| ≤ 4. But (q − 2√q − 10)/4 ≥ 13.25 for q ≥ 81.
- Numerical check at q = 81 (`weil_check81.py`): the nondegenerate spectrum of |□ ∩ φ(□)| is {14, …, 24}, with
  min 14 ≥ 13.25. The script's counts carry multiplicity (its a ∈ {0, 1} parametrisation counts the a = 0
  matrices (q−1)-fold); support and minimum are unaffected. Review PGL(2,81)-element counts (531360 elements):
  {0: 80, 14: 1600, 16: 72000, 17: 51200, 18: 44800, 19: 57600, 20: 166400, 22: 92800, 23: 25600, 24: 19200,
  40: 80}.
- At q = 27 the bound gives only ≥ 2; the computation gives min 4 (all pairs).

Not covered for h ≥ 5: pairs that involve non-pseudoregulus maximum scattered sets (LP type and others). For h = 4
they are covered by the exhaustive search: the minimum 8 comes from pairs with both members non-pseudoregulus
(family not identified). **Heuristic:** for any scattered
pair, |M_F ∩ M_G| = #{(x, y) : F(x)y = xG(y), xy ≠ 0}/4 = ¼ Σ_{a≠0}(3^{dim ker(aF − G\*∘a)} − 1), where G\* is
the trace-adjoint. A random F_3-linear map is singular with probability ≈ 0.44, so this is ≈ 0.22q. A proof for
general scattered pairs was not found.

## 4. Elation orbit model (U2 at q = 27): data

**Reduction (solid).** Suppose a U2 set is invariant under an order-3 unipotent element u fixing R.
- If u is regular unipotent, then R is its unique fixed point and u permutes the slopes in 3-cycles (m ↦ m + 1 in
  the chart u = (x+1, y+x)). So |I| ∈ {0, 3}, which is impossible for U2.
- So u is an elation whose axis passes through R. All lines through R have load 2 and Stab(R) is transitive on them,
  so we may take the axis to be ℓ∞.
- The centre is not R: then columns would be invariant, and an invariant 2-set inside a column is impossible.
- After a shear and an x-scaling, u = τ: (x, y) ↦ (x+1, y).

**Lemma E (solid).** If S is a τ-invariant B0(k) set, then:
- 0 ∈ I;
- every horizontal line holds ≤ 1 τ-orbit;
- so the 2-sets Y_r (the y-values on the coset r + F_3) are pairwise disjoint, and Q = q/3 values of y are unused.

*Proof.* A horizontal line is τ-invariant and has load 3n + i₀ with n ∈ {0, 1}. Only 2Q orbits are spread over q = 3Q
horizontal lines, so some horizontal line has n = 0, which forces i₀ = 1. ∎

Further exact bookkeeping (solid, same proof as W34-c1 Lemma 2):
- For m ≠ 0 the load is constant on the 3 lines of a class of F_q/mF_3.
- Σ_{m≠0} Σ_C (4 − n_C)(n_C − 1) = 4Q, so exactly 2Q (slope, class) pairs have load 2 or 3.
- A slope with no defect class has Q/3 classes of load 4 and 2Q/3 classes of load 1.
- The second moment is exactly balanced (Parseval over the dual spread of F_3^{2h−1}), so it gives no obstruction.

Runs (`orbit_sat.py`, `orbit_sat2.py`; pysat):

| q | model | k | result |
|---|---|---|---|
| 9 | τ-invariant | 1, 2, 3, 4 | 6, 12, 6, 18 solutions (complete). Brute force (`brute_q9_transl.py`) gives the same. All 5 Stab(R)-classes are hit. |
| 9 | regular unipotent | 3 | UNSAT (enumeration complete) |
| 9 | Frobenius-invariant | 2 | 12 solutions, class {1, 2, 5} |
| 27 | τ-invariant + Lemma E, cube m₁ = 1 (cube 0 of 5) | 2 | UNKNOWN after 9.7 CPU-min (CaDiCaL 1.9.5) |
| 27 | same, sub-cube Y₃ = {2, 3} (corrected in review R2; `--sub 1` takes the first pair of `combinations(range(2, q), 2)`, and the JSON `"sub": [30, 31]` are variable ids) | 2 | UNKNOWN after 1M conflicts (71 s). Three Glucose sub-cubes unknown at 30k conflicts. |
| 27 | τ-invariant, full model, CP-SAT (review, independent) | 2 | UNKNOWN after 600 s |
| 27 | Frobenius-invariant | 2 | UNKNOWN at 90 s |

So **whether a τ-invariant U2 set exists at q = 27 is open.** Its graph-additive part is empty (§2), so a witness
would have to be elation-invariant but not graph-additive, like W45's type-X3 / type-O classes at q = 9.
- Size: 9 cosets × C(27, 2) choices. The q = 9 analogue closes instantly.
- Cost: cube-and-conquer over m₁ (5 cubes) × Y₃ (300 sub-cubes) at ≥ 70 s each is ≥ 30 CPU-hours (heuristic
  extrapolation).
- Note: the pysat interrupt timer did not fire (the solver holds the GIL), so the first run overran its intended
  400 s. Use conflict budgets (now the default in `orbit_sat2.py`).

## 5. The attempted proof of "char 3 ⇒ V\* = 0" and where it breaks

The intended argument, for q = 3^h:
1. Construct S additively (Lemma A): choose F, G F_3-linear and scattered, sharing the kernel ⟨1⟩, with
   Im F = Im G, near-complementary direction sets (|M_F ∩ M_G| ≤ 2), coherent images on the common slopes, and
   c ∉ ∪ W_m. Put I = {0, m₁}.
2. Verify the loads by Lemma A.

Step 1 is exactly "find two maximum scattered F_3-linear sets of rank h in PG(1, 3^h), sharing a point and with a
common vector, that are complementary up to ≤ 2 points".
- h = 2 (q = 9): possible. Rank-2 scattered sets are Baer sublines (4 points); two of them can share one point and
  cover 7 of the 9 affine slopes.
- h = 3: impossible (exhaustive; min intersection 5 under the necessary Im F = Im G).
- h = 4: impossible (exhaustive; min 8).
- h ≥ 4, pseudoregulus pairs: impossible (Prop W).

**So the additive proof breaks at Step 1 inside characteristic 3, for a reason that is a Weil-type
equidistribution of scattered linear sets, not primality.** The type-L q = 9 witnesses come from the fact that at
h = 2 a half-line scattered set is a 4-point Baer subline (heuristic beyond type L). (Heuristic: for h ≥ 5 the
non-pseudoregulus pairs are not covered.) Literature counterpart of the h = 3 statement: arXiv:2607.17493 (as
listed by search, not read in full) states that two maximum scattered linear sets of rank 3 in PG(1, q³) cannot
meet in exactly 2 or 3 points; for base field F_3 this is consistent with the observed minimum 4 (5 under
Im F = Im G). This does not kill the elation-invariant (non-additive) mechanism, which is undecided at q = 27.

**Which step fails for q = p prime (solid, folklore).** It fails before Step 1:
- F_p-linear maps are x ↦ ax, so "scattered with a kernel" is empty, and graph f is a line (load p).
- Abstractly, the mechanism needs a nontrivial unipotent orbit (here a kernel coset) of size p to sit on a line of
  load ≤ C. So p ≤ C − 1 (= 3 for C = 4, the "+1" being the slope point (0) ∈ I).
- This is Fact E (W45; W9, W14, W31) and W46 Prop B (C ≥ p + 1 for full additive curves).

**What a NO proof must supply at primes.** Even in char 3 the additive mechanism stops at h = 2 for
graph-additive sets (the elation mechanism is undecided at q = 27), so "char 3" is not known to be the dividing
line for V\*.
- The prime-using content cannot be "no unipotent symmetry" (Fact E is already free at primes, and V\* > 0 does not
  follow from it: q = 5 B0 sets are symmetry-free, W45).
- It must be a statement about sets *without* symmetry at the window centre: the same missing step
  "bounded loads ⇒ intermediate-scale structure" as in W30–W45.
- Nothing here supplies it.

## 6. Labels

- **Solid:** Lemma A; Lemma E and the regular-unipotent / centre-R exclusions; the exhaustive additive results at
  q = 9, 27, 81 (with the independent re-check at q = 9 and the W45 orbit match); the q = 9 orbit-model counts
  (SAT enumeration = brute force); "all 390 scattered M_F at q = 27 are PGL-images of □"; Prop W (modulo the
  classical Weil bound, with the b = 0 and d = 0 cases added) and its q = 81 numerical check. The q = 27 and
  q = 81 zero results were reconfirmed independently in the review.
- **Data:** the q = 27 τ-invariant U2 and the Frobenius-invariant U2 are UNKNOWN (budget).
- **Heuristic:** |M_F ∩ M_G| ≈ q/4 for arbitrary scattered pairs (h ≥ 5); the cost extrapolation; "V\*(27) > 0 is
  likely"; "the q = 9 witnesses are a small-h (Baer subline) effect" beyond type L.
- **Refuted:** "the q = 9 char-3 additive family extends to q = 3^h". It already fails at h = 3 and 4 for the whole
  F_3-linear span, not just for {x³, c x³ + dx + e} as in W34-c1. The intended proof of "char 3 ⇒ V\* = 0"
  (additive construction) is refuted at h = 3, 4.
- **Open:** V\*(27); a τ-invariant non-additive U2 at q = 27; additive pairs with non-pseudoregulus sets at h ≥ 5.

Novelty. The reduction of additive B0 sets to near-complementary scattered linear sets (Lemma A) and the
q = 27/81 exhaustive results were not found in the repo / literature read. Prop W is standard in method (a
classical Hasse-bound computation; compare the algebraic-curve method for intersections of linear sets,
arXiv:2004.09441, and the rank-3 intersection result arXiv:2607.17493: no intersection of size 2 or 3). The Weil
bound, Fact E and the theory of scattered linear sets are classical. Not a repeat: this executes the
W45-vstar-arithmetic untried variant; it extends W34-c1 (whose q = 27 family {x³} ∪ {c x³ + dx + e} was already
empty); related BARRIERS rows: W33-type1n (no type (1,4) set for q = 3^r, r ≥ 3) and W38-fixedchar-falsifier
(two-graph sets at q = 27 have nonsingular G − F, hence a 1-point column, consistent with Lemma A).

## 7. Files

- `scripts/gf3.py`: F_{3^h} tables.
- `scripts/plane_check.py`: independent projective checker.
- `scripts/additive.py`: q = 9, 27 full enumeration; `DUMP=` writes the solutions.
- `scripts/additive_h.py`: q = 27, 81, orbit representatives.
- `scripts/additive_diag27.py`: failure reasons at q = 27.
- `scripts/control_q9.py`: re-check and the W34 family.
- `scripts/orbits_q9.py`: W45 orbit and τ_c matching.
- `scripts/orbit_sat.py`: τ / regular-unipotent / Frobenius orbit models, enumeration.
- `scripts/orbit_sat2.py`: U2 τ-model with Lemma E, m₁ cubes and sub-cubes, conflict budgets.
- `scripts/brute_q9_transl.py`: brute-force cross-check of the orbit model.
- `scripts/recheck.py`: re-check of SOL lines.
- `scripts/pgl_squares.py`: M_F versus □ and the intersection spectrum at q = 9, 27.
- `scripts/weil_check81.py`: spectrum at q = 81.
- `out/`: all outputs. `w45_q9_B0_orbits.json` is copied from W45.
- No proof files: no SAT instance was decided UNSAT.
- Regenerate:

  ```
  python3 additive.py 3
  python3 additive_h.py 4
  python3 orbit_sat.py 2 transl k 100000
  python3 orbit_sat2.py 3 1000000 --only 0 --sub 1
  ```

## TRIED_LOG entry draft

### W48-char3-q27 — Does char 3 force V\* = 0? F_3-linear additive ansatz at q = 27, 81 (dead); elation/Frobenius orbit models (undecided); failed additive proof
- **Wave / dir:** wave 48, `2026-12-13_wave48_char3_q27/`
- **Direction:** test of the open statement "q = 3^h ⇒ V\*(q) = 0 (U2 ≡ U3 realisable)"; YES-side construction attempt
  in char 3 and identification of the prime-specific step.
- **Method & exact parameters:**
  - Lemma A reduces additive graph-type B0(k) sets (f, g ∈ F_q-span{1, x, x³, …}) to pairs of scattered F_3-linear
    maps with common kernel and Im F = Im G, |M_F ∩ M_G| ≤ k ≤ 4, coherent images on the common slopes.
  - Exhaustive at q = 9, 27, 81. At q = 81: 70560 scattered maps, 222 orbit representatives.
  - Prop W (classical Hasse/Weil bound; cases b = 0, d = 0 included): pseudoregulus pairs have
    |M_F ∩ M_G| ≥ (q − 2√q − 10)/4.
  - Orbit SAT models (pysat CaDiCaL 1.9.5 / Glucose 4) for translation (elation), regular unipotent and Frobenius
    symmetry; Lemma E (0 ∈ I, disjoint Y_r).
  - Controls at q = 9: W45 7 orbits / 5 classes, W34-c1 24 triples.
  - About 31 CPU-min.
- **Outcome:**
  - SOLID: additive B0(k) counts (k = 1..4) are 48/96/48/0 at q = 9 (= W45 type-L classes 4, 5, 6; W34 24 triples
    recovered) and **0 at q = 27 and q = 81** (independently reconfirmed in the review by direct line loads). The
    min |M_F ∩ M_G| under Im F = Im G is 1, 5, 8; the q = 81 minimum comes from non-pseudoregulus pairs.
  - SOLID: all scattered direction sets at q = 27 are PGL-images of the squares.
  - SOLID: Prop W kills pseudoregulus pairs for all q ≥ 81 (q = 81 spectrum min 14 ≥ 13.25).
  - SOLID: no U2 set is invariant under a regular unipotent element. The τ-model at q = 9 gives 6/12/6/18
    (brute force agrees) and hits all 5 W45 classes. The Frobenius model at q = 9 gives 12 (class {1, 2, 5}).
  - DATA: τ-invariant U2 at q = 27 UNKNOWN (cube m₁ = 1: 9.7 CPU-min; sub-cube Y₃ = {2, 3}: 1M conflicts; review
    CP-SAT full model: 600 s). Frobenius U2 at q = 27 UNKNOWN at 90 s. V\*(27) open.
  - The additive proof of "char 3 ⇒ V\* = 0" breaks inside char 3 at h = 3 (near-complementary scattered linear
    sets do not exist; Weil equidistribution). The prime-specific failure is the earlier, folklore Fact E / W46
    Prop B.
  - ROUTE TO PROOF: no.
- **Why it stopped:** the additive char-3 mechanism is a small-h (Baer subline) effect, not a characteristic law
  (heuristic beyond type L); the wider elation-invariant mechanism, which covers all q = 9 B0 classes, is still
  alive and undecided at q = 27. The prime step it identifies is folklore and carries no NO content.
- **Relation to earlier entries:** executes the W45-vstar-arithmetic untried variant; extends W34-c1; related to
  W33-type1n and W38-fixedchar-falsifier. The non-additive elation model at q = 27 is out
  of budget (≥ 30 CPU-h by cube extrapolation).
- **Untried variants:**
  - τ-invariant U2 at q = 27 by cube-and-conquer (5 m₁ cubes × 300 Y₃ sub-cubes, conflict budgets, standalone
    CaDiCaL with LRAT).
  - Additive pairs with non-pseudoregulus scattered sets at h = 5 (LP type x^σ + δx^{σ^{4}}).
  - "Twisted additive" f, g that are F_3-linear only on a hyperplane (type X3 at q = 9) at q = 27.
  - Full (non-symmetric) U2 at q = 27 with Frobenius cubes.
