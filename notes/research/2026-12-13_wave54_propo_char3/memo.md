# Wave 54: Prop O without bijective centres, and the smooth essential-cubic lemma in characteristic 3

Status: research memo, reviewed (review.md); SOLID as a barrier refinement (Prop O_gen, Fact B3, Lemma T3, smooth Ess fails in char 3 for C ≥ 7), not a route to proof. Review edits 1–5 applied (proof condition, census wording + Weierstrass caveat, BARRIERS rows, Blokhuis–Brouwer citation, gfq.py note). Follow-up: deepen.md (reviewed in review_deepen.md).

Coordinate convention (review_deepen): the scripts write points as (w:x:y), so "(0:1:0)" here is the horizontal direction, (1:0:0) in standard (x:y:z) coordinates; it is not on the curve.

**Lens.** W52 proved Prop O: a point with k tangents becomes k essential points of a cubic, at cost +3 in C. It needs a *bijective centre*: a point O off the cubic E such that every line through O meets E(F_q) in exactly one point. W52 had such centres only for the Fermat cubic with q ≡ 2 mod 3, or for singular cubics. It recorded three things as open:
- characteristic 3 ("no smooth cubic has a bijective centre at q = 27, 81"; BARRIERS row "Smooth essential-cubic lemma Ess …": "Char 3 is open");
- class U1 (large tangent degree with q ≢ 2 mod 3);
- whether smooth Ess fails at q = 3^odd.

This memo does three things:
- generalises Prop O to arbitrary centres;
- applies it to S_A (x³ and x⁹) at q = 27, 81, 243 (and 9, 729) on supersingular j = 0 and on ordinary smooth cubics;
- decides the char-3 question.

**Verdict (short).**
1. **Prop O_gen (solid).** Any centre O ∉ E works. The cost is +3 when the tangent images can avoid the lines through O that miss E(F_q), and at most +5 in general: a conic through O repairs the missing lines with ≤ 2 extra points per line. The yield is the number of tangent images that are E-unisecants. Some centre has a₁(O) ≥ q/2 − O(√q) unisecants (Lemma U, group law + averaging), so the yield is ≥ k(1/2 − O(q^{−1/2})) on **every** smooth cubic over **every** F_q. "k-to-1" (Galois-type, fibres 0 or 3) centres are useless (a₁ ≤ 3). The relevant invariants are a₁(O) (yield) and a₀(O) (cost).
2. **Smooth cubics with a bijective centre exist in characteristic 3 for every q = 3^r (solid, elementary).** E: y² = x³ + a₄x + a₆ with −a₄ a non-square. Then x ↦ x³ + a₄x is an F₃-linear bijection, so the x-direction (0:1:0) is a bijective centre. E is smooth and supersingular, with j = 0 and |E(F_q)| = q + 1.
   - W52's statement "no smooth cubic has a bijective centre in char 3 at q = 27, 81" is **refuted**. It came from sampling 3 random cubics; j = 0 has probability ≈ 1/q.
   - Census over all off-curve points: exactly 1 bijective centre for the sampled curves of this type at q = 9, 27, 81; 0 among the 2–4 sampled curves per q with j = 0 and −a₄ a square, and 0 among the 2–4 sampled ordinary curves (min a₀ = 2–6 at q = 27, 18–20 at q = 81). The review's exhaustive check over **all** smooth Weierstrass models y² = x³ + a₂x² + a₄x + a₆ at q = 9 (648 curves) and q = 27 (18954 curves) gives: bijective centre ⇔ a₂ = 0 and −a₄ a non-square, and then exactly one centre, (0:1:0). Caveat: a smooth plane cubic without a rational flex is not a Weierstrass model; this can only happen for ordinary curves with rational 3-torsion structure, so "none for ordinary curves" is exhaustive only over Weierstrass models (the general statement rests on the cited monodromy argument below).
3. **Smooth Ess fails in characteristic 3 (solid). Answer to the lens: yes, at q = 3^odd and at q = 3^even.**
   - Theorem C3E: for every r ≥ 2 there is a (1..7)-set in PG(2,3^r) containing q/3 points of a smooth (supersingular) cubic, each on exactly one tangent; every minimal subset keeps them essential.
   - The input is Lemma T3: in the char-3 two-graph every point other than the origin and P∞ has exactly q/3 tangents (proved; checked at q = 9..729).
   - With x⁹ at q = 81, 729 (Q = 9, cap 10) the origin has 1 + 6(q−1)/8 tangents, which gives (1..13)-sets with 0.75q such points.
   - For **every** smooth cubic over F_{3^r}, ordinary ones included, Prop O_gen gives (1..9)-sets with ≥ (1/6 − o(1))q such points. Measured: 0.18–0.21q at q = 243, 729 before pruning.
