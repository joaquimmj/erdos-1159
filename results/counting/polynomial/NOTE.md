# Polynomial-method conditions for minimal cap-4 blocking sets of PG(2,p), p prime

Labels: **[proved]** = written proof below + exact checks;
**[LP+cert]** = exclusion by an exact Farkas certificate checked by `verify_o.py` (stdlib, Fraction);
**[weak/negative]** = documented dead end.

## 0. Headline
- Two lemmas from the polynomial method, valid for every minimal cap-4 blocking set S of PG(2,p), p prime
  (sections 2, 3). Both are checked on Klein's 21-set of PG(2,11) (every point, every line, and the polynomials behind
  them computed explicitly) and on random minimal blocking sets of PG(2,7), PG(2,11), PG(2,13) (section 4).
  - **Lemma P** (pencil of a point of S; Blokhuis–Brouwer bound plus a derivative refinement).
  - **Lemma Δ** (Rédei polynomial with a w-secant at infinity, plus a discriminant/degree count): for every line l with
    w = |l ∩ S| and 0 ≤ s−w−p ≤ p−2, s < 3p+3−2w:  Σ_{Q ∈ l∩S} v1(Q) ≥ β_w(s,t).
- Fed into the level-1 counting LP of `results/counting` (exact Farkas certificates, independent exact verifier):
  - **q = 11: case (5,20) is impossible [LP+cert]** (t4 = 21, 22, 23 all certified), and (6,19) again (independent of
    its DRAT proof); (6,20) shrinks to t4 ∈ {23, 26}. With the repo's DRAT-verified UNSAT of (6,19) and (6,20)
    (results/q11_cap4_min_status.md), **every case with s ≤ 20 is closed: the minimum size of a cap-4 blocking set
    of PG(2,11) is 21 (Klein's set is optimal)**, conditional on the lemmas below (proofs written, to be re-read by a
    human) and on the repo's DRAT results for (6,20).
  - **q = 13: cases 6-23 and 7-23 are impossible [LP+cert]** (and 7-22 again, independently of the hand proof);
    7-24 loses t4 = 31. Hence **a minimal cap-4 blocking set of PG(2,13) has 24 ≤ |S| ≤ 34**; 24 of the 37 cases
    remain (26 before).
  - q = 17: 9-30 loses t4 ∈ {61,62}, 9-31 loses t4 ∈ {60,61} (60 was already gone by level 2). No case closes.
  - q = 19: 10-33 excluded again (independently of its level-2 certificate); 10-34 loses t4 = 80; 11-34 loses 86.
    Nothing else up to s = 40 (`lp_p19.txt`, `verify_o_p19.txt`). No new q = 17/19 case closes.
- **Negative results** (section 6): for s ≥ 2p−1 (Lemma P) and s ≥ 2p−1+w (Lemma Δ) these methods say nothing; at
  q = 13 nothing applies for s ≥ 29. All *linear* mod-p identities of the Rédei/power-sum kind are consequences of
  the pencil sums (E0) (code argument), so no new linear condition can come from them.

## 1. Notation
S ⊂ PG(2,p) minimal blocking set with 1 ≤ |l ∩ S| ≤ 4 for every line l (cap-4), |S| = s, t_i = #lines with
|l∩S| = i, v_i(P) = #lines through P meeting S in i points. (E0): for P ∈ S, Σ v_i = p+1, Σ (i−1) v_i = s−1, v1 ≥ 1
(minimal); so on S, **v3 + 2 v4 = s − p − 2 + v1**. (E3): Σ_{Q ∈ l} v_j(Q) = t_j + p·[|l∩S| = j].
For P ∈ S and a line l ∋ P let m_l = |l ∩ S| − 1 ∈ {0,1,2,3}; μ_j(P) = #{l ∋ P : m_l ≥ j}, so
μ1 = v2+v3+v4, μ2 = v3+v4, μ3 = v4.

