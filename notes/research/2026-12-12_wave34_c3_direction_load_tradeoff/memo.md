# W34-c3: direction–load trade-off (conjecture DLT) for the two-graph shape

Status: research memo, reviewed (review.md); no route to a proof — DLT ⇒ c_B(p) → ∞ is a vacuous reduction (the
family TG(C, K) is equivalent to c_B → ∞), prime witnesses already satisfy DLT with max |D_h| = 1, and Lemma 2 also
holds at char = C where DLT fails, so it cannot prove DLT; Lemma 3(c) corrected (false for a fixed labelling).
Required review edits R1–R10 applied (marked "corrected after review").

Direction: NO. This memo supplies a family theorem for brief c1 (shape B0). Labels: **solid** means proved here, or
machine-checked as stated. **Heuristic** means a plausible reading. **Refuted** means shown false. **Cited** means
recalled from the literature but not re-read in this wave. Novelty means "not found in the repo / literature read".

## 0. Statement and conventions

- p is prime, and f: F_p → F_p.
- The graph is G_f = {(x, f(x))}. The load of a line y = mx + b is L_m(b) = #{x : f(x) − mx = b}.
- cap(f) = max over m, b of L_m(b), taken over non-vertical lines only.
- A slope m is **bijective** if x ↦ f(x) − mx is a permutation, i.e. L_m ≡ 1. Write D_f for the set of
  bijective slopes and k = |D_f|. The vertical direction is never counted in k.

**Conjecture DLT(C).** For p ≥ p0(C), cap(f) ≤ C implies |D_f| ≤ N_C.

**Correction (1) of the critic, confirmed (solid, one line).** A slope m is bijective iff no two points of G_f span
slope m, i.e. iff m is an *undetermined* direction of the p-set G_f.
- "Undetermined" is the right reading: the bijective slopes are exactly the undetermined directions.
- The literal "determined" reading is false: x² has cap 2 and determines every slope.

Known bounds for p-sets that are not a line:
- Rédei / Lovász–Schrijver: k ≤ (p − 3)/2. Equality holds only for the graph of x^{(p+1)/2} (cited), which has
  cap (p + 1)/2.
- Gács (Combinatorica 2003; cited): otherwise at least ⌊2(p−1)/3⌋ + 1 directions are determined, so k ≤ p − 1 − ⌊2(p−1)/3⌋ ≈ p/3.
- Both are linear in p. DLT asks for a bound that is constant in p once the cap is bounded.

## 1. Solid lemmas

**Lemma 1 (second moment).** If cap(f) ≤ C, then k(C − 1) ≤ (C − 2)p + 1.

Proof.
- Σ_m Σ_b L_m(b)² = p² + p(p − 1), because every pair of points of G_f determines exactly one non-vertical slope.
- A bijective slope contributes p. Any other slope contributes ≤ Cp. ∎

This is useless for bounded k.

**Lemma 2 (Rédei moment lemma; the hypothesis is C ≤ char, not primality; corrected after review). A variant of
W31-bbm-arcs L2 (standard Rédei-polynomial / BBM power-sum argument), not claimed as new.** Let q = p^h with p ≥ C,
and suppose
f: F_q → F_q has k bijective slopes. Then for every determined slope m:
- Σ_b L_m(b) b^j = 0 in F_q for 0 ≤ j ≤ k − 1;
- the function L_m − 1 (mod p) is a polynomial of degree ≤ q − 1 − k;
- so at most q − 1 − k lines of slope m are tangent (load 1), i.e. at least k + 1 lines of slope m have load ≠ 1.

Proof.
- Put R(T, M) = Π_x (T − f(x) + Mx) = T^q + Σ_{j≥1} σ_j(M) T^{q−j}, with deg σ_j ≤ j.
- For m ∈ D_f, R(T, m) = T^q − T, so σ_j(m) = 0 for 1 ≤ j ≤ q − 2. Hence σ_j ≡ 0 for every j < k.
- Newton's identities (no division needed) then make the power sums Σ_x (f(x) − mx)^j vanish for 1 ≤ j < k and
  every m.
- The j-th power sum is −(coefficient of X^{q−1−j}) of the interpolation polynomial of L_m.
- Because 0 ≤ L_m ≤ C ≤ p, L_m ≡ 1 (mod p) forces L_m = 1. So a zero of L_m − 1 mod p is exactly a tangent
  line. ∎

