# Review of deepen.md: W54-propO-char3 (adversarial)

Reviewer compute: about 9 CPU-minutes (1 core, nice 19). All checks use new code written for this review: GF(3^r) and PG(2,q) with standard (x:y:z) coordinates, a separate Prop-TP CP-SAT model, a full CP-SAT model, an exact-incidence census of centres, and a prime-side Prop O check. None of it imports gfq.py or w54.py. The code is kept in the session scratchpad, not in the repo. The only repo file I touched is this one, and I committed nothing.

Coordinate note: the scripts write points as (w:x:y). The "(0:1:0)" used in memo, review and deepen is therefore the horizontal direction, which is (1:0:0) in standard (x:y:z). It does not lie on y² = x³ + …. With that reading every claim checks out. It is only a notation hazard, but memo §2 should say once which convention it uses.

## Independent checks run

| check | q / p | result |
|---|---|---|
| Two-graph T₃: line-load distribution | 9, 27, 81 | N₁ = (2q² − 2q + 6)/3, N₂ = q, N₃ = 2q − 2, **N₄ = (q−1)(q−3)/3** (exact at all three q). Tangent degrees {1², (q/3)^{2q−2}}, \|T₃\| = 2q |
| Off-T₃ points on no 4-secant | 9, 27, 81 | **exactly one**, the vertical direction (0:1:0) (x:y:z). It lies on no tangent at a point with q/3 tangents |
| Prop TP, bijective centre, every point of each gM allowed as fallback (stronger than deepen's K random fallbacks), C = 6 | 27 (4 g), 81 (3 g) | yields 8, 9, 9, 8 at q = 27 (OPTIMAL); 23, 21 at q = 81 (OPTIMAL); every set re-verified: loads in 1..6, E-points with a tangent 8–12 and 22–23. **Matches 9 and 23** |
| Same, C = 5 | 27 / 81 | yields 4–6 (OPTIMAL) / UNKNOWN after 60 s. Matches "exists at 27, none found at 81" |
| Same, C = 4 | 27 (2 g) | **INFEASIBLE (proved)**, even with all fallbacks |
| Over-cap hypergraph H and α(H), bijective centre | 243 (1 g) | \|H\| = 94 (model 121.5); α(H) ≥ 54 (0.222q), CP-SAT bound 79. Matches deepen_alpha (51–54) |
| Full CP-SAT, SSbij | 9, C = 4 | OPTIMAL, all 10 E-points essential, \|S\| = 22, re-verified |
| Full CP-SAT, SSbij | 27, C = 6 | OPTIMAL, all 28 essential, \|S\| = 87, re-verified |
| Half-cubic arc {x(P) non-square} on y² = x³ + x | 27 | \|A\| = 14, max line load 2: an arc |
| Prop O bij route on the stored p401_K9_krmu set (y² = x³ + b, centre (1:0:0), 3 random g) | 401 | k_max = 200; S′ cap 12, min load 1, **ex1 = 200**, 200 E-points with a tangent, in all 3 runs. Matches |
| All centres O ∉ E, 3 j = 0 curves + 5 random curves per prime | p ≡ 1 mod 3, p = 7..79 | centres with a₀ ≤ 3 exist at p = 7, 13, 19, 31; **none at p = 37..79**. min a₀ ≥ (p+1−6√p)/3 in every case |
| Census population (census_ilp.tsv) | p ≥ 100 | 74 rows, 17 with T_max ≥ 0.1p; the 8 rows at p ≥ 461 have k_max/p = 0.013–0.038. Matches |

## Per-claim verdicts

### §0: review edits 1–5

1. **Applied: CONFIRMED.**
   - memo.md verdict 5, §6, the ROUTE line and the TRIED_LOG draft now say "primality / no proper subfield / p > C − 4". The census wording is narrowed and carries the Weierstrass caveat.
   - BB′ cites Blokhuis–Brouwer 1986. The gfq.py header is fixed, and gfq.py matches the W52 copy apart from that line.
   - Caveat check: in char 3 a supersingular E has no 3-torsion, so E(F_q)/3E(F_q) = 0 and every degree-3 class is 3·(rational point). Rational flexes therefore always exist, and only ordinary curves with 3 | #E(F_q) can lack one. The caveat is correct.
2. **BARRIERS drafts: NEEDS EDIT.** Two phrases in the drafts are wrong; see §1.3 and §2.3 below.
   - "the yield is heuristically Θ(√(q log q))" should keep "heuristic, construction-specific".
   - "The +3 version is therefore unavailable there" is contradicted by the data.

### (B) §1: prime-side test

3. **Pre-registered claim PASS at p = 401: CONFIRMED.** Independent code reproduces cap 12 = C + 3 and 200 points on exactly one tangent. That is already ≥ 0.2p in S′ itself, with no pruning needed (W52 Lemma 0(c)). Not new: W52 prop_o.txt line 85 has the same set, 207 → 225 → 277.
4. **bij route at every p ≡ 2 mod 3: CONFIRMED.** Cubing is a bijection, so a₁ = p + 1. This is elementary.
5. **"At p ≡ 1 mod 3 no smooth cubic has a centre with a₀ ≤ 3, p large": CONFIRMED, and sharper than stated.** The open item "explicit Chebotarev constant not computed" can be closed.
   - Let Z → P¹ be the discriminant double cover, of genus ≤ 2. Z(F_p) has 2 points over each a₀- or a₃-fibre, 0 over each a₁-fibre and 1 over each rational simple branch point (a₂). Hence a₁ = (p + 1 − a₂ + t_Z)/2 with |t_Z| ≤ 4√p, up to O(1) from totally ramified fibres.
   - Combine with the counting identity 3a₀ + 2a₁ + a₂ = 2(p+1) + t_E. This gives **a₀ ≥ (p + 1 − 6√p)/3 − O(1)** for every S₃ centre.
   - So a₀ ≤ 3 is impossible for p ≡ 1 mod 3, p ≳ 61. In the C₃ (Kummer) case a₀ = 2(p−1)/3.
   - The data fit tightly:
     - the best-a₁ centres sit at the Weil edge: a₁ − (p+1)/2 = 37 vs 2√p = 39.8 at p = 397, and 17 vs 20.1 at p = 101;
     - min a₀ is above the bound at every prime;
     - exhaustive centres at p ≤ 79 show a₀ ≤ 3 at p ≤ 31 only.
   - "C₃ ⇒ j = 0" is elementary: the deck transformation fixes the fibres of a line pencil, so it is a projectivity of order 3 with a fixed point on E.
6. **"So the cost is C + 4 to C + 5" / "the cheapest smooth-cubic version costs +4 or +5" / BARRIERS draft "the +3 version is therefore unavailable": INCORRECT as worded.**
   - deepen's own table shows rep at cap C + 3 for p ≡ 1 mod 3 twice: p = 103 (C = 7, cap 10) and p = 127 G36 (C = 8, cap 11).
   - Prop TP (§2.1) itself says the cost "can be smaller".
   - What is true: the a₀ ≤ 3 *guarantee* (Prop O_gen (d)) is unavailable, the guaranteed bound is +5, and the observed cost is +3..+5.
7. **"k = (p−1)/3 + 1 for kr3 sets at 193, 271, 277, 397; (p−1)/2 + 1 for krmu at 401": PARTLY WRONG (nit).**
   - The stored k_max values are 65, 91, 92, 132 and 200. The formula fits p = 193 and 271.
   - For p = 277, 397 and 401 the value is (p−1)/3 or (p−1)/2, without the +1.
8. **Census population claims (17/74, none past 401, ≤ 0.04p at p ≥ 461): CONFIRMED.**
9. **Ess_pr formulation and its consequences (i)–(iii): CONFIRMED** as restatements of Theorem E′, W52 Prop O and BB′.
   - "Trivially implied by NO_C" is correct.
   - "Not separating / uninformative about the asymptotic hypothesis" is correct and is the honest reading.
   - Nit: in "Compatible with every known non-prime counterexample … C ≥ p + 6", the alternative C ≥ p + 6 is redundant, since it implies p ≤ C − 4.

### (A) §2: characteristic 3, C ∈ {4, 5, 6}

10. **Prop TP (a)–(d): CONFIRMED.**
    - d_M ∉ gT because gM ∩ gT = {O}. Distinct d_M lie on distinct lines through O.
    - Lines through O other than the gM have load |L ∩ T| − 1 ∈ [1, C₀ − 1] and contain no D-point. gM ∩ S′ = {d_M}, so d_M is forced into every blocking subset.
    - It is elementary and close to implicit in Prop O. Novelty is minor.
11. **Half-cubic arc: CONFIRMED.** A + A + A ⊆ A and 0 ∉ A, so no three points of A are collinear (tangent cases included). Classical, and correctly credited.
12. **§2.3 counting formulas: INCORRECT in the O(q) terms; the conclusion N₄ = q²/3 + O(q) is CONFIRMED.**
    - Since \|T₃\| = 2q, Σ_L \|L ∩ T₃\| = 2q(q+1), not (2q+1)(q+1).
    - N₁ = 2q²/3 − 2q/3 + 2, not 2q²/3 + 2.
    - The non-tangent lines number q²/3 + 5q/3 − 1 and carry load 4q²/3 + 8q/3 − 2.
    - Exactly: N₄ = (q−1)(q−3)/3, N₃ = 2q − 2, N₂ = q (checked at q = 9, 27, 81). This exact form is cleaner and should replace the text.
13. **Over-cap criterion at C = 6 with the bijective centre (B = 4 and 3 D-points): CONFIRMED.** B ≤ 4 and \|L ∩ D\| ≤ 3 when D ⊆ E. Corollary: yield ≤ α(H) for every choice of fallbacks.
14. **Finite (1..6)-sets with 9 / 23 essential points at q = 27 / 81: CONFIRMED** (independent model, optimal for each g, re-verified).
    - The **≥ 33 at q = 243** is a solver lower bound for one g.
15. **"Yield decays as q grows" / "0.33 → 0.28 → 0.14q": NOT ESTABLISHED (overstated).**
    - The 0.14q at q = 243 is a time-limited CP-SAT incumbent with bound 57 = 0.23q.
    - On the same class, α(H), which caps the yield and would equal it if fallbacks were free, is ≥ 51–54 = 0.21–0.22q at q = 243 (deepen_alpha.txt and my run). At q = 729 it is ≥ 0.147q with no non-trivial upper bound.
    - The proven numbers are therefore 0.33q (q = 27) and 0.28q (q = 81), then an interval [0.14, 0.33]q at q = 243 and nothing at q = 729. That is consistent with slow decay but does not show it.
    - The random model's own constant predicts α ≈ (q/3)·√(108 ln(q/54)/q): about 0.27q at q = 243, 0.21q at 729 and 0.14q at 2187. The decay is too slow to see below q ≈ 2000.
    - The Θ(√(q log q)) law stays a HEURISTIC (as labelled in §3), but the summary, the verdict and the BARRIERS draft should not present the data as showing decay.
16. **C = 4: "heuristic, none found" can be UPGRADED.**
    - A Prop-TP transversal at C = 4 needs every d_M to lie on no 4-secant of gT. Exactly one off-T₃ point has that property (the vertical direction; checked at q = 9, 27, 81, and it lies on no tangent of a q/3-tangent point).
    - So C = 4 transversals on T₃ do not exist, for every g and every cubic, at q ≤ 81. CP-SAT with all fallbacks proves infeasibility at q = 27.
    - A proof for all q needs only the uniqueness of that point.
17. **C = 5 heuristic (about a third of lines have B = 4, so a transversal of size q/3 is impossible for large q): PLAUSIBLE.**
    - The first-moment count q^k (2/3)^{k²/2} → 0 for k = q/3 supports it.
    - The deepen wording "independent set of size O(log q)" is the right order but the wrong object: one point is chosen per line, so it is a transversal problem.
18. **Full CP-SAT at q = 9 and 27: CONFIRMED** (SSbij reproduced: all 10 at C = 4 for q = 9; all 28 at C = 6 for q = 27).
    - "Small-field effect" is an interpretation, not a fact. A non-T₃ family of (1..6)-sets of size about 3q with Θ(q) essential cubic points is exactly what §2.4 lists as open, and q = 27 gives no evidence either way.
19. **Verdict 3 conclusion "the data say it [smooth Ess(6) in char 3] does not fail": INCORRECT (overclaim).** It contradicts deepen's own §2.4: the data are T₃-specific, give a "weak, construction-specific indication", and say "nothing about (1..6)-sets in general". It should read "no T₃-based construction found shows it failing". "p > C − 4" stays the stated condition, and it is untested at (p, C) = (3, 6).
20. **"C = 7 natural limit refined": CONFIRMED** (finite-q transversals at C = 6 and, at q = 27, C = 5).
21. **Hygiene: CONFIRMED.**
    - Nothing was committed. The BARRIERS_INDEX.md and TRIED_LOG.md modifications predate this lead or come from another run; this directory did not touch them.
    - Outputs are small.
    - The compute claim (~48 CPU-min) is plausible from the logged timings.

## REQUIRED edits

1. In the verdict, §1.3, the §0 BARRIERS draft and the TRIED_LOG draft, replace "the cost is C + 4..C + 5" and "the +3 version is unavailable" with: "the a₀ ≤ 3 guarantee is unavailable. The guaranteed cost is +5, and the observed cost is +3..+5 (cap C + 3 at p = 103 and 127 G36)."
2. In verdict 3, replace "the data say it does not fail" with "no T₃-based construction shows it failing (construction-specific)".
3. In the verdict, the (A) table, the BARRIERS draft and the TRIED_LOG draft, mark q = 243 as "yield ∈ [33, 57] for the best g; α(H) ≥ 54 = 0.22q". Drop "decays" as a data claim and keep it as heuristic only.
4. In §2.3, correct the counts: Σ = 2q(q+1), N₁ = (2q² − 2q + 6)/3, N₄ = (q−1)(q−3)/3, N₃ = 2q − 2, N₂ = q.
5. In §1.4, fix the heavy-point formula: k = (p−1)/3 (+1 only at p = 193, 271) and k = (p−1)/2 at p = 401.

Optional:
- Replace the "open: explicit Chebotarev constant" item with the bound a₀ ≥ (p + 1 − 6√p)/3 − O(1) (Weil on the genus-≤ 2 discriminant cover), which gives p₁ ≈ 61.
- Upgrade C = 4 within T₃ from heuristic to "proved at q ≤ 81 (unique 4-secant-free point); a general proof needs only that uniqueness".
- State the (w:x:y) coordinate convention once.

## Verdict

GO as a barrier refinement once required edits 1–3 are made. (B) re-confirms the W52 finite-p violations and adds an explicit Weil bound for a₀ at p ≡ 1 mod 3. (A) gives a correct elementary Prop TP and verified finite (1..6)-sets in char 3, but no asymptotic statement. The decay at C = 6 is heuristic, and the numerics do not yet show it.

SURVIVES AS ROUTE TO PROOF: no — (B) only re-finds finite-p Ess violations at p ≡ 2 mod 3 (already in W52) and Ess is asymptotic; (A) leaves char 3 at C ≤ 6 open, with a T₃-specific and only heuristically decaying yield; nothing touches the "bounded loads ⇒ structure" step at primes in the 2p..Cp window.