4. **Corollary BB′ (solid, all q, all smooth cubics).**
   - Statement: Ess(C+5, δ) on any smooth cubic implies that every (1..C)-set in PG(2,q) has size ≥ (2 − 2δ)q − O(√q).
   - This removes W52's restriction q ≡ 2 mod 3, so class U1 (small, tangent-heavy sets) is reduced at every q, primes p ≡ 1 mod 3 included.
   - It is checked on 26 stored prime witnesses with p ≡ 1 mod 3, p = 13..199. Example: the 2p−7 witness (19, 6, 31) gives 8 points with exactly one tangent at cap 8.
5. **Consequence for NO proofs (solid).** A proof of smooth Ess(C) must use something false in these cases:
   - every q = 3^r (r ≥ 2) once C ≥ 7;
   - every q = p^r (p ≥ 5, r ≥ 2) once C ≥ p + 6;
   - (W52) once C ≥ p + 4 when q ≡ 2 mod 3.

   So it must use primality / no proper subfield / p > C − 4, exactly as in W52. Characteristic 3 fits this pattern: it fails from C = p + 4 = 7. The general-p failure C ≥ p + 6 is weaker and implied by the condition. (An earlier draft said "char > C − 6"; that is wrong, since char 3 with C = 7, 8 and q = 5^odd with C = p + 4, p + 5 violate it.) Characteristic 3 is no longer "open"; it is a counterexample regime like char 5. Nothing here touches primes in the window C < p.

ROUTE TO PROOF: no. Generalised Prop O makes smooth Ess fail in every non-prime field of odd characteristic once C ≥ p+6 (C ≥ 7 = p+4 in char 3); the proof condition stays "primality / no proper subfield / p > C − 4". The only new reduction (Cor BB′) is about sets of size < 2q, below the critical window. The "bounded loads ⇒ structure" step for prime YES families is untouched.

## 0. Definitions (as in W52)

- A **(1..C)-set** meets every line in 1..C points. A **tangent** of S is a line L with |L ∩ S| = 1. k_t is the number of tangents through t ∈ S. A point t is **essential** iff k_t ≥ 1.
- An **E-unisecant** is a line L with |L ∩ E(F_q)| = 1.
- **Ess(C, δ)** (for a curve class): for q ≥ q₀, no minimal (1..C)-set has ≥ δq essential points on one cubic of the class.
- **Ess_K**: the same, counting only points with ≤ K tangents.
- **Profile of a centre.** For O ∉ E, a_j(O) is the number of lines through O meeting E(F_q) in exactly j points (j = 0..3). So Σ_j a_j = q + 1 and Σ_j j·a_j = n := |E(F_q)|.
- O is a **bijective centre** iff a₁(O) = q + 1.

## 1. Prop O_gen (solid)

**Prop O_gen.** Let T be a (1..C)-set in PG(2,q), t ∈ T with tangent set M_t, k = |M_t| ≤ q. Let E be a plane cubic, O ∉ E(F_q), and let g ∈ PGL(3,q) satisfy gt = O. Put A_j = {M ∈ M_t : |gM ∩ E(F_q)| = j}.
- **(a) No repair.** If A₀ = ∅, then S' = (gT \ {O}) ∪ E(F_q) is a (1..C+3)-set.
- **(b) Repair.** In general, choose a nondegenerate conic Γ through O whose tangent at O is not in gM_t. Let R contain, for each M ∈ A₀, the point of Γ ∩ gM other than O. Then S' = (gT \ {O}) ∪ E(F_q) ∪ R is a (1..C+3+min(|A₀|,2))-set.
- **(c) Yield.** In both cases S' contains |A₁| points of E(F_q), each on **exactly one** tangent of S'. Every minimal blocking subset of S' contains all of them as essential points.
- **(d) Choice of g.**
  - g can be precomposed with any element of Stab(O), which acts on the pencil at O as PGL(2,q) (sharply 3-transitive). So if a₀(O) ≤ min(3, q+1−k), some g has A₀ = ∅ and the cost is +3.
  - For g uniform in the coset, E|A₁| = k·a₁(O)/(q+1). So some g has |A₁| ≥ k·a₁(O)/(q+1).

*Proof.*
- **Blocking.** A line through O that is not in gM_t contains a point of gT \ {O}. A line in gA₁ ∪ gA₂ ∪ gA₃ meets E(F_q). A line in gA₀ contains its repair point. A line not through O contains a point of gT, and that point is not O.
- **Loads.**
  - A line through O has load ≤ (C − 1) + 3 + 1: at most one R point, because two lines through O meet only in O.
  - Any other line has load ≤ C + 3 + |L ∩ R| ≤ C + 3 + min(|A₀|, 2), since a line meets a conic in at most 2 points.
- **Yield.** Let M ∈ A₁ and e_M its point of E.
  - gM ∩ gT = {O} and gM ∩ E(F_q) = {e_M}.
  - gM contains no R point: R points lie on other lines through O, and those meet gM only in O.
  - So gM ∩ S' = {e_M}. The e_M are distinct, because the lines through O are disjoint off O.
  - Every other line through e_M misses O, so it contains a point of gT \ {O}. Hence e_M has exactly one tangent.
