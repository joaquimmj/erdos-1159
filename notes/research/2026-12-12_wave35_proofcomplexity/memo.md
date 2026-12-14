# Wave 35 — Proof complexity as a guide: Nullstellensatz degrees, the "plane of order 0", and residue-class certificates

Status: research memo, reviewed (review.md); data plus a partial barrier, no route to proof: exact NS degrees and the order-0 dual are new, the C = 4 open residue classes are only {6, 10} mod 11 and {0, 6, 10, 12} mod 13, and no cheap residue-class certificate was found.

Lens: treat "no (1..C)-set in PG(2,p)" as an unsatisfiable polynomial system and ask which proof system admits refutations of degree bounded uniformly in p. Measure on the smallest instances, compare with satisfiable q = 9, 27, and state the "uniform low-degree certificate" hypothesis in a form that can be tested.

Labels: **solid** (proof, or exact computation with an exact reduction), **heuristic**, **refuted**.
Novelty: the measurements and statements T2–T4 below were not found in the repo (TRIED_LOG, BARRIERS_INDEX: grep for Nullstellensatz, polynomial calculus, proof complexity, Frobenius, "order 0") or in the literature read. T1 is the classical moment (variance) argument written as a certificate (README / ENCODING.md §2, W12-radon P4, BARRIERS row "two moment identities give c ≥ 4"). T5 adapts W19-charfilter-barrier to equality systems and finite coefficient fields.

## 0. Encoding (valid over every coefficient field)

Variables x_P ∈ {0,1}, arithmetic modulo x_P² = x_P (multilinear). For each line L:

* A-axioms: x_T = 0 for every T ⊂ L with |T| = C+1 (degree C+1).
* B-axiom: B_L := Σ_{J⊆L, |J|≤C} (−1)^{|J|} x_J = 0 (degree C). Modulo the A-axioms this equals ∏_{P∈L}(1−x_P), i.e. "L is blocked".

A degree-D Nullstellensatz (NS) refutation is 1 = Σ h_i f_i (multilinear), with deg h_i + deg f_i ≤ D.
Dual (design): a linear functional E on sets of size ≤ D with E[∅] = 1, E[W] = 0 if W has C+1 collinear points, and
Σ_{J⊆L,|J|≤C} (−1)^{|J|} E[U∪J] = 0 for all |U| ≤ D−C and all lines L. A refutation exists iff no dual exists.
Averaging a dual over a group G is legitimate when char ∤ |G|. So over Q (and F_r with r ∤ |PGL(3,q)|) the PGL-invariant system decides the question exactly. In other characteristics, a symmetric dual still proves a lower bound, but the absence of one proves nothing. The Singer cycle (order N = q²+q+1) gives an exact reduction in every characteristic r ∤ N.

## 1. Results

### T1 (solid, known content): uniform Positivstellensatz refutation of SoS degree ≤ 4 for C = 3, all q ≥ 5; degree 2 for C = 2

This is the repo's existing variance argument (README "No plane of order q ≥ 5 has cap 3", ENCODING.md §2; W12-radon P4; the BARRIERS row "two moment identities give c ≥ 4"), written as a certificate. The minimal SoS degree was not determined, so "≤ 4".

Write s_L = Σ_{P∈L} x_P, k = Σ_P x_P, g(s) = (s−1)(s−2)(s−3), t_L = −(s_L−1)(s_L−3). Then t_L² − t_L = g(s_L)(s_L−2). With Σ_L s_L = (q+1)k and Σ_L s_L(s_L−1) = k(k−1) (exact on {0,1}^N):

  Σ_L t_L² + (k − (3q+4)/2)² + δ_q = Σ_L g(s_L)(s_L − 2),  where δ_q = (3q² − 12q − 4)/4.

δ_q > 0 iff q ≥ 5, which gives an SoS + ideal refutation of degree ≤ 4 with coefficients polynomial in q. At q = 4, δ = −1 and the certificate disappears, as it must (Baer subplane). For C = 2: (k − (2q+3)/2)² + (4q²−4q−1)/4 = 2 Σ_L B_L, a degree-2 refutation for every q.
`scripts/sos_c3.py` checks both identities on random 0/1 vectors for q = 4, 5, 7, 9, 27 (all hold; δ_27 = 464.75).

### T2 (solid computation): NS degree over Q grows; positivity is what makes C = 3 easy

