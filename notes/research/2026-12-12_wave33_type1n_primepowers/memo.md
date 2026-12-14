# Wave 33: the characteristic picture. Sets of type (1,n), two-graph sets and bounded caps in PG(2,p^r)

Status: research memo, reviewed (review.md; deepening in deepen.md, reviewed in review_deepen.md); solid characteristic-level bounds c(PG(2,p^r)) ≤ p+1 (p odd, r ≥ 2), c(PG(2,4^s)) ≤ 5, c(PG(2,2^r)) ≤ 6, c*(3) = 4, all probably classical (Boros; Bruen–Fisher; Illés–Szőnyi–Wettl), invisible for C < p; no route to proof. Review edits R1–R9 are applied below.

Directory: `notes/research/2026-12-12_wave33_type1n_primepowers/`. Scripts in `scripts/`. Raw outputs are in
`constructions_output.txt` and `sat_output.txt`. Compute: one core, nice 19, about 25 minutes in total.

Notation: c(Π) is the least C such that the plane Π has a blocking set S with every line load |S ∩ L| in [1, C].
q = p^r. The "cap" of S is its maximum line load.

## 0. Summary

| # | Statement | Label | Prior status in the repo |
|---|---|---|---|
| A | q = p^r, Q = p^e, e \| r, e < r, Q ≥ 3: S_A = {(x,x^Q)} ∪ {(x,νx^Q)} ∪ {(0:1:0)}, with ν not a (Q−1)-th power, is blocking, has 2q points, and its loads are exactly {1,2,3,Q,Q+1}. Hence c(PG(2,p^r)) ≤ p+1 for p odd, r ≥ 2, and c(PG(2,4^s)) ≤ 5 for s ≥ 2 | solid (proof §1, verified q ≤ 729) | Boros 1988 and ISW 1991 were only *reported* (PRIOR_ART, W12). For p = 3 the two-additive-graph mechanism and witnesses (`PG27_c4`, `PG243_c4`) are already in W25-nondesarguesian §3, and Bruen–Fisher Thm 12 is listed as read in PRIOR_ART; for p ≥ 5 and Q = 4 no proof or witness was found in the repo |
| B | q = 2^r ≥ 4, c1 ≠ c2 nonzero, c3 = c1+c2: S_B = ⋃_i {(x, c_i x²)} ∪ {(0:1:0)} is blocking, has 3q−1 points, and its loads are exactly {1,2,3,4,6}. Hence c(PG(2,2^r)) ≤ 6 for every r ≥ 2 | solid (proof §2, verified q ≤ 512) | ISW's 6 was reported only. W1-B02's "14" is its PBD cap bound 2·6+2, which rested on ISW's value; it was never a bound c ≤ 14. B makes that input proved within the repo |
| Cor | c*(p) := sup_r c(PG(2,p^r)) satisfies c*(3) = 4, 4 ≤ c*(2) ≤ 6, and 4 ≤ c*(p) ≤ p+1 for p ≥ 5 | solid | the framing is W12-otherfamily (0) |
| C | Sets of type (1,n): with m = n−1 and t = q/m, the discriminant is m²·E with E = (m−3)(m+1)t² + 2(m+1)t + 1. For n = p+1: no type (1,3) set when q ≥ 8 (p = 2); a type (1,4) set needs q ∈ {3, 9} (p = 3, proved); for p ≤ 47, r ≤ 14 and every n = p^e+1 the only integer solutions are n = √q+1 with s = q+√q+1 or s = q√q+1 (Baer subplane and unital sizes), and n = q+1 | solid (proofs for p = 2, 3; computation otherwise) | not in the repo; the classical theorem "type (1,n) ⇒ Baer subplane or unital" is believed known (Tallini Scafati / Hirschfeld) but was not checked in a source |
| D | Every F_p-linear blocking set of PG(2,p^r) that is not a line has a line of load ≥ p+1, because its loads are ≡ 0 or 1 mod p. So linear sets and additive two-graph sets (graphs meeting only at the origin; step to p+1 added in review, R4) can never beat p+1 (p odd) | solid, elementary | known in substance: W12 Prop. L |
| E | Char 2, r odd, two additive graphs: if S = graph(f) ∪ graph(g) ∪ I with f, g F_2-linear and graphs meeting only at the origin, then \|D_f ∩ D_g\| ≤ cap. Cap ≤ 5 forces every weight ≤ 2, and then \|D_f\|, \|D_g\| ≥ 2^{r−1}+1 (De Beule–Van de Voorde). At q = 32 the reviewer enumerated all 2^25 F_2-linear maps: the minimum of \|D_f\| with all weights ≤ 2 is exactly 19 (2,152,640 maps), and size 17 occurs only with maximum weight 3 or 4. Hence no additive two-graph set at q = 32 has cap 5 (scope: f, g F_2-linear, graphs meeting only at the origin, the rest of S on ℓ∞; affine shifts and larger graph intersections not covered) | lemma solid; q = 32 statement solid (exhaustive computation, review; reviewer code not in `scripts/`) | not in the repo |
| F | The "Boros shape" at primes: S blocking with cap C and 1 or 2 affine points on every line through (0:1:0). Found by SAT: p = 7, C = 4 (12 points); p = 11, C = 5 (24 points); p = 13, C = 5 (29 points, so the shape attains c(PG(2,13)) = 5; Q13 pipeline, human-review audit items pending). p = 11, C = 4 and p = 17, C = 5: timeout (no verdict) | data (all SAT witnesses re-checked by an independent load counter) | not in the repo |
| G | Construction B contains no blocking subset of cap 5 at q = 8, 16, 32, and no cap-4 subset at q = 8, 16 | exhaustive at q = 8 (review: all 2^23 subsets); solver verdicts at 16, 32 here (later certified by DRAT/LRAT at q = 16, 32, 64 in deepen.md §5) | not in the repo |

