# Wave 64 — Adversarial review of seven external notes (grids, signs, pencils)

Date: 2026-12-14. Track key: `review_grids`. Direction: NO (c(PG(2,p)) → ∞ over primes).
Reviewed, as a read-only copy: `grid_barrier.md`, `sts_sign.md`, `hexagon.md`, `pencil_capacity.md`, `open_rows.md`,
`five_dense.md`, `ratio_cycles.md` and their `.py` files, from the external notes (research/alteration, bf806bc).
None of them had been reviewed before. Context read: `2026-12-14_external_state/STATE.md`, the wave-63 judge memo,
`wave63_review_grid`, `wave63_grid_truth`; TRIED_LOG entries W4-fp-greentao, W4-steiner, W5-medial, W7-014gen,
W20-gadgets-theory.
Literature anchor: S. Asgarli, D. Ghioca, C. H. Yip, arXiv:2510.15332, Des. Codes Cryptogr. 94 (2026) 217 (unions of
boundedly many bounded-degree curves never block for large q). Nothing reviewed here goes beyond that class in the
direction of blocking; the notes are about the "dispersed" complement.

Labels: PROVED / SKETCH / HEURISTIC / NUMERICAL / FALSE. Verdicts: CORRECT / GAP_FIXABLE / GAP_SERIOUS / FALSE /
UNCHECKED. "CORRECT (given X)" means I re-derived the argument and its only unverified inputs are the named
statements X.

Scripts and output (this directory): `scripts/sts_checks.py` → `out_sts_checks.txt`; `scripts/sts_sat.py` →
`out_sts_sat.txt`; `scripts/triangle_sat.py` → `out_triangle_sat.txt`; `scripts/ratio_cubic.py` →
`out_ratio_cubic.txt`; `scripts/char3_graph.py` → `out_char3_graph.txt`. The external scripts `sts_sign.py`, `hexagon.py`, `pencil_capacity.py`, `grid_barrier.py`
`open_rows.py`, `five_dense.py` were re-run unchanged from the read-only copy (`python3 -B`); all their assertions
pass and the printed counts match the notes.

## 0. Bottom line

* **Test 1 (sts_sign Theorem): CORRECT, PROVED.** An exact collinear Steiner triple system (every line meets U in
  0, 1 or 3 points) in PG(2,p), p ≡ 3 mod 4, with n > (p−1)/2 points satisfies n² − (3p+7)n + 3(p²+p+1) ≤ 0, which is
  impossible for p ≥ 19. I re-derived every line, checked the sign identity and the vanishing of F on all known
  exact systems, and tried to break it with cubic-curve cosets and with a SAT search. **The cubic-coset family is
  not a counterexample**: a coset of a subgroup of a cubic is never an exact system beyond 9 points, because the
  tangent at every non-flex point P is a 2-secant {P, −2P}. No counterexample found. The theorem is sharp at
  p = 7 (Hesse, n = 9), p = 11 (n = 19) and p = 19 (Hesse, n = 9 = (p−1)/2).
* The proof uses **q = p**, not only large characteristic: over F_q, q = p^r, the same argument gives B(L) ≡ 0 mod p
  only. The statement is FALSE over F_{3^r} (the graph y = x³ is an exact system with q points, §1.5), as any
  argument on the NO side must be.
* **sts_sign §4, §6, §7, hexagon §1–4, pencil_capacity §2–3, grid_barrier §1–4: no error found.** hexagon §2–4 and
  pencil_capacity §2 are CORRECT *given* the wave-63 grid theorem (SKETCH, repairs R1–R6) and, for the
  cubic-residual application, cubic_joint Thm 1 (SKETCH).
* **five_dense §1 (five-alignment arrays in any dense partial triple system): the written proof has a real gap**
  (circular choice of parameters, §5.2). The existence form of the statement is a published theorem (the
  "wicket" theorem, J. Solymosi, arXiv:2305.01193, answering Gyárfás–Sárközy); the Ω(n⁴) counting form that
  five_dense §3 and ratio_cycles need is UNCHECKED. Verdict GAP_SERIOUS for the proof as written.
* **Dependence on negative_concentration.md (test 5).** None of the three notes uses its log p removal statement
  ("Target"). open_rows §3 (and, through it, five_dense §3 and the last paragraph of ratio_cycles) uses only its
  *pencil estimate for a fixed union of boundedly many curves*, which is the quantitative form of the
  Asgarli–Ghioca–Yip theorem. That estimate is still unreviewed here (SKETCH); wave63_qmodel_test row 9 shows it
  fails in characteristic 3, as it must.
* **Consistency with the wave-63 annealing (0.17p² triples, cap 4, dispersed-looking).** Consistent. The notes
  assert that such sets *exist inside every blocker* and bound only the number of *closed* grids on them; they
  never claim such sets are impossible.
* **Bearing on #1159: small.** The chain now gives, for p ≡ 3 mod 4 and an odd dispersed residual of size
  p + O(√p): at least 5 exceptional vertices (h ≥ 5), residual pair defect ≥ 6. The cubic reduction allows h ≍ p.
  The gap between "h ≥ 5" and "h ≍ p" is the whole problem (the notes say so themselves).