## 2. Lemma P [proved]
Let P ∈ S (S minimal), e := s − p − 1. Then
  (P1) v2+v3+v4 ≤ e+1, i.e. v1(P) ≥ 2p+1−s  (Blokhuis–Brouwer, 1986);
  (P2) if p ∤ e: v3+v4 ≤ e;  if p | e: v3+v4 ≤ e−1 or v2 = 0;
  (P3) if p ∤ e(e−1): v4 ≤ e−1;  if p | e(e−1): v4 ≤ e−2 or v3 = 0.
Proof. Coordinates: P = (0,0,1) and the line x = 0 is a tangent at P (exists by minimality). Lines are
u = (u0,u1,u2) (u0x+u1y+u2z = 0); P ∈ u iff u2 = 0. F(U) := Π_{b ∈ S\{P}} (b0U0 + b1U1 + b2U2), homogeneous of
degree s−1 = p+e. Every line with u2 ≠ 0 misses P, so it contains some b ∈ S\{P}: F(u0,u1,1) = 0 for all
(u0,u1) ∈ GF(p)². Dividing F(X,Y,1) by X^p−X and then by Y^p−Y (each step lowers the degree by p−1 or more) gives
F(X,Y,1) = (X^p−X)A + (Y^p−Y)B with deg A, deg B ≤ e (the remainder has degree < p in each variable and vanishes on
GF(p)², so it is 0). Homogenising (F is homogeneous of degree p+e) and putting U2 = 0:
  F(X,Y,0) = X^p A0(X,Y) + Y^p B0(X,Y),  A0, B0 forms of degree e.
On the other hand F(X,Y,0) = Π_b (b0X + b1Y) = c·Π_{l ∋ P} L_l^{m_l}, L_l the linear form vanishing at (u0:u1) of l.
Put g(X) := F(X,1,0) = X^p a(X) + b(X), a = A0(X,1), b = B0(X,1), deg a, deg b ≤ e. The root x ∈ GF(p) of g ↔ the
line (x,1,0) through P, with multiplicity m_l; the remaining line (1,0,0) (x = 0) is the tangent, so deg g = p+e and
the X^{p+e}-coefficient a_e of a is ≠ 0.
Since (X^p)' = 0, g^{(i)} = X^p a^{(i)} + b^{(i)}, so for x ∈ GF(p): g^{(i)}(x) = h_i(x), h_i := X a^{(i)} + b^{(i)}.
As m_l ≤ 3 < p, a root x has multiplicity ≥ j iff h_0(x) = … = h_{j−1}(x) = 0. So μ_j ≤ #roots of h_{j−1} if
h_{j−1} ≠ 0. Degrees: h_i has degree ≤ e−i+1 and X^{e−i+1}-coefficient e(e−1)…(e−i+1)·a_e.
 - h_0 = Xa + b has degree exactly e+1 ⇒ μ1 ≤ e+1 (P1).
 - h_1: if p ∤ e it has degree exactly e ⇒ μ2 ≤ e. If p | e: either h_1 ≠ 0 of degree ≤ e−1 (μ2 ≤ e−1), or h_1 = 0,
   and then every root of g has multiplicity ≥ 2, i.e. no line through P is a 2-secant: v2 = 0 (P2).
 - h_2 the same with e(e−1): μ3 ≤ e−1, or (p | e(e−1)) μ3 ≤ e−2 or h_2 = 0 ⇒ every double root is triple ⇒ v3 = 0 (P3). ∎
Content: at q = 13 only for s ≤ 25 (P1, P2) (for s ≥ 26 the counting already implies them); at q = 11 for s ≤ 21.

## 3. Lemma Δ [proved]
Let l∞ be a line with w := |l∞ ∩ S| ≥ 1, e := s − w − p, and assume (a) 0 ≤ e ≤ p−2 and (b) s < 3p + 3 − 2w. Then
  Σ_{R ∈ l∞ \ S} Σ_{l ∋ R, l ≠ l∞} (|l ∩ S| − 2)_+  ≤  e(e−1),                                            (Δ)
