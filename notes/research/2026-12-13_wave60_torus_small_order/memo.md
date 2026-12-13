# Wave 60, torus subgroups of small order: completed sums, the planted-line barrier, one-sided certificates

Status: research memo, reviewed (review.md; required edits 1–10 in the errata section below); Theorem P (cap-free two-sided moment bounds fail for |H| ≲ p^{(j−2)/(j−1)}) is a solid barrier and an explicit set-level witness of W59 deepen2 §4.1/§4.5; the "needed one-sided pattern" holds only for certificates using moments j ≤ j0; (U3)/(L4) have no mechanism. Not a route to proof. Cites AGY (arXiv:2510.15332, DCC 94 (2026) 217).

## Errata after review.md (authoritative where they differ from the text below)

1. **"Needed pattern" (§0 O5, §3.2, Corollary O, O-cor, answer to the brief, §8, TRIED_LOG draft).** The statements
   "the needed pattern is upper-on-odd" and "planting blocks a cap-free proof only at |H| ≲ p^{1/2} (C ≤ 7),
   p^{3/4}, p^{5/6}; never at C = 4" hold only for certificates using moments j ≤ j0 (more generally j ≤ C). Since
   (L)_{C+1} ≡ 0 on {1..C}, a single lower bound M_{C+1} ≥ cμ^{C+1} (any c > 0) excludes (1..C)-sets for every C,
   with no upper bound, and planting never blocks it; it needs t ≥ C+1 and is a quantitative restatement of the
   target (no new route). "C = 4 is special (planting-free)" is dropped in that sense.
2. **P1 / §2 table / §9.** "Exact threshold" → "sufficient condition; threshold exponent (j−2)/(j−1), matching the
   conditional SR_j window"; the planted deviation starts near e^{j−1} ≈ ηn. "SR_j is optimal" means only that SR_j's
   error term equals the planted deviation. Credit: `../2026-12-13_wave59_s1_torus_invariant/deepen2.md` §4.1 (Prop. L,
   Fourier bound attained by single-class profiles) and §4.5 ("SR must fail once e^{j−1} ≫ p^{1+2δ}") already contain
   the Fourier-side and integer-count forms; Theorem P is the explicit set-level witness.
3. **q = 27 witness (§7, §8, lead summary).** The q = 27 cap-4 sets have M_4/μ⁴ = 7.385/13.675 = 0.540 > 1/2, so they
   do not refute (L4) with small η (only with η ≳ 0.04, together with O4's O(q^{−1/2}) term). The correct q = 27
   witnesses against (L4) are invariant whole-curve pairs, e.g. (2,5), e = 1, μ = 2: M_4/μ⁴ ≈ 0.29–0.35.
4. **§3.1 O4.** "Triangle off S" is impossible for a blocking set; read "any triangle (the ≤ 12 side points affect
   O(q) lines)". At q = 27 the O(q^{−1/2}) term is visible: M_4/μ⁴ = 0.540 instead of 1/2.
5. **Planted data (§0 D, §5.1, §5.2).** "Match the prediction" → "exceed the proven bound; the heuristic prediction
   μ^j + m(k)_j/n² is off by up to ~35% when e^{j−1} ≈ n" (p = 1009, e = 16: 5.76 vs 4.34). At q = 9 and 27 the value
   equals the P bound exactly, because S_0 lies on m = 2 lines.
6. **§4.** (a) p·T → n·T (the free torus has order n = p − 1); "solid" only for the multiplicative completion of
   W59 deepen §3, not as a classification of all completed sums. (b) Retitle "Parseval + data (deepen2 §4.5)"; no
   Katz input is used. (d) The Corvaja–Zannier/Stepanov-type bound is solid only conditional on the cited bounds and
   on G having no component that is a translate of a subtorus (not checked).
7. **O-cor / W.** "(U3) not blocked by planting" → "not blocked by single-line planting" (multi-line incidence
   plantings not analysed).
8. **§0, O-cor, summary.** Add t ≥ 4 wherever "C = 4: no barrier / (L4) alone" appears (whole orbit curves of width
   t ≤ 3 have M_4 = 0).
9. **§5.3.** The greedy deficit trend (p^{−0.45}) is confounded with search effort (about 20 accepted moves of 800) and
   carries no evidential weight.
10. **Structure.** There is no §6: the "§6.3" reference in §4 is dangling. The q = 9/27 data are in §5.2 (not §7).
    `out/lp_patterns.txt` stops at C = 8 and `out/planted.txt` is truncated; the C = 8..14 results are in
    `out/lp_alternating.txt`, the q = 9/27 data in `out/planted_small.txt`. The C = 11..14 margins are 0.0 on the grid
    (degenerate floating LP); those rows rest on the existing exact j0 certificate, not on this scan.

Date: 13 December 2026. Directory: `notes/research/2026-12-13_wave60_torus_small_order/`. TRIED_LOG id:
**W60-torus-small**. Scripts in `scripts/` (run from that directory), outputs in `out/`. Compute: about 30 minutes
on one core at nice 19 in total.

Scope: point sets of PG(2,p), p prime, invariant under H = H_{s,t}^{(e)} = {diag(a^s, a^t, 1) : a ∈ D_e}
(D_e = (F_p^*)^e, |H| = m = n/e, n = p − 1), in the window not covered by Theorem B / B♭ of W59-S1-torus, i.e.
|H| ≤ p^{1−1/(2j0−2)} (p^{5/6} at C ≤ 7), and in particular |H| ≈ p^{1/2+ε}. **Restricted-class results and
barriers only. Nothing here bounds c(PG(2,p)) for general sets.**

Labels: **solid** = complete proof here (outside inputs quoted with a reference); **solid (numerical scan)** = a
floating-point LP scan on a fine grid, not an exact certificate; **sketch**; **heuristic**; **data**; **refuted**.

Read for this note: OVERVIEW.md; BARRIERS_INDEX.md (W29 Conjecture J literature row, W30 Stepanov row, W38, W43);
TRIED_LOG ToC; wave-59 `plan.md`; the S1-torus directory (memo.md, deepen.md, deepen2.md and the three reviews); the
S1-almost-invariant memo (one-sided stability S1); the sibling wave-60 note `2026-12-13_wave60_torus_narrow/`;
Asgarli–Ghioca–Yip, arXiv:2510.15332, Des. Codes Cryptogr. 94 (2026) 217 ("AGY"), Thms 1.2, 1.3, 1.4, 3.1 as
recorded in `novelty_log.md` and in deepen2.md §1.

