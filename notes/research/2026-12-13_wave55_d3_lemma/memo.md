# Wave 55 — the corrected D3 lemma (W1-A05 + Ball + Lemma Q at the C = 4 centre)

Status: research memo, reviewed (review.md); GO as a barrier refinement of BARRIERS row 159 (BR-1) after edits R1–R8, NO-GO as a route: D3 has no true instance at primes p ≥ 7 (Ball; repeat of W51 Prop B / W37 Result A), every q ≤ 9 verdict is forced by m₃(q) (m₃(9) = 36, so D3 fails at q = 9), and Prop 2 shows the covering step fails on S_A(3^h) for q ≥ 27.
Review edits R1–R8 applied (2026-12-13). Labels: **[solid]** proved here; **[solid mod Ball]** proved from Ball's
t-fold theorem (Ball 1996, Thm 1.2 of the published version, in the form of W37-mine-blocking Result A: t ≥ 2,
t < p/2, no line-free hypothesis); **[data]** exact computation (HiGHS ILP / CP-SAT, own code); **[heuristic]**;
**[refuted]**.
Scripts in `scripts/` (run from `scripts/`), outputs in `out/`. CPU: one to two cores, nice 19, about 55 core-minutes.

Read first: wave-51 gap audit §5.2 and review claim 17 (the +2 correction), BR-1 (completion slack σ_t) and review
claims 3–7, W1-A05-window, W37-recombine (Ball on U), W38-m4-upper-half (Lemma Q, Prop. U), W40/W43 (A2*).

---

## 0. Summary

* **The lemma.** For a (1..4)-set S ⊂ PG(2,p) (every line meets S in 1..4 points), D = lines of load 2 or 3,
  τ₃(D) = least number of lines outside D whose addition makes every point lie on ≥ 3 lines.
  **D3 (corrected, sufficient form):** τ₃(D) < (p+1)/2 + (3p+1−|D|) + 2, i.e. σ₃(D) := |D| + τ₃(D) − 3.5(p+1) < 0.
  With Ball (t = 3, p ≥ 7) it contradicts the existence of S. It is meaningful only for primes p ≥ p₀ beyond the
  largest prime with a (1..4)-set: as written in W51 §5.2 ("every prime p ≥ 7") it is refuted by the stored q7 and
  Klein witnesses (review R5).
* **Prop 1 [solid mod Ball; repeat of W51 Prop B (wave-51 review claim 3) and W37 Result A].** For every prime
  p ≥ 7, σ₃(W) ≥ 0 for *every* line set W of PG(2,p). Hence D3 at p is equivalent to "PG(2,p) has no (1..4)-set",
  and it is false on every (1..4)-set that exists at a prime p ≥ 7. This is what any final contradiction step of a
  proof by contradiction looks like, so it does not by itself show that a route through D3 is circular. At primes
  where (1..4)-sets exist, D3 has no true instance, so data there can only show trends. The substantive
  obstruction is Prop 2: the covering step must use a property that S_A(3^h) lacks, and no such prime-only
  structure theorem is available.
* **Prop 2 [solid].** For every q = 3^h, D(S_A(q)) is a near-triangle (three pencils minus two sides; exact
  description in §3), and τ₃(D) ≥ q, so σ₃ ≥ q/2 − 5.5. D3 therefore fails on the whole char-3 YES family for
  q ≥ 27 (exact: σ₃ = 1 at q = 9, 10 at q = 27, i.e. |D| + τ₃ = 4q).
* **Prop 3 [solid, folklore].** For any line set W of size f, Σ_P d(P) = f(q+1) and Σ_P d(P)(d(P)−1) = f(f−1) (d = W-degree of
  a point): the first two moments of the defect degree are those of every f-set of lines. The uniform LP dual gives
  τ₃*(W) ≥ (3N − f(q+1) + E⁺)/(q+1), E⁺ = Σ(d−3)⁺, so D3 forces E⁺ < (q² + 8q + 1)/2 ≈ N/2 (an upper-tail condition
  at the Poisson(3) level, 0.672N). The data are always below this threshold (E⁺/N = 0.00–0.60), so this necessary
  condition never bites; D3 fails on data through non-uniform LP duals and integrality.
