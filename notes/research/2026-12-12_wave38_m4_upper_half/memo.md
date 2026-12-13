# Wave 38: the upper half of the C = 4 window, (k,4)-arc bounds and blocking

Date: written 12–13 December 2026 (directory dated 12 December). TRIED_LOG id: W38-m4-upper-half.

Status: research memo, reviewed (review.md); NO-GO as a route: size bounds are blocked by m_4(p) ≥ 2p+3 (Prop. K) and Braun's records, and every available cut (W1-A05 Thm 1+2, Prop. U with Lemma Q at full strength) removes only the top ≤ 8 upper-half sizes (561/6623 for 7 ≤ p ≤ 1000). Review edits R1–R8 applied; counts recomputed with the corrected `scripts/baseline_vs_new.py`.
Read first: BARRIERS_INDEX, W1-A03-T1, W1-A05-window, W28-p6-cap4prime (Ball's t-fold bound on U, lower half),
W33-nie-adapt review (two-conic remark, and the source of the question: TRIED_LOG W33 states that "the upper half
needs m_4(p) ≥ 2p+2.5+2.45√p (open)"), PRIOR_ART ((k,4)-arc rows).
Scripts in `scripts/` (run from `scripts/`), outputs in `out/`. CPU: one core, nice 19, about 45 minutes in total.

Labels: **[solid]** proved here (and checked numerically where possible); **[solid, cited]** proved from a cited
theorem; **[known]** in the repo already; **[data]** exact computation or verified object; **[heuristic]**;
**[refuted]**.

Notation. S ⊂ PG(2,p), p prime ≥ 5, all line loads x_L ∈ {1,...,4} (a "(1..4)-set" = blocking (s,4)-arc);
s = |S| = 2p + a; N = p²+p+1; t_k = #lines of load k; f = t2 + t3; T = s − p − 1; u = 2s − 4p − 5.
m_4(q) = largest size of a (k,4)-arc (no 5 collinear points). Residue cases (W1-A05 Lemma 0, 3 ∤ q):
A: s ≡ 1 − p, B: s ≡ 1, C: s ≡ p + 1 (mod 3).

## 0. Verdict

* The upper half of the window, s ∈ [2p+3, ⌊2p + 5/2 + 2√(p+17/16)⌋] (about 2√p sizes), is untouched by every
  known tool tried here **except for the top ≤ 8 sizes**. For 7 ≤ p ≤ 1000 it has 6623 sizes in total. Known (k,4)-arc
  upper bounds remove 0 of them. For minimal sets (corrected in review): the repo's mod-3 counting W1-A05 Thm 1 removes
  227, Thm 1 + Thm 2 remove 492; Ball's t-fold bound on U plus Blokhuis on D, extended here to the upper half (Prop. U
  with Lemma Q at full strength, f ≥ 2p − 3 − ⌊(a−2)/2⌋), remove 69 more. **Total 561/6623 (8.5%)**, all within the top
  8 sizes (depth from the top: 0:134, 1:127, 2:106, 3:77, 4:56, 5:30, 6:20, 7:11), 0–6 sizes per prime (p = 997:
  2052, 2055, 2057, 2058 of 1997..2059). The repo's exact certificates (minimal cap-4 sets |S| ≤ 43 at p = 17, ≤ 47 at
  p = 19; p = 13 settled with c = 5) agree with or exceed this at those primes.
* A pure (k,4)-arc size bound can never empty the upper half: m_4(p) ≥ 2p+3 for every odd prime p, from two
  conics of a double-contact pencil plus the centre (Prop. K, proof and check p ≤ 61). The size 2p+3 is the first
  size of the upper half. For 7 ≤ p ≤ 23 the record arcs (Braun's tables, arXiv 1808.02702 with update 2106.05908; two
  reproduced here) are at or above the window top, so no size bound at all can remove anything there. For p = 29, 31 the records (70, 75) are 1 below and
  exactly at the top (71, 75). Whether m_4(p) eventually drops below the window top is open (§4). Ball's bound
  3p+1 is far above it.
