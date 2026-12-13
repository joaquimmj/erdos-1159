# Wave 60: algebraic inverse statements ("bounded loads ⇒ low-degree structure") for Strategy 2

Date: 13 December 2026. TRIED_LOG id: **W60-inverse-algebraic**. One core, nice 19, about 30 CPU-minutes in total
(census 25 min, the rest under 1 min). Scripts in `scripts/` (run them from that directory), raw output in `out/`.

Labels: **solid** (complete proof here, or a cited solid statement), **solid mod AGY** (complete given the count of
skew lines in the proof of AGY Thm 3.1), **solid (logic)**, **sketch**, **heuristic**, **data**, **open**,
**refuted**.

Status: research memo, reviewed (review.md; required edits 1–10 in the errata section below); Theorem A is a repeat of the W33-synthesis Closure Lemma (S*(C) ⇔ NO_C at large p); Theorem B (exact versions at degree p^θ, θ < 1/2) collapses to NO for a smaller cap; Prop. C has content only for C ≥ 22 (C′ = 4); "exactly one zone" is false (at least three zones remain, all hanging on Question-A-type statements); "S2 true in characteristic 3" rests on one configuration. Not a route to proof. Cites Asgarli–Ghioca–Yip, arXiv:2510.15332, Des. Codes Cryptogr. 94 (2026) 217 ("AGY").

## Errata after review.md (authoritative where they differ from the text below)

1. **Theorem A, Cor. A′, AGY check.** Main precedent: W33-synthesis (Closure Lemma: S ⊆ Γ ∪ E with Γ at most k curves of
   degree ≤ D, loads ≤ C, |E| < 3^{−k}p/2 ⇒ not blocking for p > p₁; and S*(C) ⇔ NO_C at large p, a reformulation).
   Theorem A is a **repeat of the W33-synthesis Closure Lemma (with 3^{−D/3} in place of 3^{−k})**; Cor. A′ is the
   W33-synthesis vacuity observation (and W59b M1). W30-stepanov Thm 7 is a secondary precedent.
2. **q = 27 (§0 row H, §9, §11, lead summary).** "Q_alg(4;6,0) holds at q = 27", "the inverse statement holds at
   q = 27" and "the S2 half is algebraically true at q = 27 / in characteristic 3" read: "holds for the stored q = 27
   set (one configuration; both stored sets are the same 54-point configuration); unknown for all (1..4)-sets of
   PG(2,27)".
3. **§9 / §11 repeats.** The two-cubic skew-line data (0 skew lines at q = 27, ≈ 1/9 at primes) and the observation that
   every known bounded-cap family is a union of non-reflexive curves are already in W33-synthesis (repeat). The ν = −1
   two-graph is a (1..4)-set only for r odd (−1 is a square in F_{3^r} for r even; q = 9 has max load 5); for all r
   use the W19 family with a suitable ν.
4. **Prop. C.** The threshold 4C′/(C−C′) reads 2C′/⌊(C−C′)/2⌋ (e.g. C = 9, C′ = 4 gives 4, not 3.2). Since δ is a
   fraction of |S|, δ ≥ 1 is vacuous: with C′ = 4 the first non-vacuous cap is C = 22 (k = 9, δ = 8/9), so **for
   4 ≤ C ≤ 21 Prop. C says nothing**. "As hard as an open NO exactly when" → "at least when". The zone bound
   "δ < 16/(C−4)" becomes "δ < min(1, 2C′/⌊(C−C′)/2⌋)" throughout (§0 row C, §5, §8, §11, §12). k ≥ 2 is not needed.
5. **Prop. D.** Vacuous only for degree bounds ≥ √(2C(p+1)) (θ > 1/2, or θ = 1/2 with constant ≥ √(2C)), not for
   "θ ≥ 1/2". Degrees in [p^{1/2−o(1)}, c√p], c < √(2C), form an uncovered zone (exact and robust), not covered by
   Theorem B; it hangs on the Question-A variant "linear-size K-arcs of size m > c²p/2 have D_0 > c√p".
6. **§8 "exactly one zone" is false.** At least three zones remain: (i) robust, degree p^θ with 0 < θ < 1/2,
   δ < min(1, 2C′/⌊(C−C′)/2⌋); (ii) bounded degree with δ_AGY ≤ δ < min(1, …) (the θ = 0 end of (i)); (iii) degree in
   [p^{1/2−o(1)}, √(2Cp)), exact or robust. All hang on Question-A-type statements with no mechanism.
7. **Prop. G / Question A.** A negative answer to Question A at (K, η) kills Q_{θ,δ}(C′+K) only for
   δ < η/(2(C′+K)) (up to (p+1)/p); the zone δ ∈ [η/(2C), min(1, …)) is untouched ("kills the last zone" withdrawn).
   "Necessary for Strategy 2" → "necessary for Q_{θ,δ}(C) (δ < η/(2C)) not to imply an open NO_{C′}". Remark:
   random or alteration constructions cannot answer Question A negatively (ηp random points have Θ(p²) lines of load
   > K), so linear-size K-arcs are necessarily highly non-random.
8. **Theorem B / §4.** k = 2 for any bounded degree (ε ∈ (2/3,1), r → ∞; optimal for this device); the formula
   k(0) = 3 is for degree ≤ p^0. "Every exact algebraic inverse statement below degree √p" → "at degree p^θ, θ < 1/2
   fixed" (k(θ) → ∞ as θ → 1/2).