Notation as in deepen.md / deepen2.md. Torus points: off the triangle xyz = 0. Generic line: y = αx + β, αβ ≠ 0
(n² of them). For an H-invariant set S_0 of torus points, μ = |S_0|/n and M_j = n^{−2} Σ_{generic ℓ} (|ℓ ∩ S_0|)_j.
Curves C_κ (κ ∈ F_p^*) = H_{s,t}-orbits; the profile of S_0 is B_κ ⊂ Z_e = F_p^*/D_e, β_κ = |B_κ|/e. A
**cap-free** moment statement is one of the form "every H-invariant S_0 (no condition on the loads) has
|M_j − μ^j| ≤ η μ^j + o(1)"; Theorems B, B♭ and Proposition SR ⇒ B½ of W59-S1-torus are cap-free.

## 0. Results

| # | statement | label | regime | relation to AGY / repo |
|---|---|---|---|---|
| P | **Planted-line barrier.** For every prime power q, coprime 1 ≤ s < t, e \| q − 1 and 1 ≤ k ≤ (q−2)/t there is an H_{s,t}^{(e)}-invariant set S_0 of torus points with μ = k/e and M_j ≥ μ^j · (e^{j−1}/n) · (k)_j/k^j for every j; adding these k orbits to any invariant set raises M_j by ≥ m(k)_j/n² | **solid** (elementary) | every e, every t | not found in the repo / literature read; AGY: not applicable (sets on ≍ e·μ → ∞ curves) |
| P1 | **Exact threshold for cap-free two-sided moments.** A cap-free statement \|M_j − μ^j\| ≤ ημ^j (all invariant S_0 with μ ≤ C) is false once e^{j−1} ≥ (1 + 3η) n and e ≥ e0(j, η): i.e. for \|H\| ≤ p^{(j−2)/(j−1)} (up to constants). j = 3: \|H\| ≤ p^{1/2}; **j = 4: \|H\| ≤ p^{2/3}**; j = 6: p^{4/5}; j = 8: p^{6/7} | **solid** | the window of the brief | shows Hypothesis SR_j (deepen2 §4.5) is **optimal**: its conditional window e ≤ p^{1/(j−1)−δ} is exactly the planted threshold |
| P2 | **Sparse planting.** If e^{j−1}/n → ∞, a Hamming-negligible invariant addition (o(n) points, μ changes by o(1)) raises M_j by any prescribed constant | **solid** | \|H\| = o(p^{(j−2)/(j−1)}) | Hamming-robust forms (R*, R*♭) of the moment theorem are equally capped |
| O4 | **C = 4 needs only a lower bound.** Every (1..4)-set (any plane of order q) has generic-load law within O(1/q) of (2/3)δ₁ + (1/3)δ₄ and μ = 2 + O(q^{−1/2}), using M_1, M_2 only (no invariance); hence M_4 ≤ μ^4/2 + O(q^{−1/2}). So an invariant class is free of (1..4)-sets as soon as M_4 ≥ (1/2 + η)μ^4 | **solid** (line-count identity, a Bhatia–Davis bound; the law statement refines Prop. 3M of deepen.md §6.2, which used j ≤ 3; the counting is the repo's W34-c1 / W1-A05 identity) | all q | planting only raises M_4, so **no planting barrier at C = 4** |
| O5 | **C = 5, 6, 7 need exactly M_3 ≤ (1+η)μ³ and M_4 ≥ (1−η)μ⁴** (with M_1, M_2): this pattern is infeasible on {1..C} (margins η = 0.05, 0.02, 0.005); dropping either bound, or using any other sign pattern of M_3, M_4, leaves feasible laws. C = 8..11: alternating pattern M_3 ≤, M_4 ≥, M_5 ≤, M_6 ≥ (both top bounds needed); C = 12..14: alternating up to M_8 (§3.2) | **solid (numerical scan)** | — | refines the j0 certificate of memo §4 (two-sided) |
| O-cor | **Planting thresholds for the patterns actually needed:** the top upper-bounded moment is j0 − 1, so planting blocks a cap-free proof only for e^{j0−2} ≳ n: **\|H\| ≲ p^{1/2} for C ≤ 7** (not p^{2/3}), p^{3/4} for C = 8..11, p^{5/6} for C = 12..14; for C = 4 never | **solid** given O4/O5 | — | the target window for C ≤ 7 is p^{1/2} ≤ \|H\| ≤ p^{5/6} |
| CS | **What completed sums give.** (a) Weil on X_{c⃗} = Deligne on the j-fold product after the free torus action: pointwise \|T(c⃗,m⃗)\| ≤ (j+4)t^j√p, the Theorem B window; (b) per twist this is sharp up to the rank (Katz: T/√p behaves as a trace of a unitary matrix, rms ≈ √p, measured); any gain must be cancellation **across** the e^{j−1} twists (SR), capped by P1; (c) BGK-type power savings p^{−δ(ε)} on subgroup sums do not reach the relative precision needed (main terms m^j/p^{j−2}); (d) Stepanov-type upper bounds (Garcia–Voloch, Heath-Brown–Konyagin, Corvaja–Zannier, Shkredov) give M_3 ≤ K μ³ (e⁴/n)^{1/3}, i.e. O(μ³) only for \|H\| ≥ p^{3/4}, the Weil window, and never (1 + η)μ³ | (a), (d) **solid**; (b) **data + sketch**; (c) **sketch** | — | literature dead-end for the Singer analogue already in W29 (BARRIERS_INDEX row "Conjecture J") |
| W | **The window \|H\| ≈ p^{1/2+ε}.** Two-sided M_4: impossible cap-free (planting deviation factor ≍ p^{1/2−3ε}). Two-sided M_3: not blocked by planting, but per curve triple the expected count is p^{2ε}, an asymptotic of the type "#(D ∩ (1 − D)) ~ m²/p", open below p^{3/4} in the literature read; only an average over curve triples could work. Lower bound on M_4: no barrier found | **solid** (first), **heuristic** (second: comparison, no reduction proved; third: data only) | — | — |
| D | Data: planted sets match the prediction M_j ≈ μ^j + m(k)_j/n² (p = 1009, 2017, 4001; q = 9, 27); random invariant sets are Poisson within 5% up to j = 4; greedy minimisation of M_4 over invariant sets (p = 241, 1009, 4001): see §5.3 | **data** | — | — |

**Answer to the brief.** No completed-sum technique can bring the two-sided moment error below μ^j at |H| ≈ p^{1/2+ε}
for j = 4: Theorem P gives an explicit H-invariant set (the H-saturation of 2e points on one generic line) whose
fourth moment is ≍ p^{1/2−3ε}μ⁴. The exact cap-free threshold at order j is |H| = p^{(j−2)/(j−1)}, attained (only)
conditionally by Hypothesis SR_j. No new unconditional exponent is reached here: the unconditional window stays at
B / B♭ (|H| ≥ p^{5/6}, or p^{2/3}, p^{1/2} for filled profiles). What changes is the target: for C ≤ 7 the
certificate needs only an **upper** bound on M_3 and a **lower** bound on M_4 (O5), and planting obstructs only the
upper bound, at |H| ≈ p^{1/2}. For C = 4 a lower bound on M_4 with slack 1/2 suffices (O4), and planting does not
obstruct it at all.

## 1. Prior work, and what AGY already covers

- **AGY** (re-read through `novelty_log.md` and deepen2.md §1, which quotes the v2 text): Thm 1.2 (q odd, fewer than
  c₀ log q geometrically irreducible conics do not block), Thm 1.3 (char p > d: boundedly many curves of degrees in
  {2..d} do not block for q large), Thm 3.1 (reflexive components of degree ≥ 2, bounded total degree: not
  blocking), Thm 1.4 (≍ c_d log q curves of degree d can block). AGY contains no torus, subgroup, invariance or
  moment statements.
- An H_{s,t}^{(e)}-invariant set with μ ≤ C lies on ≤ eμ curves y^s = κx^t of degree t. With e and t bounded this is
  AGY's class, and nothing here is claimed for it. Everything below concerns e → ∞ (|H| ≤ p^{5/6}, so e ≥ p^{1/6}):
  the number of curves met is unbounded and the sets are outside AGY's statements.
- Theorem P is a statement **about moments of invariant sets**, not about blocking; it has no counterpart in AGY.
  The planted sets have unbounded loads (≥ k on m lines), so they say nothing about AGY's blocking question either.
- Repo inputs: Theorem B, B♭, Lemma C, Proposition L, the exact formula and Hypothesis SR (deepen.md §3,
  deepen2.md §4; reviewed CONFIRMED); the j0 certificate (memo §4); Prop. 3M (deepen.md §6.2); the line-count
  identity of W34-c1 / W1-A05 (via BARRIERS_INDEX rows 144, 96).

## 2. Theorem P (planted-line barrier) — solid

**Theorem P.** Let q be a prime power, n = q − 1, 1 ≤ s < t coprime, e | n, H = H_{s,t}^{(e)}, m = |H| = n/e.
Let ℓ0 be a generic line and X ⊂ ℓ0 a set of k torus points lying in pairwise distinct H-orbits. Put S_0 = H·X.
Then |S_0| = km, μ = k/e, and for every j ≥ 1

  M_j(S_0) ≥ m (k)_j / n²,  i.e.  M_j(S_0)/μ^j ≥ (e^{j−1}/n) · (k)_j/k^j.

Moreover, for every H-invariant set S_1 of torus points disjoint from S_0, M_j(S_1 ∪ S_0) ≥ M_j(S_1) + m(k)_j/n².
Such X exists for every k ≤ (q − 2)/t.

*Proof.* (i) H acts freely on torus points: diag(a^s, a^t) fixes (x, y) iff a^s = a^t = 1 iff a = 1
(gcd(s,t) = 1). So |S_0| = km. (ii) H acts freely on generic lines: λ ∈ H maps y = αx + β to
y = λ^{t−s}αx + λ^tβ, and λ^{t−s} = λ^t = 1 forces λ = 1 (gcd(t − s, t) = 1); images of generic lines are generic.
So the m lines hℓ0 (h ∈ H) are distinct generic lines, and hℓ0 ⊃ hX has load ≥ k. Since (L)_j ≥ 0 for every
integer L ≥ 0 and (·)_j is increasing on integers ≥ j − 1, Σ_{generic ℓ}(L)_j ≥ m(k)_j. (iii) For integers
a, b ≥ 0, (a + b)_j ≥ (a)_j + (b)_j (ordered j-tuples of distinct elements of a disjoint union include those lying
inside one part); apply on every line. (iv) ℓ0 has q − 2 torus points; each H-orbit lies on one curve C_κ, which
meets ℓ0 in at most t points (the roots of κ^v a^t − ακ^u a^s − β); so the torus points of ℓ0 meet at least
(q − 2)/t distinct orbits. ∎

**Corollary P1 (threshold for cap-free two-sided statements).** Fix j ≥ 3 and η ∈ (0, 1). If
e^{j−1} ≥ (1 + 3η)n and e ≥ e0(j, η), then for k = ⌊μe⌋ (any fixed μ ∈ [1, C] with k ≤ (q−2)/t) the set S_0 of
Theorem P has M_j(S_0) ≥ (1 + η)μ_0^j, μ_0 = k/e. Hence a cap-free bound |M_j − μ^j| ≤ ημ^j cannot hold for all
H-invariant sets once |H| = n/e ≤ n^{(j−2)/(j−1)}(1 + 3η)^{−1/(j−1)}.

*Proof.* (k)_j/k^j = Π_{i<j}(1 − i/k) ≥ 1 − j(j−1)/(2k). With e^{j−1}/n ≥ 1 + 3η, Theorem P gives
M_j/μ_0^j ≥ (1 + 3η)(1 − j(j−1)/(2k)) ≥ 1 + η as soon as j(j−1)/(2k) ≤ 2η/(1 + 3η), i.e. k ≥ j²(1 + 3η)/(4η);
k = ⌊μe⌋ ≥ e − 1, so e ≥ e0(j, η) suffices. ∎

| j | needed by | cap-free two-sided impossible for | SR_j window (deepen2 §4.5, conditional) | Theorem B window (unconditional, t bounded) |
|---|---|---|---|---|
| 3 | all C ≥ 4 (through j0) | \|H\| ≲ p^{1/2} | \|H\| ≥ p^{1/2+δ} | \|H\| ≥ p^{3/4+ε} |
| 4 | C ≤ 7 | **\|H\| ≲ p^{2/3}** | \|H\| ≥ p^{2/3+δ} | \|H\| ≥ p^{5/6+ε} |
| 6 | 8 ≤ C ≤ 11 | \|H\| ≲ p^{4/5} | \|H\| ≥ p^{4/5+δ} | \|H\| ≥ p^{9/10+ε} |
| 8 | 12 ≤ C ≤ 14 | \|H\| ≲ p^{6/7} | \|H\| ≥ p^{6/7+δ} | \|H\| ≥ p^{13/14+ε} |

So **Hypothesis SR_j is the optimal cap-free statement**: its window ends exactly where Theorem P starts, and the
second error term e^{j−1}p^{δ−1} of Proposition SR ⇒ B½ is the planted deviation itself. In the brief's window
|H| ≈ p^{1/2+ε}: the planted deviation of M_4 is e³/n ≈ p^{1/2−3ε} times μ⁴.

**Corollary P2 (sparse planting).** Let S_1 be any H-invariant set with μ_1 ≤ C, and λ > 0. Add the planted orbits
with k = ⌈λ(en)^{1/j}⌉. Then M_j increases by ≥ λ^j(1 − o(1)), while μ increases by k/e = λ(n/e^{j−1})^{1/j}(1 + o(1))
and the Hamming distance is km = λn(n/e^{j−1})^{1/j}(1+o(1)). If e^{j−1}/n → ∞, both are o(1), resp. o(n). ∎
So the Hamming-robust Theorem R* (and R*♭) cannot be extended below the same threshold in cap-free form; the
H-invariant rounding A of Lemma R inherits the problem.

**Remarks.** (1) Consistency: Theorem B's error 5(j+4)t^je^{j−1}μ^jp^{−1/2} exceeds the planted deviation
e^{j−1}μ^j/n by ≍ √p; Proposition L of deepen2 (W_j attains e^{j−1}μ^j for single-class profiles) is the
Fourier-side shadow of P. (2) The planted sets have max load ≥ k = μe → ∞; they are not (1..C)-sets. P is a
barrier for **cap-free** methods only: character-sum completions (Weil, Deligne, Katz) never see the cap, so they
are cap-free. (3) For every width t, including t ≥ j: the barrier is not a small-width effect.

## 3. Why the cap is the only way past P: the needed sign pattern

### 3.1 C = 4 (solid)

**Lemma O4.** Let S be a (1..4)-set in a projective plane of order q (all line loads in {1, 2, 3, 4}), s = |S|,
t_k = number of lines of load k. Then
  2(t_2 + t_3) + (s − 2q − 2)² = 4q + s.
Hence t_2 + t_3 ≤ (4q + s)/2 ≤ 3q + O(√q) and s = 2q + O(√q). In particular, for the generic lines of a triangle
off S (or of any triangle), the load law is within O(1/q) of (2/3)δ₁ + (1/3)δ₄, μ = 2 + O(q^{−1/2}), and
M_4 = 8 + O(q^{−1/2}) = μ^4/2 + O(q^{−1/2}).

*Proof.* Over all N = q² + q + 1 lines, Σ L = s(q + 1) and Σ L(L − 1) = s(s − 1). For L ∈ {1..4},
(L − 1)(4 − L) ∈ {0, 2, 2, 0}. So 2(t_2 + t_3) = Σ(L−1)(4−L) = −Σ L(L−1) + 4Σ L − 4N
= −s² + s + 4s(q+1) − 4(q² + q + 1) = 4q + s − (s − 2q − 2)². Both terms on the left are ≥ 0, so
|s − 2q − 2| ≤ √(4q + s) and t_2 + t_3 ≤ (4q + s)/2. Let ν_k = t_k/N. Then ν_2 + ν_3 = O(1/q),
Σ_k kν_k = s(q+1)/N = 2 + O(q^{−1/2}), hence ν_1 + ν_4 = 1 − O(1/q) and ν_1 + 4ν_4 = 2 + O(q^{−1/2}), so
ν_4 = 1/3 + O(q^{−1/2}). The generic lines of a triangle are all but ≤ 3q + 3 lines, so their load law is the
same up to O(1/q); μ = 2 + O(q^{−1/2}) and M_4 = 24ν_4 + O(1/q) = 8 + O(q^{−1/2}). ∎

The identity is the repo's line-count identity (W34-c1, W1-A05 Lemma 0; BARRIERS_INDEX row 144 "deficit identity");
the consequence used here is new only in its use: **for C = 4 the moment method needs only M_4 ≥ (1/2 + η)μ⁴, a
one-sided lower bound with slack 1/2, and M_3 carries no information** (the forced law has M_3 = 8 = μ³ exactly).
Theorem P only raises M_4, so it is no obstruction. (Prop. 3M of deepen.md used three moments; two suffice.)

### 3.2 C = 5..14 (solid, numerical scan)

`scripts/lp_onesided.py`, `scripts/lp_patterns.py`, `scripts/lp_alternating.py` (outputs `out/lp_onesided.txt`,
`out/lp_patterns.txt`, `out/lp_alternating.txt`): for laws ν on {1..C} with m_1 = μ, m_2 = μ² (true for every
set up to O(1/p)) and one-sided bounds m_j ≥ (1−η)μ^j or m_j ≤ (1+η)μ^j, μ on a grid of step 2·10⁻³ (4·10⁻³ for
C ≥ 10) in [1, C], HiGHS LP.

| C | lower bounds only (j ≤ j0) | upper bounds only | needed pattern (least J) | margin η | drop top upper | drop top lower |
|---|---|---|---|---|---|---|
| 4 | **M_4 ≥ alone suffices** (max m_4/μ⁴ = 0.500 at μ = 2) | fails | M_4 ≥ | 0.2 | — | fails |
| 5 | fails (max min_j m_j/μ^j = 2.17) | fails (0.83) | M_3 ≤, M_4 ≥ | 0.05 | fails | fails |
| 6 | fails | fails | M_3 ≤, M_4 ≥ | 0.02 | fails | fails |
| 7 | fails | fails | M_3 ≤, M_4 ≥ | 0.005 | fails | fails |
| 8–10 | fails | fails | M_3 ≤, M_4 ≥, M_5 ≤, M_6 ≥ | 0.01, 0.001, 0.001 | fails | fails |
| 11 | fails | fails | same | infeasible at η = 0 only on the grid (repo margin 3.9·10⁻⁴) | fails | fails |
| 12–14 | fails | fails | alternating up to M_8 (M_7 ≤, M_8 ≥) | infeasible at η = 0 only on the grid (repo margins ≥ 3.9·10⁻⁴) | fails | fails |

All 3² − 1 = 8 sign patterns of (M_3, M_4) were tested for C = 4..7 (`out/lp_patterns.txt`): only (M_3 ≤, M_4 ≥)
works for C = 5, 6, 7. The alternation matches the cyclic-polytope facets used by the j0 certificate (memo §4):
the facet functional of the Poisson point has falling-factorial coefficients of alternating sign, so it needs upper
bounds on odd and lower bounds on even moments.

**Corollary O (where planting actually obstructs).** Planting raises every M_j, so it can violate only upper
bounds. With the patterns above, a cap-free proof of the certificate for C is blocked by P only when
e^{j−1} ≳ n for the largest odd j needed, j = j0 − 1: |H| ≲ p^{(j0−3)/(j0−2)}:
**p^{1/2} for C = 5..7**, p^{3/4} for C = 8..11, p^{5/6} for C = 12..14, and **never for C = 4**.
For C ≤ 7, the cap-free target in the brief's window is therefore: (U3) M_3 ≤ (1 + η)μ³ and (L4) M_4 ≥ (1 − η)μ⁴
for H-invariant sets with |H| ≥ p^{1/2+ε} (and (L4) alone, with slack 1/2, for C = 4).

### 3.3 Downward deviations: what H-invariance forbids (Lemma A solid, consequence heuristic)

Planting raises moments; the lower bound (L4) can only be broken by sets with too few collinear 4-tuples. Without
invariance such sets are easy: two conics have generic loads in {0, 2, 4} and M_4 = 6 < μ⁴/2 = 8 (μ = 2); the q = 27
cap-4 sets have M_4 = 7.385. Both are algebraic of bounded degree.

**Lemma A (solid).** Let H = H_{s,t}^{(e)}, m = |H|. (i) If m > td, every H-invariant irreducible plane curve of
degree ≤ d is a side of the triangle or an orbit curve y^s z^{t−s} = κx^t. (ii) Every H-invariant curve of degree
< m/t all of whose components are not sides or orbit curves is empty; more precisely, an H-invariant curve with
such a component Z of degree d has degree ≥ m/t.

*Proof.* (i) Let f(x, y) (affine, z = 1) define Z, irreducible of degree ≤ d, and ζ a generator of H acting by
(x, y) ↦ (ζ^s x, ζ^t y) with ζ of order m. Invariance gives f(ζ^s x, ζ^t y) = c f(x, y), so every monomial x^i y^j of f
has ζ^{si+tj} = c, i.e. si + tj ≡ r (mod m) for one r. Since 0 ≤ si + tj ≤ t(i + j) ≤ td < m, all these integers are
equal: f is weighted homogeneous for the weights (s, t). Over F̄_p, a weighted-homogeneous polynomial in two
variables with coprime weights is a monomial times a product of factors y^s − κx^t; irreducibility leaves x, y or
y^s − κx^t (and the line z = 0 at infinity). (ii) Let H_0 ≤ H be the stabiliser of Z, of index r; H_0 is the
subgroup H_{s,t}^{(er)} of order m/r. If m/r > td, (i) applied to H_0 makes Z an orbit curve or a side, excluded; so
r ≥ m/(td), and the H-orbit of Z consists of r distinct curves of degree d: total degree ≥ rd ≥ m/t. ∎

So for |H| → ∞ every H-invariant algebraic structure of bounded degree is a union of whole orbit curves and sides,
and whole orbit curves of degree t ≥ j have Poisson factorial moments up to order j (Theorem B at e = 1). The
bounded-degree downward examples (conics, the q = 27 two-curve sets with t ≥ char) are therefore excluded once
|H| > 2t and char > t. **Heuristic (not proved):** for t ≥ 4, p prime and |H| ≥ p^{1/2+ε}, every H-invariant set has
M_4 ≥ (1 − o(1))μ⁴ − o(1). Data in §5.3 (deficits shrinking like p^{−0.45} at |H| ≈ p^{3/4}) are consistent with this
but come from a weak (greedy) adversary.

## 4. What completed sums give in the window

Exact formula (deepen2 §4.5): M_j = (ne)^{−1} Σ_{c⃗} Σ_{d⃗ ∈ Z_e^{j−1}} N_{c⃗}(d⃗) R_{c⃗}(d⃗), with N ≥ 0 the
number of (H_{s,t}-orbits of) collinear tuples on the curves c⃗ with class differences d⃗, Σ_{d⃗}N = T_0 = p + O(t^j√p),
R ≥ 0 and Σ_{d⃗} R = e^jΠβ. Immediate consequence (solid): **M_j ≤ e^{j−1}μ^j max_{c⃗,d⃗} N_{c⃗}(d⃗)/n.**

**(a) Weil / Deligne on the product variety (solid, repo).** Completing the class conditions by the e^{j−1}
characters of Z_e^{j−1} gives the sums T(c⃗, m⃗) over the curve X_{c⃗}. Deligne on the "full product variety"
(j points, one on each curve, collinear, with class conditions) is the same computation one dimension up: the free
action of the 1-dimensional torus H_{s,t} on (line, tuple) pairs reduces it to X_{c⃗}, and the trace function is
constant on orbits, so the product variety gives p·T(c⃗,m⃗) and nothing more. Pointwise |T| ≤ (j+4)t^j√p gives
Theorem B: |H| ≥ p^{1−1/(2j−2)}.

**(b) Katz equidistribution (data + sketch).** For fixed c⃗ the family m⃗ ↦ T(c⃗,m⃗)/√p consists of traces of
Frobenius on rank-r lisse sheaves (r = 2g − 2 + N ≍ t^j). Their mean square over m⃗ is, by Parseval and the
dispersion data of deepen2 §4.5 ("disp" ≈ 1), Σ_{m⃗≠0}|T|² = e^{j−1}Σ_{d⃗}(N − T_0/e^{j−1})² ≈ e^{j−1}T_0, i.e.
rms |T| ≈ √p: the Weil constant (j+4)t^j is lost only by the rank, and no single twist is smaller than √p on
average. So a gain in e must come from cancellation **between** twists, i.e. from the phases χ̄(m⃗·d⃗) chosen by the
profile: this is SR, and Theorem P shows that the adversarial profile defeats it exactly at e^{j−1} ≍ n.
Mean-square (large sieve) bounds over m⃗ do not help for adversarial profiles: they bound Σ_{d⃗}|err(d⃗)|² (SR on
average over d⃗), while a single-class profile picks one d⃗ per curve sequence (deepen2 §4.4, confirmed by review).

**(c) Bourgain–Glibichuk–Konyagin (sketch).** BGK and its sparse-polynomial versions give
|Σ_{x∈D} ψ(f(x))| ≤ m p^{−δ(ε)} for m ≥ p^ε, with δ(ε) small. Used with additive completion of the j − 2 collinearity
equations, the main term is m^j/p^{j−2} and the error m^j p^{−δ}: useful only if δ > j − 2 ≥ 1, impossible. Used
after the multiplicative completion of (a), there is no subgroup sum left (the class conditions are already
characters of Z_e, and the remaining sums are over curves). BGK is designed to beat the trivial bound m by any
power; the moment problem needs relative precision p^{−(j−2)} (additive completion) or cancellation among e^{j−1}
complete sums (multiplicative completion). Neither is in its range.

**(d) Stepanov-type upper bounds (solid computation, cited bounds as recalled).** For j = 3, by H-invariance the
collinear triples on three orbits O_i = {P_i(a) : a ∈ b_iD} number m · #{(u, v) ∈ D² : G(u, v) = 0}, where
G(u,v) = det(P_1(b_1), P_2(b_2u), P_3(b_3v)) has the six monomials u^t, v^t, u^s, v^s, u^s v^t, u^t v^s. Bounds of
the form #{(u,v) ∈ D² : G = 0} ≤ K(deg G) m^{2/3} for m ≤ p^{3/4} (Garcia–Voloch 1988 and Heath-Brown–Konyagin 2000
for u + v = 1; Corvaja–Zannier, JEMS 2013, for curves that are not translates of subtori; Shkredov and Vyugin's
refinements; all as recalled, not re-checked here) give, with the inequality above (N ≤ K m^{2/3}),

  M_3 ≤ e² μ³ K m^{2/3} / n = K μ³ (e⁴/n)^{1/3}.