- **Minimal subsets.** Deleting points never removes a point whose tangent has load 1 (W52 Lemma 0(c)).
- **Part (d).** Transitivity of PGL(2,q) on the pencil gives the expectation. For a₀ ≤ 3 ≤ q+1−k, 3-transitivity maps three non-tangent lines of t onto the (≤ 3) missing lines. ∎

**Remarks.**
- The W52 Prop O is the case a₁(O) = q + 1.
- The lens's "centres where every line meets the cubic in ≤ k points" is vacuous for cubics, since every line meets E in ≤ 3 points. The usable parameters are a₁ (yield) and a₀ (cost).
- **k-to-1 centres are useless.** A Galois-type centre with fibres of size 0 or 3 has a₁ ≤ 3 (only ramified lines). Examples:
  - the Fermat outer Galois points at q ≡ 1 mod 3;
  - the j = 0 curve with −a₄ a square at O = (0:1:0), where a₁ = 1 and a₀ = 2q/3 (`centres3.txt`).
- The construction works with any point set D in place of E(F_q). The cost is then +max_L|L ∩ D| (+2 for repair), and the yield is the number of tangent images meeting D once. With a conic through O as D one gets the trivial "conic Ess fails everywhere".

**Lemma U (solid; the group-law count is W52 Prop F step 1).** Let E be a smooth plane cubic over F_q with n = |E(F_q)| ≥ 1. Then the mean of a₁(O) over O ∉ E is ≥ nq(q + 1 − (n+4)/2)/(q² + q + 1 − n) = q/2 − O(√q). In particular some O has a₁(O) ≥ q/2 − O(√q).

*Proof.*
- Fix e ∈ E(F_q). A line through e that contains another rational point determines an unordered pair {a, b} ⊂ E(F_q) with a + b = κ − e. Here κ is the collinearity constant of the group law, and the tangent at e corresponds to a = e.
- So at most (n + 4)/2 lines through e are not unisecants. The number of unisecants is U ≥ n(q + 1 − (n+4)/2).
- Double counting gives Σ_{O∉E} a₁(O) = U·q.
- Divide by q² + q + 1 − n and use Hasse (n = q + 1 + O(√q)). ∎

Data (`centres3.txt`, `propo_general.txt`): the mean a₁/(q+1) is 0.494–0.511 at q = 9..729 (char 3) and 0.48–0.50 at q = 25, 49, 625. For curves without a bijective centre the max a₁/(q+1) is 0.56–0.75.

**Theorem E′ (solid, any characteristic, any smooth cubic).** Let T be a (1..C)-set with a point of k tangents, and E a smooth cubic over F_q. Then some (1..C+5)-set S' ⊇ E(F_q) has ≥ k(1/2 − O(q^{−1/2})) points of E(F_q), each on exactly one tangent, and they stay essential in every minimal subset. *Proof:* Lemma U, then Prop O_gen (b)–(d). ∎

**Corollary BB′ (solid; A. Blokhuis, A. E. Brouwer, "Blocking sets in Desarguesian projective planes", Bull. London Math. Soc. 18 (1986) 132–134. Earlier waves cited this via arXiv 1508.06020, which is Bishnoi–Clark–Potukuchi–Schmitt, "On zeros of a polynomial in a finite grid", a later re-proof of results of this kind).**
- Suppose a (1..C)-set has size ≤ 2q − s. A minimal blocking subset is still a (1..C)-set of size ≤ 2q − s, and by Blokhuis–Brouwer each of its points has ≥ s + 1 tangents.
- Theorem E′ then gives a minimal (1..C+5)-set with ≥ (s+1)(1/2 − O(q^{−1/2})) essential points on any prescribed smooth cubic.
- Hence Ess(C+5, δ) on one smooth cubic per q implies |T| ≥ (2 − 2δ)q − O(√q) for all (1..C)-sets T.
- This holds for every q, with no condition q ≡ 2 mod 3. It reduces W52's class U1, but only in the small-set regime (|T| < 2q), which is below the critical window.

## 2. Bijective centres on smooth cubics in characteristic 3 (solid)

**Fact B3.** Let q = 3^r, a₄ ∈ F_q with −a₄ a non-square, a₆ ∈ F_q, and E: w y² = x³ + a₄ x w² + a₆ w³ in coordinates (w : x : y). Then:
- E is smooth;
- j(E) = 0 and E is supersingular;
- |E(F_q)| = q + 1;
- O = (0:1:0) is a bijective centre.

