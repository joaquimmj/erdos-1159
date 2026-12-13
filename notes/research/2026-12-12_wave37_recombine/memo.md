# Wave 37: recombination of the mined literature tools with the repo lemmas (W37-recombine)

Status: research memo, reviewed (review.md); the four statements hold, no route to proof; A1 adds only 70 new
top-of-window sizes (13 ≤ p ≤ 1009) after counting W1-A05 Thm 1(B)/(C); review edits E1–E6 applied (marked "corrected after review").

Inputs: the two wave-37 literature memos (`2026-12-12_wave37_mine_blocking/`, `2026-12-12_wave37_mine_polynomial/`),
paper/pg13 (Lemma P, Lemma Δ, Lemma T, the standard equations), W28-p6, W31-bbm-arcs, W32-target-cap4, W33-synthesis,
W33-sdp-prime-axioms. Before starting, BARRIERS_INDEX.md was read and TRIED_LOG.md was searched for every chain
below (keywords: Ball, t-fold, U, cube direction, Lemma T, formal root, Padé, transversal, I(f), Ball–Gács, codeword,
small weight, Chouinard). None of the four chains appears there in the order used here; overlaps are named in each
section.

Labels: **SOLID** (proved here, or exact computation), **SOLID mod X** (solid if the cited result X holds as stated),
**DATA** (finite computation; maxima over samples unless said otherwise), **HEURISTIC**.

Scripts are in `scripts/`, outputs in `data/`. Total compute: about 15 CPU-minutes, one core.

Notation. S ⊂ PG(2,p) is a (1..C)-set: 1 ≤ x_L := |S ∩ L| ≤ C for every line L. s = |S|, N = p²+p+1, T = s−p−1,
t_j = #{L : x_L = j}, v_j(P) = #{L ∋ P : x_L = j}. For C = 4: D = t₂+t₃ and the window identity
8D = 24p+9−u², u = 2s−4p−5 (it is the moment identity Σ(x−1)(4−x)t_x = 2D written in s).

---

## 0. Summary

| # | Chain (order) | Main statement | Label | Reaches the window centre? |
|---|---|---|---|---|
| A1 | Ball t-fold bound (Result A, no line-free hypothesis) on U = {x_L ≥ 2} → window identity → W1-A05 Thm 2 → exact q = 17, 19 pipelines | Prop A1: for C = 4, T = 3t−r, the sizes with u² > (22−4r)p+3−4r are excluded in the residue classes not covered by W1-A05 Thm 2 (case A). New (corrected after review, counted against W1-A05 Thm 1(B), 1(C) and Thm 2): 70 sizes over 13 ≤ p ≤ 1009 (19 for p ≤ 397), all with r = 2 and p ≡ 2 (mod 3); 6 spectra of the open q = 17, 19 lists (5 of them at s ≤ 2p+1, covered by W28-p6 Prop 3 but never added to the pipeline; 1 at s = 45 needing Result A) | SOLID mod Ball 1996 | no: slack ≥ (5/2−r)p at the centre; satisfied by the q = 9, 27 sets |
| A2 | Lemma Δ's reduced Rédei polynomial → Lemma T's power sums → (C−1)-th root of G·Φ^{C−2} with an interpolating defect polynomial Φ → Lemma T's incidence count | Theorem A2 (defect-tolerant Lemma T): if the defect polynomials E_m of a set M' of directions on a line are specialisations of one Φ of total degree d0 = deg_X Φ, then \|M'\| ≤ (e+(C−2)d0)(p+e)/((C−1)e−(C−2)d0) | SOLID | only for C = 4 and only if > ≈ 2p/3 directions of one line have algebraically aligned defects (observed ≤ 9, generic count (d0+3)/2); vacuous for C ≥ 5 (defect degree Θ(p)) |
| A3 | transversal graph f ⊂ S → Ball–Gács index I(f) → Ball–Gács Thm 2.4 / 3.2 | the chain gives structure only if some transversal has I(f) > 2√(p−1) − 7/4; maximum over transversals observed 2–4 at p = 7..31 (threshold 3.2–9.2), equal to the random-model prediction, which stays below 2√p for every fixed C (ratio √(ln C / (2 ln p))) | DATA + HEURISTIC; the BG statements SOLID mod BG | no |
| A4 | load-class codewords c_λ = Σ λ(x_L)[L] of the p-ary line code → small-weight theorems (Chouinard, Szőnyi–Weiner Cor 4.10, Bagchi) | Prop A4: if c_λ uses 4 ≤ n ≤ p−2 lines, wt(c_λ) ≥ n(p+2−n) ≥ 4p−8, so Prop A4 excludes 4 ≤ n ≤ p−2; the relevant load-class codewords use n ≥ p−1 lines, where small weight would mean a clean majority, which the moments do not force (W32 LP); on the witnesses wt(c_λ) is the size of the union of the defect lines, 0.55–1.0·N (corrected after review) | SOLID (n ≤ p−2) + DATA | no |

No chain acts at the centre of the window. Each stops at a precise, named point: A1 at the Tarski barrier (the q = 3^r
two-graph sets satisfy the row), A2 at "defects of more than 2p/3 directions on one line lie on one low-degree dual
curve", A3 at "some transversal inside S has I(f) ≳ 2√p", A4 at "almost all points are clean". These are four
forms of the missing step "bounded loads ⇒ intermediate-scale structure". A2 gives the sharpest form found for C = 4.

