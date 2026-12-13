# Wave 54, deepen: W54-propO-char3. Characteristic 3 at C = 4, 5, 6, and the prime-side test of Prop O_gen

Status: research memo, reviewed (review_deepen.md); barrier refinement only — (B) re-finds W52's finite-p Ess violations, (A) leaves char 3 at C ∈ {4, 5, 6} open (C = 6 decay heuristic only). Review_deepen required edits 1–5 applied.

Inputs: memo.md and review.md in this directory. This file adds to memo.md and does not replace it.

Coordinate convention: the scripts write points as (w:x:y). "(0:1:0)" in memo, review and this file is therefore the horizontal direction, (1:0:0) in standard (x:y:z) coordinates; it does not lie on y² = x³ + ….

**Verdict (short).**
1. **Review edits 1–5 applied** (§0). The proof condition is again "primality / no proper subfield / p > C − 4". The census wording is narrowed and carries the Weierstrass / 3-torsion caveat. The BARRIERS row texts are drafted in §0; BARRIERS_INDEX.md itself is not edited. Blokhuis–Brouwer is cited as Bull. LMS 18 (1986). The gfq.py header is fixed.
2. **(B) Prime-side test: the pre-registered claim holds at p = 401, but it carries no new information.**
   - Claim: at least 0.2p essential smooth-cubic points at cap ≤ C + 5.
   - Result at p = 401: cap 12 = C + 3, with 200 points on exactly one tangent (0.499p), and 207–276 essential cubic points (0.52–0.69p) in minimal subsets.
   - It works only because 401 ≡ 2 mod 3, which gives a bijective centre on a j = 0 cubic. This is the W52 Prop O situation; W52 already recorded 225 essential points at cap 12 at p = 401.
   - At every p ≡ 1 mod 3 (p large) the condition a₀ ≤ 3 **cannot** be met. The minimum a₀ over 9000 sampled centres runs from 20 (p = 103) to 97 (p = 397); Chebotarev with S₃ monodromy gives a₀ ≈ (p+1)/3 (review_deepen: explicitly a₀ ≥ (p + 1 − 6√p)/3 − O(1)). So the a₀ ≤ 3 guarantee (Prop O_gen (d)) is unavailable there. The guaranteed cost is +5, and the observed cost is +3..+5 (cap C + 3 at p = 103 and 127 G36).
   - The yield survives the repair. At p = 397 the set has cap 13 and 91 points on exactly one tangent (0.23p); minimal subsets have cap 12 and 113–293 essential cubic points.
   - All 17 tangent-heavy witnesses (k_max ≥ 0.1p) violate Ess(C+5, 0.1) at finite p.
   - Ess is asymptotic, so these examples only bound p₀(C, δ) from below. What remains of "Ess at primes" is stated in §1.4.
3. **(A) Characteristic 3, C ∈ {4, 5, 6}: not closed. There is a finite-q construction at C = 6; a decaying yield is a heuristic, not shown by the data.**
   - *Transversal Prop O (Prop TP, solid).* Prop O_gen does not need the whole of E(F_q). One point d_M on each tangent image gM suffices, and every d_M is then essential. The cost in C is the load that D adds on lines that are already heavy.
   - *Data.* With the char-3 two-graph (cap 4, q/3 tangents) this gives (1..6)-sets with these numbers of essential smooth-cubic points:
     - q = 27: 9 (0.33q);
     - q = 81: 23 (0.28q);
     - q = 243: yield ∈ [33, 57] for the best g (time-limited CP-SAT incumbent 33 = 0.14q, bound 57 = 0.23q); α(H) ≥ 54 = 0.22q (review_deepen).
   - The proven values are 0.33q (q = 27) and 0.28q (q = 81); at q = 243 only the interval [0.14, 0.23]q is known, and nothing at q = 729. This is consistent with slow decay but does not show it; the random model predicts decay too slow to see below q ≈ 2000.
   - Over all three cubic classes, the best yields are 7–9 at q = 27, 17–23 at q = 81, and 27–33 at q = 243.
   - *Heuristic (it matches the data).* The obstruction is a 3-uniform hypergraph with q²/486 + O(q) edges on q/3 vertices. The measured edge counts are 10–15 at q = 81, 96–120 at q = 243 and 1074–1081 at q = 729. Heuristically (random-hypergraph model, construction-specific), the yield is Θ(√(q log q)) = o(q).
   - *C = 5 and C = 4.* No transversal was found at q ≥ 81 for C = 5. At C = 4, T₃-transversals do not exist at q ≤ 81 (review_deepen: exactly one off-T₃ point lies on no 4-secant; CP-SAT proves infeasibility at q = 27).
   - *Small q.* The full CP-SAT at q = 27 finds (1..6)-sets in which **every** point of the cubic is essential (28, 28, 24 points). For C = 4 and 5 it finds only 2–7 such points (not proved optimal). At q = 9 everything is possible already at C = 4.
   - *Conclusion.* No bound on essential points for C ≤ 6 is proved. The heuristic picture is: C = 4 gives none, C = 5 gives none, C = 6 gives o(q), C = 7 gives q/3 (Theorem C3E). This keeps "p > C − 4" as the right proof condition in characteristic 3. If smooth Ess(6) failed asymptotically in char 3, the condition would have to become p > C − 3; no T₃-based construction shows it failing (construction-specific; "p > C − 4" is untested at (p, C) = (3, 6)).

