# Wave 52: the bounded-tangent lemma and the pruning reduction for essential points on a cubic

Status: research memo, reviewed (review.md); NO-GO as a route to proof, kept as a barrier refinement: Prop O and Prop F are solid but reduce Ess to NO only on classes no candidate YES family is known to occupy; the char-5 "Theorem 5" is correct but a corollary of the known W33 S_A family plus Prop O; U1–U3 remain the open "bounded loads ⇒ structure" problem. Review edits 1–10 applied.

**Lens.** W49 left one form of the cubic-proportion lemma unreduced: the minimal/essential form (W49 "Lemma M", renamed **Ess** here as the W49 review asked). It is NO-equivalent only under a pruning heuristic that needs a "bounded-tangent" property of hypothetical YES families. This memo tests that heuristic and tries to prove it:
- Can a (1..C)-set have Θ(p) points on one smooth cubic, each on O(1) tangent (load-1) lines?
- Can the reduction "Ess ⇒ NO" be proved?
- Does a counting proof of Ess through group-law collinear triples work for p prime or for p ≠ 3?

**Verdict (short).**
1. **The reduction is proved on two explicit classes of YES families (solid).**
   - Prop O: a point with k tangents becomes k essential cubic points at cost +3 in C. This uses a *bijective centre*: for q ≡ 2 mod 3, the three outer Galois points of the smooth Fermat cubic; for any q, the singular point of a singular cubic.
   - Prop F: a "3-free" set of βp points with ≤ 3 tangents each gives ≥ c·min(β, 1)·p essential points, for any q and any smooth cubic.
   - Corollary (q ≡ 2 mod 3, with Blokhuis–Brouwer): Ess(C+3, δ) on the Fermat cubic implies that every (1..C)-set has size ≥ (2−δ)q + 2. This bound lies below the 2p size window where (1..C)-sets live, so it reduces only small-size tangent-heavy families.