Minimal NS degree D_min (exact PGL-symmetric system, rank mod 1000003 and mod 998244353; `scripts/ns_sym.py`):

| instance | Q (char 0) | other fields |
|---|---|---|
| C=2, q=3 | 6 | |
| C=2, q=4 | 7 | |
| C=2, q=5 | 6 | F_3: **4**, F_5: 5, F_2: 6, F_1000003: 6 (exact Singer reduction, `ns_singer.py`; agrees with the PGL value) |
| C=2, q=7 / 8 / 9 | 7 / 7 / 7 | |
| C=3, q=5 | **10** | F_7 (7 ∤ \|PGL\|): 10; F_2, F_3: ≥ 10 (symmetric dual up to D = 9); F_5: ≥ 7 (Singer dual at D = 6) |
| C=3, q=7 | **≥ 11** (dual at D = 10: 888 rows, 1696 orbit columns, rank 854; `out_q7_C3_D10.log`) | |
| C=3, q=4; C=4, q = 9, 27 | ∞ (satisfiable) | ∞ |

So for C = 3 the moment refutation has SoS degree ≤ 4, but NS (pure ideal membership) needs degree 10 at q = 5 and more than 10 at q = 7. Over Q, NS is blind to the sign of δ_q: the moment quadratic Φ(k) = k² − (3q+4)k + 3N has complex roots, which give a "complex pseudo-solution" that survives until large configurations become inconsistent. For C = 2 the NS degree seems to stay at 6–7 (heuristic, q ≤ 9), because configurations of five or six arc points already conflict. The growth for C = 3 is **heuristic**: two data points, but both well above SoS degree ≤ 4. In PG(2,5) the largest set with no 4 collinear points has 11 points, so 10 is close to the trivial scale.

### T3 (solid): the "plane of order 0" dual. F_p-NS (the plane's own field) needs degree ≥ 2C

Let r be a prime with q ≡ 0 (mod r) and C(q+1, j) ≡ 0 (mod r) for 2 ≤ j ≤ C. This holds for q = p, C ≤ p−1, and for q = 3^h, r = 3, C < q. Define

  E[∅] = 1, E[W] = 1 if W is collinear and 1 ≤ |W| ≤ C, E[W] = 0 otherwise.

Then E is a dual for every D ≤ 2C − 1. Proof:
* U = ∅: Σ_{j≤C} (−1)^j C(q+1,j) ≡ 1 − 1 = 0.
* U = {u}, u ∉ L: E[u] − (q+1)·1 ≡ 0, because every larger U∪J is non-collinear.
* U collinear on a line m, |U| = t with 2 ≤ t ≤ C−1, U ∩ L = ∅: only J = ∅ and J = {m∩L} contribute, giving 1 − 1 = 0.
* L ∩ U ≠ ∅: the terms cancel in pairs J ↔ J △ {u₀}. The unpaired terms have C+1 collinear points, so they vanish.
* U not collinear: every term is 0.

The construction fails exactly at |U| = C (the term J = {m∩L} becomes C+1 collinear points).
`scripts/order0_dual.py` verifies this for (q, r) = (5,5), (7,7), (11,11), (9,3), C = 2, 3, 4, at all lines.

Hence every F_p-refutation of the PG(2,p) instance, and every F_3-refutation of the PG(2,3^h) instance, has degree ≥ 2C. Both lower bounds come from the same dual. Interpretation: modulo char(F_q), the low-degree counting coefficients of PG(2,q) are those of q = 0 (N ≡ 1, a line has "one point"). In that degenerate plane, "S = the point" is a (1..1)-set. Using the plane's own field as coefficient field (the lens's suggestion, x^p = x) therefore cannot separate p from 3^h at low degree: both sit in the residue class q ≡ 0 of their own characteristic.

### T4 (solid): Frobenius moment certificates are residue-class objects

Over F_r, k = Σ x_i satisfies k^r = k identically (Frobenius on a sum of idempotents), so every symmetric global quantity is "integral mod r". For C = 2: Σ_L B_L = Q_q(k) := k(k−1)/2 − (q+1)k + N. If Q_q has no root in F_r, then 1 = a(k)Q_q(k) + b(k)(k^r−k) is an F_r-refutation of degree ≤ r+1.
Root-freeness depends only on q mod r (discriminant 2 − (2q−1)², a non-square mod r). At q = 5, r = 3 this predicts degree ≤ 4, and the exact Singer computation gives exactly 4 (T2 table; confirmed independently in review), below the Q value 6. Classes (`scripts/frob_c2.py`): r = 3: q ≡ 2; r = 5: q ≡ 2, 3, 4; r = 7: q ≡ 3, 5; r = 11: q ≡ 3, 4, 6, 8, 9; r = 13: q ≡ 2, 4, 6, 7, 8, 10, 12.
This is the first concrete instance of a proof system whose low-degree certificates are uniform on an arithmetic progression of q and say nothing outside it. For C = 2 it is sound everywhere, because C = 2 is unsatisfiable for every q.

