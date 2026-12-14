# Wave 65 — NoCubic4: what the inverse of 3 in F_p buys (cuspidal Rédei cube), and where it stops

Date: 2026-12-14. Direction: NO only (cubic sub-case of NO_4). Status: research memo, not reviewed.
Labels: **PROVED** (complete argument here), **SKETCH**, **HEURISTIC**, **NUMERICAL** (exact finite computation,
scripts in `scripts/`), **FALSE**.

Literature anchor: S. Asgarli, D. Ghioca, C. H. Yip, arXiv:2510.15332, Des. Codes Cryptogr. 94 (2026) 217
(a bounded union of bounded-degree curves does not block for q large). NoCubic4 is "one cubic plus an arbitrary
residual set", outside their class. Nothing below contradicts or extends their theorems.

Inputs read: wave-63/64 memos (deep_nocubic4-xprojection, grid_truth, review_cubic, review_grids,
review_central); the external notes (research/alteration, bf806bc): cubic_gap, cubic_joint, sts_sign,
double_defects, hexagon, pencil_capacity (read-only). TRIED_LOG / BARRIERS_INDEX were searched for
Rédei, lacunary, cube, near-cube, NoCubic4, cubic, cusp, Jamison (rows W2-footprint, W16-nearcube, W17-abc,
W17-affine-values, W63-deep-nocubic4-xprojection, W64-review-*; BARRIERS rows 8, 10).

TARGET NoCubic4: for all large primes p, no (1..4)-set S of PG(2,p) contains the smooth rational locus X of an
absolutely irreducible cubic (up to h ≤ 12 missing points).

## 0. Verdict

**NoCubic4 is not proved.** What is obtained:

1. **Theorem B (PROVED, sharp, NUMERICAL confirmation).** A Jamison-type bound for the *cuspidal* cubic
   X = {(u,u³)}: if S_aff ⊇ X meets every affine line whose slope lies in a set M of non-zero slopes, then
   |S_aff| ≥ p + (p−ε₃)/3 + 2⌈|M|/3⌉ − 2 (ε₃ = χ(−3)). **Corollary B:** every blocking set of PG(2,p), p > 3
   prime, containing {(u,u³)} has at least 2p − 2 points (exact minimum 12, 20, 24 at p = 7, 11, 13). Hence
   **cuspidal NoCubic4 holds on the lower part of the size window: no (1..4)-set with |S| ≤ 2p − 3 − h contains
   all but h smooth points of a cuspidal cubic.** No cap is used. The statement is false over F_{3^r}
   (X plus its (q−1)/2 directions and the cusp is a blocking set of size (3q+1)/2).
2. **Theorem A / A′ (PROVED, sharp at p = 11, 13, 17 for small parameters).** For the cuspidal cubic, the number
   of slopes m (3m a non-square) in which *every* line has load ≡ 1 (mod 3) is at most 3j₀/2 ≈ p/4 + c/2; the
   same with a bounded number of "defect pencils" of constant pattern. This excludes the exact shape of the
   characteristic-3 example S_A at primes (all pattern violations on the pencil of one point, plus two
   pencils centred on the cuspidal tangent). In characteristic 3 the statement is false (S_A itself).
3. **The prime-specific step** in both theorems is the same and is exactly the one flagged as untried in
   W63: 3 is invertible, so the power sums of the "cube root" are (power sums)/3, and Newton's identities are
   valid up to degree < p. For the cusp the X-determined factor (the 3-secant polynomial Sq3_m(T)) has
   *weighted* degree 3/2 per unit of T-degree (m has weight 2, T weight 3), against Rédei weight ≤ 1 for
   anything coming from points. The mismatch gives the contradiction. Details in §2–3.
4. **Why it stops (BARRIER, §4).** (i) The argument needs *exception-free* divisibility in many directions.
   Blocking supplies that (Theorem B); the cap does not (a cap is an upper bound on multiplicities and forces
   no root). The (1,3)/(1,0) alternative on 1-secants is seen only through exact directions, and a (1..4)-set
   of size 2p + O(1) has D = 3p − O(1) defect lines, about three per direction. This is the W16-nearcube
   "2/3 barrier" again; the cubic does not remove it. (ii) The weighted homogeneity is special to the cusp
   (one-parameter automorphism group, isotrivial family w² = 4m³ − 27c²). For nodal and smooth cubics the
   power sums of Sq3_m are not low-degree functions of m (non-isotrivial genus-1/genus-2 families), so the
   method does not start.
5. **Angle (b), sign argument (PROVED quantification, §5).** The quadratic-character argument needs more than
   (p−1)/2 *balanced* points of R; the cubic supplies no bound at all on the number of R-points lying on even
   R-secants. An exact identity (§1) shows that all line-type counts with zero even secants are consistent.
6. **Angle (a) with cubic characters (negative, §6).** For loads {1,4} the analogue of the sign coherence is
   not automatic: it is a condition on the cross-ratio class of each 4-line (frequency 2/9).
7. **Angle (c), computation (NUMERICAL, §7, §10).** p = 11: CP-SAT scan over 35 projective classes of cubics,
   including the classes without rational flex and the singular ones (table in §10): 8 classes are SAT
   (y² = x³ + x with N = 12, six smooth classes with N ∈ {6,…,9}, and the non-split nodal cubic), 16 UNSAT,
   11 undecided at 120 s (among them the cuspidal and the split nodal cubic). Every model found has |S| = 21. p = 17, 19 not
   decided (solver time-outs, as in earlier waves).

