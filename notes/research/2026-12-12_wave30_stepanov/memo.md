# Wave 30 — Stepanov / auxiliary polynomials using the UPPER multiplicity bound (W30-stepanov)

Lens: the Rédei polynomial R(U,V,W) = Π_{P∈S}(P·X) of a cap-C blocking set S ⊂ PG(2,p) has multiplicity
n_L ∈ [1, C] at every rational point L of the dual plane. Lower multiplicity bounds are the standard engine
(Blokhuis, Ball, Szőnyi–Weiner). This memo asks what the **upper** bound n_L ≤ C can do in a Stepanov /
auxiliary-polynomial / lacunary argument, and where exactly it meets the degree barrier (≈ p against √p) of
W2-footprint, W8-redei, W10-polymult, W13-galois, W16-nearcube and W17.

Status: research memo, reviewed (review.md); no route to a proof — the upper bound enters only through the complement curve / e*, which is ≤ e0 ≈ Cp/(C+1) and equals e0 on every non-orbit prime witness; §1.3 corrected (order-n_L Hasse derivatives are not blind). Required review edits 1–7 applied.

Labels: **solid** = proved here (short proofs given) or elementary; **verified** = checked numerically by the scripts
below; **heuristic** = supported by data or by a standard but unchecked argument; **refuted** = false.
Notation: s = |S|, t_i = number of i-secants, N = p²+p+1, f = (f1,f2,f3) = X × X^{(p)} (the 2×2 minors of
[X | X^{(p)}], f1 = X2 X3^p − X3 X2^p and cyclically), ℓ_P(X) = P·X.

## 0. Summary

1. **Three algebraic forms of "n_L ≤ C"** (Section 1). (a) The fibre complement Q_m = (X^p−X)^C / H(X,m) is a
   polynomial (upper Rédei). (b) The Frobenius–Euler identity Σ_i X_i^p ∂_i R = R·g with
   g = Σ_{P∈S} ℓ_P^{p−1}, where g(L) ≡ s − n_L (mod p) (solid, verified). (c) A glued complement curve A with RA ∈ (f)^C
   (Section 4). Forms (a) and (b), through values of R, g and Frobenius twists at rational points, Hasse
   derivatives of order < n_L, and the fibre power-sum form, carry only the load vector mod p, so they are
   weight-linear (W13-galois / W18-pseudoG blindness). This does **not** extend to Hasse derivatives of order n_L,
   whose tangent cone recovers S ∩ L (Section 1.3). Form (b) yields only C ≥ 3, in every plane.
2. **The upper Rédei conditions are vacuous across the counting window** (Prop 2, solid: closed-form proof, and
   verified up to p = 2000). The complement fibre polynomial has degree Cp − s′ ≥ p − 2 at every window size once
   p > p_C, where p_C is the largest prime ≤ C² − 4C + 5 (p_C = 5, 7, 17, 23, 37, 47, 61, 79, 101 for C = 4..12;
   valid for every C ≥ 4). The non-vacuous upper-lacunary regime s′ ≥ (C−1)p + 3 is the regime of Ball's (k,n)-arc
   bound in prime planes. So no lacunary "degree < p" statement exists on the upper
   side. On the lower side the excess has degree ≈ (C/2 − 1)p at the centre. This is the two-sided degree barrier.
3. **Hasse derivatives see only the characteristic** (Lemma 3, solid, folklore). A fibre excess polynomial is a
   p-th power exactly when every exponent n_L − 1 is ≡ 0 (mod p) (Lemma 4, solid, verified). For C ≤ p this never
   happens in a blocking set of size > p + C. At q = 9 every pencil through a non-S point of the Baer subplane and of the
   unital is a p-th-power pencil (78/78, 63/63), and so are 52/703 at q = 27. Derivative-based uses of the upper bound
   therefore detect **char p ≥ C**, not primality. The q = 9 / 27 sanity test cannot tell the two apart
   (heuristic remark, Section 3).