### Verdict table

| # | Claim (location) | Verdict | One-line reason |
|---|---|---|---|
| 1 | sts_sign §1–3: exact system, p ≡ 3 mod 4, n > (p−1)/2 ⇒ (1); so n ≤ (p−1)/2 for p ≥ 19 | **CORRECT** (PROVED) | re-derived; sharp at p = 7, 11, 19; SAT at p = 11, n = 13 agrees; cubic cosets are not exact |
| 2 | sts_sign §4: "balanced vertex" criterion, inequality e + 3u ≥ n − (p−1)/2 | CORRECT (PROVED) | same polynomial F; parity + second moment |
| 3 | sts_sign §6: three ordinary lines ⇒ four exact subsystems of equal size, relation (5) | CORRECT (PROVED) | formula (4) re-derived by hand for i = 1; gradient argument sound |
| 4 | sts_sign §7: ≤ 2^h classes, each of size ≤ (p−1)/2, O_h(n) bad same-class pairs | CORRECT (PROVED) | pencil identity F = G_t tested on 240 random sets, 0 failures; fails at p ≡ 1 mod 4 as expected |
| 5 | hexagon §1: dense zero-sum triples with injective cyclic labels ⇒ Ω(N⁴) grids | CORRECT (PROVED, ineffective) | multidimensional Szemerédi + Varnavides averaging; the six pairs and the array check out |
| 6 | hexagon §2: cap 3, exactly three 2-secants, n = Θ(p), p ≡ 3 mod 4 ⇒ not dispersed | CORRECT (given GD) | labels y, 1/u, r₁/r₂ are injective in F_p^* of order p − 1; m(m−1)/2 = Θ(p²) triples |
| 7 | hexagon §3: three classes at pairwise distance two carry o(p²) triples; Corollary h ≥ 4 | CORRECT (given GD) | both the noncollinear and the collinear computation re-derived |
| 8 | hexagon §4: h = 4 ⇒ 4-cycle of 2-secants, n ≡ 5 mod 6, classes A, −A, B, −B of size n/4 | CORRECT (given GD) | the counting 1 = Σ(w² + 4ab) ≤ 2Σw² ≤ 1 is right |
| 9 | pencil_capacity §2: h = 4, dispersed ⇒ n ≤ (2/3 + o(1))p | CORRECT (given GD) | two independent quadratic conditions on each pencil; Weil for the quartic; (3/8)n² ≤ np/4 |
| 10 | pencil_capacity §1 remarks: h ≥ 5, residual pair defect ≥ 6 | CORRECT (given GD, cubic_joint) | parity and t₂ ≡ C(n,2) mod 3 |
| 11 | pencil_capacity §3: h ≤ p^{1/(8m)}, a class of size ≥ δp ⇒ all but O(h²) clean points within Hamming radius O(δ⁻²) | CORRECT (SKETCH) | moment comparison to order 4m with error d^{2m}/√p ≤ p^{−1/4}; Hermite kernel majorant |
| 12 | grid_barrier §1–3: abstract (2p+4)-point system, D = 3p, two exact STS layers, o(p⁴) grids | CORRECT (PROVED for the design; SKETCH for the grid count) | difference-family check; random labelling argument sound; finite script reproduced |
| 13 | grid_barrier §4: (H) b₂ + ¾b₃ ≥ v for v ≤ c log log p / log log log p | CORRECT (PROVED given KPS + Hirzebruch) | **already in TRIED_LOG**: W20-gadgets-theory (A),(C) + W7-014gen T3; known (Bell–Funk–Kim–Mayhew arXiv:1802.10262) |
| 14 | open_rows §2: one row in a dispersed T suffices for o(p⁴) closed grids | UNCHECKED line by line (SKETCH; plausible) | re-reading of the GD proof; every use of dispersion is on the distinguished row |
| 15 | open_rows §3: every blocker sequence has a dispersed T, \|T\| ≥ p − o(p), with Ω(p²) rows | CORRECT given the fixed-union pencil estimate (SKETCH) | identity Σ y(y−2) = n(n−p−2) + t₁ right; diagonal argument right |
| 16 | open_rows §4–5: Ω(p⁴) five-alignment arrays (C = 4, or density condition); four sides | CORRECT (given 15) | weighted union bound re-derived |
| 17 | five_dense §1: δn² triples ⇒ Ω(n⁴) five-alignment arrays | **GAP_SERIOUS** (proof); statement: existence known, count UNCHECKED | the rectangle scale ε is fixed before the rectangle sides σ, but must be ≤ ρ²σ |
| 18 | five_dense §2: intersections escape every O(p)-point set | UNCHECKED line by line (SKETCH; plausible) | extension of GD to T ∪ E |
| 19 | five_dense §3, ratio_cycles (R escapes bounded lists) | conditional on 17, GD §3 | no error found beyond 17; R is equidistributed on cubic test sets (NUMERICAL) |

"GD" = the wave-63 grid theorem (grid_dispersion, SKETCH, repairs R1–R6).