* **Forced values at q ≤ 9 (review R2).** m₃(5, 7, 8, 9) = 20, 28, 31, 36 (exact; Braun, arXiv 1808.02702, Table 1,
  via m₃ = N − m_{q+1−3}(2,q) for the complementary maximal arcs; m₃(7) = 28 also by Ball). So σ₃(W) ≥ −1, 0, −0.5,
  +1 for **every** line set W at q = 5, 7, 8, 9. Every D3 verdict at q ≤ 9 follows from m₃(q) alone and says nothing
  about S: both "holds" cases (q = 5, and q = 8 with s = 23, where D completes to a minimum 3-fold set) and every
  q = 9 failure. Only Klein, q = 16 and q = 27 are set-specific.
* **Data [data], 46 (1..4)-set instances (fewer distinct sets)** (several q = 7 CP-SAT sets have identical profiles and are probably isomorphic; some match stored sets; `out/d3_q9.txt` W19_q9_0 (s = 18) duplicates S_A(9)). q = 5 (1), q = 7 (32: the stored five and 27 CP-SAT sets, s = 12..20), q = 8 (4 profiles), q = 9
  (6: S_A(9), sizes 19, 20, 22, the unital, the Baer subplane), q = 11 (Klein), q = 16 (1), q = 27 (S_A).
  * D3 **holds** on exactly two sets: the 9-point set at q = 5 (σ₃ = −1; Ball needs t < p/2, false for t = 3 at p = 5),
    and a 23-point set at q = 8 (σ₃ = −0.5; a = s − 2q = 7, upper edge of the window; it satisfies the corrected +2
    form but **not** the original +1 form of the gap audit). Both values are the minimum allowed by m₃(q), so they
    are forced, not set-specific. It never holds at a window-centre size.
  * At q = 7 (prime, Ball forces σ₃ ≥ 0): min σ₃ = 0 (Ball-tight) at s = 12, 13, 14, 19, 20 (window ends) and σ₃ = 1–2
    at the centre s = 15..18. On this weak data (at most three CP-SAT seeds per size, probable isomorphic duplicates,
    overlap with the stored sets) the centre looks farther from Ball than the ends, the opposite of what D3 needs.
    The values are ≥ 0 regardless, since m₃(7) = 28.
  * q = 9: σ₃ = 1 (S_A(9) (s = 18) and the W19 s = 22 set), 7 (s = 19, 20). For the unital (s = 28) and the Baer
    subplane (s = 13), D = ∅. m₃(9) = 36 (complement of a maximal (55,7)-arc; Braun arXiv 1808.02702 Table 1, exact
    for q ≤ 9), so σ₃(W) ≥ 1 for every W ⊂ PG(2,9) and D3 fails on the unital and the Baer subplane too. The CP-SAT
    UNKNOWN for m₃(9) ≤ 34 (`out/m3_q9_sat.txt`) is superseded, and the ILP upper bound 36 is optimal. All q = 9
    values are forced by m₃(9) and carry no information about S.
  * q = 11 (Klein): σ₃ = 7. q = 16: σ₃ ∈ [7.5, 13.5] (ILP bounds). q = 27: σ₃ = 10. The q7_cap4 (2), Klein (7) and
    S_A(27) (10) values repeat W51 §5.2 "Distance".
  * |D| + τ₃(D) ≥ 4q on every set except q = 8, s = 23 (4q − 1). At q = 5, 7, 8, 9 this is exactly m₃(q) ≥ 4q − 1 and
    says nothing about D(S); only Klein, q = 16 and q = 27 are evidence about the sets. On those, even a stronger
    prime-only input (the **[heuristic/conjectural]** m₃(p) ≈ 4p − O(1) in place of Ball's 3.5(p+1); Csajbók–Héger
    concerns t = 2) would not make D3 true.