ROUTE TO PROOF: no. (B) only re-finds, at p ≡ 2 mod 3, the W52 finite-p violations, and Ess is asymptotic. (A) leaves char 3 at C ≤ 6 open, with T₃-specific, only heuristically o(q) yields. Neither touches "bounded loads ⇒ structure" at primes in the 2p..Cp window.

---

## 0. Review edits 1–5 (applied)

The edits are in memo.md (in place, not overwritten), except the BARRIERS rows: the task forbids editing other repo files, so their text is drafted here.

1. **Proof condition.** "char > C − 6" is replaced by "primality / no proper subfield / p > C − 4 (as in W52)". The change is made in verdict 5, §6, the ROUTE line and the TRIED_LOG "Why it stopped" entry. Char 3 fails exactly from C = 7 = p + 4. The general-p failure C ≥ p + 6 is weaker and of the same kind.
2. **Census wording.** Verdict 2, the §2 table header and the TRIED_LOG outcome now say "sampled curves (2–4 per type and q)". They quote the review's exhaustive Weierstrass census:
   - at q = 9 (648 curves) and q = 27 (18954 curves), a bijective centre exists ⇔ a₂ = 0 and −a₄ is a non-square;
   - such a curve has exactly one centre, (0:1:0).

   Caveat added: a smooth plane cubic without a rational flex is not a Weierstrass model. This can happen only for ordinary curves (3-torsion structure), so "none for ordinary curves" is exhaustive only over Weierstrass models. The general statement rests on the cited monodromy argument.
3. **BARRIERS rows (drafts for the maintainer):**
   - Row "Smooth essential-cubic lemma Ess …": replace "Char 3 is open (Prop O has no bijective centre on smooth cubics there; S_A with Q = 9 also has Θ(q) tangents), not 'safe'." by:

     "Char 3: smooth Ess FAILS for C ≥ 7 at every q = 3^r, r ≥ 2 (W54: y² = x³ − νx, ν a non-square, has the bijective centre (0:1:0); the two-graph has exactly q/3 tangents per point). It is open only for C ∈ {4, 5, 6}. W54-deepen: transversal Prop O gives (1..6)-sets with 9 / 23 essential smooth-cubic points at q = 27 / 81 and a yield in [33, 57] for the best g at q = 243 (α(H) ≥ 54 = 0.22q); an o(q) yield (Θ(√(q log q))) is heuristic and construction-specific, not shown by the data. Every q = p^r (r ≥ 2) fails for C ≥ p + 6 (Prop O_gen). The proof condition 'primality / no proper subfield / p > C − 4' is unchanged."
   - Row "Reduction of Ess to NO …": append:

     "W54 Prop O_gen (conic repair, +5) and Cor BB′ extend Prop O / Cor BB to all q, with constant 2δ; U1 is reduced only in the small-set regime. At p ≡ 1 mod 3 (p large) no smooth cubic has a centre with a₀ ≤ 3 (sampled min a₀ ≥ 20 for p ≥ 103; Weil bound a₀ ≥ (p + 1 − 6√p)/3 − O(1)). So the a₀ ≤ 3 guarantee is unavailable there: the guaranteed cost is +5 and the observed cost +3..+5 (cap C + 3 at p = 103 and 127 G36); the repaired version yields 0.17–0.30p on the tangent-heavy witnesses (W54-deepen). Cor BB is Blokhuis–Brouwer, Bull. LMS 18 (1986); arXiv 1508.06020 is Bishnoi–Clark–Potukuchi–Schmitt."
   - Also replace "Cor BB (arXiv 1508.06020 Cor. 6.10)" in that row by "Cor BB (Blokhuis–Brouwer 1986)".
4. **Citation.** Cor BB′ in memo.md now cites A. Blokhuis, A. E. Brouwer, "Blocking sets in Desarguesian projective planes", Bull. London Math. Soc. 18 (1986) 132–134. arXiv 1508.06020 is identified as Bishnoi–Clark–Potukuchi–Schmitt, a later paper.
5. **gfq.py.** The header now reads "copied from wave 52 scripts, unchanged except for this docstring line". The files table in memo.md says the same.

## 1. (B) Prime-side test of Prop O_gen

### 1.1 Set-up (`scripts/deepen_prime.py`, `out/deepen_prime.txt`)

**Witnesses.** Every stored set in the W54 tangent census (`2026-12-13_wave54_tangent_census/out/census_ilp.tsv`, read-only) with p ≥ 100 and k_max ≥ 0.1p. That is 17 sets at 15 primes, p = 101..401. t is the point of maximal tangent degree in the stored set.