*Proof.*
- In odd characteristic, y² = h(x) is smooth iff h is squarefree. Here h' = a₄ ≠ 0 is constant, so h is squarefree.
- In characteristic 3, j = 0 iff a₂ = 0, and that is the supersingular case.
- O ∉ E: substituting w = y = 0 gives x³ = 0, which forces x = 0, but O has x = 1.
- The lines through O are y = c·w and w = 0. On y = c (affine) the equation reads x³ + a₄x = c² − a₆. The map x ↦ x³ + a₄x is F₃-linear with kernel {0} ∪ {x : x² = −a₄} = {0}, so it is a bijection of F_q and there is exactly one point.
- The line w = 0 meets E only at (0:0:1), since x³ = 0 there.
- So each of the q + 1 lines through O meets E(F_q) exactly once, and n = q + 1. ∎

This is the smooth analogue of the cuspidal mechanism x³ − mx of W52 §5. The permutation polynomial x³ − ax with a a non-square is classical (Dickson's list of normalised permutation polynomials of degree 3). The projection from O is a wild C₃ cover whose Frobenius coset consists of transpositions. Geometrically O is a (wild) outer Galois point; on that see Fukasawa and Hayashi–Ito–Nakajima–Shimahara (arXiv 2509.20945), abstracts read only.

**Why only j = 0 (cited, not re-verified; data consistent).**
- A bijective centre forces geometric monodromy C₃. Otherwise S₃ monodromy plus Chebotarev gives ≈ (q+1)/3 empty fibres.
- So O would be an outer Galois point, i.e. E would have an order-3 automorphism with quotient P¹. That needs j = 0.
- In characteristic 3, j = 0 means supersingular. So ordinary cubics in characteristic 3 have no bijective centres for large q, and they need the repair of §1.

**Census** (`centres3.py`, all off-curve points at q ≤ 81, a sample of 2500 at q = 243; only 1–4 sampled curves per type and q, see the review for the exhaustive Weierstrass census at q = 9, 27 and the 3-torsion caveat in verdict 2):

| q | curve | #bijective | min a₀ | mean a₁/(q+1) |
|---|---|---|---|---|
| 9 | j = 0, −a₄ non-square (2 curves) | 1 | 0 | 0.511 |
| 9 | j = 0, −a₄ square | 0 | 3 | 0.461 |
| 9 | ordinary (3) | 0 | 0–4 | 0.39–0.45 |
| 27 | j = 0, −a₄ non-square (2) | **1** (all off-curve O) | 0 | 0.501 |
| 27 | j = 0, −a₄ square (2) | 0 | 6, 9 | 0.45–0.50 |
| 27 | ordinary (4) | 0 | 2–6 | 0.46–0.50 |
| 81 | j = 0, −a₄ non-square (2) | **1** (all off-curve O) | 0 | 0.500 |
| 81 | j = 0, −a₄ square (2) | 0 | 15 | 0.494 |
| 81 | ordinary (3) | 0 | 18–20 | 0.495–0.500 |
| 243 | j = 0, −a₄ non-square | ≥ 1 (O = (0:1:0)) | 0 | 0.499 |
| 243 | other (3) | 0 in sample | 57–72 | 0.494–0.500 |

The q = 9 ordinary curves with a₀ = 0 at some O have n > q + 1, so those centres are not bijective.

**Refuted:** W52 §5 / BARRIERS row "Smooth essential-cubic lemma Ess …", the sentence "No smooth cubic has a bijective centre in characteristic 3 at q = 27, 81 … Char 3 is open (Prop O has no bijective centre on smooth cubics there)". It was a sampling artefact: three random cubics were sampled per q, and j = 0 has density ≈ 1/q.

## 3. Tangent degrees of the S_A families in characteristic 3

Setup: T_σ = {(x, x^σ)} ∪ {(x, νx^σ)} ∪ {P∞}, where σ = 3^e, ν ∉ Im(x ↦ x^{σ−1}), and P∞ is the horizontal direction (as in `SA_family`).

**Lemma T3 (solid).** Let gcd(e, r) = 1, so that T_σ is a (1..4)-set (e = 1 is the char-3 two-graph). Then every point of T_σ other than the origin and P∞ has exactly q/3 tangents. The origin and P∞ have 1 tangent each.

*Proof.* Take t = (a, a^σ) with a ≠ 0; the second graph is symmetric (scale y by ν^{−1}).
- **Which slopes can give a tangent.**
  - The vertical line through t contains (a, νa^σ), so its load is 2.
  - The horizontal line contains P∞.
  - For a slope m in G = Im(x^{σ−1}) (the squares, of index gcd(3^e − 1, 3^r − 1) = 2), the map x^σ − mx has kernel of size 3, so the line meets the first graph in 3 points.
  - For m ∈ νG the first graph contributes only t. The line is a tangent iff a^σ − ma ∉ Im(νx^σ − mx) =: H_m.
- **Computing H_m.** Write m = ν s^{σ−1}; each m corresponds to two values ±s. Then H_m = ν s^σ·Im(u ↦ u^σ − u) = ν s^σ·ker Tr. The last equality holds because Tr(u^σ) = Tr(u) and the kernel of u^σ − u is F₃.
- **The tangent condition.** With u = a/s, the condition becomes Tr(u^σ/ν − u) ≠ 0, i.e. Tr((ν^{−1} − 1)u^σ) ≠ 0.
- **Counting.** As s runs over F_q^*, v = u^σ runs over F_q^*. Since ν ≠ 1, exactly q − q/3 values of v satisfy the condition, and halving for ±s gives q/3.
- **Origin.** The only tangent is the vertical line; the slopes in G and in νG give 3 points. P∞ has only the line at infinity. ∎

Checked (`propo_char3_r*.txt`): tangent-degree multiset {1², (q/3)^{2q−2}} at q = 9, 27, 81, 243, 729 for e = 1. The same holds for e = 2 at q = 27, 243, where x⁹ is not F₉-linear. At q = 27, coordinate swap maps graph(x⁹) to graph(x³), so the two families are projectively equivalent there. At q = 9 and e = 2, x⁹ = x and T is a union of lines; ignore those rows.

**Lemma SA0 at Q = 9 (W52 Lemma SA0, char 3).** For e = 2 with 2 | r (q = 81, 729: a genuine S_A with Q = 9, cap 10), the origin has 1 + (q−1)(Q−3)/(Q−1) = 1 + 3(q−1)/4 tangents. Checked: 61 at q = 81 and 547 at q = 729. All other points have 9 (q = 81) or 81 (q = 729) tangents.

## 4. Theorem C3E: smooth Ess fails in characteristic 3 (solid)

**Theorem C3E.** Let q = 3^r with r ≥ 2, ν a non-square, and E: y² = x³ − νx. Then:
- **(i)** PG(2,q) contains a (1..7)-set S' ⊇ E(F_q) with q/3 points of the smooth supersingular cubic E, each on exactly one tangent of S'. Every minimal blocking subset of S' is a (1..7)-set in which these q/3 points are essential.
- **(ii)** If 2 | r, the same holds with (1..13) in place of (1..7) and 1 + 3(q−1)/4 points.
- **(iii)** For every smooth cubic E over F_q (ordinary included), there is a (1..9)-set with ≥ (1/6 − o(1))q points of E(F_q), each on exactly one tangent, essential in every minimal subset.

*Proof.*
- (i): Fact B3 makes (0:1:0) a bijective centre of E. Lemma T3 gives t ∈ T₃ with q/3 tangents. Apply Prop O_gen (a) with A₀ = ∅.
- (ii): Use T₉ and its origin (Lemma SA0) instead.
- (iii): Theorem E′ with k = q/3. ∎

So **smooth Ess_1(7, 1/3 − o(1)) fails along q = 3^r**, for odd and for even r. Smooth Ess(9, 1/6 − o(1)) fails for every family of smooth cubics over F_{3^r}. In characteristic 3, smooth Ess at C ≤ 6 is open. Since c(PG(2,3^r)) = 4, it is vacuous at C ≤ 3, so the open range is C ∈ {4, 5, 6}.

**General odd characteristic (solid, corollary).** For p ≥ 5, r ≥ 2 and any smooth cubic over F_{p^r}, S_A with Q = p (cap p + 1, origin degree 1 + (q−1)(p−3)/(p−1)) and Theorem E′ give (1..p+6)-sets with ≥ (1/2 − o(1))(1 + (q−1)(p−3)/(p−1)) points of the cubic, each on exactly one tangent. When q ≡ 2 mod 3, W52 Theorem 5 gives C = p + 4 on the Fermat cubic. Checked at q = 25, 49, 625 (`propo_general.txt`):
- q = 625: k = 313, best centre a₁ = 347;
- yield 190 points with exactly one tangent (0.30q) at cap 11;
- every minimal subset tested keeps 228–230 E-points with one tangent.

## 5. Computations: essential counts, exactly-one counts, deletion orders

`propo_char3.py` (q = 9..729; T₃ = two-graph; T₉ = x⁹-family; t = a point of maximal tangent degree; best of 30 random g at q ≤ 81, 12 at q ≥ 243). "essE" counts all essential E-points; "ex1" counts those with exactly one tangent.

The six deletion orders: three random orders, non-E points first, E points first, and heaviest points first (largest load sum). A single greedy pass already gives a minimal set.

Assertion checked in every run: no Prop-O point loses essentiality.

**Bijective centre (supersingular, (0:1:0)):**

| q | T | k | S' cap | S': essE / ex1 | minimal sets (6 orders): size, cap, essE, ex1, Prop-O points still ex1 |
|---|---|---|---|---|---|
| 27 | T₃ | 9 | 7 | 12 / 9 | 61–62, cap 7, essE 12–13, ex1 8–10, 8–9 |
| 27 | T₉ (≅ T₃) | 9 | 7 | 12 / 9 | 62–65, cap 6 (5 orders) or 7, essE 12–17, ex1 9–10, 4–9 |
| 81 | T₃ | 27 | 7 | 29 / 27 | 187, cap 7, essE 29–30, ex1 26, 25–26 |
| 81 | T₉ (Q = 9) | 61 | 13 | 62 / 61 | 221–226, cap 13, essE 62–73, ex1 38–61, 32–61 |
| 243 | T₃ | 81 | 7 | 83 / 81 | 565, cap 7, essE 83–84, ex1 80, 79–80 |
| 243 | T₉ (≅ T₃-type) | 81 | 7 | 82 / 81 | 566, cap 7, essE 82, ex1 81, 81 |
| 729 | T₃ | 243 | 7 | 244 / 243 | 1700, cap 7, essE 244–245, ex1 243–244, 243 |
| 729 | T₉ (Q = 9) | 547 | 13 | 548 / 547 | 2004, cap 13, essE 548–549, ex1 547, 546–547 |

**No bijective centre (Prop O_gen with conic repair; centre = best a₁ in a sample of 150–400 points, plus one random centre):**

| q | T, k | curve | a(O) = (a₀,a₁,a₂,a₃) | n1 / n0 / \|R\| | S' cap | ex1 in S' | minimal sets: cap, essE, ex1 (range over 6 orders) |
|---|---|---|---|---|---|---|---|
| 81 | T₃, 27 | j = 0, −a₄ square | (26,52,0,4) | 21 / 6 / 6 | 8 | 21 (0.26q) | 7; 22; 20 |
| 81 | T₃, 27 | ordinary | (14,53,0,15) | 20 / 2 / 2 | 8 | 20 | 7–8; 27–28; 25–26 |
| 81 | T₃, 27 | ordinary, random O | (26,35,0,21) | 17 / 6 / 6 | 9 | 17 | 7; 23–24; 21–22 |
| 81 | T₉, 61 | ordinary | (21,57,0,4) | 45 / 13 / 13 | 15 | 45 (0.56q) | 15; 51–53; 33–40 |
| 243 | T₃, 81 | j = 0, −a₄ square | (77,141,2,24) | 52 / 23 / 23 | 9 | 52 (0.21q) | 8; 59; 57–58 |
| 243 | T₃, 81 | ordinary ×2 | (77,142,1,24), (72,138,0,34) | 52, 50 / 23, 22 | 9 | 52, 50 | 8–9; 60–61; 57–58 |
| 243 | T₃, 81 | ordinary, random O | (93,118,1,32) | 44 / 26 / 26 | 9 | 44 (0.18q) | 8–9; 56–59; 55–58 |
| 729 | T₃, 243 | ordinary ×2 | (225,402,3,100), (230,408,0,92) | 142, 141 / 64, 69 | 9 | 142, 141 (0.19q) | 8–9; 176–181; 173–180 |
| 729 | T₉, 547 | ordinary ×2 | (216,407,0,107), (207,402,0,121) | 316, 321 / 154, 144 | 15 | 316, 321 (0.43q) | 15; 394–406; 393–403 |

Observations (data):
- In the bijective case the Prop-O points almost always keep exactly one tangent after pruning. The exceptions are T₉ at q = 81 under random/non-E-first orders: there pruning adds tangents to up to 29 of the 61 Prop-O points, while they stay essential (as proved).
- In the repaired case the minimal sets contain **more** essential E-points than the Prop-O points (by 5–40). This is the union + pruning effect of W52, which in characteristic 3 does not collapse once Prop O is used. Compare W52 `char3.txt`: pure union + pruning gives 0 at q = 243.
- The ratio n1/k ≈ 0.58–0.65 equals a₁(O)/(q+1) plus a small selection gain from the best-of-g choice. It matches the expectation k·a₁/(q+1) of Prop O_gen (d).
- **Cap 6 (`cap6_try.py`).** Pruning the C3E set reaches a minimal set of cap 6 at q = 27 (53/160 prunings, with 10 points with exactly one tangent). It never does at q = 81 (0/100) or q = 243 (0/24). S' has 215–315 (q = 81) and ~3000 (q = 243) lines of load 7. A heuristic count says lines of load 4 in gT meeting E three times cannot be avoided for large q. So C = 7 is the natural limit of the method.

**Primes p ≡ 1 mod 3 (`prime_test.py`, 26 stored witnesses p = 13..199, one of them tangent-free, read-only).** Prop O_gen with a random smooth cubic and the best-a₁ centre:
- S' cap is C + 2 to C + 5 (median C + 3);
- n1 = 0.64–1.0 times k_max; ex1 in S' is 0.03p–0.48p, tracking k_max/p;
- the 2p−7 witness (19, 6, 31) gives 8 points with exactly one tangent at cap 8;
- p = 199 (k = 72) gives 48 (0.24p) at cap 12;
- one set (hesse p = 19, C = 7, 84 points) has no tangents at all, so Prop O is vacuous on it.

## 6. What this means

- **For the W52 barrier row.** "Char 3 is open" should read: smooth Ess fails in characteristic 3 for C ≥ 7 (Theorem C3E), via a supersingular j = 0 cubic with a bijective centre. In every odd characteristic it fails for C ≥ p + 6 (Theorem E′ + S_A). The condition a proof of Ess may use stays "primality / no proper subfield / p > C − 4" (W52); char 3 fails from C = p + 4 = 7, consistent with it. Characteristic 3 is a counterexample regime, not a special safe case.
- **Class U1 of W52 is reduced at every q (Cor BB′).** The reduction lives only in the regime |T| ≤ (2 − 2δ)q. The prime witnesses that matter for NO (|T| ≈ 2p..Cp, centre of the window) are untouched. Classes U2 and U3 (tangent degrees → ∞ but o(p); bounded tangent degree without free sets) remain the open "bounded loads ⇒ structure" problem.
- **The method's ceiling.** Prop O_gen converts tangent-heavy points of a known YES family into essential cubic points. It cannot say anything about hypothetical prime YES families, whose tangent structure is unknown. On the stored prime witnesses the yields are 0.03p–0.48p, as in W52.

## 7. Status

- **SOLID:**
  - Prop O_gen (a)–(d);
  - Lemma U;
  - Theorem E′ and Corollary BB′ (Blokhuis–Brouwer, Bull. LMS 18 (1986), cited);
  - Fact B3 (elementary);
  - Lemma T3 (all e with gcd(e, r) = 1);
  - Theorem C3E (i)–(iii);
  - the general-odd-characteristic corollary (C ≥ p + 6).
- **NUMERICAL:**
  - census of bijective centres (all off-curve points at q = 9, 27, 81, on sampled curves; the exhaustive Weierstrass-model census at q = 9, 27 is in review.md);
  - Prop O_gen runs at q = 9..729 with six deletion orders;
  - cap-6 attempt;
  - q = 25, 49, 625;
  - 26 prime witnesses.
- **CITED, NOT RE-VERIFIED:**
  - "bijective centre ⇒ outer Galois point ⇒ j = 0" (Chebotarev, Galois-point literature);
  - Blokhuis–Brouwer;
  - Dickson's classification of degree-3 permutation polynomials (only the elementary direction is used, and it is proved in Fact B3).
- **REFUTED:**
  - W52's "no smooth cubic has a bijective centre in characteristic 3 at q = 27, 81";
  - "Char 3 is open" for smooth Ess (it fails for C ≥ 7);
  - "Prop O-type reductions need q ≡ 2 mod 3" (conic repair costs only +2).
- **OPEN:**
  - smooth Ess in characteristic 3 for C ∈ {4, 5, 6};
  - whether a (1..C)-family with C < p + 4 has Θ(q) essential smooth-cubic points in large characteristic;
  - U2, U3.

**Novelty** (not found in the repo / literature read): Prop O_gen with conic repair, Lemma U in this averaged form, Theorem E′, Corollary BB′ for all q, Lemma T3 (exact q/3), Theorem C3E. Fact B3 is elementary and almost certainly classical (permutation polynomial x³ − ax; Galois points of supersingular cubics). The S_A families are W33 (probably classical: Boros, Bruen–Fisher, Illés–Szőnyi–Wettl).

## 8. Files and compute

`scripts/` (run from `scripts/`; Python 3 + numpy; repo read-only):

| script | output | content |
|---|---|---|
| `gfq.py` | – | GF(q), PG(2,q) tables (copied from wave 52, unchanged except for the docstring header line) |
| `w54.py` | – | toolkit: Weierstrass curves (char-3 smoothness test), S_A families, centre profiles, Prop O_gen with conic repair, pruning in given orders, essential / exactly-one counts |
| `centres3.py` | `out/centres3.txt` | bijective / near-bijective centre census in char 3 |
| `propo_char3.py r…` | `out/propo_char3_r{2,3,4,5,6}.txt` | Prop O_gen on T₃, T₉ at q = 3^r with SSbij, SSsq, ordinary curves; six deletion orders |
| `cap6_try.py` | `out/cap6_try.txt` | pruning towards cap 6 |
| `propo_general.py` | `out/propo_general.txt` | q = 25, 49, 625 |
| `prime_test.py` | `out/prime_test.txt` | 26 stored prime witnesses with p ≡ 1 mod 3 (reads the wave-52 inventory) |

Total compute is about 1 CPU-minute (1 core, nice 19). Outputs total 92 KB.

## 9. TRIED_LOG entry draft

### W54-propO-char3 — Prop O without bijective centres (conic repair, averaged unisecant centres) and the smooth essential-cubic lemma in characteristic 3
- **Wave / dir:** wave 54, `2026-12-13_wave54_propo_char3/` (memo.md; scripts/gfq.py, w54.py, centres3.py, propo_char3.py, cap6_try.py, propo_general.py, prime_test.py; out/*.txt)
- **Direction:** NO-lens (essential form of the cubic-proportion lemma, W49 Lemma M = Ess). This executes the W52 untried variants "smooth Ess in char 3" and "smooth-cubic reduction for p ≡ 1 mod 3"; it ends in a characteristic-3 counterexample plus a reduction valid for all q.
- **Method & exact parameters:**
  - Prop O_gen: move a high-tangent point t to any O ∉ E. Tangent images missing E(F_q) are repaired by one point each of a conic through O (+≤ 2 in C). The yield is the number of tangent images that are E-unisecants; best of 12–30 random g.
  - Lemma U: averaging the group-law unisecant count gives a centre with a₁ ≥ q/2 − O(√q).
  - Fact B3: y² = x³ + a₄x + a₆ in char 3 with −a₄ a non-square has (0:1:0) as a bijective centre.
  - Lemma T3: exact tangent degree q/3 in the char-3 two-graph (trace computation).
  - Census of centres over all off-curve points at q = 9, 27, 81 (sample at 243).
  - Prop O_gen on S_A with x³ and x⁹ at q = 9, 27, 81, 243, 729: supersingular j = 0 (bijective and non-bijective) and ordinary cubics, best-a₁ and random centres, six deletion orders.
  - Cap-6 pruning attempt; p ≥ 5 checks at q = 25, 49, 625; 26 stored prime witnesses with p ≡ 1 mod 3 (p ≤ 199).
  - About 1 CPU-min.
- **Outcome:**
  - SOLID: Prop O_gen, cost +3 if the tangent images avoid the E-missing lines (always possible when a₀(O) ≤ 3 and k ≤ q − 2), else ≤ +5. k-to-1 (Galois-type) centres are useless (a₁ ≤ 3).
  - SOLID: Lemma U; Theorem E′: every smooth cubic over every F_q gets ≥ k(1/2 − o(1)) points with exactly one tangent at cap C + 5.
  - SOLID: Corollary BB′: Ess(C+5, δ) ⇒ all (1..C)-sets have size ≥ (2 − 2δ)q − O(√q), for all q (W52's q ≡ 2 mod 3 removed; U1 reduced in the small-set regime only).
  - SOLID: Fact B3. Smooth supersingular j = 0 cubics with −a₄ a non-square have a bijective centre for every q = 3^r. Census: exactly 1 at q = 9, 27, 81 (all off-curve points, sampled curves); 0 among the 2–4 sampled −a₄-square and ordinary curves per q (min a₀ = 2–6 at q = 27, 18–20 at q = 81). Review: over all smooth Weierstrass models at q = 9, 27, bijective ⇔ a₂ = 0 and −a₄ non-square, exactly 1 centre each (caveat: non-Weierstrass smooth cubics, i.e. no rational flex, not covered).
  - REFUTED: W52's "no smooth cubic has a bijective centre in characteristic 3" (sampling artefact).
  - SOLID: Lemma T3 (every two-graph point except 2 has exactly q/3 tangents; q = 9..729 checked).
  - SOLID: Theorem C3E: (1..7)-sets in PG(2,3^r), r ≥ 2, with q/3 smooth-cubic points each on exactly one tangent (q = 27, 81, 243, 729: 9, 27, 81, 243). Also (1..13)-sets with 1 + 3(q−1)/4 such points at q = 81, 729 (61, 547), and (1..9)-sets with ≥ (1/6 − o(1))q on every smooth cubic (measured 0.18–0.27q at q = 81..729). So smooth Ess fails at q = 3^odd and 3^even for C ≥ 7.
  - SOLID: in odd characteristic p ≥ 5, smooth Ess fails on every q = p^r (r ≥ 2) for C ≥ p + 6 (q = 625: 190 points at cap 11).
  - DATA: Prop-O points keep exactly one tangent in minimal sets under most deletion orders; exceptions under random/non-E-first orders at Q = 9 (up to 29 of 61 points gain tangents but stay essential). Repaired runs end with more essential E-points than Prop-O points.
  - DATA: cap 6 reached by pruning only at q = 27.
  - DATA: prime witnesses p ≡ 1 mod 3 give 0.03p–0.48p points with exactly one tangent at cap C + 2..C + 5.
- **Why it stopped:**
  - Prop O_gen makes smooth Ess fail in every non-prime field of odd characteristic once C ≥ p + 6 (C ≥ 7 = p + 4 in char 3). So a proof of Ess must use primality / no proper subfield / p > C − 4, as in W52 (unchanged).
  - The new all-q reduction (Cor BB′) only concerns sets of size < 2q, below the critical window.
  - U2/U3 remain the "bounded loads ⇒ structure" gap.
- **Untried variants:**
  - smooth Ess in characteristic 3 at C = 4, 5, 6 (needs a construction other than Prop O, whose +3 is forced);
  - Prop O_gen with several cubics sharing a centre, to replace the conic repair (cost +3 per cubic, yield up to k(1 − 3^{−m}));
  - a proof that bijective centres of smooth cubics are exactly the F_q-rational outer Galois points with Frobenius acting by transpositions (classification over F_q);
  - effective form of Lemma U (exact distribution of a₁(O)).