* What would remove the whole upper half: the statement "every (k,4)-arc of PG(2,p) with 2p+3 ≤ k ≤ 2p+2.5+2√p has an
  external line". This needs blocking in an essential way. Its Ball-type surrogate needs an excess bound for t-fold
  blocking sets (t ≈ p/3), including ones that contain lines, of up to about 2p at the middle of the upper half,
  versus Ball's (p+1)/2 (same factor 3.3–4.7 as W28 found for the lower half; inherited from W28 via the mirror
  symmetry of f, not recomputed). The asymmetric ingredient (points off S with no tangent) is handled at the top by
  Lemma Q at full strength; what remains is case C plus the middle sizes.
* **ROUTE TO PROOF: no.**

## 1. The window, recomputed [solid]

From Σt_k = N, Σk t_k = s(p+1), Σk(k−1)t_k = s(s−1) with t_0 = 0:
Σ_L (x_L − 1)(x_L − 4) = s² − (4p+5)s + 4N = −2f. Hence

  8f = 24p + 9 − u²,  u = 2s − 4p − 5,

so the moment window is |u| ≤ √(24p+9), i.e. s ∈ 2p + 5/2 ± √(6p + 9/4) (= 2p+2.5 ± 2.449√p + O(p^{-1/2})).
For an arbitrary (s,4)-arc the same identity reads 4t0 = s² − (4p+5)s + 4N + 2f, so a (k,4)-arc above the moment
top has t0 ≥ (u² − 24p − 9)/16 external lines.

For 3 ∤ p the repo's W1-A03-T1 / W1-A05 bound f ≥ p − 1 gives the T1 window |u| ≤ √(16p+17), i.e.
s ∈ 2p + 5/2 ± 2√(p + 17/16). This is the relevant window for primes p ≥ 5. Upper half: 2p+3 ≤ s ≤ ⌊2p+5/2+2√(p+17/16)⌋;
lower half: ⌈2p+5/2−2√(p+17/16)⌉ ≤ s ≤ 2p+2. The halves are mirror images under s ↦ 4p+5−s (f, hence D, is
invariant). Any bound depending on s only through f (all of W1-A03/A05, Δ, T*) treats the halves symmetrically.
The asymmetric quantities are T = s−p−1, t4 = (T(p+1) + p − t2 − 2t3)/3 and t1 = N − f − t4. In the upper half there
are about up/6 fewer tangents than at the mirror size.

Example at q = 9 (3 | q, moment window [13, 28]): the Baer subplane (13) and the Hermitian unital (28) are the two
ends, 13 + 28 = 4q + 5, both with f = 0. So the upper half is non-empty at q = 9.

Table (`out/window_upper.out`, `out/baseline_vs_new.out`):

| p | moment window | T1 window | upper half | m_4(p): best known lower .. upper (Braun 1808.02702) |
|---|---|---|---|---|
| 5 | 7–18 | 8–17 | 13–17 | 16 (exact) |
| 7 | 10–23 | 11–22 | 17–22 | 22 (exact) |
| 11 | 17–32 | 18–31 | 25–31 | 32 (exact) |
| 13 | 20–37 | 21–36 | 29–36 | 38..40 |
| 17 | 27–46 | 28–45 | 37–45 | 48..52 |
| 19 | 30–51 | 32–49 | 41–49 | 52..58 |
| 23 | 37–60 | 39–58 | 49–58 | 58..70 |
| 29 | 48–73 | 50–71 | 61–71 | 70..88 |
| 31 | 51–78 | 54–75 | 65–75 | 75..94 |

## 2. Literature on (k,4)-arcs in PG(2,p) [cited]