**ROUTE TO PROOF: no.** In every fixed characteristic p, c is bounded (by p+1, or 6 when p = 2) by additive
structure. That structure forces p collinear points, so it costs at least p (D). Once p > C it says nothing about
cap-C sets. The lens gives a clean statement of what a NO proof must kill: cap-C sets in large characteristic. That
the cap-C sets in PG(2,p^2) are as unstructured as those in PG(2,p) is heuristic. It gives no lever on the step "bounded loads ⇒
intermediate-scale structure".

## 1. Theorem A (two additive graphs, odd characteristic or Q = 4)

**Setting.** q = p^r, Q = p^e with e | r, 1 ≤ e < r and Q ≥ 3. Let G = (F_q^*)^{Q−1}, the subgroup of
(Q−1)-th powers. Its index is Q−1 ≥ 2, since (Q−1) | (q−1). Fix ν ∉ G. Put f(x) = x^Q, g(x) = νx^Q and

  S_A = {(x, f(x)) : x ∈ F_q} ∪ {(x, g(x)) : x ∈ F_q} ∪ {(0:1:0)}.

**Claim.** |S_A| = 2q, S_A is blocking, and every line load lies in {1, 2, 3, Q, Q+1}.

**Proof.**
- f and g are F_Q-linear, and f(x) = g(x) only for x = 0. So the two graphs share only (0,0), and |S_A| = 2q−1+1.
- Fix a slope m. Then x ↦ f(x) − mx is F_Q-linear, with kernel {0} ∪ {x : x^{Q−1} = m}. This kernel is a
  1-dimensional F_Q-space if m ∈ G and {0} otherwise. The same holds for g with νG in place of G, since
  νx^Q = mx ⇔ x^{Q−1} = m/ν.
- G ∩ νG = ∅. So for every m at least one of f − m, g − m is a bijection, and at most one has a kernel. That
  kernel has size Q.
- Line y = mx + b with m ∈ G. The g-graph contributes exactly 1 point, since g − m is a bijection. The f-graph
  contributes Q points if b ∈ Im(f − m) and 0 otherwise. When b = 0 the two contributions share (0,0). So the
  load is 1 (b ∉ Im), Q (b = 0) or Q+1.
