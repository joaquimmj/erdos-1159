# Wave 55: the alignment lemma for Theorem A2* at prime p (W55-A2star-alignment)

Status: research memo, reviewed (review.md); GO as a barrier memo after edits R1–R10, NO-GO as a route: at C = 4 the
lemma is a reformulation of non-existence (untestable at p ≥ 13) and no direction-polynomial mechanism proves it; at
C ≥ 5 A2 is vacuous at the centre (W37). Corrected census: ≤ 124/129 below 5p/9, 39 W3 files omitted, A2* attained
with equality on hesse_p7_C4 and hesse_p13_C5, no A2* violation anywhere.
Review edits R1–R10 applied (2026-12-13). The kill criterion is met only at C ≥ 5 and below the centre; at the C = 4
centre the only witness (q7_cap4) satisfies the literal lemma.

Lens: target lemma "a (1..C)-set at the centre of the size window forces > 5p/9 aligned directions on some line"
at prime p. Compute the aligned-direction count on the stored prime witnesses (p ≤ 139), on S_A(q), on q = 9, 27
models and on random controls. Attempt a Rédei/Szőnyi direction-polynomial proof that uses primality.
Kill: a prime witness with ≤ 5p/9 aligned directions.

Read: BARRIERS_INDEX.md (rows on W37 Ball/A2, W40 defect-ILP, W42 tangency and cofactor fibres, W43 Theorem SA,
W45 mod-3 layer, W52 bounded-tangent lemma); TRIED_LOG.md, searched for A2, A2*, align, Lemma T, Lemma Q, W1-A05,
pencil-uniform, pencil-variance, heavy-pencil; memos W40-defect-ilp (Theorem A2*, Props U/E/C3/F, s3_align.py),
W42-tangency-bezout, W42-cofactor-fibres, W43-structured-alignment, W51-gap-audit §5.1 and the review row 18,
W52-asymmetric-witnesses (witness provenance). The W50/W54 parallel lenses (heavy-pencil census, char > C
corridor) are not duplicated. Prop 2 below is the point where this lens meets the heavy-pencil topic. It is not
pursued here.

Labels: **SOLID** (proved here, or exact computation), **DATA** (finite computation), **HEURISTIC**,
**REFUTED**. Scripts are in `scripts/`, outputs in `out/`. Total compute is about 32 CPU-minutes, nice 19, at most
two processes at a time.

Notation (W40). p prime, S a (1..C)-set, k = C − 1, ℓ a line with w = |S ∩ ℓ| ≥ 1, V ∈ S ∩ ℓ, A = S ∖ ℓ,
e = |A| − p. Directions are R_m = (1, m, 0) ∉ S, and loads are n_m(c) = |A ∩ {y = mx + c}|. A direction m is
*clean* if every n_m(c) ∈ [1, C]. ε = (n − 1) mod k, E_m = ∏(X − c)^ε, and d_m = deg E_m. v_j(m) is the number of
lines through R_m (ℓ excluded) with j points of A. A set M' of clean directions with d_m = d0 is *aligned*
(cofactor-free) if there is one Φ(X, Y), monic of X-degree d0 with deg_Y(coeff of X^{d0−i}) ≤ i, such that
Φ(X, m) = E_m for m ∈ M'. Theorem A2* (W40, SOLID): |M'| ≤ B := h(q + e − h)/(e − ρ̄), where
h = (e + (k−1)d0)/k and ρ_m = Σ_c (μ_m(c) − 1)₊. A2 is *admissible* (its Newton step works) iff d0 < p and
h ≤ p − 2.

---

## 0. Summary