Honest size of the result: one family of cubics (cuspidal), and for the target itself only the range
|S| ≤ 2p − 3 − h, i.e. roughly the lower half of the counting window 2p + 2.5 ± √(6p + 2.25).

## 1. Setting and an exact accounting identity (PROVED, NUMERICAL)

p > 3 prime, S a (1..4)-set, X ⊂ S the smooth rational locus of an absolutely irreducible cubic (h = 0),
N = |X|, u = p + 1 − N, R = S ∖ X, ρ = |R|, s = N + ρ = 2p + c. For a line ℓ: i = |ℓ ∩ X|, r = |ℓ ∩ R|;
n_{ir} = number of lines of type (i, r); m_i = Σ_r n_{ir}.

**Prop 1.1 (PROVED).**

    (∗)   n₀₂ + 2n₀₃ + 3n₀₄ + 2n₃₀ + n₂₀ − n₂₂ = p + u(ρ − p − 1),
    (D)   n₃₀ + n₂₀ + n₂₁ + n₁₁ + n₁₂ + n₀₂ + n₀₃ = 3p − (c−1)(c−4)/2.

Proof. Every pair (x, P) ∈ X × R lies on one line: Σ i·r = ρN, and Σ r = ρ(p+1), so Σ (i−1) r = −uρ. On
i = 3 lines r ∈ {0,1}; on i = 2 lines r ∈ {0,1,2}; so 2(m₃ − n₃₀) + n₂₁ + 2n₂₂ − (m₀ + n₀₂ + 2n₀₃ + 3n₀₄) = −uρ.
The line moments of X give 2m₃ − m₀ = p − (p+1)u − m₂, and m₂ = n₂₀ + n₂₁ + n₂₂. Substituting gives (∗).
(D) is Σ (y−1)(4−y) = 2D with the two incidence moments of S. ∎

(∗) is the exact form of the inequality "U = O(p)" of cubic_gap §6 of the external notes. NUMERICAL: on the
stored p = 11 example (y² = x³ + x, N = 12, ρ = 9): n = {01: 36, 10: 48, 12: 15, 13: 6, 21: 6, 22: 3, 30: 7,
31: 12}, (∗) reads 11 = 11, D = 28 = 3p − (c−1)(c−4)/2 with c = −1 (`scripts/accounting.py`).

Consequence used in §5: (∗) and (D) do not bound n₂₂ + n₁₂ (the 2-secants of R that meet X); e.g.
n₂₀ = n₂₂ = n₁₂ = n₀₂ = n₀₄ = 0, n₂₁ = N, n₃₀ + n₀₃ = (p + u(ρ−p−1))/2, n₁₁ = D − N − n₃₀ − n₀₃ is consistent with
both, and so is n₂₂ = N.

## 2. The cuspidal Rédei cube (PROVED; NUMERICAL checks)

### 2.1 Explicit power sums

X = {(u, u³) : u ∈ F_p} ⊂ AG(2,p); the cusp is (0:1:0), the cuspidal tangent is the line at infinity.
Line ℓ(m,c): y = mx + c; f_{m,c}(u) = u³ − mu − c; Δ(m,c) = 4m³ − 27c². χ = quadratic character, d = (p−1)/2,
ε₃ = χ(−3) (= 1 iff p ≡ 1 mod 3). For m ≠ 0 put

- Tan_m = {c : Δ = 0} (empty if χ(3m) = −1, two values ±c₀ if χ(3m) = 1; these lines have i = 2);
- Sq3_m = {c : i = 3}, Sq0_m = {c : i = 0} (together: χ(Δ) = +1), NSq_m = {c : χ(Δ) = −1} (i = 1).

Slopes with χ(3m) = −1 are called class −. For a finite multiset A ⊂ F_p, p_k(A) = Σ_{c∈A} c^k.

**Lemma 2.1 (PROVED; NUMERICAL C1).** For 0 < k < p−1 and m ≠ 0:

- (a) g_k(m) := Σ_u (u³ − mu)^k is a polynomial in m of degree ≤ (3k − (p−1))/2; it is 0 for k < (p−1)/3 and
  for odd k.
- (b) h_k(m) := ½ Σ_c c^k Δ(m,c)^d = −(ε₃/2)·C(d, k/2)·(−4m³/27)^{k/2} for even k, and 0 for odd k.
- (c) p_k(NSq_m) = −h_k(m) − ½ p_k(Tan_m), p_k(Sq3_m) = (g_k(m) + h_k(m))/3 − ½ p_k(Tan_m).

Proof. (a), (b): expand and use Σ_{c∈F_p} c^e = −1 if (p−1) | e, e > 0, and 0 otherwise. In (b) the only
exponent k + 2j (0 ≤ j ≤ d) divisible by p−1 is p−1, at j = d − k/2, and (−27)^d = ε₃. (c): the indicator of
χ(Δ) = −1 is (Δ^{p−1} − Δ^d)/2 and Σ_c c^k Δ^{p−1} = −p_k(Tan_m); the projection of X in direction m is
Σ_c i(m,c) c^k = g_k(m) = 3p_k(Sq3_m) + p_k(NSq_m) + 2p_k(Tan_m). The division by 3 is the first use of p ≠ 3. ∎

**Lemma 2.2 (PROVED; NUMERICAL C2).** With z = −4m³/(27T²), in F_p[m][[1/T]] up to T^{−(p−2)}:

    exp(−μ Σ_{0<k<p−1} h_k(m) T^{−k}/k) = ((1 + √(1+z))/2)^{−μ ε₃/2}      (μ ∈ Z_(p)),

