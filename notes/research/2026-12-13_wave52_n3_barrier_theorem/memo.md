# Wave 52: an exact decomposition of N3 of the dual load, and a reformulation of "N3 = O_C(1)" as an 8-point completion count

Status: research memo, reviewed (review.md); NO-route memo, not a barrier theorem and not a reduction: Theorem 1 is an exact form of W44 heuristic H by a standard technique (not found in the repo / literature read); "Theorem 4" is a geometric reformulation of the same U³ count, and "Conjecture B3" is the already-open ρ₃ → 0 (Barrier F-energy / LF) renamed. Review edits R1–R9 applied.

Lens: try to prove unconditionally that N3(dual load) = O_C(1) for every (1..C)-set in PG(2,p). That would be a barrier for every fixed-order d = 3 Gowers statement T1. The suggested route: count 8-tuples of S whose dual cube system has rank < 8, with X_ε = −B(ε)/A(ε) for A, B affine in ε. Sources: W44 (shear dictionary, reflection identity, heuristic H), W46 (Thm A/B), W49 (exact N3 on the p = 59..193 witnesses, and the sketch of this route).

**Summary of outcome.**
- **(1) Exact identity (solid; the exact four-locus form of W44 heuristic H, by standard inclusion–exclusion over trivial kernel loci).** N3 = 3Φ_E + Φ_H − Ω + R_gen. Φ_E is the elation correlation sum (it contains the "3" exactly). Φ_H is the harmonic-homology sum (the "+1 for even h"). Ω is an explicit overlap term of size O_C(p^{−2}). R_gen is the generic remainder.
  - Unconditionally, 1 ≤ Φ_E ≤ N2, 0 ≤ Φ_H ≤ N2 and N2 ≤ C²(1 + O(C/p)).
  - So W44's heuristic H holds exactly up to R_gen. Confirmed independently by the reviewer to 12 digits at p = 5, 7.
- **(2) Configuration lemma (solid).** It makes the hint precise: the rank-deficient 8-tuples are the vertex images of a determinantal quadratic map. For seven points of S whose system has rank 7, there is at most one consistent eighth point (a completion); random 7-tuples complete about half the time (reviewer: 16/30 at p = 11).
- **(3) Proposition 4: a reformulation (arithmetic correct, modulo one numerically checked count), not a reduction to an independent problem.**
  - N3/p² = Comp(S)/(p⁷v⁴) + O_C(1/p), where Comp(S) is the number of 8-point completion configurations inside S. Comp(S) is the d = 1 main term of the U³ count itself.
  - So, for families with C fixed and p → ∞, the d = 3 T1 is equivalent to a positive proportion of completions, Comp(S) ≥ δp⁷.
  - N3 = O_C(1) is equivalent to an equidistribution statement for Comp(S), at the scale p⁶.
- **(4) The completion bound itself is NOT proved.**
  - The trivial bound is Comp ≤ s⁷. Every reorganisation I tried returns to the same completion problem: it is the missing step "bounded loads ⇒ intermediate-scale structure" in another form.
  - Global quadratic phases are excluded (Prop 6, solid). Nil/local quadratics are not (the W44 T2 gap).
- **(5) Numerics.**
  - The identity was checked exactly at p = 3, 5, 7.
  - On all 19 witnesses p = 59..193, R_gen ∈ [+0.0004, +0.026] and p·R_gen ∈ [0.04, 2.54]. The N3 values reproduce W49 to all digits.
  - Conic graphs give R_gen = −1.98/p to −1.99/p at every p tested.
  - Adversarial maximisation of R_gen over (0..C)-sets: the maximum falls from 3.66 (p = 11) to 0.0167 (p = 47). Random sets give 0.009–0.08.
  - Char-3 controls: Baer R_gen = 22.8, unital 5.25, two-graph q = 27 0.098. The Baer value is explained exactly by W44's periodicity (N3 = 9·N3(G/F₃²)); the split into Φ_E and R_gen is bookkeeping.

ROUTE TO PROOF: no. Details in §7.

---

## 1. Setting and notation

- p is an odd prime. Everything in §§2–4 holds verbatim for G = F_q² with q odd; that is how the char-3 controls are computed.
- S ⊂ PG(2,p), V_∞ = (0:1:0), S' = S \ {V_∞}.
- Dual chart G = F_p² ∋ z = (m, b) ↔ line y = mx + b. h(z) = |S ∩ line|, μ = mean h, f = h − μ, v = E f².
- T = Σ_{x,h1,h2,h3 ∈ G} Π_{ε∈{0,1}³} f(x + ε·h). N3 = T/(|G|³v⁴) (the W44/W49 normalisation; ρ3⁸ = N3/|G|).
- Each P ∈ S' has a direction vector ξ_P ∈ {(X,1) : X ∈ F_p} ∪ {(1,0)} and a value Y_P with P* := {lines through P} = {z : ξ_P·z = Y_P}.
  - Affine P = (X,Y): ξ = (X,1). P = (1:Y:0): ξ = (1,0), value Y.
  - "Column" col(X) = points of S' with direction X, n_X = |col(X)|, which is ≤ C when every line through V_∞ carries ≤ C points of S.