Lemma 2 forces many non-tangent lines in every determined direction. Combined with cap ≤ C and counting, it only
gives k ≤ p − Ω(p/C). The step "values in a set of size C + 1 ⇒ degree ≥ q/(C + 1)" is equally linear in p.
Lemma 2 is checked on the char-3 controls in `out/char3_control.txt`. Corrected after review: Lemma 2 still holds at
char = C (the controls x^p have cap = char), where DLT fails. So Lemma-2-type information cannot prove DLT, and any
proof must separate char > C from char = C.

**Lemma 3 (two-graph shape, reformulation).** Shape B0: S = G_f ∪ G_g ∪ T with f(x) ≠ g(x) for all x,
R = (0:1:0) ∉ S, and T a set of slope points with 1 ≤ |T| ≤ C. For each slope m let Γ_m be the multigraph on F_p
with one edge {f(x) − mx, g(x) − mx} for each column x. Then:
- (a) For m ∉ T, every line of slope m is blocked iff Γ_m has no isolated vertex. All loads are ≤ C iff every
  degree is ≤ C − [m ∈ T].
- (b) m ∈ D_h for some splitting h (one point per column) iff every component of Γ_m is unicyclic. The number of
  such splittings is then 2^{#components}.
- (c) (corrected after review) m ∈ D_f ∩ D_g ⇒ Γ_m is 2-regular, i.e. every line of slope m carries exactly 2
  affine points. Conversely, Γ_m 2-regular ⇔ m ∈ D_h ∩ D_{h'} for some complementary pair of splittings (h, h')
  (orient each cycle consistently). The converse is **false for the fixed labelling**: at p = 5, m = 0,
  f = (0,0,1,1,2), g = (2,3,3,4,4) gives a 2-regular Γ_0, but f is not a permutation.
- (d) Generalising c1 Lemma 2: Σ over non-vertical lines of (C − x_L)(x_L − 1) = (C − 4)p² + 4p + (C − 4)p|T|.
  Hence, for C ≥ 4, the number of 2-regular slopes is ≤ ((C − 4)p + 4 + (C − 4)|T|)/min(C − 2, 2C − 6).
  For C = 4 this is ≤ 2, and for C = 5 it is ≤ (p + 4 + |T|)/3. At C = 3 the total is −p² + 4p − p|T| < 0, so B0
  with C = 3 is impossible for p ≥ 5; this justifies the lower bounds c_B(11), c_B(13) ≥ 4 (corrected after review).

Proof.
- (a)–(c): orienting each edge toward the line that carries the chosen point gives a bijection between splittings
  and orientations. Every vertex receiving in-degree exactly 1 forces e = v in each component, which with
  connectivity means unicyclic. The tree edges are then forced and each cycle has 2 directions.
- (d): per slope, Σ_b (C − x)(x − 1) = Cp − P_m + (C − 4)p·i_m, with Σ_m P_m = 4p(p − 1). Every term is ≥ 0. A
  2-regular slope contributes (C − 2)p, or 2(C − 3)p if it is in T. ∎

Critic's correction (2), redone exactly. For C = 4 and every |T|, c1 Lemma 2 holds: Σ_{non-vertical} (4 − x)(x − 1) = 4p.
- So exactly 2p non-vertical lines have load 2 or 3, which agrees with (d) at C = 4.
- Over all lines (adding the columns and ℓ∞) the total is 4p + 2p + (4 − |T|)(|T| − 1).
- So there is no "sum = 0" and no p ≡ 0 (mod 3) contradiction. The proposal's step (4) is **refuted**, as the critic said.

## 2. Tests

All at 1 core and nice 19. Scripts are in `scripts/`, outputs in `out/`.

**(i-a) Low degree, exhaustive (`lowdeg.c`; `out/lowdeg_small.txt`, `out/lowdeg_large.txt`).**
- Scope: all f of degree d ≤ 6 up to affine equivalence (monic, no x^{d−1}, linear or constant term), at every prime 7 ≤ p ≤ 101.
- Result: max |D_f| ≤ 1 for every p ≥ 17. The only exceptions:
  - p = 7: x⁴ = x^{(p+1)/2}, 2 slopes;
  - p = 11: x⁶ = x^{(p+1)/2}, 4 slopes (the Lovász–Schrijver extremal case);
  - p = 13: 6 quintic classes with 2 slopes.
- Literature: this matches S.D. Cohen's proof (Canad. Math. Bull. 1990; cited) of the Chowla–Zassenhaus conjecture.
  For p > (d² − 3d + 4)², no f of degree d ≥ 2 has f and f + cx both permutations with c ≠ 0. So DLT holds with
  N = 1 for polynomials of bounded degree. Cohen's threshold is 484 at d = 6, above p = 101, so the data here are
  consistent with Cohen, not an instance of it (corrected after review).
- Further literature: Niederreiter–Robinson studied x^{(q+1)/2} + cx (a PP iff c² − 1 is a nonzero square), which is
  the LS family. Evans–Greene–Niederreiter (1992; cited) showed that "f + cx is a PP for many c" forces
  p-linearised f, but only at the q/2-type threshold.
- Recent work: Ghidelli–Kiss–Somlai arXiv 2609.21779 and Wang 2609.20495 study sets with *few special*
  directions. For p-sets every determined direction is special and there are ≥ (p+3)/2 of them, so these results
  do not reach DLT's regime.

**Partial repeat (corrected after review).** W26-construct-redei computed the same quantity, N_B(p) = max number of
undetermined directions of a graph with all loads ≤ B, by CP-SAT at p = 11..29 and B = 2, 3, 4. Its values agree
with the table below (N_3 = 1, N_4 = 2 at p = 11; N_3 = N_4 = 2 at p = 13; N = 3 at p = 17). This memo extends it
with C = 5, 6, new UNSATs, p = 19 at C = 3 (2 vs 1) and p = 23 at C = 4 (3 vs 2). It also executes the untried
variant of W31-directions ("a direction–load tradeoff N_C(p) = O_C(1)"), and reaches the same conclusion as W31
for a third route (shape B0).

**(i-b) Maximum of k under cap ≤ C (exact for p = 11, 13; lower bounds for p ≥ 17), D chosen by the solver (`dlt_sat.py`, `run_free.sh`, 30 s per instance;
`out/dlt_free_small.txt`).** Each entry gives the largest k found, followed by the first k that was UNSAT (U) or
timed out (T).

| p | C = 3 | C = 4 | C = 5 | C = 6 |
|---|---|---|---|---|
| 11 | 1 (U at 2) | 2 (U at 3) | 3 (U at 4) | 4 = LS (U at 5) |
| 13 | 2 (U at 3) | 2 (U at 3) | 3 (U at 4) | 3 (U at 4) |
| 17 | 3 (T at 4) | 3 (T at 4) | 3 (T at 4) | 3 (T at 4) |
| 19 | 2 (T at 3) | 3 (T at 4) | 3 (T at 4) | 3 (T at 4) |
| 23 | 1 (T at 2) | 3 (T at 4) | 4 (T at 5) | 4 (T at 5) |

Notes on the table:
- The UNSATs use the normalisation f(0) = 0 and 0, 1 ∈ D. This is valid because AGL(1, p) acts 2-transitively on
  slopes. They are not proof-logged.
- At p = 31, C = 4, a fixed D = {0, 1, 2} is SAT after 126 s (k = 3).

**(i-c) Random and annealing (`rand_fun.c`, `dlt_sa.c`).**
- Random sampling: 3·10⁵ random functions and 3·10⁵ random permutations at p = 31, 53, 101 (`out/rand_fun.txt`).
  - No random function has any bijective slope.
  - Every random permutation has exactly the one forced slope.
  - Caps are 4–12, with P(cap ≤ 5) = 0.66, 0.24, 0.003 at p = 31, 53, 101.
  - This is 6·10⁵ samples, not the 10⁶ the brief asked for. More samples would add nothing, because the event has
    probability about e^{−p}.
- Annealing (24 runs, `out/sa_sweep.txt`):
  - It reaches k = 2 for C ≥ 4 at p = 31, 53, and for C ≥ 5 at p = 101.
  - It never reaches k = 3, not even at p = 31, C = 4, where SAT finds k = 3. So the annealer is weak, and its
    failures say nothing about existence.

**(i-d) What the data can show: first-moment model (heuristic; `heuristic.py`, `out/heuristic.txt`).**
- Model: log E = log p! + (k − 1) log(p!/p^p) + (p − k)p log P(Pois(1) ≤ C).
- It predicts a "random regime" maximum k*(p, C) of 2–4 for every p ≤ 101 and C = 3..6, of the same order as (i-b)
  (corrected after review). Per cell it does not match: at p = 11 the model gives 2 everywhere, while 3 (C = 5) and
  4 (C = 6, LS) are observed. The model has no factor for the choice of D, and its thresholds are computed at k = 1.
- The model also predicts that random-like cap-C functions disappear altogether beyond p ≈ 233 (C = 3),
  1759 (C = 4), 14431 (C = 5) and 1.3·10⁵ (C = 6). Beyond that point every cap-C function is "structured".
- Consequence: at p ≤ 101 both KILL ("Ω(log p)") and SUCCESS ("flat") are mimicked by noise from the random regime.
  **Neither criterion is triggered in a meaningful way.**
  - The observed maximum creeps from 2–3 up to 4 at p = 23 (C = 5, 6), consistent with the model.
  - Nothing grows like εp.
- DLT is a statement about the post-random regime, which the experiments cannot reach.

**Char-3 controls (`char3_control.py`, `out/char3_control.txt`). DLT fails, as it must:**
- x³ has cap 3 with 5, 14, 41, 122 bijective slopes at q = 9, 27, 81, 243, i.e. (q + 1)/2.
- x⁵ over F₂₅ has cap 5 with 19 slopes, and x⁷ over F₄₉ has cap 7 with 41 slopes.
- The failure mode is additive maps, whose cap is a power of the characteristic. So the "primality" that DLT needs
  is in fact **char > C**. Lemma 2 holds at char = C as well (hypothesis C ≤ char), so it cannot supply this
  separation (corrected after review).
- Over F₂₅ and F₄₉, x³ has 0 bijective slopes. This is Dickson's classification (x³ − mx is never a PP when
  q ≡ 1 (mod 3) and p ≠ 3), not a consequence of Lemma 2, which says nothing at k = 0 or 1 (corrected after review).