and the coefficient of z^i in ((1+√(1+z))/2)^λ is β_i(λ) = (−¼)^i · (−λ) ∏_{t=1}^{i−1} (2i − λ − t) / i!.
Hence, for 1 ≤ i < p, β_i(λ) ≡ 0 (mod p) iff λ ≡ 0 or λ ≡ n (mod p) for some integer n ∈ [i+1, 2i−1].

Proof. C(d,i) ≡ C(−½, i) (mod p) for i ≤ d, and Σ_{i≥1} C(−½,i) z^i/(2i) = −log((1+√(1+z))/2) over Q; the
coefficients are p-integral in the stated range, and exp/log (Newton's identities) are valid modulo p in
degrees < p. The coefficient formula is the Catalan power series C(x)^s = Σ s/(2i+s)·C(2i+s, i) x^i with
x = −z/4, s = −λ. ∎

Check (C2): for class − slopes, Lemma 2.1(c) and 2.2 with μ = 1/3 give the *closed form*

    Sq3_m(T) = Σ_{0 ≤ i ≤ n/2} β_i(−ε₃/6) (−4m³/27)^i T^{n−2i},   n = (p − ε₃)/6,

verified exactly for all class − slopes and all primes 7 ≤ p ≤ 101 (`scripts/cusp_series.py`, `out/cusp_series.txt`).
The window where β_i(−ε₃/6) vanishes is exactly n/2 < i < (p−1)/6, as it must be for a polynomial of degree n.
So Sq3 is the curve Sq3(T, m) = 0 of T-degree n ≈ p/6 but total degree 3n/2: **weight 3/2**.

### 2.2 Rédei weight

For a finite affine set U and a slope m, Σ_{(a,b)∈U} (b − ma)^k is a polynomial in m of degree ≤ k
(**weight ≤ 1**). This is the only fact about point sets that is used.

### 2.3 Theorem A (exact directions)

**Theorem A (PROVED; NUMERICAL sharp).** Let p > 3 be prime, X = {(u,u³)} ⊂ S ⊂ AG(2,p), |S| = p + 3n₄. Let M
be a set of class − slopes such that every line of slope m ∈ M meets S in ≡ 1 (mod 3) points. Put
a = n₄ − (p − ε₃)/6 and let j₀ be the least even integer > a. If j₀ ≤ (5p + ε₃)/6, then |M| ≤ 3j₀/2.

Proof. Fix m ∈ M and write y(c) for the load of ℓ(m,c). F₁(T) := ∏_c (T−c)^{y(c)−1} = K_m(T)³ with
K_m = ∏ (T−c)^{(y(c)−1)/3}, deg K_m = n₄. For 0 < k < p−1, Σ_c y(c) c^k = π_k(m) := Σ_{P∈S}(b_P − m a_P)^k and
Σ_c c^k = 0, so p_k(K_m) = π_k(m)/3 (second use of 3⁻¹). A 3-secant has y ≥ 3, hence y ≥ 4, so Sq3_m | K_m and
A_m := K_m/Sq3_m is a polynomial of degree a with p_k(A_m) = π_k(m)/3 − (g_k(m) + h_k(m))/3. By Newton
(degrees < p) the coefficient of T^{a−j} in A_m equals q_j(m), where q_j ∈ F_p[m] is the universal expression
in the polynomials P_k = (π_k − g_k − h_k)/3. P_k has degree ≤ 3k/2, with the coefficient of m^{3k/2} coming
only from h_k (deg π_k ≤ k, deg g_k < 3k/2). So deg q_j ≤ 3j/2, and by Lemma 2.2 (μ = −1/3) the coefficient of
m^{3j/2} in q_j is β_{j/2}(ε₃/6)·(−4/27)^{j/2} for even j. Now q_{j₀}(m) = 0 for all m ∈ M (j₀ > deg A_m).
If |M| > 3j₀/2 then q_{j₀} ≡ 0, so β_{j₀/2}(ε₃/6) ≡ 0. By Lemma 2.2 this needs an integer n ∈ [j₀/2+1, j₀−1]
with 6n ≡ ε₃ (mod p); the least positive such n is (5p + ε₃)/6. Contradiction when j₀ ≤ (5p+ε₃)/6. ∎

NUMERICAL (`scripts/thmA_sat.py`, CP-SAT, loads 1, 4, 7, … allowed, no cap; `out/thmA_*.txt`): for p = 11, 13, 17
and a ∈ {0, 1} (bound 3): |M| = 3 is satisfiable for most slope triples, |M| = 4 is UNSAT for every 4-subset
tested (5, 6, 4 subsets). So the bound is attained for small a. (p = 17, a = 2: time-outs.)

For a (1..4)-set of size 2p + c the bound is ≈ p/4 + c/2 of the (p−1)/2 class − slopes. An exact direction
forces |S_aff| ≡ p (mod 3), so for the other two residues of |S_aff| the set M is empty and Theorem A is void;
Theorem A′ with h ≥ 1 covers the other residues.

### 2.4 Theorem A′ (defect pencils of constant pattern) and the shape of S_A

**Theorem A′ (PROVED).** Same setting. Let Q₁, …, Q_h be affine points and w ∈ {0,1,2}^h. Let M be a set of
class − slopes such that the lines of slope m through the Q_i are distinct, every other line of slope m has
load ≡ 1 (mod 3), and the line through Q_i has load ≥ 1 and ≡ 1 + w_i (mod 3). Let h₂ = #{i : w_i = 2},
n₄′ = (|S| − p − Σw_i)/3, a = n₄′ − (p−ε₃)/6, j₀ the least even integer > a + h₂. If j₀ ≤ (5p+ε₃)/6 then
|M| ≤ 3j₀/2.

Proof. F₁ = K_m³ ∏_i (T − c_i(m))^{w_i} with c_i(m) = β_i − mα_i (Q_i = (α_i, β_i)). A 3-secant that is not a
Q-line, or is a Q_i-line with w_i ∈ {0,1}, has exponent ≥ 1 in K_m; for w_i = 2 the load may be 3. So
Sq3_m | K_m ∏_{w_i=2}(T − c_i(m)), and the quotient has degree a + h₂. Its power sums differ from those in
Theorem A by ±c_i(m)^k/3 terms and c_i(m)^k terms, all of degree ≤ k in m. The top coefficients are unchanged. ∎

NUMERICAL (`scripts/thmA2_sat.py`): h = 1, Q = O, w = 2 at p = 11, 13: no instance with |M| = 4 (bound 3).

**Characteristic-3 audit.** S_A(q, ν) = {(u,u³)} ∪ {(a, νa³)} ∪ {cusp}, q = 3^r: for every non-zero square
slope m all lines of slope m have load 1 or 4, except y = mx, which has load 3. So the hypothesis of A′ holds
with h = 1, Q₁ = O, w = 2 and |M| = (q−1)/2, while n₄′ = (q−3)/3 = (number of 3-secants per direction) − 1,
a + h₂ = 0, j₀ = 2, and the conclusion |M| ≤ 3 fails for q ≥ 9. **Theorem A′ is FALSE in characteristic 3.**
Steps that fail there: p_k(K_m) = π_k/3 (no inverse of 3; in char 3 one has π_k ≡ p_k(junk) instead, a linear
condition), Lemma 2.1(c), and the class structure (Δ = m³ does not depend on c: all lines of a direction have
the same splitting type up to the additive kernel). Over F_{p^e}, e ≥ 2, p > 3, the proof also fails
(Newton's identities are needed up to degree ≈ q/6 > p); the truth there is not known to us.

So the configuration "all violations of the pattern in class − directions lie on one pencil, with constant
pattern" is excluded at primes. With h pencils and varying patterns only 3^h·(3j₀/2) is obtained, which is
no contradiction for h ≥ 1 (3j₀/2 ≈ p/4 against (p−1)/2 slopes).

## 3. Theorem B: a sharp Jamison-type bound for sets containing the cuspidal cubic (PROVED; NUMERICAL sharp)

**Theorem B (PROVED).** Let p > 3 be prime, X = {(u,u³)} ⊂ S_aff ⊂ AG(2,p), and let M ⊂ F_p^* be a set of slopes
such that S_aff meets every line with slope in M (equivalently: S_aff ∖ X meets every external line of X with
slope in M). Then

    |S_aff| ≥ p + (p − ε₃)/3 + 2⌈|M|/3⌉ − 2.

Proof. Fix m ∈ M (either class). F₁(T) = ∏_c (T−c)^{y(c)−1} is a polynomial (blocking), of degree |S_aff| − p,
with p_k(F₁) = π_k(m) for 0 < k < p−1. On 3-secants y − 1 ≥ 2 and on the tangent lines of slope m (i = 2)
y − 1 ≥ 1, so G_m := F₁/(Sq3_m² · Tan_m) is a polynomial, of degree g := |S_aff| − p − (p−ε₃)/3 in both
classes (|Sq3_m| = (p−ε₃)/6 in class −, one less in class +, where deg Tan_m = 2). By Lemma 2.1(c)

    p_k(G_m) = π_k(m) − (2/3)(g_k(m) + h_k(m)) + p_k(Tan_m) − p_k(Tan_m) = π_k(m) − (2/3)(g_k(m) + h_k(m)),

the same polynomial expression for both classes. As in Theorem A, the coefficient of T^{g−j} in G_m is q_j(m)
with deg q_j ≤ 3j/2 and, for even j, leading coefficient β_{j/2}(ε₃/3)(−4/27)^{j/2} (Lemma 2.2, μ = −2/3).
β_i(ε₃/3) ≢ 0 as long as 2i − 1 < (2p + ε₃)/3 (the least positive n with 3n ≡ ε₃). Let j₀ be the least even
integer > g. q_{j₀} vanishes on M. If j₀ ≤ (2p+ε₃)/3 then |M| ≤ 3j₀/2, so j₀ ≥ 2⌈|M|/3⌉ and g ≥ j₀ − 2. If
j₀ > (2p+ε₃)/3 then g ≥ (2p+ε₃)/3 − 1 ≥ 2⌈(p−1)/3⌉ − 2. ∎

Only blocking is used; no cap. The three places where p > 3 prime enters: 3⁻¹ in Lemma 2.1(c), Newton's
identities up to degree ≈ 2p/3 < p, and "a polynomial of degree < |M| vanishing on M is zero".

**Corollary B (PROVED).** Every blocking set S of PG(2,p), p > 3 prime, with {(u,u³)} ⊂ S has |S| ≥ 2p − 2.
If S misses h points of X, |S| ≥ 2p − 2 − h.

Proof. Let t′ = number of points (1:m:0), m ≠ 0, in S, and t″ ∈ {0,1,2} the number of the points (1:0:0),
(0:1:0) in S; t′ + t″ ≥ 1 (the line at infinity is blocked). Apply Theorem B with M = the other non-zero
slopes. p ≡ 1 (mod 3): |S| ≥ 2p − 3 + (t′ − 2⌊t′/3⌋) + t″ ≥ 2p − 2. p ≡ 2 (mod 3):
|S| ≥ 2p − 1 + (t′ − 2⌊(t′+2)/3⌋) + t″ ≥ 2p − 2. For h missing points apply this to S ∪ X. ∎

**Corollary C (PROVED; a case of NoCubic4).** For every prime p > 3 there is no (1..4)-set S of PG(2,p) with
|S| ≤ 2p − 3 − h containing all but h smooth points of a cuspidal cubic (all cuspidal cubics are projectively
equivalent to y = x³ for p > 3). The counting window is 2p + 2.5 − √(6p + 2.25) ≤ |S| ≤ 2p + 2.5 + √(6p + 2.25),
so for h = 0 this removes the sizes 2p + c with c ≤ −3: about half of the window. For general cubics only
c ≥ −O(√p) is known (counting external lines).

NUMERICAL, key step (`scripts/thmB_check.py`, `out/thmB_check.txt`): for S_aff = X ∪ (the line x = 0), with and
without 5 random extra points, p = 7..31: for every m ≠ 0 (both classes) G_m is a polynomial of degree g, and
for each j with 3j/2 ≤ p − 2 the coefficient of T^{g−j}, interpolated over the p − 1 slopes, has degree ≤ 3j/2
in m with leading coefficient β_{j/2}(ε₃/3)(−4/27)^{j/2} (j even). All checks pass.

NUMERICAL, sharpness (`scripts/thmB_min.py`, `thmB_partial.py`, `thmB_extremal.py`; CP-SAT minimisation, outputs
in `out/`):

| p | min \|S_aff\| blocking all non-zero slopes | Theorem B | min \|S\| blocking PG(2,p) | Corollary B |
|---|---|---|---|---|
| 7 | 11 (optimal) | 11 | 12 (optimal) | 12 |
| 11 | 21 (found; optimal by Thm B) | 21 | 20 (found; optimal by Cor B) | 20 |
| 13 | 23 (found; optimal by Thm B) | 23 | 24 (found; optimal by Cor B) | 24 |

Partial slope sets (M = the first k slopes of one random order; `out/thmB_partial_*.txt`): at p = 7 the bound
is attained for every |M| = 1..6 (9, 9, 9, 11, 11, 11, solver-optimal). At p = 11 it is attained for
|M| = 1..5, 7..10 (15, 15, 15, 17, 17, 19, 19, 19, 21; solver-optimal for |M| ≤ 4, then feasible values equal to
the bound, hence optimal by the theorem); at |M| = 6 the best set found has 18 against the bound 17 (not
decided). At p = 13 the bound is NOT always attained for small M: |M| = 3 has solver-optimal minimum 19
against the bound 17 (and 20, 21 found against 19 at |M| = 5, 6, undecided; 21 = 21 at |M| = 7). So Theorem B
is sharp for M = F_p^* at p = 7, 11, 13 and for many, not all, partial M.

Relation to known results. For p ≡ 2 (mod 3) and M = F_p^*, X meets every vertical and every horizontal line,
so S_aff blocks AG(2,p) and the bound 2p − 1 is Jamison's theorem (Brouwer–Schrijver). For p ≡ 1 (mod 3) (bound
2p − 3, horizontal lines not blocked), for partial M, and for Corollary B with points at infinity, we did not
find the statement in TRIED_LOG / literature read; the method (Rédei polynomial, power sums, degree count) is
classical. The extremal sets found put R on horizontal lines (p = 13: 6 + 3 + 1 points on y = 8, 11, 6), the
one parallel class that is not required to be blocked.

Over F_{3^r} Corollary B is FALSE: {(u,u³)} ∪ {(1:m:0) : m a non-zero square} ∪ {(0:1:0)} is a blocking set
with (3q+1)/2 points (u ↦ u³ − mu is F₃-linear, bijective iff m is not a non-zero square).

## 4. Why the method stops before NoCubic4 (BARRIER)

**4.1 The cap forces no roots.** Everything above is "an X-determined polynomial of weight 3/2 divides a
polynomial of Rédei weight ≤ 1, in more directions than the degree allows". Exception-free divisibilities
available for a (1..4)-set S ⊇ X in direction m:

| statement | source | quotient degree | usable j₀ | needs \|M\| > |
|---|---|---|---|---|
| Sq3_m² Tan_m divides F₁ | blocking + X ⊂ S | g ≈ 2p/3 + c | ≈ 2p/3 + c | p + 3c/2 (Theorem B: only c ≤ −3) |
| Sq3_m³ divides F₁ W_m (W_m = the 3-secants of slope m with r = 0) | X ⊂ S | ≈ p/2 + c + deg W_m | ≈ p/2 + c, only class −, leading coefficients vanish beyond (p+ε₃)/2 | 3p/4 (more than the (p−1)/2 class − slopes); unknown junk W_m, Σ_m deg W_m = n₃₀ |
| F₁ = K_m³ (exact direction) | no defect of slope m | a ≈ p/6 + c/3 | ≈ p/6 | p/4 (Theorem A) |

The cap bounds multiplicities from above and forces no root, so it never enlarges the explicit divisor. The
third row is where the (1,0)/(1,3) alternative lives, and it needs directions free of defect lines. By (D)
there are D = 3p − (c−1)(c−4)/2 defect lines, about three through each of the p + 1 points of the cuspidal
tangent, unless they concentrate on few pencils (the case removed by A′). With junk V_m of degree v_m the
formal cube root is K_m V_m^{1/3}, a non-terminating series, and the elimination of the unknown junk
positions costs determinants of degree ≫ p in m. This is the W16-nearcube obstruction ("2/3 barrier"):
the cubic adds an explicit weight-3/2 factor but does not remove the junk.

**4.2 What would suffice.** (i) More than 3j₀/2 ≈ p/4 + c/2 class − points of the cuspidal tangent on no defect
line (then Theorem A applies). Not available: for s ≢ p+1 (mod 3) there are none, and for s ≡ p+1,
p ≡ 1 (mod 3) the external double_defects bound allows O(p) clean points in the whole plane. (ii) A
"packing" analogue of Theorem B: |S_aff| ≤ 2p + O(1) for cap-4 sets containing X. Together with Corollary B
it would leave finitely many c. We have no polynomial handle on an upper bound (Segre-type arguments need
tangent structure that a (1..4)-set does not have). (iii) A stability version of Theorem B (near-extremal R is
close to a union of horizontal lines) would contradict the cap for c = O(1), but equality in Jamison-type
bounds is not rigid in general.

**4.3 Beyond the bound (PROVED, not exploited).** For g < j ≤ p − 2 the polynomial q_j (degree ≤ 3j/2, explicit
non-zero leading coefficient while j ≤ (2p+ε₃)/3) is divisible by ∏_{m∈M}(M − m). For |S| = 2p + c with
c ≥ −2 this gives q_j = w_j·(M^{p−1} − 1)/E(M) with deg w_j ≤ 3(j − g)/2 + 3c/2 + O(1): lacunary constraints on
the moments Σ a^i b^j of S, the coefficient of defect δ below the top involving only the moments of order
≤ 2δ. These hold for X ∪ (line), so by themselves they give nothing; combining them with the cap is open.

**4.4 Other cubics.** For the cusp, lines through a point of the cuspidal tangent meet the dual cubic in two
further points, Δ is quadratic in c, and the torus (x,y) ↦ (λx, λ³y) makes Δ = 4m³ − 27c² weighted homogeneous;
so h_k is a monomial in m. For a nodal cubic the automorphism group is finite and the corresponding Δ is a
cubic in c along the best pencil line (a nodal tangent); for a smooth cubic Δ is a sextic in c. Then
p_k(Sq3_m) is a Hasse–Witt-type function of m and |Sq3_m| itself varies with m. There is no polynomial
Sq3(T, m) of bounded weight, and the argument does not start. This is the same isotriviality that W63 found
to make S_A satisfy all x-centred inputs: here it is used in the opposite direction (isotrivial family ⇒
explicit weight-3/2 divisor ⇒ contradiction at primes).

## 5. Angle (b): the quadratic-character argument on the near-Steiner residual (PROVED quantification)

**Lemma 5.1 (PROVED; a restatement of sts_sign §4 of the external notes with weights and arbitrary centres).**
Let p ≡ 3 (mod 4), w : U → {0, ±1} not identically zero on a point set U ⊂ PG(2,p) with fixed lifts,
m = |supp w|. Call a point t of the plane w-balanced if for every line ℓ ∋ t the signed character sum
Σ_{x ∈ ℓ∩U, x ≠ t} w_x χ(λ_ℓ(x)) vanishes (λ_ℓ a linear functional on ℓ with kernel t). If more than m lines L
have m − |L ∩ supp w| odd, then at most (p−1)/2 points are w-balanced.

Proof. F(L) = Σ_x w_x L(v_x)^{(p−1)/2} vanishes on the dual line of each balanced point; more than (p−1)/2 of
them force F ≡ 0, so the integer B(L) = Σ w_x χ(L(v_x)) is divisible by p for all L; it is odd on the lines
in the hypothesis, so |B| ≥ p there, against Σ_L B(L)² = m p². ∎

For R (ρ = p + O(√p)): a point t ∈ R can be balanced only if every line through t has r ∈ {1, 3} (or meets
supp w in an even, sign-balanced set). The R-even secants are the lines of types (2,2), (1,2), (0,2), (0,4).

- **What would suffice:** a signing with more than (p−1)/2 balanced points, e.g. e + 3u′ < ρ − (p−1)/2 ≈ p/2,
  where e = number of R-points on an even R-secant and u′ = number of triples whose sign relation fails.
  If e = O(1) the partition argument of sts_sign §7 applies. For e ≍ p it does not: the sign of a point on an
  even secant depends on the centre, and a single such point can spoil ≈ p/4 triples.
- **What the cubic supplies:** only (∗) and (D) of §1: n₀₂ + 3n₀₄ ≤ p + u(ρ−p−1) + n₂₂ and n₁₂ ≤ D. Neither n₂₂ nor
  n₁₂ is bounded below p, so e ≤ ρ is all that follows. The count e = 0 is consistent with (∗), (D) (end of §1),
  and so is e = ρ. On the p = 11 example all 9 points of R lie on even R-secants (18 two-secants, 3 of them
  tangents of X); `scripts/accounting.py`.
- **Gap, exactly:** needed e + 3u′ < p/2 − O(√p); supplied: nothing better than e ≤ ρ. The O(p) bound on
  exceptional *pairs* (near-Steiner) says nothing about exceptional *vertices*.

## 6. Angle (a) with cubic characters for loads {1,4} (negative; SKETCH)

For p ≡ 1 (mod 3) the analogue of sts_sign for a set with loads ≡ 1 (mod 3) would use
F(L) = Σ_x σ_x L(v_x)^{2(p−1)/3}, which vanishes on the pencil of w iff on every 4-line through w the three
other points contribute the three distinct cube roots of unity. If all lines through x are 1- or 4-secants,
∏_{y≠x}[x,y,T] = c_x H_x(T)³ defines σ_x = χ₃(c_x), and evaluating as in sts_sign §2 gives, on a 4-line with
affine coordinates u₁..u₄ of its points, σ_i = κ_ℓ χ₃(g′(u_i)), g = ∏(u − u_i). The contribution of i seen from
w is then κ_ℓ χ₃(h′(u_i)) with h = g/(u − u_w), i.e. χ₃(−AC), χ₃(−AB), χ₃(−BC) for A = u₁−u₂, B = u₂−u₃,
C = u₃−u₁. They are distinct iff χ₃(A), χ₃(B), χ₃(C) are pairwise distinct: a condition on the cross-ratio
class of the 4-line, true for 2 of the 9 classes. Nothing in the cubic pattern forces it (for a (3,1)-line it
is a condition on three points x₁ + x₂ + x₃ = 0 of X and the unique R-point). Also σ_x is only defined at
points on no defect line, and those are O(p) in number. So the quadratic mechanism (pairs cancel
automatically because −1 is a non-square) has no cubic analogue; the usable form of "3 is invertible" is the
additive one of §2–3 (power sums divided by 3), not a multiplicative character. Evaluating cubic characters
of F_{p²} on the Rédei factorisation only reproduces r ≡ 1 − i (mod 3) line by line (W63 Prop 3.2).

## 7. Angle (c): computations (NUMERICAL)

`scripts/cubics.py` produces one representative per projective class of absolutely irreducible cubics over
F_p: smooth with a rational flex (Weierstrass), smooth without rational flex (embedding by |2O + P₀|,
P₀ ∉ 3E(F_p); earlier waves tested Weierstrass models only), cuspidal, split and non-split nodal (35 classes
at p = 11; line profiles checked). `scripts/sat_classes.py` asks CP-SAT for a (1..4)-set S ⊇ X (120 s, 2
workers, machine shared with other jobs; verdicts without certificate, SAT models re-verified).

p = 11 (`out/sat_classes_p11.jsonl`): see the table appended at the end of this memo (§10).
p = 13: every class is infeasible because c(PG(2,13)) = 5 (earlier waves); not re-run.
p = 17, 19: not run to completion. Earlier waves record time-outs for every p = 17 instance; with the present
machine load the p = 11 non-flex classes already time out at 120 s. So there is no calibration beyond
p = 11, and none is claimed.

Group-law count requested in (c) (PROVED, from §1): R meets every external line, at most once every
3-secant, and by (∗) the number of 3-secants missed by R is n₃₀ ≤ (p + u(ρ−p−1) + n₂₂)/2: all but O(p) of the
≈ p²/6 lines {P, Q, −P−Q} carry exactly one point of R. Tangent lines carry 0, 1 or 2 points of R with no
constraint from counting. This is compatible with dispersion (cubic_joint Thm 1 of the external notes): no
contradiction arises at the level of Weil bounds, as W63 already found.

## 8. Characteristic-3 audit (which step fails on S_A)

| statement | S_A(3^r) | failing step in char 3 |
|---|---|---|
| Prop 1.1 (∗), (D) | holds (characteristic-free) | — |
| Lemma 2.1(c), 2.2 | meaningless | division by 3; Δ = m³ independent of c |
| Theorem A′ | FALSE: \|M\| = (q−1)/2 with j₀ = 2 | p_k(K_m) = π_k/3; Newton below the characteristic |
| Theorem B / Corollary B | FALSE: blocking set of size (3q+1)/2 ⊇ X | same |
| Lemma 5.1 | not applicable (q not prime: divisibility by 3 only, not by q) | F ≡ 0 gives B ≡ 0 mod 3 only |

## 9. TRIED_LOG / BARRIERS rows, files, next step, odds

TRIED_LOG row:
- W65-nocubic4-redei-cube — NoCubic4 via 3⁻¹ ∈ F_p in the Rédei factorisation, cuspidal cubic, pencils centred
  on the cuspidal tangent — PARTIAL + BARRIER: Theorem B (S_aff ⊇ {(u,u³)} blocking the slopes in M ⇒
  |S_aff| ≥ p + (p−ε₃)/3 + 2⌈|M|/3⌉ − 2; sharp at p = 7, 11, 13), Corollary B (blocking sets ⊇ cuspidal cubic
  have ≥ 2p − 2 points; false over F_{3^r}), Corollary C (cuspidal NoCubic4 for |S| ≤ 2p − 3 − h); Theorem A/A′
  (at most 3j₀/2 ≈ p/4 exact class − directions; S_A shape excluded at primes); closed form of the 3-secant
  polynomial Sq3_m(T). Stops at: defects (3p lines, W16 barrier) for the 1-secant alternative; cap forces no
  roots; non-cuspidal cubics are not isotrivial. Sign argument: needs > (p−1)/2 balanced points, cubic
  supplies no vertex bound. Cubic-character coherence not automatic (2/9).

BARRIERS_INDEX row:

| Route | Result | Memo |
|---|---|---|
| NoCubic4 via invertibility of 3 in the Rédei cube (cuspidal cubic, centres on the cuspidal tangent) (wave 65) | PARTIAL: blocking + X gives \|S\| ≥ 2p − 2 (sharp; lower half of the window); the 0/3 alternative needs > p/4 defect-free directions (W16 near-cube barrier), the cap forces no roots, and nodal/smooth cubics have no weighted-homogeneous Δ | 2026-12-14_wave65_nocubic4 |

Untried variants: (1) the lacunary system of §4.3 together with the cap for c ∈ {−2, …, O(1)}; (2) a stability
theorem for Theorem B (structure of R when |S_aff| ≤ 2p + O(1)), starting from exhaustive data at p = 13, 17;
(3) class + version of Theorem A (series ((1+√(1+z))/2)^{ε₃/6}(1+z)^{1/2−e}); (4) a packing analogue
(upper bound 2p + O(1)); (5) F_{p²}: is Corollary B true there?

Files (all < 1 MB): `scripts/cusp_series.py` (Lemmas 2.1, 2.2, closed form of Sq3; p ≤ 101),
`scripts/thmA_sat.py`, `scripts/thmA2_sat.py` (Theorems A, A′), `scripts/thmB_check.py`, `scripts/thmB_min.py`,
`scripts/thmB_partial.py`, `scripts/thmB_extremal.py` (Theorem B, Corollary B), `scripts/cubics.py`, `scripts/sat_classes.py`,
`scripts/accounting.py` (§1, §5, §7); outputs in `out/`.

Odds (honest). NoCubic4 in full by this line: < 2 %. Cuspidal NoCubic4 in full (needs the upper half of the
window and the range c ≥ −2): ≈ 3–5 %, the missing piece being an upper bound or a stability theorem that uses
the cap. Effect on c(PG(2,p)) → ∞: none (< 1 %).

## 10. Appendix: p = 11 class scan (NUMERICAL)

`scripts/sat_classes.py 11 120 2`, output `out/sat_classes_p11.jsonl`. Question per class: is there a (1..4)-set
S of PG(2,11) with S ⊇ X (X = all smooth rational points of the representative cubic)? N = |X|. UNSAT/UNKNOWN
are solver verdicts without independent certificate; UNKNOWN = no answer within 120 s on a shared machine. SAT
models were re-verified line by line (`scripts/accounting.py`, `out/accounting_p11.txt`).

| k | class | N | verdict | \|S\| |
|---|---|---|---|---|
| 0 | y² = x³ + 0x + 1 (flex) | 12 | UNSAT |  |
| 1 | same curve, no rational flex, P₀ = (0,1) | 12 | UNKNOWN |  |
| 2 | y² = x³ + 0x + 2 (flex) | 12 | UNSAT |  |
| 3 | same curve, no rational flex, P₀ = (1,5) | 12 | UNKNOWN |  |
| 4 | y² = x³ + 1x + 0 (flex) | 12 | SAT | 21 |
| 5 | same curve, no rational flex, P₀ = (5,3) | 12 | UNKNOWN |  |
| 6 | y² = x³ + 1x + 1 (flex) | 14 | UNSAT |  |
| 7 | y² = x³ + 1x + 2 (flex) | 16 | UNSAT |  |
| 8 | y² = x³ + 1x + 3 (flex) | 18 | UNSAT |  |
| 9 | same curve, no rational flex, P₀ = (4,4) | 18 | UNSAT |  |
| 10 | y² = x³ + 1x + 4 (flex) | 9 | UNKNOWN |  |
| 11 | same curve, no rational flex, P₀ = (0,2) | 9 | UNKNOWN |  |
| 12 | y² = x³ + 1x + 5 (flex) | 11 | UNKNOWN |  |
| 13 | y² = x³ + 1x + 6 (flex) | 13 | UNSAT |  |
| 14 | y² = x³ + 1x + 7 (flex) | 15 | UNSAT |  |
| 15 | same curve, no rational flex, P₀ = (3,2) | 15 | UNSAT |  |
| 16 | y² = x³ + 1x + 8 (flex) | 6 | SAT | 21 |
| 17 | same curve, no rational flex, P₀ = (3,4) | 6 | SAT | 21 |
| 18 | y² = x³ + 1x + 9 (flex) | 8 | SAT | 21 |
| 19 | y² = x³ + 1x + 10 (flex) | 10 | UNKNOWN |  |
| 20 | y² = x³ + 2x + 0 (flex) | 12 | UNSAT |  |
| 21 | same curve, no rational flex, P₀ = (1,5) | 12 | UNSAT |  |
| 22 | y² = x³ + 2x + 1 (flex) | 16 | UNSAT |  |
| 23 | y² = x³ + 2x + 2 (flex) | 9 | SAT | 21 |
| 24 | same curve, no rational flex, P₀ = (1,4) | 9 | UNKNOWN |  |
| 25 | y² = x³ + 2x + 4 (flex) | 17 | UNSAT |  |
| 26 | y² = x³ + 2x + 5 (flex) | 10 | UNKNOWN |  |
| 27 | y² = x³ + 2x + 6 (flex) | 14 | UNSAT |  |
| 28 | y² = x³ + 2x + 7 (flex) | 7 | SAT | 21 |
| 29 | y² = x³ + 2x + 9 (flex) | 15 | UNSAT |  |
| 30 | same curve, no rational flex, P₀ = (0,3) | 15 | UNSAT |  |
| 31 | y² = x³ + 2x + 10 (flex) | 8 | SAT | 21 |
| 32 | cusp | 11 | UNKNOWN |  |
| 33 | node+ | 10 | UNKNOWN |  |
| 34 | node- | 12 | SAT | 21 |

Totals: 8 SAT, 16 UNSAT, 11 UNKNOWN.

Observations (NUMERICAL, p = 11 only, no extrapolation claimed):
- every SAT model has |S| = 21 = 2p − 1 (c = −1), D = 28 defect lines, and identity (∗) of §1 holds exactly;
- in every SAT model each point of R lies on an even R-secant (0 balanced points), so the sign argument of §5
  has no purchase on any of them;
- all classes with N ≥ 13 are UNSAT, quickly; SAT classes have N ≤ 12. The cause was not analysed; nothing
  here indicates a prime-specific effect;
- the cuspidal class, the one Theorems A, B address, is UNKNOWN here: Corollary C only excludes
  |S| ≤ 2p − 3 − h = 19 − h for it, while the models found for the other classes have |S| = 21.