2. **The smooth essential lemma is false at q = 5^odd (solid; explicit; a corollary of known results).** This is a corollary of the W33 S_A family (W33-type1n) plus Prop O, and an instance of the W33-synthesis principle (key lemmas fail at PG(2,p^r) with p ≤ C−1) and BARRIERS row 24. Its contribution is to answer the W49 review's question about q = 5^r.
   - For q = p^r with p ≡ 2 mod 3, p ≥ 5 and r ≥ 3 odd, there is a (1..p+4)-set in PG(2,q) containing 1 + (q−1)(p−3)/(p−1) points of the smooth Fermat cubic, each on **exactly one** tangent line. A minimal subset keeps all of them essential.
   - For p = 5 this is a (1..9)-set with (q+1)/2 such points; computed at q = 125 (≥ 63 points with exactly one tangent; 64 essential Fermat points in one greedy minimal subset, 66 in the reviewer's other deletion order), at q = 512 (Q = 8, C = 12: 366 points, every one with exactly 1 tangent in the minimal set) and at q = 1331.
   - The input is the W33 two-graph family S_A, whose origin has Θ(q) tangents.
   - So any proof of the smooth form of Ess with C ≥ 9 must use a property failing at q = 5^odd with C ≥ 9, e.g. primality, absence of proper subfields, or p > C − 4. "p ≠ 3" is not enough, and group-law counting cannot see the difference (§6). Proofs assuming char > C are **not** ruled out (in Theorem 5 the cap C = p + 4 exceeds p).
3. **Data (all 92 stored-witness runs, p = 11..1229):**
   - Union + pruning gives ≥ 0.4p essential points on a smooth cubic in 64 runs and ≥ 0.15p in 82 runs. In the final minimal sets the essential cubic points have mean tangent degree 1.0–2.6, except p = 797 (one essential point, k = 30).
   - The yield falls roughly like (2/3)^k in the typical tangent degree k (a data fit to a handful of points, not a law): it is 0.03p at k ≈ 18–33 (p = 733, 797, 1229).
   - In characteristic 3 the two-graph has k ≈ q/3. Union + pruning with a smooth cubic collapses: 0.78q at q = 9, 0.01–0.04q at q = 81, 0 at q = 243.
   - No smooth cubic has a bijective centre in characteristic 3 at q = 27, 81 (q = 9 is a small-field exception, §5). The cuspidal cubic has (q+3)/2 near-bijective centres there, against ≤ 2 at primes.
4. **Not reduced (heuristic):**
   - (U1) tangent-heavy families when q ≢ 2 mod 3 (primes p ≡ 1 mod 3 and characteristic 3; the char-3 two-graph is in this class);
   - (U2) families whose tangent degrees all tend to infinity but stay o(p);
   - (U3) bounded-tangent families with a dense 2-secant graph. For these, pruning saturates at O(log p) deletions asymptotically (random-graph independence bound). This is invisible at the tested p ≤ 1229.

ROUTE TO PROOF: no. Ess is NO-equivalent on the reducible classes. Its smooth form is false at q = 5^odd with C ≥ 9, so a counting proof valid for all q with p ≠ 3 cannot exist; a proof must use a property failing there (primality, no proper subfield, or p > C − 4), and proofs assuming char > C are not excluded. The unreduced classes are the same "bounded loads ⇒ structure" gap as before.

## 0. Definitions

- A *(1..C)-set* S ⊂ PG(2,q) meets every line in 1..C points. A *tangent* of S is a line with |L ∩ S| = 1.
- k_t = number of tangents through t ∈ S. A point is *essential* iff k_t ≥ 1. S is *minimal* iff all its points are essential.
- For a cubic E, an *E-unisecant* is a line L with |L ∩ E(F_q)| = 1 as a set.
- **Ess(C, δ)** (for a curve class): for q ≥ q0, no minimal (1..C)-set has ≥ δq essential points on one cubic of the class.
- **Ess_K(C, δ)**: the same, where the counted points each lie on ≤ K tangents. Minimality is optional; any set contains a minimal subset that keeps essential points essential (W49 review, verdict 13).
- NO_C ⇒ Ess(C, δ) trivially. The *pruning reduction* is Ess(C+3, δ) ⇒ NO_C.

## 1. The inside-line lemma (solid, elementary)

**Lemma 0.** Let X be a (1..C)-set, E a plane cubic with point set E(F_q), and D ⊆ X \ E. Put S' = (X \ D) ∪ E(F_q).
- (a) S' is blocking iff every line L with ∅ ≠ L ∩ X ⊆ D meets E(F_q). Its loads are ≤ C + 3.
- (b) e ∈ E(F_q) \ X is essential in S' iff some line L with L ∩ X ⊆ D has L ∩ E(F_q) = {e}.
- (c) Deleting non-essential points never destroys an essential point. So a minimal subset of S' keeps all essential points of (b).

So a point t ∈ X can be deleted only if every X-tangent through t meets E(F_q). Two points t, t' on an X-2-secant can be deleted together only if that 2-secant meets E(F_q). Every essential cubic point created by pruning lies on a line inside D:

  #(new essential E-points) ≤ Σ_{t∈D} k_t + #{lines L : |L ∩ X| ≥ 2, L ∩ X ⊆ D}.  (Prop N)

## 2. Prop O: bijective centres (solid)

A point O ∉ E(F_q) is a *bijective centre* of the cubic point set E(F_q) if every line through O meets E(F_q) in exactly one point.

**Fact B (elementary).**
- (i) q ≡ 2 mod 3, p ≠ 3: the Fermat cubic x³ + y³ + z³ is smooth, and (1:0:0), (0:1:0), (0:0:1) are bijective centres. (z ↦ z³ is a bijection of F_q, so the line through (0:0:1) in direction (x:y) meets E exactly at z = (−x³ − y³)^{1/3}.)
- (ii) Any q: for the cuspidal cubic yz² = x³ with its cusp removed, the cusp is a bijective centre for all lines through it except the cuspidal tangent z = 0. For a nodal cubic the node is one except for its ≤ 2 branch tangents.

**Prop O.** Let T be a (1..C)-set in PG(2,q) and t ∈ T with k = k_t tangents. If q ≡ 2 mod 3, there is a (1..C+3)-set S' = (gT \ {O}) ∪ E(F_q), E the Fermat cubic, containing ≥ k points of E(F_q) each lying on **exactly one** tangent of S'. A minimal subset of S' keeps them essential. For any q (and k ≤ q−1) the same holds with E the punctured cuspidal cubic.

*Proof.*
- Choose g ∈ PGL(3,q) with gt = O. In the cuspidal case also require that no tangent direction of t maps to z = 0: the stabiliser of O acts on the pencil as PGL(2,q), which is transitive.
- Lines through O meet E(F_q), so S' is blocking (Lemma 0(a)).
- Each T-tangent M at t contains no other point of gT. So M ∩ S' = {e_M} with e_M ∈ E. The e_M are distinct, because the lines through O partition E(F_q).
- Any other line through e_M misses O and contains a point of gT \ {O}, so e_M has exactly one tangent.
- Loads are ≤ C + 3 because a line meets E(F_q) in ≤ 3 points. ∎

**Lemma SA0 (solid).**
- Setup: q = p^r, Q = p^e with e | r, e < r, ν ∉ H := (F_q^*)^{Q−1}, and S_A = {(x, x^Q)} ∪ {(x, νx^Q)} ∪ {P_∞}, where P_∞ is a point at infinity (W33: blocking, loads ≤ Q + 1).
- Claim: if P_∞ is the horizontal direction, the origin has exactly 1 + (q−1)(Q−3)/(Q−1) tangents.
- Proof:
  - The vertical line x = 0 meets S_A only in the origin.
  - The line y = mx meets the first graph in {0} ∪ {x^{Q−1} = m} and the second in {0} ∪ {x^{Q−1} = m/ν}. So for m ≠ 0 it is a tangent iff m ∉ H ∪ νH, and |H| = (q−1)/(Q−1).
  - y = 0 contains P_∞.
- Checked: 63 at q = 125, 366 at q = 512 (Q = 8), 1065 at q = 1331.

**Theorem 5 (SOLID; corollary of W33-type1n (S_A) + Prop O; an instance of the W33-synthesis principle "key lemmas fail at PG(2,p^r), p ≤ C−1" and of BARRIERS row 24; not an independent new theorem).** Let p ≡ 2 mod 3, p ≥ 5, and r ≥ 3 odd, so that q = p^r ≡ 2 mod 3. Then PG(2,q) contains a (1..p+4)-set with N_p = 1 + (q−1)(p−3)/(p−1) points of the smooth Fermat cubic, each on exactly one tangent, and a minimal (1..p+4)-subset in which all N_p are essential. For p = 5 this gives (1..9)-sets with (q+1)/2 such points.

In characteristic 2, S_A with Q = 8 and r an odd multiple of 3, r ≥ 9, gives (1..12)-sets with 1 + 5(q−1)/7 points.

*Proof.* Lemma SA0 plus Prop O.

*Computation* (`prop_o_q.py`):

| q | family | cap | origin tangents = guaranteed points with exactly one tangent (≥ k) | all essential Fermat points in one greedy minimal subset (order-dependent) | their tangent degree (mean / max) |
|---|---|---|---|---|---|
| 125 | S_A, Q = 5 | 9 | 63 | 64 = 0.512q (reviewer, another order: 66) | 1.23 / 16 |
| 512 | S_A, Q = 8 | 12 | 366 | 366 = 0.715q | 1.00 / 1 |
| 1331 | S_A, Q = 11 | 15 | 1065 | 1068 = 0.802q | 1.17 / 65 |

The column "origin tangents" is the lower bound of Prop O (points e_M, each on exactly one tangent). The next column counts all essential E-points, including extras from gT ∩ E, which can have many tangents (the reviewer found 9 and 10 at q = 125); it depends on the deletion order.

So **Ess_1(9, 1/2 − o(1)) for smooth cubics fails along q = 5^{2j+1}**. Ess for the cuspidal cubic fails at every non-prime q = p^r (r ≥ 2), at C ≥ p + 4 (C = 4 in char 3, C = 8 in char 2):
- p ≥ 5, any r ≥ 2: S_A plus the cusp variant;
- p = 2: S_A with Q = 4, C = 8;
- p = 3: the two-graph itself (W49).

**Corollary BB (solid; Blokhuis–Brouwer 1986 as cited in W1).** In a minimal blocking set of size 2q − s every point has ≥ s + 1 tangents. Hence, for q ≡ 2 mod 3 (primes p ≡ 2 mod 3 included):
- if some (1..C)-set has size ≤ 2q − s, Prop O gives a minimal (1..C+3)-set with ≥ s + 1 essential points on the Fermat cubic;
- so Ess(C+3, δ) on the Fermat cubic ⇒ every (1..C)-set has size ≥ (2−δ)q + 2.

The tangent-heavy small YES families are therefore reduced at p ≡ 2 mod 3, size < (2−δ)p only. The bound (2−δ)q + 2 lies below the 2p size window where (1..C)-sets live, so this reduces only small-size tangent-heavy families. The 2p−7 witnesses (19,6,31), (29,6,51) and (41,7,75) have k_t ≥ 8, 10, 10, as Blokhuis–Brouwer predicts.

**Data** (`prop_o.py`, every stored witness with C ≤ 9, p = 11..1229):
- Prop O was verified on 92 sets. S' always has loads ≤ C + 3, and its essential cubic points number ≥ k_max (the extras come from gT ∩ E).
- Examples: p = 239 (k_max = 105 → 109 essential, 0.44p, loads ≤ 11); p = 401 (200 → 207, loads ≤ 12); cusp variant p = 397 (132 → 136); p = 223 (96 → 96).
- Prop O plus greedy pruning at p ≡ 2 mod 3 gives 0.03p–1.06p.
- Singer and krmu sets have k_max = 0.013p–0.06p, so for them Prop O gives only O(1)·log-size yields (e.g. 39 at p = 1229).

## 3. Prop F: free sets of low tangent degree (solid for K ≤ 3)

Call I ⊆ T **K-free** if every t ∈ I has 1 ≤ k_t ≤ K and no line L with |L ∩ T| ≥ 2 has L ∩ T ⊆ I.

**Prop F.** Let T be a (1..C)-set in PG(2,q) with a 3-free set I. Let E be any smooth cubic with n = |E(F_q)| ≥ 1, and m = min(|I|, ⌊q/72⌋). For q ≥ q0 there is a minimal (1..C+3)-set in some gT ∪ E(F_q) with ≥ (1/16 − o(1))·m essential points on E.

*Proof.*
1. **Unisecants (group law).** Lines through e ∈ E(F_q) that contain another rational point of E correspond to unordered pairs {a, b} with a + b = κ − e. There are ≤ (n + 4)/2 of them. So ≥ q + 1 − (n+4)/2 ≥ q/2 − √q − 2 lines through e are E-unisecants (Hasse). The number of unisecant lines is U ≥ n(q/2 − √q − 2).
2. **Random g.** For g uniform in PGL(3,q), gt is a uniform point. Given gt = P, PGL(2,q) is sharply 3-transitive on the pencil, so the images of the k ≤ 3 tangent lines of t form a uniform ordered k-tuple of distinct lines through P.
3. **Good points.** Call t good if gt ∉ E and all its tangents become E-unisecants. Then P(t good) ≥ E_P[(a₁(P))_k]/(q+1)_k, where a₁(P) is the number of unisecants through P. Its mean over P ∉ E is Uq/(N−n) = q/2 − O(√q). Jensen applied to the convex function (x − 2)_+³ gives P(good) ≥ (1/2 − O(q^{−1/2}))³.
4. **Collisions.** A collision is an E-point lying on the chosen tangents of two good points. Two distinct tangent lines meet in one fixed point, which lands on E with probability n/N. So the expected number of collisions is ≤ (3m)²n/(2N) ≤ 4.5m²/q + o(m).
5. **Choice.** Take I' ⊆ I with |I'| = m (subsets of free sets are free) and fix a g with #good − #collisions − |gI' ∩ E| ≥ m/8 − 4.5m²/q − o(m) ≥ m/16 − o(m). Delete D = the good points.
6. **Blocking.** The lines inside D are tangents of good points, which meet E, or lines with ≥ 2 points of T, and none of these lies inside I'. So Lemma 0(a) holds.
7. **Count.** Each good point contributes its unisecant tangent's E-point. Lemma 0(b),(c) finish. ∎

Nothing in the proof uses the characteristic or primality.

**Caveat (review).** Prop F is currently vacuous on the data at large p: 3-free sets are empty on all Singer sets and on the K_r sets at p ≥ 251 (§7). Its reach is the hypothetical "linear free set" class only.

**Prop F_K (conditional).** The same holds for K-free sets with constant c_K > 0, given a hypothesis H_K: for any t with k ≤ K tangents, P_g(all tangents of gt meet E(F_q) and ≥ 1 is a unisecant) ≥ c_K − o(1). For k > 3 this needs the joint monodromy of k concurrent projections (a Chebotarev statement). Not proved.

*Data* (`joint_tangent.py`, 3000 trials each): the measured probability is **above** the independence value (2/3)^k on structured tangent sets:

| p | witness | k | P(all k tangents meet E) | (2/3)^k |
|---|---|---|---|---|
| 229 | Singer | 8 | 0.0517 | 0.0390 |
| 283 | Singer | 9 | 0.0310 | 0.0260 |
| 137 | – | 10 | 0.0253 | 0.0173 |
| 461 | Singer | 14 | 0.0080 | 0.0034 |

*Check of Prop F* (`prop_f.py`): 29 witnesses with |I| ≥ 0.2p (p = 43..263). Simultaneous deletion of the good points always gave a (1..C+3)-set. The good count was 1.6–4.2 times |I|/8, and the sets had 0.14p–0.63p essential cubic points. The largest free sets are the K_r sets with |I| = p at p = 151, 167, 233 (0.49p, 0.50p and 0.52p essential).

## 4. Limits of the reduction (heuristic plus data)

- **Exponential cost in k.** A point is deletable only if all its k_t tangents meet E (Lemma 0), with probability ≈ (2/3)^{k_t} (measured ≥ that). So greedy pruning deletes ≈ |T|(2/3)^k points and creates ≈ (3/4)k essential points per deletion.
- **Witness yields** (`union_prune.py`, `out/union_prune.txt`):
  - p = 229, Singer, k ≡ 8: 0.74p.
  - p = 461, Singer, k ≡ 14: 0.145p.
  - p = 677, krmu, k = 9: 0.456p.
  - p = 733, 797, 1229, krmu, k = 18, 30, 33: 0.026p, 0.001p, 0.028p.
  - The icosahedral sets of size < 2p (k ≥ 8 and |S| small) give 0 by pruning, but Prop O handles them (p = 19: 14 = 0.74p).
- **Conflicts (Heuristic H-sat).** Two deletable points on a T-2-secant that misses E (probability 1/3) cannot both be deleted. Suppose the 2-secant graph of T has density f₂ = n₂/C(|T|,2), which is bounded below whenever tangents are rare (moments: few 1-lines force many 2- or 3-lines, §0 of the census). Then the deletable sets are independent sets in a graph of edge density ≈ f₂/3 on ≈ |T|(2/3)^k vertices.
  - For random-like 2-secant structure this caps |D| at O(log p / f₂).
  - At the witnesses f₂ ≈ 0.02–0.04 and the candidate count is ≤ 70, so the cap is far away: it would act only for p ≳ 10⁴. Pruning therefore *looks* Θ(p) at all tested p, but it is not a proof of Θ(p), and for random-like families it is heuristically false as p → ∞.
- **Unreduced classes** (neither Prop O nor Prop F applies):
  - (U1) q ≢ 2 mod 3 and a large tangent degree: primes p ≡ 1 mod 3, characteristic 3 (the two-graph, k ≈ q/3), q = 4^s.
  - (U2) all k_t → ∞ with k_max = o(p).
  - (U3) bounded k with no linear free set (e.g. all Singer witnesses at p ≥ 229 have min k ≥ 7, so their 3-free and 6-free sets are empty).

## 5. Prime vs characteristic 3 (vs characteristic 5)

`centres.py`, every point of the plane, q ≤ 81. Counts below are bijective centres and near-bijective centres (≤ 1 line missing, ≥ q unisecants):

| curve | q | bijective | near-bijective |
|---|---|---|---|
| Fermat, q ≡ 2 mod 3 | primes 11–59 | 3 | 3 |
| Fermat, q ≡ 2 mod 3 | q = 5, 8, 32 | 4 | 4 |
| Fermat, q ≡ 1 mod 3 | – | 0 | 0 |
| random smooth cubics | all q ≥ 13 tested, incl. q = 27, 81 | 0 | 0 |
| cuspidal | primes, q = 8, 25, 32, 49 | – | 1 or 2 |
| cuspidal | q = 9, 27, 81 | – | 6, 15, 42 = (q+3)/2 |

In characteristic 3, x ↦ x³ − mx is F₃-linear, so every direction (1:m:0) with m a non-square is a near-bijective centre. This is exactly why the char-3 two-graph is minimal with all points essential: each cuspidal point has ≈ q/3 tangents in those directions. The tangent degrees are 2.78, 8.70, 26.68, 80.67 at q = 9, 27, 81, 243 (`char3.py`).

Theory behind the table (cited from memory, not re-verified, and consistent with all data):
- For a smooth cubic and P ∉ E, the projection from P has geometric monodromy S₃ or C₃.
- By Chebotarev, about (q+1)/3 lines through P miss E, unless P is an outer Galois point (C₃) and q ≡ 2 mod 3, in which case the Frobenius coset consists of transpositions and every fibre has exactly one point.
- For p ≠ 2, 3, a smooth cubic has at most 3 outer Galois points (Yoshihara in char 0; the positive-characteristic bound attributed to Fukasawa is cited, not re-verified). This is false in characteristic 2: the Fermat cubic is the Hermitian curve over F_4 and has 4 bijective centres at q = 8, 32 (the 4 points of PG(2,2) off the curve; table above). q = 5 (4 centres) is a small-field exception where a bijective centre need not be a Galois point.
- So at primes p ≥ 5 a smooth cubic has ≤ 3 bijective centres, and none when p ≡ 1 mod 3.

Consequences:
- The **cuspidal** form of Ess fails at every non-prime q = p^r (r ≥ 2) (§2), so it cannot separate primes from prime powers.
- For the **smooth** form, the status in characteristic 3 is *not known*. This is only because Prop O has no bijective centre on smooth cubics there; it is not evidence that char 3 is "safe" or easier. S_A with Q = 9 at q = 3^r also has Θ(q) origin tangents (1 + 3(q−1)/4). The known char-3 two-graph is in the unreduced class U1, and pruning collapses as q grows (`char3.py`).
- q = 5^odd *does* violate smooth Ess (Theorem 5). Both failures (char 5 shown, char 3 open) come from non-prime fields with p < C; there is no "char 5 breaks, char 3 does not" hierarchy.
- In characteristic 2, S_B (cap 6, almost tangent-free: 2 tangent lines) plus the Fermat cubic and pruning gives 0.91q, 0.66–0.78q and 0.45q at q = 32, 128, 512 (`sb_scaling.py`; declining, data only). S_A with Q = 8 gives the solid char-2 example with C = 12.

## 6. The group-law counting attempt and why it stops

Setting: S minimal, E smooth, A = S ∩ E, A' ⊆ A the essential points with k_e ≤ K, and κ the collinearity constant (P + Q + R = κ for collinear points).

**Counts available (solid, elementary).**
- Through e ∈ A, the lines meeting A \ {e} correspond to pairs {a, b} ⊂ A with a + b = κ − e. There are (r_A(κ−e) + ε_e)/2 of them, with ε_e ≤ 4.
- Every other line through e must contain a point of R = S \ E, except at most K of them. Summing over A':

  Σ_{e∈A'} (q + 1 − K − (r_A(κ−e) + 4)/2) ≤ #{(e, L) : e ∈ A', L ∋ e, L ∩ R ≠ ∅} ≤ |R|·|A'|.

- With Σ_e r_A(κ−e) = 6T(A) + O(|A|) (W49 Prop. 2), this gives only |R| ≥ q − 3T(A)/|A'| − O(K). For a whole cubic (T ≈ q²/6) that is |R| ≳ q/2, which is weaker than Blokhuis.

**Barrier (solid for the char-5 part).**
- The sets of Theorem 5 realise every input of such a count:
  - A ⊂ E(F_q) for the Fermat cubic with |E(F_q)| = q + 1 (supersingular, the same order formula as at primes p ≡ 2 mod 3);
  - all collinear-triple data of A, which is determined by the group;
  - loads 1..9;
  - ≥ (q+1)/2 points of A' with K = 1.
- Hence any contradiction must come from an input that sees q = 5^{2j+1} with p < C, e.g. primality, absence of proper subfields, or p > C − 4 (characteristic larger than the cap), not the group law and not "p ≠ 3". Proofs assuming char > C are not excluded by these sets.
- This is in substance BARRIERS row 24 / W33-sdp-prime-axioms (S_{3^r} satisfies every counting axiom) transported to Ess: a repeat in spirit.
- On the classes of §2–§3, Ess ⇔ NO, so a counting proof there would prove NO for those families.

## 7. Tangent-degree census (`census.py`, `tangent_hist.py`; 72 primes, one or two sets each)

- Mean k_t ranges over 0.8–33. τ/p (number of tangents divided by p) ranges over 2–132 and grows slowly. Witnesses are already nearly minimal: random pruning changes the profile very little.
- **Singer orbit sets** (p = 61..631): k_t is constant per orbit, min 7–14, max ≤ 17. There are no points with k ≤ 6, so 3-free and 6-free sets are empty from p = 163 on.
- **K_r / kr_3 sets:** low k (min 1, mean 3.2–9.8) plus "vertex" points with k ≈ p/3 (p = 193, 199, 239, 241, 271, 277, 397) or p/2 (krmu p = 401). The 3-free sets are of size p at p = 151, 167, 233, and 1 at p ≥ 251.
- **krmu at p = 677, 733, 797, 1229:** k ≡ 9, 18, 30, 33 (orbit-uniform), k_max/p ≤ 0.04.
- **Sets of size < 2p** (icosa31 p = 19, icosa p = 29, 41, 59): k_t ≥ 8–10 at every point (Blokhuis–Brouwer).

So "Θ(p) points with O(1) tangents" holds for every stored witness in the sense that the median k is ≤ 14 up to p = 677. It fails for the large-p krmu sets (k = 18–33), and no structural reason for bounded tangent degree was found.

## 8. Status summary

- **SOLID:**
  - Lemma 0 / Prop N.
  - Fact B; Prop O.
  - Lemma SA0; Theorem 5 (char p ≡ 2 mod 3, r ≥ 3 odd; char 2 with Q = 8). These are explicit counterexamples to the smooth Ess with K = 1 at C = p + 4, checked at q = 125, 512, 1331. Theorem 5 is a corollary of W33-type1n (S_A) + Prop O and an instance of W33-synthesis / BARRIERS row 24.
  - The cuspidal Ess fails at every non-prime q = p^r (r ≥ 2).
  - Corollary BB (its bound lies below the 2p window).
  - Prop F (K ≤ 3, any q, any smooth cubic; vacuous on stored witnesses past p ≈ 250).
- **CONDITIONAL:** Prop F_K (K > 3) under H_K (joint-monodromy hypothesis; numerically ≥ (2/3)^k).
- **NUMERICAL:**
  - census, union-pruning yields, Prop O and Prop F verifications; the (2/3)^k yield decay is a data fit;
  - S_B scaling in char 2;
  - char-3 collapse;
  - centre census.
- **HEURISTIC:** H-sat (O(log p) cap for random-like 2-secant structure); the unreduced classes U1–U3.
- **CITED, NOT RE-VERIFIED:** Blokhuis–Brouwer (already in W1/PRIOR_ART; the statement is confirmed in arXiv 1508.06020, Cor. 6.10); ≤ 3 outer Galois points on a smooth cubic for p ≠ 2, 3 (Yoshihara, Fukasawa; false in char 2); the Chebotarev monodromy description.
- **REFUTED:**
  - "the char-3 two-graph is the obstruction a proof of the smooth essential lemma must avoid" (q = 5^odd is one; char 3 is open, and only because Prop O has no bijective centre there);
  - "a group-law counting proof valid for all q with p ≠ 3" (Theorem 5; proofs assuming char > C are not excluded);
  - "pruning yields are Θ(p) uniformly" (they decay like (2/3)^k, and heuristically saturate at O(log p) under dense 2-secant structure).

**Novelty** (not found in the repo / literature read):
- Prop O and the bijective-centre mechanism;
- Lemma SA0's tangent count. Theorem 5 is not listed as independent: it is a corollary of W33-type1n + Prop O; its value is that it answers the W49 review's q = 5^r question;
- Prop F with the free-set condition and its proof;
- Corollary BB in this form;
- the centre census separating the cuspidal char-3 mechanism from smooth cubics.

S_A, S_B are W33 (probably classical: Boros, Bruen–Fisher, Illés–Szőnyi–Wettl). The fact that the Fermat cubic's coordinate points are outer Galois points is classical.

## 9. Files and compute

`scripts/` (run from `scripts/`, Python 3 + numpy; repo read-only):

| script | output | content |
|---|---|---|
| `pgs.py` | – | sparse PG(2,p) toolkit |
| `gfq.py` | – | GF(q), PG(2,q) by tables |
| `inventory.py` | `out/inventory.txt` | 264 valid stored sets at 72 primes; 2 kept per prime |
| `census.py` | `out/census.txt` | tangent statistics, load profile, f₂, free sets, minimal subsets |
| `tangent_hist.py` | `out/tangent_hist.txt` | per-set k_t histograms |
| `union_prune.py` | `out/union_prune.txt` | – |
| `prop_o.py` | `out/prop_o.txt` | – |
| `prop_o_q.py` | `out/prop_o_q.txt` | S_A, S_B at q = 8..1331 |
| `prop_f.py` | `out/prop_f.txt` | – |
| `joint_tangent.py` | `out/joint_tangent.txt` | – |
| `centres.py` | `out/centres.txt` | – |
| `char3.py` | `out/char3.txt` | q = 9, 27, 81, 243 |
| `sb_scaling.py` | `out/sb_scaling.txt` | – |

Total compute about 3 CPU-min, 1 core, nice 19. Outputs total ~110 KB.

## 10. TRIED_LOG entry draft

### W52-bounded-tangent-lemma — Pruning reduction for essential points on a cubic (W49 "Lemma M" = Ess): bounded-tangent property, bijective centres, free sets, prime vs char 3 vs char 5
- **Wave / dir:** wave 52, `2026-12-13_wave52_bounded_tangent_lemma/` (memo.md; scripts/pgs.py, gfq.py, inventory.py, census.py, tangent_hist.py, union_prune.py, prop_o.py, prop_o_q.py, prop_f.py, joint_tangent.py, centres.py, char3.py, sb_scaling.py; out/*.txt)
- **Direction:** NO-lens (essential form of the cubic-proportion lemma), ending in a reduction plus a characteristic-5 counterexample.
- **Method & exact parameters:**
  - Inside-line lemma for (X \ D) ∪ E(F_q).
  - Prop O: move a high-tangent point to a bijective centre (Fermat outer Galois points for q ≡ 2 mod 3; the cusp for any q).
  - Prop F: random g, 3-transitivity of PGL(2,q) on a pencil, group-law unisecant count, Jensen, collision count.
  - Origin tangents of the W33 family S_A.
  - Tangent census and greedy free sets on 92 stored witnesses (p = 11..1229).
  - Union + greedy pruning with random smooth Weierstrass cubics; Prop O on all of them; Prop F simultaneous deletion (29 sets).
  - Joint tangent probability (3000 trials each).
  - Bijective/near-bijective centre census for Fermat, cuspidal and random smooth cubics at q ≤ 81.
  - Char 3: two-graph at q = 9..243. Char 2: S_B at q = 8..512. S_A at q = 125, 512, 1331.
  - About 3 CPU-min.
- **Outcome:**
  - SOLID: Prop O.
  - SOLID: Corollary BB: Ess(C+3, δ) on the Fermat cubic at q ≡ 2 mod 3 ⇒ all (1..C)-sets have size ≥ (2−δ)q + 2.
  - SOLID: Prop F (K ≤ 3, any q): a 3-free set of size m gives ≥ (1/16 − o(1))min(m, q/72) essential points; characteristic-free.
  - SOLID (corollary of W33-type1n S_A + Prop O; instance of W33-synthesis and BARRIERS row 24): Theorem 5. For q = p^odd, p ≡ 2 mod 3, p ≥ 5 (and q = 2^{odd·3} with Q = 8), S_A's origin has 1 + (q−1)(Q−3)/(Q−1) tangents, so there are (1..p+4)-sets with that many Fermat-cubic points each on exactly one tangent (q = 125: ≥ 63 with exactly one tangent, 64 or 66 essential depending on deletion order; q = 512: 366; q = 1331: 1068). The smooth Ess with K = 1 is false at q = 5^odd, C = 9, and the cuspidal Ess fails at every non-prime q.
  - CONDITIONAL: Prop F_K for K > 3 under a joint-monodromy hypothesis; measured probabilities ≥ (2/3)^k (e.g. 0.0517 vs 0.039 at k = 8, p = 229).
  - DATA:
    - union + pruning gives ≥ 0.4p essential smooth-cubic points in 64/92 runs, with mean tangent degree 1.0–2.6 in the minimal sets (except p = 797: one point, k = 30);
    - the yield decays roughly like (2/3)^k (data fit): 0.03p at krmu p = 733, 797, 1229 with k = 18–33;
    - Singer sets have min k ≥ 7, so no low-tangent points;
    - char 3: two-graph k ≈ q/3, pruning collapses to 0 at q = 243; no bijective centres on smooth cubics in char 3 at q = 27, 81; cuspidal (q+3)/2 near-bijective centres in char 3 vs ≤ 2 at primes.
  - HEURISTIC: deletable sets are independent sets of the E-missing 2-secant graph, so pruning saturates at O(log p / f₂) for random-like families (invisible for p ≤ 10⁴).
  - Unreduced: (U1) large tangent degree with q ≢ 2 mod 3 (incl. p ≡ 1 mod 3, char 3); (U2) tangent degrees → ∞ but o(p); (U3) bounded tangents without linear free sets.
- **Why it stopped:** Ess is NO-equivalent on every family the reductions reach. The smooth form is false at q = 5^odd (C ≥ 9), so group-law / incidence counting valid for all q with p ≠ 3 cannot prove it: the char-5 sets realise all of its inputs. A proof must use a property failing at q = 5^odd with C ≥ 9 (primality, no proper subfield, or p > C − 4); proofs assuming char > C are not excluded. Partial repeats: W33-synthesis, BARRIERS row 24, W33-type1n. What remains (U1–U3) is again "bounded loads ⇒ structure" for hypothetical prime YES families.
- **Untried variants:**
  - H_K (joint monodromy of k concurrent projections of a smooth cubic), which would make Prop F_K solid.
  - A smooth-cubic reduction for p ≡ 1 mod 3 (no bijective centres; perhaps several cubics sharing a Galois centre with complementary cube classes plus a correction set).
  - Smooth Ess in char 3 with C ≤ 8: is there any (1..C)-family in PG(2,3^r) with Θ(q) essential points on a smooth cubic?
  - Is c-type cap ≤ 8 possible for the smooth essential configuration in char 5 (Theorem 5 needs C = 9)?
  - Rigorous asymptotics of the S_B pruning yield in char 2 (0.91 → 0.45 for q = 32 → 512).
