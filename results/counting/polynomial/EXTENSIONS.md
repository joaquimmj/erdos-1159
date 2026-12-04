# Attempts to push the polynomial method past s = 24 at q = 13 (2026-12-04): negative result

No new exclusion. The 24 open q = 13 cases (24 ≤ s ≤ 34) stay open. Two further conditions were proved and checked
exactly, but neither removes any case in the LP (HiGHS verdicts, no certificates are needed since nothing is excluded).
Notation as in NOTE.md §3: a line l with w = |l ∩ S| ≥ 1, e = s − w − p with 0 ≤ e ≤ p − 2, G, M,
EX_m = Σ_c (e_m(c) − 1)_+ for m ∈ M.

**Lemma Γ.** S a blocking set of PG(2,p), Q ∉ l, N_Q = number of lines through Q that miss l ∩ S and meet S in ≥ 2
points. Then N_Q ≤ e or N_Q = p + 1 − w. (Minimality and cap 4 are not needed.)
*Proof.* With Q = (x0, y0), γ_Q(Y) = G(y0 − x0 Y, Y) has degree ≤ e (deg σ_j ≤ j), and γ_Q(m) = 0 for m ∈ M exactly
when the line y = mx + (y0 − m x0) is a ≥2-secant. So either γ_Q ≢ 0 and N_Q ≤ e, or N_Q = |M|.
For Q ∈ S it is (P1). Probably classical (Rédei/Szőnyi type); not searched in the literature.

**Lemma Δ_k (k = 0, 1, 2).** S cap 4, and some m0 ∈ M has EX_{m0} = k. Then Σ_{m∈M} (EX_m − k)_+ ≤ (e − k)(e − k − 1).
k = 0 is Lemma Δ without hypothesis (b). *Proof sketch.* sD_k = Σ_{|I| = e−k} Π_{i<j∈I} (θ_i − θ_j)² over the roots
θ of G is ± the k-th principal subresultant coefficient of (G, G_X) (checked on 3,123 random cases, check_sd2.py),
of degree ≤ (e − k)(e − k − 1); it is non-zero at m0; at m ∈ M, Hensel plus Newton polygons give
ord_m sD_k ≥ (EX_m − k)_+ (the k dropped roots lower Σ_c (μ_c − 1) by at most 4/3 for k = 1, 8/3 for k = 2, μ_c ≤ 3).

**Checks.** `python3 test_gamma.py ../../q11_cap4.txt 11`: Klein's 21-set, 16,093 (Q, l) pairs for Γ (γ_Q computed
and its zeros compared with the ≥2-secants), all 133 lines for Δ_0, Δ_1, Δ_2 (degrees and orders); tight on the
4-secants (k=1: 20 ≤ 20, k=2: 12 ≤ 12). `python3 test_gamma.py --random p n seed`: random minimal blocking sets.

**LP power (HiGHS, no certificates).**
- Γ: at s = 24 an outside point with v1 = 4 has its tangent points on l collinear, etc.; even dropping every outside
  type with v1 ≤ 7 kills nothing at s = 24, 25 (ub_gamma.py). Vacuous for s ≥ 26.
- Δ_k, rigorous linear form (ub_psc_lin.py): kills nothing at q = 11 or 13. Even imposed without its hypothesis it
  would only kill 7-24 t4 = 32 (already killed at level 2) and q = 11 (6,20) t4 = 23.
- What would be needed (need.py, need2.py): at s = 24 the Δ_4 budget e(e − 1) = 42 must drop by 6 (6-24) or 10
  (7-24). Klein uses 28 of 30 on its 4-secants.
- Also tried without gain: Bézout between the curves of two lines, a second-level factorisation, Stöhr–Voloch /
  Weil / Homma–Kim (they bound the wrong direction), Frobenius-tangent curves, restriction to conics, dual blocking
  sets.