**Routes.**
- **bij** (p ≡ 2 mod 3 only).
  - Curve: E: y² = x³ + b with b ≠ 0. This is smooth with j = 0, and supersingular since p ≡ 2 mod 3.
  - x ↦ x³ is a bijection of F_p, so O = (0:1:0) is a bijective centre (a₀ = 0, a₁ = p + 1). This is the analogue of Fact B3 and the same mechanism as W52's Fermat centres.
  - Cost: Prop O_gen (a), +3.
- **a₀ ≤ 3.** Search 6 random smooth curves y² = x³ + ax + b (a, b ≠ 0), with 1500 random centres each. Take the best a₁ among centres with a₀ ≤ 3; this would give cost +3 via Prop O_gen (d).
- **rep.** Take the best-a₁ centre overall and apply Prop O_gen (b) (conic repair, cost ≤ +5).

**Measurements.** Best of 12 random g. Record:
- the cap of S';
- ex1, the number of E-points of S' with exactly one tangent;
- minimal subsets under three deletion orders (random, E-points first, non-E first), with their cap, essential E-points and ex1.

The assertion "no Prop-O point loses essentiality" held in every run.

### 1.2 Results

| p (mod 3) | C | k_max (/p) | route | a(O) = (a₀,a₁,a₂,a₃) | S' cap | ex1 in S' (/p) | minimal sets: cap; ess E (/p) |
|---|---|---|---|---|---|---|---|
| 101 (2) | 7 | 14 (0.14) | bij | (0,102,0,0) | 10 | 14 (0.14) | 9–10; 18–66 (0.18–0.65) |
| 101 | | | rep | (24,68,2,8) | 11 | 13 | 9–10; 15–71 |
| 103 (1) | 7 | 24 (0.23) | rep | (20,69,0,15) | 10 | 19 (0.18) | 9–10; 23–89 (0.22–0.86) |
| 103 G36 (1) | 7 | 22 (0.21) | rep | (26,69,0,9) | 11 | 17 | 10–11; 23–65 |
| 113 (2) | 7 | 28 (0.25) | bij | (0,114,0,0) | 10 | 30 (0.27) | 10; 31–94 |
| 127 torus (1) | 7 | 30 (0.24) | rep | (27,83,1,17) | 11 | 23 (0.18) | 9–11; 29–74 |
| 127 G36 (1) | 8 | 18 (0.14) | rep | (29,83,2,14) | 11 | 14 | 9–11; 15–105 |
| 131 (2) | 7 | 35 (0.27) | bij | (0,132,0,0) | 10 | 35 (0.27) | 10; 36–107 |
| 139 (1) | 7 | 36 (0.26) | rep | (32,88,0,20) | 11 | 25 (0.18) | 10–11; 33–103 |
| 193 (1) | 8 | 65 (0.34) | rep | (46,122,0,26) | 12 | 50 (0.26) | 11–12; 60–169 |
| 199 (1) | 8 | 72 (0.36) | rep | (45,124,1,30) | 13 | 52 (0.26) | 11–12; 64–179 |
| 223 (1) | 8 | 96 (0.43) | rep | (61,136,1,26) | 13 | 66 (0.30) | 11–12; 78–139 |
| 239 (2) | 8 | 105 (0.44) | bij | (0,240,0,0) | 11 | 105 (0.44) | 11; 107–201 (0.45–0.84) |
| 239 | | | rep | (62,145,0,33) | 13 | 69 (0.29) | 12; 81–197 |
| 241 (1) | 8 | 90 (0.37) | rep | (65,146,1,30) | 13 | 61 (0.25) | 12–13; 76–164 |
| 271 (1) | 8 | 91 (0.34) | rep | (77,163,1,31) | 13 | 60 (0.22) | 12–13; 73–193 |
| 277 (1) | 8 | 92 (0.33) | rep | (73,167,1,37) | 12 | 60 (0.22) | 11–12; 74–216 |
| **397** (1) | 8 | 132 (0.33) | rep | (97,236,0,65) | 13 (C+5) | 91 (0.23) | 12; 113–293 (0.28–0.74) |
| **401** (2) | 9 | 200 (0.50) | **bij** | (0,402,0,0) | **12 (C+3)** | **200 (0.499)** | 12; **207–276 (0.52–0.69)**, ex1 174–200 |
| 401 | | | rep | (116,232,1,53) | 14 (C+5) | 125 (0.31) | 13; 148–282 (0.37–0.70) |

**Centres with a₀ ≤ 3.** None were found on any random curve at any prime, including those ≡ 2 mod 3. The minimum a₀ in 9000 centres grows with p: 17 (p = 101), 20 (103), 27 (127), 45 (193), 55 (223), 69 (271), 97 (397), 112 (401). This is about 0.5–0.84 × (p+1)/3.

### 1.3 The pre-registered claim and its reading