9. **Prop. E.** It is an upper bound only; "R* reaches degree up to p^{1/6}, beyond AGY" reads "the R* class is
   contained in degree ≤ 3 + 2Cp^{1/6}". (Lower-bound sketch, review: y^s z^{t−s} − cx^t is absolutely irreducible for
   gcd(s,t) = 1, so by Bezout a curve of degree D < t contains a whole orbit curve or misses all but ≤ Dt points of
   the orbit; invariant sets with t → ∞ have D_δ → ∞.)
10. **Minor.** Prop. F: the class-2t envelope count is solid per set (only "class t would carry information" and "no
    Segre lemma for C ≥ 3" are heuristic). Greedy K-arcs: |A|/p^{1−1/K} increases slowly (consistent with a log
    factor), not "constant". p53_K6_mm_4: 210/211 points on the degree-16 curve. Segre (arcs of size > q − √q/4 + 7/4
    lie on conics, q odd) and Voloch 1990 (linear bound at primes, about 44p/45, unverified) are separate results.
    The publishability estimate drops from "about 15%" to at most 5–10%.

## 0. Summary

The task was to find an inverse statement Q(C) of algebraic type (polynomial method, Rédei / Segre / lacunary
polynomials) that is not provably equivalent to NO_C and that gives NO together with a proved Strategy-1 (S1) result.
The natural algebraic parameter is the **interpolation degree** D_0(S), the least degree of a plane curve containing
S, and its robust version D_δ(S), the least degree of a curve containing all but δ|S| points of S. Every
algebraic inverse statement found below has the form "(1..C)-sets have small D_0 or D_δ". The outcome is a no-go
classification with one zone left open.

| # | statement | label | relation to AGY / repo |
|---|---|---|---|
| A | **Chain at bounded degree.** Q_alg(C; D, δ): "for p ≥ p0, every (1..C)-set S has D_δ(S) ≤ D", with δ < δ_AGY := 1/(2C·3^{D/3}). Then Q_alg ⇒ NO_C for p large | solid mod AGY | the S1 step is AGY Thm 3.1 plus o(q) points (already noted in `novelty_log.md`); repeat of W30-stepanov Thm 7 + Chebotarev, now unconditional |
| A′ | By W59b M1/M2 (partner proved, kills the conclusion), Q_alg(C; D, δ) ⟺ NO_C for p large: a reformulation | solid (logic) | — |
| B | **Exact Q collapses (inverse half).** Q^ex_θ(C): "every (1..C)-set has D_0(S) ≤ p^θ", θ < 1/2. Then Q^ex_θ(C + k) ⇒ NO_C with k = 1 + ⌊2/(1−2θ)⌋ (add a sparse random set) | solid | not found in the repo / literature read |
| C | **Robust S1 collapses for large tolerance.** If T is a (1..C′)-set, T ∪ (k conics) is a (1..C′+2k)-set within δ = 2C′/k of a curve of degree 2k. So the S1 "no (1..C)-set within δ of a degree-D curve" implies NO_{C′} as soon as δ ≥ 4C′/(C − C′) and D ≥ C − C′ | solid | transplant of W49 Thm 1 / W59 Prop U to curves |
| D | **Tautology at θ = 1/2.** D_0(S) ≤ ⌈√(2C(p+1))⌉ for every (1..C)-set. Any bound ≥ that is vacuous and its S1 is NO_C | solid (classical linear algebra) | — |
| E | **Algebraic hull of the torus class.** Every H_{s,t}^{(e)}-invariant (1..C)-set has D_0 ≤ 3 + t·⌊Ce(p+1)/(p−1)⌋; in the window of Thm R* this is ≤ 3 + 2C·p^{1/(2(j0−1))} ≤ 3 + 2Cp^{1/6} | solid | shows R*/Cor C reach degree up to p^{1/6}, beyond AGY's bounded degree |
| F | **Segre-type envelopes at points of S** (lemma of tangents with deficiency t = (C−1)(p+1)+1−\|S\|) are vacuous by interpolation, in reduced form, whenever \|S\| ≤ (C−1−√2)(p+1), i.e. on the whole window except its top strip; with multiplicities a class-2t envelope is vacuous by count on all 18 asymmetric witnesses (ratio 0.59–0.72) | solid (reduced) / data + heuristic (multiplicities) | at points off S the analogue is the W30 complement curve (dead) |
| G | **The surviving zone and Question A.** Robust Q_{θ,δ} with 0 < θ < 1/2 and constant δ < 16/(C−4) is not killed by B, C or D. It is as hard as NO (Q_{θ,δ}(C′+K) ⇒ NO_{C′}) as soon as some K-arc of size ≥ 2δ(C′+K)(p+1) has at most half of its points on every curve of degree ≤ p^θ. So the zone survives only if **Question A** ("linear-size K-arcs are algebraic") has a positive answer | solid (implication) / open (Question A) | not found in the repo / literature read |
| H | q = 3^r: the q = 27 (1..4)-set lies on a sextic (D_0 = 6, generic 9; a cubic carries 28 of its 54 points), so Q_alg holds at q = 27 and the **S1 step fails** (0 skew lines for the two cubics y z² = ±x³, against ≈ q²/9 at primes). The tame version (components of degree < char) is false at q = 3^r for r large | data / solid mod AGY | AGY reflexivity (char > degree) is exactly what fails |
| N | census of 66 stored sets: the 18 asymmetric prime witnesses (p = 59..103) have D_0 equal to the generic value; group-orbit witnesses sit 1–4 below it, for invariant-theoretic reasons (p97: a form in x³, y³, z³; p53_K6_mm_4: the binomial x⁴y¹² + 4z¹⁶); the q = 27 set sits 3 below; best conic ≤ 8.3% and best cubic ≤ 7% of S on asymmetric witnesses. Greedy K-arcs have size ≈ c_K p^{1−1/K} (K = 2..6, p ≤ 199) and are interpolation-generic | data | consistent with W30 e* data (non-orbit witnesses generic) |