* S. Ball, *Multiple blocking sets and arcs in finite planes*, J. London Math. Soc. (2) 54 (1996) 581–593: the
  primary source for both prime-order bounds used in the repo. (i) A t-fold blocking set of PG(2,p), p > 3 prime,
  t ≤ (p+1)/2, with no line has ≥ tp + t + (p+1)/2 = (t + 1/2)(p+1) points. (ii) Arc form: m_n(2,p) ≤ (n−1)p + 1
  for n ≤ (p+3)/2, so m_4(p) ≤ 3p + 1. Primary not read (publisher host blocked). (i) is quoted in arXiv 2512.24689 §1.
  For (ii), all prime entries of the r = 4 (and r = 5) rows of the tables below have upper bound exactly (r−1)p+1:
  40, 52, 58, 70, 88, 94 at p = 13..31; 53, 69 for r = 5 at p = 13, 17.
* S. Ball, J. W. P. Hirschfeld, *Bounds on (n,r)-arcs and their application to linear codes*, Finite Fields Appl.
  11 (2005) 326–336: exact m_r(2,q), q ≤ 9 (m_4(5) = 16, m_4(7) = 22, m_4(8) = 28, m_4(9) = 28). Read through
  the reprint of the table in Braun.
* M. Braun, *New lower bounds on the size of (n,r)-arcs in PG(2,q)*, arXiv 1808.02702 (with the update
  arXiv 2106.05908). Tables 2, 3 give m_4: 11: 32; 13: 38..40; 16: 52; 17: 48..52; 19: 52..58; 23: 58..70;
  25: 64..76; 27: 66..82; 29: 70..88; 31: 75..94. The lower bounds come from ILP with prescribed automorphism groups
  (Braun–Kohnert–Wassermann method). Ball's online table (the q ≤ 19 source) was unreachable.
* Line-containing t-fold sets: arXiv 2512.24689 §2 (citing Bruen, JCTA 1992, Thm 2.1): if a t-fold blocking set B
  contains a line ℓ, then B∖ℓ is an affine (t−1)-fold blocking set, so |B| ≥ (t+1)q − t + 2. This is ≥ (t+1/2)(q+1)
  only for t ≤ (q+3)/4. The same paper constructs line-containing t-fold sets (t+1 lines in general position plus
  repair points). This answers W28's open question in part: with a line, only the Bruen-type bound was available to me.
  It is weaker than Ball's bound in the range t ≈ p/3 relevant here.
* PRIOR_ART (repo): the (38,4)-arc of PG(2,13) has 24 external lines; 523 classified (k,4)-arcs at q = 13 with
  ≥ 9 external lines (Hamed thesis, not exhaustive).
* Not found in the papers read: any upper bound on m_4(p) below 3p+1 for general primes, any (k,4)-arc bound that
  uses "no external line", any asymptotic lower-bound construction of size (2+ε)p.

## 3. What known bounds remove from the upper half [solid / data]

**3.1 Arc-size bounds.** Ball's m_4(p) ≤ 3p+1 removes a size only if the T1 top exceeds 3p+1, i.e. only at p = 5
(size 17; m_4(5) = 16). For p ≥ 7 the T1 top is < 3p + 2, and the known exact values m_4(7) = 22 and m_4(11) = 32 are
≥ the top (22, 31). So known arc bounds remove **0 upper-half sizes for every prime 7 ≤ p** (`out/window_upper.out`,
p ≤ 1000). (s = 22 at p = 7 is removed by the W1-A05 Fano argument, not by an arc bound.)

**3.2 Mod-3 counting, repo [known].** W1-A05 Thm 1 (case A: f ≥ min(2p−2, p+√p+1); case B: f(p−1) ≥ N − s; case C:
f ≥ (4p−4)/3) removes 227 of the 6623 upper-half sizes for 7 ≤ p ≤ 1000, always at the top. (Corrected in review: with
the trivial reading p+1 of the pencil branch only 201 would be removed, e.g. (29,71), (47,110), (71,161), (97,216)
differ, so the two readings are not equivalent. The 2p−2 reading is valid in the upper half by a mod-3 weight
argument: let Q be a point whose whole pencil lies in D; in a minimal set Q ∉ S, so g3 = a−2 ≥ 1 and g2 = p+3−a ≥ 1;
every point off S has weight ≡ c := s−1−p ≢ 0 (mod 3), so one of the two load classes through Q has the wrong weight,
and its ≥ p−3 off-S points other than Q need further defect lines, pairwise distinct and missing Q; hence f ≥ 2p−2.)
W1-A05 **Thm 2** (case A, f ≥ 3(p+1)/2; valid in the upper half by Blokhuis on D or a pencil in D, and then
f ≥ 2p−2 ≥ 3(p+1)/2) removes 265 further sizes, so the known baseline is **Thm 1 + Thm 2 = 492** (`out/baseline_vs_new.out`).
The repo's exact counting certificates (README; `results/counting/NOTE.md` §8) further give minimal cap-4 sets with
|S| ≤ 43 at p = 17 and ≤ 47 at p = 19, and p = 13 is settled (c = 5).