**Claim (pre-registered):** at p = 401, Prop O_gen gives ≥ 0.2p (≥ 81) essential smooth-cubic points at cap ≤ C + 5 = 14.

**Outcome: PASS.**
- bij route: cap 12, 200 points on exactly one tangent; minimal subsets keep 207–276 essential cubic points.
- rep route: cap 14, 125 points; minimal subsets have 148–282.

So at the finite prime 401, Ess_K(12, 0.49) with K = 1 fails, and so does Ess(12, 0.5). Both are taken in the finite-q sense: the minimal sets found have cap 12.

**Why the +3 route works only at p ≡ 2 mod 3 (exact reason; solid modulo a cited monodromy fact).**
- Let O ∉ E and let π_O : E → P¹ be the projection, which has degree 3.
- If its geometric monodromy is S₃, Chebotarev for function fields gives a₀(O) = (p+1)/3 + O(√p). The Galois closure has genus 4 for 6 simple branch points (by Riemann–Hurwitz), so the error constant is explicit. This holds in particular for a₀ ≤ 3 once p is moderately large.
- If the monodromy is C₃, O is an outer Galois point, so j(E) = 0 and π_O is a Kummer cover t = u³ up to coordinates.
  - When 3 | p − 1, the Kummer fibres over F_p have 0 or 3 rational points away from the branch points. Then a₁ ≤ 2 and a₀ ≈ 2p/3.
  - When p ≡ 2 mod 3, cubing is bijective and O is a bijective centre (a₀ = 0).
- Hence at p ≡ 1 mod 3, for p beyond a small explicit bound, **no smooth cubic has a centre with a₀ ≤ 3**. So the a₀ ≤ 3 guarantee of Prop O_gen (d) is unavailable there: the guaranteed cost is +5 (conic repair), and the observed cost is +3..+5 (cap C + 3 at p = 103 and 127 G36 in the table above). The data agree: the observed min a₀ is ≥ 20 at all p ≥ 103.
- Review_deepen makes the bound explicit: via the discriminant double cover (genus ≤ 2) and Weil, a₀ ≥ (p + 1 − 6√p)/3 − O(1) for every S₃ centre, so a₀ ≤ 3 is impossible for p ≡ 1 mod 3, p ≳ 61 (exhaustive centres at p ≤ 79 find a₀ ≤ 3 only at p ≤ 31). "C₃ ⇒ j = 0" is elementary (the deck transformation is a projectivity of order 3 with a fixed point on E).

The "C₃ ⇒ outer Galois point ⇒ j = 0" step is the same citation as in memo §2; review_deepen gives the elementary argument above.

**Yield loss under repair.** Compared with bij at the same p (p = 239, 401), rep loses 35–40% of ex1 in S' (69 vs 105, and 125 vs 200). The cause is that a₁ ≈ 0.58–0.61(p+1) instead of p + 1, plus the best-of-g selection. Minimal subsets recover much of the loss through the W52 union + pruning effect: 148–282 vs 207–276 at p = 401.

### 1.4 Weighing, and what remains of "Ess at primes"

**These counterexamples are not new.**
- W52 already ran Prop O at p = 401 (Fermat cubic, cap 12, 225 essential points in a minimal set).
- W52 union + pruning gives ≥ 0.4p essential smooth-cubic points in 64/92 runs, and ≥ 0.15p in 82/92, at p = 11..1229. That holds for tangent-light witnesses too.
- So finite-p violations of Ess are generic at p ≤ 1229. They do not come from tangent-heavy points. The new content of (B) is only the p ≡ 1 mod 3 rows: smooth cubics at observed cost +3..+5 (guaranteed +5), where W52 had only the singular cuspidal cubic.

**Ess is asymptotic.** Ess(C, δ) is a statement for q ≥ q₀(C, δ), so no finite example refutes it. The data give lower bounds only:
- p₀(12, 0.5) > 401 (also for every C′ ≥ 12);
- p₀(12, 0.7) > 397;
- the W52 data give similar bounds at the other stored primes.

**Population (from the census, heuristic).**
- Tangent-heavy stored sets (k_max ≥ 0.1p): 17 of 74 at p ≥ 100, and **none at p > 401**. The 8 stored sets at p ≥ 461 all have k_max ≤ 0.04p.
- The heavy point is a single symmetry centre: stored k_max = 65, 91, 92, 132, 200, i.e. k = (p−1)/3 + 1 for the kr3 sets at p = 193, 271, k = (p−1)/3 at p = 277, 397, and k = (p−1)/2 for krmu at p = 401.
- Fixed-C families with a heavy point are not known at large p. Cap 8 is known only up to 461, and the cap-8 sets past 401 are tangent-light.

**The hypothesis that remains** (precise; not refuted, not proved):

> **Ess_pr(C, δ).** There is p₀ = p₀(C, δ) such that for every prime p ≥ p₀, every (1..C)-set in PG(2,p) has fewer than δp essential points on every smooth plane cubic. Minimality may be assumed or not; see W52 Lemma 0(c).