## 1. Test 1: the quadratic-character theorem (sts_sign §1–3)

### 1.1 Statement and proof, checked line by line (PROVED)

d = (p−1)/2, χ the quadratic character, lifts v_x fixed, [x,y,T] = det(v_x, v_y, T).

1. *n is odd; ∏_{y≠x}[x,y,T] = c_x H_x(T)².* For y, z on a line through x, v_z = αv_x + βv_y, so
   [x,z,T] = β[x,y,T]. Correct. σ_x = χ(c_x) depends on the lifts of the *other* points (rescaling v_y by λ multiplies
   every σ_x, x ≠ y, by χ(λ) and the y-term of F by χ(λ)), so F only changes by a global sign. Correct.
2. *Identity (2): for a triple with a v_x + b v_y + c v_z = 0, σ_xχ(a) = σ_yχ(b) = σ_zχ(c).* At x the two factors
   of the triple give (−b/c)[x,y,T]²; the rest R_x(T) = ∏_{w∉{x,y,z}}[x,w,T] is c′H′² with R_x(v_y) ≠ 0 (the line
   xy contains no further point). At y the factor is −a/c and R_y(v_x) = (−1)^{n−3}R_x(v_y) = R_x(v_y). So
   σ_xχ(−b/c) = σ_yχ(−a/c), i.e. σ_xχ(b) = σ_yχ(a), which is (2) because all values are ±1. Correct for every p.
3. *Cancellation on the dual line of z.* If L(v_z) = 0 then L(v_x) = −(b/a)L(v_y), and
   σ_xL(v_x)^d + σ_yL(v_y)^d = L(v_y)^d(σ_xχ(−1)χ(ab) + σ_y) = L(v_y)^d(σ_y − σ_xχ(ab)) = 0 by (2) **iff χ(−1) = −1**.
   This is the only use of p ≡ 3 mod 4. It is a polynomial identity on the dual line.
4. *F(L) = Σσ_xL(v_x)^d vanishes on n dual lines, so F ≡ 0 when n > d.* Correct.
5. *B(L) = Σσ_xχ(L(v_x)) ≡ F(L) ≡ 0 mod p; on an exterior line B is a sum of n odd terms, so |B| ≥ p;
   Σ_L B(L)² = np².* The second moment is the standard orthogonality (p² lines miss a point; for x ≠ y the pair
   (L(v_x), L(v_y)) is equidistributed). Hence t₀ ≤ n. Correct. This step uses that the field has p elements.
6. *t₀ = p²+p+1 − n(p+1) + n(n−1)/3 and t₀ ≤ n ⇔ (1); discriminant −3p²+30p+37 < 0 for p ≥ 12.* Correct. The
   condition "p ≥ 19" is just "the next prime ≡ 3 mod 4 after 11". At p = 7 the allowed range is 9 ≤ n ≤ 19, at
   p = 11 it is 19 ≤ n ≤ 21.

### 1.2 Known examples (NUMERICAL, `out_sts_checks.txt` part A)

| object | p | p mod 4 | n vs d | identity (2) | F ≡ 0 | t₀ | lhs of (1) |
|---|---|---|---|---|---|---|---|
| AG(2,3) | 3 | 3 | 9 > 1 | 12/12 | yes | 1 | −24 |
| Hesse | 7 | 3 | 9 > 3 | 12/12 | yes | 9 = n | 0 (equality) |
| STS(19) of W4-fp-greentao | 11 | 3 | 19 > 5 | 57/57 | yes | 19 = n | 0 (equality) |
| Hesse | 19 | 3 | 9 = d | 12/12 | no (not required) | 225 | 648 |
| Hesse | 31, 43 | 3 | 9 < d | 12/12 | no (not required) | 729, 1521 | > 0 |
| Hesse | 13, 37 | 1 | 9 > 6; 9 < 18 | 12/12 | no | 81, 1089 | 216, 3240 |

* At p = 7 and p = 11 all exterior lines have |B| = p exactly and all other lines have B = 0 (equality in the
  second moment), with random lifts as well.
* p = 19: the Hesse configuration has exactly (p−1)/2 = 9 points. So the bound "n ≤ (p−1)/2 for p ≥ 19" is attained
  at p = 19 (PROVED by the example).
* p = 13 (≡ 1 mod 4): the Hesse configuration has n = 9 > d = 6 and violates (1) (lhs = 216). So the hypothesis
  p ≡ 3 mod 4 cannot be dropped (PROVED by the example). Identity (2) still holds there; only step 3 fails.
* Why p ≥ 19 is needed: at p = 11 the inequality (1) has the solutions n ∈ {19, 20, 21}, and n = 19 occurs.

### 1.3 Cubic-curve cosets are not counterexamples (PROVED + NUMERICAL)

Let X be an irreducible cubic with group law on its smooth points, H a subgroup, K = c + H with 3c ∈ H. K is closed
under (P,Q) ↦ −P−Q for P ≠ Q, has cap 3, and is the standard near-Steiner example (W4-fp-greentao, W5-medial).