---

## 1. A1 — Ball's t-fold bound on U over the whole window, inside the exact pipelines

### 1.1 Statement

Ingredients:
- W37-mine-blocking Result A (Ball, J. London Math. Soc. (2) 54 (1996), Thm 1.2 = 4.2, read there from the author's
  preprint). For p > 3 prime and 2 ≤ t < p, every t-fold blocking set B has |B| ≥ min((t+½)(p+1), (t+1)p); B may
  contain a line and need not be minimal.
- U = {L : x_L ≥ 2}, viewed in the dual plane, is ⌈T/3⌉-fold for a (1..4)-set, and 3|U| = T(p+1)+p+2t₂+t₃ (W28-p6).
- The window identity and W1-A05 Thm 2 (case A, s ≡ 1−p mod 3: D ≥ 3(p+1)/2), with its siblings Thm 1(B) and
  Thm 1(C). (Corrected after review: an earlier draft also listed "the half-window exclusion s ≤ 2p (paper
  Lemma Δ(ii), W17)". That was false: Lemma Δ(ii) is the squarefreeness of G, and W17 Thm 1(a) says s ≤ 2p ⇒ G
  squarefree; neither excludes sizes. Counterexamples in the repo: the Klein set, s = 21 < 2p at p = 11; the BBW
  12-set at p = 7. The counts below are unaffected, since Core(p) is restricted to s ≥ 2p+1 by choice.)

**Prop A1 (SOLID mod Ball 1996).** Let p > 3 be prime and S a (1..4)-set of PG(2,p). Write T = 3t−r with r ∈ {0,1,2},
and assume 2 ≤ t ≤ (p−1)/2. Then

  D + t₂ = 2t₂ + t₃ ≥ (r + ½)p + r + 3/2,

and, since t₂ ≤ D,

  **D ≥ ((2r+1)p + 2r + 3)/4, equivalently u² ≤ (22−4r)p + 3 − 4r.**

*Proof.* 3|U| = T(p+1) + p + D + t₂ and |U| ≥ (t+½)(p+1) (Ball, branch t < p/2; the exact fold of U may exceed ⌈T/3⌉, but Ball's bound
min((t+½)(p+1),(t+1)p) is non-decreasing in t, so using t = ⌈T/3⌉ is valid). So
D + t₂ ≥ (3t + 3/2 − T)(p+1) − p = (r + 3/2)(p+1) − p, and t₂ ≤ D gives 2D ≥ (r+½)p + r + 3/2. Insert 8D = 24p+9−u². ∎

The spectrum form (used for the pipelines) is exact rather than through t₂ ≤ D: with
Q₃ = s²−(3p+4)s+3N and Q₂ = (s²−(2p+3)s+2N)/2 one has t₂ = 3t₄−Q₃, t₃ = Q₂−3t₄, so |U| = Q₂−Q₃+t₄ and the Ball row
reads **t₄ ≥ B(t) − Q₂ + Q₃**.

Residues (corrected after review). Case A of W1-A05 is T ≡ p (mod 3), i.e. r = 2 for p ≡ 1 and r = 1 for p ≡ 2
(mod 3), and there D ≥ 3(p+1)/2 is stronger than Prop A1. The r = 0 class (T ≡ 0) is case C of W1-A05, where
Thm 1(C) gives D ≥ (4p−4)/3, far above Prop A1; the r = 1 class with p ≡ 1 (mod 3) is case B, where the elementary
Thm 1(B), D ≥ (N−s)/(p−1) ≈ p, beats (3p+5)/4. So at the size level Prop A1 adds only:
- r = 2 (T ≡ 1) when p ≡ 2 (mod 3): u² > 14p−5 is excluded (this is the W28-p6 "case-B gain").

On the lower side (u < 0, s ≤ 2p+2) this is W28-p6 Prop 3. On the upper side it is new through Result A.
Asymptotically the excluded part of the window is the outer 23.6% of the u-range in that one residue class; the
number of new sizes per prime is about (√24 − √14)·√p/6, so O(√p) out of
a window of ≈ √(24p) ≈ 4.9√p sizes. The centre (|u| ≤ √(14p)) is untouched for every residue.

### 1.2 Computation (`scripts/a1_ballU_core.py`, `data/a1_ballU_core.json`)

- Core(p) := sizes s ≥ 2p+1 of the C = 4 window with an admissible spectrum surviving W1-A05 Thm 2. Over the 164
  primes 13 ≤ p ≤ 1009 the total goes from 7,702 to 7,071 (631 sizes removed; 185 over 71 primes for p ≤ 397, the
  same count as W37-mine-blocking §2, which used the same cut1). Examples: p = 13: s = 37; p = 23: s = 58,
  60; p = 397: u = 89, 95, 97 (s = 841, 844, 845); p = 1009: u = 137, 143, 149, 151, 155.
  **Correction after review:** these counts are relative to W1-A05 Thm 2 only, which inherited the same omission in
  W37-mine-blocking. Against the full W1-A05 result (Thm 1(B), 1(C) and Thm 2) only **70** sizes are new over
  13 ≤ p ≤ 1009 (19 for p ≤ 397), all with r = 2 and p ≡ 2 (mod 3); e.g. p = 23: s = 58 only; p = 13, 397, 1009:
  none. Against Thm 1(B) + Thm 2 alone (if Thm 1(C) is not relied on): 189 (58 for p ≤ 397). The other sizes are
  already excluded by W1-A05. Every survivor satisfies
  the closed form of Prop A1 (checked: 0 violations), and every removed u lies beyond the predicted threshold.