What is known about it:
- **Trivially implied by NO_C.**
- **Consequences, now valid at every prime:**
  - (i) Theorem E′: Ess_pr(C + 5, δ) ⇒ every (1..C)-set at a large prime has k_max ≤ (2δ + o(1))p.
  - (ii) For p ≡ 2 mod 3, W52 Prop O gives Ess_pr(C + 3, δ) ⇒ k_max ≤ δp + 1.
  - (iii) With Blokhuis–Brouwer, Ess_pr(C + 5, δ) ⇒ |S| ≥ (2 − 2δ)p − O(√p).
- **Proved equivalent to NO only on** U1 (via (i)) and on Prop F classes. On U2 (k_max → ∞ but o(p)) and U3 (bounded tangent degree, no linear free set) it is a different and unreduced statement: the "bounded loads ⇒ structure" gap.
- **Compatible with every known non-prime counterexample.** Those need p ≤ C − 4 (char 3 from C = 7; q = 5^odd from C = 9) or C ≥ p + 6. At primes p > C − 4 holds automatically for large p.
- **Compatible with the stored prime data.** All violations occur either with C growing (8–9 at p ≈ 400–1229, plus 3–5 for the Prop O cost) or at p ≤ 1229. Heavy points vanish from the stored population past 401.
- **Not separating.** Testing Ess_pr needs fixed-C families at unbounded p. The project's only candidates are the stored witnesses, whose cap grows. So the prime-side test is uninformative about the asymptotic hypothesis. This is the same conclusion W52 reached for its 92 runs.

## 2. (A) Characteristic 3 at C ∈ {4, 5, 6}

### 2.1 Transversal Prop O (Prop TP; solid, elementary)

**Prop TP.** Let T be a (1..C₀)-set in PG(2,q), t ∈ T with tangent set M_t (k = |M_t|), O any point, and g ∈ PGL(3,q) with gt = O. Let D = {d_M : M ∈ M_t} with d_M ∈ gM \ {O}; this is a *transversal* of the tangent images. Put S' = (gT \ {O}) ∪ D and B(L) = |L ∩ (gT \ {O})|. Then:
- (a) S' is blocking.
- (b) The loads are:
  - 1 on each gM;
  - ≤ C₀ − 1 on the other lines through O;
  - B(L) + |L ∩ D| on lines not through O.

  So S' is a (1..C)-set iff B(L) + |L ∩ D| ≤ C for every line L ∌ O.
- (c) Every d_M is essential in S' (gM ∩ S' = {d_M}), and stays essential in every minimal subset.
- (d) If E is any curve, the number of essential E-points produced is |D ∩ E(F_q)|.

*Proof.*
- **(a)** A line not through O meets gT in a point ≠ O. A line through O that is not some gM contains a point of gT \ {O}. Each gM contains d_M.
- **(b)** D lies on the lines gM, and two lines through O meet only in O. So a line through O other than gM contains no D-point, and gM contains exactly d_M.
- **(c)** gM ∩ gT = {O}, so gM ∩ S' = {d_M}. Deleting points never destroys a load-1 line (W52 Lemma 0(c)).
- **(d)** Immediate from (c). ∎

**Relation to Prop O_gen.**
- Prop O_gen (a) is the special case D ⊆ E(F_q), with the rest of E(F_q) added. Adding the rest only increases loads, so Prop TP is never worse.
- The cost is now max over L ∌ O of B(L) + |L ∩ D| − C₀, which is ≤ 3 for D ⊆ E and can be smaller.
- If D is contained in an *arc*, the cost is ≤ +2. A classical example: when |E(F_q)| is even, the non-trivial coset A of an index-2 subgroup of E(F_q) (flex origin) is an arc of size n/2, because three collinear points sum to 0 but a sum of three points of A lies in A. `deepen_arc.py` checks that A = {P : x(P) a non-square} on y² = x³ + x is an arc at q = 27, 243.
- But the tangent images whose E-point is not in A need fallback points, and those fallbacks reintroduce conflicts (§2.4).

### 2.2 Full CP-SAT at q = 9, 27 (`deepen_cpsat.py`, `out/deepen_cpsat_q{9,27}.txt`)

**Model.** Points x_P ∈ {0,1}, with 1 ≤ load ≤ C on every line. Tangent indicators t_{L,e} enforce x_e = 1 and load(L) ≤ 1. ess_e ≤ Σ_L t_{L,e}. Maximise Σ_e ess_e. Minimality is not needed, by Lemma 0(c). 1 worker, nice 19, 60 s per run at q = 9 and 90 s at q = 27.

**Curves.**
- SSbij: y² = x³ − νx (bijective centre);
- SSsq: y² = x³ + a₄x + 1 with −a₄ a square;
- ord: y² = x³ + a₂x² + a₄x + a₆ with a₂ ≠ 0.