- Lines with m ∈ νG are symmetric. If m ∉ G ∪ νG (this includes m = 0), both maps are bijections and the load is
  2, or 1 when b = 0.
- Vertical lines x = c have load 2+1 = 3 for c ≠ 0, and 1+1 = 2 for c = 0. The line at infinity has load 1. ∎

For e = 1 and p odd this gives c(PG(2,p^r)) ≤ p+1 with 2p^r points. For p = 3 this mechanism (with witnesses
`PG27_c4`, `PG243_c4`) is already in W25-nondesarguesian §3. At q = 81 (Q = 3, ν a non-square) the construction also
explains why the ±ℓ monomial ansatz of W25 failed at r = 4: −1 is a square in F_81, so ν = −1 is not allowed. These are exactly the parameters reported for
Boros 1988; we have not read Boros, so we do not claim the construction is the same. For p = 3 the sets have the
parameters of Bruen–Fisher (size 2q, cap 4). For p = 2 and e = 2 (r even, r ≥ 4) the cap is 5, which matches the
ISW value reported for r even.

**Verification** (`scripts/constructions.py`, full spectra in `constructions_output.txt`). Every claimed size and
cap was confirmed, with minimum load 1. Each row lists q (e) followed by the cap:

- p = 3: 9, 27, 81, 243, 729 (e = 1): cap 4. 81, 729 (e = 2): cap 10. 729 (e = 3): cap 28.
- p = 5: 25, 125, 625: cap 6.
- p = 7: 49, 343: cap 8.
- q = 121: cap 12. q = 169: cap 14.
- p = 2: 16, 64, 256 (e = 2): cap 5. 64 (e = 3): cap 9.

The spectrum matches the proof. For example, at q = 25 the 12 lines of load Q = 5 are the 2(q−1)/(Q−1) lines
through the origin with slope in G ∪ νG.

## 2. Theorem B (characteristic 2, every r ≥ 2)

**Setting.** q = 2^r ≥ 4, c1 ≠ c2 in F_q^*, c3 = c1 + c2 (so c3 ∉ {0, c1, c2}).
Take S_B = ⋃_{i=1}^{3} {(x, c_i x²)} ∪ {(0:1:0)}.

**Claim.** |S_B| = 3q−1, S_B is blocking, and the loads are exactly {1, 2, 3, 4, 6}.

**Proof.**
1. For m ≠ 0, write c x² + m x = (m²/c)(u² + u) with u = cx/m. Since Im(u ↦ u²+u) = ker Tr, we get
   Im(cx² + mx) = H_c(m) := {y : Tr(c y / m²) = 0}, a hyperplane. The kernel is {0, m/c}.
2. The functionals λ_i(y) = Tr(c_i y/m²) satisfy λ1 + λ2 + λ3 = 0. Hence every y lies in exactly one or in all
   three of the H_{c_i}(m) (lying in two forces the third), and W_m = ∩ H_{c_i}(m) has codimension 2.
3. The graphs meet only at (0,0).
4. Line y = mx + b with m ≠ 0:
   - b ∉ W_m: load 2 (one fibre {x, x + m/c_i}).
   - b ∈ W_m \ {0}: load 6.
   - b = 0: the union of the kernels is {0, m/c1, m/c2, m/c3}, so load 4.
5. Line y = b (m = 0): the maps c_i x² are bijections, giving 3 distinct points for b ≠ 0 and 1 point for b = 0.
6. Vertical lines x = c: load 3+1 = 4 for c ≠ 0, and 2 for c = 0. The line at infinity has load 1. ∎

**Verification.** q = 4, 8, ..., 512: caps 4, 6, 6, ..., 6. The load histograms match the proof exactly, for
example q = 32: {1: 2, 2: 745, 3: 31, 4: 62, 6: 217}, and 217 = 31·7 = (q−1)(q/4−1).