- Open spectra of `results/counting/final_status_p17.txt` and `final_status_p19.txt` (level-1 and level-2
  certificates already applied). The Ball row removes:
  - p = 17: case 9-31, t₄ = 61; case 10-31, t₄ ∈ {59, 60, 61} (s = 31 ≤ 2p+1: these are covered by W28-p6 Prop 3,
    which is SOLID mod Ball but was never added to the pipeline);
  - p = 19: case 11-36, t₄ = 81 (s = 36 ≤ 2p+1, same remark); case 14-45, t₄ = 141 (s = 45 ≥ 2p+2: needs Result A).

  No (k,s) case is closed. The open size ranges [30, 43] (p = 17) and their p = 19 analogue are unchanged.
- Characteristic filter (`scripts/a1_charfilter.py`, `data/a1_charfilter.json`). The row |U| ≥ Ball(t) holds with
  margin 6 on the three q = 9 sets (s = 18, |U| = 41 vs 35) and margin 21 on the q = 27 54-set (|U| = 287 vs 266),
  as W33-sdp-prime-axioms predicted for the 2q two-graph sets. The row is prime-only as a theorem but is satisfied by
  the characteristic-3 sets at the centre, so by the Tarski–Seidenberg barrier (W19, W33-sdp Thm 1) no system built
  from it and the moment identities can reach the centre.

### 1.3 Why A1 stops

At the centre D ≈ 3p, so the Ball row has slack D + t₂ − (r+½)p ≥ (5/2 − r)p ≥ p/2. A centre-reaching version would
need an excess bound of about 3–5 times Ball's for t ≈ p/3 (W28-p6). That is false for general t-fold sets at
p = 13 (W28-p6) and, by W33-sdp Thm 2, false asymptotically for every C ≥ 5. Bookkeeping value only: the pipeline rows
for p = 17, 19 should include the Ball row.

---

## 2. A2 — Lemma T with algebraically interpolated defects (Theorem A2)

### 2.1 Motivation: the only sub-p-degree object at the centre

At the C = 4 centre (s ≈ 2p+2) the reduced Rédei polynomial G of Lemma Δ has degree e = s−w−p ≈ p. Every
degree argument on G or on the pencil polynomials of Lemma P is then vacuous (the "2/3 barrier", W16–W18, and
W32-target-cap4 Prop 2.1). The cube root of Lemma T (power sums π_k(Y)/3 and Newton) has total degree f = e/3 ≈ p/3.
It is the only polynomial of degree < p canonically attached to (S, ℓ) at the centre. Lemma T uses it only at
exact cube directions (all lines through R_m of load 1 or 4). Those are rare: ≤ 1 per line from p = 13 on (W31-bbm-arcs
census), and they are not forced by the moments (W32). W31-bbm-arcs listed a "Padé (signed-weight) version" as
untried, and W32 listed "T* for near-cube directions" as untried. Theorem A2 is the version that tolerates defects,
provided the defects are algebraically aligned.

At the C = 4 centre, defects are bounded on average. For V ∉ S one has exactly
v₁(V) = p+1 − T/3 − (2v₂(V)+v₃(V))/3. Summing (E1) over V ∉ S gives
Σ_{V∉S}(2v₂+v₃) = 2(p−1)t₂ + (p−2)t₃. With D = 3p+1 at s = 2p+2, the mean defect per off-S point is therefore
(D+t₂)/p + O(1), between 3 and 6. Pencils are near-cube with O(1) defect lines on average. This is not new as a
count (it is the D ≈ 3p statement of W32), but it is the regime in which a defect-tolerant Lemma T would act.

### 2.2 Statement and proof

Setting. p prime, C ≥ 3, k = C−1, p > C. S is a (1..C)-set and ℓ a line with w = |S∩ℓ|. Coordinates: ℓ = {z = 0},
V = (0,1,0) ∈ ℓ (V need not be in S), A = S∖ℓ with |A| = p+e, and directions R_m = (1,m,0). For R_m ∉ S and c ∈ F_p
put n_m(c) = |A ∩ {y = mx+c}| ∈ [1, C]. Define ε_m(c) = (n_m(c)−1) mod k, the defect polynomial
E_m(X) = ∏_c (X−c)^{ε_m(c)} (monic, of degree d_m), and μ_m(c) = ((n_m(c)−1) + (k−1)ε_m(c))/k. The last is an
integer, equal to ⌊(n−1)/k⌋ + ε; for C = 4 it is (0,1,2,1) for n = (1,2,3,4). It is ≥ 1 iff n ≥ 2.

**Theorem A2 (SOLID).** Let M' be a set of slopes with R_m ∉ S. Let Φ(X,Y) = X^{d0} + Σ_{i=1}^{d0} φ_i(Y)X^{d0−i}
∈ F_p[X,Y] with deg φ_i ≤ i (total degree d0), such that Φ(X,m) = E_m(X) for every m ∈ M'. Put
h = (e + (k−1)d0)/k and assume 1 ≤ h ≤ p−2. Then:
1. there is H ∈ F_p[X,Y], monic in X of X-degree h and total degree h, with H(X,m) = ∏_c (X−c)^{μ_m(c)} for every
   m ∈ M';
