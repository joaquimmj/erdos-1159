# Wave 42: tangency-weighted Bezout count, gap R1 of Prop U (W42-tangency-bezout)

Status: research memo, reviewed (review.md); NO-GO as a route: A2*-W, Prop UT and Cor H are correct but routine,
the measured excess is O(1) at or below chance against the Θ(p) needed, and the literal kill criterion is not met
(a reviewer-accepted kill in substance). Review edits R1–R7 applied.

Result: a reduction plus data, and a kill in substance. Weighting each pair (Q, m) by the intersection multiplicity
of the dual line of Q with H is a correct refinement of Theorem A2*. Formally it escapes the Prop U ceiling |A|/C:
under simple contact the ceiling becomes |A|/(C+1), and lower still with flexes. But the multiplicity forced by the
Lemma-T construction contributes zero excess at A-points (tangencies at simple roots and at singular points are not
excluded, only not forced), and on every test set the measured excess per direction is O(1), never more than about
0.33 above the chance baseline and often below it. This moves the A2* threshold by less than one direction.

Input:
- W40-defect-ilp: memo.md §1–§2 (Theorem A2*, Prop U and its scope correction R1); review.md row 2, which names the
  gap ("a tangent dual line can carry multiplicity up to h").
- W37-recombine (Theorem A2) and W32 (Lemma T, Cor T*).
- The W40 near-miss sets data/nearmiss_p17_s36_seed{1,2}.txt and nearmiss_p19_s41_seed{1,2}.txt.
- results/q7_cap4.txt, results/q11_cap4.txt (Klein), results/q13_cap5.txt, q17_cap5.txt, q19_cap5.txt.
- The q = 9 and q = 27 sets and the p = 37 cap-5 set of 2026-12-12_wave30_closure/data.

BARRIERS_INDEX.md was read. TRIED_LOG.md was searched for tangent, Bezout, Prop U, A2*, Lemma T, R1, flex, dual
curve and Hessian. No earlier tangency-weighted count was found. The nearest entries are W14-tangents-* (tangent
counts of S, not tangencies of a dual curve) and W40-defect-ilp, which lists this variant as untried.

Labels: **SOLID** (proved here, or exact computation), **SOLID mod X**, **DATA** (finite computation),
**HEURISTIC**, **REFUTED**.

Scripts are in `scripts/` and outputs in `data/`. Total compute was about 10 CPU-minutes on one core at nice 19.
- `scripts/tw.py`: weighted loads, the multiplicity profile and greedy tangency maximisation. It imports the W40
  helper `common.py` read-only.
- `scripts/t2_table.py`: the tables below.
- `scripts/t3_thresholds.py`: thresholds and the dimension heuristic.

Two arXiv keyword queries (blocking + tangent + multiplicity; "Redei polynomial") returned nothing relevant. The
tools used here are classical: local intersection multiplicity, tangent cones, duality of plane curves and the
Hessian flex count. Counting roots of Rédei-type / dual-curve polynomials with multiplicity is classical
(Szőnyi–Weiner and successors; e.g. arXiv math/0304463, arXiv 1310.7207). Novelty is claimed only for this
application to the A2* / Prop U count: it was not found in the repo or in the literature read (review R5).