**3.3 Ball on U and Blokhuis on D, extended to the upper half [solid, cited].**

Lemma Q (restated in review to what the proof gives). Let p ≥ 7, 3 ∤ p, and let S be a (1..4)-set in residue case
A or B. If a point Q ∉ S lies on no tangent, then f ≥ 2p − 3 − ⌊(a−2)/2⌋, and f ≥ 2p − 2 when g4 = 0 (in particular
f ≥ p + 1).
Proof. In cases A and B every point off S lies on a defect line (Lemma 0: W(R) = a2 + 2a3 ≡ s−1−p ≢ 0). Since Q
has no tangent, its p+1 lines have loads ≥ 2. If none has load 4, all p+1 are defect lines and f ≥ p+1. Otherwise
let m ∋ Q have load 4. The p − 4 points of m off S other than Q each lie on a defect line. That line is not m and
does not pass through Q, and it meets m only once, so these are p − 4 distinct defect lines missing Q. With the
g2 + g3 = p + 1 − g4 defect lines through Q, f ≥ 2p − 3 − g4. Here g4 ≤ (a−2)/2 because g3 + 2g4 = Σ(x−2) = s − 2p − 2
at Q. So f ≥ 2p − 3 − ⌊(a−2)/2⌋ ≥ p + 1 for a ≤ 2p − 6, which holds throughout the window for p ≥ 7 (not at p = 5,
where a reaches 7 > 4). If g4 = 0 the weight argument of §3.2 gives f ≥ 2p − 2. ∎

Proposition U. Let S be a minimal (1..4)-set with s ≥ 2p+2, and t = ⌈T/3⌉ < p/2. Then either
(i) |U| ≥ (t + 1/2)(p+1) (U = lines of load ≥ 2, which is t-fold: W28 Lemma 1), and in case A also f ≥ 3(p+1)/2; or
(ii) some Q ∉ S lies on no tangent. Then t2 ≥ g2(Q) ≥ p + 3 − a and |U| ≥ (t+1)p − t + 2 (Bruen, since U ⊇ the
dual line Q*), and in cases A, B also f ≥ 2p − 3 − ⌊(a−2)/2⌋ (Lemma Q).
Proof. In a minimal set every point of S is on a tangent, so a dual line inside U (resp. inside D) is a point Q ∉ S
with no tangent. Otherwise U is line-free and Ball applies. In case A, D is a dual blocking set (W1-A05), so either
Blokhuis applies or D contains a dual line, which is again such a Q. At Q: g2 + g3 + g4 = p + 1 and g3 + 2g4 = a − 2. ∎

Result [data, `out/baseline_vs_new.out`, regenerated after review with Lemma Q at full strength and Thm 2 in the
baseline; minimal sets]: Prop. U + Lemma Q remove **69** upper-half sizes for 7 ≤ p ≤ 1000 beyond W1-A05 Thm 1 + 2
(examples (41,97), (89,199), (131,286); `out/noQ_beyond_known.out`). Total with the baseline: **561/6623 (8.5%)**, all
within the top 8 sizes. (The original draft used the weak form f ≥ p+1 of Lemma Q and the Thm-1-only baseline, and
reported "net gain 0" and "334 conditional"; with Lemma Q as proved, the 334 sizes are unconditional, and most of
them are already removed by Thm 2.) At p = 17 the result (44, 45) agrees with the repo's certificate bound ≤ 43.
Points off S with no tangent exist only for s ≥ 2p + 2 (they need T ≥ p + 1). This is the only structural feature
separating the halves; at the top it is handled by Lemma Q, and the remaining asymmetric gap is case C plus the
middle sizes. (`out/refined_cut.out` is from the original weak-Lemma-Q run and was not regenerated.)