**ROUTE TO PROOF: no.** Every algebraic inverse statement found is one of: a reformulation (bounded degree, A′);
implies NO for a smaller cap (exact versions, B); vacuous (θ ≥ 1/2, D); or has an S1 half as hard as NO (large
tolerance, C). The one zone left (robust, degree p^θ, constant small tolerance) survives only if linear-size K-arcs are
algebraic (Question A). That is an upper-side Segre problem with no mechanism. Greedy arcs fit it, since they are
o(p); the stored witnesses at p ≤ 103 point against it.

## 1. Prior work respected

**AGY (arXiv:2510.15332 v2, DCC 94 (2026) 217).** Read through the repo entries (`novelty_log.md`, `PRIOR_ART.md`,
wave-59 memos). The relevant facts:
- Thm 3.1: if every geometrically irreducible component of C (total degree d̃) has degree ≥ 2 and is reflexive, then
  C(F_q) is not blocking for q large in terms of d̃ (standing assumption of §3: q odd).
- Its proof (Entin's Chebotarev count, eq. (3.1)/(3.2)) gives at least (q²/Π d_i)(1 + o(1)) skew lines, uniformly
  in curves of total degree ≤ d̃.
- Thm 1.2: no blocking set is a union of fewer than c₀ log q conics (q odd).
- Thm 1.3: for degrees in {2..d} and char > d, the number of curves needed tends to ∞.
- Thm 1.4: about c_d log q curves of degree d do block.

The repo already records that sets within o(q) of a bounded union of bounded-degree reflexive curves are AGY's class.

**Repo.**
- W30-stepanov §4: complement curve, invariant e*, Bezout capacity (Thm 7), conditional Chebotarev step, and data
  showing e* = e0 on non-orbit witnesses. Our D_0 is the plain (non-flag) analogue; Theorem A is its unconditional
  form at bounded degree.
- W16 "2/3 barrier" and the waves 16–20 joint conclusion: Rédei discriminants are vacuous in the window.
- W28: weight-linear invariants are blind.
- W31-bbm-arcs, W31-directions, W38 direction spectrum: Rédei, Lovász–Schrijver and Szőnyi bound only the undetermined
  directions.
- W38-chebotarev-closure: degree-uniform Chebotarev up to p^{0.077}, astronomical constants, load-blind.
- W49 Thm 1, union–averaging.
- W53: rank and interpolation reformulations of affine blocking.
- W59 S2 Prop M (triage), Prop U, Lemma R.
- W59 bridge Thm A: p0 ≥ e^{C/12}.
- W59b-S2-bridge-weakest: M1 (no inverse statement is weaker than NO_C when the partner is proved), M2 (emptiness
  collapse), the 1% split G.

## 2. Definitions

All sets live in PG(2,q), N = q² + q + 1. A (1..C)-set S meets every line in 1..C points. Counting incidences,
|S|(q+1) ≤ CN, so |S| < C(q+1).

- **D_0(S)** is the least d such that a nonzero form of degree d vanishes on S.
- **D_δ(S)** = min{D_0(S′) : S′ ⊆ S, |S \ S′| ≤ δ|S|}.
- **d_gen(n)** = least d with (d+1)(d+2)/2 > n.

Inverse statements (each "for p ≥ p0(C), every (1..C)-set S ⊂ PG(2,p) has …"):
- Q_alg(C; D, δ): D_δ(S) ≤ D, with D and δ constants.
- Q^ex_θ(C): D_0(S) ≤ p^θ.
- Q_{θ,δ}(C): D_δ(S) ≤ p^θ.

Their S1 partners ("no (1..C)-set S ⊂ PG(2,p), p ≥ p0, has …"):
- S1_alg(C; D, δ): D_δ(S) ≤ D.
- S1^ex_θ(C): D_0(S) ≤ p^θ.
- S1_{θ,δ}(C): D_δ(S) ≤ p^θ.

Trivially Q ∧ S1 ⇒ NO_C for each matching pair, and NO_C ⇒ Q and NO_C ⇒ S1 (vacuously).

## 3. Theorem A (bounded degree: the chain closes, and it is a reformulation)

**Theorem A.** Let C ≥ 1, D ≥ 2, δ < δ_AGY(C,D) := 1/(2C·3^{D/3}). For p ≥ p0(C,D) no (1..C)-set S ⊂ PG(2,p)
has D_δ(S) ≤ D. Hence Q_alg(C; D, δ) ⇒ NO_C for p large.

*Proof.* Let S′ ⊆ S with |S \ S′| ≤ δ|S| lie on Γ = Z(F), deg F ≤ D. Decompose Γ over F_p into:
- line components Λ: they contain at most C·D points of S, since each line carries ≤ C points of S;
- F_p-irreducible but geometrically reducible components Ξ: Frobenius permutes their geometric components without a
  fixed one, so each F_p-point lies on two of them, and they carry ≤ D² points in all by Bezout;
- geometrically irreducible components of degrees d_i ≥ 2, with Σ d_i ≤ D, whose union we call Γ′.

Since p > D every component is reflexive. By the proof of AGY Thm 3.1, at least (p²/Π d_i)(1 − o(1)) ≥
p²·3^{−D/3}(1 − o(1)) lines miss Γ′(F_p); the bound Π d_i ≤ 3^{D/3} holds for parts ≥ 2 with sum ≤ D. Every such line
contains a point of S \ Γ′. There are at most δ|S| + CD + D² < δC(p+1) + CD + D² such points, each on p+1 lines.
Hence p²·3^{−D/3}(1 − o(1)) ≤ δC(p+1)² + (CD + D²)(p+1). With δC ≤ 1/(2·3^{D/3}) this fails for p ≥ p0(C,D)
(not explicit, through AGY's o(1)). If Γ′ is empty, all N lines must be blocked by ≤ δC(p+1) + CD + D² points, which is
also impossible. ∎ **solid mod AGY.**

**Corollary A′ (reformulation).** NO_C ⇒ Q_alg vacuously and Theorem A gives Q_alg ⇒ NO_C, so Q_alg(C; D, δ) ⟺
NO_C for p large. This is W59b M1/M2: the partner is proved and kills the conclusion on the whole class. **solid
(logic).**

**Triage in the sense of W59 Prop M** (for the record; it does not save Q_alg from A′):
- (i) Q_alg is not NO in disguise. Unions of ≤ C/2 conics are capped sets of linear size with D_0 ≤ C.
- (ii) Q_alg is not union-reachable from a "far" T. If T is a (1..C−k)-set with D_{1/2}(T) > D, then any S ⊇ T with
  D_δ(S) ≤ D has δ|S| ≥ |T|/2 ≥ (p+1)/2, so |S| ≥ (p+1)/(2δ) and max load ≥ |S|(p+1)/N > 1/(2δ) > C.

**solid.**

## 4. Theorem B (exact versions collapse: sparse random sets are algebraically generic)

**Lemma B1.** Let 0 < θ < 1/2, 0 < ε < 1 − 2θ, r = ⌊p^{1−ε}⌋. Let R consist of r independent uniform points of
PG(2,p). With probability → 1 as p → ∞:
- (a) every line meets R in at most ⌊2/ε⌋ points;
- (b) D_0(R) > p^θ.

*Proof.*
- (a) For a fixed line and m = ⌊2/ε⌋ + 1, P(≥ m hits) ≤ C(r,m)((p+1)/N)^m ≤ (e p^{−ε}(1+o(1))/m)^m. Summing over
  N ≈ p² lines gives O(p^{2−εm}) → 0, since εm > 2.
- (b) Let D = ⌊p^θ⌋ and M = (D+1)(D+2)/2. A fixed nonzero form of degree D has at most D(p+1) zeros, so
  P(R ⊆ Z(F)) ≤ (D(p+1)/N)^r ≤ (2D/p)^r. There are fewer than p^M forms up to scalar, so the failure probability is
  ≤ exp(M ln p − r((1−θ) ln p − ln 2)). Since M ≤ p^{2θ}(1+o(1)) and r = p^{1−ε} with 1 − ε > 2θ, this tends to 0. ∎

**solid.**

**Theorem B.** For 0 < θ < 1/2 put k(θ) = 1 + ⌊2/(1−2θ)⌋. For every C, Q^ex_θ(C + k(θ)) ⇒ NO_C at every prime p
beyond max(p0, p1(θ)).

*Proof.* Pick ε < 1 − 2θ with ⌊2/ε⌋ ≤ k(θ). If T is a (1..C)-set, take R as in B1 and S = T ∪ R. Then:
- S is a (1..C + k(θ))-set: loads are ≥ 1 from T and ≤ C + ⌊2/ε⌋.
- D_0(S) ≥ D_0(R) > p^θ, since a form vanishing on S vanishes on R.

This contradicts Q^ex_θ(C + k). ∎ **solid.**

So every exact algebraic inverse statement below degree √p is as hard as NO up to a bounded cap shift. Examples:
k = 3 at θ = 0 (any bounded degree); k = 5 at θ = 1/4; k = 7 at θ = 1/3. For a bounded degree bound
D_0 ≤ f(C), ε ∈ (2/3, 1) already gives k = 2. This is the dual of W59 Prop M(ii): there an arbitrary bounded-cap piece is added to
create structure; here a sparse random piece is added to destroy it.

## 5. Proposition C (robust S1 with large tolerance is as hard as NO)

**Proposition C.** Let T ⊂ PG(2,p) be a (1..C′)-set, and let 2 ≤ k ≤ (p+5)/4. Let Q_1..Q_k be distinct
nondegenerate conics and S = T ∪ ⋃Q_i(F_p). Then S is a (1..C′+2k)-set, and S is within δ = 2C′/k of the curve
⋃Q_i, which has degree 2k. Consequently, for every cap C ≥ C′ + 2k and degree D ≥ 2k, S1 "no (1..C)-set has
D_δ(S) ≤ D" with δ ≥ 2C′/k implies NO_{C′}. In particular, at a fixed cap C the robust S1 at tolerance
δ ≥ 4C′/(C − C′) implies NO_{C′}.

*Proof.* Each conic adds ≤ 2 to every load. |⋃Q_i| ≥ k(p+1) − 4·C(k,2) ≥ k(p+1)/2, since 2(k−1) ≤ (p+1)/2. Also
|T| < C′(p+1), so |S \ ⋃Q_i| ≤ |T| ≤ (2C′/k)|S|. ∎ **solid** (the W49 Thm 1 / W59 Prop U device with conics in place
of an orbit).

Since NO_1, NO_2 and NO_3 are known (p ≥ 5), the first open case is C′ = 4. So the robust S1 at cap C is "as hard as
an open NO" exactly when δ ≥ 16/(C−4). Theorem A proves the robust S1 for δ < 1/(2C·3^{D/3}). Between these two
thresholds, which are exponentially far apart, nothing is known at bounded degree.

## 6. Proposition D (the θ = 1/2 tautology) and Proposition E (the algebraic hull of the torus class)

**Proposition D.** For every point set S, D_0(S) ≤ d_gen(|S|) ≤ √(2|S|). For a (1..C)-set, D_0(S) ≤ ⌈√(2C(p+1))⌉.
So Q with a degree bound ≥ √(2C(p+1)) + 1 holds for every set, and its partner S1 is NO_C verbatim. *Proof:* a
homogeneous linear system with fewer equations than unknowns has a nonzero solution. ∎ **solid.**

**Proposition E.** Let H = H_{s,t}^{(e)} (in any frame), 1 ≤ s < t, gcd(s,t) = 1, and let S be an H-invariant
(1..C)-set of PG(2,p). Then D_0(S) ≤ 3 + t·⌊Ce(p+1)/(p−1)⌋.

In the window of Theorem R* and Cor. C (t ≥ j0, t^{j0}e^{j0−1} ≤ p^{1/2−ε}) we have
te ≤ (t^{j0}e^{j0−1})^{1/(j0−1)} ≤ p^{1/(2(j0−1))}. So D_0(S) ≤ 3 + 2C·p^{1/6} when j0 ≥ 4, and j0 = 4, 6, 8 for
C = 4..14 by the certified table. The same bound holds for D_δ of sets δ-close to such sets.

*Proof.* The coordinate triangle xyz = 0 has degree 3. H acts freely on the torus points (diag(a^s, a^t, 1) fixes a
torus point only if a^s = a^t = 1, so a = 1). So S ∩ torus is a union of at most e|S|/(p−1) < Ce(p+1)/(p−1) orbits.
Each orbit lies on a curve y^s z^{t−s} = c x^t of degree t. ∎ **solid.**

**Consequence.** Both proved S1 classes sit inside the algebraic classes:
- AGY: bounded degree.
- torus R* / Cor. C: degree up to p^{1/6}, with unboundedly many components.

This is the precise sense in which R* goes beyond AGY: unbounded degree in a structured (coset) form. A general
S1_{θ,δ} would contain both. By Theorem B, though, the exact algebraic class cannot be combined with an inverse
statement, and by Prop. C the robust class at large tolerance is as hard as NO. Only the structured subclass (cosets
of a torus) carries R*'s constant tolerance, because adding arbitrary conics destroys invariance but not low degree.

## 7. Proposition F (Segre-type lemma of tangents and its relatives)

Let P ∈ S. The lines through P carry |S| − 1 further points of S, so the **deficiency**
t = Σ_{ℓ∋P}(C − |ℓ ∩ S|) = (C−1)(p+1) + 1 − |S| is the same at every P ∈ S. Choose an affine frame with P at the
origin and slopes m ∈ F_p ∪ {∞}. The pencil polynomial G_P(X) = Π_{Q∈S∖P}(X − m(PQ)) divides (X^p − X)^{C−1}
(slope ∞ handled by homogenising). The cofactor T_P = (X^p − X)^{C−1}/G_P has degree t and records the deficient
lines with multiplicity C − load. For C = 2 this is Segre's tangent polynomial. The classical product lemma
(Π over a triangle = −1) comes from Wilson's theorem applied to Π_m m^{n(m)}. For C ≥ 3 the same computation gives
**one** multiplicative relation among the C − 1 class products Π_{load = j} m, per vertex. It is weight-linear in the
load vector, so the W28 barrier applies.

**Proposition F.** Suppose a statement of "Segre type" concludes that the deficient lines (as points of the dual
plane, without multiplicity) lie on a dual curve of degree ≤ c·t with c ≥ 1. Then it is vacuous for every S with
|S| ≤ (C − 1 − √2)(p+1). *Proof:* then t ≥ √2(p+1), and any set of ≤ N dual points lies on a curve of degree D once
(D+1)(D+2)/2 > N, which holds for D ≥ √2(p+1) (Prop. D in the dual plane). ∎ **solid.**

The window centre has |S| ≈ (C/2)p, so for C ≥ 5 the window centre lies below (C − 2.42)p and is covered. With
multiplicities C − load the count is no longer vacuous in general. `out/segre_deficiency.txt` gives
E = Σ_ℓ C(C − L_ℓ + 1, 2) against the dimension of the dual forms:
- E / C(t+2,2) = 2.0–7.4 on all prime witnesses, so a class-t envelope would carry information;
- E / C(2t+2,2) = 0.59–0.72 on the 18 asymmetric witnesses and 0.53–1.89 on the rest, so a class-2t envelope (the
  odd-q shape of Segre's lemma) is vacuous by count on asymmetric witnesses;
- q = 27: 1.46.

No Segre lemma with multiplicities is known to me for C ≥ 3 (not found in the repo / literature read). Even if one
existed, it would use only the upper bound at points of S: blocking is automatic at points of S, so the lemma would
hold for every C-arc and could at most answer Question A below. At points off S the analogous object is the W30
complement curve, already dead. **data + heuristic.**

Other algebraic devices, each a reformulation or repeat:
- **Rédei-multiplicative form of S2-AI.** With R_S = Π_{P∈S}(P·U) (the Rédei form in dual coordinates U),
  deg gcd(R_S, R_{hS}) = |S ∩ hS| for every collineation h. So "R_S has large common factors with its torus
  translates" is S2-AI word for word. **solid**, reformulation.
- **Polynomial method (Dvir / Guth–Katz).** Propagation needs a line with ≥ D + 1 points of S on a degree-D curve.
  With loads ≤ C this happens only for D < C, and then only through line components, which carry ≤ C points each.
  What remains is interpolation counting, i.e. Prop. D. **solid**, elementary.
- **Lacunary polynomials, Blokhuis–Brouwer.** Vacuous in the window: BARRIERS rows of W16, W31, W38, W50.

## 8. Proposition G (the surviving zone and Question A)

Theorems A and B and Props C and D leave exactly one zone: Q_{θ,δ}(C) with 0 < θ < 1/2 and constant tolerance
0 < δ < 16/(C−4). Theorem B does not apply there, because R is o(p) and is absorbed by δ. Prop. C does not apply
either, because of the cap. In this zone the pair Q_{θ,δ} ∧ S1_{θ,δ} is a split of NO_C in which neither half is
known to imply an open NO_{C′}:
- S1_{θ,δ} contains AGY (bounded degree) and R* (torus-structured degree ≤ p^{1/6}, constant δ(C)) as special cases.
- S1_{θ,δ} is false at q = 3^r: the two-cubic set has D_0 = 6.

**Proposition G.** Suppose that for some K and every large prime p there is a K-arc A_p ⊂ PG(2,p) (loads ≤ K) with
|A_p| > 2δ(C′+K)(p+1) and |A_p \ Γ| ≥ |A_p|/2 for every curve Γ of degree ≤ p^θ. Then Q_{θ,δ}(C′+K) ⇒ NO_{C′}.
*Proof:* for a (1..C′)-set T, S = T ∪ A_p is a (1..C′+K)-set, |S| < (C′+K)(p+1), and for every Γ of degree ≤ p^θ,
|S \ Γ| ≥ |A_p|/2 > δ|S|. ∎ **solid.**

**Question A (upper-side Segre problem).** Fix K and η > 0. Is it true that for p large every K-arc A ⊂ PG(2,p) with
|A| ≥ ηp has at least half of its points on a curve of degree ≤ p^θ (θ < 1/2 fixed)? A negative answer for one K kills
the last zone, via Prop. G. A positive answer is necessary for Strategy 2 in algebraic form, but not sufficient: the
open S1_{θ,δ} would still be needed. Status: **open**; not found in the repo / literature read. Known neighbours:
- Segre, Voloch: arcs of size > p − √p/4 + 7/4 lie on conics.
- Ball (1996): (k,n)-arcs in PG(2,p) have k ≤ (n−1)p + 1.
- Ball–Blokhuis–Mazzocca: no maximal arcs in odd characteristic.

All of these concern near-maximal sizes, not ηp with η small.

**Data.**
- Greedy K-arcs (`out/greedy_karc.txt`, p = 31..199, K = 2, 3, 4, 6, three orders each) have
  |A|/p^{1−1/K} = 3.0–3.9 (K = 2), 3.7–3.9 (K = 3), 4.3–4.4 (K = 4) and 5.6–5.8 (K = 6), essentially constant in p.
  So |A| ≈ c_K p^{1−1/K} = o(p), as the first-moment heuristic predicts. Every greedy arc tested (p ≤ 101) has
  D_0 = d_gen.
- The stored asymmetric witnesses are 7- and 8-arcs of size 3.5–3.8p with D_0 = d_gen at p ≤ 103. At these p,
  linear-size non-algebraic K-arcs therefore exist; this says nothing asymptotically, since C ≈ 1.6 ln p there.

**heuristic:** Question A cannot be decided from data at p ≤ 200.

## 9. q = 3^r and q = 27 (Proposition H)

- **Data** (`out/interp_census.txt`). The stored q = 27 (1..4)-set (W19, 54 points) and the two-graph set
  S2G = {yz² = x³} ∪ {yz² = −x³} ∪ {(0:1:0)} both have D_0 = 6, against d_gen = 9; their random controls have 9.
  The best cubic found carries 28 of the 54 points; conics carry ≤ 12 (random level). So Q_alg(4; 6, 0) holds at
  q = 27.
- **The failing step is S1.** At q = 27 no line misses the two cubics; at primes p = 29..101 the proportion of skew
  lines is 0.061–0.146 of p², fluctuating around the Chebotarev value 1/9 (`out/skew_twocubics.txt`). The curves
  y = ±x³ are non-reflexive in characteristic 3, so AGY Thm 3.1 does not apply. This is the "char > t" requirement.
- **Tame version is false at 3^r** (solid mod AGY). Let Q^tame_alg(4; D, δ) require the components of the curve to
  have degree < char. At q = 3^r these are lines and conics, and conics are reflexive in odd characteristic, so the
  proof of Theorem A runs verbatim at q = 3^r. Hence no (1..4)-set of PG(2,3^r) is δ-close (δ < δ_AGY(4,D)) to such a
  curve for r ≥ r0(D). Since c(PG(2,3^r)) = 4, Q^tame_alg(4; D, δ) is false for large r. At primes p > D the two
  versions coincide.
- In the zone of §8: S1_{θ,δ} is false at q = 3^r (the sextic). Whether Q_{θ,δ} holds for all (1..4)-sets at 3^r is
  not known; it holds for the Frobenius two-graph family (degree 2·3^k, which is ≤ q^θ for 3^k ≤ q^θ/2).

## 10. Census data (§§3–9; `scripts/interp_census.py`, `out/interp_census.txt`, `out/census_summary.txt`, `out/curve_probe.txt`)

D_0 is computed by exact rank over GF(q) (table arithmetic). Conic and cubic richness are found by random sampling
(3000 samples of 5 or 9 points), so they are lower bounds for the true maxima. The sampled curves include degenerate
ones (line pairs, line + conic), so a heavy line inflates them.

| family | sets | d_gen − D_0 | random controls | max conic fraction | conic below random control |
|---|---|---|---|---|---|
| asymmetric, trivial stabiliser (W52; p = 59, 71, 73, 103) | 18 | all 0 | all 0 | 0.083 | 18/18 |
| F21-invariant (W50; p = 29, 43) | 15 | 0 (10), 2 (5) | 0 | 0.182 | 15/15 |
| group-orbit / sweep / Singer / gl2 / G36 (p = 41..103) | 21 | 0 (6), 1 (10), 3 (4), 4 (1) | 0 | 0.159 | 18/21 |
| barriers-note witnesses (p = 5, 23, 29) | 3 | 0 | 0 | — | 2/3 |
| char 3 (q = 9: 6 sets + S2G; q = 27: W19 set + S2G) | 9 | q = 27: 3, 3; q = 9: 0 or 1 | 0 | 0.50 (q = 9, small q) | — |

Notes:
- Three "signed" multiset files (W27) are listed in the raw output but are not (1..C)-sets in the plain sense and are
  excluded.
- **Group-orbit defects are invariant theory, not low degree.**
  - p97_K7: after removing 9 points on two lines, the remaining 228 points lie on a degree-15 form in x³, y³, z³,
    symmetric under coordinate permutations (generic degree 20).
  - p53_K6_mm_4: 209 points lie on x⁴y¹² + 4z¹⁶ = 0, i.e. on the torus curves x y³ = c z⁴ with c⁴ = −4. This is
    Prop. E in action (degree t·#curves = 16).
  - Every defect is ≤ 4 degrees, at D_0 ≈ p^{0.6–0.7}.
- **Asymmetric witnesses are exactly interpolation-generic.** p103_C8_f1_r0: 392 points, D_0 = 27 = d_gen, kernel
  dimension 14 = 406 − 392.
- Their best conic is below the random control in 18/18 cases. Bounded loads make the sets *less* concentrated on
  low-degree curves than random sets, which have heavier lines. This is a heuristic signal against Q at primes,
  confounded by degenerate conics.

## 11. How this plugs into the chain, and where q = 27 stops it

Chain: (S2 conjecture Q) + (S1 theorem for the class of Q) ⇒ NO_C.

| version | S2 half Q | S1 half | status of the chain | at q = 27 |
|---|---|---|---|---|
| bounded degree | Q_alg(C; D, δ), δ < δ_AGY | AGY Thm 3.1 + o(p) (Thm A, proved) | proved; Q_alg ⟺ NO_C (A′) | Q holds (sextic), S1 fails (char 3 = degree) |
| exact, degree p^θ | Q^ex_θ | S1^ex_θ ⊇ AGY ∪ torus Cor. C | Q^ex_θ(C+k) ⇒ NO_C (Thm B): Q as hard as NO | S1 fails (sextic) |
| robust, large tolerance | Q_{θ,δ}, δ ≥ 16/(C−4) | S1_{θ,δ} | S1 as hard as NO_4 (Prop. C) | S1 fails |
| robust, constant small δ (zone) | Q_{θ,δ} | S1_{θ,δ} ⊇ AGY ∪ torus R* | both halves open; Q needs Question A (Prop. G) | S1 fails |
| θ ≥ 1/2 | tautology | = NO_C | (Prop. D) | — |

In every version the step that fails at q = 27 is S1: reflexivity, i.e. char > degree. The S2 half is algebraically
*true* at q = 27, because the characteristic-3 sets are the most algebraic sets in the census. This is the reverse of
the torus/Fourier S2-AI, whose Q half fails at 3^r. An algebraic Strategy 2 must therefore put all of its primality
into S1. For AGY's class that is already done; for degree p^θ it is open, and it must use bounded loads (AGY Thm 1.4:
c log q conics block when loads are unbounded).

## 12. Verdict

- **Proved here:**
  - Theorem A (the bounded-degree chain; a repeat in substance, made unconditional through AGY);
  - Theorem B (exact algebraic inverse statements imply NO with a cap shift k(θ));
  - Prop. C (robust S1 at tolerance ≥ 16/(C−4) is as hard as NO_4);
  - Prop. D (tautology at θ = 1/2);
  - Prop. E (the torus window class has D_0 ≤ 3 + 2Cp^{1/6});
  - Prop. F (reduced Segre envelopes are vacuous below the top strip);
  - Prop. G (the zone dies if non-algebraic linear K-arcs exist);
  - the tame q = 3^r falsity.
- **Open:** Question A; S1_{θ,δ} beyond AGY and the torus class.
- **Route to proof: no.**
  - The algebraic angle supplies no mechanism for "bounded loads ⇒ low degree".
  - Its only non-reformulation zone hangs on Question A, an upper-side Segre problem that does not see blocking.
  - Its S1 half generalises R* to arbitrary curves of degree p^θ, with no tool for unstructured subsets of many curves.
  - Estimate: under 1% that this line yields c(PG(2,p)) → ∞. The publishable part is a short no-go note (Theorem B,
    Prop. C, Prop. G, Question A), about 15%.

## 13. Scripts and outputs

- `scripts/ff.py`: GF(q) tables, PG(2,q), loads (point order as W19 gf.py).
- `scripts/linalg.py`: rank and kernel over GF(q); Hilbert function; D_0.
- `scripts/interp_census.py` → `out/interp_census.txt`: per set |S|, C, D_0, d_gen, defects, conic/cubic richness,
  random control. About 25 min.
- `scripts/census_summary.py` → `out/census_summary.txt`.
- `scripts/curve_probe.py` → `out/curve_probe.txt`: lines inside the D_0-curve, and the support of the residual form.
- `scripts/segre_deficiency.py` → `out/segre_deficiency.txt`: deficiency t, deficient lines, reduced and multiplicity
  counts.
- `scripts/skew_twocubics.py` → `out/skew_twocubics.txt`: skew lines of yz² = ±x³ at q = 9, 25, 27, 49 and primes
  29..101.
- `scripts/greedy_karc.py` → `out/greedy_karc.txt`: greedy K-arcs, p ≤ 199.

## AGY check (for novelty_log.md)

- **Theorem A** is AGY Thm 3.1 (via the skew-line count in its proof) plus o(q) points. It is already recorded in
  `novelty_log.md` as "already treated" for bounded unions of bounded-degree reflexive curves. Not claimed as new. It
  also repeats W30-stepanov Thm 7 + the conditional Chebotarev step, which AGY makes unconditional.
- **Theorem B, Prop. C, Prop. D, Prop. G, Question A** are statements about inverse (Strategy-2) statements and their
  partners. AGY contains no inverse statement, no interpolation degree and no random-addition argument. Prop. C uses
  unions of k conics with k up to (p+5)/4, far beyond AGY's bounded number of curves. AGY Thm 1.4 (c log q conics
  block) is used only as a remark (§11). Not found in the repo / literature read; Prop. C is the W49 / W59-Prop-U
  device applied to curves.
- **Prop. E** shows that the torus classes of W59 (R*, Cor. C) consist of sets on curves of total degree up to
  3 + 2Cp^{1/6}, with unboundedly many components. This is outside AGY's hypotheses (bounded total degree d̃). It
  makes the existing "beyond AGY" claim of W59-S1-torus quantitative; it adds no new S1 result.
- **Prop. H (tame falsity at 3^r)** uses AGY Thm 3.1 (q odd, reflexive conics) at q = 3^r as a black box.
- **Prop. F**: classical Segre / Ball arc theory, not AGY.

Summary: nothing here re-proves an AGY result as new. The one AGY-class statement (Theorem A) is labelled a repeat.
Everything claimed concerns either unbounded degree (p^θ) and unbounded numbers of curves (Prop. C, E, G), or logic
about inverse statements (Thm B).

## TRIED_LOG entry draft

```
### W60-inverse-algebraic — Algebraic inverse statements "bounded loads ⇒ low interpolation degree": classification, collapses, Question A
- **Wave / dir:** wave 60, `2026-12-13_wave60_inverse_algebraic/` (memo.md; scripts/, out/)
- **Direction:** NO (Strategy 2, inverse half), algebraic angle; no-go classification + data
- **Method & exact parameters:** interpolation degree D_0(S) and robust D_δ(S) as the algebraic parameter; chain with the skew-line count of AGY Thm 3.1 (bounded degree, δ < 1/(2C·3^{D/3})); sparse random addition (r = p^{1−ε} uniform points: loads ≤ ⌊2/ε⌋, D_0 > p^θ for ε < 1−2θ); union with k conics; interpolation tautology; torus window degree bound; Segre-type deficiency t = (C−1)(p+1)+1−|S| (reduced and with multiplicities); exact GF(q) ranks on 66 stored sets (p = 5..103, q = 9, 27) with random controls; RANSAC conic/cubic richness (3000 samples); skew lines of yz² = ±x³ at q = 9, 25, 27, 49, p = 29..101; greedy K-arcs K = 2, 3, 4, 6, p = 31..199. About 30 CPU-min.
- **Outcome:** (unreviewed)
  - Thm A: Q_alg(C; D, δ) ⇒ NO_C, solid mod AGY, a reformulation (W59b M1/M2) and a repeat in substance of W30 Thm 7 + Chebotarev.
  - Thm B (solid): Q^ex_θ(C + 1 + ⌊2/(1−2θ)⌋) ⇒ NO_C for θ < 1/2, so exact algebraic inverse statements are as hard as NO.
  - Prop C (solid): T ∪ k conics shows that robust S1 at tolerance ≥ 16/(C−4) implies NO_4.
  - Prop D: θ ≥ 1/2 is a tautology.
  - Prop E (solid): torus window sets have D_0 ≤ 3 + 2Cp^{1/6}.
  - Prop F (solid, reduced): Segre envelopes are vacuous for |S| ≤ (C−1−√2)(p+1); the class-2t multiplicity count is vacuous on the asymmetric witnesses (0.59–0.72).
  - Prop G (solid): the one surviving zone (robust, degree p^θ, constant δ < 16/(C−4)) dies if non-algebraic K-arcs of linear size exist; this is Question A, open.
  - q = 27: the cap-4 set lies on a sextic (D_0 = 6 vs 9) and the S1 step fails (0 skew lines vs ≈ p²/9 at primes); the tame version is false at 3^r (mod AGY).
  - Data: 18/18 asymmetric witnesses exactly interpolation-generic; group-orbit defects ≤ 4 from invariant theory; greedy K-arcs ≈ c_K p^{1−1/K}, generic. ROUTE TO PROOF: no.
- **Why it stopped:** every algebraic Q is a reformulation, as hard as NO, or vacuous, except one zone conditional on Question A (no mechanism); the S1 half beyond AGY/torus has no tool.
- **Untried variants:** Question A for K = 2 (arcs of size ηp at primes: half on a curve of degree ≤ p^θ?), and for K-arcs from Singer/torus cosets; a Segre lemma with multiplicities for C-arcs (class t would be informative by count); S1_{θ,δ} for unions of many conics with bounded loads (mixed Chebotarev + cap moments); D_δ at δ > 0 by exact search at p ≤ 31.
```