4. **Main object, the upper complement curve (not found in the repo; literature check limited; related classical
   objects — Segre's lemma of tangents, (k,n)-arc deficiency curves, Ball 1996 — not compared).** For e < p, the curves A of
   degree C(p+1) − s + e with RA ∈ (f)^C correspond bijectively (Theorem 5, solid) to bidegree-(C,e) forms
   G(P,X) mod (P·X) vanishing on the fibres {(P,X): P ∈ S, P·X = 0} of the flag variety. Such an A has multiplicity
   ≥ C − n_L at every rational L. For e = 0 it restricts on each dual line ℓ_Q (Q ∉ S) to the pencil complement
   Π(t − t_L)^{C−n_L}: it is the exact upper analogue of R. Define e*(S) = least such e.
   - Bezout capacity (Theorem 7, solid): if e*(S) = e then s ≤ (C+e)² + C, or S ⊆ Γ ∪ E with deg Γ ≤ C+e and
     |E| ≤ (C+e)² + C. With a monodromy/Chebotarev lemma (conditional, Section 4.5), e* = O(log p) is impossible for
     large prime p. At q = 9 this is exactly where the unital (Hermitian quartic, e* = 0) escapes.
   - Generic threshold (Prop 6, solid): e*(S) ≤ e0(s,C) = min{e : (C+1)(C+e+2) > 2s}. This is ≈ Cp/(C+1) at the
     window centre, while Theorem 7 needs e* ≲ √(Cp/2) and the Chebotarev step needs e* = O(log p).
   - **Monotonicity barrier (Lemma 6′, solid for one line; the reading is heuristic).** Every line with n_L ≥ C+2
     forces an interpolation dependency. The cap n_L ≤ C is strictly stronger than the absence of these trivial
     dependencies (n_L ≤ C+1), and heuristically it pushes e* *up* towards the generic value, so the upper
     multiplicity bound works against Stepanov's existence step. This is not a theorem: the orbit sets below are cap
     sets with e* < e0.
   - **Data (verified, 73 sets).** All 15 non-orbit prime-field witnesses have e* = e0 exactly
     (p = 7, 13, 17, 19, 23, 29, 31, 37, C = 4..6, s up to 95), except p17_C5_s33 (e* = e0 − 1; tie case
     h0(5,4) = 165 = s·e0 = 33·5 with dim V_4 = 4, so σ = 4; the source of the dependencies, possibly the stabiliser of
     order 4, is not identified). Sets built from finite-group orbits (Hesse, Klein, icosahedral, octahedral, A5, IP24 = elliptic curve
     plus 6 points) are special (e* < e0; e* = 0 means S lies on a degree-C curve), but only at fixed small sizes.
     q = 27 cap-4 set: e* = 10 against e0 = 16. q = 9 unital: e* = 0 against e0 = 6.
5. **Verdict.** The upper multiplicity bound can be made algebraic (complement curve A, invariant e*). In every
   Stepanov-type use, either it is weight-linear (blind), or it lands in degree ≥ p (vacuous), or (heuristically, Lemma 6′) it pushes the
   auxiliary-polynomial threshold to the generic value ≈ Cp/(C+1), far above the Bezout capacity √(Cp/2) and the
   Chebotarev range O(log p). ROUTE TO PROOF: no.

Compute: one core, nice 19, about 20 CPU-minutes in total. All outputs are in `out/`.

## 1. Setup: three algebraic faces of the upper bound

S ⊂ PG(2,p), s = |S|, every line load n_L ∈ [1, C], C < p. R(X) = Π_{P∈S} ℓ_P(X) is a product of s distinct
rational lines of the dual plane. The multiplicity of R at a rational dual point L is exactly n_L, because the
factors vanishing at L are the ℓ_P with P ∈ L, each to order 1.

**1.1 Fibre form (upper Rédei).** Fix a line ℓ∞ with w = |S ∩ ℓ∞|, put s′ = s − w, take affine points (a_i,b_i) and
H(X,Y) = Π_i (X + a_iY − b_i). For every m ∈ F_p, H(X,m) = Π_{x∈F_p}(X−x)^{k_x} with
k_x = n_L − [D_m ∈ S] ∈ [0, C] (L the line of slope m and intercept x, D_m its point at infinity). Hence

  Q_m(X) := (X^p − X)^C / H(X,m) ∈ F_p[X],  deg Q_m = Cp − s′,        (U)

and Q_m splits with multiplicities C − k_x. The lower bound gives (X^p−X) | H(X,m) when D_m ∉ S (the usual
G_m = H/(X^p−X) of degree s′ − p). The upper bound gives (U).

**1.2 Frobenius–Euler identity (Prop 1, solid; verified `identities.py` I1, p = 5, 7, random 2p-sets).**

  Σ_i X_i^p ∂R/∂X_i = R · g,  g := Σ_{P∈S} ℓ_P^{p−1},  and  g(L) ≡ s − n_L (mod p) for rational L ≠ 0.

*Proof.* ∂_i R = Σ_P P_i R/ℓ_P. Since P has F_p-coordinates, Σ_i X_i^p P_i = ℓ_P(X)^p, so the left side is
R Σ_P ℓ_P^{p−1}. At a rational L, ℓ_P(L)^{p−1} = 1 unless P ∈ L. ∎

So "n_L ∈ [1,C]" ⇔ the function x ↦ Π_{j=1}^{C}(g(x) − (s−j)) vanishes on F_p³∖{0}. If s ≢ 1..C (mod p), this
function is c·δ_0 with c ≠ 0, whose reduced degree is 3(p−1). Since deg ≤ C(p−1), the only consequence is C ≥ 3. The
same argument works verbatim over F_q with q−1, so it is field-agnostic and useless here (it is W13-galois Th. 2 in
polynomial dress).

**1.3 Blindness of rational-point evaluations (restricted; corrected after review).** Any polynomial identity in
the values of R, g and their Frobenius twists, and in Hasse derivatives of R of order < n_L (which vanish),
*evaluated only at rational points*, is a function of the load vector n, and its reduced-degree content is that of
n mod p. This does **not** hold for Hasse derivatives of order n_L: at a rational L they give the tangent cone
(Π_{P∉L} P·L)·Π_{P∈S∩L} ℓ_P, which determines S ∩ L, and hence S, which n mod p does not. (Over Z the load vector
determines S anyway, since the incidence matrix is invertible over Q; the meaningful claim is the mod-p one, and it
fails for order-n_L derivatives.) That vector lies in the F_p line code and is weight-linear in 1_S, so the
uniform weight of W13-galois Th. 1 imitates it. The fibre version is W18-pseudoG B1: the Rédei constraint
"coefficient of X^{s′−j} has Y-degree ≤ j" for j ≤ p−2 is equivalent, by truncated log/exp (valid below degree p in
characteristic p), to the power-sum conditions "Σ_x k_{m,x} x^t has m-degree ≤ t", which are linear in k. For
j ≥ p−1 the constraint is vacuous on F_p, since every function F_p → F_p has degree ≤ p−1. (Solid, elementary; it
restates W18-pseudoG B1.) The non-linear content therefore lives in **curve-level** objects (non-rational points,
exact degrees). Section 4 builds one that sees the upper bound.

## 2. Upper Rédei lacunary conditions are vacuous in the window (Prop 2, solid)

Expand (U) as a Laurent series in 1/X with c_i(Y) = b_i − a_iY and h_j the complete homogeneous symmetric
polynomials: 1/H = X^{−s′}Σ_j h_j(c)X^{−j} and (X^p−X)^C = X^{pC}Σ_r(−1)^r C(C,r) X^{−r(p−1)}. Q_m is a polynomial
for all m ∈ F_p, so for every n > Cp − s′:

  Φ_n(Y) := Σ_{r≥0} (−1)^r C(C,r) h_{n−r(p−1)}(c(Y)) vanishes on F_p.

For n ≤ p−2 only r = 0 occurs, and h_n(c(Y)) has Y-degree ≤ n < p, so **h_n(c(Y)) ≡ 0 identically for
Cp − s′ < n ≤ p−2**. This genuine lacunary statement is non-empty iff s′ ≥ (C−1)p + 3.

**Prop 2.** For every C ≥ 4 and every prime p > p_C, where p_C is the largest prime ≤ C² − 4C + 5, every s in the
counting window s² − (C(p+1)+1)s + CN ≤ 0 has Cp − s ≥ p − 2, so the range above is empty.
*Proof.* Substituting s = (C−1)p + 3 into s² − (C(p+1)+1)s + CN gives p² − (C² − 4C + 5)p − (2C − 6), which is
positive for p > C² − 4C + 5. Since (C−1)p + 3 also exceeds the vertex ≈ Cp/2, the window top is ≤ (C−1)p + 2. ∎
The values p_C = 5, 7, 17, 23, 37, 47, 61, 79, 101 for C = 4, …, 12 agree with an exact scan over primes < 2000
(`window.py`, `out/window.out`).

Prior art: the non-vacuous upper-lacunary regime s′ ≥ (C−1)p + 3 is the regime of Ball's (k,n)-arc bound in prime
planes, k ≤ (n−1)p + 1 for n ≤ (p+3)/2 (Ball 1996; cited in PRIOR_ART.md; exact hypotheses still to confirm from the
paper). Under Ball's hypotheses the upper range is empty for every s, not only in the window. Trimming window tops at
p ≤ p_C with the upper-Rédei identities is essentially Ball's theorem (review.md finds 90 pairs (C, p) with
C ≤ (p+3)/2 where the window top exceeds (C−1)p + 1; e.g. C = 12, p = 23: 263 against 254). Asymptotically Cp − s_max ≈ x₋p, where x± = (C ± √(C²−4C))/2. Since x₋ = C/x₊ > C/(C−1) > 1, the
complement degree exceeds p by a constant fraction (1.92p at C = 4, 1.38p at C = 5, 1.16p at C = 8 for p = 1009).
At the centre s ≈ Cp/2, deg G_m = s′ − p ≈ (C/2 − 1)p and deg Q_m ≈ (C/2)p.