## 4. Can an arc-size bound remove the upper half? [solid + data + heuristic]

Proposition K [solid; checked p ≤ 61, `out/twoconics_centre.out`; improves the two-conic remark of W33-nie-adapt (2p+2) by one point]. Let p be an odd prime, n a non-square,
C_λ : x² − n y² = λ z², O = (0:0:1). Then K = C_1 ∪ C_n ∪ {O} is a (2p+3, 4)-arc.
Proof. C_1 ∩ C_n ⊂ {z = 0} ∩ {x² = n y²} = ∅, and O lies on neither, so |K| = 2(p+1) + 1. A line meets each conic in
≤ 2 points, so loads are ≤ 4 off O. A line y = cx through O meets C_λ in 1 + χ((1 − nc²)/λ) points
(1 − nc² ≠ 0). For λ = 1, n the two values of χ differ by the factor χ(n) = −1. So exactly one of the two conics is met,
in 2 points. The line x = 0 gives χ(−n) and χ(−1), with product −1 again. So every line through O has load exactly 3. ∎
K is far from blocking (z = 0 is external; ≈ p²/4 external lines: 869 at p = 61).

Consequences.
* m_4(p) ≥ 2p + 3 for all odd primes. No bound on m_4 alone removes s = 2p + 3, so arc-size bounds can never empty the
  upper half. The best conceivable pure statement, m_4(p) = 2p + 3, would remove all upper-half sizes except 2p+3.
* Algebraic constructions seem to stop there. Absolutely irreducible quartic curves give ≤ p + 1 + 3⌊2√p⌋ (Serre; the conic pair of Prop. K is itself a
  reducible quartic with 2p+2 points), and three conics of the
  pencil already put ~p²/8 lines at load 6 [heuristic count]. Random and alteration constructions give only
  (k,4)-arcs of size O(p^{3/4}) [standard first moment]. So at large p, arcs of size 2p + Θ(√p) (the window top) would
  need non-algebraic, non-random structure, which is the same "bounded loads ⇒ structure" step as the whole problem.
* Data: records minus 2p are 10, 12, 14, 14, 12, 12, 13 for p = 11, 13, 17, 19, 23, 29, 31, i.e. 3.0, 3.3, 3.4, 3.2,
  2.5, 2.2, 2.3 times √p. The T1 top minus 2p is 2√(p+1.06) + 2.5 ≈ 2.4–2.75 √p in this range. The records cross
  the window top between p = 23 and 31. It cannot be told whether m_4(p) − 2p = O(1), Θ(√p) with constant < 2, or
  larger. The records are from group-restricted ILPs and may be far from optimal.
* Own searches [data, verified by the independent checker `check.py`]: diag(1,w,w²)-invariant CP-SAT, 30 s per group
  (`out/max_p*_m*.txt`). Reproduced m_4 ≥ 38 at p = 13 (m = 3 and m = 4, both optimal in class), m_4 ≥ 48 at p = 17
  (m = 8, optimal in class, 3 above the T1 top 45, t0 = 55) and m_4 ≥ 58 at p = 23 (m = 11, optimal in class, equal
  to the T1 top 58, t0 = 99). For p = 29..61 the 30 s runs were weaker than Prop. K (e.g. 95 < 97 at p = 47, 93 < 125
  at p = 61). So they say nothing about m_4 there. Unrestricted CP-SAT at p = 13 (40 s): 34. Annealing (`arcls max`,
  20 s): 27.

So at the level of size alone: known bounds remove nothing (p ≥ 7). An "ideal" bound m_4 = 2p + O(1) would remove all
but O(1) sizes of the upper half, but it is false for 7 ≤ p ≤ 23 (records ≥ the top). It is not supported or refuted for
large p by anything found. It is also a Segre-type statement about arcs at prime order, of the same difficulty as the
problem itself (it needs "a (k,4)-arc of size 2p + ω(1) does not exist", i.e. bounded loads ⇒ algebraic structure).