* **The +2 correction matters only at even q.** For p odd, 3.5(p+1) is an integer, D3 ⟺ σ₃ ≤ −1, and the original
  "+1" form ⟺ σ₃ ≤ −2. At q = 8 the two forms separate, and the only non-prime-field instance where D3 holds
  satisfies the +2 form only.
* **Barrier filing.** Filed as a **refinement of BARRIERS row 159** (BR-1 killed), not as a new barrier: Lemma 2a
  for all q = 3^h plus the Prop 2 bound. The char-3 statement rests on Prop 2 alone (q = 3^h ≥ 27); the q = 9
  failures are forced by m₃(9) = 36. The covering step D3 requires is false on the char-3 YES family (Prop 2). A
  proof must therefore get a cheaper-than-near-triangle completion from a prime-only structure theorem for S, and
  that is again the missing "bounded loads ⇒ intermediate-scale structure".
* **ROUTE TO PROOF: no.** At primes where (1..4)-sets exist D3 has no true instance (Prop 1). The substantive
  obstruction is Prop 2: the covering step must use a property that S_A(3^h) lacks, and no such prime-only structure
  theorem is available.

---

## 1. Setting and the corrected statement

Notation as in W1-A05 / W38: S ⊂ PG(2,q) a (1..4)-set, s = |S| = 2q + a, x_L = |L ∩ S|, t_k = #{L : x_L = k},
D = {L : x_L ∈ {2,3}}, f = |D| = t₂ + t₃, N = q² + q + 1. The moment identities (valid in every projective plane of
order q) give

  f = 3q − (a−1)(a−4)/2 =: 3q − e,   e ≥ −1, e = −1 exactly at the centre a ∈ {2,3}.

For a line set W and t ≥ 1, d_W(P) = #{L ∈ W : P ∈ L} and τ_t(W) = min{|A| : A ∩ W = ∅, d_{W∪A} ≥ t everywhere}.
σ_t(W) = |W| + τ_t(W) − (t + ½)(q+1) (wave-51 BR-1).

**D3 (gap-audit review claim 17, sufficient form).** For every (1..4)-set S ⊂ PG(2,p), p prime ≥ 7:
τ₃(D) < (p+1)/2 + (3p+1−f) + 2 = 3.5(p+1) − f.
Equivalently σ₃(D) < 0, and for odd p (3.5(p+1) ∈ ℤ) σ₃(D) ≤ −1. The original "+1" form is σ₃(D) < −1.

Why it would close the gap: in case A of W1-A05 D is a dual blocking set (f ≥ 3(p+1)/2 by Blokhuis), and at the
centre f = 3p + 1 is about twice that. Ball's t = 3 bound says |D| + τ₃(D) ≥ 3.5(p+1), i.e. the completion of D
needs at least (p+1)/2 + (3p+1−f) further lines. D3 asks for a completion that beats this bound, and producing
such a small completion from the structure of S is the missing step.

## 2. Prop 1: D3 has no true instance at primes [solid mod Ball; repeat of W51 Prop B, W37 Result A]

**Prop 1.** Let p ≥ 7 be prime. (i) Every line set W of PG(2,p) has σ₃(W) ≥ 0. (ii) D3 holds at p iff PG(2,p)
contains no (1..4)-set. (iii) Every (1..4)-set of PG(2,p) violates D3.

*Proof.* (i) W ∪ A, for an optimal A, is a dual 3-fold blocking set; 3 < p/2 for p ≥ 7, so Ball gives
|W| + |A| ≥ 3.5(p+1). (iii) is (i) with W = D(S). (ii): D3 ⇒ no S by (iii); if no S exists D3 is vacuous. ∎