**Data (G).** `scripts/sat_shape.py subsetB` (CaDiCaL) found no blocking subset of S_B with cap 5 at q = 8, 16, 32,
and none with cap 4 at q = 8, 16. At q = 8 this is exhaustive (review: all 2^23 subsets enumerated, 0 with max load
≤ 5); at q = 16, 32 these were solver verdicts here, later certified by DRAT/LRAT (deepen.md §5, also q = 64). A heuristic reason: the deleted
points on each graph must pairwise span load-6 lines, a "clique" condition in a density-1/2 relation.

**Corollary.**
- c(PG(2,2^r)) ≤ 6 for all r. This gives a proof and witnesses for c(PG(2,2^r)) ≤ 6 (ISW, previously only reported
  in the repo). W1-B02's PBD bound 14 = 2·6+2 rested on this value, and it is now proved within the repo. (It was
  never a bound c ≤ 14.)
- c(PG(2,4^s)) ≤ 5 for s ≥ 2, by Theorem A with Q = 4.
- With the moment bound c ≥ 4 (order ≥ 5) and the known values c(PG(2,8)) = c(PG(2,16)) = 4 and
  c(PG(2,32)) ≤ 5 (W25), we get 4 ≤ c*(2) ≤ 6 and c*(3) = 4.
- The task's target "cap p+1 = 3" in characteristic 2 is impossible for every q ≥ 5 (c ≥ 4). The p+1 pattern
  holds only for p odd, and as an upper bound.

## 3. Proposition C (exact type (1,n) sets cannot carry the fixed-characteristic bound)

The standard equations for a set of type (1,n), of size s, in a plane of order q are:
- t1 + tn = q²+q+1,
- t1 + n·tn = s(q+1),
- n(n−1)·tn = s(s−1).

Through a point of S there are x lines of size n with x(n−1) = s−1. Through a point off S there are y such lines,
with y(n−1) = s−q−1. Hence (n−1) | q, which is Tallini Scafati's condition. Eliminating gives
s² − s(1+n(q+1)) + n(q²+q+1) = 0. With m = n−1 and q = mt, the discriminant factorises (sympy) as

  D = m²·E, E = (m−3)(m+1)t² + 2(m+1)t + 1, and E = (m²−m−1)² when t = m.

The case t = m is the Baer subplane / unital case.

- **p = 2, n = 3** (m = 2): E = −3t² + 6t + 1 < 0 for t ≥ 3. So there is no type (1,3) set for q ≥ 6. Only q = 4
  remains (Baer subplane PG(2,2), 7 points; Hermitian unital, 9 points), and both were verified.
- **p = 3, n = 4** (m = 3): E = 8t + 1 = 8·3^{r−1} + 1 must be a square y². Then ((y−1)/2)((y+1)/2) = 2·3^{r−1}
  is a product of two consecutive integers, which forces r ∈ {1, 2}. So no type (1,4) set exists in PG(2,3^r) for
  r ≥ 3, and the cap-4 sets of Bruen–Fisher and Theorem A at q = 27, 81, ... necessarily use some load in {2,3}. The
  spectrum {1,2,3,4} was observed.
- **General p** (`scripts/type1n.py`): for p ≤ 47, r ≤ 14 and all n = p^e + 1 there are 210 integer parameter sets.
  Every one has e = r/2 with s ∈ {q+√q+1, q√q+1}, or e = r. The reviewer extended the search to p ≤ 101, r ≤ 20
  with no exception.

**Consequence.** The fixed-characteristic bound cannot come from two-character (1,n) sets for r ≥ 3, nor for
p = 2, q ≥ 8. Bounded-cap sets in fixed characteristic are genuinely multi-valued, as in A and B. Labels:
- solid for p = 2, 3;
- computational for p ≤ 47, r ≤ 14;
- the general classification is believed classical, but no source was checked.

## 4. Proposition D (the linear floor) and the quantitative crossover