| # | Item | Statement | Label |
|---|---|---|---|
| 1 | Prop 1 (logical status) | For C = 4 and each prime p, the lemma "some line carries an aligned M' with \|M'\| > B" is *equivalent* to "no (1..4)-set of that size in PG(2,p)", via A2* one way and vacuously the other way. The literal "> 5p/9" form implies NO only for d0 = o(p), since B ≥ p(1+2β)(5−2β)/9 at d0 = βp (e.g. 0.75p at β = 1/4). So at C = 4 the lemma (with A2*'s threshold) is a reformulation of non-existence, not a weaker statement. Like any final contradiction step, it has content only through a method that proves it, and §4 finds none. It is untestable on existing sets at p ≥ 13 | SOLID (tautological) |
| 2 | Prop 2 (classes and admissibility; partial repeat of W40 Prop E, f = (e−d0)/k, and W37-recombine) | d_m = e − k·v_C(m) on clean directions. So an equal-degree class is a level set of v_C, and A2 is admissible at m iff **v_C(m) ≥ (e − p + 2)/(C − 2)**. At the centre of the C-window this asks for ≈ (C−1)(C−4)/(C−2)² of the maximal possible number of C-secants through R_m: 0.44 (C = 5), 0.63 (6), 0.72 (7), 0.78 (8), 0.82 (9). For C = 4 it asks for v_4 ≥ 2 | SOLID |
| 3 | Cor 3 (A2 is a C = 4 tool; in substance W37-recombine "A2 vacuous for C ≥ 5") | For C ≥ 5 the A2 count needs heavy pencils (#2) before alignment is even defined. Even a full proof of the lemma would give only "no (1..4)-set in the biting band for large p", which is not Erdős #1159 (that needs every fixed C) | SOLID (reduction) |
| 4 | Prop 4 (necessary concentration) | The lemma at C = 4 implies that one line has > B ≥ (p+1+2d0)(5p+2−2d0)/(9(p+1)) clean points R with the *same* number v_4(R) = (e − d0)/3 of 4-secants. This is pencil-uniformity along a line with heavy pencils (v_4 ≈ p/3 at small d0) | SOLID (trivial) |
| 5 | Census, prime witnesses (corrected by the review) | 129 sets, p = 7..139 (C = 4: 2, C = 5: 12, C = 6: 70, C = 7: 31, C = 8: 10, C = 9: 4); a selection, not all stored witnesses: 39 of the 91 W3-sporadic files were omitted. Admissible aligned maximum ≤ 5p/9 on **≤ 124/129**: the review's exhaustive all-line run finds p23_C6_s49 13 > 12.78 on line (10,5,1); for 12 sets whose admissible class exceeds 5p/9 the memo's value rests on 80 sampled lines only. In the centre band \|s − centre\| ≤ 0.15p the only exception found is q7_cap4 at p = 7 (4 > 3.89, B = 11.67 > p); the band count was not recomputed after the correction. Omitted witnesses (review, all group-invariant, all below the centre): hesse_p7_C4 4 > 3.89, A5/icosa_p11_C5 9 > 6.11, hesse_p13_C5 9 > 7.22, icosa_p31_C7 25 > 17.2, hesse_p31_C8 24 > 17.2. For C ≥ 7 no line has a single A2-admissible direction **on the 45 census sets (p ≥ 59, sizes near the window)**; small C = 7, 8 sets at p = 31 have fully aligned admissible classes of 24–25. A2* is attained with equality at d0 = 0 on hesse_p7_C4 (3 = B) and hesse_p13_C5 (4 = B); Klein reaches aligned/B = 0.80 at d0 = 0; otherwise ≤ 0.54 (hesse_p31_C8). No A2* violation anywhere. The 26 trivial-stabiliser sets give aligned ≤ 6 (any d0), null ≤ 4. **Kill criterion met only at C ≥ 5 and below the centre** | DATA |
| 6 | Controls | Char 3: S_A(9) 8/8 (d0 = 1, B = 5.57), S_A(27) 26/26 (d0 = 2, B = 17.2), 19 formally admissible stored q = 9 sets aligned on every direction of their best class, 18 of them formally above B. Char 5 (k = 5 = char; an instance of W40 Prop C3): S_A(25), C = 6, s = 50 (rel −1.14), aligned 24/24 at d0 = 14, formally > B = 22.96. "Admissible" and "> B" are formal here (q in place of p); with the true condition h ≤ p − 2 no class at q = 9, 25, 27 is admissible. Null model 4–5 throughout. Own C = 4 near-misses p = 13..43: ≤ 5 vs null ≤ 4. One-line relaxations p = 31 with 6–8 heavy, constant-class directions (v_4 = 8 or 7): aligned 2–3 = null | DATA |
| 7 | Direction-polynomial proof attempt (§4) | Four mechanisms, each breaks at an explicit place. (a) gcd/subresultant lifting of G_m = E_mΨ_m³ needs > (d0+f)(d0+f+1) ≈ p²/9 directions. (b) Power sums: π_j = ψ_j + kφ_j, and no second free weight (W40 Prop F, which is DATA). (c) Cubic characters of F_{p²}: the identity χ(G(t,m)) = χ(E_m(t)) only re-encodes the loads mod 3 (HEURISTIC link to the W45 layer; the degree-e character sum over p points is trivial by Weil since e ≈ p). (d) Szőnyi/Frobenius lifting works because p-th powers form a linear space; cubes at p ≠ 3 form a nonlinear variety. Primality enters only through Newton up to h < p, i.e. "char > q/3" | SOLID (identities, degree counts) + HEURISTIC (no other mechanism) |

**Outcome.** At C = 4 the lemma is a reformulation of non-existence, not a weaker statement; it has content only
through a method that proves it, and §4 finds none. At C ≥ 5 A2 is vacuous at the centre (W37); the A2 count is
inadmissible on the 45 census sets with C ≥ 7 (p ≥ 59), and it would first need a heavy-pencil theorem. The
direction-polynomial tools see either the mod-3 load layer or need about p²/9 specialisations. Prime witnesses
align at the null level, except group-invariant sets (I31, Klein-type, Hesse/icosahedral/A5 sets, p23/29/31 C = 6
orbit sets); these reach A2* equality at d0 = 0 on two small sets, but no A2* violation occurs.

---

## 1. Logical status of the lemma (Props 1, 2, Cor 3, Prop 4)

**Prop 1 (SOLID, tautological; review R1).** Fix C = 4, p prime, and a size s. Let L_B(p, s) be the statement "every (1..4)-set of size s
in PG(2,p) has a line ℓ, a point V ∈ S ∩ ℓ and an aligned admissible M' with |M'| > B(ℓ, d0, M')". Then
L_B(p, s) ⟺ there is no (1..4)-set of size s in PG(2, p).

*Proof.* (⇒) A2* says |M'| ≤ B for every admissible aligned M' of every set, so a set satisfying L_B would
contradict A2*. (⇐) This direction is vacuous. ∎

Any statement that combines with A2* to give a contradiction has this property. Prop 1 shows the lemma is not a
*weakening* of NO; it does not by itself show it cannot be a step, since an equivalent structural reformulation can
be a step if it is easier to prove. The real argument is §4 (no mechanism) together with untestability at p ≥ 13.

The lens's "> 5p/9" is the d0 → 0 limit of B at the C = 4 centre. With ρ̄ ≥ 0, w = 1 and e = p + 1,
B ≥ h(2p + 1 − h)/(p + 1) = (p + 1 + 2d0)(5p + 2 − 2d0)/(9(p + 1)) (the exact w = 1 centre has e = p + 3/2, so
e ≈ p; the O(1) change does not matter). At d0 = βp this is p(1+2β)(5−2β)/9 + O(1):
0.556p, 0.640p, 0.750p and 0.889p at β = 0, 0.1, 0.25, 0.5 (exact at p = 101, 1009, 10007). So "> 5p/9 aligned"
implies NO only when the aligned class has d0 = o(p). By Prop 2, d0 = e − 3v_4, so d0 = o(p) means v_4 = p/3 − o(p),
i.e. pencils of almost exact-cube type (loads 1 and 4 only).

Remark (SOLID, plus a numerical check). Alignment does not depend on the choice of V ∈ S ∩ ℓ. Aligned means that
the defect divisors lie on one dual curve of degree d0 avoiding ℓ*, which is a projective statement. Changing V
changes the chart, not the curve. `scripts/vcheck.py`: 373 lines of q7_cap4, Klein and q13_cap5, four choices of V
each, 0 differences. W40 used only the first V; nothing is lost.

**Prop 2 (SOLID; partial repeat).** W40 Prop E already writes f = (e − d0)/k for the C-secant count, W40 has
d_m = v₂ + 2v₃, and W37-recombine had "A2 vacuous for C ≥ 5 (defect degree Θ(p))"; the exact admissibility threshold
below is a clean reformulation. For n ∈ [1, C], n − 1 = ε + k·[n = C]. Summing over c gives e = d_m + k·v_C(m), so
**d_m = e − k·v_C(m)**. Hence:
(i) the equal-degree classes of ℓ (where cofactor-free alignment lives) are exactly the level sets of
m ↦ v_C(m). With u ≤ 1 cofactors, they are two consecutive levels.
(ii) h = (e + (k−1)d_m)/k ≤ p − 2 ⟺ e − (k−1)v_C ≤ p − 2 ⟺ **v_C(m) ≥ (e − p + 2)/(C − 2)**
(and then d0 < p whenever e > p − 2k).
(iii) v_C(m) ≤ e/k always. Near the window centre, e ≈ (C−2)p/2, so admissibility needs a fraction
→ (C−1)(C−4)/(C−2)² of that maximum: 4/9, 5/8, 18/25, 7/9, 40/49 for C = 5..9. For C = 4 the condition is
v_4 ≥ (e − p + 2)/2, which is 2 at e = p + 1.

**Cor 3 (SOLID as a reduction).** For C ≥ 5 at the centre, A2 applies only to directions whose pencils carry a
constant fraction of the maximum possible number of full lines. This is a heavy-pencil condition, cf. the
parallel W50 heavy-pencil lenses, not pursued here. On the 45 census sets with C ≥ 7 (p ≥ 59) it fails everywhere
(§2); small C = 7, 8 sets at p = 31 (icosa_p31_C7, hesse_p31_C8) do have admissible classes (a size effect). The A2*
contradiction would then need > B of these directions inside one v_C-level set and aligned. So the only C for
which the lemma could be the missing step is C = 4, and there Prop 1 applies. Even with a proof in hand, the
conclusion "c(p) ≥ 5 for large p" (and only in the band where B < p) is far from #1159.

**Prop 4 (SOLID, trivial).** If the C = 4 lemma holds with an aligned set of defect degree d0 on ℓ, then ℓ has more than
(p+1+2d0)(5p+2−2d0)/(9(p+1)) (for w = 1; in general h(p+e−h)/e) clean points R with v_4(R) = (e − d0)/3 exactly.
*Proof.* Aligned M' sits inside one class (Prop 2(i)) and |M'| > B ≥ h(p+e−h)/e. ∎

So the lemma requires pencil-uniformity along a line: ≥ 5p/9 points of one line with identical, heavy 4-secant
counts. In char 3 this holds on whole lines (S_A(27): 26 of 27 points with v_4 = 8 = 0.30q). The pencil-uniform
point versions (W38, W43 ladder) already fail as routes. This line version is a restricted shape not found in the repo / literature read, untested by
SAT here.

## 2. Census (DATA)

Method (`scripts/a2core.py`, `scripts/run_witnesses.py`; full table `out/census_table.md`, raw `out/census.jsonl`):
- Loads are verified on all lines, and C := max load.
- (a) An all-line scan gives the largest equal-degree class, overall and restricted to A2-admissible d. This is an
  upper bound for the aligned count on every line.
- (b) An exact cofactor-free maximum aligned set is computed on 80 random lines (all lines when the plane has ≤ 80
  lines, i.e. q = 7; the q = 9 sets via `run_q9all.py`). The algorithm is the W40 recursion; for q > 50 the
  coefficients come from Newton up to level 14, which is exact because all maxima found are ≤ 14. The script skips
  d0 = 0 (pure) classes, and the ratio aligned/B was taken only at each set's largest aligned set; both are
  corrected by the review's numbers below. The `max_class = 60` truncation is unused at p ≤ 139 (no class > 60).
- Null model: each direction's ε-profile is kept and the defect intercepts are re-drawn.
- `scripts/validate_w40.py` reproduces W40's cofactor-free maxima: q7_cap4 4 (d0 = 5, B = 11.67), Klein 4
  (d0 = 6, B = 22.0), q9_set0 8/8 (d0 = 1, B = 5.57).

Witnesses (a selection of the stored files at p ≤ 139, not all of them: the pattern `p*_C6_s*.txt` skips 39 of the
91 W3-sporadic files, e.g. hesse_*, A5_*, icosa*, klein_*, octa_*, p17_C5_s33–35): results/q7, q11, q13, q17, q19;
W3 sporadic C = 6 sets (p = 19..37); W4/W15 cap-5/6 orbit sets (p = 31..79); the p41–p139 sweep; W22 torus sets (127, 131);
W47 cap-6 (47..61); W50 q71 cap-6; W49 G36 sets (97..139); the 26 W52 trivial-stabiliser sets.

| C | sets | p | lines with ≥ 1 admissible direction (sets) | max admissible class / p | max aligned, admissible | max aligned, any d0 | null max |
|---|---|---|---|---|---|---|---|
| 4 | 2 | 7, 11 | 2 | 0.86 | 4 | 4 | 3 |
| 5 | 12 | 13–43 | 12 | 0.78 | 6 | 6 | 4 |
| 6 | 70 | 19–79 | 45 | 0.83 | 14 | 14 | 4 |
| 7 | 31 | 59–139 | **0** | 0 | 0 | 11 | 4 |
| 8 | 10 | 103–139 | **0** | 0 | 0 | 8 | 4 |
| 9 | 4 | 139 | **0** | 0 | 0 | 6 | 4 |

Selected rows (rel = (s − centre)/p, with centre = (Cp + C + 1)/2):

| set | p | C | s | rel | max class | aligned adm (d0, B) | null | 5p/9 |
|---|---|---|---|---|---|---|---|---|
| q7_cap4 | 7 | 4 | 16 | −0.07 | 6 | 4 (5, 11.67) | 3 | 3.89 |
| Klein q11_cap4 | 11 | 4 | 21 | −0.32 | 9 | 4 (6, 22.0); pure d0 = 0: 4 | 3 | 6.11 |
| q13_cap5 | 13 | 5 | 29 | −0.50 | 10 | 6 (11, 20.9) | 4 | 7.22 |
| q17_cap5 | 17 | 5 | 44 | −0.09 | 13 (adm 8) | 3 (11, 18.8) | 3 | 9.44 |
| q19_cap5 | 19 | 5 | 50 | −0.03 | 11 (adm 9) | 3 (13, 22.9) | 3 | 10.56 |
| I31 (W3, A5-invariant) | 19 | 6 | 31 | low edge | 14 | **14** (6, 27.5) | 4 | 10.56 |
| W3 p23_C6_s48 / s50 | 23 | 6 | 48 / 50 | | 17 / 18 | **14** (19, 38.2) / **14** (21, 38.6) | 4 | 12.78 |
| p41_K5 | 41 | 5 | 99 | −0.16 | 20 | 5 (21, 39.8) | 4 | 22.8 |
| W47 p59_K6_gl2_12 | 59 | 6 | 175 | −0.09 | 30 (adm 0) | 0 | 4 | 32.8 |
| W50 q71_K6 | 71 | 6 | 213 | −0.05 | 24 (adm 0) | 0 | 4 | 39.4 |
| sweep p71_K7 | 71 | 7 | 189 | −0.89 | 32 (adm 0) | 0; any d0: 11 (d0 = 117) | 4 | 39.4 |
| W52 p139_C9 (f = 1, 2 sets) | 139 | 9 | 589 | −0.30 | 49, 51 (adm 0) | 0; any d0: 3, 5 | 4 | 77.2 |

Findings (corrected by the review):
- **Kill criterion met only out of scope** (DATA). At most 124/129 census witnesses have admissible aligned maximum
  ≤ 5p/9: the exceptions are q7_cap4 (p = 7, where B > p, so A2* is void), the group-invariant C = 6 sets I31
  (p = 19), p23_C6_s48, s50, and p23_C6_s49 (13 > 12.78 on line (10,5,1), found by the review's exhaustive all-line
  run). For 12 sets whose all-line admissible class exceeds 5p/9 the memo's values rest on 80 sampled lines (the
  review rechecked 10 of them exhaustively and they agree). The kill is met at C = 5, 6 (q17_cap5 3, q19_cap5 3 at the
  centre), where A2 was already known to be vacuous (W37), and below the centre. At the C = 4 centre the only
  witness, q7_cap4, satisfies the literal lemma (4 > 3.89, B > p); Klein and hesse_p7_C4 are below the centre. So at
  C = 4 the kill is neither met nor testable (Prop 1).
- Omitted witnesses (review, 20 of the 39 checked, all (1..C)-sets, all group-invariant, all below the centre):
  hesse_p7_C4 (C = 4, p = 7, s = 12) 4 > 3.89; A5_p11_C5 and icosa_p11_C5 9 > 6.11; hesse_p13_C5 9 > 7.22;
  icosa_p31_C7 (C = 7) 25 > 17.2; hesse_p31_C8 (C = 8) 24 > 17.2; icosa_p29_C7 (actually C = 6) 22 > 16.1.
- aligned/B: including d0 = 0 classes and maximising over all (line, class) pairs, A2* is attained with equality at
  d0 = 0 on hesse_p7_C4 (w = 2, e = 3: 3 = B = 3.0) and hesse_p13_C5 (4 = B = 4.0) (Cor T* tight, small sets); Klein
  reaches 0.80 at d0 = 0 (pure class of 4 at B = 5.0); otherwise ≤ 0.54 (hesse_p31_C8 at d0 = 18). No A2* violation
  anywhere.
- Prop 2 in data. For C ≥ 7 not one admissible direction exists on any line of the 45 census sets (p ≥ 59, sizes near
  the window), so the A2 count is vacuous on them. This does not extend to all stored witnesses: icosa_p31_C7 and
  hesse_p31_C8 (s ≈ 2p) have fully aligned admissible classes of up to 25 and 24 directions, a size effect (the
  threshold (e − p + 2)/(C − 2) is small there), not a contradiction of Prop 2. On the 45 census sets the large classes (up to 0.51p) are level sets of a small v_C ∈ {0, 1, 2}, far
  below the needed (e − p + 2)/(C − 2) ≈ 0.3p.
- Structured alignment is symmetry. Every set with aligned ≥ null + 2 is group-invariant (the review's extra large
  values 13, 14, 22, 24, 25 are all on group-invariant sets): I31 (A5), the W3 C = 6
  orbit sets, the p43 Klein/octahedral/torus cap-5 sets, sweep K7 sets, the G36 sets. All 26 trivial-stabiliser
  sets give aligned ≤ 6 for any d0, with null ≤ 4 (consistent with W43 Theorem SA and the W52 "random-like"
  verdict).
- The constant-class requirement is not the obstacle by itself: symmetric sets have classes up to 0.98p (W47 p53_K6_mm_4:
  52 of 53 directions, none admissible). The obstacle is alignment inside the class, together with admissibility.

## 3. Controls (DATA)

| set | q | C | s | best class | aligned (d0, B) | null |
|---|---|---|---|---|---|---|
| S_A(9) | 9 | 4 | 18 | 8 | 8/8 (1, 5.57) | 5 |
| S_A(27) | 27 | 4 | 54 | 26 | **26/26** (2, 17.2) | 5 |
| S_A(25), x ↦ x⁵, k = 5 = char | 25 | 6 | 50 (rel −1.14) | 24 | **24/24** (14, 22.96) | 4 |
| 24 stored q = 9 sets (W30) | 9 | 4 | 18–28 | 8–9 | 19 with a formally admissible class: 18 aligned on the whole class formally above B; sets_q9[20] 6 (4, 7.8); the 5 sets with s = 28 have no formally admissible class | 4–5 |

- All "admissible" and "> B" entries in this table are **formal** (a2core calls A2* with q in place of p). With the
  true condition h ≤ p − 2 (p the characteristic) no class at q = 9, 25 or 27 is admissible, as §4(e) says; W40
  used the same formal reading. The alignment counts themselves are verified by the review.
- The char-5 control is an instance of W40 Prop C3 (stated for every char r ∣ k), measured here; alignment beyond
  d0 < char was already seen in W40 at q = 27 (d0 = 5 > 3). S_A(25) is far below the C = 6 centre (rel −1.14).
- Own C = 4 near-misses (`scripts/pls_nm.c`, a copy of W52 pls.c that writes the final state; `out/nearmiss/`).
  p = 13..43, 15 s each, 2 seeds. Violated lines: 1–197. Two runs (p = 31 s = 64, p = 43 s = 81) drifted to a set
  containing (almost) a whole line, a degenerate near-miss. On clean pencils the aligned maximum is 1–5 against a
  null of 1–4, aligned/B ≤ 0.28.
- One-line relaxations (`scripts/relax_sa.c`, `scripts/relax_check.py`, `out/relax/`). A' ⊂ AG(2,31), |A'| = 63
  (e = 32), loads 1..4 on the pencils of the first nM slopes, and optionally v_4 ≡ v0 there:
  - Without the class condition nM = 24 is found in 3 s, with v_4 spread over 0..6 (class ≤ 9, aligned 3, null 3).
  - With heavy constant classes (v0 = 8, d0 = 8, nM = 6; v0 = 7, d0 = 11, nM = 8): aligned 2 and 3, null 2 and 3.
  - Annealing failed for nM ≥ 8 at v0 = 8 and for nM ≥ 9 at v0 = 7 (25–40 s). This is a search failure, not an
    impossibility.
  - So heavy, constant pencils on one line do not by themselves force alignment, even locally. A proof must use
    lines through points off ℓ. (By A2*, any relaxation with more than B such directions would directly refute
    "local data ⇒ alignment". None was reached at p = 31.)

## 4. The direction-polynomial proof attempt

Setting (W42-K, classical Rédei quotient). With ℓ at infinity, R(X, Y) = ∏_{(a,b)∈A}(X + aY − b) has
R(X, m) = ∏_c (X − c)^{n_m(c)}. For clean m, R(X, m) = (X^p − X)·G(X, m), with G of total degree e and
coefficients of X^{e−i} of Y-degree ≤ i. For C = 4 and clean m:

  G(X, m) = E_m(X) · Ψ_m(X)³,  Ψ_m = ∏_{n_m(c)=4}(X − c), deg Ψ_m = f = (e − d_m)/3.

Alignment on a class M' (W40 Prop E, p ≥ 5): the Ψ_m (equivalently the E_m) are the specialisations of one
bivariate polynomial with the triangular degree condition. A proof of the lemma must manufacture this bivariate
lift from "G(X, m) is a cube times a degree-d0 polynomial for many m".

(a) **gcd / subresultant lifting (SOLID degree count; the subresultant degree bound is standard).** "Ψ_m² divides
G_m and G_m'" means that the subresultants S_j(Y) of G and ∂_X G vanish at m for j < 2f. Their Y-degree is at
most (e − j)(e − 1 − j). For j = 2f − 1 this is (d0 + f + 1)(d0 + f) ≈ p²/9 at small d0. A nonzero polynomial of
that degree can vanish on all p directions, so specialisation forces nothing unless the number of directions
exceeds ≈ p²/9. The full-plane version (the trivariate Rédei form, with points Q ∉ S as directions) has p² + p + 1
specialisations against degree ≈ (s/3)² ≈ 4p²/9. A curve of degree ≥ p + 1 can contain all of PG(2,p) (e.g.
XY^p − X^pY), so this version fails too.

(b) **Power sums (identity SOLID; "only one free weight" DATA/HEURISTIC).** π_j = ψ_j + 3φ_j, where
π_j(m) = Σ_A(b − am)^j is a polynomial of degree ≤ j. Alignment ⟺ ψ_j (equivalently φ_j) is polynomial of degree
≤ j for j ≤ d0. The Rédei data supply exactly one free weight (n − 1), which is W40 Prop F, a DATA statement (exact on
profiles d ≤ 30 at p = 101, 1009); splitting it into ψ and φ requires 3 ≡ 0. Prop E also needs p ∤ k(k−1).

(c) **Cubic characters (SOLID identity; "no route" HEURISTIC).** This is the most "prime" mechanism available. For p ≠ 3,
F_{p²}^* has a cubic character χ. For t ∈ F_{p²} ∖ F_p:

  χ(G(t, m)) = ∏_c χ(t − c)^{(n_m(c) − 1) mod 3} = χ(E_m(t)),

since G(t, m) ≠ 0 and Ψ³ has trivial character. So m ↦ χ(G(t, m)) is the character of a polynomial of degree ≤ e
in m. Weil-type bounds apply to it, and alignment would say that it agrees with χ(Φ(t, m)) with deg_m Φ ≤ d0 on M'.
But the left side depends only on the table (n_m(c) mod 3), the mod-3 load layer. The link to W45-f3-incidence-test
(which tested a different statistic) is HEURISTIC; the cleaner reason is that a degree-e character sum over p points
is trivial by Weil when e ≈ p. The identity is a re-encoding. To conclude one would need
"the ε-table is polynomial in m", which is the statement to be proved. In char 3 there is no cubic character, and
alignment is automatic for the opposite reason (Frobenius).

(d) **Why Szőnyi-type lifting works only in char | k (SOLID explanation of Prop C3; HEURISTIC that nothing
replaces it).** In Szőnyi's and Blokhuis–Ball–Brouwer–Storme–Szőnyi's direction arguments, "f_m is a p^e-th power"
is an F_p-linear condition on the coefficient vector (support on X^{p^e·i}). Linear conditions on coefficients
that are polynomial in m interpolate in m, so the specialisations lift. In char 3, Ψ³ = Ψ^{(3)}(X³) and the same
happens (W40 Prop C3; here also char 5 with k = 5, §3). For p ∤ k the monic cubes of degree-f polynomials form a
nonlinear (Veronese-type) variety of dimension f in a 3f-dimensional space. Interpolating membership
across m is then a nonlinear condition, and its only generic lift is (a), with its p²/9 count.

(e) **Where primality is used.** The only prime-specific ingredient in A2*/Prop E is Newton inversion up to degree
h < p (h ≈ (p + 1 + 2d0)/3 at the centre). For q = p^r with r ≥ 2, h ≈ q/3 > p and A2 is not available at all.
So the route "uses p prime" exactly as "char > q/3". The known bounded-cap YES families at q = p^r (S_A, char 3
and char 5 above) fall outside A2's scope rather than violating it, and they do not test the lemma at primes.
Facts such as Σ_c c^j = 0 (j ≤ p − 2) hold in every F_q.

Conclusion of the attempt. No step of a Rédei/Szőnyi argument produces the bivariate lift at p ∤ k. Each available
mechanism either re-encodes mod-3 information (c), needs about p²/9 specialisations (a), or needs k ≡ 0 (b, d).
Together with Prop 1, any completion would prove C = 4 non-existence outright; Prop 1 alone does not show that
no such completion exists. **HEURISTIC:** the four mechanisms are the ones in the repo and in the classical direction-problem
literature read; others are not excluded.

## 5. Status of claims

- SOLID: Prop 1 (tautological), Prop 2 (partial repeat of W40 Prop E / W37), Cor 3 (as a reduction; repeat in
  substance of W37), Prop 4 (trivial). The V-independence remark (theory, plus 373-line check). The identities in
  §4 (a)–(c) and the degree counts.
- DATA: the census (129 prime sets, a selection; aligned on 80 sampled lines per set, class bounds on all lines;
  corrected by the review), the char-3 and char-5 controls (admissibility formal), the near-misses, the relaxations.
  W40 Prop F ("one free weight") is DATA.
- HEURISTIC: no direction-polynomial mechanism other than (a)–(d) exists; the §4(c) "no route" and its W45 link;
  the relaxation failures for nM ≥ 8 are search failures.
- REFUTED: "a (1..C)-set at the centre forces > 5p/9 aligned directions" for C ≥ 5, by any centre witness, e.g.
  q17_cap5 (3 ≤ 9.4), q19_cap5 (3 ≤ 10.6), p59_K6 / q71_K6 (0 admissible). Literally also at C = 4, p = 11 (Klein,
  4 ≤ 6.1, below centre). At C = 4, p ≥ 13 the lemma is equivalent to NO (Prop 1) and cannot be tested.
- Novelty: Props 1, 2 and 4 are elementary consequences of W40 (Prop 2 / Cor 3 overlap W40 Prop E and
  W37-recombine). The char-5 control is an instance of W40 Prop C3. The line-pencil-uniform reformulation (Prop 4)
  and the exact admissibility threshold were not found in the repo / literature read.

ROUTE TO PROOF: no. At C = 4 the lemma (with A2*'s threshold) is a reformulation of non-existence, not a weaker
statement; like any final contradiction step it has content only through a method that proves it, §4 finds none,
and it is untestable on existing sets at p ≥ 13. For C ≥ 5 A2 is vacuous at the centre (W37) and needs heavy pencils
(v_C ≥ (e − p + 2)/(C − 2)), absent on the 45 census sets with C ≥ 7. The corrected census (≤ 124/129 below 5p/9,
A2* equality on two small Hesse sets, no violation) changes the data statements, not this conclusion. The
direction-polynomial mechanisms see only the mod-3 layer, need about p²/9 specialisations, or need char | C − 1.

### BARRIERS_INDEX row (as recorded, review corrections applied)

| Route | Result | Memo |
|---|---|---|
| Alignment lemma for W40 Theorem A2* (a centre (1..C)-set forces > 5p/9, or > B, aligned defect directions on some line), census on 129 stored prime witnesses p ≤ 139, char-3 / char-5 S_A controls, near-misses, one-line relaxations, Rédei/Szőnyi direction-polynomial lift G_m = E_m·Ψ_m³ (wave 55) | NO-GO. At C = 4 the lemma is a reformulation of non-existence (Prop 1, tautological), untestable at p ≥ 13; at C ≥ 5 A2 is vacuous at the centre (W37; Prop 2: admissible iff v_C(m) ≥ (e−p+2)/(C−2), partly W40 Prop E). Corrected census: ≤ 124/129 below 5p/9 (p23_C6_s49 has 13 > 12.78; 12 sets checked on 80 sampled lines only); 39 of the 91 W3-sporadic files omitted (hesse_p7_C4 4 > 3.89, A5/icosa_p11_C5, hesse_p13_C5, icosa_p31_C7 25 > 17.2, hesse_p31_C8 24 > 17.2, all group-invariant and below the centre); aligned/B reaches 0.80 (Klein, d0 = 0), and A2* equality holds at d0 = 0 for hesse_p7_C4 and hesse_p13_C5; no A2* violation anywhere. "No admissible direction for C ≥ 7" holds only on the 45 census sets (p ≥ 59). The kill is met only at C ≥ 5 and below the centre; at the C = 4 centre q7_cap4 satisfies the literal lemma (4 > 3.89). Char-3 and char-5 controls are formal only (q in place of p; S_A(25) an instance of W40 Prop C3). The lift needs about p²/9 directions, sees only loads mod 3 (heuristic), or needs char \| C − 1. Untested restricted shape: Prop 4 pencil-uniformity along a line. | 2026-12-13_wave55_a2star_alignment |

### TRIED_LOG entry (as recorded)

### W55-A2star-alignment — Alignment lemma for Theorem A2* at primes: logical status, admissibility = heavy pencils, census on 129 prime witnesses, char-3/char-5 controls, relaxations, direction-polynomial proof attempt
- **Wave / dir:** wave 55, `2026-12-13_wave55_a2star_alignment/` (memo.md, review.md; scripts/a2core.py, run_witnesses.py, run_q9all.py, validate_w40.py, vcheck.py, summarise.py, pls_nm.c, relax_sa.c, relax_check.py; out/census.jsonl, census_table.md, census_q9all.jsonl, census_prime.log, nearmiss/, relax/)
- **Direction:** NO (lower bound) via W40 Theorem A2*; target lemma "centre (1..C)-set ⇒ > 5p/9 aligned directions"; executes the W51-gap-audit untried variant; reduction + census + proof attempt
- **Method & exact parameters:**
  - Props 1, 2, 4 and Cor 3 from n − 1 = ε + k[n = C] and Theorem A2*. V-independence of alignment checked on 373 lines (q = 7, 11, 13).
  - Census on 129 stored prime witnesses p ≤ 139 (a selection: results/q7–q19, W3 sporadic C = 6 files only, W4/W15 orbit sets, sweep p41–p139, W22 torus, W47, W50, W49 G36, the 26 W52 trivial-stabiliser sets; 39 of the 91 W3-sporadic files omitted). Loads verified on all lines; largest equal-degree and admissible classes on all lines; exact cofactor-free maximum aligned set (W40 recursion, Newton up to level 14 for q > 50) on 80 sampled lines per set; d0 = 0 classes skipped by the script. Null model with re-drawn defect intercepts. W40 maxima reproduced.
  - Controls: S_A(9), S_A(27), S_A(25) (x ↦ x⁵, C = 6), all 24 stored q = 9 sets. Own C = 4 near-misses p = 13..43 (pls copy, 15 s, 2 seeds). One-line relaxations at p = 31 by annealing (nM ≤ 24 free; heavy constant v_4 = 7, 8).
  - About 32 CPU-min, nice 19, ≤ 2 processes; review about 12 CPU-min with independent GF(q), chart and exact alignment search.
- **Outcome:** review verdict NO-GO as a route, GO as a barrier memo after R1–R10.
  - SOLID, tautological (Prop 1): at C = 4, "aligned > B on some line" ⟺ no (1..4)-set of that size (A2* / vacuous): a reformulation of non-existence, not a weaker statement, untestable at p ≥ 13. The literal 5p/9 form implies NO only for d0 = o(p) (B ≥ p(1+2β)(5−2β)/9 at d0 = βp).
  - SOLID, partial repeat (Prop 2, Cor 3): d_m = e − (C−1)v_C(m); classes are v_C-level sets; A2 admissible iff v_C ≥ (e−p+2)/(C−2) (fraction (C−1)(C−4)/(C−2)² of the maximum at the centre). Overlaps W40 Prop E (f = (e−d0)/k) and W37-recombine ("A2 vacuous for C ≥ 5"). Prop 4 (trivial): the lemma forces > B points of one line with identical v_4.
  - DATA, corrected: "125/129 below 5p/9" FALSE; ≤ 124/129 (p23_C6_s49 has 13 > 12.78 on line (10,5,1); 12 sets checked on sampled lines only). Omitted witnesses (all group-invariant, below the centre): hesse_p7_C4 4 > 3.89, A5/icosa_p11_C5 9 > 6.11, hesse_p13_C5 9 > 7.22, icosa_p31_C7 25 > 17.2, hesse_p31_C8 24 > 17.2. "aligned/B ≤ 0.509" FALSE: Klein 0.80 at d0 = 0, hesse_p31_C8 0.538, A2* equality at d0 = 0 for hesse_p7_C4 and hesse_p13_C5. "No admissible direction for C ≥ 7" holds only on the 45 census sets (p ≥ 59). No A2* violation anywhere. Kill met only at C ≥ 5 and below the centre; at the C = 4 centre q7_cap4 satisfies the literal lemma (4 > 3.89). Trivial-stabiliser sets: aligned ≤ 6, null ≤ 4.
  - DATA, formal: char 3 S_A(27) 26/26, S_A(9) 8/8, 18 of 19 q = 9 sets aligned on whole classes; char 5 S_A(25) (C = 6, rel −1.14) 24/24 at d0 = 14. "Admissible / above B" is formal only (q in place of p; no class at q = 9, 25, 27 is admissible); S_A(25) is an instance of W40 Prop C3. Near-misses ≤ 5 vs null ≤ 4. Relaxations with 6–8 heavy constant-class directions: aligned 2–3 = null; annealing failed beyond (search failure).
  - SOLID identities + HEURISTIC completeness (proof attempt): subresultant lift of G_m = E_mΨ_m³ needs > (d0+f)(d0+f+1) ≈ p²/9 directions; power sums give one free weight only by W40 Prop F (DATA); cubic characters of F_{p²} re-encode loads mod 3 (no-route and W45 link heuristic; the character sum is trivial by Weil at e ≈ p); Frobenius lifting needs char ∣ C − 1; primality enters only through Newton up to h < p.
  - Novelty: the exact admissibility threshold and the line pencil-uniform shape (Prop 4) were not found in the repo / literature read; the rest overlaps W37/W40. ROUTE TO PROOF: no.
- **Why it stopped:** at C = 4 the lemma is a reformulation of non-existence with no mechanism that proves it; at C ≥ 5 A2 is vacuous at the centre (W37). Prime data are at the null level except group-invariant sets. The direction-polynomial lift has no prime-p mechanism (nonlinear cube variety; about p²/9 specialisations needed).
- **Untried variants:**
  - Prop 4 shape SAT: a (1..4)-set at p = 13, 17, 19 with some line carrying more than (p+1+2d0)(5p+2−2d0)/(9(p+1)) points sharing one value of v_4 (CP-SAT, symmetry breaking on the line, S_A(9), S_A(27) positive controls).
  - Corrected census on all lines, with d0 = 0 classes and all 91 W3-sporadic files (168 stored prime witnesses), max aligned/B over (line, class), group-invariant vs trivial-stabiliser sets against a degree-matched null.
  - Cofactor (u ≤ 1) alignment on the p ≥ 23 symmetric C = 6 sets; a better solver for the one-line heavy constant-class relaxation at p = 31..61 with nM > B.