This is O(μ³) iff e ≤ n^{1/4}, i.e. |H| ≥ p^{3/4}, exactly the Weil window, and it is never (1 + η)μ³: the
expected count per pair of cosets is m²/p, and m^{2/3} ≥ m²/p precisely for m ≤ p^{3/4}. An asymptotic
#{(u,v) ∈ D²: G = 0} = m²/p + o(m²/p) for m = p^{1/2+ε} is of the type "|D ∩ (1 − D)| ~ m²/p", for which the
literature read gives only upper bounds below p^{3/4}. Only an average over the ≍ (eμ)³ curve triples could give
(U3), and the profile chooses one coset per curve.

**Summary of the window |H| ≈ p^{1/2+ε} (C ≤ 7).** Two-sided M_4: impossible cap-free (P). (U3): not blocked by P
(planted deviation of M_3 is e²/n ≈ p^{−2ε}·μ³ → 0), but per triple of orbits the expected count is p^{2ε} and the
completed-sum tools reach only |H| ≥ p^{3/4} (Weil and Stepanov alike); SR_3 would give it (SR_3 window
e ≤ p^{1/2−δ}). (L4): no tool gives a lower bound with the needed precision in this range, but no barrier either (§6.3).

## 5. Numerics

### 5.1 Planted versus random invariant sets (`scripts/planted.py`, `out/planted.txt`)