- A = the affine functions on the cube {0,1}³ (dimension 4). K = A^⊥ ⊂ F_p⁸ (dimension 4, spanned by the Walsh vectors χ12, χ13, χ23, χ123).
- For X ∈ (P¹)⁸: D(X) = {α ∈ F_p⁸ : Σ_ε α_ε ξ_{X_ε} ⊗ (1,ε) = 0}. For affine X this is D(X) = (A + X·A)^⊥. D*(X) = the vectors of D(X) with all coordinates ≠ 0. d(X) = dim D(X) = 8 − rank of the 8×8 incidence system "line x + ε·h passes through P_ε".

## 2. Lemma 1 (Fourier and 8-tuple forms of T) — solid

For w ≠ 0 write w = αξ_X (unique). Then f̂(w) := Σ_z f(z)e(−w·z/p) = p Σ_{P∈col(X)} e(−αY_P/p), and f̂(0) = 0. Moreover

T = |G|^{−4} Σ_{(u,v)∈K×K} Π_ε f̂(u_ε, v_ε) = Σ_{P∈S'^8} Σ_{α∈D*(X_P)} e(−α·Y_P/p).

*Proof.*
- The line sum over P* = {ξ_P·z = Y_P} of e(−w·z/p) equals p·e(−αY_P/p) if w = αξ_P, and 0 otherwise.
- Fourier inversion in Π f(x + ε·h) and summation over (x,h) ∈ F_p⁸ forces Σ_ε w_ε ⊗ (1,ε) = 0. In coordinates w_ε = (u_ε, v_ε) this says u, v ∈ K.
- Substituting the formula for f̂ and noting |G|^{−4}p⁸ = 1 gives the second form, because w_ε = α_ε ξ_{X_ε} with α_ε ≠ 0. ∎

*Check:* `scripts/wsum_check.py`.
- p = 3: brute-force definition = FFT (14.2350904831625 both).
- p = 5, 7: the K×K sum equals the FFT value to ≥ 13 digits on 6 sets (`out/wsum_p7.jsonl`).

## 3. Lemma 2 (configuration lemma) — solid

Let X ∈ F_p⁸ be affine directions and Y ∈ F_p⁸.
- (a) d(X) ≥ 1 iff there are affine A, B on F_p³, not both zero on the cube, with A(ε)X_ε + B(ε) = 0 for all ε. That is, X_ε = −B(ε)/A(ε) where A(ε) ≠ 0, and X_ε is free where A(ε) = B(ε) = 0.
- (b) Y ⊥ D(X) (consistency) iff Y ∈ A + X·A, i.e. Y_ε = b(ε) + m(ε)X_ε for affine m, b. Then P_ε lies on the line y = m(ε)x + b(ε), which is the vertex q_ε of a cube of lines.
- (c) If d = 1 and the tuple is consistent, the cubes through (P_ε) form an affine line {Q + tU}. Equivalently P_ε = Q_ε ∩ Q'_ε for two cubes of lines with Q_ε ≠ Q'_ε. Equivalently, P_ε = [−B(ε) : b(ε)A(ε) − m(ε)B(ε) : A(ε)] is the image of the vertex ε under a quadratic map F_p³ → PG(2,p) whose coordinates are 2×2 minors (A = m' − m, B = b' − b).
- (d) **Completion.** If P_1..P_7 form a 7-point system of rank 7 (not merely "in general position"), there is at most one P_8 with d = 1, full support and consistency: it is the centre Π(P_1..P_7) of the pencil traced by the 111-line along the solution line of cubes.

*Proof.*
- (a) A dependency among the rows (ξ_{X_ε} ⊗ (1,ε)) ⇔ a nonzero vector (u_m, u_b) ∈ F⁴ × F⁴ of the right kernel. That vector gives A(ε) = u_m·(1,ε) and B(ε) = u_b·(1,ε) with X_ε A(ε) + B(ε) = 0.
- (b) Consistency of a linear system ⇔ the right-hand side is orthogonal to the left kernel D(X); and (A + XA)^⊥⊥ = A + XA.
- (c) The kernel direction moves vertex ε along (A(ε), B(ε)) ∥ (1, −X_ε), i.e. inside P_ε*.
- (d) The solution set of the 8 equations lies in the solution line of the first 7 and is nonempty. So it is that line, and every 111-line on it passes through P_8. ∎

*Checks:* `scripts/config_check.py`, `out/config_check.txt`, p = 101.
- 270 random quadratic-map configurations have rank ≤ 7 and are consistent. The script prints "270 / 300": the other 30 draws were skipped because A vanished at a vertex, so they are not configurations of the stated type.
- The completion recovers P_111 in 267/270 cases; the other 3 have a degenerate 7-point system.
- Reviewer check at p = 11: quadratic-map configurations 25/25 have exactly one completion; random 7-tuples of rank 7 complete in 16/30 cases (none in 14). Never more than one.
- Random 8-tuples are rank-deficient with frequency 0.0103 (1/p = 0.0099).

## 4. Theorem 1 (exact decomposition) — solid

This is the exact four-locus form of W44 heuristic H (standard inclusion–exclusion over trivial kernel loci); the identification Φ_E/Φ_H ↔ elations/homologies is W44 Prop 1.

Let V = K×K (the w-space, |V| = p⁸). Define four loci:
- the face loci V_i = {w_{ε+e_i} = −w_ε}, i = 1, 2, 3;
- the antipodal locus V_a = {w_{1−ε} = w_ε}.

Each locus has |G|³ = p⁶ points. Define:
- A(x) = Σ_z f(z)f(z+x) and τ_x = A(x)/A(0);
- B(t) = Σ_z f(z)f(t − z) and c_t = B(t)/A(0);
- N2 = Σ_x τ_x² (the U² statistic) and Q8 = Σ|f̂|⁸/(|G|⁷v⁴);
- R_gen = |G|^{−4} Σ_{w ∈ V∖(V1∪V2∪V3∪Va)} Π f̂(w_ε) / (|G|³v⁴).

Then:
- **N3 = 3Φ_E + Φ_H − Ω + R_gen**, with Φ_E = Σ_{x∈G} τ_x⁴, Φ_H = Σ_{t∈G} c_t⁴ and Ω = 6N2²/|G| − 4Q8.
- 1 ≤ Φ_E ≤ N2, 0 ≤ Φ_H ≤ N2, and R_gen ≥ −4N2 − |Ω|.
- Ω = O(C⁷p⁻⁴ + N2²p⁻²); in particular Ω = O_C(p⁻²) (Q8 ≤ max|f̂|⁴·Σ|f̂|⁴/(p¹⁴v⁴) = O(C⁷p⁻⁴)).
- If every line through V_∞ carries ≤ C points of S and s' = |S'| ≥ p, then v = μ − Σ_X n_X²/p² ≥ μ(1 − C/p) and N2 ≤ C²s'/(pv²) ≤ C²(1 + O(C/p)).

*Proof.*
- **V1.** On V1, w = (β, −β) across e1, and the constraint reduces to Σ_{j=1}^4 β_j = 0 in G. The product is Π|f̂(β_j)|². Then
  Σ_{Σβ=0} Π|f̂(β_j)|² = |G|^{−1} Σ_x (|G|A(x))⁴,
  which gives Φ_E in N3 units. V2 and V3 are the same.
- **V_a.** On V_a the product is Π f̂(w_j)² with Σ_{4 reps} w_j = 0. Σ_w f̂(w)²e(w·x) = |G|·B(±x) gives Φ_H.
- **Overlaps.** The six pairwise intersections are {w = ±γ(one coordinate)} or the analogous 2-orbit families. Each has p⁴ points and sum (Σ|f̂|⁴)², i.e. N2²/|G| in N3 units. The four triple intersections each give Σ|f̂|⁸ (i.e. Q8). The quadruple intersection is {0}. Inclusion–exclusion gives Ω.
- **Bounds.** Φ_E ≥ τ_0⁴ = 1. Since |τ|, |c| ≤ 1 (Cauchy–Schwarz) and Σ_x c_x² = Σ_x τ_x² = N2 (both A and B have Fourier modulus |f̂|²), we get Φ ≤ N2.
- **N2 bound.** Σ|f̂|⁴ = p⁴ Σ_X Σ_{α≠0} |φ̂_X(α)|⁴ ≤ p⁴ Σ_X n_X²·p n_X ≤ p⁵C²s'.
- **Formula for v.** Σh = ps' and Σh² = s'² − Σn_X² + ps'.
- **Lower bound on R_gen.** It follows from T ≥ 0. ∎

*Checks* (`wsum_check.py`, exact at p = 5, 7):
- The V1/V2/V3/Va sums equal Φ_E/Φ_E/Φ_E/Φ_H to 14 digits.
- The overlap term equals Ω.
- rest − overlap = N3 − 3Φ_E − Φ_H, e.g. −0.286409256354689 vs −0.286409256354688.

**Consequences.**
- (i) W44's heuristic H, N3 ≈ 3 + Σc_t⁴ + 3Σ_{t≠0}τ_t⁴, is exact up to R_gen − Ω.
- (ii) "The baseline 3" is literally 3τ_0⁴. "+1 for even h" is c_0⁴ = 1 when h(−z) = h(z), i.e. a harmonic homology with centre V_∞ (W44 Prop 1). Elation correlations add 3Σ_{x≠0}τ_x⁴. Example: conic ∪ its elation image gives Φ_E = 1.1125–1.1209, close to 1 + 2·(1/2)⁴ = 1.125, so N3 = 3.32–3.36.
- (iii) All of this is O_C(1) unconditionally. **N3 = O_C(1) ⇔ R_gen = O_C(1).**

## 5. Stratification of R_gen and Proposition 4 (reformulation)

**Lemma 3 (X-pattern counts).**
- #{X : d(X) ≥ 1} ≤ 8(p+1)⁷. The determinant is multilinear in the ξ_{X_ε} and nonzero; apply Schwartz–Zippel. Solid. Extension from affine X to X ∈ (P¹)⁸: the rank is GL₂-invariant, because (gξ)⊗(1,ε) = (g⊗I)(ξ⊗(1,ε)), so the counts change only by a factor (p+1)/p.
- Every face-type X (X_{ε+e_i} = X_ε) and every antipodal X has d ≥ 2: count dimensions inside V_i, V_a. Solid. So d = 1 tuples never meet the loci.
- Numerical counts at p = 5, 7 (`xstrata.py`, `out/xstrata_p*.txt`), for affine X ∈ F_p⁸:

| d | p = 5 | p = 7 | growth |
|---|---|---|---|
| 0 | 298500 | 4854822 | |
| 1 | 86000 | 880824 | ≈ 1.07p⁷ |
| 2, face | 1800 | 7056 | ≈ p⁴ |
| 2, other | 4160 | 21756 | ≈ 1.3p⁵ |
| 3 | 160 | 336 | = 8p(p−1): X constant except at one vertex |
| 4 | 5 | 7 | X constant |

  - The statement #{X : d = 2} = O(p⁵) is **numerical plus a dimension heuristic**: 2-planes in Gr(2,8) with all 2×2 minors a_1b_2 − a_2b_1 vanishing on the cube give 12 − 7 = 5 dimensions. It is not proved.

**Generic stratum, exactly.**
- For d(X) = 1 with D(X) = ⟨α^X⟩: Σ_{α∈D*} e(−α·Y/p) = p·[α^X·Y = 0] − 1 if α^X has full support, and 0 otherwise.
- Hence T_{d=1} = p·Comp(S) − N1tot. Here:
  - Comp(S) = #{P ∈ S'^8 : d = 1, full support, consistent}. These are the quadratic-map / two-cube configurations of Lemma 2 inside S.
  - N1tot = #{P ∈ S'^8 : d = 1, full support} ≤ C⁸·8(p+1)⁷.
- The d ≥ 2 tuples outside the loci contribute at most C⁸ Σ_{X: d≥2} |D(X)|, which is O_C(p⁷) given Lemma 3.

**Proposition 4 (reformulation; arithmetic correct given the d = 2 count of Lemma 3).** Comp(S) is not an independent quantity: for the load h, Σ_{cubes} Π_ε h(x + ε·h) = Σ_{P∈S'^8} p^{d(X_P)}·[consistent] (Lemma 2), and Comp(S) is the d = 1 main term of that same U³ count. Nothing is removed from the problem; what is added is bookkeeping (the geometric description of the configurations, uniqueness of completion, the bound on the lower strata). For S with all lines through V_∞ carrying ≤ C points and s' ≥ p:
- (a) N3 = Comp(S)/(p⁵v⁴) + O_C(p), i.e. ρ3⁸ = N3/|G| = Comp(S)/(p⁷v⁴) + O_C(1/p).
- (b) Statements about families (p → ∞ with C fixed; constants depend on C⁸): the **d = 3 T1** (‖f‖_{U³} ≥ δ‖f‖₂) holds along a family iff Comp(S) ≥ δ'p⁷ along it: a positive proportion of the 7-tuples of S complete inside S.
  - "d = 3 T1 fails for every (1..C)-family" is equivalent to Comp(S) = o(p⁷) (called "Conjecture B3" in the first draft). This is exactly the already-open "ρ₃ → 0 for (1..C)-sets" (W44/W46; Barrier F-energy / LF), not a new conjecture.
- (c) For families with C fixed, N3 = O_C(1) ⇔ R_gen = O_C(1) ⇔ p·Comp(S) − N1tot + (d = 2 outside the loci) = O_C(p⁶). This is equidistribution of consistency to within a factor 1 + O(1/p) of the random rate 1/p.

Trivially Comp(S) ≤ s'⁷ ≤ C⁷(p+1)⁷: by Lemma 2(d) the eighth point is determined. So unconditionally R_gen ≤ O_C(p²), which is just the trivial N3 ≤ |G|.

**Where primality would enter (heuristic but clean).** The completion map is a rational map with coefficients in the prime field.
- So any sub-geometry PG(2,p^k) ⊂ PG(2,p^r) is completion-closed. For a Baer subplane B (|B| ≈ q), Comp(B) ≈ |B|⁸/(√q)² ≈ q⁷, so ρ3 = Θ(1) (heuristic reading).
- The data: at q = 9, Baer has N3 = 51.89 = 3·9.018 + 9.018 − 6.96 + **22.78**. The exact explanation is W44's: the Baer set is periodic under the 9 F₃-shears, so N3 = 9·N3(G/F₃²) = 9·5.77 = 51.9. The split into Φ_E = 9.02 and R_gen = 22.8 is bookkeeping; "completion closure gives R_gen = 22.8" is only a heuristic reading. The unital has R_gen = 5.25; attributing it to a "Hermitian F_3-structure" is a guess.
- Bounded C already excludes sub-geometries of order ≥ C, and lines are the only completion-closed sets in a prime plane that I know of. So Comp(S) = o(p⁷) (the open ρ₃ → 0) is expected for every q once C is fixed, consistent with W46 Thm A (the bounded-cap YES families are uniform).

**Prop 6 (global quadratic phases are excluded; solid).** For any (0..C)-set with s' ≤ (C+1)(p+1) and any polynomial Q of degree ≤ 2 on G:
|E_z f(z)e(Q(z)/p)| ≤ (s'(√p + 1) + 2Cp)/p² = O(C p^{−1/2}).
- *Proof.* Write the sum as Σ_{P∈S'} [Σ_{z∈P*} e(Q/p) − p^{−1}Σ_G e(Q/p)].
- On a line, Q is a one-variable quadratic: its sum is a Gauss sum (√p) unless the direction is isotropic for the quadratic part. There are ≤ 2 such directions, or Q is a ridge function (rank 1).
- Nondegenerate case: each isotropic direction gives ≤ 1 point with a full sum p (not C), so the bound holds.
- Rank-1 (ridge) case, Q = g(L(z)) (completed in review): the global term p⁻¹|Σ_G e(Q/p)| is √p per point, so a naive bound gives 2s'√p + Cp, which is too weak. But every line P* not parallel to ker L carries the same sum Γ = Σ_u e(g(u)/p), and p⁻¹Σ_G e(Q/p) = Γ as well; these terms cancel exactly. Only the single column parallel to ker L remains, contributing ≤ Cp. If Q = L² + l with l not proportional to L, the global sum is 0 and the line sums are Gauss sums or 0. ∎
- Numerical check (reviewer): 30 sets at p = 13 and 10 at p = 31, 40 random Q each (a quarter ridges): the ratio to the stated bound is at most 0.19.
- So any U³-obstruction for a dual load must be a local (Bohr-set) or nil quadratic. Making the inverse-theorem route work requires excluding those along the Θ(p) dual lines of S. This is exactly W44's T2 gap: S may have Θ(p) points on a conic. Not done.

**What I tried for Comp(S) = o(p⁷) and why each stops.**
- (i) Fix six points and use P_8 = Φ(P_7). The average of |S ∩ Φ^{−1}S| over the family Φ_{P_1..P_6} is the same 8-point count.
- (ii) Count pairs of cubes (Q, Q') with Q_ε ∩ Q'_ε ∈ S. For fixed Q this is the number of choices of points P_ε ∈ S ∩ Q_ε with X ∈ H, again weighted by Comp.
- (iii) Average over the elation group of the chart. Every vertex constraint becomes a union of ≤ C lines in the (k,c)-plane; the bound C² per (Q_0, R) loses because almost all (Q_0, R) have no solution.
- (iv) U³ ≤ sup-Fourier of Δ_h f, with moments over h. For fixed ξ, E_h|Δ_h f^(ξ)|² = O(C⁶/p²) is solid: the frequencies η_{PP'} = −λ_P(X',1)/(X'−X) collide only within columns, plus the column X' = ξ_1/ξ_2. But the fourth moment through the energy of η is ≥ |Λ|⁴/|G| ~ p⁶, i.e. phase information is lost, and taking the sup over ξ costs p².
- In every case the obstacle is the same: an equidistribution statement for S under a fixed algebraic incidence rule, which bounded line loads alone do not obviously give.

## 6. Numerics

All runs used nice 19 and ≤ 2 cores, about 35 CPU-min in total. Outputs are in `out/` (144 KB).

### 6.1 Witnesses p = 59..193 (`run_witnesses.py`, `out/witnesses.jsonl`)
- N3 agrees with W49 `out/main.jsonl` to all printed digits at every p where W49 ran (15 of 19 sets; 157, 167, 179 and 181 are new).
- Columns: N3, Φ_E, Φ_H, Ω, R_gen, p·R_gen.

| p | s | N3 | Φ_E | Φ_H | Ω | R_gen | p·R_gen |
|---|---|---|---|---|---|---|---|
| 59 | 195 | 4.01308 | 1.0042 | 1.0042 | 0.0170 | +0.0132 | 0.78 |
| 71 | 189 | 3.00501 | 1.0009 | 0.0028 | 0.0059 | +0.0053 | 0.38 |
| 73 | 252 | 3.01000 | 1.0012 | 0.0036 | 0.0066 | +0.0094 | 0.69 |
| 83 | 304 | 3.00118 | 1.0008 | 0.0025 | 0.0046 | +0.0011 | 0.09 |
| 89 | 285 | 4.01182 | 1.0019 | 1.0019 | 0.0078 | +0.0121 | 1.08 |
| 97 | 237 | 3.02776 | 1.0016 | 0.0042 | 0.0074 | +0.0262 | 2.54 |
| 101 | 327 | 4.01390 | 1.0014 | 1.0014 | 0.0058 | +0.0141 | 1.42 |
| 103 | 315 | 3.01026 | 1.0005 | 0.0021 | 0.0030 | +0.0097 | 1.00 |
| 107 | 381 | 3.00027 | 1.0004 | 0.0013 | 0.0026 | +0.0004 | 0.04 |
| 109 | 399 | 3.00207 | 1.0004 | 0.0013 | 0.0025 | +0.0022 | 0.24 |
| 113 | 381 | 3.00176 | 1.0005 | 0.0014 | 0.0028 | +0.0018 | 0.20 |
| 137 | 438 | 3.00120 | 1.0003 | 0.0009 | 0.0017 | +0.0012 | 0.17 |
| 139 | 453 | 3.00871 | 1.0003 | 0.0012 | 0.0020 | +0.0086 | 1.19 |
| 151 | 602 | 3.00121 | 1.0001 | 0.0005 | 0.0008 | +0.0012 | 0.19 |
| 157 | 626 | 3.00685 | 1.0001 | 0.0004 | 0.0007 | +0.0070 | 1.10 |
| 167 | 666 | 3.00389 | 1.0001 | 0.0003 | 0.0007 | +0.0041 | 0.68 |
| 179 | 714 | 3.00222 | 1.0001 | 0.0003 | 0.0006 | +0.0023 | 0.42 |
| 181 | 722 | 3.00614 | 1.0000 | 0.0003 | 0.0006 | +0.0063 | 1.14 |
| 193 | 770 | 3.00187 | 1.0001 | 0.0003 | 0.0005 | +0.0019 | 0.37 |

- The icosahedral +1 is exactly Φ_H = 1.00x (p = 59, 89, 101).
- The witness R_gen values are computed from the identity (N3 − 3Φ_E − Φ_H + Ω), not summed directly; the identity itself was checked against a direct sum at p = 5, 7 (here and independently by the reviewer).
- R_gen = O(1/p) on every witness, with 0.04 ≤ p·R_gen ≤ 2.54. The p = 97 Hesse witness, W49's only large z, is the maximum: R_gen = 0.026, at the 1/p scale.
- Random greedy controls (same p, size and cap, p ≤ 103): |R_gen| ≤ 0.0041.
- Algebraic controls:
  - y = x²: p·R_gen = −1.96 … −1.99 at all 19 primes. The conic gives a structured −2/p (not explained here).
  - y = x³: p·R_gen ∈ [−1.22, +1.34].
  - Conic ∪ elation image: Φ_E ≈ 1.12, p·R_gen ≈ −1.0.

### 6.2 Falsifier: adversarial maximisation of R_gen (`adversary.py`, `run_adversary*.sh`, `out/adversary.jsonl`)
- Annealed swaps over (0..C)-sets of size 5p/2 (the window centre), objective R_gen (some runs N3).
- Iterations per run: 7–11k for p ≤ 17, 4000 for p = 17–23, 1500 for p ≥ 29.
- Baseline: 10 random greedy (0..5)-sets per p (`baseline.py`, `out/baseline.jsonl`).

| p | 11 | 13 | 17 | 19 | 23 | 29 | 31 | 37 | 41 | 47 |
|---|---|---|---|---|---|---|---|---|---|---|
| max R_gen, C = 5 | 3.661 | 2.705 | 0.894 | 0.247 | 0.141 | 0.048 | 0.036 | 0.027 | 0.0155 | 0.0167 |
| max R_gen, C = 4 | 0.893 | 2.617 | 0.852 | 0.131 | 0.086 | 0.065 | – | 0.031 | – | – |
| random max (C = 5) | 0.082 | 0.036 | 0.035 | 0.018 | 0.017 | 0.013 | 0.013 | 0.011 | 0.017 | 0.009 |

- At p ≤ 17 the adversary finds local configurations with R_gen up to 3.7 (p = 11: 15 five-rich lines, one point on 5 of them). Their effect decays steeply with p, roughly like p^{−4} between 11 and 29.
- At p ≥ 41 the search is no better than random. Partly this is a weaker search (fixed budget), so these points are weak evidence.
- No growth was found. A blocking-preserving variant was abandoned: single swaps cannot leave the minimal (1..5)-set at p = 41, whose own R_gen is 0.139 with N3 = 4.137.

### 6.3 Characteristic 3 (`run_char3_strata.py`, `out/char3.jsonl`; q = 9, 27)

| set | N3 | Φ_E | Φ_H | Ω | R_gen |
|---|---|---|---|---|---|
| q9 two-graph (0..5) | 4.362 | 1.014 | 1.014 | 0.222 | 0.527 |
| q9 Baer | 51.891 | 9.018 | 9.018 | 6.961 | **22.781** |
| q9 unital | 9.093 | 1.005 | 1.005 | 0.173 | **5.247** |
| q27 two-graph (1..4) | 4.080 | 1.001 | 1.001 | 0.021 | 0.098 |
| greedy controls q = 9 | 2.97–3.00 | 1.05–1.09 | 0.17–0.18 | 0.33–0.47 | −0.02, +0.02 |

- The large N3 values of W44/W49 (Baer +15.8, unital +5.07 in W44's terms) are split into the four terms. For Baer the exact explanation is W44's periodicity (N3 = 9·N3(G/F₃²)); the split Φ_E = 9, R_gen = 22.8 is bookkeeping. For the unital it is all R_gen (the cause is not established).
- The YES two-graph has R_gen → small (0.53 at q = 9 → 0.098 at q = 27).

## 7. Assessment and labels

- **SOLID**
  - Lemma 1 (Fourier and 8-tuple forms).
  - Lemma 2 (configuration / completion lemma; (d) for rank-7 systems).
  - Theorem 1 (exact decomposition with explicit Ω = O(C⁷p⁻⁴ + N2²p⁻²), and the bounds Φ ≤ N2 ≤ C²(1 + O(C/p)), v ≥ μ(1 − C/p)); the exact form of W44 heuristic H, standard technique.
  - The generic-stratum identity T_{d=1} = p·Comp − N1tot.
  - The Schwartz–Zippel bound #{d ≥ 1} ≤ 8(p+1)⁷.
  - Prop 6 (global quadratic phases give correlation O(C p^{−1/2}); rank-1 case completed via the exact cancellation).
  - The numerics in §6.
- **REFORMULATION (arithmetic correct modulo a numerical count):** Proposition 4 (formerly "Theorem 4"). It needs #{X : d(X) = 2} = O(p⁵); observed 1.33p⁵ and 1.29p⁵ at p = 5, 7 and ≈ 1.22p⁵ sampled at p = 11 (reviewer), with a dimension-count heuristic.
- **HEURISTIC:** subfield closure ⇒ ρ3 = Θ(1) for Baer (the exact q = 9 value is W44's periodicity); "lines are the only completion-closed sets in a prime plane"; the −2/p for conic graphs is unexplained.
- **OPEN (the lens target):** Comp(S) = o(p⁷) for every (1..C)-family. This is the already-open "ρ₃ → 0 for (1..C)-sets" (W44/W46; Barrier F-energy / LF), not a new conjecture. The stronger equidistribution version gives N3 = O_C(1).
  - Numerically true with a wide margin: R_gen ≤ 0.026 at p ≥ 59, i.e. Comp(S) = N1tot/p + O(p⁵), against the p⁷ needed for T1.
  - Not proved. The barrier therefore **cannot be filed as a theorem**, and not as a reduction either: Proposition 4 is a geometric reformulation of the same U³ count (any fixed-order d = 3 T1 for (1..C)-families in a fixed chart ⇔ a positive density of 8-point quadratic completions in S). Positive density is absent on all data and in the random model, and present for Baer subplanes (unbounded C).

Novelty: the exact four-locus form of W44 heuristic H (standard inclusion–exclusion over trivial kernel loci; credit W44 heuristic H and W44 Prop 1), the configuration/completion lemma, and the geometric reformulation "U³-density of the dual load = completion density of S" were not found in the repo / literature read. None of these is a new technique. arXiv searches combining Gowers with projective plane, blocking set, Radon/X-ray or incidences returned nothing relevant.

ROUTE TO PROOF: no. The lens restates "N3 = O_C(1)" (and the weaker "d = 3 T1 fails") as the main term Comp(S) of the same U³ count. That count is not bounded nontrivially: it is the missing step "bounded loads ⇒ intermediate-scale structure" again. Even a proof would only kill a route (a barrier); it would not give c(PG(2,p)) bounds.

## 8. Reproduction

From `scripts/`, with nice -n 19 throughout:
- `python3 wsum_check.py 3 5` and `python3 wsum_check.py 7` (90 s).
- `python3 xstrata.py 5`, `python3 xstrata.py 7` (2 min).
- `python3 config_check.py`.
- `python3 run_witnesses.py ../out/witnesses.jsonl 59 71 73 83 89 97 101 103 107 109 113 137 139 151 157 167 179 181 193` (≈ 12 min). It reads the witness files of `2026-12-11_sweep_p41_151` and `2026-12-12_wave24_kcensus`, and W49's `out/main.jsonl` for the cross-check.
- `python3 run_char3_strata.py ../out/char3.jsonl` (imports W49's `run_char3.py` read-only).
- `./run_adversary.sh` (aborted after p = 17; its records are kept) and `./run_adversary2.sh`.
- `python3 baseline.py ../out/baseline.jsonl`.

---

## TRIED_LOG entry draft

### W52-N3-barrier-theorem — Exact decomposition of N3 of the dual load; 8-point completion reformulation of "N3 = O_C(1)" / d = 3 T1
- **Wave / dir:** wave 52, `2026-12-13_wave52_n3_barrier_theorem/` (memo.md; scripts/engine.py, wsum_check.py, xstrata.py, config_check.py, run_witnesses.py, run_char3_strata.py, adversary.py, run_adversary.sh, run_adversary2.sh, baseline.py; out/*.jsonl). Reviewed (review.md).
- **Direction:** NO-route barrier (tries to prove N3 = O_C(1) for every (1..C)-set, which would kill every fixed-order d = 3 T1). Executes the W49-prime-T1-normalised untried variant.
- **Method & exact parameters:**
  - Fourier/8-tuple form T = Σ_{P∈S'^8} Σ_{α∈D*(X)} e(−α·Y/p), with D(X) = (A + XA)^⊥.
  - Configuration lemma: rank deficiency ⇔ X = −B/A; consistency ⇔ Y = b + mX; d = 1 ⇔ two cubes of lines; unique completion.
  - Four p⁶-loci (three faces, antipodal) of V = K×K, giving exact N3 = 3Φ_E + Φ_H − Ω + R_gen.
  - Stratification of R_gen by d(X) (X-pattern counts at p = 5, 7).
  - Numerics:
    - exact checks at p = 3, 5, 7;
    - 19 witnesses p = 59..193 with random/conic/cubic/elation controls;
    - char-3 sets q = 9, 27;
    - annealed maximisation of R_gen over (0..C)-sets, s = 5p/2, C = 4, 5, p = 11..47, with a random baseline.
  - About 35 CPU-min, nice 19, ≤ 2 cores.
- **Outcome:**
  - SOLID (exact form of W44 heuristic H, not found in the repo / literature read; standard technique): Theorem 1. N3 = 3Σ_xτ_x⁴ + Σ_tc_t⁴ − (6N2²/|G| − 4Q8) + R_gen, with τ the elation correlations and c the harmonic-homology correlations (centre V_∞). W44 heuristic H is exact up to R_gen. 1 ≤ Φ_E ≤ N2, 0 ≤ Φ_H ≤ N2 ≤ C²(1 + O(C/p)). Checked to 14 digits at p = 5, 7.
  - SOLID: Lemma 2 (completion, for rank-7 systems), checked at p = 101 and p = 11.
  - Reformulation (conditional on the d = 2 count #{d = 2} ≈ 1.3p⁵): Proposition 4 (formerly Theorem 4). ρ3⁸ = Comp(S)/(p⁷v⁴) + O_C(1/p), Comp(S) being the main term of the same U³ count. For families with C fixed: d = 3 T1 ⇔ Comp(S) ≥ δp⁷, and N3 = O_C(1) ⇔ p·Comp − N1tot = O(p⁶).
  - SOLID: Prop 6 (global quadratic phases correlate O(C/√p)); the rank-1 case is rescued by an exact cancellation.
  - DATA:
    - witnesses: R_gen ∈ [+0.0004, +0.026], p·R_gen ≤ 2.54; N3 reproduces W49;
    - y = x²: R_gen = −1.98/p to −1.99/p;
    - adversary max R_gen 3.66 (p = 11) → 0.0167 (p = 47), random 0.009–0.08;
    - q = 9 Baer R_gen = 22.8 and Φ_E = 9 (the value is explained by W44 periodicity); unital R_gen = 5.25; q = 27 two-graph 0.098.
  - OPEN: Comp(S) = o(p⁷) is not proved; it is the already-open ρ₃ → 0 (Barrier F-energy / LF), not a new conjecture. The trivial bound is Comp ≤ s⁷. ROUTE TO PROOF: no.
- **Why it stopped:** every reorganisation of Comp(S) (fixing six points, pairs of cubes, the elation average, the U² of Δ_h f with h-moments) returns to the same completion-equidistribution problem. That is the missing step "bounded loads ⇒ intermediate-scale structure" (Barrier F-energy / LF; W44 item 6); the inverse-theorem alternative hits W44's T2 gap (Θ(p) points on a conic).
- **Untried variants:**
  - Prove #{X : d(X) = 2} = O(p⁵), which removes the only numerical input of Proposition 4.
  - Prove Comp(S) = o(p⁷) for S on O(1) curves plus a random part (Lang–Weil on the completion variety); explain the exact −2/p for conics.
  - A blocking-preserving adversary with double swaps; adversary at p ≥ 53 with a larger budget.
  - A chart-averaged Comp(S) (average over V_∞), which may be easier to bound by second moments over PGL(3,p).