So the lacunary range is two-sided: lower conditions need s′ − p < p/2 (Blokhuis range), upper conditions need
Cp − s′ < p − 2, and the window centre lies outside both for every C ≥ 4. (C = 4 is borderline: deg G_m ≈ p − w at
s = 2p, the W17-halfwindow regime, where the near-cube analysis of W16 applies and stops at its 2/3 barrier.)

## 3. Hasse derivatives, p-th powers, and "char ≥ C" versus primality

**Lemma 3 (solid, folklore).** The Hasse derivatives D^{(j)}X^n = C(n,j)X^{n−j} on F_q[X] depend only on the
characteristic (Lucas). Every derivative identity therefore holds verbatim over F_p and over F_{p^h}. What separates
F_p from F_q is the vanishing polynomial (X^p − X against X^q − X) combined with a degree < p (not < q) hypothesis.

**Lemma 4 (solid; verified `pthpower.py`).** For D ∉ S and a line ℓ∞ ∋ D, the pencil excess
G_D(X) = Π_{L∋D, L≠ℓ∞}(X − x_L)^{n_L−1} lies in F_q[X^p] iff p | n_L − 1 for all those L, by uniqueness of partial
fractions of G′/G. If C ≤ p, this forces n_L = 1 for all but one line through D, so s ≤ p + C. Hence in a prime plane
no pencil is a p-th power pencil when s > p + C.