2. every affine point Q = (x₀,y₀) that is not a *centre* (X + x₀Y − y₀ ∤ H) lies on at most h lines y = mx+c with
   m ∈ M' and n_m(c) ≥ 2; there are at most h centres;
3. **|M'|·(e + ⌈e/k⌉ − h) ≤ h(p+e)**. If ke > (k−1)d0 this reads
   **|M'| ≤ (e + (k−1)d0)(p+e) / (ke − (k−1)d0).**

*Proof.* (1) Let π_j(Y) = Σ_{(a,b)∈A}(b−aY)^j, of degree ≤ j. Let p_j^Φ(Y) be the j-th power sum of the roots of Φ
in F_p(Y)‾. By Newton's identities (integral, no division) p_j^Φ is isobaric of weight j in the φ_i, so it has degree
≤ j. Put P_j = (π_j + (k−1)p_j^Φ)/k (k invertible since p > C), of degree ≤ j. For m ∈ M' and 1 ≤ j ≤ p−2,
π_j(m) = Σ_c n_m(c)c^j = Σ_c (n_m(c)−1)c^j because Σ_c c^j = 0. Also p_j^Φ(m) = Σ_c ε_m(c)c^j. Hence
P_j(m) = Σ_c μ_m(c)c^j: these are the power sums of the multiset {c^{μ_m(c)}}, which has exactly
Σ_c μ_m(c) = (e + (k−1)d_m)/k = h elements, since d_m = d0 on M'. Define e_0 = 1 and
e_i = (1/i)Σ_{l=1}^{i}(−1)^{l−1}e_{i−l}P_l for i ≤ h (needs h < p). Each e_i has degree ≤ i. Then
H = Σ_i (−1)^i e_i(Y)X^{h−i} has total degree h, and Newton's identities give H(X,m) = ∏(X−c)^{μ_m(c)} on M'.
(2) is Lemma T (T2) verbatim: η_Q(Y) = H(y₀−x₀Y, Y) has degree ≤ h and vanishes at each m ∈ M' for which Q's line of
slope m has μ ≥ 1. If η_Q ≡ 0 then the monic linear X + x₀Y − y₀ divides H, and distinct centres give coprime factors.
(3) Count pairs (Q, m) with Q ∈ A, m ∈ M', and Q on a line of slope m with n ≥ 2. For fixed m there are p+e−τ_m such Q,
where τ_m is the number of tangent lines through R_m other than ℓ. The p−τ_m non-tangent lines carry the total excess
e with at most k each, so p−τ_m ≥ ⌈e/k⌉. A non-centre lies in ≤ h pairs and a centre in ≤ |M'|, so
|M'|(e + ⌈e/k⌉) ≤ h(p+e−z) + z|M'| ≤ h(p+e) + h|M'|. ∎

Remarks (SOLID).
- d0 = 0 (Φ = 1) is the pure-direction case: |M'| ≤ (p+e)/k. For C = 4 this is (p+3f)/3, slightly weaker than Cor T*
  of W32 ((p+2f)/3), which counts centres more carefully. The same refinement applies to Theorem A2 but is not needed
  for the asymptotics below.
- Spurious roots are allowed. If Φ(X,m) = E_m(X)·U_m(X)^k for some polynomial U_m, then (1)–(3) hold unchanged with
  d0 = deg_X Φ. (Corrected after review:) then P_j(m) = Σμc^j + (k−1)Σ_{U_m(u)=0} u^j, so the extra roots enter
  H(X,m) with multiplicity k−1; this only enlarges the vanishing set of η_Q in (2), h is unchanged, and the count in
  (3) stays valid.
- Characteristic: the proof divides by k = C−1 and by 1..h. It is void when p | C−1 (e.g. C = 4 in characteristic 3),
  so the characteristic filter of W33-synthesis is passed automatically. It uses blocking (μ ≥ 0) and the cap
  (p−τ_m ≥ ⌈e/k⌉).

### 2.3 What it would take, and why it stops