**Lemma (PROVED).** K is an exact system iff every P ∈ K is a flex, i.e. 3P = 0. In particular |K| ≤ 9. In
general the number of 2-secants of K is exactly |K| − #{P ∈ K : 3P = 0} ≥ |K| − 9.
*Proof.* For P ∈ K the point −2P lies in K. The tangent at P meets X in P (twice) and −2P. If −2P ≠ P this line
meets K in exactly {P, −2P}. Conversely a line through two distinct points P, Q of K with −P−Q ∉ {P,Q} is a 3-line. ∎

So in the notation of sts_sign §4 a coset of size n has e ≥ n − 9 exceptional vertices, and inequality (3) there
(e + 3u ≥ n − (p−1)/2) holds trivially. The same applies to nodal and cuspidal cubics (groups F_p^*, the norm-one
group, F_p).

`out_sts_checks.txt` part B: all isomorphism classes of smooth Weierstrass cubics over F_p, all subgroups, all
cosets with 3c ∈ H, geometric line histograms computed directly from coordinates:

| p | classes | largest exact coset | sizes of cosets with > (p−1)/2 points | min number of 2-secants among them |
|---|---|---|---|---|
| 19 | 42 | 9 | 10..28 | 9 |
| 23 | 46 | 3 | 12..33 | 9 |
| 31 | 66 | 9 | 16..43 | 9 |
| 43 | 90 | 9 | 22..57 | 18 |
| 47 | 94 | 3 | 24..61 | 21 |

The identity "2-secants = |K| − #flexes in K" is asserted for every coset and never fails. No exact coset has more
than 9 points; 9 occurs only for p ≡ 1 mod 3 (the Hesse configuration), as it must.

### 1.4 SAT search (NUMERICAL, `out_sts_sat.txt`)

CP-SAT model: a Boolean per point, every line sum in {0,1,3}, |U| = n, standard frame fixed (valid for n ≥ 7).

| p | n | result | bound (1) for this (p, n) |
|---|---|---|---|
| 7 | 7 | UNSAT | excluded |
| 7 | 9 | SAT (Hesse) | allowed, equality |
| 7 | 13, 15 | UNSAT | allowed |
| 7 | 19 | UNSAT | allowed, equality |
| 7 | 21, 25 | UNSAT | excluded |
| 11 | 7, 9 | UNSAT (0.2 s) | excluded (also classical: no Fano plane, no AG(2,3) at p = 11) |
| 11 | **13** | **UNSAT (129.5 s)** | **excluded** |
| 11 | 15 | TIMEOUT (150 s and 420 s) | excluded |
| 11 | 19 | SAT (4.5 s) | allowed, equality |
| 11 | 21 | TIMEOUT (150 s) | allowed, equality; existence not known to us |
| 11 | 25 | TIMEOUT (150 s) | excluded |
| 11 | 27, 31 | UNSAT (trivial) | excluded |
| 19 | 13, 15 | TIMEOUT (240 s each) | excluded |
| 13 (control, ≡ 1 mod 4) | 13, 15 | TIMEOUT (60 s each) | no claim |

Reading: no (p, n) excluded by the theorem was found satisfiable. The only non-classical independent confirmation
is p = 11, n = 13 (UNSAT). The p = 19 runs are inconclusive (timeouts), so beyond p = 11 the support is the proof
itself plus the examples of §1.2. The theorem is a necessary condition only: p = 7, n = 13, 15, 19 satisfy (1) and
do not exist.

### 1.5 Calibration at q = 3^r and the role of primality (PROVED)

Over F_q, q = 3^r, the affine graph U = {(x, x³, 1)} has q points and every line meets it in 0, 1 or 3 points
(x³ − mx = c is a fibre of an additive map with kernel {0, ±√m}; checked at q = 27 in `out_char3_graph.txt`:
line histogram {0: 235, 1: 405, 3: 117}). So exact systems with q > (q−1)/2 points exist
for all q = 3^r, including q ≡ 3 mod 4 (r odd, e.g. q = 27, where (1) reads 624 ≤ 0). The proof breaks at step 5:
over F_q the vanishing of F gives B(L) ≡ 0 mod p (the characteristic), not mod q, so only t₀ ≤ nq²/p² follows.
Hence, unlike the wave-63 chain (where only large characteristic was used), **this theorem uses q = p**. For
q = p³ with p ≡ 3 mod 4 large the argument gives nothing; whether the statement holds there is not known to us.

### 1.6 Relation to earlier work in this repo

* W4-fp-greentao "untried variant": exact collinear STS as orbits of cyclic groups, p ≤ 50. For p ≡ 3 mod 4 the
  theorem settles all sizes above (p−1)/2 without computation.
* The statement and its proof were not found in TRIED_LOG or in the literature read for this repo. No priority
  claim is made here; a literature search on "Sylvester–Gallai configurations over F_p / 3-nets / dual affine
  planes with quadratic characters" has not been done.

## 2. sts_sign §4, §6, §7 (supporting statements)