## 5. Blocking-sensitive version: τ(p,s) = min #external lines of an (s,4)-arc [data, heuristic]

The upper half is empty iff τ(p,s) ≥ 1 for all s ∈ [2p+3, top]. Annealing (`arcls t0`, swap moves, penalty 3 per
excess point, 8–10 s per size; `out/t0_q*.txt`). "none" = no (s,4)-arc reached at all, which is a search failure, not
non-existence: at q = 9, s = 28 the unital exists, and at q = 27, s = 54 the repo's cap-4 set exists, yet both were
missed.

| q | upper-half / mirrored lower-half pairs (s, 4q+5−s): best t0 found |
|---|---|
| 9 (moment window) | (21,20): 0/0, (22,19): 0/0, (23,18): 0/0, (24,17): 3/1, (25,16): 3/3, (26,15): 2/6, (27,14): 1/6, (28,13): none (unital!)/0 |
| 11 | (25,24): 2/2, (26,23): 2/2, (27,22): 4/3, (28,21): 5/0, (29,20): 6/4, (30,19): 9/7, (31,18): 13/9 |
| 17 | (37,36): 23/20, (38,35): 23/20, (39,34): 24/21, (40,33): 27/22, (41,32): 31/22, (42..45): none/30..23 |
| 19 | (41,40): 31/32, (42,39): 34/31, (43,38): 39/31, (44..49): none |
| 27 | sizes 44–51: 90–115; ≥ 52 (including the known 54-set): none |

Reading [heuristic]: local search finds the upper half slightly harder (larger t0, or no arc at all), but the same
happens at q = 9 and 27 where upper-half or centre cap-4 sets exist. So the asymmetry is at least partly
algorithmic, and the data neither supports nor refutes "upper half empty at primes". At p = 11 (c = 4) the only
(1..4)-set (t0 = 0) that the sweep reached was at s = 21, in the lower half; the true size spectrum of p = 11 cap-4
sets was not determined (open, see W32-classify-small).

## 6. What bound would remove all of the upper half (summary of requirements)

| formulation | removes | status |
|---|---|---|
| m_4(p) ≤ 3p+1 (Ball) | 0 sizes (p ≥ 7) | known |
| m_4(p) ≤ top_T1(p) − 1 | top size only | false for 7 ≤ p ≤ 23, unknown beyond |
| m_4(p) ≤ 2p + c | all but c − 2 sizes | false for c ≤ 2 (Prop. K); false for 7 ≤ p ≤ 23 for c < ~2√p+2.5; open |
| Prop. U + Lemma Q at full strength (Ball + Blokhuis, or a no-tangent Q) | +69/6623 sizes beyond W1-A05 Thm 1+2 (total 561, p ≤ 1000, top ≤ 8 sizes) | solid (minimal sets) |
| line-free (and line-containing) t-fold sets, t ≈ p/3, have excess ≥ max E_U(s) | everything | needs ≈ 2p excess vs Ball's (p+1)/2 at the middle (inherited from W28 §4 by the mirror symmetry of f, not recomputed); false for general t-fold sets at p = 13 (W28) |
| f ≥ 3p + 2 for all (1..4)-sets | whole window (both halves) | equivalent in strength to the problem; symmetric |
| every (k,4)-arc with 2p+3 ≤ k ≤ top has an external line | exactly the upper half | the target itself; blocking-essential |