### T5 (solid modulo the polynomial-type range): transfer theorems for uniform certificates

Call a certificate family *uniform of type-degree D* if it is PGL-symmetric with coefficients given by fixed elements of Z[q] (or Q(q)), indexed by combinatorial (matroid) types of ≤ D points, in a range where all relative realisation counts are integer polynomials in q (≤ 6 points: W19 Prop 2; 7 points: only the char-2 Fano issue).

(a) Over R (SoS/SA) or Q (NS): if the family is valid for infinitely many primes, it is valid for all large q, including 3^h. So it is impossible for C ≥ 4. This is W19-charfilter-barrier; for NS the step is a rank argument over Q(q) instead of Tarski–Seidenberg.

(b) Over F_p (the coefficient field changes with p; the coefficients P_j ∈ Z[q] are assumed p-integral, i.e. integer polynomials or with denominators prime to p): validity at q = p means the integer identities P_j(p) ≡ 0 (mod p), i.e. P_j(0) ≡ 0 (mod p), for infinitely many p. Hence P_j(0) = 0, hence the identity holds at q = 3^h over F_3. So it is impossible for C ≥ 4. Together with T3: F_p certificates are not just non-uniform, they need degree ≥ 2C in any case.

(c) Over a *fixed* F_r: validity depends only on q mod r. A uniform F_r-family valid for primes p ≡ a (mod r) is valid at every plane order q' ≡ a (mod r) in the type range, so it is impossible whenever some q' ≡ a has a (1..C)-set. For C = 4 the sat orders 3^h fill the subgroup ⟨3⟩ ⊂ F_r^×, and 2, 4, 5, 7, 8, 11, 16 add more classes (c = 3 at q = 2, 4 and c(PG(2,8)) = 4, README; q = 2 is degenerate since C ≥ q+1, but ≤ 6-point counts are polynomials that vanish correctly there, and q = 8 closes class 8 without any degeneracy). Corrected in review:
* r = 3, 5, 7: every class is closed.
* r = 11: only the classes q ≡ **6, 10** stay open. Classes 2 (q = 2) and 8 (q = 8) are closed, so p = 13 ≡ 2 (mod 11) is **not** in an open class. The first prime in an open class mod 11 is p = 17 ≡ 6, where c(17) ∈ {4, 5} is itself open.
* r = 13: the classes **0, 6, 10, 12** stay open (2, 4, 8 are closed by q = 2, 4, 8). Class 0 contains p = 13, but there F_13 is the plane's own field, the T3 / T5(b) order-0 regime, not a fresh niche.

These open progressions are the only places where a bounded-type uniform F_r-certificate for C = 4 is not already excluded by known examples. This is the precise form of "a proof system with uniform degree that is unsound for 3^r": fixed auxiliary characteristic r, restricted to a progression of p disjoint from ⟨3⟩ mod r.

### Test of the hypothesis on the smallest case (corrected in review: data point, not a refutation)

**Uniform Low-Degree Certificate Hypothesis ULDC(X; C, D, 𝒫).** For every prime p ∈ 𝒫 the (1..C)-instance of PG(2,p) has an X-refutation of degree ≤ D, where 𝒫 is an infinite set of primes (for X = F_r-NS, a residue class mod r containing no order of a plane with a (1..C)-set).

Original test: C = 3, r = 3, class q ≡ 2 (mod 3), first member q = 5. Result: no F_3-refutation of degree ≤ 9 (a PGL-symmetric dual exists, which is a valid certificate of non-existence of a refutation in any characteristic), against SoS degree ≤ 4 and Q degree 10; with r = 2 the same (≥ 10).