Data (`out/pthpower.out`): Baer(9) 78/78 and unital(9) 63/63 non-S points carry p-th-power pencils. A W19 q = 9 18-set
has 16/73 and the q = 27 54-set has 52/703. The p = 7..19 witnesses have 0.

**Consequence (heuristic remark).** Any argument using the upper bound through derivatives ("G is not a p-th power,
hence G′ ≠ 0") uses **C ≤ p**, that is char ≥ C, rather than primality. Such an argument would also bound
c(PG(2,p^h)) for every fixed p ≥ C, including q = 25 and 49. No known example contradicts this: c(PG(2,25)) is open
(untried item 8). The q = 9 / 27 test only shows that an argument fails in characteristic 3 with C = 4. It cannot show
that the argument uses primality. Future lemmas should also be run at q = 25 or 49 if a cap-4/5 set there is ever
found.

## 4. The upper complement curve and the flag-interpolation invariant e*(S)

### 4.1 Definition and the gluing theorem

**Lemma 5 (solid; verified `identities.py` I2 with non-rational X ∈ ℓ_P over GF(25)).** For rational P and X on the
dual line ℓ_P = {P·X = 0}, f(X) = X × X^{(p)} = M_P(X)·P, where M_P = λμ^p − λ^pμ in a parametrisation
X = λu + μv of ℓ_P. M_P is a nonzero form of degree p+1 vanishing exactly at the p+1 rational points of ℓ_P.
(*Proof.* X × X^{(p)} = (λμ^p − λ^pμ)(u×v), and u×v ∥ P.)

**Theorem 5 (solid for 0 ≤ e < p).** Let V_{C,e}(S) be the space of bihomogeneous forms G(P,X) of bidegree (C,e),
taken modulo (P·X), with G(P,X) = 0 whenever P ∈ S and P·X = 0. The map G ↦ F = G(f(X), X) induces an isomorphism

  V_{C,e}(S) ≅ { A : deg A = C(p+1) − s + e,  R·A ∈ (f1,f2,f3)^C }.

Every such A satisfies mult_L(A) ≥ C − n_L at every rational L. On a dual line ℓ_Q with Q ∉ S, A restricts to
Π_{L∋Q}(t − t_L)^{C−n_L} times a binary form of degree e. For e = 0 this is exactly the pencil complement polynomial
(or 0). A is the upper analogue of R, whose restriction is Π(t − t_L)^{n_L}.

*Proof.* (i) F|ℓ_P = M_P^C·G(P,·)|ℓ_P by Lemma 5 and the homogeneity of degree C in P. The ℓ_P (P ∈ S) are distinct
lines, so R | F ⇔ G vanishes on all fibres over S. (ii) Kernel of G ↦ G(f,X): (f) is the ideal of the reduced point
set PG(2,p) (perfect of codimension 2; Hilbert–Burch syzygies X and X^{(p)}). It satisfies G_∞, since reduced points
are local complete intersections and μ = 3 at the irrelevant ideal. So (f) is of linear type
(Herzog–Simis–Vasconcelos), and the kernel is generated by P·X and P·X^{(p)}. In X-degree e < p only (P·X)
contributes. Numerical check: dim (f)^C_{C(p+1)+e} = h0(C,e) = (C+1)(e+1)(C+e+2)/2 in all 12 cases tested
(`out/identities.out`, I3, p = 3, 5, 7, C ≤ 4). (iii) mult_L(F) ≥ C and mult_L(R) = n_L. (iv) On ℓ_Q the forced zeros
of A have total order Σ_{L∋Q}(C − n_L) = C(p+1) − s = deg A − e. ∎

Remark (verified, I3): the symbolic power I^{(C)} (multiplicity ≥ C at all rational points) equals (f)^C in degree
C(p+1) in all cases tested. In degree C(p+1)+e with e > 0 it can be strictly larger (p = 5, C = 3, e = 2: 45 against
42; p = 5, C = 2, e = 3: 43 against 42; p = 3, C = 2, e = 1: 16 against 15). The theorem is therefore stated with
(f)^C. Using I^{(C)} is an untried enlargement.

Define **e*(S) = min{e ≥ 0 : V_{C,e}(S) ≠ 0}**. If G ∈ V_e then X1·G ∈ V_{e+1} (the flag variety is integral), so
dim V_{C,e} is monotone in e. e*(S) = 0 iff S lies on a curve of degree C.

### 4.2 Generic threshold and the monotonicity lemma

**Prop 6 (solid).** dim V_{C,e}(S) ≥ h0(C,e) − s(e+1), since each P imposes e+1 conditions (a binary form of degree e
on ℓ_P). Hence e*(S) ≤ e0(s,C) := min{e : (C+1)(C+e+2) > 2s} for **every** S. At the centre s ≈ Cp/2,
e0 ≈ Cp/(C+1) − C − 2.

**Lemma 6′ (solid for one line; additivity checked numerically at p = 13 only).** If a line L_{X0} contains n ≥ C+2 points
P_1..P_n of S, the n functionals G ↦ G(P_i, X0) all factor through the (C+1)-dimensional space of restrictions
G(·,X0)|L_{X0}. This gives n − C − 1 linear dependencies among the conditions, so
dim V ≥ h0 − s(e+1) + (n − C − 1). Control (`richline.py`, `out/richline.out`, p = 13, C = 5, s = 30, e = 3,
h0 = s(e+1) = 120): random sets with max load 6 have σ = 0; a planted 7-point line gives σ = 1 (predicted ≥ 1); a
planted 9-point line gives σ = 6, 7 (predicted ≥ 3). The p = 17 controls (`out/richline.out`) give σ = 0 or 1–3
against "predicted" 2, 5, 6: they are overdetermined (conditions > h0), where dependencies do not lower the rank below
h0, and "predicted_lower_bound" counts dependencies, not σ. Dependencies enter dim V only through
h0 − s(e+1) + #deps, so they move e* by about #deps / (h0(e+1) − h0(e) − s).

**Reading (heuristic).** Trivial dependencies appear only for n ≥ C+2, so their absence means n_L ≤ C+1; the cap
n_L ≤ C is strictly stronger. For an auxiliary polynomial (Stepanov existence step) the upper bound tends to make S
look *generic*, raising e*. This is not a theorem: nothing proves that cap sets are interpolation-generic, and the
orbit sets in Section 4.4 are cap sets with e* < e0. The data are consistent with the heuristic: random controls with
rich lines (max load 8–10) fall below e0, while capped non-orbit prime witnesses do not.

### 4.3 Bezout capacity

**Theorem 7 (solid).** Suppose V_{C,e}(S) ≠ 0 and S is cap-C. Then either s ≤ (C+e)² + C, or S ⊆ Γ ∪ E with Γ a
curve of degree 1 ≤ d ≤ C+e and |E| ≤ (C+e−d)² + C.

*Proof.* Take a, b with line ab ≠ any special line and parametrise ℓ_P by X = P×a + t·P×b (valid for P ∉ ab).
Then G(P, P×a + tP×b) = Σ_{j≤e} t^j c_j(P) with deg c_j = C+e. Not all c_j vanish identically, otherwise G would vanish
on the (irreducible) flag variety and lie in (P·X). Points of S ∖ ab lie in V(c_0..c_e). If gcd(c_j) = 1, that set is
finite with at most (C+e)² points: take a nonzero c_k and a generic F̄_p-linear combination Σλ_j c_j; for each
irreducible factor of c_k the bad λ form a proper subspace, so the pair is coprime, and Bezout applies. (gcd 1 of the
whole family alone does not give two coprime members, e.g. xy, xz, yz.) Otherwise it is Γ = V(gcd) plus at most
(C+e−d)² points. Finally |S ∩ ab| ≤ C. ∎

Line components of Γ contain ≤ C points of S each, so they can be moved into E (|E| grows by ≤ C(C+e)).

### 4.4 Data: e*(S) against e0 (verified; `run_estar*.py`, `flag_interp.py`, outputs `out/estar_*.jsonl`)

Ranks are exact over GF(q) (modular Gaussian elimination; table arithmetic for q = 9, 27). e* is found by testing
e0 − 1 and then binary search (justified by monotonicity). "rand" is a uniformly random set of the same size (its max
load is recorded in the jsonl files; values below e0 for rand are explained by Lemma 6′). cap = √(s−C) − C is the
Theorem 7 capacity: a curve conclusion needs e* < cap.

| set | q | C | s | e* | e0 | rand | cap | note |
|---|---|---|---|---|---|---|---|---|
| unital9 (Hermitian) | 9 | 4 | 28 | **0** | 6 | 5 | 0.9 | on the Hermitian quartic |
| baer9 | 9 | 4 | 13 | 0 | 0 | 0 | — | 13 < 15: trivial |
| W19 q9 (12 sets, s = 18) | 9 | 4 | 18 | 1 | 2 | 1–2 | — | special by 1 |
| W19 q9 (6 sets, s = 28) | 9 | 4 | 28 | 4 | 6 | 5 | 0.9 | special |
| W19 q9 (6 sets, s = 19–22) | 9 | 4 | 19–22 | 0–3 | 2–3 | 2–3 | — | s = 19 set on a quartic |
| W19_q27_0 | 27 | 4 | 54 | **10** | 16 | 16 | 3.1 | special by 6 |
| q7_cap4 | 7 | 4 | 16 | 1 | 1 | 1 | — | generic |
| q11_cap4 (Klein) | 11 | 4 | 21 | 2 | 3 | 3 | 0.1 | orbit set |
| q13_cap5 | 13 | 5 | 29 | 3 | 3 | 3 | — | generic |
| IP24 (E(F_13) ∪ 6) | 13 | 5 | 24 | 1 | 2 | 2 | — | algebraic |
| q17_cap5 | 17 | 5 | 44 | 8 | 8 | 8 | 1.2 | generic |
| p17_C5_s33 | 17 | 5 | 33 | 4 | 5 | 4 | 0.3 | tie case h0(5,4) = s·e0 = 165, dim V_4 = 4; source of σ = 4 not identified (stabiliser 4?) |
| p17_C5_s34, s35 | 17 | 5 | 34, 35 | 5 | 5 | 5 | ≤ 0.5 | generic |
| q19_cap5 | 19 | 5 | 50 | 10 | 10 | 10 | 1.7 | generic |
| p23_C6_s48 … s54 (7 sets) | 23 | 6 | 48–54 | 6–8 | = e* | = e* | ≤ 0.9 | all generic |
| p29_C6_s66 | 29 | 6 | 66 | 11 | 11 | 11 | 1.7 | generic |
| p31_C6_s84 | 31 | 6 | 84 | 17 | 17 | — | 2.8 | generic |
| p37_C6_s95 | 37 | 6 | 95 | 20 | 20 | — | 3.4 | generic |
| hesse (p = 7, 13; p19_C8; p31_C8) | 7–31 | 4–8 | 12–57 | 0 | 0–3 | 0–3 | <0 | on degree-C curve |
| icosa31 (p = 11, 19), p19_C6_s31 | 11, 19 | 6 | 31 | 0 | 1 | 1 | <0 | on the icosahedral sextic |
| hesse_p19_C7 | 19 | 7 | 84 | 4 | 13 | 12 | 1.8 | orbit set |
| hesse_p37_C5 | 37 | 5 | 93 | 20 | 25 | 24 | 4.4 | orbit set |
| hesse_sub (p = 19, 31) | 19, 31 | 5, 6 | 33, 63 | 4, 9 | 5, 11 | 5, 10 | ≤ 1.5 | orbit sets |
| A5_p19, icosa_p19_C5 | 19 | 5 | 45 | 5 | 9 | 8–9 | 1.3 | orbit sets |
| octa (p = 23, 29, 31) | 23–31 | 5–6 | 57–77 | 11, 8, 17 | 13, 9, 19 | 12, 9, 19 | ≤ 3.5 | orbit sets |
| klein_p29_C7, icosa_p29_C6 | 29 | 7, 6 | 87, 51 | 9, 6 | 13, 7 | 13, 7 | ≤ 1.9 | orbit sets |

Summary: 15 non-orbit prime witnesses (SAT / annealing / repo results) have e* = e0, the one exception being
p17_C5_s33 (e0 − 1; exact tie h0(5,4) = 165 = 33·5, so any dependency drops e*). Every set with e* < e0 − 1 is a finite-group orbit configuration (Hesse, Klein, icosahedral,
octahedral, A5) or an algebraic construction (IP24, q = 9, q = 27). Apart from e* = 0 (S on a degree-C curve, only
at fixed sporadic sizes, which block finitely many primes by W3-sporadic B), no set reaches the Theorem 7 capacity
except the unital at q = 9. The invariant does detect the subfield/char-3 structure at q = 9 and 27, which is what a
primality-sensitive invariant should do, but it is generic on prime-field witnesses.

### 4.5 What would be needed (conditional corollary and the barrier)

**Corollary 8 (conditional / heuristic).** Assume a monodromy lemma: for a reduced plane curve without line
components and of degree d < p, non-strange with separable Gauss map (d < p is the usual sufficient condition; kept
here as a hypothesis), the joint monodromy of the line sections is Π S_{d_i}, so a proportion ≥ 3^{−d} of rational
lines misses Γ(F_p), up to Lang–Weil errors d^{O(1)}p^{3/2} in the line count. Then a cap-C blocking set in PG(2,p)
with e*(S) ≤ c·log p is impossible for large p, for c < c₀ with c₀ explicit: about 3^{−d}p² lines must beat the
Lang–Weil error and the O(p log² p) lines through E, which with d = C + c·log p needs roughly c·ln 3 < 1/2.
*Sketch:* Theorem 7 gives S ⊆ Γ ∪ E with |E| = O(log² p). Lines through E number O(p log² p) = o(p²), but about
3^{−d}p² lines miss Γ. For bounded degree the conclusion is already in the repo via Asgarli–Ghioca–Yip
(arXiv:2510.15332, Thm 1.3 / Thm 3.1; BARRIERS_INDEX rows on the K_r family barrier and on symmetry exclusion, wave 25
/ wave 28). The new content here is only the reduction e* → curve (Theorem 7). The assumption fails at q = 9: the Hermitian
quartic has degree 4 > p = 3, is Frobenius non-classical, and every line section is rational or a point. That is how
the unital escapes.

**Barrier (solid + empirical; (c) heuristic).**
- (a) Unconditionally, e*(S) ≤ e0 ≈ Cp/(C+1) at the centre (Prop 6).
- (b) Theorem 7 needs e* < √(s−C) − C ≈ √(Cp/2), and Corollary 8 needs e* = O(log p).
- (c) Lemma 6′ suggests (heuristic) that the upper bound n_L ≤ C removes the trivial dependencies that could lower e*.
- (d) Data: e* = e0 on all non-orbit prime witnesses up to p = 37.

The gap is p against √p (Bezout) or p against log p (Chebotarev): the same degree barrier as W2-footprint, now located
on the upper side. A proof along this lens would need a *structural* reason for cap-C sets to be interpolation-special
(e* ≤ √p), and nothing supports one. Random-like constructions (W1-B05 nibble, O(log q) caps) are interpolation-generic
by Prop 6 and Lemma 6′. So even a proof of e* small "for every cap set" would have to fail for sets of cap Θ(log p),
which forces the statement to depend on C in a way no interpolation count does.

### 4.6 Stepanov proper (auxiliary polynomial with Frobenius on a curve)

Stepanov's method bounds rational points with high-order contact on a *curve*. The only curves in this setting are
the Rédei excess curves of degree ≈ p (W16/W17: resultant, Wronskian, Stöhr–Voloch, 2/3 and 1/2 barriers) and now the
complement curve A of degree ≈ C(p+1) − s + e0. In the dual plane the full grid ideal is known exactly
(I^{(1)} = (f)), so an auxiliary polynomial F = Σ A_j R^j is never non-trivially forced to vanish, and the Frobenius
term adds nothing. Taking R as one more variable is pointless because R ∈ F_p[X] (F = −R·A_1 + A_1·R). The incidence
form of Stepanov (expander mixing in the point–line graph, second eigenvalue √p) is field-agnostic. Applied to
S (s = 2p) and the 4-secants at C = 4 it gives t4 ≤ p²/2 against the required ≈ p²/3: no contradiction. This is the
spectral row of BARRIERS_INDEX (heuristic check, arithmetic only).

## 5. Files

- `scripts/gf.py`: copied verbatim from wave 19 (GF(q) tables, PG(2,q); same point order as W3-sporadic for primes).
- `scripts/ff.py`: field wrapper, exact rank over GF(q), set loaders. `scripts/sets.py`: witness loaders (re-verify
  loads), Hermitian unital and Baer subplane of PG(2,9).
- `scripts/flag_interp.py`: V_{C,e}(S), h0, e0, e*, binary search. `run_estar.py`, `run_estar2.py`, `run_estar3.py`:
  drivers.
- `scripts/identities.py`: Prop 1 (I1), Lemma 5 (I2), I^{(C)} against (f)^C (I3).
- `scripts/pthpower.py` (Lemma 4), `scripts/window.py` (Prop 2), `scripts/richline.py` (Lemma 6′).
- `out/`: estar_q9.jsonl, estar_q27.jsonl, estar_prime23.jsonl, estar_prime29_37.jsonl (aborted run, 1 line),
  estar_p29_37_a.jsonl, estar_p31_37_b.jsonl, identities.out, pthpower.out, window.out, richline.out.

Novelty: the Frobenius–Euler identity is elementary and probably folklore. The complement-curve ↔ flag-interpolation
correspondence (Theorem 5), the invariant e*(S), Theorem 7, Lemma 6′, and the e* data were not found in the repo;
the literature check is limited, and related classical objects (Segre's lemma of tangents for arcs, the C = 2
prototype; (k,n)-arc deficiency curves; Ball 1996; Blokhuis–Storme–Szőnyi; Kiss–Szőnyi's book) were not compared, so
Theorem 5 is not claimed as new. Prop 2 is elementary and its non-vacuous regime is that of Ball's (k,n)-arc bound.
Lemma 4 is elementary. The identification (f) = I(PG(2,p)) is standard (e.g. Mercier–Rolland); citation not checked.

## 6. Untried variants

- Replace (f)^C by the symbolic power I^{(C)} (strictly larger in degrees C(p+1)+e, e > 0; I3). This could lower
  e*, but it is still subject to Prop 6 and Lemma 6′.
- Flag interpolation with P-degree C′ > C (curves through S∩L of degree C′). The trivial-dependency threshold moves
  to C′+2, so it no longer uses the cap at all.
- Use e* as an **algebraicity detector in searches**: look for cap-C sets with e* < e0 at p ≥ 41 (sets on
  low-degree curves plus few points). These are exactly the sets AGY-type arguments kill. A large-p witness with
  small e* would contradict Corollary 8's hypothesis.
- Identify the source of the σ = 4 dependencies of p17_C5_s33 (tie case h0(5,4) = s·e0; stabiliser of order 4?).
- (Not untried: trimming window tops for p ≤ p_C with the upper-Rédei identities is essentially Ball's (k,n)-arc
  bound; see Prop 2.)
- Run every derivative-based lemma at q = 25 / 49 as well (Section 3): this is the honest test of "uses primality"
  against "uses char ≥ C".

## 7. TRIED_LOG entry draft

### W30-stepanov — Stepanov / auxiliary polynomials with the UPPER multiplicity bound: upper Rédei, Frobenius–Euler, complement curves and flag interpolation e*(S)
- **Wave / dir:** wave 30, 2026-12-12_wave30_stepanov
- **Direction:** NO (lower bound): method barrier + new invariant
- **Method & exact parameters:**
  - Three algebraic forms of n_L ≤ C:
    - fibre complement Q_m = (X^p−X)^C/H(X,m) (upper Rédei);
    - Frobenius–Euler identity Σ X_i^p ∂_iR = R·Σ_P ℓ_P^{p−1}, with g(L) ≡ s − n_L;
    - complement curve A with RA ∈ (f)^C, f = X × X^{(p)}.
  - Prop 2: the upper lacunary range h_n(c(Y)) ≡ 0 (Cp−s′ < n ≤ p−2) is empty on the whole counting window for
    p > p_C = largest prime ≤ C² − 4C + 5 (closed form, all C ≥ 4; 5, 7, 17, 23, 37, 47, 61, 79, 101 for C = 4..12,
    matching an exact scan of primes < 2000). The non-vacuous regime is that of Ball's (k,n)-arc bound.
  - Lemma 4: pencil excess ∈ F_q[X^p] ⇔ all n_L ≡ 1 (mod p), so in prime planes this never holds for s > p+C.
  - Theorem 5 (e < p): complement curves of degree C(p+1)−s+e ≅ bidegree-(C,e) forms mod (P·X) vanishing on the
    S-fibres of the flag variety. Proof via f|ℓ_P = M_P·P and linear type of (f). Define e*(S).
  - Prop 6: e* ≤ e0 = min{e : (C+1)(C+e+2) > 2s} ≈ Cp/(C+1) at the centre.
  - Lemma 6′: each line with n ≥ C+2 forces n−C−1 dependencies.
  - Theorem 7: V ≠ 0 ⇒ s ≤ (C+e)²+C or S ⊆ (curve of degree ≤ C+e) ∪ (≤ (C+e)²+C points).
  - Corollary 8 (conditional on a line-section monodromy lemma for non-strange curves with separable Gauss map):
    e* ≤ c·log p with c·ln 3 < 1/2 is impossible; bounded degree already via AGY Thm 1.3/3.1 (BARRIERS_INDEX).
  - Exact ranks over GF(q) on 73 sets: q = 9 (26 sets incl. Baer and Hermitian unital), q = 27 (54-set),
    p = 7..37 (repo results/, W3-sporadic sets); random controls; rich-line controls at p = 13, 17; I^{(C)} against
    (f)^C at p = 3, 5, 7.
- **Outcome:**
  - Solid: Prop 1, Prop 2 (closed form), Lemmas 3–5, Theorem 5 (the linear-type step is a citation, checked
    numerically on 12 cases; novelty not claimed until compared with Segre/Ball-type deficiency curves), Prop 6,
    Lemma 6′ (one line only; its "cap pushes e* up" reading is heuristic), Theorem 7 (coprime pair via a generic
    combination).
  - Verified: e* = e0 for all 15 non-orbit prime witnesses except p17_C5_s33 (e0−1; exact tie h0(5,4) = s·e0, dim V_4 = 4). Orbit/algebraic
    sets are special (hesse_p19_C7: 4 vs 13; hesse_p37_C5: 20 vs 25; klein_p29: 9 vs 13; e* = 0 for Hesse/icosa31
    configurations on degree-C invariant curves). q = 9 unital 0 vs 6; q = 27 54-set 10 vs 16.
  - Heuristic: derivative uses of the upper bound detect char ≥ C, not primality, so the q = 9 / 27 test cannot
    certify "uses primality".
  - Weight-linear blindness of rational-point evaluations of R, g, Frobenius twists, Hasse derivatives of order
    < n_L and the fibre power-sum form restates W13-galois / W18-pseudoG B1. REFUTED for order-n_L Hasse derivatives
    (their tangent cone recovers S ∩ L).
  - ROUTE TO PROOF: no.
- **Why it stopped:** Barrier. The upper bound is either weight-linear (rational evaluations), vacuous (complement
  degree ≥ p−2 throughout the window), or, in the curve-level form, it removes exactly the interpolation dependencies
  (Lemma 6′, heuristic). That pushes e* to the generic e0 ≈ Cp/(C+1), while Bezout needs e* ≲ √(Cp/2) and Chebotarev needs
  O(log p). This is the p vs √p degree barrier, now on the upper side.
- **Untried variants:**
  - I^{(C)} instead of (f)^C (strictly larger for e > 0).
  - e* as a search filter for algebraic cap sets at p ≥ 41.
  - Identify the dependencies of p17_C5_s33.
  - Run derivative lemmas at q = 25/49 to separate "char ≥ C" from primality.