Consequences (Prop 1 repeats W51 Prop B (wave-51 review claim 3) and W37 Result A).
* The lemma has no instance at a prime where it could be checked to be true. Every measurement at p = 7 or 11
  (σ₃ = 0..2 and 7) is forced to be ≥ 0, so only trends carry information.
* Prop 1 is the property of any lemma whose conclusion contradicts a theorem, i.e. of the last step of every proof
  by contradiction; it does not show that a route through D3 is circular. The substantive obstruction is Prop 2:
  the covering step must use a property that S_A(3^h) lacks, and no such prime-only structure theorem is available.
* The same remark applies to every Ball-completion lemma σ_t(Y(S)) < 0 with Y a derived line set (U, U₃, D at C = 5,
  …) and 2 ≤ t < p/2: at primes where (1..C)-sets exist they have no true instance, and their content lies in the
  structure step.

## 3. Prop 2: the char-3 YES family violates the covering step [solid]

S_A(q) (q = 3^h) = {(x, x³)} ∪ {(x, νx³)} ∪ {V}, ν a non-square, V = (0:0:1) the vertical direction; the two graphs
share O = (0,0), so s = 2q. Let H be the horizontal direction and ℓ∞ the line at infinity.

**Lemma 2a** (extends the wave-51 review's description of D(S_A(q)) at q = 9, 27, BARRIERS row 159, to every
q = 3^h, with a proof)**.** D(S_A(q)) consists of: all q affine vertical lines; the q − 1 horizontal lines y = b with b ≠ 0; and the
q − 1 lines y = mx with m ≠ 0. So |D| = 3q − 2, and D is the union of the pencils at V, H, O minus the two sides
ℓ∞ = VH and y = 0 (= HO).

*Proof.* A vertical line x = c contains (c, c³), (c, νc³) and V: load 3 for c ≠ 0, and load 2 for c = 0. ℓ∞ has load 1.
For y = mx + b, the G₁-points are the roots of the F₃-linear map x ↦ x³ − mx shifted by b. Its kernel has size 3 if m is
a non-zero square and size 1 otherwise. So G₁ contributes 0 or 3 points when m is a non-zero square and exactly 1
otherwise. The same holds for G₂ with m/ν. Hence:
* m = 0: the load is 1 + 1, minus 1 if b = 0 (O is shared). So y = b is in D iff b ≠ 0.
* m ≠ 0, b ≠ 0: the load is 1 + (0 or 3) ∈ {1, 4}.
* m ≠ 0, b = 0: the line passes through O; the load is 3 + 1 − 1 = 3. ∎

**Prop 2.** τ₃(D(S_A(q))) ≥ q, so σ₃ ≥ q/2 − 5.5. D3 fails for q = 3^h ≥ 27.

*Proof.* A point (0:1:m) ∈ ℓ∞ with m ≠ 0 lies on exactly one D-line (y = mx), so its demand is 2. There are q − 1 such
points. Every line other than ℓ∞ meets ℓ∞ once. If ℓ∞ ∉ A this gives |A| ≥ 2(q−1); if ℓ∞ ∈ A it gives
|A| ≥ 1 + (q−1). So |D| + τ₃ ≥ 4q − 2. ∎

Exact values [data]: τ₃ = q + 2 at q = 9 and 27 (|D| + τ₃ = 4q; σ₃ = 1, 10), matching the bare near-triangle (review of
wave 51: σ₃ = 1 at q = 9, 10 at q = 27, 8 at the prime 23). The near-triangle is the most efficient known 3-fold
structure of its size (triangle plus a near-transversal, 4q − O(1)), and D3 would need D(S) to beat it by about q/2.

So any argument "property Φ(S) ⇒ cheap completion of D(S)", valid over every field, must have Φ false on S_A(3^h)
for h ≥ 3. That is, Φ must be a prime-only structure statement about S that the char-3 YES sets do not have.