* **§4 (PROVED).** A balanced vertex z gives the linear factor L(v_z) of F: on a line ℓ through z write
  v_x = α_xv_z + β_xw_ℓ; then L(v_x)^d = χ(β_x)L(w_ℓ)^d on the pencil and the signed sum of χ(β_x) vanishes. More
  than d balanced vertices force F ≡ 0, then every line with n − |L ∩ U| odd has |B| ≥ p, and Σ B² = np² bounds
  their number by n. Inequality (3) follows. Correct.
* **§6 (PROVED).** Checked: σ₁ = σ₂ = σ₃ = +1; formula (4) for i = 1 by hand (the partner u = (x′,y,1) of t = (x,y,1)
  through e₁ has σ_u = −σ_t and σ_tχ(x−x′) = χ(y), from χ([t,e₂,e₁][t,e₃,e₁]) = χ(−y)); injectivity (a binary
  diagonal form aX^d + bY^d has simple roots); closure of each class (the gradient of G_r − G_t has exactly one
  zero coordinate); relation (5). The three labels used later (t₂/t₃, s₁/s₃, r₁/r₂ in the permuted coordinates)
  are exactly the three "coordinate ratios", each injective on a class. Correct.
  The external script tests only n = 7 (m = 1). `scripts/triangle_sat.py` searches for larger examples:
  `out_triangle_sat.txt`: n = 7 found at p = 7, 11 (four classes of size 1, as claimed); n = 15 (m = 3) is UNSAT at
  p = 7 and TIMEOUT (100 s) at p = 11, 19, 23 and at the control p = 13; n = 19 at p = 19 TIMEOUT. (n = 11 is
  excluded by pair counting alone.) So no example with m ≥ 3 was found and §6 could not be tested numerically
  beyond m = 1; the verdict rests on the hand check.
* **§7 (PROVED).** The key step compares the residual products at x and y *evaluated at the third point t*:
  R_y(t) = (−a/b)^{n−3}R_x(t), a square. This works for x, y ∈ H as well, with η_x(t) = χ(c_x∏_{D∋x} l_D(t)).
  `sts_checks.py` part C computes c_x and the secant equations l_D directly from the factorisation (no use of the
  lemma) and tests, for every clean t and every line L through t, that the integer
  Σ_{x∈W∖t} σ_xχ(L(x)) + Σ_{x∈H} η_x(t)χ(L(x)) is 0: 240 random odd cap-4 sets at p = 7, 11, 19, 23, 31, 43,
  5672 pencil lines, **0 failures**. Control at p = 13, 17, 29 (≡ 1 mod 4): 2160 of 2494 lines fail, as expected.
  Class size ≤ (p−1)/2, the bound binom(h,2)n + 4^h hn + hn, and "three classes of size Ω_h(p)" all check out.

## 3. Test 2: hexagon

**§1 Lemma (PROVED, ineffective).** With (A_i,B_i) = (a,b), (a+h, b+k−h), (a+k, b−h) and
C_i = −A_i−B_i = −a−b, −a−b−k, −a−b−k+h, the pairs (A_i, B_{i+1}) have third labels C_{i+2}; the array
[A₀ C₀ B₀ / B₁ A₁ C₁ / C₂ B₂ A₂] has zero-sum rows and columns. The six pairs are an affine image of a fixed
6-point pattern in Z⁴ under w ↦ (a₀ + w₁u + w₂v, b₀ + w₃u + w₄v); Furstenberg–Katznelson plus averaging gives
≥ c(δ)N⁴ quadruples (each (a,b,h,k) has ≤ j² ≤ M² preimages). Distinctness needs h, k, h−k ≠ 0. Correct. No rate.

**Do the hypotheses hold in the application (§2)?** Yes:
* *Group.* F_p^*, cyclic of order N = p − 1 ≍ n. The lemma needs a cyclic group of order comparable to the number
  of points; that holds.
* *Labels.* y for t, 1/u for s, r₁/r₂ for r, product 1 by (5); each injective on its class by sts_sign §6.
* *Density.* For two classes, m of the m² pairs are matched through a coordinate vertex and the other m(m−1) split
  equally between the two remaining classes (the four counts sum to m(m−1) in pairs), so each class triple carries
  m(m−1)/2 ≍ p²/32 collinear triples. That is δN² with δ fixed.
* *Output.* Ω(p⁴) arrays of 9 distinct points of U with collinear rows and columns, exactly the objects bounded by
  o(n⁴) in the wave-63 grid theorem.
So §2 is CORRECT given GD. The "residual" sentence additionally needs the residual to have cap 3 and exactly three
2-secants, plus cubic_joint Thm 1 for dispersion; that is a very thin class (residual pair defect exactly 3).

**§3 (CORRECT given GD).** Noncollinear case: same gradient computation as (5) after moving the three flip
vertices to the coordinate triangle; labels have multiplicity ≤ 4 (cap). Collinear case re-derived:
α(t−s) = D(i/a − j/b), α(t−r) = (b/(a+b))·α(t−s), hence a(t−r) + b(s−r) = 0 and −t₂ + s₁ + (r₂ − r₁) = 0, an additive
relation in F_p (cyclic of order p). Corollary (h ≥ 4): for h ≤ 3 the product ∏_{x∈H} η_x(t) is constant in t
(every even secant has an even number of points, all in H), so distinct sign vectors are at distance exactly 2.