equivalently (by (E3) on l∞ and v3+2v4 = s−p−2+v1 on S)
  Σ_{Q ∈ l∞∩S} v1(Q) ≥ β_w := t3 + 2t4 + (w−1)(w−2) − w(s−p−2) − e(e−1).
Summed over the w-secants: Σ_{P∈S} v_w(P) v1(P) ≥ t_w β_w (linear in the type counts). For w = 1 (take l∞ a tangent
at P, which exists): v1(P) ≥ β_1 for every P ∈ S.
Proof. Coordinates: l∞ = {z = 0}, the vertical direction V = (0,1,0) ∈ S ∩ l∞. A := S \ l∞ ⊂ AG(2,p), |A| = p+e.
M := {m ∈ GF(p) : (1,m,0) ∉ S}, |M| = p+1−w. For m ∈ M, every line y = mx + c passes through (1,m,0) ∉ S, so
its intersection with S lies in A: n_m(c) := |A ∩ {y = mx+c}| = |l∩S| ∈ {1..4}. Put e_m(c) = n_m(c) − 1 ∈ {0..3}.
(i) Rédei polynomial R(X,Y) = Π_{(a,b) ∈ A} (X − b + aY) = Σ_j (−1)^j σ_j(Y) X^{p+e−j}, deg σ_j ≤ j.
For m ∈ M: R(X,m) = Π_c (X−c)^{n_m(c)} = (X^p − X)·Q_m(X), Q_m = Π_c (X−c)^{e_m(c)} monic of degree e. In
(X^p − X)Q_m = X^p Q_m − X Q_m the coefficients of X^{p+e}, …, X^p are those of Q_m, because X·Q_m has degree
e+1 ≤ p−1 < p. Hence with G(X,Y) := Σ_{j=0}^{e} (−1)^j σ_j(Y) X^{e−j}
(monic in X, coefficient of X^{e−j} of degree ≤ j): **G(X,m) = Π_c (X−c)^{e_m(c)} for every m ∈ M.**
(ii) G is squarefree over GF(p)(Y). Else G = π²K with π irreducible, monic in X, of X-degree h ≥ 1 and total degree
h (homogenise: a factor of a homogeneous polynomial with constant X^e-coefficient is homogeneous with constant
leading X-coefficient). (Separability: every irreducible factor of G has X-degree ≤ e < p, so it is separable; with (ii), Disc_X G ≠ 0.
The repeated factor π can be taken in GF(p)[X,Y], monic in X, by Gauss's lemma.)
For m ∈ M, π(X,m)² divides Π (X−c)^{e_m(c)} with e_m ≤ 3, so π(X,m) has h distinct roots c, each with
e_m(c) ≥ 2, i.e. the h lines are ≥3-secants of A. Let L_π be these h|M| lines.
 - If h ≥ 2, π has no linear factor, so for an affine point Q = (a,b), π(b − aY, Y) is a nonzero polynomial of
   degree ≤ h (it is 0 only if X − b + aY divides π); Q lies on ≤ h lines of L_π. Double count incidences:
   3h|M| ≤ Σ_{l ∈ L_π} |l ∩ A| ≤ h|A|, so 3(p+1−w) ≤ s−w, i.e. s ≥ 3p+3−2w, contradicting (b).
 - If h = 1, π = X − αY − β: all lines y = mx + αm + β, m ∈ M, pass through Q0 = (−α, β) and are ≥3-secants. If
   Q0 ∈ S, the other w lines through Q0 join it to the points of l∞∩S, so Q0 is on no tangent: contradicts minimality.
   If Q0 ∉ S, s = Σ_{l ∋ Q0} |l∩S| ≥ 3(p+1−w) + w: contradicts (b).
(iii) D(Y) := Disc_X G ∈ GF(p)[Y] is ≠ 0 by (ii) and has degree ≤ e(e−1) (isobaric of weight e(e−1) in the
coefficients, σ_j of weight j and degree ≤ j).
(iv) For m ∈ M, ord_{Y=m} D ≥ Σ_c (e_m(c) − 1)_+. Proof: f(X) := G(X, m+T) ∈ GF(p)[[T]][X] is monic with
f ≡ Π_c (X−c)^{e_m(c)} mod T; by Hensel f = Π_c f_c, f_c ≡ (X−c)^{e_m(c)} mod T. Disc f = Π Disc f_c · Π Res(f_c,f_c')²,
and the resultants are units (c ≠ c'). After X → X+c, f_c = X^μ + Σ_{i<μ} α_i X^i with T | α_i; Disc is isobaric of
weight μ(μ−1) with α_i of weight μ−i ≤ μ, so each monomial has ≥ μ−1 factors α_i: T^{μ−1} | Disc f_c.
(v) Summing (iv) over the distinct m ∈ M: Σ_{m∈M} Σ_c (e_m(c) − 1)_+ ≤ deg D ≤ e(e−1). The left side is the left
side of (Δ): for R = (1,m,0), the lines through R other than l∞ are the y = mx + c, (e_m(c) − 1)_+ = (|l∩S|−2)_+.
(vi) Equivalent form: Σ_{R ∈ l∞\S} (v3(R) + 2v4(R)) = t3 + 2t4 + p([w=3] + 2[w=4]) − Σ_{Q∈l∞∩S}(v3+2v4)(Q) by (E3);
subtract the contribution (w−2)_+ of l∞ itself at each of the p+1−w points R, and use v3+2v4 = s−p−2+v1 on S. ∎
Where it applies at q = 13: w = 4 for s ≤ 28, w = 3 for s ≤ 27, w = 2 for s ≤ 26, w = 1 for s ≤ 25 ((b) always holds
there). At q = 11: s ≤ 24 (w = 4) etc. Klein's set (q = 11, s = 21, w = 4, e = 6): every 4-secant has Σ v1 = 16 ≥
β_4 = 14 and left side 28 ≤ 30: the bound is nearly tight on the one known example.

## 4. Checks
- `check_real.py file p [--algebra]`: counting forms of Lemma P (every essential point) and Lemma Δ (every line,
  formula (vi) asserted equal to the direct count) on real sets; with `--algebra` also computes, for every P, the
  polynomial g, checks the lacunary gap, a, b, h_i and the root counts, and for every applicable line computes
  R, G, checks G(X,m) = Π(X−c)^{e_m(c)} for m ∈ M, deg σ_j ≤ j, computes D = Disc_X G (Sylvester/Bareiss over
  GF(p)[Y]), and checks D ≠ 0, deg D ≤ e(e−1), ord_m D ≥ Σ (e_m−1)_+. Klein's 21-set: 21 points, 133 lines (all w),
  all pass. PG(2,7) sets (results/q7_cap4.txt, results/test_sets/*; the test sets are not minimal, only their
  essential points are checked): Lemma P passes; Lemma Δ does not apply (s too large).
- `test_random.py p n seed`: random minimal blocking sets (arbitrary intersection sizes, sizes p+1 .. 2p+4) of PG(2,7)
  (60 sets), PG(2,11) (40), PG(2,13) (30): the general form of Lemma P (μ_j bounds, multiplicities < p) on 1824 points
  (969 with e ≤ p−2; the μ2 bound is attained in 5 cases, so the test is not vacuous), and the core of Lemma Δ
  ((iii)–(iv): degree of D and orders) on 606 lines. All pass.
- `test_affine.py p |M| trials seed`: random A ⊂ AG(2,7) with all lines in |M| directions meeting A in 1..4 points
  (local search), |A| < 2|M|+1 (affine hypothesis without minimality): D ≠ 0 and (Δ) hold (22 sets).
- `check_known_o.py file p`: the actual type counts of Klein's set satisfy the whole extended system of
  `verify_o.py` (all 133 point types admitted, equalities, Δ_w inequalities: (w, Σ v_w v1, t_w β_w) = (3, 336, 168),
  (4, 336, 294)). Also q7_cap4.txt (lemmas vacuous there).

## 5. Counting results [LP+cert]
`lp_o.py p [smax]` (HiGHS): for every case (k,s) of `gen_cube.py p --list` and every spectrum t with 4t4 ≤ ks that
survives the old level-1 LP, adds Lemma P and Δ_1 as type restrictions and Δ_2..Δ_4 as linear inequalities, and
writes exact Farkas certificates (`certs_o_p{p}.json`). `verify_o.py p` (stdlib, Fraction, own enumeration of the
types and rows, re-derives the type restrictions from the lemma statements) checks the repo's level-1 certificates and
these, and prints the combined status (`verify_o_p11.txt`, `verify_o_p13.txt`, …).
Certificate form: y (equalities), λ_k ≥ 0 (some S-point has v4 = k), λ_Dw ≥ 0; for every admitted column
y·col + λ_k[v4 = k] + Σ λ_Dw v_w v1 ≤ 0 and y·rhs + λ_k + Σ λ_Dw t_w β_w > 0.
- q = 11 (`verify_o_p11.txt`): (6,19) t4 = 24; **(5,20) t4 = 21, 22, 23**; (6,20) t4 = 22, 27. Ablation
  (`ablate.py`): Δ_w alone kills (6,19) and (5,20) t4 = 21, 22; t4 = 23 needs (P1) too.
  Example, (5,20), t4 = 23, t = (86,10,14,23): with (P1) v1 ≥ 3 on S and Δ_4 (β_4 = 18), the certificate is
  19 v1v4 + 50 v2 + 5 v3 − 97 v4 ≤ 0 on every admitted S-type, while 19·23·18 + 50·20 + 5·42 − 97·92 = 152 > 0.
- q = 13 (`verify_o_p13.txt`): 7-22 (t4 = 29), **6-23 (32,33,34), 7-23 (33,34,35)**, 7-24 t4 = 31. Ablation: Δ_w
  alone already kills 6-23 and 7-23.
- q = 17 (`lp_p17.txt`, s ≤ 36): 9-30 t4 61, 62; 9-31 t4 60, 61. q = 19 (`lp_p19.txt`, s ≤ 40): 10-33 (81), 10-34 (80),
  11-34 (86); nothing else.

## 6. Negative results and limits [weak/negative]
- Range: Lemma P is implied by (E0) once s ≥ 2p (it is about the lacunary gap of g, empty for e ≥ p−1); Lemma Δ needs
  e = s−w−p ≤ p−2. At q = 13 nothing applies for s ≥ 29; at q = 17 for s ≥ 37; q = 19 for s ≥ 41.
- Linear identities: the vector N = (|l∩S|)_l mod p lies in the p-ary code D of the dual plane (span of pencils).
  For p prime, D^⊥ = ⟨pencil_P − pencil_Q⟩ (the classical dimension count (p²+p+2)/2, and the differences are
  orthogonal to all pencils), so every GF(p)-linear identity in the line sizes valid for all point sets (power sums
  Σ_c n_m(c) c^k as polynomials in m, the power-sum lemma used for case 6-27, Rédei σ_j degree bounds for j ≤ p−2) follows from
  "all pencil sums ≡ s mod p", i.e. from (E0). New information only comes from non-linear facts (multiplicities,
  factorisation, discriminants), as in Lemmas P and Δ.
- Dual Bezout: with P ∈ S, F(X,Y,1) = (X^p−X)A + (Y^p−Y)B and the ≥2-secants not through P are common zeros of A and
  B (deg ≤ e) ⇒ at most e² of them unless A, B share a component. Too weak (q=13, s=23: 81 vs ~ 45 lines).
- Complement T = PG(2,p) \ S is a (p−3)-fold blocking set; the multiplicity version of the Rédei argument at a point of
  T gives a lacunary gap only if s > 3p+1, so nothing for our s.
- Weil/Homma–Kim type point counts on the curve G = 0: need t3'+2t4' < p−1; far from true.

## 7. Not done / risks / suggestions
- Lemma Δ is the load-bearing ingredient (q=11 (5,20), q=13 s=23). Independent checks on 2026-12-04: three separate
  re-derivations of the proofs found no gap; an exhaustive search (p=5; p=7, e ≤ 3), random minimal blocking sets of
  PG(2,p), p=5,7,11,13 (about 10^7 lines), and the double-swap neighbourhoods of Klein's set and the Illés–Pisinger
  24-set gave no counterexample; (Δ) is attained with equality in small cases and fails without minimality (p=5).
  A separate exact checker re-validated all certificates (and all 14 new ones fail without the lemma rows).
  A human re-read before publication is still advised.
- Literature (2026-12-04, PRIOR_ART.md): (P1) is Blokhuis–Brouwer (Bull. LMS 18 (1986) 132–134); (P2)/(P3) use the
  standard derivative device (Rédei; Blokhuis ICM 2002), not found stated; steps (iii)–(v) of Δ are a variant of the
  Weiner / Szőnyi–Weiner resultant lemma (Weiner, FFA 10 (2004), Lemma 3.4; Szőnyi–Weiner, arXiv:1901.09649,
  Result 2.1, Remark 2.4) with u = G, v = G_X. Step (ii) and the cap-4 inequalities were not found in the sources read.
  Never call any of this new.
- Per-line use (stronger): a line of type w must carry S-points with Σ v1 ≥ β_w. This filters line compositions in
  level 2 (the level-2 generator): drop compositions of type w violating it, and restrict S-types by Lemma P and Δ_1.
  Tried with a patched copy of the level-2 generator/verifier (not included here: S-types filtered by
  Lemma P and Δ_1, compositions of type w filtered by Σ v1 ≥ β_w, same filters in the verifier). q = 13: 7-24 t4 = 32
  killed and verified ( 27 types, 129 x instead of 40 types, 439 x), but plain
  level 2 kills it too; 6-24 t4 = 35, 36 give exactly the plain level-2 survivor counts (179, 425). So at s ≥ 24 the per-line
  filter adds speed, not exclusions (also 6-25 t4 = 35 and 7-24 t4 = 33: survivors remain, 442 for 7-24/33). β_w falls fast with s (at s = 24, β_4 = 51 − t4, β_3 ≈ 7, β_2 < 0; at s = 25,
  β_4 = 43 − t4): the method is strong at s ≤ 23 only. No compute item prepared (nothing heavy is needed: all
  certificates check in seconds locally).
- Budget exploration (`budget.py`, Klein): ord_m D equals the required Σ(e_m−1)_+ exactly on every line, the
  directions of l∞ ∩ S contribute no zeros, and the remaining 2 (w = 4) / 6 / 14 zeros lie outside GF(p). So no easy
  sharpening of (Δ) from extra rational zeros of D.
- The q=11 conclusion min = 21 relies on the repo's DRAT proofs for (6,20) (not re-checked here) and on the repo's
  case split (ENCODING.md §11, Blokhuis s ≥ 18).

## 8. Reproduce (all local, seconds to minutes, nice -n 10)
    python3 check_real.py /home/user/erdos-1159/results/q11_cap4.txt 11 --algebra
    python3 test_random.py 7 60 1; python3 test_random.py 11 40 2; python3 test_random.py 13 30 3
    python3 test_affine.py 7 7 12 1; python3 test_affine.py 7 6 10 2
    python3 check_known_o.py /home/user/erdos-1159/results/q11_cap4.txt 11
    python3 lp_o.py 11 24; python3 lp_o.py 13 30; python3 lp_o.py 17 36; python3 lp_o.py 19 40   # -> certs_o_p*.json
    python3 verify_o.py 11 (13, 17, 19)       # exact check of the repo's level-1 certificates + certificates of this directory
    python3 ablate.py 11 5-20,6-19,6-20       # which lemma does what
Files: geom.py (PG(2,p) + GF(p)[Y] polynomials, resultant by Bareiss), check_real.py, test_random.py, test_affine.py,
check_known_o.py, lp_o.py, verify_o.py, ablate.py, budget.py, certs_o_p{11,13,17,19}.json, verify_o_p*.txt, lp_p17.txt,
lp_p19.txt.