## 4. The covering attempt and where it stops

Strategy: cover the deficient points Z = {P : d(P) ≤ 2} by fewer than 3.5(p+1) − f lines of load 1 or 4.

**Lemma N (structure of deficient points) [solid, elementary; every plane].** Let P ∉ S. The lines through P satisfy
g₂ + 2g₃ + 3g₄ = q + a − 1 (g_k = number of load-k lines through P). If d(P) = g₂ + g₃ ≤ 2, then g₄ ≥ (q + a − 5)/3 and
g₁ ≥ (2q − a − 2)/3. For P ∈ S, g₂ + 2g₃ + 3g₄ = 2q + a − 1, and d(P) ≤ 2 forces g₄ ≥ (2q + a − 5)/3. So deficient
points are "near-(1,4) pencils": all but at most two of their lines have load 1 or 4.

**Prop 3 (universal moments; tail condition) [solid, folklore]** (standard double counting; compare W37 Prop A1). For any W of size f: Σ d = f(q+1) and Σ d(d−1) = f(f−1)
(two distinct lines meet once). For y ≡ 1/(q+1) (a feasible LP dual: every line has q+1 points),
τ₃*(W) ≥ Δ/(q+1), with Δ = Σ(3−d)⁺ = 3N − f(q+1) + E⁺. So σ₃ < 0 forces E⁺ < 3.5(q+1)² − 3N = (q² + 8q + 1)/2.
At the centre, Σ(d−3)² = 3q² − 8q + 4 ≈ 3N, the Poisson(3) variance. A Poisson(3) degree profile has E⁺/N = 0.672.
* Data (`out/d3_tail_*.txt`): E⁺/N on D(S) is 0.00 (q = 5), 0.09 (S_A(27)) to 0.60 (q = 7 centre), against the threshold
  0.5 + O(1/q) (0.93 at q = 7, 0.63 at q = 27), and random line sets of the same size give 0.04–0.58. The uniform dual
  never refutes D3 on data. The refutations come from line-concentrated duals (Prop 2) and from integrality:
  LP < τ₃ at q = 7, s = 12 (12 vs 16).
* Line-demand bounds [solid]: τ₃ ≥ max_{ℓ∈D} Σ_{P∈ℓ}(3−d)⁺ and τ₃ ≥ min_{ℓ∉D} Σ_{P∈ℓ}(3−d)⁺. They give 3–12 on
  the q ≤ 9 data (`LBline`), far below τ₃.

**Where it stops.** Lemma N and Prop 3 only restate the requirement: D3 needs the deficient demand to be
concentrated, so that ≈ p/2 lines absorb it, without the collinear concentration that forces ≈ q lines in Prop 2.
Nothing in bounded loads produces such a configuration (the degree moments are universal by Prop 3), and Ball says
that no such configuration exists at a prime. The attempt cannot be closed without a prime-only structure theorem
for S strong enough to prove NO by itself.

## 5. Data tables [data]

`d3_eval.py` (τ₂, τ₃, τ₄ with HiGHS; only τ₃ is flagged when not exact, so printed σ₂ and σ₄ may come from
time-limited solves and are not quoted as certified, e.g. S_A(27) σ₄ = +22 uses an uncertified τ₄ = 69), `d3_tail.py` (E⁺, uniform LP, random-W control),
`d3_w19.py` (stored W19 sets at q = 8, 9, 16 and the Baer subplane), `gen_sets.py` (CP-SAT, q = 7), `m3.py`,
`m3_q9_sat.py` (its UNKNOWN output `out/m3_q9_sat.txt` is superseded by m₃(9) = 36, Braun Table 1).
`out/d3_q9.txt` contains W19_q9_0 (s = 18), which duplicates S_A(9).