| q | curve (\|E\|) | C = 4 | C = 5 | C = 6 |
|---|---|---|---|---|
| 9 | SSbij (10) | **10** opt | 10 opt | 10 opt |
| 9 | SSsq (16) | 15 opt | 15 opt | 15 opt |
| 9 | ord (15) | 13 opt | 15 opt | 15 opt |
| 27 | SSbij (28) | ≥ 4 (bound 28) | ≥ 7 | **28 opt** (\|S\| = 83) |
| 27 | SSsq (28) | ≥ 5 | ≥ 7 | **28 opt** (\|S\| = 82 minimal) |
| 27 | ord (24) | ≥ 2 | ≥ 5 | **24 opt** (\|S\| = 82) |

Reading:
- At q = 9 everything is possible already at C = 4. At q = 27, C = 6 allows every cubic point to be essential.
- These are small-field effects. A (1..6)-set at q = 27 has size ~3q, and the cubic has q + 1 points.
- They do not bear on the asymptotic statement. They do show that no proof of smooth Ess(6) in char 3 can have q₀ ≤ 27. For C = 4 and 5 at q = 27 the solver found only 2–7 essential cubic points; with bound 28, this proves nothing.

### 2.3 Transversal Prop O on the two-graph at q = 27..729

**Set-up** (`deepen_transversal.py`, `deepen_transversal2.py`, `deepen_alpha.py`, `deepen_arc.py`):
- T = T₃ (cap 4) and t a point with q/3 tangents (Lemma T3).
- O = (0:1:0) for SSbij; otherwise the best-a₁ centre among 400.
- For each tangent image, the options are its E-points or K random fallback points off E. The cap constraints are B(L) + |L ∩ D| ≤ C, and the objective is to maximise |D ∩ E|.
- At odd r an F₃-rational variant is also used: T₃ = graphs of ±x³, E: y² = x³ + x, t = (1:1:1), and all 432 maps g ∈ PGL(3,3) with g t = O.

| q | k = q/3 | over-cap lines of the all-E transversal at C = 6 (random g; model q²/486) | best yield C = 6: SSbij / SSsq / ord | C = 5 | C = 4 |
|---|---|---|---|---|---|
| 27 | 9 | 0–2 (1.5) | **9 (0.33q)** / 7 / 7, all proved optimal for their g | 5 / 4 / 4 (random g); **9** with F₃-rational g | none found |
| 81 | 27 | 9–13 (13.5); SSsq 1–6, ord 3–7 | **23 (0.28q)** / 18 / 22, optimal for their g | none found (K = 6 and K = 40, 20 s) | none found |
| 243 | 81 | 96–120 (121.5); F₃-rational g: min 65, median 115 | **yield ∈ [33, 57]** for the best g (α(H) ≥ 54 = 0.22q) / ≥ 27 (bound 45) / none found in 30 s | none found | none found |
| 729 | 243 | 1074–1081 (1093) | not solved (150 s, no hint); α(H) ≥ 107 found (not optimal) | – | – |

**The obstruction at C = 6 with the bijective centre (solid count, heuristic model).**
- In T₃ (|T₃| = 2q), Σ_L |L ∩ T₃| = 2q(q+1), and N₁ = (2q² − 2q + 6)/3 lines are tangents.
- So the q²/3 + 5q/3 − 1 non-tangent lines have total load 4q²/3 + 8q/3 − 2. Exactly (review_deepen, checked at q = 9, 27, 81): N₄ = (q−1)(q−3)/3, N₃ = 2q − 2, N₂ = q. In particular N₄ = q²/3 + O(q).
- With the bijective centre, D = {e_M} is forced. A line is over cap iff B(L) = 4 and L contains 3 points of D; `deepen_alpha.py` asserts this in every run.
- Random model: a load-4 line is an E-3-secant with probability ≈ 1/6, and all three of its points lie in D (k of n ≈ q points) with probability ≈ 1/27. That gives q²/486 over-cap lines, which matches 13.5 / 121.5 / 1093 against the measured 9–15 / 96–120 / 1074–1081.
- So the yield is the independence number of a 3-uniform hypergraph H on k = q/3 vertices with ~q²/486 edges (average degree ≈ q/54). For a random-like H this is Θ(k·√(log d / d)) = Θ(√(q log q)).
- Neither choosing g nor using fallbacks changes the order:
  - g ranges over ~q⁶ maps, and the edge count concentrates (F₃-rational g at q = 243: min 65 vs mean 115);
  - fallback points create their own conflicts with D-secants. The arc variant shows this: at q = 243 the greedy fails on 1–3 tangent images, with partial yields 11–23.
- **Heuristic conclusion:** transversal Prop O with T₃ gives o(q) at C = 6. It gives q/3 = Θ(q) at C = 7 (Theorem C3E, where all of E(F_q) can be added).