**Lemma D.**
- Let U be an F_p-subspace of F_q³ (q = p^r) and L_U its point set. For a line ℓ = PG(W), ℓ ∩ L_U = L_{U∩W}.
- An F_p-linear set has size ≡ 1 mod p. Counting vectors, p^k − 1 = Σ_P (p^{w_P} − 1) ≡ −|L| mod p.
- So every load is 0 or ≡ 1 mod p. If L_U is blocking and every load were 1, then s(q+1) = q²+q+1, which is
  impossible.
- Hence some load is ≥ p+1.
- Any S containing the graph of an additive, non-F_q-linear f has a line with ≥ p points: a kernel coset of f − m
  with m ∈ D_f.
- Step to p+1 for additive two-graph sets (added in review, R4), for f, g additive with graphs meeting only at the
  origin: take m ∈ D_f and 0 ≠ b ∈ Im(f−m). If g − m is bijective, the line carries p^k f-points and one distinct
  g-point. If m ∈ D_g as well, (1:m:0) ∈ S by E1. Either way the load is ≥ p^k + 1 ≥ p+1.

This is W12 Prop. L in substance.

**Crossover (HEURISTIC).** Additive constructions give p+1, while random or nibble constructions give about 1.05·ln q
(first-moment model, W15; not a proven upper bound). So the fixed-characteristic bound is the better one only when
r ≳ (p+1)/(1.05 ln p): about r ≥ 4 for p = 5, 7; r ≥ 5 for p = 11; r ≥ 22 for p = 101.

For r = 2 (squares) it is never better beyond tiny p. The data agree: c(PG(2,25)) ≤ 5 < 6 and
c(PG(2,49)) ≤ 6 < 8 (W15-sq-witnesses), witnessed by Singer-orbit sets, not by subfield structure.

## 5. Proposition E (characteristic 2, odd r: why two additive graphs stop at 6)

**Setting.** q = 2^r with r odd. f and g are F_2-linear, and their graphs meet only at the origin. Take
S = graph(f) ∪ graph(g) ∪ I with I ⊂ ℓ∞. Write k_m(f) = dim ker(f − m·id) (the "weight" of m) and
D_f = {m : k_m(f) ≥ 1}.

**(E1)** Let m ∈ D_f ∩ D_g. Two proper subspaces cannot cover F_q, so some line of slope m misses both graphs.
Hence (1:m:0) ∈ I, and |D_f ∩ D_g| ≤ |I| ≤ cap.