Correction (review): the premise is false. C = 3 is satisfiable at q = 2, 3, 4 (c(PG(2,2)) = 3, README), so every class mod 3 and mod 2 contains a sat order (q ≡ 2 mod 3 contains q = 2; q ≡ 1 mod 2 contains q = 3). The F_3 bound ≥ 10 at q = 5 is therefore only a **data point** (F_3-NS degree ≥ 10 at C = 3, q = 5), not a test of ULDC, and in any case a degree bound at one prime can refute ULDC only for that specific D ≤ 9.

Corrected first test (judge, from the T2 data): with r = 7 the C = 3-sat orders 2, 3, 4 close only the classes 2, 3, 4 mod 7, and C = 3 is satisfiable only for q ≤ 4, so the class q ≡ 5 (mod 7) is genuinely free of examples; q = 5 is its first member. The F_7-NS degree at q = 5 is exactly 10 (7 ∤ |PGL(3,5)|, so the symmetric system is exact), the same as over Q. So the open residue class gives no cheap certificate there: a real counterexample to "cheap certificate per residue class" at C = 3, D ≤ 9. Growth beyond q = 5 is heuristic (Q already needs ≥ 11 at q = 7).

## 2. What this says about the shape of a NO proof

1. Nullstellensatz (NS over Q, over a fixed F_r, or over F_p) has degrees that grow with q already for C = 3 (q = 5: 10; q = 7: ≥ 11 over Q), where SoS degree ≤ 4 suffices. **Heuristic, restricted to NS:** positivity looks essential, i.e. a NO proof seems to need an inequality step, and NS-type algebraic-identity steps alone at bounded degree look too weak. Polynomial calculus was not measured (PC can be far below NS), and the C = 3 growth rests on two data points. This is consistent with W26/W31 ("mod-p counting blind beyond C = 2").
2. Positivity combined with uniform bounded types is killed by Tarski transfer to 3^h (W19). Using F_p as coefficient field does not help: T3 and T5(b) show it is the "q ≡ 0" class shared with 3^h, with an explicit order-0 dual.
3. What remains (beyond the known W19 escapes):
   * (i) SoS/SA whose degree grows with p, but at the window centre (|S| ≈ 2p..Cp) only through orbit-level, cross-ratio-dependent data. The non-polynomial arc counts (9-arcs quasipolynomial per Iampolskaia–Skorobogatov–Sorokin 1995, cited in arXiv:1612.05246; larger counts not checked here) are the first place where counts at p and at 3^h differ in more than residue class.
   * (ii) Hybrid certificates: positivity plus Frobenius integrality mod a fixed r, on progressions p ≡ a (mod r) with no known C-sat order (T5c). For C = 4 that means r = 11 (a ∈ {6, 10}) or r = 13 (a ∈ {0, 6, 10, 12}; class 0 is the T3 regime at p = 13).

   Neither is tested here beyond C ≤ 3, q ≤ 7.

## 3. ROUTE TO PROOF: no

The lens gives precise negative structure: T3's degree ≥ 2C order-0 dual, NS degree growth even for C = 3, and transfer (b) for F_p. It also isolates one niche, (ii) hybrid positivity + Frobenius-mod-r certificates on progressions with no known sat order (C = 4: {6, 10} mod 11, {0, 6, 10, 12} mod 13). Its first prime test is p = 17 ≡ 6 (mod 11), conditional on c(17) = 5, which is unknown; p = 13 is not a test case. Nothing here produces a certificate for C = 4, and the smallest genuine analogue (C = 3, class 5 mod 7, q = 5) gives NS degree 10 over F_7, the same as over Q: no algebraic shortcut. The output is a sharpened barrier map, not a route.

## 4. Not done (budget, ≤ 1 core)

* PC degree. Only NS was measured. PC ≤ NS, and the order-0 dual does not automatically give a PC lower bound (it would need an R-operator).
* C = 4 at q = 13 (183 points; degree ≥ 8 needed by T3 over F_13). Restricted (group-invariant) and (0,1,4) instances.
* Resolution/DRAT comparison.
* F_11-hybrid certificates at p = 17 (open class 6 mod 11; c(17) unknown). (The original target p = 13 ≡ 2 mod 11 is in a closed class.)

## 5. Files

