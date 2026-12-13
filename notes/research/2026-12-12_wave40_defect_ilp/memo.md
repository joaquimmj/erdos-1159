# Wave 40: the defect-tolerant Lemma T (Theorem A2) pushed to its limits (W40-defect-ilp)

Status: research memo, reviewed (review.md); reduction barrier, not a route to proof: A2* needs > 5p/9 + O(d0) aligned defect directions on one line at the C = 4 centre, A-incidence counts via one dual curve cannot go below |A|/C ≈ p/2 (Prop U, scope restricted in review), alignment is automatic only in characteristic dividing C−1, and variant 3 adds no new spectrum removal; review edits R1–R6 applied (R7 is a commit-time note).

Input: `2026-12-12_wave37_recombine/` (memo.md §2 Theorem A2, review.md corrections E1–E6), W32-target-cap4 (Lemma T*,
Cor T*, deepen data), W37-mine-blocking (Ball's t-fold bound, Result A), `results/counting/final_status_p17/p19.txt`.
BARRIERS_INDEX.md was read in full and TRIED_LOG.md searched (Lemma T, T*, cube direction, defect, Padé, Newton,
Rédei, Ball, Ball–Gács, Conj 2.5, final_status, open spectra). The four untried variants listed in W37-recombine are
done here: (1) cofactors in Φ + exact search, (2) centre-careful count, (3) Ball row + spectrum removals in the q = 17,
19 pipeline, (4) Ball–Gács Conj 2.5 for t = 4, 5 on the q = 27 x³ transversal. Three structural statements
(Props U, E, C3) explain why the outcome is negative.

Labels: **SOLID** (proved here, or exact computation), **SOLID mod X**, **DATA** (finite computation), **HEURISTIC**.
Scripts in `scripts/`, outputs in `data/`. Total compute about 25 CPU-minutes, one core, nice 19.

Inherited corrections (W37 review): E1 Prop A1 adds only 70 new sizes over 13 ≤ p ≤ 1009 (not 631); E2 Lemma Δ(ii) /
W17 exclude no sizes (no "s ≤ 2p" exclusion is used below); E3 spurious cofactor roots enter H with multiplicity k−1
(used in §2); E4 codeword weights 0.55–1.0·N; E5 the A2 ratio is 0.33 on q7_cap4 at the C = 4 centre; E6 q7_cap4 has
max I(f) = 3.

Notation (as in W37 §2.2). p prime unless said otherwise, S a (1..C)-set, k = C−1, ℓ a line with w = |S∩ℓ| ≥ 1,
V ∈ S∩ℓ, coordinates with ℓ = {z = 0}, V = (0,1,0), R_m = (1,m,0); A = S∖ℓ, |A| = p+e. For R_m ∉ S and c ∈ F_p,
n_m(c) = |A ∩ {y = mx+c}|. A direction m is *clean* if R_m ∉ S and n_m(c) ∈ [1,C] for all c. ε = (n−1) mod k,
E_m = ∏(X−c)^ε of degree d_m, μ = ((n−1)+(k−1)ε)/k, h = (e+(k−1)d0)/k. ψ_j(m) = Σ_c ε_m(c)c^j,
π_j(m) = Σ_c (n_m(c)−1)c^j. σ_m = number of secants (n ≥ 2) through R_m other than ℓ, a_m = e + σ_m = number of
A-points on them. For C = 4: d_m = v₂+2v₃ (counts through R_m, ℓ excluded).

---

## 0. Summary

| # | Item | Statement | Label |
|---|---|---|---|
| 1 | Theorem A2* (centre-careful A2, variant 2) | for any H of total degree h vanishing on the secants of the pencils of M' (cofactors allowed): \|M'\| ≤ max(h, h(\|A\|−h)/(ā−h)); for the A2 polynomial: \|M'\| ≤ h(p+e−h)/(e−ρ̄), ρ_m = Σ_c (μ_m(c)−1)₊ (= v₃(m) for C = 4). At the C = 4 centre: ≈ 5p/9 + O(d0) instead of 2p/3 + O(d0) | SOLID |
| 2 | Prop U (universal ceiling) | every count of A-incidences with one dual curve through secants of pencils of one line, unweighted or weighted by at most the multiplicity of H(X,m) at the root (any cofactors, any characteristic), can only contradict if \|M'\| > \|A\|/C; at the centre of the C-window \|A\|/C = p/2 + O(1) for every C. Weights by intersection multiplicity of η_Q (tangencies) and incidences with non-A point sets are not covered [scope corrected in review] | SOLID (as scoped) |
| 3 | Prop E (what alignment means) | for p ∤ k, constant d_m = d0 on M' and **no cofactors**: defects aligned (cofactor-free A2 hypothesis) ⟺ the C-secant sets F_m = {c : n_m(c) = C} are the fibres of one dual curve of degree f = (e−d0)/k (≈ p/3 at the C = 4 centre); with k-th-power cofactors they are fibres of a rational function Ψ/U, not of a curve [corrected in review] | SOLID (cofactor-free) |
| 4 | Prop C3 (characteristic control) | if char F_q divides k, then ψ_j = π_j on every clean direction, so defect power sums are polynomials of degree ≤ j for free; for C = 4, q = 3^r, d0 ≤ 2 every direction set is aligned. Data: q = 9 sets aligned on every direction of the best line's d0-class (6–9 directions), the q = 27 54-set on 24 of 24 directions (d0 = 5, and also d0 = 3); A2* (exact §1 formula) is then violated formally (8 > 7.43; sets_q9[10] 9 > 7.22; sets_q9[6] 9 > 7.64; q27 24 > 20.5 at d0 = 5 and 24 > 17.83 at d0 = 3) | SOLID + DATA |
| 5 | Prop F (free weights) | at primes the only load weighting whose power sums are polynomial for free is μ ∝ n−1 (DATA on all witnesses); with free weights the Lemma-T family at the C = 4 centre reduces to Cor T* (exact-cube directions only) | DATA (exact at p = 101, 1009, d ≤ 30) |
| 6 | Variant 1: exact search with cofactors | largest aligned M' over all lines (70 sampled at p = 17, 19): cofactor-free ≤ 4, with u ≤ 1 cofactors ≤ 6 at every prime set, equal to a null model (intercepts re-drawn) within ±1, except the Klein set (p = 11), which is aligned with u = 1 cofactors on every line (all 28 w = 3 lines 9/9 at d0 = 7; all 84 w = 1 lines 8/8 at d0 = 9; review data), at d0 ≥ 0.64p where A2* > 2p. Needed: ≈ 5p/9 at large p, and the bounds at p ≤ 19 are 17–35 > p+1 | DATA |
| 7 | Bezout data | minimal degree h_min of a dual curve through all secants of the clean pencils vs the largest degree h_need that would give a contradiction: h_min − h_need ≥ 1 on every line of every set (a consistency check); generic asymptotics h_min ≈ 0.82p vs h_need ≈ 0.54p (C = 4 centre) | DATA + HEURISTIC |
| 8 | Variant 3: spectra recount (bookkeeping, no new removal) | Ball row (recomputed; W37) + Lemma T (f = 4) removals of W32: open spectra 327 → 324 against the paper at p = 17 (9-31/61 is already removed by the paper's Thm poly(c), so the 328 baseline of final_status_p17.txt is stale), 393 → 390 (p = 19); every removal was already reported in W32 / W37; no (k,s) case closed; open sizes unchanged ([30,43], [34,47]) | SOLID mod Ball 1996 (arithmetic) |
| 9 | Variant 4: Ball–Gács Conj 2.5, t = 4, 5 | q = 27, f = x³: I(f) = 10, hypothesis holds for t = 4..7, the graph lies on a cubic, lines meet it in 0, 1 or 3 points: consistent (trivially). Primes 11..31, monomials and binomials: 39 (f,t) pairs satisfy the hypothesis, all graphs on conics or cubics, 0 violations | DATA |

**Outcome.** No mechanism forcing many aligned defect directions was found. The A2 family is a genuine
characteristic-sensitive statement: it is violated, as a formal inequality, by the char-3 sets, and it passes the
Tarski filter that kills the Ball row. But its hypothesis is exactly the char-k congruence n−1 ≡ ε transported to
p ∤ k. In char k that congruence makes alignment automatic. At p ∤ k (cofactor-free) alignment is a dual-curve structure statement
on the C-secants of half the directions of a line; with cofactors it is a rational-function fibre statement. No general
mechanism forcing it is known: most prime data sit at the null-model level, but structured sets can align fully at
large d0 (Klein, p = 11, aligned with cofactors on every line at d0 ≥ 0.64p, where A2* > 2p). [Corrected in review.] Props U, E, F turn
this into a barrier row (§7).

---

## 1. Theorem A2* — the centre-careful count (variant 2)

**Theorem A2* (SOLID).** Let p be prime (or q any prime power; the statement uses only Bezout), M' a set of slopes
with R_m ∉ S, and H ∈ F_q[X,Y] of total degree h with H(X,m) ≢ 0 and H(c,m) = 0 whenever m ∈ M' and n_m(c) ≥ 2.
Let a_m = Σ_{c: n_m(c)≥2} n_m(c) and ā its mean over M'. If |M'| > h and ā > h, then

  **|M'|(ā − h) ≤ h(|A| − h).**

*Proof.* Count pairs (Q, m), Q ∈ A, m ∈ M', Q on a secant of slope m. There are Σ_m a_m = |M'|ā of them. For an affine
Q = (x₀,y₀) put η_Q(Y) = H(y₀ − x₀Y, Y), of degree ≤ h. If Q's line of slope m is a secant then η_Q(m) = 0. If
η_Q ≢ 0 (Q is not a centre) Q is in ≤ h pairs. If η_Q ≡ 0, then X + x₀Y − y₀ divides H; distinct centres give
non-associate linear factors, so there are z ≤ h centres, each in ≤ |M'| pairs. Hence
|M'|ā ≤ h(|A| − z) + z|M'| = h|A| + z(|M'| − h) ≤ h|A| + h(|M'| − h), since |M'| > h. ∎

**Corollary (A2 polynomial, SOLID).** For the H of Theorem A2 (W37; Φ interpolating E_m·U_m^k on M', E3: spurious
roots of multiplicity k−1 in H), H(X,m) vanishes exactly on the secants plus the spurious roots, and
σ_m = h − ρ_m − (k−1)u_m with ρ_m = Σ_c (μ_m(c) − 1)₊ and u_m = deg U_m. So ā − h = e − ρ̄ − (k−1)ū and

  **|M'| ≤ h(p + e − h) / (e − ρ̄ − (k−1)ū),  h = (e + (k−1)d0)/k.**

For C = 4: μ = (0,1,2,1) on n = (1,2,3,4), so ρ_m = v₃(m). At d0 = 0 (exact cube directions, h = f, e = 3f) this is
(p + 2f)/3, which is Cor T* of W32. So Cor T* is the d0 = 0 case, and the centre-careful count transfers to every d0.

Comparison with W37's form (|M'|(e + ⌈e/k⌉ − h) ≤ h(p+e)): A2* replaces p+e by p+e−h and uses the actual
secant count. At the C = 4 centre (s = 2p+2, w = 1, e = p+1), `scripts/s6_thresholds.py`:

| p | A2 (W37), d0 = 0 | A2*, d0 = 0 | A2*, d0 = 10 | slope in d0 | ceiling \|A\|/4 |
|---|---|---|---|---|---|
| 101 | 0.670p | 0.558p | 0.674p | 0.9–1.4 | 0.503p |
| 1009 | 0.667p | 0.556p | 0.567p | 0.9–1.2 | 0.500p |
| 10007 | 0.667p | 0.556p | 0.557p | 0.9–1.2 | 0.500p |

(slope range: ρ̄ = 0 gives 8/9, ρ̄ = d0/2 gives up to 1.17 at large p.) So **A2 kills a centre set only if some line
has > 5p/9 + O(d0) directions with aligned defects** (W37 said 2p/3). For C = 5 (centre s ≈ 5p/2, e ≈ 3p/2) the
d0 = 0 value is 0.531p, but there d_m = Θ(p) on the witnesses (W37), so the d0-term dominates.

## 2. Prop U — the universal ceiling for every Lemma-T-type argument

**Prop U (SOLID, as scoped).** In the setting of Theorem A2* (any H, any q, any C; pairs (Q, m) counted unweighted, or
weighted by at most the multiplicity of H(X,m) at the root), the inequality of A2* can contradict the
existence of S only if |M'| > |A|/C. More precisely, the bound max(h, h(|A|−h)/(ā−h)) is ≥ max(h, (|A|−h)/(C−1)) ≥ |A|/C.

*Proof.* H(X,m) ≢ 0 has ≤ h distinct roots, so ≤ h secants of slope m, each with ≤ C points of A: a_m ≤ Ch, hence
ā − h ≤ (C−1)h and h(|A|−h)/(ā−h) ≥ (|A|−h)/(C−1). The minimum over h of max(h, (|A|−h)/(C−1)) is |A|/C. Even if one
knew z = 0 (no centres), the count reads |M'|ā ≤ h|A| and ā ≤ Ch gives the same |M'| > |A|/C. ∎

At the centre of the C-window (s ≈ (Cp+C+1)/2, from Σ(x−1)(C−x)t_x = 0), |A|/C = p/2 + O(1) for every C. **Any
argument that builds one curve in the dual plane through the secants of some pencils of one line, and then counts
incidences with A, needs about half of the directions of that line.** This covers counts of A-incidences with one dual curve through
secants of pencils of one line, unweighted or weighted by at most the multiplicity of H(X,m) at the root (and H of
X-degree below its total degree). Multiplicity along Y = m does not give multiplicity of η_Q at m (the X-derivative
vanishing does not control the Y-derivative), so pairs cannot be counted with weight μ by this route. **Not covered
(corrected in review; the first draft said "any weights"):** counts in which a pair (Q, m) is weighted by the
intersection multiplicity of the dual line η_Q with H at (c, m). Bezout bounds those per Q by h, but per m they are
not bounded by Ch, since a tangent dual line can carry multiplicity up to h. Incidences with point sets other than A
(e.g. off-S points) are not covered either.

Data (`scripts/s4_bezout_hmin.py`, `data/s4_bezout_hmin.json`, DATA). For each line, with M = all clean directions,
h_need = the largest h for which the A2* count would give a contradiction, h_min = the least h such that a non-zero
H of degree ≤ h vanishes on all secant dual points (rank of the evaluation matrix). On every line of every set
h_min ≥ h_need + 1, as it must be (the sets exist; this is also a code check, in characteristic 3 included). Means:
q7_cap4 5.5 vs 3.2; Klein 6.1 vs 4.3; q13_cap5 11.7 vs 7.7; q19_cap5 16.8 vs 12.8; q = 27 54-set 19.5 vs 13.5.
Greedy subsets of directions (p ≤ 13) reach gap 1 but never 0. HEURISTIC asymptotics at the C = 4 centre: the
secants of p directions are ≈ p²/3 dual points, so a curve through them needs (h+1)(h+2)/2 ≳ p²/3, i.e. h ≈ 0.82p,
while the contradiction needs h ≤ 0.54p (`s6`: 0.8168p vs 0.5427p at p = 10007). The Lemma-T power-sum construction
is the only known way to get a curve below the dimension count, and it needs alignment (§3).

## 3. Props E and C3 — what the alignment hypothesis is

**Prop E (SOLID, cofactor-free hypothesis only).** Let p be prime, p ∤ k(k−1) (for C = 4: p ≥ 5), and M' a set of clean directions with d_m = d0 constant, d0 < p, and
f := (e − d0)/k ≤ p − 2. The following are equivalent:
(i) there is Φ (monic in X of degree d0, coefficient of X^{d0−i} of degree ≤ i in Y) with Φ(X,m) = E_m(X) on M'
    (the cofactor-free A2 hypothesis);
(ii) there is Ψ (monic in X of degree f, same degree condition) with Ψ(X,m) = ∏_{c ∈ F_m}(X − c) on M', where
    F_m = {c : n_m(c) = C};
(iii) there is H of total degree h, monic of X-degree h, with H(X,m) = ∏_c (X−c)^{μ_m(c)} on M'.

*Proof.* For n ∈ [1, C], n − 1 = ε + k·[n = C]. Summing ε over c gives d_m, so k|F_m| = e − d_m and |F_m| = f on M'.
For 1 ≤ j ≤ p−2, Σ_c c^j = 0, so π_j(m) = Σ_c n_m(c)c^j = Σ_{(a,b)∈A}(b − am)^j. This is the value at m of a polynomial
π_j(Y) of degree ≤ j, for every set S. Hence π_j = ψ_j + kφ_j on M', with φ_j(m) = Σ_{c∈F_m} c^j.
(i) ⇒ (ii): by Newton's identities (integral, isobaric) the power sums p_j^Φ(Y) of the roots of Φ are polynomials
of degree ≤ j, and p_j^Φ(m) = ψ_j(m) for every j. So φ_j agrees on M' with (π_j − p_j^Φ)/k, of degree ≤ j, for
j ≤ f ≤ p−2. Newton inversion (division by i ≤ f < p) gives Ψ.
(ii) ⇒ (i) is the same with the roles exchanged (d0 < p).
(i) ⇔ (iii): Σ_c μc^j = (π_j + (k−1)ψ_j)/k with k and k−1 invertible, so the power sums of (i) are polynomial
of degree ≤ j iff those of (iii) are (Theorem A2 (1) and its converse; Newton needs h < p). ∎

*With cofactors (added in review).* If Φ(X,m) = E_m·U_m^k, then (π_j − p_j^Φ)/k = φ_j − Σ_{U_m} u^j, the power sum of
a signed multiset. The C-secant sets are then fibres of a rational function Ψ/U, not of a curve, and the equivalence
above fails. Every "dual curve" statement below refers to the cofactor-free case.

So, at the C = 4 centre, the cofactor-free A2 hypothesis on M' says: **the 4-secants of the |M'| ≈ 5p/9 pencils are the fibres of
one dual curve of degree f ≈ p/3.** That is ≈ (5p/9)(p/3) = 5p²/27 prescribed dual points on a curve whose space has
dimension ≈ p²/18, so 3.3 times more points than parameters. Geometric reading for small d0 (SOLID, from (i)):
d0 = 1 means the 2-secants of the M'-pencils are concurrent (Φ = X − a − bY is a point of the plane); d0 = 2 means the
defect lines are tangent lines of one conic. (Nit from review: a double root of Φ(X,m) means R_m lies on the primal
conic and the 3-secant is the tangent at R_m; this can happen for at most 2 directions, so "a 3-secant counting as
a double tangent" is loose.)

**Prop C3 (SOLID).** If char F_q = r divides k (q any power of r), then n − 1 ≡ ε (mod r). So ψ_j(m) = π_j(m) for
1 ≤ j ≤ q − 2 on every clean direction: the defect power sums are polynomials of degree ≤ j for free. If moreover
d0 < r (Newton invertible), every set of clean directions with d_m = d0 is aligned. For C = 4 and q = 3^h this covers
d0 ≤ 2 (e₁ = p₁, e₂ = (p₁² − p₂)/2).

Data (`scripts/s3_align.py`, `scripts/s7_identities.py`, DATA): ψ_j = π_j = Σ_A(b − am)^j was checked on 72,665
(direction, j) pairs of the q = 9, 27 sets, with 0 failures. The cofactor-free alignment is complete on these sets:

Column "W37-form" is h(p+e−h)/(e + ⌈e/k⌉ − h), i.e. A2* with the weaker W37 lower bound ā ≥ e + ⌈e/k⌉ (valid but
weaker); column "exact A2*" uses the §1 formula with the actual ρ̄ (review recomputation). [The first draft labelled
the W37-form values "A2*"; corrected in review.]

| set | q | s | line with | aligned / directions with that d0 | W37-form bound | exact A2* (review) |
|---|---|---|---|---|---|---|
| q9_set0,1,2 | 9 | 18 | d0 = 2 (forced by Prop C3) | 8 / 8 (also 8/8 at d0 = 1, A2* 5.57) | 7.43 (violated) | 7.43 (violated) |
| q9 sets_q9[10] | 9 | 19 | d0 = 3 (not forced) | 9 / 9 | 9.29 | 7.22 (violated) |
| q9 sets_q9[6] | 9 | 22 | d0 = 3 | 9 / 9 | 9.00 | 7.64 (violated) |
| q9 sets_q9[20] | 9 | 20 | d0 = 4 | 6 / 6 (null 4) | — | — |
| q27_54set | 27 | 54 | d0 = 5 (not forced; e₃ needs division by 3) | 24 / 24 (83 of 120 sampled lines) | 21.39 (violated) | 20.5 (violated) |
| q27_54set | 27 | 54 | d0 = 3 (w = 3 lines; review data) | 24 / 24 | — | 17.83 (violated) |

A null model with the same lines and defect intercepts re-drawn at random gives 4–5 in all these cases. So the
char-3 witnesses are exactly the configurations that Theorem A2* would exclude if 3 were invertible. The theorem is
void in char 3 (it divides by k = 3), so there is no contradiction. A2 therefore **passes** the characteristic filter
(W19, W33-synthesis), unlike the Ball row (A1). What the char-3 sets show is where alignment comes from: the
congruence n−1 ≡ ε. At p ∤ k no general mechanism is known to replace it (Prop F); structured sets (Klein) can align
fully at large d0 (§5).

## 4. Prop F — free weights at primes

A load weighting g: {1..C} → F_p with g(1) = 0 is *free* if Σ_c g(n_m(c))c^j is a polynomial of degree ≤ j in m for
every set and every line, so that Newton gives a Lemma-T polynomial without any alignment hypothesis. g = n−1 is
free (π_j). DATA (`s7`, part (c), j = 1): the space of (α,β,γ) for which Σ_c(α[n=2] + β[n=3] + γ[n=4])c is affine
on all clean directions of a line has dimension 1 (spanned by (1,2,3)) on all but 0–9 lines per prime set. The
exceptions are lines with only 4–6 clean directions, which give 2–4 linear conditions on 3 unknowns; some of them
also miss one load value. There are none on lines with ≥ 7 clean directions. The Klein set is excluded: it has no
2-secants, so [n=2] is void there. So at primes the free weights are the multiples of n−1, which is HEURISTIC as a general statement and DATA as
stated. Remark (review): as defined ("for every set and every line"), a single nullity-1 line already proves that no
other weight is universally free at that p. What a NO proof needs is freeness on the hypothetical S, which is again
an alignment statement.

**Consequence (DATA, exact at p = 101, 1009 and d ≤ 30; `scripts/s8_free_weights.py`).** A free weight with integer multiplicities < p is
μ_b(n) = the residue of b(n−1) in [1, p−1], for some b ∈ F_p^×. At the C = 4 centre (e = p+1), over all b and all
pencil profiles with defect degree d ≤ 30, the A2* bound is below |M| = p only for b = 1/3 on exact-cube directions
(d = 0): 0.558p at p = 101, which is Cor T*. For d ≥ 1 either h > p−2 (inadmissible) or the bound is ≥ 1.33p
(p = 1009, d = 2; at p = 1009 the d = 0 profile is impossible since e ≡ 2 mod 3, so the reported minimum there is
d = 2). b = 1 is Lemma P/Δ (h = e ≈ p, the 2/3 barrier); b = 2/3 gives h ≈ 2p/3 and a bound ≈ 4p/3.
**Without alignment, the Lemma-T family at the centre is Cor T*,** and Cor T* needs > (p+2f)/3 exact-cube directions
on one line (observed ≤ 1 from p = 13 on, W31/W32).

## 5. Variant 1 — exact search for the largest aligned M', with cofactors

Method (`scripts/s3_align.py`). For every line (70 random lines at p = 17, 19; 120 at q = 27) and every admissible
d0 (h ≤ p−2, d0 < p):
- cofactor-free: largest subset of {clean m : d_m = d0} whose coefficient vectors fit degree ≤ i at every level i
  (exact: base (i+1)-subsets, recursion);
- cofactors u_m ≤ 1 (E_m·(X − r_m)^k, r_m ∈ F_p free, directions with d_m ∈ {d0, d0−k} mixed): P₁ (the affine
  coefficient of X^{d0−1}) runs over all p² affine maps. Each choice fixes r_m = (c₁(E_m) − P₁(m))/k, which needs
  k invertible, so primes only. Level 2 is vectorised over all P₁ and levels ≥ 3 are searched exactly. This is an
  exact search, so no ILP relaxation is needed. u_m ≥ 2 was not searched.
- null model: the same lines, each direction's ε-profile kept, defect intercepts re-drawn uniformly.

Lines at p = 17, 19 are **sampled** (70 per set); the independent full scan of near-miss p17 seed1 in review.md also
gives a cofactor-free maximum of 3 on all 307 lines. The two "A2*" columns are the W37-form bound
h(p+e−h)/(e + ⌈e/k⌉ − h) (valid but weaker), not the exact §1 formula; exact values are smaller, e.g. q7_cap4 d0 = 5:
11.67 (not 17.5), Klein d0 = 6: 22.0 (not 33.0). No conclusion changes. [Corrected in review.]

| set | q | s | C | loads | pure (d0 = 0) / null | cofactor-free max (d0) / null (sampled lines at p ≥ 17) | A2*, W37 form | with cofactors max (d0) / null | A2*, W37 form |
|---|---|---|---|---|---|---|---|---|---|
| q7_cap4 (centre) | 7 | 16 | 4 | 1–4 | 1 / 1 | 4 (5) / 3 | 17.5 | 4 (5) / 4 | 17.5 |
| q7_cap4_k5_s17 | 7 | 17 | 4 | 1–4 | 2 / 2 | 3 (4) / 3 | 9.0 | 4 (4) / 4 | 9.0 |
| q7_cap4_k6_s20 | 7 | 20 | 4 | 1–4 | 2 / 2 | 3 (3) / 3 | 7.86 | 3 (3) / 3 | 7.86 |
| q11_cap4 (Klein) | 11 | 21 | 4 | 1,3,4 | 4 / 4 | 4 (6) / 4 | 33.0 | **9 (7) / 5** | 25.7 |
| q13 near-miss arc28 | 13 | 28 | 4 | 0–4 | 1 / 1 | 3 (7) / 3 | 17.0 | 5 (8) / 5 | 18.9 |
| q13 near-miss set29 | 13 | 29 | 4 | 1–8 | 2 / 2 | 3 (9) / 4 | 20.8 | 6 (8) / 5 | 34.7 |
| q13_cap5 | 13 | 29 | 5 | 1–5 | 0 / 0 | 4 (10) / 4 | 25.1 | 5 (10) / 4 | 25.1 |
| q17_cap5 | 17 | 44 | 5 | 1–5 | 0 / 0 | 3 (10) / 3 | 22.5 | 3 (10) / 3 | 21.4 |
| q19_cap5 | 19 | 50 | 5 | 1–5 | 0 / 0 | 2 (10) / 3 | 22.2 | 3 (10) / 4 | 22.2 |
| near-miss p17 (2 seeds) | 17 | 36 | 4 | 0–6 | 0–1 / 0–1 | 3 (9) / 3 | 23.0 | 4 (10) / 4 | 25.2 |
| near-miss p19 (2 seeds) | 19 | 41 | 4 | 0–6 | 0 / 0 | 3 (9) / 3 | 23.4 | 4 (10) / 4 | 25.0 |

Notes. The p = 17, 19 near-miss sets are own local-search sets at s ≡ p+1 (mod 3) (`s2_nearmiss.py`; 18–26 lines
with 5 or 6 points, 1–4 empty lines). Theorem A2 is local to the pencils of M', so their clean pencils (≈ 5 per line)
are legitimate test objects (with lines of 0 and 5–6 points, e = |A| − p is then not the window e). They are rough (mean d_m ≈ 9–12, far from the centre value 3–6), as W32 already noted.
At p ≤ 19 every A2* value is above p+1, so no contradiction is possible at these p in any case. The table is a
structure test: at every prime set except Klein the largest aligned M' equals the null model within ±1. **Klein
(p = 11) is aligned with u = 1 cofactors on every line** (independent review search over all 121 affine P₁: all 28
w = 3 lines 9/9 at d0 = 7; all 84 w = 1 lines 8/8 at d0 = 9; the w = 4 lines 4/4), at d0 ≈ 0.64–0.82p where A2* > 2p,
so it does not threaten the barrier. This is structure (automorphism group of order 168), not a one-line outlier;
the parameter count d0(d0+3)/2 + |M'| ≥ d0|M'| allows only up to 6 generically. [Corrected in review: the first
draft called Klein a single outlier and said prime data sit at the null level everywhere.] The s3 cap d0 ≤ 10 hides
Klein's d0 = 9 alignment only in the reporting, not in the maxima. Generic counts
(HEURISTIC): (d0+3)/2 without cofactors and d0(d0+3)/(2(d0−1)) ≈ d0/2 with u = 1 cofactors. The latter is at most
0.50 of A2* over the whole admissible d0 range at p = 101, 1009, 10007 (`s6`), so cofactors do not help generically.

Prop E check: on all 561 cofactor-free aligned sets with |M'| ≥ 3 found at primes, the 4-secant (C-secant)
polynomials are also aligned (0 failures, `s7` part (b)).

## 6. Variants 3 and 4

**Spectra recount (bookkeeping, no new removal; arithmetic SOLID mod Ball 1996, `scripts/s1_spectra_recount.py`).** The Ball row
|U| = t₂+t₃+t₄ ≥ (t+½)(p+1), t = ⌈(s−p−1)/3⌉ (2 ≤ t < p/2), was recomputed on every open spectrum of
`final_status_p17/p19.txt` (level 1 and level 2 already applied), and the exact-certificate removals of W32
(`deepen_out/tstar_certs.jsonl`, exact_ok; these use the paper's Lemma T (f = 4), not Cor T*, despite the file
name; corrected in review) were added:
- p = 17: Ball removes 9-31/61 and 10-31/{59,60,61}; W32 removes 9-31/61 and 10-31/{60,61}. Union: 4 spectra,
  328 → 324 against final_status_p17.txt. But 9-31/61 is already removed by the paper's Thm poly(c) (W32 deepen.md,
  review_deepen.md row 5), so that baseline is stale and against the paper the count is **327 → 324**; cases 30 → 30.
- p = 19: Ball removes 11-36/81 and 14-45/141; W32 removes 11-34/85. **393 → 390**, cases 31 → 31.

The six Ball removals are exactly those of W37 (recomputed independently), and 10-31/{60,61} and 11-34/85 are W32's.
W40 adds no new removal; this is bookkeeping. No case closes, and the open size ranges
stay [30,43] and [34,47]. The Ball row is a spectrum-level row: with t fixed it adds nothing to the type LP, so it
cannot strengthen the level-2 certificates beyond these filters.

**Ball–Gács Conj 2.5, t = 4, 5 (`scripts/s5_bg_conj25.py`, DATA).** f = x³ over F₂₇ (the transversal of the q = 27
two-graph set, W37 A3): I(f) = 10. The Thm 2.4 hypothesis (q in place of p) holds for t = 4, 5, 6, 7 and fails for
t = 3, 8. Lines meet the graph in 0, 1 or 3 points (234/405/117 incl. verticals), so Thm 2.4's dichotomy holds with
≤ t−1. The least degree of a curve containing the graph is 3. Conj 2.5 (degree t−1 = 3, 4) holds, trivially. At
primes 11–31, over all monomials x^a and binomials x^a + x^b, 39 (f, t) pairs satisfy the hypothesis for t ∈ {4,5};
every graph lies on a conic or a cubic; 0 violations. Uninformative as a test of the conjecture (these families are
algebraic by construction), and irrelevant to the cap problem. W37 A3 showed that Thm 2.4 adds nothing for
transversals inside S, and prime transversals have I(f) ≤ 4.

## 7. Conclusion, barrier row

What A2 needs at the C = 4 centre, after all four variants: a line with > 5p/9 + O(d0) directions whose defects are
the fibres of one dual curve of degree d0 (cofactor-free) or of a rational function (with cofactors). In the
cofactor-free case, equivalently (Prop E), the 4-secants of those pencils are the fibres of a dual curve of degree
≈ p/3; with k-th-power cofactors they are fibres of a rational function Ψ/U. No unweighted (or H-multiplicity-
weighted) count of A-incidences via one dual curve can go below |A|/C ≈ p/2 (Prop U); tangency-weighted counts and
non-A point sets are not covered. Without
alignment the family collapses to Cor T* (Prop F). In characteristic dividing C−1 the alignment is automatic, and the
char-3 witnesses do realise it on whole lines (Prop C3, data). At primes no general mechanism is known: most data sit at the null-model level, but structured
sets can align fully at large d0 (Klein, p = 11, on every line, at d0 ≥ 0.64p where A2* > 2p). A NO proof along this
line must therefore prove that bounded loads force half of a line's 4-secant pencils onto one dual curve of degree
≈ p/3 (or onto fibres of one rational function, with cofactors). That is an S*-type structure statement (W33-synthesis), and its char-3
analogue holds for a trivial reason (n−1 ≡ ε mod 3) that has no prime counterpart. **A2 cannot reach the centre
without an external structure theorem of S* type.** This is a reduction (SOLID) plus non-forcing (HEURISTIC + DATA),
not an impossibility proof.

ROUTE TO PROOF: no — the sharpest A2 variant (A2*) needs > 5p/9 + O(d0) aligned defect directions on one line, no unweighted (or H-multiplicity-weighted) count of A-incidences via one dual curve can need fewer than |A|/C ≈ p/2 (Prop U; tangency weights and non-A point sets not covered), cofactor-free alignment is equivalent to the C-secants of those pencils lying on one dual curve of degree ≈ p/3 (Prop E; with cofactors, fibres of a rational function), and alignment is automatic only in characteristic dividing C−1 (q = 9, 27 sets aligned on whole lines). At primes no free weight produces it and exact searches find null-model alignment (≤ 4 cofactor-free, ≤ 6 with cofactors), except Klein (p = 11), aligned with cofactors on every line but only at d0 ≥ 0.64p, where A2* > 2p.

### BARRIERS_INDEX row draft
| Defect-tolerant Lemma T family (A2, centre-careful A2*, k-th-power cofactors, any dual curve H on the pencils of one line) | barrier (reduction): every unweighted (or H-multiplicity-weighted) count of A-incidences via one dual curve through the secants of some pencils of a line needs \|M'\| > \|A\|/C ≈ p/2 at the window centre (Prop U; tangency-multiplicity weights and non-A point sets not covered); A2* needs > 5p/9 + O(d0) aligned directions (C = 4); cofactor-free aligned defects ⟺ the C-secants of those pencils are fibres of a dual curve of degree (e−d0)/(C−1) ≈ p/3 (Prop E; with cofactors, fibres of a rational function); only n−1 is a free weight at primes, so without alignment the family is Cor T* (Prop F); in char dividing C−1 alignment is automatic (q = 9: 6–9 of 6–9 directions, q = 27: 24 of 24) and A2* fails formally there, so A2 passes the characteristic filter; at primes exact maxima equal a null model (≤ 4 cofactor-free, ≤ 6 with cofactors), except Klein (p = 11), aligned with cofactors on every line at d0 ≥ 0.64p, where A2* > 2p | 2026-12-12_wave40_defect_ilp |

### TRIED_LOG entry draft

### W40-defect-ilp — Defect-tolerant Lemma T pushed to its limits: cofactors + exact search, centre-careful A2*, universal ceiling, characteristic control, Ball row recount, Ball–Gács Conj 2.5
- **Wave / dir:** wave 40, `2026-12-12_wave40_defect_ilp/` (memo.md; review.md; scripts/common.py, s1_spectra_recount.py, s2_nearmiss.py, s3_align.py, s4_bezout_hmin.py, s5_bg_conj25.py, s6_thresholds.py, s7_identities.py, s8_free_weights.py; data/)
- **Direction:** NO (lower bound) via W37 Theorem A2; reduction + barrier (no novelty claimed; the statements were not found in the repo / literature read)
- **Method & exact parameters:**
  - Theorem A2* (pair count with exact secant numbers and centres z ≤ h) for any H; Prop U (a_m ≤ Ch); Prop E (π_j = ψ_j + kφ_j and Newton); Prop C3 (char | k); free-weight analysis (dimension of free weights at j = 1 on every line; residues μ_b, all b, profiles d ≤ 30, p = 101, 1009).
  - Exact maximum aligned M' per (line, d0), cofactor-free and with u ≤ 1 cofactors (all p² affine P₁, levels ≥ 2 exact), on q7 (5 sets), Klein, q13_cap5, q13 near-misses (2), q17/q19 cap-5, own p = 17 (s = 36) and p = 19 (s = 41) local-search near-misses (2 each), q = 9 (6 sets), q = 27 54-set; null model with re-drawn defect intercepts.
  - Minimal degree of a dual curve through all secants of the clean pencils (rank), against h_need of A2*.
  - Ball row + W32 Lemma T (f = 4) removals on final_status_p17/p19; Ball–Gács Conj 2.5 at t = 4, 5 on x³ over F₂₇ and on monomials/binomials at p = 11..31.
  - About 25 CPU-minutes, one core.
- **Outcome:**
  - SOLID: A2*: |M'| ≤ h(p+e−h)/(e−ρ̄) for the A2 polynomial (ρ = v₃ for C = 4); d0 = 0 gives Cor T*; at the C = 4 centre ≈ 5p/9 + O(d0) (was 2p/3).
  - SOLID (as scoped): Prop U: every count of A-incidences with one dual curve through secants of pencils of one line, unweighted or weighted by at most the multiplicity of H(X,m) at the root, needs |M'| > |A|/C (≈ p/2 at every C-window centre), in every characteristic. Tangency intersection-multiplicity weights and non-A point sets are not covered.
  - SOLID (cofactor-free only): Prop E: for p ∤ (C−1)(C−2), cofactor-free aligned defects ⟺ the C-secant sets are fibres of a dual curve of degree (e−d0)/(C−1) (≈ p/3 at the C = 4 centre: ≈ 5p²/27 points vs dimension p²/18). With cofactors: fibres of a rational function.
  - SOLID + DATA: Prop C3: in char | C−1 the defect power sums equal π_j (always polynomial); q = 9 sets aligned on every direction of the best line's d0-class (6–9 directions), q = 27 on 24 of 24 (d0 = 5 and d0 = 3); A2* (exact formula) formally violated (8 > 7.43; 9 > 7.22; 9 > 7.64; 24 > 20.5; 24 > 17.83), so A2 passes the characteristic filter. The A2* columns of the first-draft tables used the weaker W37 form (e.g. q7 11.67 exact, not 17.5; Klein 22 exact, not 33); no conclusion changes.
  - DATA: free weights at primes = multiples of n−1 (except degenerate lines); with free weights the family is Cor T* (s8; exact at p = 101, 1009, d ≤ 30).
  - DATA: exact aligned maxima at primes ≤ 4 cofactor-free, ≤ 6 with cofactors, equal to the null model within ±1 (p = 17, 19: sampled lines), except Klein (p = 11), aligned with u = 1 cofactors on every line (28 w = 3 lines 9/9 at d0 = 7; 84 w = 1 lines 8/8 at d0 = 9) at d0 ≥ 0.64p, where A2* > 2p; all A2* values at p ≤ 19 exceed p+1. h_min ≥ h_need + 1 on every line (asymptotically ≈ 0.82p vs 0.54p, heuristic).
  - Bookkeeping (no new removal): Ball (W37) + W32 Lemma T (f = 4) removals give 327 → 324 against the paper at p = 17 (9-31/61 already removed by the paper's Thm poly(c)), 393 → 390 (p = 19); no case closed.
  - DATA: Conj 2.5 consistent (x³ over F₂₇ on a cubic; 39 prime (f,t) cases on conics/cubics); uninformative.
  - ROUTE TO PROOF: no.
- **Why it stopped:** the A2 hypothesis is the char-(C−1) congruence n−1 ≡ ε transported to primes, where it becomes "the C-secants of ≥ p/2 pencils of one line lie on one dual curve of degree ≈ p/3" (cofactor-free; with cofactors, fibres of a rational function). No general mechanism forces this (only n−1 is a free weight), it holds for free only in char | C−1, and prime data sit at the null level except structured sets at large d0 (Klein). Barrier for the Lemma-T family as scoped by Prop U: |M'| > |A|/C.
- **Untried variants:** tangency-multiplicity-weighted Bezout count and non-A incidence counts (the two gaps in Prop U); cofactor alignment as fibres of a rational function (parameter count; Klein's PSL(2,7) structure); cofactors of degree u ≥ 2 (P₂ enumeration, p³ per line); several lines ℓ at once (a product of the dual curves, or a 3-dimensional curve in (c, m, ℓ)); alignment of the C-secants for a structured near-centre prime family (e.g. unions of cubic images, which beat random at p = 307) at p ≥ 101; a p-adic or Z/p² version of n−1 ≡ ε (mod 3) at p ≡ 1 (mod 3); the q = 27 analogue with k = 2 (C = 3 sets) as a further characteristic control.