**(ii) c_B(p), the smallest C for which shape B0 exists (`cb_sat.py`, `run_cb.sh`, 60 s per instance; `out/cb_runs.txt`).**
- c_B(7) = 5 exactly. C = 4 is UNSAT here (2.4 s, uncertified); c1 certified it with LRAT/DRAT.
- 4 ≤ c_B(11) ≤ 5 and 4 ≤ c_B(13) ≤ 5: C = 4 timed out.
- c_B(17) ≤ 6: C = 4, 5 timed out.
- c_B(19) ≤ 7: C = 4..6 timed out.
- p = 23: no answer for C ≤ 7 within 60 s.
- |T| = C for the witnesses at p = 11..19 (the solver fills ℓ∞ with slope points); |T| = 1 at p = 7 (corrected
  after review).
- The rising upper bounds are a measure of solver difficulty at this time limit, not a lower bound on c_B.

**(iii) Splittings of the prime witnesses (`splits.py`, exact via Lemma 3 and GF(2) consistency;
`out/splits.txt`; validated against brute force on q = 9).**

| set | slopes bijective for some splitting | max \|D_f\| over all splittings | 2-regular slopes (D_f ∩ D_g ≠ ∅ possible) |
|---|---|---|---|
| p = 7, C = 5 | 4 | **1** | 0 |
| p = 11, C = 5 | 2 | **1** | 0 |
| p = 13, C = 5 | 5 | **1** | 0 |
| p = 17, C = 6 | 1 | **1** | 0 |
| p = 19, C = 7 | 2 | **1** | 0 |
| q = 9 (c1 family, C = 4) | 8 | **5** (brute force: 5) | 2 (slopes 3, 7) |