Own field code (`scripts/field.py`: prime fields; GF(9) = F_3[x]/(x² + 2x + 2), GF(27) = F_3[x]/(x³ + 2x + 1)).
Exact loads on all n² generic lines; μ = 2; "random" = 2e random distinct H-orbits, "planted" = H-saturation of 2e
points of one generic line; prediction μ^j + m(k)_j/n².

| p | (s,t) | e | m = \|H\| | random M_3/μ³, M_4/μ⁴ | planted M_3/μ³ | planted M_4/μ⁴ | predicted M_4/μ⁴ |
|---|---|---|---|---|---|---|---|
| 1009 | (1,4) | 8 | 126 | 0.988, 0.968 | 1.014 | 1.236 | 1.339 |
| 1009 | (1,4) | 16 | 63 | 0.999, 1.014 | 1.243 | 5.76 | 4.34 |
| 1009 | (1,4) | 36 | 28 | 0.980, 0.958 | 2.168 | 45.8 | 43.5 |
| 1009 | (1,4) | 112 | 9 | 0.990, 0.980 | 13.13 | 1382 | 1358 |
| 2017 | (1,4) | 32 | 63 | 0.996, 0.993 | 1.477 | 17.6 | 15.8 |
| 2017 | (1,4) | 126 | 16 | 0.998, 1.001 | 8.60 | 969 | 970 |
| 4001 | (1,4) | 16 | 250 | 0.998, 1.000 | 1.054 | 2.06 | 1.84 |
| 4001 | (1,4) | 40 | 100 | 0.994, 0.986 | 1.378 | 17.3 | 15.8 |
| 4001 | (1,4) | 160 | 25 | 0.997, 0.992 | 7.34 | 1031 | 1006 |
| 1009 | (2,5) | 24 | 42 | 0.992, 0.988 | 1.526 | 15.1 | 13.1 |