* `scripts/plane.py`: PG(2,q) for prime powers, exact PGL(3,q) canonical forms of small point sets (frames; degenerate line+point case). Self-test: `python3 plane.py`.
* `scripts/ns_sym.py q C Dmax mods [Dmin]`: PGL-symmetric NS dual feasibility (exact over Q via two large primes; dual existence conclusive in any characteristic).
* `scripts/ns_singer.py q C D r1,r2,..`: Singer-symmetrised NS dual (exact for r ∤ q²+q+1), random-projection rank.
* `scripts/sos_c3.py`: T1 identities, q = 4, 5, 7, 9, 27.
* `scripts/order0_dual.py`: T3 verification.
* `scripts/frob_c2.py`: T4 residue classes and the open C = 4 classes of T5c (known sat set corrected in review to 3^h ∪ {2, 4, 5, 7, 8, 11, 16}).
* `out_q7_C3_D10.log`: the q = 7, C = 3, D = 10 run (306 s).

Total compute about 12 CPU-minutes at nice 19.

## 6. TRIED_LOG entry draft

### W35-proofcomplexity — Nullstellensatz degrees, the order-0 dual, residue-class (Frobenius) certificates
- **Wave / dir:** wave 35, 2026-12-12_wave35_proofcomplexity (plane.py, ns_sym.py, ns_singer.py, sos_c3.py, order0_dual.py, frob_c2.py)
- **Direction:** NO (proof-system lower bounds / shape of a proof)
- **Method & exact parameters:**
  - Encoding: A-axioms x_T = 0 (C+1 collinear) and B_L = Σ_{|J|≤C}(−1)^{|J|}x_J. NS degree decided via the dual: PGL-symmetric over Q (and F_r, where only dual existence is conclusive), and Singer-symmetric (exact for r ∤ N).
  - Explicit SoS identity of degree ≤ 4 for C = 3 (δ_q = (3q²−12q−4)/4; the repo's variance argument).
  - Order-0 dual for q ≡ 0 mod r.
  - Frobenius k^r = k certificates.
- **Outcome:**
  - SOLID, KNOWN (README/ENCODING.md §2, W12-radon P4): C = 3 has a uniform SoS refutation of degree ≤ 4 for q ≥ 5 (fails at q = 4 as it must); C = 2 has degree 2.
  - SOLID: NS_Q degree for C = 2 is 6, 7, 6, 7, 7, 7 at q = 3, 4, 5, 7, 8, 9. For C = 3: 10 at q = 5 (also F_7), ≥ 11 at q = 7; at q = 5, F_2 and F_3 ≥ 10 and F_5 ≥ 7. At q = 5, C = 2: F_3 4, F_5 5, F_2 6.
  - SOLID: order-0 dual, i.e. any F_p-refutation for PG(2,p) and any F_3-refutation for PG(2,3^h) has degree ≥ 2C.
  - SOLID: uniform polynomial-type certificates over F_p transfer to 3^h over F_3 (P(0) = 0, p-integral coefficients). Over a fixed F_r they depend only on q mod r; for C = 4 the only open progressions are a ∉ ⟨3⟩ ∪ {2, 4, 5, 7, 8, 11, 16} mod r (corrected in review: r = 11: {6, 10}; r = 13: {0, 6, 10, 12}). p = 13 ≡ 2 (mod 11) is closed; first prime in an open class mod 11 is p = 17 (c(17) unknown); class 0 mod 13 is the order-0 regime.
  - DATA (not a ULDC test): F_3-NS degree ≥ 10 at C = 3, q = 5. The original test premise was false (C = 3 is sat at q = 2, 3, 4, so every class mod 2 and mod 3 is closed). Corrected first test: class 5 mod 7 (C = 3 sat only for q ≤ 4), q = 5: F_7-NS degree 10, same as Q, so no cheap residue-class certificate there.
  - HEURISTIC: NS degree for C = 3 grows with q; "positivity is essential" (NS only; PC not measured).
- **Why it stopped:** NS needs degree growing with q even where SoS degree ≤ 4 suffices (heuristically, positivity is essential; PC not measured). Positivity with uniform types is W19. The plane's field F_p is the "q ≡ 0" class shared with 3^h. No certificate for C = 4.
- **Untried variants:**
  - Hybrid SoS + Frobenius-mod-r certificates on p ≡ a (mod r) with a in an open class (r = 11: {6, 10}; r = 13: {0, 6, 10, 12}); first prime test p = 17 ≡ 6 (mod 11), conditional on c(17) = 5 (unknown).
  - PC degree (R-operator) and resolution width versus the repo's q = 13 DRAT proofs.
  - NS degree for C = 3 at q = 8, 11 to settle growth.
  - Orbit-level SoS at q ≥ 9-arc scale.