- At the primes, no splitting has two bijective slopes, and D_f ∩ D_g = ∅ always. Lemma 3(d) allows 2-regular slopes,
  but the witnesses have none.
- The q = 9 set realises (q + 1)/2 bijective slopes: the char-3 structure is visible here as well.

## 3. Attempted proof of DLT, and the c_B step

**DLT.**
- Rédei for the permutations f − m·id gives Lemma 2: for each m ∈ D_f, σ_j(m) = 0.
- With k vanishing points this kills σ_j only for j < k. All resulting information is about degree ≤ p − 1 − k, so
  it is linear in p.
- Weil/Stepanov needs an algebraic f, and there it gives Cohen's N = 1 for bounded degree. A general f with
  cap ≤ C has no algebraic structure that I could find.
- (i-d) suggests that for p beyond the random regime every cap-C function is structured. But "structured" is
  exactly the unknown "bounded loads ⇒ intermediate-scale structure" step of waves 30–33.
- **DLT: not proved, not refuted. Plausible only with char > C.**

**From DLT to c_B(p) → ∞: the gap, stated exactly.**
- By Lemma 3(a), for every m ∉ T the sets Z_m(f) and Z_m(g) are disjoint.
- DLT adds only that they are nonempty for m ∉ D_f ∪ D_g. That set of slopes has size ≤ 2N_C, and in the
  witnesses it has size ≤ 1 + 1.