What remains if the upper half were removed: s ∈ [2p + 5/2 − 2√(p+17/16), 2p + 2], i.e. 2p − 2√p + O(1) .. 2p + 2.
W28 / W1-A05 trim its lower end. The two-conic sets (2p+2, the lower half's top) show that this part is not
excludable by size alone either.

## 7. Why it stops

(a) The arc literature gives m_4(p) ≤ 3p+1 at primes and nothing sharper. Every true value known lies at or
above the window top for 7 ≤ p ≤ 23, so size bounds cannot act. (b) Blocking constraints are moment-symmetric between
the halves; the asymmetric part (points off S without a tangent, U containing dual lines) defeats Ball's theorem
in the upper half, and Lemma Q at full strength recovers only top sizes (69 beyond W1-A05 Thm 1+2). (c) Any decisive input is either a
Segre-type theorem for (k,4)-arcs at prime order (m_4(p) = 2p + O(1)) or a statement that uses blocking at the
middle of the window. Both are instances of the missing step "bounded loads ⇒ intermediate-scale structure".

## 8. Claims

| claim | label |
|---|---|
| windows: 8f = 24p+9−u²; T1 window s ∈ 2p+5/2 ± 2√(p+17/16); halves mirror under s ↦ 4p+5−s | solid (recomputed) |
| known arc bounds remove 0 upper-half sizes for p ≥ 7 (only s = 17 at p = 5) | solid, cited (Ball 1996 via tables; exact m_4 for q ≤ 11) |
| W1-A05 Thm 1 removes 227/6623 upper sizes (7 ≤ p ≤ 1000); Thm 1 + Thm 2 remove 492 | data (from repo theorems; minimal sets) |
| Lemma Q (f ≥ 2p−3−⌊(a−2)/2⌋, p ≥ 7), Prop. U | solid (Prop. U cites Ball 1996, Blokhuis, Bruen 1992) |
| Prop. U + Lemma Q add 69 sizes beyond W1-A05 Thm 1+2; total 561/6623 (8.5%), all in the top 8 sizes (p ≤ 1000) | data (minimal sets) |
| Prop. K: m_4(p) ≥ 2p+3 for all odd p (two double-contact conics + centre) | solid (checked p ≤ 61); probably classical, not found in the literature read |
| records m_4 vs T1 top: above for 7 ≤ p ≤ 19, equal at 23, 31, one below at 29 | data (Braun tables; p = 13, 17, 23 reproduced) |
| asymptotics of m_4(p) − 2p | open |
| t0-sweep asymmetry | heuristic (search-limited) |
| ROUTE TO PROOF | no |

## 9. Reproduction

```
cd scripts
python3 window_upper.py 1000 > ../out/window_upper.out
python3 baseline_vs_new.py 1000 > ../out/baseline_vs_new.out
python3 refined_cut.py 1000 > ../out/refined_cut.out
python3 noQ_gain.py 400 > ../out/noQ_gain.out
python3 noQ_beyond_known.py 1000 > ../out/noQ_beyond_known.out
# other scripts present: check.py (independent arc checker), cpsat_arc.py, orbit_arc.py, plane.py, arcls.c, sweep_t0.py
# the empty logs sweep_max.log / sweep_t0.log were removed
python3 twoconics_centre.py 61 > ../out/twoconics_centre.out
./sweep_max.sh                                  # orbit_arc.py + check.py, ~12 min
gcc -O2 -o arcls arcls.c -lm; mkdir -p ../planes
for q in 9 11 13 17 19 27; do python3 plane.py $q ../planes/pg$q.txt; done
./sweep_t0.sh                                   # ~14 min; planes/ is regenerable and not stored
python3 cpsat_arc.py ../planes/pg13.txt max 40  # unrestricted CP-SAT, p = 13
```

## 10. TRIED_LOG entry draft

### W38-m4-upper-half — Upper half of the C = 4 window via (k,4)-arc bounds plus blocking constraints
- **Wave / dir:** wave 38, 2026-12-12_wave38_m4_upper_half
- **Direction:** NO (size-window reduction): audit + small lemmas + data; barrier
- **Method & exact parameters:**
  - Window recomputed: 8f = 24p+9−(2s−4p−5)²; T1 window 2p+5/2 ± 2√(p+17/16); upper half s ≥ 2p+3; halves mirror under s ↦ 4p+5−s.
  - Source of the question: W33 ("the upper half needs m_4(p) ≥ 2p+2.5+2.45√p, open").
  - Literature: Ball 1996 (JLMS 54; t-fold (t+½)(p+1) and m_n(2,p) ≤ (n−1)p+1; primary unread, confirmed via arXiv 2512.24689 and the r = 4, 5 table rows); Ball–Hirschfeld 2005 and Braun arXiv 1808.02702 / 2106.05908 tables (m_4: 32, 38..40, 48..52, 52..58, 58..70, 70..88, 75..94 for p = 11..31); Bruen's bound (t+1)q−t+2 for line-containing t-fold sets.
  - Lemma Q (cases A/B, p ≥ 7: a point off S with no tangent forces f ≥ 2p−3−⌊(a−2)/2⌋). Prop. U: W28 Prop. 3 extended to s ≥ 2p+2 (Ball on U / Blokhuis on D, or a no-tangent point Q with t2 ≥ p+3−a, Bruen bound on U). Type-level scan for 7 ≤ p ≤ 1000.
  - Prop. K: C_1 ∪ C_n ∪ {O} (x²−ny² = λz², n non-square) is a (2p+3,4)-arc for every odd p (checked p ≤ 61).
  - diag(1,w,w²)-invariant CP-SAT max-arc search, 30 s/group, p = 17..61 (24 runs); unrestricted CP-SAT and annealing at p = 13; annealing min-t0 sweep over the window at q = 9, 11, 17, 19, 27 (8–10 s per size).
- **Outcome:**
  - Upper half has 6623 sizes for 7 ≤ p ≤ 1000. Known arc bounds remove 0 (only s = 17 at p = 5). For minimal sets: W1-A05 Thm 1 removes 227, Thm 1 + Thm 2 remove 492, Prop. U + Lemma Q (full strength) add 69: total 561/6623 (8.5%), all within the top 8 sizes (corrected in review from "227 + 0, 334 conditional").
  - m_4(p) ≥ 2p+3 always (Prop. K), so no size bound empties the upper half. Records (Braun) are ≥ the T1 top for 7 ≤ p ≤ 23 (13: 38 > 36, 17: 48 > 45, 19: 52 > 49, 23: 58 = 58), 70 < 71 at 29, 75 = 75 at 31. Reproduced 38 (p = 13), 48 (p = 17), 58 (p = 23) as optimal in their invariant classes; 30 s searches at p ≥ 29 were below Prop. K (uninformative).
  - Answer to the W28 untried variant: for t-fold sets containing a line only Bruen's (t+1)q−t+2 was found; it is below Ball's bound for t > (q+3)/4, which is the case for U in the upper half.
  - Min-t0 sweep: the upper half looks slightly harder, but the search also misses the unital (q = 9, s = 28) and the q = 27 54-set, so this is search-limited (heuristic, no signal).
  - ROUTE TO PROOF: no.
- **Why it stopped:** barrier. Size bounds cannot act, because the true m_4 is at or above the window top for 7 ≤ p ≤ 23 and ≥ 2p+3 always. Blocking constraints are mirror-symmetric in f. The only asymmetry (no-tangent points, U containing dual lines) defeats Ball's theorem; Lemma Q closes it only at the top sizes. Removing the upper half needs either a Segre-type m_4(p) = 2p+O(1) at prime order or a blocking-essential statement at the window middle: the same missing "bounded loads ⇒ structure" step.
- **Untried variants:** check Ball, "On intersection sets in Desarguesian affine spaces", Europ. J. Combin. 21 (2000), for an improvement of Bruen's affine t-fold bound when gcd(t,p) = 1 (would strengthen branch (ii) in case C); read Ball 1996 primary for a line-containing version of the prime t-fold bound (would give back branch (ii)); exclude no-tangent points at the top (Q-points have ≥ p+3−a load-2 lines through Q, so almost all defect lines pass through Q: second-order counting); longer invariant ILP runs for m_4(p), p = 37..61, to see whether records stay ≥ the T1 top (tests m_4 − 2p vs 2√p); exact τ(p,s) (min external lines) for the upper half at p = 11 by CP-SAT; size spectrum of the p = 11 cap-4 sets (does it meet the upper half?).