**§4 (CORRECT given GD).** Even number of even secants at each exceptional vertex; a 4-secant would leave no
ordinary partner; 4-cycle; n ≡ 5 mod 6; w_i ≤ 1/2 by the matching count 4a_i ≤ 2(1−w_i); the identity
1 = Σ(w_i² + 4a_ib_i) + o(1) from "each three-class triple has exactly one antipodal pair". All correct.

**What the adversarial reading adds.** The whole of hexagon is conditional on GD, which is ineffective, and on
p ≡ 3 mod 4. It excludes configurations with h ≤ 3 exceptional vertices. It says nothing when h grows.

## 4. Test 3: pencil_capacity

**§2 (CORRECT given GD via hexagon §4).** On a line through three clean points of three distinct large classes the
three integers Σ_i η_iχ(L(v_i)) are congruent mod p and bounded by 4, so equal; two of the vectors are opposite,
so all vanish; for A and B this splits into the two conditions χ(L(v_i)L(v_j)) = −A_iA_j on I and on J. On the
pencil of a clean t off the six joins, the four forms are pairwise non-proportional, each quadratic sum vanishes
and the quartic sum is ≤ 2√p in absolute value (Weil, one root at infinity): at most (p+1+2√p)/4 eligible lines.
Each three-class triple carries 3 cross pairs and 3 point–line incidences, so (3/8 + o(1))n² ≤ n(p+1+2√p)/4 + O(p),
i.e. n ≤ (2/3 + o(1))p. Correct. The external script's exhaustive pencil check (p ≤ 251) passes.

**§1 remarks (CORRECT).** h ≥ 5 for odd dispersed residuals of size p + O(√p); 2t₂ + 4t₄ ≥ 2h gives t₂ + 6t₄ ≥ 5 and
t₂ ≡ C(n,2) ∈ {0,1} mod 3 raises this to 6.

**§3 (CORRECT, SKETCH).** Moments of order k ≤ 4m of d^{−1/2}Σ±χ(f_i) agree with those of a Rademacher sum up to
O_k(d^{k/2}p^{−1/2}) ≤ p^{−1/4} for d ≤ p^{1/(8m)}; K(0) = Σ_{r≤m} C(2r,r)4^{−r} ≥ 1 + √m/2 > 2/δ for m = ⌈64/δ²⌉; the
majorant (K/K(0))² has degree 4m. The conclusion is conditional on a class of size δp existing, which is not
shown for growing h (the note says so).

## 5. Test 4: grid_barrier

**§1–3 abstract configuration (CORRECT).** Checked: k ≡ 7 mod 12 prime gives ω ∈ F_k a square and −1 a non-square;
the (k−1)/6 orbits t{1,ω,ω²} of squares have differences ±(1−ω)·(squares), which tile F_k^*; the lines
{X_j : j ∈ T} ∪ {R_a} and {R_j : j ∈ T} ∪ {X_a} cover each same-layer pair once and each cross pair X_iR_j (i ≠ j)
once (exactly one of i−j, j−i is a square); degrees 2(n−1)/3 + 1 < p + 1; after (n−3)/2 splittings
t₂ = n + 3(n−3)/2, t₃ = (n−3)/2, D = 3p and the line count is p²+p+1. The o(n⁴) grid bound by independent random
labellings of the master blocks is sound (a grid needs the two candidate third points on the last row and last
column to agree, which costs O(1/k) once the last two master blocks are fresh). Re-run of the external script:
k = 7, p = 47: 109008 ordered grids per layer (2% of n⁴ = 49⁴; the random-STS rate n³ is 117649); k = 19, p = 359:
design counts only. This agrees with wave63_grid_truth: pair/point incidence data alone never force closure.

**§4 inequality (H) (CORRECT; known in this repo).** N = 2v+1 variables, degree ≤ 2C(v,3)+1, height O(v³);
Krick–Pardo–Sombra gives a nonzero integer of logarithmic size exp(O(v log v)) in the ideal if there is no complex
point; p divides it; so v log v ≳ log log p. The lifted configuration has the same collinear triples; Hirzebruch
(t_v = t_{v−1} = 0 holds for cap 4, v ≥ 7) gives b₂ + ¾b₃ ≥ v. Correct.
This is **W20-gadgets-theory (A) + (C)** (every sub-configuration with fewer than k(p) ≥ c log log p / log log log p
points is C-realisable; Bell–Funk–Kim–Mayhew arXiv:1802.10262 Thm 2.2) combined with **W7-014gen T3 / W4-steiner
T2(b),(c)** (Hirzebruch in characteristic 0). W20's conclusion applies unchanged: "local genericity separates
nothing". The quantitative separation at the end (≥ k/6 broken lines per untouched block) is correct but only
concerns the abstract family.

Note: for p ≡ 3 mod 4 the abstract family is excluded much more cheaply by sts_sign (one layer is an exact system
with p + 2 points), as the note itself observes in sts_sign §5.