C = 4, centre (s = 2p+2). For w = 1: e = p+1 and the bound is (p+1+2d0)(2p+1)/(3p+3−2d0) = 2p/3 + O(d0). For w = 4:
e = p−2 and it is (p−2+2d0)(2p−2)/(3p−6−2d0) = 2p/3 + O(d0). Since |M| = p+1−w, **Theorem A2 contradicts the
existence of S as soon as some line ℓ has more than ≈ 2p/3 + O(d0) directions whose defect polynomials E_m are the
specialisations of one Φ of total degree d0 = o(p)** (more precisely: whenever |M'| exceeds the displayed bound).

Generic count (HEURISTIC). Φ has Σ_{i≤d0}(i+1) = d0(d0+3)/2 free coefficients. Matching E_m on |M'| directions
imposes d0·|M'| conditions. So for "random" defects one expects |M'| ≤ (d0+3)/2, against a requirement of ≈ 2p/3. The
needed statement is that defects align algebraically on a positive fraction of the directions of one line. It is a
dual, defect-level version of S* (W33-synthesis: S lies mostly on a bounded union of curves).

C ≥ 5: vacuous. Here ε = (n−1) mod (C−1) is non-zero for every load 2..C−1, so d_m is of order e. On the witnesses
the mean of d_m is 0.3–0.9·p (0.7–0.9·p at window-centre sizes) (`data/a2_defect_interp.txt`). With e = αp and d0 = βp the bound is below p+1 only if
(α + (k−1)β)(1+α) < kα − (k−1)β; for C = 5 at the centre (α ≈ 1.5) this needs β < 0.21. So for C ≥ 5 Theorem A2 says
nothing unless a line has more than half its directions of abnormally small defect degree with aligned defects.

Data (`scripts/a2_defect_interp.py`, `data/a2_defect_interp.json`, DATA). For every line ℓ, two choices of V ∈ S∩ℓ, and
every defect degree d0, the script computes an upper bound for the largest admissible M'. It is the largest set of
directions with d_m = d0 on which the first coefficient of E_m is affine in m and, for d0 ≥ 2, the second is at most
quadratic (higher coefficients are not checked). The value reported is the maximum over all lines, so it is selection-biased upward.

| set | p | s | C | max pure dirs (d0 = 0) | max \|M'\| (d0 ≥ 1) | its bound | mean d_m |
|---|---|---|---|---|---|---|---|
| q7_cap4 (centre, s = 2p+2) | 7 | 16 | 4 | 1 | 4 (d0 = 5) | 36 | 3.8 |
| q11_cap4 (Klein) | 11 | 21 | 4 | 4 | 4 (d0 = 6) | 51 | 3.9 |
| q13_cap5 | 13 | 29 | 5 | 0 | 6 (d0 = 13) | 104 | 9.7 |
| q17_cap5 | 17 | 44 | 5 | 0 | 4 (d0 = 16) | 61.5 | 14.8 |
| q19_cap5 | 19 | 50 | 5 | 0 | 4 (d0 = 16) | 55.8 | 17.2 |
| PG2_13_cap5_s21_1 | 13 | 21 | 5 | 4 | 9 (d0 = 3) | 64 | 3.9 |
| PG2_23_cap5_s53_1 | 23 | 53 | 5 | 0 | 6 (d0 = 26) | 196 | 18.9 |
| PG2_29_cap5_s78_1 | 29 | 78 | 5 | 0 | 3 (d0 = 19) | 60.3 | 24.1 |
| PG2_31_cap5_s75_1 | 31 | 75 | 5 | 0 | 4 (d0 = 21) | 74.1 | 21.1 |

The largest ratio |M'|/bound is 0.94, on PG2_13_cap5_s21_1 (s = 1.6p, lower window, pure directions with e = 4). In
that regime Lemma T is already near-tight. (Corrected after review:) the ratio is ≤ 0.16 for the cap-5 witnesses at s ≈ 2.2–2.7p, and 0.33 on q7_cap4 at the
C = 4 centre (s = 2p+2), where the bound exceeds p+1. The C = 4 data exist only for
p ≤ 11 (c(PG(2,13)) = 5), where the bound is above p+1 for d0 ≥ 1 and so uninformative. The C = 4 statement in §2.3 is
asymptotic and untested beyond p = 11.

Overlaps: L2 and Thm P of W31-bbm-arcs (pure directions only), Lemma T/T* (exact cube directions), and the
near-cube identities of W16 (degree e, hence the 2/3 barrier). Theorem A2 was not found in the repo or in the literature read. It is a routine
combination of Lemma T with a power-sum correction, and no novelty is claimed.

---

## 3. A3 — transversal graphs inside S and the Ball–Gács index

### 3.1 The chain

Choose a point V and a line ℓ∞ ∋ V. If every other line through V (a "column") meets S∖{V} in at least one affine
point, choosing one point per column gives the graph of a function f: F_p → F_p contained in S. There are ∏ x_col such
graphs. Every line meets such a graph in ≤ C points.

Ball–Gács (Europ. J. Combin. 30 (2009); author preprint dated 19 Nov 2007, from the UPC repository, read in full)
define I(f) = min{i+j : Σ_x x^j f(x)^i ≠ 0} (preprint p. 1). Their results used here (SOLID mod BG):
- Thm 2.4: if I(f) > (p−1−2ε)/t + t − 2 + ε (ε = 0 for I(f) odd, 1 for I(f) even), then every line meets the graph in
  ≤ t−1 points or in ≥ I(f)+3−t > (p−1)/t + 1 points.
- Thm 3.2: if I(f) ≥ (p+5)/3, the graph lies on a curve of degree 2.
- Conj 2.5: under the hypothesis of Thm 2.4, the graph lies on a curve of degree t−1.

The hypothesis of Thm 2.4 can hold for some t only if I(f) > 2√(p−1) − 7/4 (abstract).

Chain: (i) find a transversal graph with large I(f) inside S; (ii) Thm 2.4 with t ≤ C turns the cap into
"≤ t−1 points per line" for the graph; (iii) Thm 3.2 or Conj 2.5 puts the graph on a curve of degree t−1;
(iv) a closure argument (W33-synthesis Closure Lemma) would then need most of S on few such curves.

Step (ii) adds nothing by itself: lines meet the graph in ≤ C points anyway, so Thm 2.4 with t = C+1 is consistent with
every cap-C graph, and with t ≤ C it only lowers the cap on the graph. Step (iii) gives a conic or a curve of degree
t−1 carrying p of the s points, and no contradiction with blocking follows from that alone (step (iv) needs almost all
of S on bounded-degree curves, W33). Everything therefore rests on step (i), which is not forced.

### 3.2 Data (`scripts/a3_transversal_I.py`, `scripts/a3_q27_targeted.py`, `data/a3_*.json`)

The exact maximum of I(f) over all transversal graphs for a given (V, ℓ∞) is computed by meet-in-the-middle on the
vectors (Σ_x x^j f(x)^i)_{i≥1, i+j<n}. I(f) is invariant under f ↦ αf + cx + d and x ↦ ax + b, so this is intrinsic.
Eight to sixteen sampled (V, ℓ∞) per set, V ∉ S and V ∈ S:

| set | p | s | C | max I(f) | BG threshold 2√(p−1)−7/4 | random-model max | log₁₀ #graphs |
|---|---|---|---|---|---|---|---|
| q7_cap4 | 7 | 16 | 4 | 2 sampled; 3 in the full V ∈ S scan (corrected after review) | 3.15 | 2 | 1.1–1.6 |
| q11_cap4 | 11 | 21 | 4 | 2 | 4.57 | 2 | 1.2–1.6 |
| q13_cap5 | 13 | 29 | 5 | 3 | 5.18 | 3 | 2.6–3.4 |
| q17_cap5 | 17 | 44 | 5 | 4 (V ∈ S), 3 (V ∉ S) | 6.25 | 3 | 4.8–5.3 |
| q19_cap5 | 19 | 50 | 5 | 3 | 6.74 | 3 | 5.5–5.9 |
| PG2_23_cap5_s53_1 | 23 | 53 | 5 | 3 | 7.63 | 3 | 5.1–6.0 |
| PG2_29_cap5_s78_1 | 29 | 78 | 5 | 4 | 8.83 | 4 | 8.9–9.8 |
| PG2_31_cap5_s75_1 | 31 | 75 | 5 | 4 | 9.20 | 3 | 8.2–8.6 |
| q9 sets (char 3) | 9 | 18 | 4 | 2 sampled; 4 in the full V ∈ S scan of set 0 | 3.91 | 2 | 1.1–2.4 |
| q27_54set (char 3) | 27 | 54 | 4 | 3 sampled (V ∉ S); 10 in the V ∈ S scan | 8.45 | 3 | 4.7–7.8 |

Random model (HEURISTIC). I(f) ≥ n imposes n(n−1)/2 conditions in F_p. If they behave independently over the
∏ x_col graphs, the largest n satisfies n(n−1)/2 · ln p ≈ ln ∏ x_col ≈ p ln c̄, where c̄ ≤ C is the geometric mean
column load. So max I(f) ≈ √(2p ln c̄ / ln p), and the ratio to the Ball–Gács threshold 2√p is √(ln c̄/(2 ln p)) → 0 for
fixed C. The prime data agree with the model to within 1.

### 3.3 Characteristic contrast

On the q = 9 set 0, the scan over all (V ∈ S, ℓ∞) finds a transversal with I(f) = 4, above the q = 9 value 3.91 of the
threshold formula. BG is a prime-field theorem, so this is a comparison, not an application. On the q = 27 two-graph
set the natural transversal is the graph of x ↦ x³ (or its twist), for which Σ_x x^{j+3i} ≠ 0 forces j+3i ≡ 0 mod 26,
and so I = 10 > 8.45. The exhaustive scan over (V ∈ S, ℓ∞ ∋ V) (`data/a3_targeted.json`) finds exactly two
admissible pairs (every other pair has a tangent column), with I(f) = 6 and I(f) = 10, the second matching the hand
value. The same scan at p = 13 (q13_cap5, 19 admissible pairs) gives max I = 3, and at p = 11 (Klein set) no pair is
admissible. So the structured (subfield / Frobenius) transversals that make c(PG(2,3^r)) = 4 are exactly the ones with
large I(f), above the threshold formula. At primes nothing comparable is observed.

### 3.4 Status

DATA at p ≤ 31; HEURISTIC asymptotics. The chain needs "a (1..C)-set contains a transversal graph with
I(f) ≳ 2√p", which is a "bounded loads ⇒ structure" statement of the same type as A2's. Overlap: W31-directions
(direction counts of transversals, ν ≤ 3 measured) and W35-pseudorandom (list recovery). I(f) ≥ M(f)+1 makes this
chain formally stronger than the direction route of W31, since I(f) can be large with few undetermined directions,
but the data show no such transversals.

---

## 4. A4 — small-weight codewords of the line code

Chain: for λ: {1..C} → F_p, c_λ := Σ_L λ(x_L)[L] lies in the p-ary code C(2,p) of lines (point coordinates). Its
value at P is Σ_j λ_j v_j(P) mod p. If wt(c_λ) ≤ 4p−22 (p > 17), Szőnyi–Weiner Cor 4.10 (W37-mine-blocking B12)
makes c_λ a combination of ≤ 3 lines (or their Example 4.7). That would say the load class is, modulo p, a "point
potential" up to 3 lines. This is non-linear information (a weight-gap theorem), so the W26 barrier on linear mod-p
identities does not apply to it a priori.

**Prop A4 (SOLID).** If λ_j ≠ 0 for exactly the loads j used by c_λ, and c_λ involves n lines with 4 ≤ n ≤ p−2, then
wt(c_λ) ≥ n(p+2−n) ≥ 4p−8 > 4p−22.

*Proof.* A point on exactly one of the n lines has value λ_j ≠ 0. A point on m ≥ 2 of the lines is counted m times in
Σ|L| = n(p+1) and m ≤ 2·binom(m,2), so at least n(p+1) − 2·binom(n,2) = n(p+2−n) points lie on exactly one line, and
n(p+2−n) ≥ 4p−8 for 4 ≤ n ≤ p−2. ∎

So the weight theorems can only act if c_λ uses ≤ 3 or ≥ p−1 lines. In the first case the conclusion is trivial. In
the second, a small weight would mean that almost all points have Σ_j λ_j v_j(P) ≡ 0 (mod p). For λ = (0,2,1,0) at
C = 4 that is "almost every point is clean or has 2v₂+v₃ = p": the forced-clean-points statement of W32, plus the
easy exclusion of 2v₂+v₃ = p on a positive proportion of S (Σ_{P∈S}(2v₂+v₃) ≤ 4t₂+3t₃ ≤ 4D = O(p)).

Data (`scripts/a4_defect_codeword.py`, `data/a4_defect_codeword.json`): on all prime witnesses p = 7..31,
wt(c_λ) equals the size of the union of the lines used, up to the few points where the value is a non-zero multiple
of p (for example 45 vs 57 at p = 7 for 2v₂+v₃). That is 0.55–1.0·N for every codeword that uses at least one line (q19_cap5: 363–381 of 381), against 4p−22 =
6..102. Status: dead end. The chain collapses onto "almost all points clean", which the moments do not force (W32
level-one LP allows 0 clean points at the centre).

---

## 5. Common stopping point

| attempt | what would close it | status of that statement |
|---|---|---|
| A1 | an excess bound ≈ 3–5× Ball's for t ≈ p/3 on U | false for general t-fold sets (W28-p6, W33-sdp Thm 2); the char-3 sets satisfy the row (Tarski) |
| A2 | > 2p/3 directions of one line whose defect polynomials come from one Φ of degree o(p) (C = 4) | not forced; data ≤ 9 aligned directions; generic (d0+3)/2 |
| A3 | a transversal graph inside S with I(f) > 2√(p−1) − 7/4 | not forced; data I ≤ 4 at p ≤ 31; random model √(2p ln c̄/ln p) |
| A4 | ≥ N − 4p + 22 clean points | not forced (W32 LP allows 0 clean points) |

All four are statements that a bounded-load set must contain an algebraic object of size ≍ p: aligned defects, a
low-I transversal, or a clean majority. They are exactly what the char-3 examples have (subfield or Frobenius
structure) and what the prime witnesses lack. A2 is the most concrete: it names the object (a dual curve of degree
o(p) carrying the defect lines of > 2p/3 directions of one line), it is prime-sensitive (void when p | C−1), and its
threshold is explicit.

---

## 6. Files

- `scripts/common.py`: loaders for the repo witnesses (prime p from `results/` and the wave-16 cap-5 data; q = 9, 27
  from the wave-30 index lists) and the wave-30 PG(2,q) toolkit (imported by relative path).
- `scripts/a1_ballU_core.py` → `data/a1_ballU_core.json` (Prop A1 closed form vs exact survivors, p ≤ 1009; Ball row
  on the open q = 17, 19 spectra).
- `scripts/a1_charfilter.py` → `data/a1_charfilter.json` (Ball row on q = 7, 9, 11, 27 cap-4 sets).
- `scripts/a2_defect_interp.py` → `data/a2_defect_interp.json`, `data/a2_defect_interp.txt` (Theorem A2 measurements).
- `scripts/a3_transversal_I.py` → `data/a3_transversal_I.json`; `scripts/a3_q27_targeted.py` → `data/a3_targeted.json`
  (exact max I(f) over transversal graphs).
- `scripts/a4_defect_codeword.py` → `data/a4_defect_codeword.json` (load-class codeword weights).

Sources read for this memo: Ball–Gács, author preprint (UPC repository, handle 2117/1403), definitions p. 1,
Thm 2.4, Conj 2.5, Thm 2.6, Thm 3.1, Thm 3.2, Cor 3.3. No third-party text is stored here.

---

## 7. TRIED_LOG draft

### W37-recombine — Recombination of wave-37 literature tools with the paper lemmas (Ball on U, defect-tolerant Lemma T, Ball–Gács I(f), small-weight codewords)
- **Wave / dir:** wave 37, `2026-12-12_wave37_recombine/` (memo.md; scripts/common.py, a1_ballU_core.py,
  a1_charfilter.py, a2_defect_interp.py, a3_transversal_I.py, a3_q27_targeted.py, a4_defect_codeword.py; data/)
- **Direction:** NO (lower bound): four chains, one small partial result, one conditional theorem (not found in the repo / literature read; no novelty claimed)
- **Method & exact parameters:**
  - A1: Ball t-fold bound (Result A of W37-mine-blocking) on U = {x_L ≥ 2} for every s, combined with the window
    identity 8D = 24p+9−u² and W1-A05 Thm 2; exact survivors for 13 ≤ p ≤ 1009; Ball row t₄ ≥ B − Q₂ + Q₃ on the open
    spectra of final_status_p17/p19; characteristic check on q = 9, 27 cap-4 sets.
  - A2: Theorem A2 = Lemma T with defects: H = Newton polynomial of (π_j + (C−2)p_j^Φ)/(C−1), where Φ(X,m) = E_m(X)
    = ∏(X−c)^{(n−1) mod (C−1)} on a direction set M'. Measured the largest M' with aligned first two coefficients,
    over all lines, on the prime witnesses p = 7..31.
  - A3: transversal graphs inside S (one point per line through V), exact max of the Ball–Gács index I(f) by
    meet-in-the-middle, 8–16 (V, ℓ∞) per set at p = 7..31 and q = 9, 27; full V ∈ S scan for q = 9, 11, 13, 27.
  - A4: load-class codewords Σ λ(x_L)[L] against Chouinard / Szőnyi–Weiner Cor 4.10 / Bagchi weight gaps; weights on
    the witnesses.
- **Outcome:**
  - SOLID mod Ball 1996: Prop A1, D ≥ ((2r+1)p+2r+3)/4 for T = 3t−r on the whole window; new sizes beyond W1-A05
    (Thm 1(B), 1(C), Thm 2; corrected after review): 70 over 13 ≤ p ≤ 1009 (19 for p ≤ 397), all r = 2, p ≡ 2 (mod 3),
    O(√p) per prime at the top of the window;
    6 spectra removed from the open q = 17, 19 lists (9-31/61, 10-31/59–61 at p = 17, already covered by W28-p6
    Prop 3 but not in the pipeline; 11-36/81 and 14-45/141 at p = 19); no case closed. The q = 9 and q = 27 sets satisfy
    the row (margins 6 and 21), so it cannot reach the centre (Tarski).
  - SOLID: Theorem A2: |M'| ≤ (e+(C−2)d0)(p+e)/((C−1)e−(C−2)d0); d0 = 0 is a weak form of Cor T*. For C = 4 at the
    centre it would kill S if one line had more than ≈ 2p/3 + O(d0) directions with algebraically aligned defects;
    generic count (d0+3)/2; void for p | C−1; vacuous for C ≥ 5 (mean defect degree 0.3–0.9p on the witnesses, 0.7–0.9p at centre sizes).
    DATA: aligned M' ≤ 9 over all lines, ratio to the bound ≤ 0.16 for the cap-5 witnesses at s ≈ 2.2–2.7p, 0.33 on
    q7_cap4 at the C = 4 centre where the bound exceeds p+1 (corrected after review), 0.94 only at s = 1.6p.
  - DATA: max I(f) over transversal graphs is 2–4 at p ≤ 31, vs the Ball–Gács threshold 3.2–9.2, and equals the
    random-model value; HEURISTIC: the model gives √(2p ln c̄/ln p) < 2√p for every fixed C. The char-3 sets contain
    transversals with I(f) large (q = 9: 4 > 3.91; q = 27: the x³ graph, found by the scan, has I = 10 > 8.45).
  - SOLID: Prop A4: a load-class codeword on 4 ≤ n ≤ p−2 lines has weight ≥ 4p−8, so the weight-gap theorems can act only for
    n ≥ p−1 lines, where small weight would mean a clean majority (not forced, W32 LP); DATA: weights 0.55–1.0·N.
  - ROUTE TO PROOF: no.
- **Why it stopped:** each chain reduces to a structure statement that the moments do not force and the prime
  witnesses do not show: aligned defects on > 2p/3 directions (A2), a transversal with I(f) ≳ 2√p (A3), a clean
  majority (A4), or an excess bound 3–5× Ball's (A1, false). These are four forms of "bounded loads ⇒
  intermediate-scale structure".
- **Untried variants:** Theorem A2 with Φ allowed to have k-th-power cofactors (spurious roots), searched by a
  curve-fitting ILP on the q = 17, 19 near-miss sets; the centre-careful count of Cor T* inside Theorem A2; the Ball
  row added to the level-2 pipeline at q = 17, 19 (it only touches s = 31, 36, 45 at level 1); Conj 2.5 of Ball–Gács
  for t = 4, 5, with a test on the q = 27 x³ transversal; the q = 27 analogue of Theorem A2 with k = 2 (C = 3 loads on
  a subfield-type dual set), as a characteristic control.

### BARRIERS_INDEX row drafts
- Amend the W28-p6 row: "Ball's t-fold bound on U holds on the whole window (no line-free hypothesis for t ≥ 2,
  W37-mine-blocking); closed form u² ≤ (22−4r)p+3−4r; adds O(√p) sizes per prime at the top of the window (70 over 13 ≤ p ≤ 1009, all r = 2, p ≡ 2 mod 3, after W1-A05
  Thm 1(B)/(C)), 6 spectra at
  q = 17, 19, nothing at the centre; satisfied by the q = 9, 27 sets (W37-recombine)."
- New row: "Defect-tolerant Lemma T (Theorem A2) / Ball–Gács I(f) on transversals / small-weight line-code words |
  conditional (A2, SOLID) and dead ends (A3, A4): A2 kills a cap-4 set only if > ≈ 2p/3 directions of one line have
  defects interpolated by one polynomial of degree o(p) (generic: (d0+3)/2; observed ≤ 9); vacuous for C ≥ 5;
  transversals have I(f) ≤ 4 at p ≤ 31 vs the 2√p threshold; load-class codewords have weight ≥ 4p−8 | W37-recombine".

ROUTE TO PROOF: no — all four recombinations (Ball on U over the full window, defect-tolerant Lemma T, Ball–Gács on
transversals, small-weight codewords) stop at a structure statement that the moments do not force; the sharpest one,
Theorem A2, needs > 2p/3 directions of one line with algebraically aligned defects, against an observed ≤ 9 and a
generic (d0+3)/2.
