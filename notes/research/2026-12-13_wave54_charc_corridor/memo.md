# Wave 54: the char > C lane — tangent concentration and essential smooth-cubic points when p > C

Status: research memo, reviewed (review.md); DATA / NO — the pre-registered HIT at q = 169 (r = 2, deviation from the lens' r = 3) is verified but behaves exactly like the prime controls; the p³ case is NOT decided. Review edits R1–R9 applied.

**Lens.** W52-bounded-tangent review, required edit 2: Theorem 5 (S_A + Prop O) refutes the smooth essential lemma at q = 5^odd with C = p + 4. Proofs that assume char > C are not excluded. Test: at q = p³, p ∈ {7, 11, 13}, C ≤ p − 4, look for (1..C)-sets with
- (T) a point on ≥ δq tangents, or
- (E) ≥ δq essential points on a smooth cubic.

δ = 0.1 is pre-registered. Complete subfield (Baer / subgeometry) pieces are excluded. A hit kills "p > C" proofs; a clean miss should come with a proof sketch.

**Verdict (short).**
1. **The p³ cases the lens names were not decided (solid / data).**
   - p = 7: the strong lane C ≤ p − 4 is empty (F1): C ≤ 3, but c(PG(2,q)) ≥ 4 for q ≥ 5. The lane p > C (C ≤ 6) exists at q = 343 and is UNTESTED, because it lies below the local-search frontier C = 10.
   - p = 11, 13: no (1..C)-set with C ≤ p − 4 was reached by a single-seed 60-s local search (≈ 10⁵ iterations). This is a budget statement, not a measurement of a frontier.
     - q = 1331: hard-cap local search leaves 1348 uncovered lines at C = 12 (60 s), and 197937 at C = 7.
     - q = 2197: 212955 uncovered lines at C = 9.
     - There is no Singer-subgroup symmetry to exploit: q² + q + 1 = 1772893 is prime at q = 1331, and equals 3 · 1609669 at q = 2197.
     - No (1..C)-set with C < p is known at either q.
   - The weak lane C ≤ 10 at q = 1331 (C = 10: 20620 uncovered lines after 60 s) is a feasible longer-budget target and was not attempted.
   - So at p³ there is neither a hit nor a miss.
2. **Pre-registered HIT at r = 2 (deviation from the lens' r = 3) inside the lane at q = p² (data, verified independently).** In PG(2,169) (p = 13, C = 9 = p − 4):
   - (T) a (1..9)-set of 676 points with a point on **85 = 0.503q** tangents;
   - (E) a (1..9)-set of 723 points containing **119 = 0.704q** points of the smooth Fermat cubic, each essential (each on ≥ 1 tangent);
   - the δ = 0.1, 0.2, 0.3 levels of both searches succeed in seconds.
   - Complete F_p-sublines, hence full subgeometries / Baer subplanes / F_p-linear Rédei sets, are excluded automatically (F2 below); partial subgeometry pieces (≤ C points per subline) are not.
   - The review reduced both sets to minimal (1..9)-sets (672 and 714 points); k(0) = 85 is preserved and all 119 cubic points stay essential.
   - (E) has little discriminating power at this size: at |S| ≈ 4.3q, C = 9, 99% of points (714/723) are essential and a cubic adds ≤ 3 per line. The meaningful test is (E) near the lower edge (|S| ≲ 2.5q), untried.
   - The prime controls p = 167 and 173 behave identically: (T) up to 0.509q, (E) up to 0.701q.
   - At q = 121 (C = 8, p > C) and its controls p = 113, 127, (T) reaches 0.30–0.32q and (E) 0.50q.
   - **Primes and prime squares with p > C cannot be told apart** in any run. The hit kills no proof class beyond those already killed by prime data (controls p = 167, 173 for (T); W52 union + pruning at primes up to 1229 for (E)), except proofs restricted to non-prime q.
3. **Concentration is a size effect (solid + data).**
   - Column bound F5: a point with k tangents forces |S| ≤ 1 + (C−1)(q+1−k).
   - Blokhuis–Brouwer (F4): a minimal set of size 2q − s forces k ≥ s + 1 at every point.
   - (Data / heuristic.) The forced searches succeed up to the column bound at the sizes local search produces (≈ 4q at C = 9, ≈ 3.8q at C = 8), and fail beyond it, in primes and prime squares alike. F5 does not forbid sets below these sizes; the failures are search failures at the sizes the search prefers.
   - Concentration is invisible to the first two line-load moments and to LPs on the load distribution (F6); for SDP / type-based strengthenings this is heuristic.
   - A "bounded concentration lemma" BCL(C, δ) in char > C implies the lower-edge bound |S| ≥ (2−δ)q + 2 (F4). That bound is open at primes (W42) and in the lane.

ROUTE TO PROOF: no. Tangent concentration and essential smooth-cubic points cost nothing up to the column bound, in the char > C lane and at primes alike. Excluding them asymptotically would need the lower-edge theorem plus a non-moment "bounded loads ⇒ structure" input. That is the known gap; char > C adds nothing visible.

## 0. Definitions and pre-registration

- q = p^h. A *(1..C)-set* S meets every line in 1..C points. A *tangent* at t ∈ S is a line L with L ∩ S = {t}, and k_t is the number of tangents at t. A point is *essential* iff k_t ≥ 1.
- *Lane*: p > C. The strong lane is C ≤ p − 4. That is the parameter range in which Prop O (W52) turns a (T)-hit into an (E)-hit at C + 3 < p, when q ≡ 2 mod 3.
- **BCL(C, δ)** (bounded concentration lemma): for q ≥ q0(C), no (1..C)-set has a point with ≥ δq tangents.
- **Ess(C, δ)** (W49/W52, smooth form): for q ≥ q0(C), no minimal (1..C)-set has ≥ δq essential points on one smooth cubic. A non-minimal set is reduced to a minimal one without losing essential points (W52 Lemma 0(c)), so a hit for non-minimal sets is enough.
- Pre-registered threshold: δ = 0.1. A *hit* is an explicit, independently verified set in the lane with (T) or (E) ≥ 0.1q.

## 1. Elementary facts in the lane

**F1 (solid; the p = 7 strong lane is empty).** The strong lane needs C ≥ 4, because c(PG(2,q)) ≥ 4 for q ≥ 5 (moments; OVERVIEW). So p ≥ 8, hence p ≥ 11. At q = 343 the strong lane (C ≤ 3) is empty. The weak lane at q = 343 is C ≤ 6; it exists, lies below the local-search frontier (C = 10 there, §3), and is UNTESTED.

**F2 (solid, trivial; complete sublines are excluded automatically).** If C ≤ p, a (1..C)-set contains no p + 1 points of one F_p-subline: they are collinear, so the line would have load ≥ p + 1. Hence S contains:
- no subgeometry PG(2, p^e) with e | h, e < h, in particular no Baer subplane at h = 2;
- no subline of any such subgeometry;
- no F_p-linear blocking set of Rédei type (W33: additive F_p-structure forces a line with ≥ p points).

So the subfield constructions of W33 (S_A, cap Q + 1 ≥ p + 1) and Theorem 5 of W52 are outside the lane. F2 excludes complete F_p-sublines, hence full subgeometries / Baer subplanes / F_p-linear Rédei sets. Partial subgeometry pieces (e.g. a large subset of a Baer subplane with ≤ C points per subline) are **not** excluded, so the lens' exclusion of Baer pieces holds only for complete pieces.

**F3 (classical consequence; solid modulo Szőnyi 1997).**
- Statement: in the lane (C ≤ p), every (1..C)-set in PG(2, p^h) has |S| ≥ 3(q+1)/2.
- Proof: let S₀ ⊆ S be minimal blocking. S₀ is again a (1..C)-set. Suppose |S₀| < 3(q+1)/2. By Szőnyi (1997, the 1 mod p theorem; PRIOR_ART) every line meets S₀ in 1 mod p points. Loads are ≤ C ≤ p, so every load is 1. Then |S₀|(q+1) = q² + q + 1 = q(q+1) + 1, which is impossible. ∎
- Consequence: the lower edge in the lane is the same as at primes (Blokhuis). The small subfield blocking sets (size q + q/p + 1, …) are invisible.

**F4 (solid modulo Blokhuis–Brouwer 1986, as in W52 Cor. BB).**
- Statement: if S₀ is a minimal (1..C)-set of size 2q − s, then every point of S₀ lies on ≥ s + 1 tangents.
- Hence BCL(C, δ) implies that every (1..C)-set has |S| ≥ (2−δ)q + 2.
- In the lane, F3 and F4 together give: sets of size in [1.5q, (2−δ)q) are automatic (T)-hits. Any proof of BCL in char > C contains a proof of the asymptotic lower edge (2−δ)q. That statement is open at primes: the finite lower-edge lemma is false (2p − 7 witnesses, W42), and its asymptotic form is unproved.

**F5 (solid, trivial; column bound).**
- Statement: if t ∈ S has k tangents, then q ≤ |S| − 1 ≤ (C−1)(q + 1 − k), so k ≤ q + 1 − (|S| − 1)/(C − 1).
- Proof: the q + 1 − k non-tangent lines through t partition S \ {t}, each with ≤ C − 1 points. For the lower bound, take a point x ≠ t on a tangent; the q other lines through x partition S \ {t} and each must be blocked. ∎
- With the moment window |S|/q ≤ (C + √(C² − 4C))/2 (from Σ(n−1)(C−n) ≥ 0), δ-concentration is compatible with every size up to (1−δ)(C−1)q. So F5 is not an obstruction. F5 bounds |S| from above only; it does not forbid sets of size ≤ 409 / 428 / 1549 in the failed cases (§3), so it does not by itself explain the search failures (data / heuristic, see §3b).

**F6 (SOLID for inequalities in the first two load moments and for LPs on the load distribution; HEURISTIC for SDP / type-based strengthenings).**
- Coordinates: put t = (0:1:0). Then S \ {t} lies in the q + 1 − k "columns" (lines through t) X₀, with column contents Y_c, |Y_c| ≤ C − 1.
- For each slope m whose point at infinity is not in S, the translates Y_c − mc (c ∈ X₀) cover F_q with multiplicity ≤ C.
- Over the non-vertical lines, Σ n = q|A| and Σ n(n−1) = |A|² − Σ_c |Y_c|². These differ from the unrestricted case only through Σ_c |Y_c|² ≤ (C−1)|A| = O(q), against main terms of order q².
- The tangent count τ ≥ k = δq is negligible against the q²-scale moment slack (f₁ can be up to 2/3 at |S| = 2q, C ≥ 4).
- So no inequality built from the first two load moments (or an LP on the load distribution) can exclude δ-concentration unless it already excludes all (1..C)-sets. The same for SDP strengthenings with O(1)-size types (W19, W33-sdp) is heuristic, not proved here (§5).

**Corollary (proof corridor; heuristic).** A proof of BCL or Ess in char > C must:
- (a) contain the asymptotic lower-edge theorem at (2−δ)q (F4);
- (b) use non-moment structure (F6);
- (c) use more than "no complete subfield pieces", which is automatic (F2);
- (d) beat the finite data. At primes the strongest bounds come from prime data, not from this memo: the controls p = 167, 173 for (T), and W52 union + pruning (≥ 0.4p essential smooth-cubic points in 64/92 runs, p up to 1229) for (E). The q = 169 data add only q0(9) > 169 for proofs restricted to non-prime q.

This is the standing "bounded loads ⇒ intermediate-scale structure" gap. The lane condition p > C enters only through F2 and F3, and both already hold at primes.

## 2. Method

- **Singer model** (`dset.py`). PG(2,q) = F_{q³}*/F_q* = Z_N with N = q² + q + 1. Use a primitive polynomial of degree 3h over F_p and the line W = F_q + F_q ω, and set D = {i mod N : ωⁱ ∈ W}. Built for q = 113, 121, 127, 167, 169, 173, 343, 1331, 2197 (and 4913, not used); |D| = q + 1 is asserted.
  - `verify.py` is independent of the search code. It checks the full planar difference property (every nonzero difference exactly once) for the stored D files. It computes all line loads and all tangent degrees by FFT correlation.
- **Search** (`hc_singer.c`). Hard-cap weighted tabu search: the wave-38 tl.c / wave-28 hk.c move, re-implemented on implicit Singer lines. It can freeze points in or out:
  - forced tangents: point 0 in S, and kf random lines through 0 with all their other points forbidden;
  - forced essential cubic points: `cubic_prep.py` maps Singer indices to coordinates. ωⁱ = a + bω + cω² gives (a:b:c), an F_q-linear chart in which D = {c = 0}. The script picks m points A of the Fermat cubic x³ + y³ + z³ (smooth for p ≠ 3) and for each a ∈ A a line L_a with L_a ∩ A = {a}. A is frozen in, the rest of every L_a is frozen out. Every a ∈ A is then essential in any solution.
- `ls_light.c` is a memory-light variant for q ≥ 1331. It is weaker than hc and was used once.
- **Controls.** Primes next to each prime power: 113 and 127 for 121; 167 and 173 for 169. Unconstrained runs (kf = 0) for each.
- **Compute.** One core, nice 19, about 25 CPU-min in total; big files kept outside the repo. Every run is listed in `out/results.txt`, `out/run1331.txt`, `out/run343.txt` and `out/kf_limit.txt`.

## 3. Results

### 3a. p³ (the lens' cases)

| q = p³ | strong lane C ≤ p−4 | weak lane C ≤ p−1 | best run (cap, time, uncovered lines) | local-search frontier |
|---|---|---|---|---|
| 343 (p = 7) | empty (F1) | C ≤ 6 | C = 9, 30 s: 507; C = 10: found | 10 |
| 1331 (p = 11) | C ≤ 7 | C ≤ 10 | C = 7: 197937; 10: 20620; 11: 7103; 12: 1348 (60 s each, one seed); 13 (light, 60 s): 1145 | not reached by one 60-s seed (budget artefact; C = 12 still improving at 19 s) |
| 2197 (p = 13) | C ≤ 9 | C ≤ 12 | C = 9, 60 s: 212955 | not measured |

- At q = 343, out of the lane (C = 10 > p), forcing still costs nothing:
  - kf = 35 (0.108q) and 103 (0.303q) are found at C = 10;
  - kf = 172 (0.50q) fails, because F5 then needs |S| ≤ 1549 against the local-search size ≈ 1600.
- **Status: UNTESTED.** No (1..C)-set with C < p was reached at any p³ by a single-seed 60-s local search (≈ 10⁵ iterations); none is known in the literature read. The first untried target is the weak lane C ≤ 10 at q = 1331 with a longer multi-seed budget (C = 10 left 20620 uncovered lines after 60 s). After that, q = 17³ = 4913 (C ≤ 13); its difference set is built, but it was not run (memory and time; §6). The lane p > C (C ≤ 6) at q = 343 is also untested.

### 3b. Lane at q = p² with prime controls (pre-registered criterion)

Forced tangents, seed 1, 10 s per run (abridged):

| q | C | kf = 0: k_max/q | kf ≈ 0.1q | ≈ 0.2q | ≈ 0.3q | ≈ 0.5q | ≈ 0.7q |
|---|---|---|---|---|---|---|---|
| 167 (prime) | 9 | 0.060 | found 0.120 | found 0.204 | found 0.311 | found 0.509 | fails |
| **169 = 13²** | **9 = p−4** | 0.053 | **found 0.101** | found 0.201 | found 0.302 | **found 0.503** | fails |
| 173 (prime) | 9 | 0.052 | found 0.110 | found 0.202 | found 0.295 | found 0.491 | fails |
| 113 (prime) | 8 | 0.080 | found 0.124 | found 0.230 | found 0.319 | fails | – |
| 121 = 11² | 8 (p−3) | 0.083 | found 0.107 | found 0.215 | found 0.298 | fails (seeds 1–4) | – |
| 127 (prime) | 8 | 0.079 | found 0.118 | found 0.197 | found 0.283 | fails | – |

- At C = 8, q ≈ 170 nothing is found for any kf. The frontier there is C = 9.
- (Data / heuristic.) The failures occur at the column bound F5 for the sizes the search prefers; F5 does not forbid smaller sets (e.g. at q = 343, kf = 172 the run failed at size 1520 < 1549):
  - q = 169, kf = 119 needs |S| ≤ 409; the search reached size 409 with 1151 uncovered lines;
  - q = 121, kf = 61 needs |S| ≤ 428 ≈ 3.5q, while (1..8)-sets from the search have ≈ 3.8q points.
- The q = 169, kf = 85 hit was reproduced with seeds 2–4 (sizes 676, 675, 678). Note 676 ≤ 1 + 8 · 85 = 681, so it is essentially at the column bound.

Forced essential Fermat-cubic points (m points, each with a forced tangent; 20 s): every instance is found, with all m points essential:

| q | C | m (fraction of q) |
|---|---|---|
| 169 | 9 | 17 (0.10), 51 (0.30), 85 (0.50), 119 (0.70) |
| 167 | 9 | 17, 51, 84, 117 (0.70) |
| 173 | 9 | 18, 52, 87 (0.50) |
| 121 | 8 | 13, 37, 61 (0.50) |
| 113 | 8 | 12, 34, 57 |
| 127 | 8 | 13, 39, 64 |

The 0.70q ceiling is that of the greedy choice of A and L_a in `cubic_prep.py` (the forbidden lines start to cover E), not of the search.

**Stored witnesses** (`out/witnesses/`, with their difference sets; re-verified by `verify.py`, and independently by the review with trace-defined Desarguesian lines). The stored sets are not minimal; the review verified greedy minimal reductions (tangent85 → 672 points with k(0) = 85; fermat119 → 714 points with all 119 cubic points essential; p167 → 661 points with k(0) = 85). Witness format: line 1 a header comment, then one Singer index per line. Fix-file format (`q169_fermat119_fix.txt`): line 1 = "m #forbid", line 2 = the m frozen-in cubic points A (Singer indices), line 3 = the frozen-out (forbidden) points.

| file | lines with load 0 / 1 / 2 / … / 9 | tangents | other data |
|---|---|---|---|
| `q169_C9_tangent85.txt`: PG(2,169), \|S\| = 676, loads 1..9 | 0 / 2657 / 4580 / 5508 / 5381 / 4271 / 2910 / 1744 / 1088 / 592 | 2657 | k(0) = 85 = 0.503q; every other point has k ≤ 9 |
| `q169_C9_fermat119.txt` (+ `q169_fermat119_fix.txt`): \|S\| = 723, loads 1..9 | – | – | 119 Fermat-cubic points in S, all essential (tangent degree mean 3.82, max 8); 714 of 723 points essential |
| `p167_C9_tangent85.txt` (control): \|S\| = 664, loads 1..9 | – | – | k(0) = 85 = 0.509q |

**Pre-registered verdict: HIT at r = 2 (deviation from the lens' r = 3)** in the strong lane, for both (T) and (E), at q = 13². The data cannot distinguish primes from prime squares at any δ. The essential-cubic hit does not need Prop O, so the condition q ≡ 2 mod 3 is irrelevant here (169 ≡ 1 mod 3).

## 4. What the hit kills and what it does not

- **Killed (beyond prime data: only proofs restricted to non-prime q):**
  - Primes p > C lie in the lane. The controls p = 167, 173 (T) and W52 union + pruning at primes up to 1229 (E, prior: W52 union_prune) already kill finite-threshold char > C proofs of BCL / Ess at least as far as this memo does.
  - The q = 169 contribution is: no difference between p² and primes in the lane at q ≈ 170. It kills no proof class beyond those already killed by prime data, except proofs restricted to non-prime q (BCL(9, 0.1) or Ess(9, 0.1) for non-prime q with threshold q0 ≤ 169).
  - The hope that "char > C" or "no complete subfield pieces" alone forbids concentration at moderate q was already dead at primes; F2 makes the second automatic, and the hit satisfies it.
- **Not killed:** asymptotic statements with q0(C) > 169. These include the lane versions with q0 polynomial in C, such as the W42 threshold p ≥ 2C⁴ (13122 at C = 9).
  - The finite data cannot reach them.
  - The column bound shows concentration is limited only by size. So an asymptotic BCL in char > C contains the asymptotic lower-edge statement (F4), which is open everywhere outside small characteristic.
- **Not tested:** r = 3 in the strong lane (§3a), and the lane p > C (C ≤ 6) at q = 343. The lens' literal p³ question stays open; the p³ case is NOT decided. Nothing in the data or in F1–F6 suggests r = 3 behaves differently from r = 2 or from primes once p > C. This is heuristic, and it repeats the W33 / W12 "PG(2,p^r) looks like PG(2,p) for cap-C sets with p > C" reading.

## 5. Status labels

- **SOLID:**
  - F1, F2 (complete sublines only), F5 (as an upper bound on |S|), F6 for the first two load moments and LPs on the load distribution (elementary);
  - F3 and F4, modulo the classical theorems of Szőnyi 1997 and Blokhuis–Brouwer 1986, both cited in the repo;
  - the verified witnesses at q = 169 (two) and p = 167 (one);
  - the Singer difference sets (planarity checked in full for every stored D).
- **DATA:**
  - forced-tangent and forced-cubic success tables at q = 113, 121, 127, 167, 169, 173, 343;
  - the p³ frontier measurements at 343, 1331, 2197 (one seed, fixed budgets; "not found" is not evidence of non-existence);
  - the failures at 0.5–0.7q coincide with the F5 column bound at search sizes (data / heuristic: F5 does not forbid smaller sets, so this is not an explanation).
- **HEURISTIC:**
  - the proof-corridor corollary (a)–(d);
  - F6 for SDP / type-based strengthenings (W19, W33-sdp);
  - "r = 3 behaves like r = 2 and like primes in the lane".
- **REFUTED (at finite q; primes already gave this):** "a set with p > C and no complete subfield pieces cannot carry ≥ 0.1q tangents at a point, or ≥ 0.1q essential smooth-cubic points". Counterexamples are verified at q = 169 with C = 9 = p − 4 (HIT at r = 2, deviation from the lens' r = 3).
- **UNTESTED:** the strong lane at q = p³, p = 11, 13 (not reached by single-seed 60-s search), the weak lane C ≤ 10 at q = 1331 with a longer budget, the lane C ≤ 6 at q = 343, and q = 17³ = 4913 (not run).

## 6. Novelty and relation to earlier work

- Not found in the repo or the literature read:
  - the forced-tangent and forced-essential-cubic searches and their prime / prime-square comparison;
  - the forced-tangent concentration ≈ 0.5q at primes and at p², up to the column bound;
  - F3/F5/F6 written out (F5 itself is trivial; its use as an "explanation" of the ceiling is heuristic);
  - the p³ budget numbers.
- Partly a repeat: forced-(E) at primes repeats W52 union + pruning in substance; F4 (BCL ⇒ lower edge) is W52's Cor. BB without the Prop O step.
- F3 is a direct consequence of Szőnyi's 1 mod p theorem (classical; probably folklore). F2 is trivial; it is the W33 fact "additive structure forces a line with ≥ p points" seen from the cap side.
- Relation to W52: this is the test the W52 review asked for in its edit 2. Prop O was not needed; (E) was forced directly. S_A and Theorem 5 were not re-derived.
- Relation to W38-fixedchar-falsifier and W30-sumproduct (deepen): those ran cap-4 at q = 25, 49, 121 (none found). Here the cap sits at the local-search frontier, and the question is concentration, not existence.
- Not done:
  - the weak lane C ≤ 10 at q = 1331 with a multi-seed, long budget (first untried target);
  - q = 17³ = 4913 in the strong lane (C ≤ 13). It needs a symmetric or orbit search, or a much faster local search (about 24M points).
  - Torus- or Frobenius-invariant searches at q = 1331, 2197.
  - Prop O transfer at q ≡ 2 mod 3 in the lane (first case 11³).

## 7. Files

`scripts/` (run `sh run_all.sh WORKDIR` from `scripts/`; WORKDIR is a scratch directory for large files):
- `dset.py`: Singer difference set for PG(2, p^h).
- `hc_singer.c`: hard-cap tabu search, with forced tangents and frozen point lists.
- `ls_light.c`: memory-light search for large q.
- `cubic_prep.py`: Singer-to-coordinate chart, Fermat points and forced tangent lines.
- `verify.py`: independent FFT verification of loads and tangent degrees, and of essential cubic points.
- `run_all.sh`: all runs.

`out/`:
- `results.txt` (abridged RESULT lines), `run1331.txt`, `run343.txt`, `kf_limit.txt`;
- `witnesses/`: the three verified sets, the cubic freeze list and six difference sets.

## TRIED_LOG entry draft

### W54-charC-corridor — Char > C lane: tangent concentration and essential smooth-cubic points at p > C (HIT at r = 2, deviation from the lens' r = 3)
- **Wave / dir:** wave 54, `2026-12-13_wave54_charc_corridor/` (memo.md; scripts/dset.py, hc_singer.c, ls_light.c, cubic_prep.py, verify.py, run_all.sh; out/results.txt, run1331.txt, run343.txt, kf_limit.txt, witnesses/)
- **Direction:** NO (test of the W52-review "char > C" escape for BCL / smooth Ess); data plus elementary lemmas.
- **Method & exact parameters:**
  - Singer models of PG(2,q) for q = 113, 121, 127, 167, 169, 173, 343, 1331, 2197; difference sets checked for full planarity.
  - Hard-cap weighted tabu search (the W38 tl.c move on implicit Singer lines), with forced tangents at a point: kf ≈ 0.1/0.2/0.3/0.5/0.7q.
  - Forced essential Fermat-cubic points: m ≈ 0.1–0.7q, each with a frozen tangent line.
  - Prime controls next to every prime power. Pre-registered δ = 0.1.
  - p³ frontier runs: q = 1331 at C = 7, 10–13 (60 s), q = 2197 at C = 9, q = 343 at C = 9–11.
  - Independent FFT verification of the stored sets. About 25 CPU-min.
- **Outcome:**
  - p = 7: the strong lane C ≤ p − 4 is empty (F1). The lane p > C (C ≤ 6) exists at q = 343 and is UNTESTED (below the local-search frontier C = 10).
  - p = 11, 13 at p³: UNTESTED; not reached by a single-seed 60-s local search (≈ 10⁵ iterations; q = 1331: C = 12 leaves 1348 uncovered lines, C = 10 20620, C = 7 197937; q = 2197, C = 9: 212955). q² + q + 1 is prime at q = 1331, so there is no Singer-subgroup symmetry.
  - HIT at r = 2 (deviation from the lens' r = 3) in the strong lane at q = 13², C = 9 = p − 4, verified independently (including minimal reductions to 672 / 714 points):
    - a (1..9)-set of 676 points with a point on 85 = 0.503q tangents;
    - a (1..9)-set of 723 points with 119 = 0.704q essential points of the smooth Fermat cubic.
  - Prime controls 167 and 173 are identical (0.509q, 0.701q). q = 121, C = 8: 0.30q and 0.50q, the same as at primes 113 and 127.
  - SOLID elementary facts:
    - F2: C ≤ p excludes complete F_p-sublines, hence full subgeometries / Baer subplanes / F_p-linear Rédei sets (partial pieces are not excluded);
    - F3: |S| ≥ 3(q+1)/2 in the lane (Szőnyi 1 mod p);
    - F4: BCL(C, δ) ⇒ |S| ≥ (2−δ)q + 2 (Blokhuis–Brouwer);
    - F5: the column bound k ≤ q + 1 − (|S| − 1)/(C − 1); the failures (0.5–0.7q) sit at it for search sizes (data / heuristic, not an explanation);
    - F6: concentration is invisible to the first two load moments and LPs on the load distribution (solid); SDP / type-based part heuristic.
  - (E) has little discriminating power at |S| ≈ 4.3q (714/723 points essential).
- **Why it stopped:** pre-registered hit at r = 2. Concentration is identical at primes and prime squares; the hit kills no proof class beyond those already killed by prime data (controls p = 167, 173; W52 union + pruning up to 1229), except proofs restricted to non-prime q. An asymptotic char > C proof of BCL/Ess must contain the open lower-edge theorem and a non-moment structure input (the standing gap). The literal p³ test was not decided (single-seed 60-s budget only). ROUTE TO PROOF: no.
- **Untried variants:**
  - weak lane C ≤ 10 at q = 1331 with a multi-seed, long budget (first);
  - strong lane at q = 17³ = 4913 (C ≤ 13) with a faster or symmetric search;
  - the lane C ≤ 6 at q = 343;
  - torus- or Frobenius-invariant searches at q = 1331, 2197;
  - Prop O transfer in the lane at q ≡ 2 mod 3 (first case 11³);
  - concentration and (E) near the lower edge (sets of size ≤ 2.5q) in the lane.