- The missing lemma:
  > **(TG_K)** For all C and K there is p1(C, K) such that, for p ≥ p1, there are no f, g: F_p → F_p with
  > f ≠ g pointwise and all non-vertical loads of G_f ∪ G_g ≤ C, for which Γ_m has no isolated vertex for all but
  > K slopes m.
- Corrected after review (T-slopes get +1 load): TG(C, K = C) ⇒ c_B(p) > C, and c_B(p) > max(C + 1, K) ⇒
  TG(C, K) (take T = the exceptional slopes). So the *family* {TG(C, K)}_{C,K} ⇔ c_B → ∞. DLT only lets one add
  the hypothesis "Z_m(f), Z_m(g) ≠ ∅", and only off 2N_C slopes, which can be absorbed by enlarging K.
- So DLT ⇒ (c_B → ∞) needs the TG family, which is equivalent to the conclusion (up to C ↦ C + 1). **The reduction is
  vacuous: DLT is not the binding constraint.** The data back this up: max |D_f| = 1 already on the prime
  witnesses, and they exist anyway.
- A genuine proof would need an input that "sees" all p − K graphs Γ_m together. Each Γ_m is a p-vertex, p-edge
  graph with no isolated vertex whose edges move linearly in m: edge x is {u(x) − mx ± δ(x)/2} with
  u = (f + g)/2 and δ = g − f.
- Heuristic: in the first-moment model, the probability that Γ_m has no isolated vertex is ≈ exp(−p e^{−2}). Over p
  slopes this beats the p^{2p} choices of (f, g) once p ≳ 70, whatever the cap. So TG_K is "true at random". The
  only known counterexamples are structured (char 3), and no prime-field structure theorem is available.

## 4. Verdict

- **Solid:** Lemmas 1, 2 (hypothesis C ≤ char) and 3(a), (b), (d), and the corrected 3(c). Cohen's theorem gives DLT for bounded degree, and the exhaustive check (d ≤ 6, p ≤ 101)
  agrees. The SAT maxima are in the table of (i-b): exact for p = 11, 13 (UNSATs reproduced independently by the
  review), lower bounds for p ≥ 17. c_B(7) = 5. Over all splittings,
  max |D_f| = 1 and D_f ∩ D_g = ∅ on every prime witness, against 5 and {3, 7} at q = 9.
- **Heuristic:** the random-regime model, which explains all the small-p data and shows that p ≤ 101 cannot decide DLT.
- **Refuted:** the "determined" reading of DLT; the brief's step (4) ("sum = 0", mod-3 contradiction).
- **Gap:** the family TG(C, K), which is equivalent to the target for shape B. DLT does not reduce it, and Lemma 2
  cannot prove DLT (it holds at char = C).
- Compute: about 40 CPU-min. A stray 200 s SAT job overlapped other runs for about 3 minutes, so briefly more
  than one core was in use.

## 5. TRIED_LOG entry draft

- **ID:** W34-c3_direction_load_tradeoff
- **Idea:** For the two-graph shape S = G_f ∪ G_g ∪ T, bound the bijective slopes (undetermined directions) of
  each cap-C graph by a constant (conjecture DLT(C)). Then try to derive c_B(p) → ∞ from "Z_m(f), Z_m(g) disjoint
  and nonempty for almost all m".