**(E2)** Assume cap ≤ 5.
- For m ∈ D_f \ D_g, a line y = mx + b with 0 ≠ b ∈ Im(f − m) has load ≥ 2^{k_m} + 1, so k_m ≤ 2.
- For m ∈ D_f ∩ D_g, a line with 0 ≠ b ∈ Im(f−m) ∩ Im(g−m) has load ≥ 2^k + 2^{k'} + 1, so k = k' = 1. This needs
  Im(f−m) ∩ Im(g−m) ≠ {0}, which holds once k, k′ ≤ 2 and r ≥ 5, since the codimension is ≤ 4 < r. The conclusion
  "all weights ≤ 2" does not depend on it.
- So all weights are ≤ 2. Since Σ_m (2^{k_m} − 1) = q − 1 and 3 ∤ 2^r − 1 for r odd, some weight equals 1.
- By De Beule–Van de Voorde (JCTA 164, 2019, as stated in the abstract of arXiv:2005.10931), |D_f| ≥ 2^{r−1}+1,
  and likewise for g. So |D_f ∩ D_g| ≥ 2.

This is not a contradiction. Cap 5 would need f and g with weights ≤ 2, near-minimum direction sets, and overlap
at most 5.

**(E3) Data at q = 32** (`scripts/char2_dirs.py`, `scripts/char2_random.py`):
- The maps ax⁴ + bx² (all weights ≤ 2) give |D_f| ∈ {21, 31}, so overlap ≥ 10 for any pair. No pair passes (E1).
- 200,000 uniformly random F_2-linear maps: the smallest |D_f| with all weights ≤ 2 was 19. Size 17 occurred only
  with weight 3 or 4.
- Exhaustive (review, reviewer-side code not in `scripts/`): over all 2^25 F_2-linear maps of GF(32), the minimum of
  |D_f| with all weights ≤ 2 is exactly 19 (2,152,640 maps); |D_f| = 17 occurs only with maximum weight 3 (615,040)
  or 4 (30,752). Hence |D_f ∩ D_g| ≥ 6 and no additive two-graph set at q = 32 has cap 5: solid (exhaustive
  computation). Scope: f, g F_2-linear, graphs meeting only at the origin, the rest of S on ℓ∞; affine shifts
  (x, g(x)+c) and graphs meeting in a larger subspace are not covered.
- Cap 5 at q = 32 does exist (W25, a 61-point set), so the obstruction concerns the additive shape only.

## 6. Proposition F (the Boros shape is not killed by primality at small p)

**The shape.** Theorem A's sets have a point (0:1:0) through which every line has 1 or 2 further points. Their
affine part is a union of two graphs of functions. At primes the functions cannot be additive. Do arbitrary
functions work?

`scripts/sat_shape.py twograph p C T` asks for S blocking with cap C in which every vertical affine line has 1 or 2
points. Points at infinity are free, and (0,0) ∈ S by affine symmetry. Every witness was re-checked by
`scripts/verify_prime_sets.py`.

| p | C | result | size | load histogram |
|---|---|---|---|---|
| 7 | 4 | SAT | 12 | {1:36, 2:12, 4:9} |
| 11 | 5 | SAT | 24 | {1:52, 2:42, 3:16, 4:11, 5:12} |
| 13 | 5 | SAT | 29 | {1:71, 2:53, 3:27, 4:12, 5:20} = c(PG(2,13)) (Q13 pipeline; human-review audit items pending) |
| 11 | 4 | timeout (400 s wall) | - | no verdict |
| 17 | 5 | timeout (400 s wall) | - | no verdict |
| 13 | 6 | SAT | 32 | {1:48, 2:71, 3:25, 4:20, 5:11, 6:8}; exactly 2 affine points on every vertical line |

Note: the pysat interrupt does not stop CaDiCaL 1.9.5, so timeouts were enforced by an outer `timeout`.

**Reading.** The two-graph shape is a Rédei-type shape: for each slope m the multiset
{f(x)−mx} ∪ {g(x)−mx} must cover F_p with multiplicities ≤ C. It is the same object as the "Rédei polynomial with
multiplicities" of waves 16–18, restricted to two values per x. It realises the known small-p optima, so it does not
separate primes from prime powers at the scale reachable by SAT.

## 7. What this says about a NO proof

1. **Characteristic, not primality.** c is bounded along every fixed characteristic (Cor). So the Desarguesian part
   of #1159 has answer NO iff c(PG(2,q_i)) → ∞ along some sequence with char(q_i) → ∞. The natural strong
   conjecture is c(PG(2,q)) ≥ g(char q) with g → ∞. It implies c(PG(2,p)) → ∞ and is consistent with all data
   (squares 25, 49 sit with their neighbouring primes). Primes are the simplest subfamily, but a NO argument that
   genuinely uses r = 1 would have to explain why PG(2,p²) behaves differently. Nothing suggests it does when C < p
   (HEURISTIC). This reframing largely repeats W12-otherfamily (0) and the TRIED_LOG untried variant "does
   c(PG(2,p^k)) for p > C behave like the prime case".
2. **What the characteristic buys.** It buys F_p-subspaces, i.e. collinear additive cosets of size p^e (fibres of
   x ↦ x^Q − mx). Lemma D makes their cost ≥ p+1, or 1+2^e in characteristic 2. Hence for C < p the
   fixed-characteristic mechanism is invisible, in PG(2,p) and in PG(2,p^r) alike.
3. **The inverse step required.** The missing step of waves 30–32, "bounded loads ⇒ intermediate-scale structure",
   takes this precise form here: *cap C ⇒ char(q) ≤ F(C)*. The proved examples show F(C) ≥ C−1 is needed (p odd,
   C = p+1). Prop. C shows the step cannot be done through exact two-character sets. Prop. E shows that even in
   characteristic 2 the additive route is rigid (caps 5 and 6 depend on parity of r and on minimum-size linear sets).
   None of this gives the step.
4. **Window position.** The fixed-characteristic examples sit at |S| = 2q (A) or 3q−1 (B), near the lower end of the
   window [~q, ~Cq] for C = p+1 (corrected in review; S_B has 3q−1 points). For p = 3 (C = 4), 2q is the centre of the
   cap-4 window |2s−4q−5| ≤ √(16q+17), so "lower edge" applies only for large C. This is where Rédei/lacunary
   methods act and where the repo's barriers (W16–W18) already apply. Nothing here acts at the centre |S| ≈ (C/2)q
   for large C.

## 8. Novelty and literature

- **Theorem A and the bound p+1:**
  - Boros 1988 reports p+1 with 2p^r points (p odd), Bruen–Fisher 1974 gives p = 3, and Illés–Szőnyi–Wettl 1991
    reports 5 (r even) and 6 (r odd) for q = 2^r.
  - None of these papers was read here (only reported in PRIOR_ART and in the Szőnyi survey via plasma).
  - The proofs and witnesses for p ≥ 5 and for characteristic 2 were not found in the repo or in the literature read
    (for p = 3 the mechanism is in W25-nondesarguesian §3). The constructions are probably the classical ones (Boros
    1988, Bruen–Fisher 1974, Illés–Szőnyi–Wettl 1991) or close to them, which are the likely prior art; they are not
    claimed as new.
  - Asgarli–Ghioca–Yip, arXiv:2510.15332 (intro read by the reviewer), state Boros k ≤ p+2, Bruen–Fisher k ≤ 5 and
    ISW k ≤ 6 (r even) / 7 (r odd) in the convention "every line meets B in fewer than k points". In the cap
    convention used here these are p+1, 4, 5 and 6: the two conventions differ by one, and there is no discrepancy.
- **Prop. C:** the arithmetic is standard (Tallini Scafati). The closed form D = m²E and the r ∈ {1,2} argument
  for p = 3 were not found in the sources read.
- **Prop. D:** standard (Polverino, Lavrauw–Van de Voorde; W12 Prop. L).
- **Prop. E:**
  - Uses De Beule–Van de Voorde (abstract of arXiv:2005.10931 read).
  - Jena–Van de Voorde 2005.10931 and Napolitano–Polverino–Santonastaso–Zullo 2201.02003 construct and classify
    minimum-size linear sets on PG(1,q^n). Whether a rank-5 F_2-linear set of size 17 with all weights ≤ 2 exists
    in PG(1,32) should be checked there (not done).
  - Sziklai arXiv:2610.28002 (abstract read) settles the last case of "few directions ⇒ subfield-linear". At
    primes this again says that a function determining < (p+3)/2 directions is linear. Theorem A's graphs determine
    (q−1)/(p−1) directions each.
- arXiv searches for "sets of type", "two-character" and "Tallini Scafati" returned nothing relevant.

## 9. Files

- `scripts/gf.py`: GF(p^r) tables and the line-load counter (affine (m,b) lines, vertical lines, line at infinity).
- `scripts/constructions.py`: Theorem A, Theorem B, the Hermitian unital and the Baer subplane, with spectra.
  Output: `constructions_output.txt`.
- `scripts/type1n.py`: Prop. C enumeration.
- `scripts/sat_shape.py`: two-graph shape at primes; blocking subsets of S_B.
- `scripts/verify_prime_sets.py`: independent re-check of SAT witnesses.
- `scripts/char2_dirs.py`, `scripts/char2_random.py`: Prop. E data.

## 10. TRIED_LOG entry draft

### W33-type1n-primepowers — Characteristic picture: type (1,n) sets, two-graph constructions, c bounded per characteristic
- **Wave / dir:** wave 33, 2026-12-12_wave33_type1n_primepowers
- **Direction:** framing / YES-in-fixed-characteristic / NO-lens
- **Method & exact parameters:**
  - Explicit constructions with proofs:
    - (A) S_A = {(x,x^Q)} ∪ {(x,νx^Q)} ∪ {(0:1:0)}, Q = p^e, e | r, e < r, Q ≥ 3, ν ∉ (F_q^*)^{Q−1}.
    - (B) q = 2^r: three graphs c_i x² with c1+c2+c3 = 0, plus (0:1:0).
  - Verified by a load counter at q = 9..729 (A) and q = 4..512 (B), plus unital and Baer at p = 2, 3, 5, 7.
  - Type (1,n) discriminant D = m²((m−3)(m+1)t² + 2(m+1)t + 1), with an enumeration for p ≤ 47, r ≤ 14.
  - Char-2 additive two-graph lemma (|D_f ∩ D_g| ≤ cap, plus De Beule–Van de Voorde) and direction-set sampling
    at q = 32 (200k maps).
  - CaDiCaL SAT for the two-graph ("Boros") shape at p = 7, 11, 13, 17 and for cap-5 subsets of S_B at
    q = 8, 16, 32.
- **Outcome:**
  - SOLID: S_A is blocking of size 2q with loads {1,2,3,Q,Q+1}, so c(PG(2,p^r)) ≤ p+1 (p odd) and
    c(PG(2,4^s)) ≤ 5.
  - SOLID: S_B is blocking of size 3q−1 with loads {1,2,3,4,6}, so c(PG(2,2^r)) ≤ 6 for all r: a proof and
    witnesses for the ISW value, previously only reported. W1-B02's PBD bound 14 = 2·6+2 rested on it.
  - SOLID: no type (1,4) set in PG(2,3^r) for r ≥ 3, and no type (1,3) set for q ≥ 8. Type (1,p^e+1) for
    p ≤ 47, r ≤ 14 only at Baer and unital sizes. So fixed-characteristic caps need intermediate loads.
  - SOLID (known): linear sets have a load ≥ p+1; additive two-graph sets too (step to p+1 added in review).
  - SOLID (exhaustive computation, review): at q = 32, min |D_f| with weights ≤ 2 is exactly 19 over all 2^25
    F_2-linear maps, so no additive two-graph set at q = 32 has cap 5 (scope: graphs meeting only at the origin,
    rest on ℓ∞). S_B has no cap-5 subset at q = 8 (exhaustive), 16, 32 (solver verdicts here).
  - DATA: the two-graph shape at primes is SAT at (7,4), (11,5) and (13,5) (29 points), so it realises
    c(PG(2,13)) = 5 (Q13 pipeline; human-review audit items pending). Timeouts at (11,4) and (17,5).
- **Why it stopped:**
  - The lens reduces #1159 (Desarguesian part) to "c bounded as char → ∞". Additive structure costs ≥ p and is
    invisible for C < p, so PG(2,p²) and PG(2,p) look alike.
  - The needed step "cap C ⇒ char ≤ F(C)" is the same missing inverse step as in waves 30–32.
  - The examples sit at |S| = 2q (A) or 3q−1 (B), near the lower end of the window for C = p+1.
- **Untried variants:**
  - Exhaustive minimum of |D_f| for F_2-linear maps with weights ≤ 2 at q = 128, using the
    minimum-size-linear-set classifications (2005.10931, 2201.02003) (later: q = 32 done exhaustively in review).
  - Three-graph mixes of x² and x⁴ type in characteristic 2.
  - Is c*(5) ≤ 5? That is, a cap-5 family in PG(2,5^r) for all r, e.g. via F_5-linear sets plus deletions. Same
    question for c*(2) = 4?
  - Two-graph shape at p = 11 (C = 4) and p = 17..23 (C = 5) with longer runs and a DRAT certificate.
  - Read Boros 1988 and Illés–Szőnyi–Wettl 1991 to compare the constructions.