Reading: random invariant sets are Poisson to within 5% up to j = 4 at every e tested, including |H| = 9 ≈ p^{0.32}
(so Theorem B's pointwise bound is far from sharp on random profiles, as SR predicts); planted sets follow
μ^j + m(k)_j/n² (the remainder ≈ μ^j). At p = 4001, e = 40 (|H| = 100 ≈ p^{0.56}, the brief's window) the planted
M_4 is 17 times Poisson while M_3 is 1.38 times: the M_3 deviation e²/n = 0.4 is what Corollary O allows to vanish
as p → ∞ at |H| ≥ p^{1/2+ε}, the M_4 deviation e³/n = 16 is not.

### 5.2 q = 9 and q = 27 (`out/planted_small.txt`)

| q | (s,t) | e | m | kind | M_3/μ³ | M_4/μ⁴ | predicted M_4/μ⁴ |
|---|---|---|---|---|---|---|---|
| 27 | (1,4) | 13 | 2 | planted (k = 25) | 5.74 | 65.7 | 66.7 |
| 27 | (2,5) | 13 | 2 | planted (k = 25) | 5.74 | 65.7 | 66.7 |
| 9 | (1,4) | 4 | 2 | planted (k = 7) | 1.22 | 2.80 | 3.80 |
| 27 | (2,5) | 1 | 26 | random (two whole curves) | 0.66 | 0.29 | — |
| 27 | (1,4) | 1 | 26 | random (two whole curves) | 0.92 | 0.92 | — |

Theorem P holds in every characteristic (it is pure counting), and the planted prediction is met at q = 9, 27 (the
gap is the remainder, which is far from μ^j at these sizes). Random invariant sets at q = 9, 27 are not Poisson at
all (degree t ≥ char, wild covers; q too small): e.g. two whole curves y² = κx⁵ at q = 27 give M_4/μ⁴ = 0.29. This is
the failure of Lemma M1 at q = 3^r again, and it is a **downward** deviation, the direction that matters for (L4).

### 5.3 Greedy minimisation of M_4 over invariant sets (`scripts/adversary.py`, `out/adversary_*.txt`)

Greedy local search (replace one orbit by a random one, accept if Σ(L)_4 does not increase), μ = 2, (s,t) = (1,4),
start = random invariant set. A weak adversary: at m = 1 (no invariance) it reaches only 0.82 at p = 1009, while
two conics give 0.375; so the numbers below are upper bounds on min M_4/μ⁴, and only the trend is informative.

| p | e | m = \|H\| | log_p m | iterations | start M_4/μ⁴ | local min M_4/μ⁴ (M_3/μ³) | P(L = 0) |
|---|---|---|---|---|---|---|---|
| 241 | 240, 120, 60, 30, 16, 8, 4 | 1, 2, 4, 8, 15, 30, 60 | 0 … 0.75 | 20000 | 0.92–1.00 | 0.607, 0.572, 0.528, 0.513, 0.529, 0.516, 0.452 | 0.15–0.16 |
| 1009 | 1008, 252 | 1, 4 | 0, 0.20 | 20000 | 0.985, 0.980 | 0.819 (0.950), 0.770 (0.933) | 0.14 |
| 1009 | 16, 6 | 63, 168 | 0.60, 0.74 | 4000 | 0.957, 0.996 | 0.762 (0.930), 0.715 (0.915) | 0.14 |
| 241 | 4 | 60 | 0.75 | 800 | 0.919 | 0.566 (0.844) | 0.15 |
| 1009 | 6 | 168 | 0.74 | 800 | 0.996 | 0.773 (0.938) | 0.14 |
| 4001 | 8 | 500 | 0.75 | 800 | 0.982 | 0.874 (0.968) | 0.14 |

Reading (data): (1) at fixed p the greedy deficit does **not** shrink as |H| grows (fewer, larger orbits are
easier to move), so invariance alone gives no visible protection at these sizes; (2) at fixed exponent
log_p|H| ≈ 0.75 (inside the open window p^{1/2} < |H| < p^{5/6}) and fixed effort, the deficit 1 − M_4/μ⁴ is 0.43,
0.23, 0.13 for p = 241, 1009, 4001, i.e. it decays roughly like p^{−0.45}, as a fluctuation effect would. The local
minima have P(L = 0) ≈ 0.14 (Poisson(2): 0.135), so they are nowhere near (1..4)-sets. No downward barrier is found;
nothing is proved.

## 7. Where the argument stops at q = 27 (and q = 3^r)

- Lemma O4 holds in every plane: at q = 27 the known cap-4 sets (H_{1,3}, H_{1,5}, H_{2,5} two-curve sets, 55
  points) have generic law {1: 468, 4: 208} = (9/13, 4/13) → (2/3, 1/3) and M_4 = 7.385 ≈ μ⁴/2 (W59 data,
  recomputed in deepen2 review). So the single input "M_4 ≥ (1/2 + η)μ⁴ for invariant sets" must fail at q = 27.
  It does fail there because the invariance group of those sets has width t = 3 = char or t = 5 > char (wild,
  Lemma M1 fails), and its index is e = 1: the sets are whole curves of AGY's class with p ≤ d, where the S_t
  monodromy, hence the Poisson fourth moment, is lost. A proof of (L4) must use char > t and the prime field (no
  proper subfield), exactly as Theorem B does.
- Theorem P is characteristic-free and holds at q = 9, 27 (data in `out/planted_small.txt`): it is a barrier, not
  a proof step, so it needs no failure at q = 27.
- The LP patterns of §3 are statements about laws on {1..C}; they hold at every q.
- Step that fails at q = 27 in the chain: the S1 input (Theorem B, and any future (U3)/(L4) theorem) through Lemma
  M1 (tame, indecomposable cover, char > t), as for W59.

## 8. How this plugs into the chain

Chain (plan.md §1): S2 conjecture (bounded loads ⇒ Hamming-close to an invariant set for a member H of K) + S1
theorem (no set close to an H-invariant set has bounded loads) ⇒ c(PG(2,p)) → ∞. This note does not touch S2
(equivalent to NO_C, plan.md §1.2). For S1 it gives:
- the **limit of cap-free S1 theorems**: the torus part of K cannot be extended below |H| ≈ p^{(j0−2)/(j0−1)} by any
  two-sided moment theorem (P1), and the Hamming-robust form below the same threshold (P2);
- a **sharper target**: for C ≤ 7, K can be extended down to |H| ≈ p^{1/2} by one-sided theorems (U3) + (L4); for
  C = 4 down to any |H| → ∞ (t ≥ 4, p prime) by (L4) alone, with no planting obstruction (heuristic target, §3.3);
- the Hamming-robust form (R*, R*♭ via the rounding A of Lemma R) has to be redone for one-sided bounds: an upper
  bound on M_3 is not stable under adding o(n) points when e² ≫ n (Corollary P2 with j = 3), while a lower bound on
  M_4 of A passes to supersets of A by Theorem P(iii) only up to the change of μ; not done here.
Step that fails at q = 27: any proof of (L4) must fail there (the two-curve cap-4 sets have M_4 ≈ μ⁴/2), and the
failing input is Lemma M1 (tame S_t monodromy, char > t), as in Theorem B; Theorem P and the LP patterns hold at
q = 27 and are not proof steps. Nothing here is a proof of (U3) or (L4) in the window; route to proof: no.

## 9. Labels and novelty

- Theorem P, P1, P2: solid; not found in the repo / literature read (the repo has the Fourier-side statement,
  Proposition L, and the conditional SR; the explicit configuration and the exact threshold are new here).
- Lemma O4: solid; identity known in the repo (W34-c1, W1-A05); the consequence "C = 4 needs only a lower bound on
  M_4" is not found in the repo / literature read.
- O5 and Corollary O: solid (numerical scan); not found in the repo / literature read.
- CS (a), (d): solid as computations (the Stepanov-type bounds are cited as recalled); (b): data + sketch; (c): sketch.
- W: the per-triple asymptotic comparison with |D ∩ (1 − D)| is heuristic (no reduction proved).
- Greedy data: data.

## Files

- `scripts/field.py` — GF(p), GF(9), GF(27) arithmetic, generic-line loads, factorial moments, H-orbits.
- `scripts/planted.py` — Theorem P numerics (`python3 planted.py` for primes; `python3 planted.py small` for q = 9, 27).
- `scripts/lp_onesided.py`, `scripts/lp_patterns.py`, `scripts/lp_alternating.py` — one-sided LP scans.
- `scripts/adversary.py` — greedy minimisation of M_4 over invariant sets (`python3 adversary.py p iters e1,e2,...`).
- `out/` — outputs of the above (`out/planted.txt` holds the prime runs; its q = 27 tail was cut by an interrupted
  first run, the q = 9, 27 runs are in `out/planted_small.txt`; `out/lp_patterns.txt` stops after C = 8 by hand).

## AGY check (for novelty_log.md)

- AGY Thm 1.2 / 1.3 / 3.1 / 1.4 (arXiv:2510.15332 v2, DCC 94 (2026) 217): not blocking for boundedly many bounded-
  degree curves (char p > d, resp. reflexive components), not blocking for < c₀ log q conics (q odd), blocking with
  ≍ c_d log q curves. No torus, subgroup, invariance or moment statement in AGY (deepen2 §1, review_deepen2 row A).
- This note: (P) a statement about factorial moments of H_{s,t}^{(e)}-invariant sets with e^{j−1} ≳ q, i.e. sets
  spread over ≍ e·μ → ∞ curves; AGY has no moment statements and its blocking theorems need boundedly many curves.
  Planted sets have unbounded loads; they neither use nor contradict AGY. (O4) is invariance-free counting, not in
  AGY. (O5) is a statement about laws on {1..C}. No statement here is about a bounded union of bounded-degree curves.
- Wording: "not found in the repo / literature read".

## TRIED_LOG entry draft

```
### W60-torus-small — Torus-invariant sets of small order |H| <= p^{3/4}: completed sums, planted-line barrier, one-sided certificates
- **Wave / dir:** wave 60, notes/research/2026-12-13_wave60_torus_small_order
- **Direction:** NO (structured class, Strategy 1), barrier + reduction for the torus class below Theorem B's window
- **Method & exact parameters:** H = H_{s,t}^{(e)}, |H| = (p-1)/e <= p^{5/6}. Classification of completed sums
  (Weil/Deligne on X_c = product variety mod the free torus action; Katz per-twist sharpness; BGK; Stepanov-type
  bounds of Garcia-Voloch / Heath-Brown-Konyagin / Corvaja-Zannier / Shkredov via M_j <= e^{j-1} mu^j max N / n).
  Planted construction: H-saturation of k points of one generic line. LP scans (HiGHS, grid 2e-3) of one-sided
  moment patterns on {1..C}, C = 4..14. Line-count identity for (1..4)-sets. Lemma A (H-invariant curves of degree
  < m/t are orbit curves). Numerics: exact generic-line moments at p = 1009, 2017, 4001, q = 9, 27; greedy
  minimisation of M_4 over invariant sets at p = 241, 1009, 4001.
- **Outcome:** Solid: Theorem P, M_j(H.X) >= m (k)_j / n^2, so cap-free two-sided j-th moment theorems fail for
  e^{j-1} >= (1+3 eta) n: |H| <~ p^{(j-2)/(j-1)} (p^{2/3} at j = 4); SR_j is optimal; sparse planting kills
  Hamming-robust forms at the same threshold. Solid: every (1..4)-set has 2(t2+t3) + (s-2q-2)^2 = 4q + s, so the
  generic law is (2/3,1/3) + O(q^{-1/2}) and M_4 = mu^4/2 + O(q^{-1/2}); C = 4 needs only M_4 >= (1/2+eta) mu^4.
  Numerical scan: C = 5..7 need exactly M_3 <= and M_4 >= (margins 0.05, 0.02, 0.005), C = 8..14 the alternating
  pattern; so planting blocks cap-free proofs only at |H| <~ p^{1/2} (C <= 7), p^{3/4} (8..11), p^{5/6} (12..14),
  never at C = 4. Stepanov-type bounds give M_3 <= K mu^3 (e^4/n)^{1/3}: O(mu^3) only for |H| >= p^{3/4}. No new
  unconditional window. Data: planted moments match mu^j + m(k)_j/n^2 (e.g. p = 4001, |H| = 100: M_4 = 17.3 mu^4,
  M_3 = 1.38 mu^3); greedy M_4 deficit at |H| ~ p^{3/4}: 0.43, 0.23, 0.13 at p = 241, 1009, 4001.
- **Why it stopped:** in the window the per-(curve tuple, class tuple) expected counts are < 1 (j = 4) or p^{2 eps}
  (j = 3); completed sums are cap-free and per-twist sharp, so they need cancellation across twists, which the
  planted profile defeats; the remaining targets (U3) M_3 <= (1+eta) mu^3 and (L4) M_4 >= (1-eta) mu^4 at
  |H| >= p^{1/2+eps} have no available mechanism (U3 is of the type |D cap (1-D)| ~ m^2/p, open below p^{3/4}).
- **Untried variants:** prove (L4) (lower bound only, slack 1/2 at C = 4) by a positivity/second-moment argument
  using Lemma A; SR_3 on average over curve triples; grid sets D_e x D_e (invariant for every width, bounded mu
  only at |H| <~ p^{1/2}) as a test family for (U3); stronger adversaries (simulated annealing, SAT) for (L4).
```