**C = 5 and C = 4 (heuristic).**
- At C = 5 a line with B = 4 may carry at most one D-point. About a third of all lines have B = 4, so D must avoid pairs on a fixed graph of density ≈ 1/3, which allows only O(log q) points. But a transversal needs k = q/3 points, so it cannot exist for large q. Data: none found at q = 81, 243; at q = 27 transversals exist.
- At C = 4 every point d_M lies on lines with B = 4 (about q/3 of the lines through a generic point), so no transversal exists. Data: none found at any q.

### 2.4 What is proved and what is not, in char 3 at C ≤ 6

- **Not proved:** any bound on the number of essential smooth-cubic points of (1..C)-sets, C ≤ 6, in PG(2,3^r). Such a bound would be a char-3 form of Ess and needs the same missing "bounded loads ⇒ structure" step. The cap-6 obstruction and Lemma T3 control only constructions built on T₃. They say nothing about (1..6)-sets in general.
- **Proved:**
  - Prop TP;
  - N₄(T₃) = q²/3 + O(q) (exactly (q−1)(q−3)/3, checked at q = 9, 27, 81);
  - the exact over-cap criterion at C = 6 with the bijective centre (B = 4 and three D-points);
  - the explicit finite (1..6)-sets above, all re-verified by load recomputation and assertion: 9, 23, 33 essential points (33 is a lower bound for one g at q = 243) at q = 27, 81, 243, and 28 at q = 27 from the full search.
- **Heuristic:** the yields Θ(√(q log q)) at C = 6, ≤ O(1) at C = 5 and 0 at C = 4 within the T₃-transversal class. This supports "smooth Ess in char 3 holds for C ≤ 6" only as a weak, construction-specific indication.
- **Open:** whether some (1..6)-family in char 3 not built on T₃ (other cap-4/5 sets, two-graph unions, Hermitian/Baer pieces at even r) has Θ(q) essential smooth-cubic points. If so, the proof condition would tighten to "p > C − 3" in char 3.

## 3. Status

- **SOLID:**
  - review edits 1–5;
  - Prop TP;
  - Lemma N₄ (T₃ has (q−1)(q−3)/3 load-4 lines; exact form verified at q = 9, 27, 81);
  - the over-cap criterion at C = 6;
  - "no smooth-cubic centre with a₀ ≤ 3 at p ≡ 1 mod 3, p large" (Chebotarev + Kummer, with the cited C₃ ⇒ Galois-point step);
  - the bij route at every p ≡ 2 mod 3 (y² = x³ + b);
  - all tabulated finite sets, re-verified.
- **NUMERICAL:**
  - the 17-witness prime test, including the pre-registered claim (PASS at p = 401);
  - min a₀ census;
  - CP-SAT at q = 9, 27;
  - transversal yields at q = 27, 81, 243;
  - over-cap counts at q = 27..729.
- **HEURISTIC:**
  - the random-hypergraph model and the Θ(√(q log q)) yield at C = 6;
  - the impossibility of transversals at C = 4, 5 for large q;
  - "heavy points occur only at symmetry centres of orbit sets" (census population).
- **REFUTED:** nothing new. The memo's "C = 7 is the natural limit of the method" is **refined**: it holds for the full-E union, while transversals reach C = 6 at finite q (decay of the yield is heuristic only).
- **OPEN:**
  - Ess_pr (§1.4);
  - smooth Ess in char 3 for C ∈ {4, 5, 6} beyond T₃-based constructions;
  - (closed by review_deepen: a₀ ≥ (p + 1 − 6√p)/3 − O(1), so p₁ ≈ 61.)

**Novelty** (not found in the repo / literature read):
- Prop TP and its char-3 data;
- the N₄ count and the q²/486 obstruction model;
- the a₀ census at primes.

The half-cubic arc (index-2 coset) is classical (arcs on cubic curves; Zirilli, Voloch; see Hirschfeld, *Projective Geometries over Finite Fields*). The bijective centre of y² = x³ + b at p ≡ 2 mod 3 is the same elementary mechanism as W52 Fact B(i).

## 4. Files and compute

`scripts/` (run from `scripts/`; Python 3 + numpy + OR-tools CP-SAT, 1 worker; the repo is read-only except for the memo.md edits and the gfq.py header line):

| script | output | content |
|---|---|---|
| `deepen_prime.py` | `out/deepen_prime.txt` | (B): 17 tangent-heavy prime witnesses; bij / a₀ ≤ 3 / rep routes; minimal subsets |
| `deepen_cpsat.py` | `out/deepen_cpsat_q9.txt`, `out/deepen_cpsat_q27.txt` | full CP-SAT maximising essential cubic points, C = 4..7 (q = 9), 4..6 (q = 27) |
| `deepen_transversal.py` | `out/deepen_transversal_q{27,81,81_K40,243,729}.txt` | Prop TP with CP-SAT on T₃, three cubic classes |
| `deepen_transversal2.py` | `out/deepen_transversal2_q27_C5.txt`, `_q27_C6.txt`, `_q243_C6.txt` | F₃-rational variant, greedy hints, 432 F₃-maps ranked |
| `deepen_alpha.py` | `out/deepen_alpha.txt` | over-cap hypergraph H and α(H) for the bijective centre, q = 81, 243, 729 |
| `deepen_arc.py` | `out/deepen_arc.txt` | half-cubic arc check and arc-greedy transversal, q = 27, 243 |