## 6. Test 5: open_rows, five_dense, ratio_cycles

### 6.1 Dependence on negative_concentration.md

| Statement | Uses negative_concentration? | Other inputs |
|---|---|---|
| open_rows §2 (one row suffices) | no | GD §2–3 |
| open_rows §3 (dispersed T with Ω(p²) rows) | **yes, but only the pencil / empty-line estimate for a fixed prefix of boundedly many curves** | blocking, cap |
| open_rows §4, §5 | through §3 only | GD; D ≤ 3p + O(1) for C = 4 |
| five_dense §1 | no | — (purely combinatorial) |
| five_dense §2 | no | GD §2–3 extended to T ∪ E |
| five_dense §3 | through open_rows §3 | five_dense §1, §2 |
| ratio_cycles main claim | no | five_dense §1, GD §3 |
| ratio_cycles "consequence" | through open_rows §3 | five_dense §2 |

The log p removal statement of negative_concentration ("Target": a subset A with at most 4Cdp/log p points on each
degree-d curve, obtained after removing curves of total degree up to (log p)/3) is **not** used. open_rows §3 has
its own compactness argument (remove the curve maximising size/(p·degree), pass to subsequences, diagonalise) and
calls the pencil estimate only for a fixed union. For a fixed union the estimate is: the lines missing the union
number (μ + o(1))p² and a point off the union lies on (μ + o(1))p of them, so a blocker has ≥ (1 − o(1))p points
off the union. This is the quantitative form of the Asgarli–Ghioca–Yip theorem; it needs the product monodromy
S_{d₁} × … × S_{d_k} for a generic centre, which is where large characteristic enters (wave63_qmodel_test row 9:
FALSE in characteristic 3). Status here: SKETCH, not re-derived by us.

Checked in open_rows §3: the identity Σ_{y≥3} y(y−2) = n(n−p−2) + t₁ (PROVED: two moments); for r = 1 the count of
singleton lines: (μ + o(1))p² lines miss a prefix with r_k < 5/4, each carries ≥ 1 point of the stage-k remainder,
at most μ(r_k − 1)p² carry more than one and at most that many meet the part removed later, so ≥ (μ/2 − o(1))p²
are singletons of T. Correct given the pencil estimate.

### 6.2 five_dense §1: the gap (GAP_SERIOUS for the written proof)

Claim: a partial Latin square H ⊂ A × B × C with ρn² triples has Ω_ρ(n⁴) arrays
[x u c / v z a / F(x,v) G(u,z) b] with the first two rows and all three columns in H. The five triples form the
configuration called a *wicket* (3 × 3 grid minus one line).

The proof takes a rectangle X × Z ⊂ A × C with sides σ_Xn, σ_Zn, AC-density ≥ ρ, and density ≥ ρ/2 on every
subrectangle of relative sides ≥ ε = ρ²/4, then restricts H to triples with (a,c) ∈ X × Z and uses
N(x,z) = {b : xb, bz present}. Two problems:

1. The display "Σ|N(x,z)| = Σ d_b² ≥ m²/n ≥ ρ²|X||Z|" only gives average |N(x,z)| ≥ ρ² (a constant). The correct
   consequence of m ≥ ρ|X||Z| is average |N(x,z)| ≥ ρ²|X||Z|/n = ρ²σ_Xσ_Z·n. The next sentence ("the common set has
   size at least ρ²n/2") holds only when σ_X = σ_Z = 1.
2. The images F(x,N) ⊂ Z and G(N,z) ⊂ X then have relative size about ρ²σ_X, ρ²σ_Z. The regularity test must
   therefore hold at relative scale ε ≤ ρ²σ, but the density-increment that produces the rectangle only
   guarantees σ ≥ (h/3)^{3/h} with h = ε²ρ/2, far smaller than ε. Choosing ε after σ is circular: each increment
   shrinks σ, which lowers the required ε, which shrinks the next increment; the iteration need not stop at
   linear size.

This is not a slip that a constant fixes. Triple systems with n² triples are sparse as 3-graphs, and a b ∈ B
spreads its neighbours over all parts of any partition, which is the usual obstruction in Brown–Erdős–Sós type
problems. The *existence* form of the claim is a published theorem: linear 3-graphs without a wicket have o(n²)
edges (J. Solymosi, "Wickets in 3-uniform hypergraphs", arXiv:2305.01193, answering a question of Gyárfás and
Sárközy; only the abstract was read, the host with the full text was not reachable from this session). The
*counting* form Ω(n⁴), in a tripartite system with a prescribed order of the parts and inside every dense
subfamily, is what five_dense §3 and ratio_cycles use; whether it follows from the published proof was not
checked. For abelian-group systems {a+b+c = 0, (a,b) ∈ E} the count is elementary (two additive-quadruple
equations sharing a difference: Σ_d r(d)³ ≥ δ⁶n⁴), which is why the finite test in `five_dense.py` cannot see the
problem.

What survives without §1: open_rows §4 (weighted count) already gives Ω(p⁴) five-alignment arrays with first row
in T and the other entries in S for every cap-4 blocker (2-secants are O(p)). Only the versions "entirely in T"
and "for every C" need §1.

### 6.3 five_dense §2, ratio_cycles

* five_dense §2 (escape from any O(p)-point set E): a re-reading of the GD proof on the vertex set T ∪ E. Not
  checked line by line. Sanity (HEURISTIC): a frame is determined up to O(1) by (A,B,U,V) once W = YV ∩ ZB is
  required to lie in T, so "P ∈ E for a positive proportion" is a closure statement of the same type as GD; on a
  cubic (not dispersed) all intersections land on the curve, and in characteristic 3 the statement must fail.
  Consistent.
* ratio_cycles: R = l(X,Y;A)l(Y,W;V)l(W,Z;B)l(Z,X;U) is independent of the lifts (each lift appears once in a
  numerator and once in a denominator). The extraction of a chart l(X,Y;A) = g(Y)/f(X) on Ω(n²) triples from
  "R confined to a list of K values" is correct. The claim is stated without dispersion, so the most structured
  test set is a cubic: `out_ratio_cubic.txt` (NUMERICAL): on E(F_p), p = 31, 43, 101, 211, where every array closes,
  R takes all p − 1 values with shares within about 30% of 1/(p−1) (share of R = 1: 0.043, 0.025, 0.010, 0.005).
  No contradiction with the claim. Its proof is conditional on five_dense §1 (count form) and on GD §3.

### 6.4 Consistency with the wave-63 annealing

wave63_judge §3: annealed sets with n = p, cap 4, T3 = ΣC(k_L,3) ≈ 0.17–0.20 p², no rich conic seen.
* open_rows §3 says every blocker contains (along a subsequence) a dispersed T with |T| ≥ p − o(p) and Ω(p²)
  collinear triples; for C = 4 the earlier form was ≥ (1/30 − o(1))p² four-secants with ≥ 3 points of T. The
  annealed sets are objects of exactly this kind with a larger constant. No conflict.
* open_rows §2 / GD then say such sets carry o(p⁴) closed grids. wave63_grid_truth measured closure at the random
  rate (n·κ ≈ 1–1.7, i.e. a closed fraction ≍ 1/n). No conflict.
* five_dense §3 / ratio_cycles say the missing ninth point is spread out. Same picture.
So the three notes agree with the judge's conclusion that "dispersed + bounded cap + εp² triples" (E_p) is not
contradictory and that blocking must enter in some other way. The notes say this themselves (open_rows §6,
five_dense §3).

## 7. Bearing on #1159 and on the NO direction

1. The sign method is a genuinely prime-field tool (§1.5) and is exact, not asymptotic. Its reach is controlled
   by h, the number of vertices on 2- or 4-secants of the residual: h = 0 is impossible (Theorem), h ≤ 3 and h = 4
   are impossible for dispersed residuals (given GD), and for h ≤ p^{o(1)} one gets a concentration statement in
   sign space only if a large class exists. The cubic reduction gives only O(p) exceptional *pairs*, hence
   possibly h ≍ p, where (3) of sts_sign is vacuous. Cubic cosets have h ≥ n − 9.
2. Everything is restricted to p ≡ 3 mod 4, to cap 4 (C = 4 residuals), and to the cubic-complete sub-case.
3. grid_barrier, open_rows, five_dense and ratio_cycles are negative or neutral: they explain why counting cannot
   force the sixth alignment. They agree with the wave-63 barriers (grid_truth, cb_closure, collinear_energy).

## 8. Proposed TRIED_LOG rows (text only; TRIED_LOG not modified here)

- W64-review-grids — adversarial review of the external sts_sign, hexagon, pencil_capacity, grid_barrier,
  open_rows, five_dense, ratio_cycles (research/alteration, bf806bc) — sts_sign Theorem (exact collinear STS in
  PG(2,p), p ≡ 3 mod 4, p ≥ 19, has ≤ (p−1)/2 points) CORRECT, sharp at p = 7, 11, 19, false over F_{3^r} (y = x³),
  uses q = p; cubic cosets are never exact beyond 9 points (tangent 2-secants); hexagon and pencil_capacity CORRECT
  given the wave-63 grid theorem (h ≥ 5 for odd dispersed residuals); grid_barrier (H) is W20-gadgets-theory +
  W7-014gen T3 (known); five_dense §1 proof has a circular choice of parameters (existence form = wicket theorem,
  Solymosi arXiv:2305.01193; count form unchecked); open_rows §3 depends only on the fixed-union pencil estimate
  of negative_concentration, not on its log p removal statement; all consistent with the wave-63 annealing.
- Untried variants: (a) a literature search for the quadratic-character bound on Sylvester–Gallai type
  configurations over F_p; (b) the analogue with cubic or higher characters for p ≡ 1 mod 4 (the Hesse
  configuration at p = 13 shows the quadratic statement is false there); (c) a counting form of the wicket
  theorem; (d) SAT for exact systems with 13 ≤ n ≤ 21 at p = 19, 23 (expected UNSAT by the theorem; only an
  independent check).