| q | sets | s (a) | σ₃ range | D3 | notes |
|---|---|---|---|---|---|
| 5 | 1 stored | 9 (−1) | −1 | **holds (forced)** | t = 3 ≥ p/2, Ball inapplicable; m₃(5) = 20 (Braun Table 1; ILP agrees), so σ₃ ≥ −1 for every W; triangle also σ₃ = −1 |
| 7 | 5 stored + 27 CP-SAT (fewer distinct) | 12..20 (−2..6) | 0..2 | fails (forced) | σ₃ = 0 at s = 12, 13, 14, 19, 20; 1–2 at s = 15..18 (weak data); m₃(7) = 28 forces σ₃ ≥ 0; σ₄ = −1 at the ends (t = 4 ≥ p/2; τ₄ not certified) |
| 8 | 4 W19 profiles | 18 (2), 23 (7) | −0.5 (s = 23); 2.5, 3.5 (s = 18) | **holds at s = 23 (forced)** | the +2 form holds and the +1 form fails; \|D\| + τ₃ = 31 = 4q − 1 < 31.5; m₃(8) = 31 (Braun Table 1) forces σ₃ ≥ −0.5, so D completes to a minimum 3-fold set |
| 9 | S_A(9), W19 s = 19, 20, 22, unital, Baer | 13..28 | 1, 7, 7, 1; D = ∅: 1 | fails (forced) | m₃(9) = 36 (Braun Table 1), so σ₃ ≥ +1 for every W; the earlier "open, [31, 36]" is superseded |
| 11 | Klein | 21 (−1) | 7 | fails (forced) | D is not dual-blocking (28 points with d = 0) |
| 16 | W19 | 39 (7) | [7.5, 13.5] | fails | f = 39, τ₃ ∈ [28, 34] (ILP bounds), 3.5·17 = 59.5 |
| 27 | S_A(27) | 54 (0) | 10 | fails | Prop 2 for every 3^h ≥ 27 |

C = 5 analogue (D = loads 2..4, Ball with t ≈ |D|/(q+1)): BR-1 measured σ_t ≥ 15 (q13), 28 (q17), ≥ 41 (q23), all at
the random-W level. The C = 5 version of D3 likewise has no true instance at primes (same argument as Prop 1) and was not rerun.

Controls (`out/m3.txt`): the full triangle and the near-triangle give σ₃ = −1 at q = 5 and 0 at q = 7. Ball is tight at
p = 7, and m₃(7) = 28 by Ball (the ILP alone reached only [26, 28] in 120 s). Exact values m₃(5, 7, 8, 9) = 20, 28, 31,
36 are in Braun, arXiv 1808.02702, Table 1 (via the complementary (N − m₃, q − 2)-arcs).

## 6. Strategic reading

1. D3 is the C = 4 NO-statement in the form "D(S) completes below Ball". At primes it has no true instance, in
   composite planes it is true only at q = 5 and at the q = 8 upper-edge set (both forced by m₃(q)), and it is false
   on the char-3 YES family (Prop 2) and at every centre size tested.
2. The prime-only input (Ball) acts only on the conclusion. The inverse step "bounded loads ⇒ D(S) completes better
   than a near-triangle" is the same missing step as in waves 30–54. It fails in char 3 (S_A completes at exactly 4q),
   so it cannot be field-free.
3. Strengthening the prime input does not obviously help. Even the **[heuristic/conjectural]** m₃(p) ≈ 4p − O(1)
   would need |D| + τ₃ ≤ 4p − O(1). The set-specific cases (Klein, q = 16, q = 27) give ≥ 4q; at q ≤ 9 the values
   are forced by m₃(q) (one char-2 edge set at 4q − 1 = m₃(8)).
4. Do not reopen Ball-completion lemmas on load-derived line sets (D, U, U₃ at any C, any t < p/2) as routes without
   a structure step that S_A(3^h) fails. At primes they have no true instance (Prop 1). They are worth computing only
   as detectors, with the near-triangle and random-W controls of the wave-51 review and the exact m_t(q) floors at
   small q.