Compute: about 48 CPU-minutes in total (1 core, nice 19). The largest items are the q = 27 full CP-SAT (≈ 10 min), the q = 243 transversals (≈ 7 min) and q = 729 (≈ 4 min).

## 5. TRIED_LOG entry draft

### W54-propO-char3-deepen — char 3 at C = 4, 5, 6 (transversal Prop O, CP-SAT) and the prime-side test of Prop O_gen

- **Wave / dir:** wave 54 (deepen), `2026-12-13_wave54_propo_char3/` (deepen.md; scripts/deepen_*.py; out/deepen_*.txt). Review edits 1–5 were applied to memo.md.
- **Direction:** NO-lens; the essential cubic lemma Ess.
  - (A) close char 3 for C ∈ {4, 5, 6};
  - (B) test Prop O_gen / Theorem E′ on the tangent-heavy prime witnesses, with a pre-registered claim at p = 401.
- **Method & exact parameters:**
  - (B) 17 stored sets (p = 101..401, k_max ≥ 0.1p, from the W54 tangent census). Routes:
    - bij: p ≡ 2 mod 3, y² = x³ + b, centre (0:1:0);
    - a₀ ≤ 3 search: 6 curves × 1500 centres;
    - conic repair at the best-a₁ centre.

    Best of 12 g; minimal subsets under 3 deletion orders.
  - (A) Full CP-SAT at q = 9, 27 maximising the essential points of SSbij / SSsq / ordinary cubics, C = 4..6 (60–90 s, 1 worker).
  - (A) Prop TP (one point per tangent image instead of all of E(F_q)) on the char-3 two-graph:
    - q = 27, 81, 243 with CP-SAT (10–60 s per g);
    - the F₃-rational g family (432 maps);
    - the over-cap hypergraph at q = 27..729;
    - an arc (index-2 coset) variant.
  - About 48 CPU-min.
- **Outcome:**
  - (B) Pre-registered claim PASS at p = 401: cap 12 = C + 3, 200 points with exactly one tangent, 207–276 essential cubic points in minimal sets.
    - This is the W52 bijective-centre case (401 ≡ 2 mod 3), and W52 already had 225. Not new.
    - At p ≡ 1 mod 3 (p large) there are no smooth-cubic centres with a₀ ≤ 3 (min a₀ 20 → 97 for p = 103 → 397; Weil bound a₀ ≥ (p + 1 − 6√p)/3 − O(1)). So the a₀ ≤ 3 guarantee is unavailable: the guaranteed cost is +5, the observed cost +3..+5 (cap C + 3 at p = 103 and 127 G36).
    - Under repair the yield is 0.17–0.30p (p = 397: cap 13, 91; minimal sets 113–293).
    - All finite. Ess_pr is not refuted (p₀(12, 0.5) > 401 only). Tangent-heavy sets are absent from the stored population past p = 401.
  - (A) SOLID: Prop TP, the N₄ count for T₃ and the C = 6 over-cap criterion.
  - (A) DATA:
    - (1..6)-sets with 9 / 23 essential smooth-cubic points at q = 27 / 81 (0.33 / 0.28 q); at q = 243 the yield is in [33, 57] for the best g (α(H) ≥ 54 = 0.22q);
    - q = 27 full search: all 28 / 28 / 24 cubic points essential at C = 6; only 2–7 at C = 4, 5 (not proved optimal);
    - C = 5 transversals exist at q = 27 but none were found at q ≥ 81; at C = 4 T₃-transversals do not exist at q ≤ 81 (unique 4-secant-free off-T₃ point).
  - (A) HEURISTIC (construction-specific; not shown by the data): over-cap lines = q²/486 (measured 1074–1081 at q = 729 against 1093), giving a yield Θ(√(q log q)) = o(q) at C = 6.
- **Why it stopped:**
  - (B) The finite-p violations are generic (W52: 64/92 runs ≥ 0.4p) and say nothing about the asymptotic Ess_pr. Ess_pr is NO-equivalent only on U1 / Prop F classes.
  - (A) Char 3 at C ≤ 6 is still open. T₃-based constructions give o(q) at C = 6 only heuristically, and fail at C = 4, 5. A general bound needs the missing "bounded loads ⇒ structure" step.
  - The proof condition "primality / no proper subfield / p > C − 4" is unchanged.
- **Untried variants:**
  - Prop TP on other char-3 cap-4/5 sets (two-graph unions, x⁹ at q = 3^odd with gcd(e, r) = 1 at larger q, GTF);
  - transversals on several cubics sharing O;
  - an exact α(H) at q = 729, 2187 to test the √(q log q) law;
  - a fixed-C prime family with one heavy symmetry centre (would refute Ess_pr(C + 5, δ)).