- **Method & exact parameters:**
  - Exhaustive degree ≤ 6, p ≤ 101 (normalised up to affine equivalence).
  - SAT (CaDiCaL via pysat) for max |D_f| under cap ≤ C, C = 3..6, p = 11..23, 30 s per instance, plus p = 31 fixed
    D (126 s).
  - 6·10⁵ random functions and permutations at p = 31, 53, 101; simulated annealing, 24 runs at p = 31, 53, 101.
  - First-moment model.
  - Char-3/5/7 controls x³, x⁵, x⁷ at q = 9..243.
  - SAT for exact shape B0 at p = 7..23, C = 4..7, 60 s per instance.
  - Exact max |D_f| over all splittings via the graphs Γ_m and GF(2) consistency, brute-force validated at q = 9.
- **Outcome:**
  - Solid: bijective = undetermined (the "determined" reading is false: x²). Lemma 1 (k(C−1) ≤ (C−2)p + 1).
    Lemma 2 (Rédei moments, a variant of W31-bbm-arcs L2: ≥ k + 1 non-tangent lines in every determined direction;
    needs only C ≤ char, so it holds at char = C where DLT fails).
    Lemma 3 (blocking ⇔ Γ_m has no isolated vertex; bijective for some splitting ⇔ Γ_m unicyclic; m ∈ D_f ∩ D_g ⇒
    2-regular, and 2-regular ⇔ common bijective slope for some complementary pair of splittings, not for the fixed
    labelling; #2-regular ≤ 2 for C = 4; C = 3 impossible for p ≥ 5).
  - Low degree: max |D_f| ≤ 1 for p ≥ 17 (Cohen / Chowla–Zassenhaus).
  - SAT maxima of k (exact for p = 11, 13; lower bounds for p ≥ 17): 1–4 at p ≤ 23. k = 4 is reached by LS at
    p = 11 (C = 6) and by non-LS functions at p = 23 (C = 5, 6; LS at p = 23 has k = 10 and cap 12).
    UNSAT at k = 2 for p = 11, C = 3; at k = 3 for p = 11, 13, C = 4 and p = 13, C = 3; at k = 4 for p = 11, 13,
    C = 5 and p = 13, C = 6; at k = 5 for p = 11, C = 6 (all reproduced independently by the review).
  - Partial repeat of W26-construct-redei (same N_B(p) computation, agreeing values, extended here); executes the
    W31-directions untried variant.
  - The data are of the same order as the random-regime model (k* = 2–4 for p ≤ 101; heuristic, per-cell mismatch
    at p = 11). That regime ends at p ≈ 233 / 1759 / 14431 /
    1.3·10⁵ for C = 3..6, so KILL and SUCCESS are both undecidable at p ≤ 101.
  - DLT fails for char ≤ C (x³ at 3^r: (q + 1)/2 slopes; x⁵ at q = 25: 19).
  - c_B(7) = 5; 4 ≤ c_B(11), c_B(13) ≤ 5; c_B(17) ≤ 6; c_B(19) ≤ 7; p = 23 undecided at C ≤ 7 within 60 s.
  - Prime witnesses: max |D_f| over all splittings = 1, and D_f ∩ D_g = ∅. At q = 9: 5 and {3, 7}.
  - Step (4) of the proposal refuted (Σ (4 − x)(x − 1) = 4p over non-vertical lines, exactly 2p defect lines).
  - Gap: (TG_K) "two cap-C graphs cannot block all lines in all but K directions for p ≥ p1(C, K)". The family
    {TG(C, K)} is equivalent to c_B → ∞ (up to C ↦ C + 1), so DLT ⇒ c_B → ∞ is a vacuous reduction.
  - ROUTE TO PROOF: no.
- **Untried variants:**
  - Test the random-regime prediction directly: at p ≈ 300–2000, can SAT find cap-3 or cap-4 functions that are
    not low-degree polynomials? If none exist, "bounded cap ⇒ algebraic" becomes a precise, testable conjecture.
  - DLT stated for char > C over F_{p^h}, with p > C; test at q = 25 (C = 3, 4) and q = 49.
  - Joint statements on the family {Γ_m}: the edges move linearly in m. Pencil/Rédei over the pair (u, δ) instead
    of over f and g separately.
  - Longer SAT runs for c_B(11), c_B(13) at C = 4 (c1 cubes).