Notation follows W40. ℓ is a line with V ∈ S∩ℓ, A = S∖ℓ, and R_m = (1,m,0). M' is a set of slopes with R_m ∉ S,
and n_m(c) = |A ∩ {y = mx + c}|. Z = {(c,m) : m ∈ M', n_m(c) ≥ 2} is the set of secant dual points. H ∈ F_q[X,Y] has
total degree h, vanishes on Z, and H(X,m) ≢ 0 on M'. For Q = (x₀,y₀) ∈ A the dual line is L_Q : t ↦ (y₀ − x₀t, t),
and η_Q(t) = H(y₀ − x₀t, t). The centres 𝒞 are the Q with η_Q ≡ 0; there are z = |𝒞| ≤ h of them. a_m is the
number of A-points on secants of slope m. For P = (c,m) ∈ Z: s_P = mult_P(H), r_P = ord_{X=c} H(X,m) ≥ s_P, and
n_P = n_m(c).

---

## 0. Summary

| # | Item | Statement | Label |
|---|---|---|---|
| 1 | Theorem A2*-W (weighted A2*) | Weight each pair by I = I_P(L_Q, H), the multiplicity of the root m of η_Q, and let T = Σ (I − 1) over non-centre pairs. If \|M'\| > h then \|M'\|(ā − h) + T ≤ h(\|A\| − h). For the A2 polynomial: \|M'\| ≤ h(p+e−h)/(e − ρ̄ − (k−1)ū + t̄), with t̄ = T/\|M'\| | SOLID |
| 2 | Prop UT (local form of the excess) | I_P(L_Q,H) ≥ s_P, with equality unless L_Q is in the tangent cone TC_P (at most s_P lines). The horizontal line Y = m (the dual of R_m) is in TC_P iff r_P > s_P. Hence a^w_m ≤ Σ_P n_P r_P + E_m ≤ Ch + E_m, where E_m is the tangent-cone excess at A-points | SOLID |
| 3 | Cor H (the Lemma-T multiplicity is wasted on R_m) | If H(X,m) = ∏(X−c)^{μ_m(c)} on M' (the A2 / Lemma-T shape), then at a smooth P with μ ≥ 2 the only tangent is Y = m. Its primal point is R_m ∉ A, so E_P = 0. Excess at A-points comes only from accidental tangencies at simple roots, or from tangent cones at singular points; the construction forces neither | SOLID |
| 4 | Formal ceilings | Simple contact gives a^w_m ≤ (C+1)h, so the weighted ceiling is \|A\|/(C+1) (≈ 0.40p at the C = 4 centre, against \|A\|/C ≈ 0.50p). For A2* at d0 = 0, if every 4-secant point were a simple tangency at an A-point, the threshold would be (5p+2)/12 ≈ 0.417p instead of 5p/9 + 2/9 (corrected in review R2). So R1 is a real gap at the formal level: weighted counts are not capped by Prop U | SOLID |
| 5 | Prop LC (linear cost of tangency) | In a d-dimensional linear family of curves, the tangency conditions satisfied by one member span rank ≤ d − 1 on the family (SOLID, trivial: they lie in H^⊥). "Tangency costs one linear condition per unit / excess beyond chance needs many linearly dependent tangency functionals" is HEURISTIC (chance tangencies are free; the rank bound does not bound \|Λ_H\|). Geometrically, at smooth points P of H, the contact points of the M'-secants with one envelope curve (the dual curve of H, class ≤ h(h−1)) must lie in A: a structure statement of S* type | rank statement SOLID (trivial); cost reading HEURISTIC; geometric reading mod reflexivity (p > h) and smoothness (review R4) |
| 6 | Dimension heuristic | In general position the kernel buys at most N(h) − \|Z\| tangencies. At the C = 4 centre with \|M'\| = p the weighted margin is ≤ −0.27p² (p = 101; → −0.30p² asymptotically) for every admissible h < p (β = 1/3, 1/2, 2/3; also with weight 2 per condition). The weight cannot replace a curve below the dimension count | HEURISTIC |
| 7 | Multiplicity profile (data) | Random H in the least-degree kernel: mean excess per direction t̄ = 1.2–1.8 at the near-miss sets (p = 17, 19), the cap-5 sets (p = 13, 17, 19, 37) and q7_cap4; 0.0 (all clean directions) and 0.69 (d0 classes) at Klein. Random-tangent baseline Σ n_P/(p+1) per direction: 0.96–2.0. The excess is never more than about 0.33 above the baseline; several sets are well below it (Klein 0 vs 0.96, q17_cap5 1.35 vs 1.98, q27 0.6 vs 1.22) (review R1). Greedy maximisation inside the kernel reaches t̄ ≤ 2.5 on full pencils (but 4.45 mean, 7.2 max, on the q13_cap5 d0 classes, and 5.2–6.3 on the clean-only near-miss pencils), and per line T ≤ 0.40·T_need at p = 17, 19 and ≤ 0.15·T_need at p = 37 | DATA |
| 8 | Kill criterion | The mean weighted load at primes exceeds the unweighted one by 0–1.77 per direction (random H). The literal criterion "weighted within 1 of unweighted" is **not met** for random H at p = 7, 13, 17, 19, 37 (excess up to 0.77 over 1) nor for greedy H (up to about 1.5 over 1 on full pencils); it holds only at p = 11 (review R3). The excess is O(1) and at or below chance, against ā − h = Θ(p). The A2* threshold moves by 0.82–0.84 directions for t̄ = 1.5, and Prop U's by 0.5. **KILL in substance**: a reviewer-accepted judgement, not the literal criterion | DATA + SOLID arithmetic |
| 9 | Char-3 control (q = 9, 27) | t̄ = 0.55–1.8 against baselines 1.0–1.6. The q = 27 54-set has t̄ ≈ 0.6 < 1.22, and 98 % of its 3-secant points are tangencies at centres (the 3-secants run through a few points of A whose dual lines are components of H). Tangency weights show no characteristic effect: alignment in char 3 (W40 Prop C3) does not come with tangency | DATA |

---

## 1. Theorem A2*-W

**Theorem A2*-W (SOLID).** Let H, M', Z be as above, with |M'| > h. Define

  W = Σ_{Q ∈ A∖𝒞} Σ_{m ∈ M', Q on a secant of slope m} I_{(y₀−x₀m, m)}(L_Q, H) + Σ_{Q∈𝒞} #{m ∈ M' : Q on a secant of slope m},

and T = W − Σ_m a_m ≥ 0. Then

  **|M'|(ā − h) + T ≤ h(|A| − h).**

*Proof.* For a non-centre Q, η_Q ≢ 0 has degree ≤ h. The intersection multiplicity of the line L_Q with H at
L_Q(m) equals ord_{t=m} η_Q (definition of I for a line). So Q contributes Σ_m ord_m η_Q ≤ deg η_Q ≤ h. Each of the
z ≤ h centres contributes ≤ |M'|. Then W ≤ h(|A| − z) + z|M'| ≤ h|A| + h(|M'| − h), as in A2*. Every pair has
I ≥ 1, so W = Σ a_m + T with T ≥ 0. ∎

For the A2 polynomial (W40 §1 Corollary), ā − h = e − ρ̄ − (k−1)ū, which gives the form in §0 row 1. A2* is the case
T = 0. Weights can only help the inequality. The question is how large T can be and whether a construction forces
it.

Data check: `tw.py` asserts W ≤ h(|A| − z) + z|M'| for every analysed H (over 6 000 curves on 1 653 line/mode cases). There were 0
violations. This is a code check, since the inequality is a theorem.

## 2. Prop UT and Cor H: where the excess lives

**Prop UT (SOLID).** Let P = (c,m) ∈ Z, with s_P = mult_P H ≥ 1 and r_P = ord_{X=c} H(X,m).
(a) For every line L through P that is not a component of H, I_P(L,H) ≥ s_P, with equality iff L ∉ TC_P, the
    tangent cone (the zero set of the lowest-degree form H_{s_P} at P; at most s_P lines).
(b) The horizontal line Y = m is in TC_P iff r_P > s_P.
(c) So Σ_{Q ∈ A∩ℓ_P ∖ 𝒞} I_P(L_Q,H) ≤ n_P s_P + E_P, with E_P = Σ_{Q∈A∖𝒞, L_Q ∈ TC_P} (I_P(L_Q,H) − s_P). At most
    s_P − [r_P > s_P] points Q contribute to E_P.
(d) a^w_m := Σ over the pairs of slope m of the weight ≤ Σ_P n_P r_P + E_m ≤ C·h + E_m, with E_m = Σ_{P on Y=m} E_P
    (using Σ_P r_P ≤ deg H(X,m) ≤ h).

*Proof.* (a) Parametrise L as P + tv. Then H(P + tv) = t^{s_P}H_{s_P}(v) + O(t^{s_P+1}), so the order is s_P iff
H_{s_P}(v) ≠ 0. (b) Take v = (1,0): r_P = ord_t H(c+t, m). (c) and (d) follow, with s_P ≤ r_P. ∎

So Prop U (W40) is exactly the case E ≡ 0: weights ≤ r_P give a_m ≤ Ch. The new freedom is E_m, the excess along
tangent-cone lines through A-points that are not horizontal.

**Cor H (SOLID).** Suppose H(X,m) = ∏_c (X − c)^{μ_m(c)} for m ∈ M'. This is the A2 / Lemma-T shape (W40 Prop E
(iii)), with μ = (0,1,2,1) on n = (1,2,3,4) at C = 4. If P is smooth and μ_m(c) ≥ 2, then r_P = μ ≥ 2 > 1 = s_P.
By (b) the unique tangent at P is Y = m, the dual of R_m ∉ A, so E_P = 0 and every A-point on the 3-secant gets
weight exactly 1. If P is singular, then s_P ≤ r_P = μ, which is covered by Prop U up to the tangent-cone excess.

So **the multiplicity that the Lemma-T construction forces is spent on the direction point R_m** and contributes
zero excess at A-points. Tangencies at A-points are not excluded, only not forced: they come from two sources, and
the construction controls neither:
- simple roots (2- and 4-secants at C = 4) whose tangent happens to pass through an A-point (one linear condition on
  H each);
- tangent cones at singular points.

Data (`cls` fields in data/tw*.json): over all secant points of the random least-degree curves, 'horizontal'
(tangent point R_m) is 1.7–11.6 %, 'singular' is 0–9 % (largest at q = 9 3-secants, 9 %; at most 1.7 % at primes), and
'tangent at a non-centre A-point' is 4–33 %. That last figure is at the chance level n_P/(q+1) at every q (e.g.
p = 37: 8 %, against n_P/38 ≈ 5–13 %).

## 3. Formal ceilings: R1 is a real gap, but only formally

Theorem A2*-W contradicts only if |M'|(ā − h) + T > h(|A| − h). Put t̄ = T/|M'|. With ā ≤ Ch:

  |M'| > min_h max(h, h(|A| − h)/((C−1)h + t̄)).

**Simple contact.** Assume every tangent-cone line through an A-point has I − s_P ≤ 1. Then E_m ≤ Σ_P r_P ≤ h,
a^w_m ≤ (C+1)h, and the ceiling is min_h max(h, (|A| − h)/C) = **|A|/(C+1)**. At the C = 4 centre (|A| = 2p+1)
this is 0.40p, against |A|/C = 0.50p (`t3_thresholds.py` (1)). With flexes (I − s ≥ 2), Prop UT gives no
per-direction bound beyond Bezout per Q. The total flex excess of a reduced classical curve without line
components is ≤ 3h(h−2) (Hessian count, standard for p > h; not re-proved here), which can still be Θ(p) per
direction. So **weighted counts are not covered by any ceiling at the level of Prop U.** Gap R1 is genuine as a
formal statement.

**A2* threshold (C = 4 centre, d0 = 0).** Here h = f = (p+1)/3, all secants are 4-secants with simple roots, and
ā − h = e = p+1. A2*-W gives

  |M'| ≤ f(2p+1−f)/(p+1+t̄) = (p+1)(5p+2)/(9(p+1+t̄)) = 5p/9 + 2/9 − (5/9)t̄ + O(1/p)

(corrected in review R2: f(2p+1−f) = (p+1)(5p+2)/9, not 5(p+1)²/9; `t3_thresholds.py` already used the correct
expression, so its printed numbers are right).

- t̄ = 1.5: 5p/9 − 0.83 (`t3` (2): shifts 0.816, 0.832, 0.833 at p = 101, 1009, 10007; 0.85–1.04 at d0 = 10).
- t̄ = f, i.e. every 4-secant point a simple tangency at one of its own A-points: (5p+2)/12 ≈ 0.417p.

So the effective threshold lies between |A|/C ≈ p/2 and 5p/9 + O(d0), as the brief asked to check. It sits only
(5/9)t̄ below 5p/9 for t̄ = O(1), and it falls below p/2 only if t̄ is of order p.

**What t̄ ≈ Θ(p) would mean (Prop LC; rank statement SOLID but trivial, cost reading HEURISTIC, review R4).** Let
𝓗 be a d-dimensional linear family of curves through Z. For P ∈ Z and Q ∈ A ∩ ℓ_P, the tangency condition
λ_{P,Q}(H) = H_Y(P) − x₀H_X(P) = 0 (i.e. (d/dt)η_Q(m) = 0) is linear in H. For any H ∈ 𝓗∖0, the satisfied
conditions Λ_H restricted to 𝓗 vanish at H, so they lie in H^⊥ and have rank ≤ d − 1 (that is the whole proof).
HEURISTIC reading: |Λ_H| ≫ d forces many λ_{P,Q} to be linearly dependent on 𝓗; this does not bound |Λ_H|, since
chance tangencies are free (the baseline). Geometrically (for reflexive H, e.g. p > h, at smooth points P of H):
L_Q tangent to H at P ⟺ the primal secant ℓ_P touches the dual curve H^∨ (class ≤ h(h−1)) at Q. So T ≈ |M'|h means:
**the contact points of the M'-secants with one envelope curve of class ≤ h² lie in A**. This is a structure
statement on S of the same kind as W40 Prop E (C-secants as fibres of one dual curve) and W33's S*. No mechanism
forcing it is known, and Cor H shows that the Lemma-T construction does not supply it.

**Dimension heuristic (HEURISTIC).** Suppose the secant dual points are in general position for degree h, and
tangency conditions are generic. Then a kernel of dimension N(h) − |Z| buys at most N(h) − |Z| tangencies (each
worth 1), or at most 2 per condition for double points (already inside Prop U). Take the C = 4 centre with |M'| = p,
σ = βp secants per direction and a_m = e + σ. The weighted margin p(e + βp) + γ(N(h) − βp²) − h|A| is then
negative on the whole range of h < p where a curve exists: max = −0.27p² at p = 101 (→ −0.30p² asymptotically;
β = 1/3), −0.50p² (β = 1/2), no
admissible h (β = 2/3), for γ = 1 and 2 (`t3` (3)). Tangency weights do not substitute for a curve below the
dimension count. That is the W40 §2 barrier (h_min ≈ 0.82p against h_need ≈ 0.54p) unchanged.

## 4. Multiplicity profile on the test sets (DATA)

Method (`tw.py`). For each line with w ≥ 1 (all lines at q ≤ 11; samples of 40/24/20/12/5 lines at q = 13/17/19/
27/37; fixed seeds):
- M' = all clean directions ('all'); the largest d0 class ('d0class'); or, for the near-miss sets, every direction
  with R_m ∉ S ('allR'). Near-miss sets have lines of size 0 and 5–6, so they have only 3–5 clean directions per
  line. The Bezout count does not need cleanness, so 'allR' (16–18 directions) is the meaningful test at
  p = 17, 19.
- h0 = the least degree of a curve through Z with H(X,m) ≢ 0 on M'. The kernel K has dimension dimK.
- Weighted loads, from the multiplicity of the root m of η_Q, for 3 random H ∈ K and for a greedy H. The greedy H
  is found by imposing tangency conditions λ_{P,Q} in random order while the solution space keeps dimension ≥ 2 (3
  restarts) and keeping the best.
- Baseline: Σ_P n_P/(q+1). This is the expectation if the tangent point of each secant point were uniform on its
  line.
- T_need = max_z [h(|A| − z) + z|M'|] − Σa + 1, the excess a contradiction at h0 would need.

Columns: mean |M'|, h0, dimK; ā; t̄ (random, mean and max over curves); baseline per direction; t̄ (greedy);
max over lines of T_greedy/T_need; max_m a^w_m/(Ch); mean Bezout fill Σa/budget, unweighted → weighted; mean
t̄/(ā − h0).

| set | q | C | M' | lines | \|M'\| | h0 | dimK | ā | t̄ rand (max) | baseline | t̄ greedy | max T_gr/T_need | max a^w/(Ch) | fill unw → w | t̄/(ā−h) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q7_cap4 | 7 | 4 | all | 57 | 5.75 | 5.5 | 4.7 | 10.2 | 1.18 (2.57) | 1.28 | 1.69 | 0.82 | 0.92 | 0.76 → 0.85 | 0.26 |
| q7_cap4 | 7 | 4 | d0class | 50 | 3.9 | 4.6 | 4.8 | 10.5 | 1.41 (3.67) | 1.31 | 2.59 | 0.70 | **1.17** | 0.63 → 0.72 | 0.24 |
| Klein q11_cap4 | 11 | 4 | all | 133 | 10.1 | 6.1 | 1.6 | 11.5 | **0.00 (0.00)** | 0.96 | 0.00 | 0 | 0.56 | 0.97 → 0.97 | 0 |
| Klein q11_cap4 | 11 | 4 | d0class | 133 | 7.6 | 5.8 | 2.9 | 11.6 | 0.69 (2.25) | 0.97 | 1.18 | 0.50 | 1.00 | 0.82 → 0.86 | 0.11 |
| q13_cap5 | 13 | 5 | all | 40 | 11.8 | 12.2 | 6.5 | 21.2 | 1.70 (2.58) | 1.51 | 2.46 | 0.57 | 0.53 | 0.76 → 0.82 | 0.19 |
| near-miss p17 s36 seed1 | 17 | 4 | allR | 24 | 15.9 | 15.0 | 8.8 | 25.0 | 1.51 (2.18) | 1.39 | 2.17 | 0.40 | 0.65 | 0.78 → 0.83 | 0.15 |
| near-miss p17 s36 seed2 | 17 | 4 | allR | 24 | 16.2 | 15.3 | 8.2 | 25.5 | 1.54 (2.38) | 1.42 | 2.04 | 0.33 | 0.57 | 0.79 → 0.84 | 0.15 |
| near-miss p19 s41 seed1 | 19 | 4 | allR | 20 | 17.7 | 17.4 | 11.6 | 29.3 | 1.62 (2.26) | 1.47 | 2.46 | 0.38 | 0.57 | 0.77 → 0.81 | 0.14 |
| near-miss p19 s41 seed2 | 19 | 4 | allR | 20 | 18.1 | 17.3 | 6.5 | 29.6 | 1.60 (2.47) | 1.48 | 2.12 | 0.31 | 0.57 | 0.79 → 0.84 | 0.13 |
| near-miss p17 (clean only) | 17 | 4 | all | 22–24 | 4.6–5.5 | 9.9–10.5 | 24–27 | 25–26 | 1.57–1.77 (3.5) | 1.40–1.44 | 5.2–5.4 | 0.19–0.23 | 0.92 | 0.35–0.40 → 0.37–0.43 | 0.10–0.12 |
| near-miss p19 (clean only) | 19 | 4 | all | 16–19 | 4.1–4.3 | 11.0–11.5 | 37–43 | 29.6–29.8 | 1.60–1.61 (3.0) | 1.48–1.49 | 6.3 | 0.17 | 0.85 | 0.27–0.30 → 0.29–0.31 | 0.09 |
| q17_cap5 | 17 | 5 | all | 24 | 15.4 | 16.9 | 8.6 | 35.7 | 1.35 (3.08) | 1.98 | 1.91 | 0.29 | 0.57 | 0.78 → 0.81 | 0.08 |
| q19_cap5 | 19 | 5 | all | 20 | 16.9 | 18.6 | 8.5 | 40.0 | 1.77 (2.77) | 2.00 | 2.43 | 0.27 | 0.58 | 0.77 → 0.80 | 0.08 |
| p37_cap5 | 37 | 5 | all | 5 | 36.2 | 35.2 | 11.2 | 56.6 | 1.56 (1.87) | 1.49 | 2.04 | 0.15 | 0.40 | 0.77 → 0.80 | 0.07 |
| q9_sets[0] | 9 | 4 | all / d0 | 91 | 8.0 / 5.5 | 6.3 / 5.1 | 3.8 / 4.0 | 10.4 | 0.76 / 0.88 (2.3) | 1.04 | 1.14 / 1.54 | 0.49 / 0.55 | 0.71 / 1.00 | 0.80 → 0.86 | 0.19 / 0.16 |
| q9_sets[6] | 9 | 4 | all / d0 | 91 | 7.6 / 7.3 | 8.3 / 7.7 | 7.5 / 5.2 | 15.9 | 1.79 / 1.66 (3.4) | 1.59 | 3.0 / 2.7 | 0.80 | 0.86 / 0.92 | 0.74 → 0.82 | 0.24 / 0.21 |
| q9_sets[10] | 9 | 4 | all / d0 | 91 | 7.9 / 7.0 | 7.2 / 6.1 | 4.7 / 1.5 | 12.3 | 1.13 / 0.71 (2.9) | 1.23 | 1.53 / 0.86 | 0.65 / 0.40 | 0.69 / 0.75 | 0.81 → 0.88 | 0.22 / 0.12 |
| q9_sets[20] | 9 | 4 | all / d0 | 91 | 7.8 / 5.6 | 7.8 / 7.2 | 5.9 / 9.1 | 13.6 | 1.50 / 1.70 (4.0) | 1.36–1.40 | 2.0 / 3.6 | 0.79 / 0.64 | 0.80 / **1.06** | 0.76 → 0.85 | 0.26 / 0.25 |
| q27_54set | 27 | 4 | all / d0 | 12 | 25.7 / 23.0 | 18.8 / 18.5 | 3.8 / 4.2 | 34.1 | 0.60 / 0.55 (1.67) | 1.22 | 0.83 / 0.97 | 0.18 / 0.20 | 0.53 | 0.89 → 0.90 | 0.04 |

(The full machine table with class fractions is data/t2_table.md; d0-class rows for the near-miss and cap-5 sets
are there as well.)

Readings:
1. **Chance level (corrected in review R1).** The random-H excess t̄ is never more than about 0.33 above the
   random-tangent baseline Σ n_P/(q+1) (the maximum is on the clean-only near-miss pencils, 1.77 vs 1.44); several
   sets are well below it (Klein 0 vs 0.96, q17_cap5 1.35 vs 1.98, q27 0.6 vs 1.22).
   At the C = 4 centre the baseline tends to a_m/(p+1) ≈ 4/3 (a_m ≈ e + σ ≈ 4p/3). At C = 5 it is about 2. It
   does not grow with p (p = 17 → 37: 1.4–2.0 → 1.5).
2. **Greedy tangency buys about dimK.** The mean greedy gain over random is 1–18 per line (21–33 on the degenerate clean-only near-miss pencils with dimK 24–43), of the order of dimK (`t2`
   column "greedy gain"; it exceeds dimK − 1 on part of the lines through chance coincidences of probability
   ≈ 1/q per condition). The best per-line ratio T_greedy/T_need decreases with p: 0.82 (q = 7), 0.5 (11),
   0.57 (13), 0.29–0.40 (17), 0.27–0.38 (19), 0.15 (37). No line comes close to a weighted contradiction, as the
   theorem requires.
3. **a^w_m > Ch occurs**, but only at q ≤ 9 with small h: 1.17 (q7_cap4, d0 class) and 1.06 (q9_sets[20], d0
   class). At primes ≥ 11 the maximum is 1.00 (Klein, d0 class), and at p ≥ 13 it is ≤ 0.65 except on the
   degenerate clean-only near-miss pencils (0.85–0.92, with |M'| ≈ 4 < h). So per-direction loads can exceed Ch,
   as the brief anticipated, but this does not survive averaging.
4. **Klein is Bezout-saturated.**
   - On all 133 lines, with M' = all clean directions, T = 0 for every random and greedy curve.
   - On the 28 w = 3 lines and the 21 w = 4 lines the unweighted count already equals the budget (Σa = 90 = 5·18,
     68 = 4·17). Every A-point lies on exactly h0 secants with slope in M', so η_Q has h0 simple roots and no
     tangency is possible.
   - On the w = 1 lines, Σa = 140 with budget 140–152 (z = 0, 2, 3 centres), and still T = 0: the tangent points
     avoid A.
   - This is structure (PSL(2,7)) working against the weights, not for them.
5. **Prime near-misses look random.** At p = 17, 19 (s = 36, 41) the profile is 77–80 % 'other' (tangent point
   not in A), 15–17 % tangent at A (chance n_P/(p+1) ≈ 12–20 %), 3–6 % horizontal and ≤ 0.4 % singular.
   Relative shift t̄/(ā − h0) = 0.13–0.15.
6. **Char 3 shows no tangency effect.**
   - The q = 27 54-set has the lowest t̄ (0.55–0.60, against a baseline of 1.22).
   - 98–99 % of its 3-secant points are tangencies at centres: H contains the dual lines of a few A-points, and the
     3-secants pass through them.
   - The q = 9 sets sit at the baseline.
   - Alignment in characteristic dividing C−1 (W40 Prop C3) already violates A2* without weights, and the weights
     add nothing there either.

**Kill criterion.** The mean weighted load exceeds the unweighted one by:
- 1.18–1.41 at p = 7;
- 0–0.69 at p = 11;
- 1.70 at p = 13;
- 1.35–1.77 at p = 17, 19 (allR: 1.51–1.62);
- 1.56 at p = 37.

As literally stated ("within 1"), the criterion is **not met** (review R3): it holds only at p = 11; for random H
the excess exceeds 1 by up to 0.77 at p = 7, 13, 17, 19, 37 (values 1.18–1.77), and for greedy H by up to about 1.5
on full pencils (q13_cap5 d0-class greedy t̄ = 4.45 mean, 7.2 max; clean-only near-miss greedy t̄ = 5.2–6.3). But
every random-H value is at or below the chance baseline + 0.33 and O(1), while ā − h is Θ(p). The threshold effect
is (5/9)t̄ ≈ 0.8 directions for A2* and ≈ 0.5 for Prop U (`t3`). **KILL in substance** (a judgement accepted by the
review, not the literal criterion).

## 5. Conclusion

The tangency-weighted count is a valid refinement (Theorem A2*-W). Formally it escapes Prop U: under simple
contact the ceiling drops to |A|/(C+1), and lower with flexes, so the scope correction R1 of the W40 review was
right. But:
- Cor H shows that the Lemma-T/A2 construction places all of its forced multiplicity on the horizontal tangent,
  whose primal point is R_m ∉ S. The forced multiplicity therefore contributes zero excess at A-points; tangencies
  at simple roots and at singular points are not excluded, only not forced.
- Prop LC (cost reading HEURISTIC) suggests that excess beyond chance costs one linear condition per unit. Large excess needs the contact points
  of the M'-secants with one envelope curve to lie in A, which is a structure statement of S* type.
- The dimension heuristic says tangencies bought by linear algebra never close the margin.
- The data put t̄ at or below the chance level a_m/(p+1) ≈ 1–2 (never more than about 0.33 above it) on every
  prime set, including the p = 17 and 19 near-misses,
  the cap-5 sets up to p = 37, q7_cap4 and Klein (where t̄ = 0, because Bezout is already saturated).

The weighted A2* threshold is 5p/9 + 2/9 − (5/9)t̄ + O(d0) ≈ 5p/9 − 0.8. It is above |A|/C = p/2 and below 5p/9 + O(d0),
but less than one direction below the unweighted value.

ROUTE TO PROOF: no — tangency weights add only an O(1) excess per direction, at or below the chance level
a_m/(p+1) ≈ 1–2 (measured at p = 7–37 and q = 9, 27). The multiplicity forced by the Lemma-T construction
contributes zero excess at A-points: it sits on the horizontal tangent R_m (Cor H); tangencies at simple roots and
singular points are not excluded, only not forced. Excess of order p would need the M'-secants to touch one envelope curve at points of
A, which is an unproved S*-type structure statement. So the A2* threshold moves from 5p/9 by less than one
direction.

### BARRIERS_INDEX row draft
| Tangency-weighted Bezout count (A2*/Lemma-T pairs weighted by the intersection multiplicity of the dual line η_Q with H) | barrier (reduction + data): valid refinement \|M'\|(ā−h) + T ≤ h(\|A\|−h); formally escapes Prop U (ceiling \|A\|/(C+1) under simple contact, lower with flexes; A2* d0 = 0 would drop to (5p+2)/12 if every 4-secant point were a tangency at an A-point; threshold 5p/9 + 2/9 − (5/9)t̄); but the Lemma-T multiplicities sit on the horizontal tangent (primal point R_m ∉ S), so the forced multiplicity contributes no excess at A-points; tangency cost one linear condition per unit (Prop LC, heuristic reading); measured excess O(1), never more than ≈ 0.33 above the chance level a_m/(p+1) ≈ 1–2 per direction and often below it (Klein 0 vs 0.96, q17_cap5 1.35 vs 1.98, q27 0.6 vs 1.22) at p = 7–37 and q = 9, 27; A2* threshold moves by ≈ 0.8 directions | 2026-12-13_wave42_tangency_bezout |

### TRIED_LOG entry draft

### W42-tangency-bezout — Tangency-weighted Bezout count (gap R1 of W40 Prop U): weighted A2*, local excess structure, multiplicity profiles
- **Wave / dir:** wave 42, `2026-12-13_wave42_tangency_bezout/` (memo.md; scripts/tw.py, t2_table.py, t3_thresholds.py; data/tw.json, tw_allR.json, tw_cap5.json, t2_table.md, t3_thresholds.txt, run logs). Reviewed (review.md).
- **Direction:** NO (lower bound) via W37/W40 Theorem A2*; closes the "tangency-multiplicity weights" gap listed in W40-defect-ilp; reduction + data (novelty: not found in the repo / literature read)
- **Method & exact parameters:**
  - Theorem A2*-W: pairs (Q, m) weighted by ord_m η_Q = I_P(L_Q, H); Prop UT (tangent cones, horizontal line ⟺ r_P > s_P); Cor H (the Lemma-T shape puts its multiplicity on R_m); formal ceilings (simple contact → |A|/(C+1); A2* d0 = 0 → 5p/9 + 2/9 − (5/9)t̄); Prop LC (tangency conditions are linear, rank ≤ dim − 1); general-position dimension heuristic at the C = 4 centre (β = 1/3, 1/2, 2/3; γ = 1, 2; p = 101, 1009, 10007).
  - Data: least-degree curves through all secant dual points of each line's clean pencils (also the largest d0 class; all R_m ∉ S for the near-miss sets): 3 random kernel elements plus a greedy tangency-maximising element (3 restarts). Measured: exact weighted loads, singular / horizontal / tangent-at-A / tangent-at-centre profile, baseline Σn_P/(q+1), T_need.
  - Sets: q7_cap4, Klein q11_cap4, q13_cap5, q17_cap5, q19_cap5, p37 cap-5 (77 points), W40 near-miss p = 17 s = 36 and p = 19 s = 41 (2 seeds each), q = 9 sets_q9[0,6,10,20], q = 27 54-set. All lines at q ≤ 11; 40/24/20/12/5 sampled lines at q = 13/17/19/27/37.
  - About 10 CPU-minutes, one core, nice 19.
- **Outcome:**
  - SOLID: |M'|(ā − h) + T ≤ h(|A| − h) (|M'| > h), T = tangency excess. A2* is T = 0.
  - SOLID: a^w_m ≤ Σ_P n_P r_P + E_m ≤ Ch + E_m, where E_m is the tangent-cone excess at A-points. The horizontal line Y = m is in the tangent cone iff r_P > s_P.
  - SOLID (Cor H): for H(X,m) = ∏(X−c)^μ (A2 / Lemma-T shape), every smooth point with μ ≥ 2 has horizontal tangent (primal point R_m ∉ S). The forced multiplicity gives zero excess at A-points; tangencies at simple roots and singular points are not excluded, only not forced.
  - SOLID (formal): with simple contact the weighted ceiling is |A|/(C+1) (0.40p at the C = 4 centre, against 0.50p). A2* at d0 = 0 becomes 5p/9 + 2/9 − (5/9)t̄ + O(1/p), and would reach (5p+2)/12 if every 4-secant point were a tangency at an A-point. So R1 is a genuine formal gap.
  - Prop LC: rank ≤ dim − 1 is SOLID but trivial; "tangency costs one linear condition per unit" is HEURISTIC. Excess of order p would need the contact points of the M'-secants with one envelope curve (dual of H) to lie in A (at smooth points, mod reflexivity): S*-type.
  - HEURISTIC: in general position the weighted margin is ≤ −0.27p² (p = 101; → −0.30p² asymptotically) for every admissible h < p at the C = 4 centre.
  - DATA: random-H excess per direction t̄ = 1.18–1.77 at primes 7, 13–37 (near-miss p = 17, 19 allR: 1.51–1.62) and 0.00 / 0.69 at Klein. Random-tangent baseline 0.96–2.0; never more than ≈ 0.33 above it, several sets well below (Klein 0 vs 0.96, q17_cap5 1.35 vs 1.98, q27 0.6 vs 1.22). Greedy t̄ ≤ 2.5 on full pencils; q13_cap5 d0-class greedy 4.45 mean (7.2 max); clean-only near-miss greedy 5.2–6.3. max per-line T_greedy/T_need = 0.82 (7), 0.5 (11), 0.57 (13), ≤ 0.40 (17, 19), 0.15 (37). a^w_m > Ch only at q ≤ 9 (1.17, 1.06). Klein is Bezout-saturated (Σa = budget on all w = 3, 4 lines, T = 0 on all 133). q = 27 t̄ ≈ 0.6 < baseline 1.22, with 3-secant points 98 % tangent at centres. No characteristic effect.
  - Kill criterion (weighted within 1 of unweighted): literally NOT met (holds only at p = 11; random H exceeds 1 by up to 0.77 at p = 7, 13, 17, 19, 37; greedy H by up to ≈ 1.5 on full pencils). KILL in substance (reviewer-accepted judgement): the excess is O(1) and at or below chance. The A2* threshold moves ≈ 0.8 directions.
  - ROUTE TO PROOF: no.
- **Why it stopped:** the weights are only as strong as a construction that forces tangency at points of A. The Lemma-T construction forces its multiplicities onto R_m (Cor H). Heuristically, linear algebra buys one unit per condition (Prop LC). Large excess is an envelope-curve structure statement of S* type. The measured excess is O(1), at or below chance, against the Θ(p) needed.
- **Untried variants:** weights from singular points forced by a construction (e.g. requiring H singular at 3-secant points, 3 conditions per point, gain ≤ n_P per 2 extra conditions; covered by Prop U up to the tangent-cone excess); several lines at once, with tangency between the dual curves of different lines; incidences with off-S points (the second gap in Prop U); exact flex-excess census on the greedy curves; tangency-weighted counts on structured near-centre prime families (unions of cubic images, p ≥ 101).