**Novelty (corrected, review claim 19).** Prop 1 = W51 Prop B (wave-51 review claim 3) and W37 Result A. Lemma 2a
extends the wave-51 review's description of D(S_A(q)) to all q = 3^h with a proof. Prop 2's bound τ₃ ≥ q was not
found in the repo / literature read, but is elementary. Prop 3 and Lemma N are folklore / elementary. The q7, Klein
and S_A(27) values repeat W51 §5.2 "Distance". Data added here: the 27 CP-SAT q = 7 sets and the q = 8, 9, 16 rows, all
forced by m₃(q) or uninformative at q ≤ 9.

**ROUTE TO PROOF: no.** At primes where (1..4)-sets exist D3 has no true instance (Prop 1). The substantive
obstruction is Prop 2: the covering step must use a property that S_A(3^h) lacks, and no such prime-only structure
theorem is available.

---

## 7. TRIED_LOG entry and BARRIERS row (as recorded)

(Final version as recorded in TRIED_LOG.md, review corrections applied.)

### W55-D3-lemma — Corrected D3 lemma (Ball t = 3 completion of the defect set D) at the C = 4 centre
- **Wave / dir:** wave 55, `2026-12-13_wave55_d3_lemma/` (memo.md, review.md; scripts/plane.py, gen_sets.py, d3_eval.py, d3_tail.py, d3_w19.py, m3.py, m3_q9_sat.py; out/*.txt)
- **Direction:** NO (C = 4, W1-A05 + Ball + Lemma Q; wave-51 gap audit §5.2 with the review's +2 correction); partial repeat of W51-gap-audit (BR-1, §5.2)
- **Method & exact parameters:**
  - D3 (+2 form): σ₃(D) = |D| + τ₃(D) − 3.5(p+1) < 0 for D = lines of load 2 or 3 of a (1..4)-set; meaningful only for p ≥ p₀ beyond the largest prime with a (1..4)-set.
  - τ₂, τ₃, τ₄ of D by HiGHS ILP (only τ₃ certified exact) on 46 (1..4)-set instances (fewer distinct): q = 5 (1), 7 (5 stored + 27 CP-SAT, s = 12..20, three seeds per size), 8 (4 W19 profiles), 9 (S_A(9), W19 s = 19, 20, 22, unital, Baer; W19_q9_0 duplicates S_A(9)), 11 (Klein), 16 (W19), 27 (S_A).
  - Uniform-dual tail statistic E⁺ = Σ(d−3)⁺ with random-W controls; line-demand bounds; m₃(q) ILP at q = 5, 7; CP-SAT for m₃(9) ≤ 34 (300 s, UNKNOWN). About 55 core-min, nice 19; review about 15 core-min with independent code and Braun's tables.
- **Outcome:** review verdict GO as a barrier refinement of BARRIERS row 159 (BR-1) after R1–R8, NO-GO as a route.
  - SOLID mod Ball, REPEAT (Prop 1 = W51 Prop B / W37 Result A): σ₃(W) ≥ 0 for every line set at primes p ≥ 7, so D3 has no true instance at primes where (1..4)-sets exist. "Equivalent to NO" was over-interpreted: it holds for the last step of every proof by contradiction and does not show circularity.
  - SOLID (Lemma 2a, Prop 2): D(S_A(3^h)) = pencils at V, H, O minus the sides VH, HO (|D| = 3q − 2) for every h (extends the wave-51 review's q = 9, 27 description, with a proof); τ₃ ≥ q, so σ₃ ≥ q/2 − 5.5 and D3 fails on the char-3 family for q ≥ 27 (exact σ₃ = 1, 10 at q = 9, 27; |D| + τ₃ = 4q).
  - SOLID, folklore/elementary (Prop 3, Lemma N): Σd = f(q+1), Σd(d−1) = f(f−1); D3 ⇒ E⁺ < (q² + 8q + 1)/2 (never binding, E⁺/N 0.00–0.60); deficient points are near-(1,4) pencils.
  - FORCED (review, Braun arXiv 1808.02702 Table 1): m₃(5, 7, 8, 9) = 20, 28, 31, 36, so σ₃(W) ≥ −1, 0, −0.5, +1 for every W. Every q ≤ 9 verdict follows from m₃(q) alone: the two "holds" cases (q = 5 σ₃ = −1; q = 8, s = 23, σ₃ = −0.5, +2 form only) and every q = 9 failure. The memo's "q = 9 unital / Baer open" was FALSE: m₃(9) = 36, so D3 fails there (σ₃ = 1).
  - DATA, set-specific: Klein σ₃ = 7, q = 16 σ₃ ∈ [7.5, 13.5] (corrected from [8.5, 14.5]), S_A(27) σ₃ = 10 (q7, Klein, S_A(27) repeat W51 §5.2 "Distance"). q = 7: σ₃ = 0 at the window ends, 1–2 at the centre (weak data: ≤ 3 seeds per size, probable isomorphic duplicates).
  - ROUTE TO PROOF: no.
- **Why it stopped:** no true instance at primes (Ball), and the covering step must use a property that S_A(3^h) lacks (Prop 2); no prime-only structure theorem ("bounded loads ⇒ structure") is available.
- **Untried variants:**
  - Exact-m_r guard: put Braun's exact m_r(2,q) (q ≤ 9) and best bounds for q = 11, 13, 16 in src as a mandatory lookup; recompute floors m_t(q) − (t + ½)(q + 1), t = 2..5; re-audit earlier completion verdicts for ones forced by m_t(q) alone.
  - Prime-only two-pencil exclusion for D(S) ("no two pencils each with ≥ (1 − ε)(p+1) lines of D"), via Lemma N plus moments, and whether it implies a Ball contradiction at C = 4.
  - The q = 8 Ball-violating 23-set as a char-2 detector with near-triangle controls; the t = 4 ladder at q = 11, 13 with certified τ₄.

BARRIERS_INDEX row (as recorded):

| Route | Result | Memo |
|---|---|---|
| Corrected D3 lemma (+2 form): σ₃(D(S)) = \|D\| + τ₃(D) − 3.5(p+1) < 0 for the load-{2,3} lines D of a (1..4)-set (Ball t = 3 completion at the C = 4 centre), meaningful only for p ≥ p₀ beyond the last prime with a (1..4)-set; 46 set instances (fewer distinct) at q = 5..27 (wave 55; refines the wave-51 BR-1 row) | NO-GO, known. No true instance at primes p ≥ 7 (Ball gives σ₃(W) ≥ 0 for every line set W; repeat of W51 Prop B / W37 Result A); this alone does not show circularity. Every q ≤ 9 verdict is forced by the exact m₃(5, 7, 8, 9) = 20, 28, 31, 36 (Braun arXiv 1808.02702 Table 1): m₃(9) = 36 means D3 fails at q = 9 for every set, the unital and the Baer subplane included (the memo's "open" was false), and the two "holds" cases (q = 5; q = 8, s = 23) are the m₃ minima. Set-specific cases: Klein σ₃ = 7, q = 16 σ₃ ∈ [7.5, 13.5], S_A(27) σ₃ = 10 (q7, Klein, S_A(27) repeat W51 §5.2). Lemma 2a + Prop 2 (solid, elementary): D(S_A(3^h)) is the near-triangle (three pencils minus two sides) for every h, τ₃ ≥ q, σ₃ ≥ q/2 − 5.5, so the covering step fails on all of char 3 for q ≥ 27. Prop 3 (universal degree moments) and Lemma N folklore; the q = 7 centre-vs-edge pattern is weak data. The obstruction is the missing prime-only structure theorem. | 2026-12-13_wave55_d3_lemma |
