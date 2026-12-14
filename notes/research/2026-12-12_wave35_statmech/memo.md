# W35-statmech — Erdős #1159 as a lattice gas on the point–line incidence

Status: research memo, reviewed (review.md); dead end, no route to proof: the YES side repeats the Erdős–Silverman–Stein union bound (lopsided graph K_{N,N}), and every Bethe-type upper bound is beaten by verified prime witnesses.

Lens: statistical mechanics. The partition function is
Z_Π(C, λ) = Σ_S λ^{|S|} Π_L w(|S∩L|), with w = 1[1 ≤ m ≤ C] (hard) or a soft version.
Tools tried: Shearer / Kotecký–Preiss / lopsided LLL (YES side); uniform Bethe (belief-propagation)
fixed point, a moment-augmented Bethe, the loop series and its subgraph counts (NO side, and the
search for a primality-visible term); exact Z for q = 2, 3, 4, 5; Lee–Yang zeros.

Labels: **solid** (proved here, or exact computation), **heuristic**, **refuted**.
Compute: under 2 CPU-minutes in total at nice 19, one core. Scripts are in `scripts/` and outputs in `scripts/out/`.

## 0. Summary

1. **YES side (solid, a repeat).** Any two lines meet, so under any product measure the dependency graph of the line
   events is the complete graph K_N. On K_N, Shearer's region is exactly the union bound Σ_L p_L < 1, and the
   Kotecký–Preiss condition for line-defect polymers collapses to the same thing. With a uniform density this needs
   C ≥ C_UB(q) = 9, 10, 14, 22, 32, 37, 49 at q = 11, 13, 27, 101, 461, 1229, 10007, and C_UB/ln q rises from 3.6
   to 5.3 (→ 2e, the Erdős–Silverman–Stein constant; AGY arXiv:2510.15332 has the better constant 2/ln 2 in Galois
   planes). The lopsided LLL does slightly better: same-type events are lopsided-independent, the lopsidependency
   graph is K_{N,N} (empty vs overfull lines), and the condition is (1−p_e)^N + (1−p_o)^N > 1, one below C_UB at
   q = 13, 211, 461, 1229, 4099, 10007 (review R1). Both are the known Θ(log q); the parameter-blindness of LLL,
   lopsided LLL included, is W32 Prop 5 / BARRIERS row 29. §2 says where it breaks.
2. **Exact partition functions (solid data)** for q = 2, 3, 4, 5 and every C (§3). Sanity checks: n_7(4,C=3) = 360
   Baer subplanes and n_9(4,C=3) = 280 Hermitian unitals; n_s(q,C=q) is symmetric under s ↔ N−s. Lee–Yang zeros:
   all cases except q = 5, C = 6 are zero-free in Re λ > 0 (the uncapped q = 2, C = 3; q = 3, C = 4; q = 4, C = 5
   included, so "capped vs uncapped" is not the dividing line). q = 5, C = 6 has zeros with Re λ > 0, the nearest
   at 0.037 + 0.087i.
3. **The Bethe free energy is not a bound in either direction (refuted as a NO tool, solid).** The uniform BP fixed
   point exists for every plane of order q, so its Bethe entropy S_B depends on q alone.
   - Not a lower bound: at p = 13, C = 4 it gives e^{54.6} sets, but c(13) = 5, so Z = 0.
   - Not an upper bound at q = 3^r: at q = 81 and 243, C = 4 it gives e^{−457} and e^{−8771}, but c(3^r) = 4, so Z ≥ 1.
   - Not an upper bound at primes either: at p = 1229, C = 9 it gives e^{−5055}, but a cap-9 set exists.

   Moment-augmented Bethe (line beliefs forced to satisfy both incidence identities) behaves the same way.
   - It reproduces c ≥ 4 for q ≥ 5 (exactly −∞ at C = 3).
   - It predicts the C = 4 threshold between 11 and 13, matching c(11) = 4 and c(13) = 5.
   - It is violated at q = 16, 27, 81 (C = 4) and at the primes 41, 43 (C = 5), 191, 197 (C = 7), 461 (C = 8)
     and 797, 1229 (C = 9). (There is no cap-5 witness at p = 47: c(47) ≤ 6, and at C = 6 the value is +217.6.)
   - This is a reformulation of W15-growth-firstmoment (same C = 4 threshold) and of the wave-24 moment row.
4. **Loop series (solid identity, plus computed weights).** Z_Π = Z_B(q,C,λ)·[1 + Σ_Γ r_{q,C,λ}(Γ)·sub_Π(Γ)].
   Every dependence on the plane (and on primality) sits in the subgraph counts sub_Π(Γ) of the incidence graph.
   - One family of characteristic-visible terms is the subplane loops Γ = Inc(PG(2,ℓ)). They occur in PG(2,q) iff q
     is a proper power of ℓ, so never for q = p prime (solid, classical).
   - Their total weight at the uniform fixed point is only e^{−38}, e^{−43}, e^{−48}, e^{−54} at q = 9, 27, 81, 243.
     The gap they would have to explain at q = 81 is ≥ e^{+457}. They are not the only such terms: the Hesse loop
     Inc(AG(2,3)) occurs in PG(2,3^r), is absent from PG(2,p) for p ≡ 2 mod 3, and weighs ≈ e^{−22.5} at q = 81
     (review, claim 5d).
   - The first loop layer (the 6-cycles) has size (#triangles)·ρ³ ≈ −(0.5q)³·q³/6, which is super-extensive
     (≫ N), so the series is far from dilute.
   - Interpretation (**heuristic**): whatever separates p from 3^r looks non-perturbative (condensation onto
     structured orbits). Since the series is not absolutely convergent, comparing one family of terms with the gap
     proves nothing about what the sum sees.
5. **ROUTE TO PROOF: no.** On the YES side every expansion in this family reduces to the union bound (K_N), or for
   the lopsided LLL to the Harris bound on K_{N,N}; that gives Θ(log q) (≈ 2e ln q) and no better. On the NO side, Bethe and moment-Bethe are
   violated by verified witnesses at primes as well as at 3^r, so no Bethe-type upper bound can hold. The loop series
   sees characteristic through subgraph counts, but it is not absolutely convergent, so its characteristic-visible
   terms give no inequality.

## 1. Set-up

Π is a projective plane of order q with N = q²+q+1 points and N lines. The factor graph is the incidence graph:
variables σ_P ∈ {0,1}, and each line L is a factor f_L(σ_L) = 1[1 ≤ Σ_{P∈L} σ_P ≤ C].
n_s(q,C) = #{S : |S| = s, all loads in [1,C]}, and Z = Σ_s n_s λ^s.

## 2. YES: cluster expansions and local lemmas reduce to the union bound

**Prop 1 (solid).** Let μ be any product measure on 2^{points} and A_L = {|S∩L| ∉ [1,C]}.
(a) Every pair A_L, A_M is dependent: L∩M ≠ ∅ and both events depend on the shared point. Unless μ is degenerate on
that point, the dependency graph is K_N.
(b) Shearer: the admissible vectors p for K_N are those with Z_{K_N}(−p) = 1 − Σ_{L∈A} p_L > 0 for all A ⊆ lines,
i.e. Σ_L p_L < 1. That is the union bound.
(c) Kotecký–Preiss with polymers = connected sets of defective lines: every set of lines is connected and every two
polymers are incompatible. The KP condition Σ_{γ≁γ0} |w(γ)| e^{a(γ)} ≤ a(γ0) therefore implies Σ_L |w(L)| < 1 up
to the factor e^a; again the union bound.
(d) (Corrected in review, R1.) Lopsided LLL removes the same-type edges. The "empty" events are decreasing and the
"overfull" events increasing in S. For an empty event A_L, the complements of the other empty events are increasing,
so by Harris A_L is negatively correlated with them and P(A_L | ∩ Ā_M) ≤ P(A_L); the same holds among overfull
events. Only cross-type edges are forced, so the lopsidependency graph is K_{N,N} (empty vs overfull). Shearer on
K_{N,N} gives the elementary Harris bound P(no bad line) ≥ (1−p_e)^N + (1−p_o)^N − 1, strictly better than the union
bound but still Θ(log q).

*Proof.* (a) is immediate. (b): Shearer's theorem with the independence polynomial of K_N, whose independent sets are ∅
and singletons. (c) as stated. (d): review R1. ∎

**Consequence (solid).** With x_P ≡ x, a Shearer/KP proof exists iff min_x N[(1−x)^{q+1} + P(Bin(q+1,x) > C)] < 1;
the lopsided LLL needs instead (1−p_e)^N + (1−p_o)^N > 1 for some x, with p_e = (1−x)^{q+1}, p_o = P(Bin(q+1,x) > C).
For fixed C the bracket is ≥ c(C) > 0 uniformly in q: it is a continuous positive function of t = qx on [0,∞] with
positive limits at both ends. So the expected number of bad lines grows like c(C)·N and the method needs
C = C_UB(q) (`misc.py ub`):

| q | 7 | 11 | 13 | 27 | 61 | 101 | 211 | 461 | 1229 | 4099 | 10007 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C_UB | 7 | 9 | 10 | 14 | 19 | 22 | 27 | 32 | 37 | 44 | 49 |
| C_UB/ln q | 3.60 | 3.75 | 3.90 | 4.25 | 4.62 | 4.77 | 5.04 | 5.22 | 5.20 | 5.29 | 5.32 |
| lopsided LLL threshold (review R1) | 7 | 9 | 9 | 14 | 19 | 22 | 26 | 31 | 36 | 43 | 48 |

C_UB/ln q → 2e ≈ 5.44, the Erdős–Silverman–Stein constant (PRIOR_ART.md); this table is that constant at finite q,
not a new barrier figure for YES constructions in general (AGY arXiv:2510.15332 gives 2/ln 2 in Galois planes).

**Where it breaks, exactly.** Convergence needs per-line defect weight ≤ 1/N for every line. For a bounded window
the defect weight of a spread measure is Θ(1). Replacing μ by a non-product or "planted" measure (e.g. uniform on a
PGL-orbit of a seed S0) makes the union-bound condition equivalent to S0 already being a solution. So the reference
measure must already contain the answer; this is the stat-mech form of the parameter-blindness row (BARRIERS row 29).
Using a non-uniform x_P is the same issue: it pays only if x_P concentrates on a near-solution.

## 3. Exact partition functions for tiny planes (solid)

Exact DFS counts, `count.c` (build: `cc -O2 -o scripts/count scripts/count.c`; the binary is not kept in the repo). Totals Z(1):

| q | C=2 | C=3 | C=4 | C=5 | C=q+1 (all blocking sets) |
|---|---|---|---|---|---|
| 2 | 0 | 64 (C = q+1) | – | – | 64 |
| 3 | 0 | 468 | 4330 (C = q+1) | – | 4330 |
| 4 | 0 | 640 = 360 (s=7) + 280 (s=9) | 370880 | 1234016 (C = q+1) | 1234016 |
| 5 | 0 | 0 | 14 611 075 | 708 297 300 | 1 427 890 474 |

Full size profiles are in `scripts/out/n_q*_C*.txt`.
- q = 4, C = 3: the 360 sets of size 7 are the Baer subplanes (|PGL(3,4)|/|PGL(3,2)| = 360) and the 280 sets of size
  9 are the Hermitian unitals.
- q = 5, C = 4: sizes 9..16, with n_9 = 15500 and n_16 = 3100.
- n_s(C=q) = n_{N−s}(C=q), since complementation maps [1,q] to [1,q].

**Lee–Yang zeros** (`misc.py zeros`; zeros of Z/λ^{s_min}):
- q ≤ 5, every case except q = 5, C = 6: no zero has Re λ > 0. The smallest |arg| is 1.57 (q = 4, C = 3, a pair
  ±1.134i) and 1.58 (q = 4, C = 5, which is uncapped, C = q+1).
- q = 5, C = 6 (no cap): 4 zeros with Re λ > 0, the nearest at 0.037+0.087i.

So all cases except q = 5, C = 6 are zero-free in the right half-plane at these sizes. The uncapped cases q = 2, C = 3;
q = 3, C = 4; q = 4, C = 5 are zero-free too, so "capped vs uncapped" is not the dividing line. *Heuristic:*
Barvinok interpolation would need a zero-free neighbourhood of [0, λ*]. Even then, the Taylor coefficients of log Z
at 0 are combinations of counts of bounded configurations (polynomial in q up to about 6 points), and deciding
Z > 0 to relative accuracy 1 needs order log N of them. That is the same "O(log q)-point configurations" wall as
AGY, and there is nothing to test beyond q = 5 here.

## 4. Bethe: computed, then refuted as a bound

**Prop 2 (solid).** For any projective plane of order q, uniform messages form a BP fixed point: the factor graph is
(q+1,q+1)-biregular with identical factors. Its canonical (fixed-size) Bethe entropy is
S_B(q,C,s) = N[H_C(x) − q·h(x)], with x = s/N and h the binary entropy. Here H_C(x) is the largest entropy of a law
on subsets T of a (q+1)-set with |T| ∈ [1,C] and E|T| = (q+1)x. It is attained by the exchangeable tilt
p_j ∝ binom(q+1,j)e^{θj}. S_B depends on (q, C, s) only. Code: `bethe.py`.

**Small q** (`out/small_bethe.txt`, log n_s against S_B). Bethe overestimates in the bulk by 1–3 nats, e.g.
q = 5, C = 4, s = 13: log n = 15.47 against S_B = 18.17. It underestimates on structured ground states:
- lines: q = 5, C = 6, s = 6: log 31 = 3.43 against −1.89;
- q = 3, C = 4, s = 4: 2.57 against 2.52;
- Baer subplanes in PG(2,9): n_13(C=4) = 7560 (Bruen: the minimal blocking sets of size 13 are Baer, and any
  non-minimal 13-set contains a line, load 10). log 7560 = 8.93 against S_B = 5.5.

**Thresholds.** q_B(C) is the first q with max_s S_B < 0 (`large.py first_neg`): grid output q_B = 22, 48, 97, 185, 340, 606
for C = 3, …, 8. Correction (review): an exact scan gives q_B = 22, 48, 97, 185, **339, 603**. Above q = 200,
`large.py first_neg` steps q by 7, so its 340, 606 (and 1054 for C = 9 in `out/large_thr.txt`) are only grid upper
bounds.

**Prop 3 (solid; uses the verified witnesses listed in the repo).** Neither Z ≤ e^{Φ_B + o(N)} nor
Z ≥ e^{Φ_B − o(N)} holds for the planes PG(2,q). Here Φ_B = max_s S_B + O(log N) is the λ = 1 Bethe free energy.
- Lower bound fails at p = 13, C = 4: max S_B = +54.6 (at s = 33), but no cap-4 blocking set exists (repo paper).
  It also fails at every 5 ≤ q ≤ 21 for C = 3 (S_B > 0, but c ≥ 4).
- Upper bound fails at q = 81, C = 4: max S_B = −457.5, and at q = 243: −8771, at q = 729: −96308, while c(3^r) = 4.
  So Bethe predicts extinction at rate ≈ −0.18 q² and the truth is Z ≥ 1.
- Upper bound fails at the prime 1229, C = 9: max S_B = −5054.8, but the μ4-recipe set (4915 points, W25) exists.

**Moment-augmented Bethe** (`bethe2.py`). The line belief is required to reproduce Σ_L|S∩L| = s(q+1) and
Σ_L binom(|S∩L|,2) = binom(s,2); it is −∞ if these are infeasible on {1..C}. This is the Bethe version of the W15
moment-conditioned first moment.
- C = 3: −∞ for every q ≥ 5. This is exactly the classical moment proof of c ≥ 4.
- C = 4: positive through q = 11 (+11.3) and negative from q = 13 (−3.4), matching c(11) = 4, c(13) = 5.
- Yet at C = 4 the values are −38 at q = 16, −305 at q = 27 and −5014 at q = 81, while c = 4 for all three.
- Violations at primes (all with witnesses in the repo):

| p, C | 41, 5 | 43, 5 | 191, 7 | 197, 7 | 461, 8 | 797, 9 | 1229, 9 |
|---|---|---|---|---|---|---|---|
| max S_B2 | −79 | −107 | −117 | −216 | −1903 | −1566 | −19165 |

  (163, 7 is +261, consistent.) Correction (review): p = 47 is removed. The value at C = 5 is −171, but there is no
  cap-5 witness at p = 47 (c(47) ≤ 6 is the best bound, W4; cap-5 searches failed in W15-growth-search and W22B), and
  at C = 6 max S_B2(47) = +217.6, so there is no violation. **Refuted** as an upper bound at primes. This confirms
  W15's "beats the model by e^{33}..e^{220}" in Bethe form, with a different normalisation; moment-Bethe is a
  reformulation of W15-growth-firstmoment and of the wave-24 moment row, not a new tool.

Small-q anomaly: q = 4, C = 3 gives S_B2 = −1.5 and −0.9, but 360 Baer subplanes and 280 unitals exist
(characteristic 2, square order).

**Reading.** Bethe and moment-Bethe track the bulk at q ≤ 5 to within a few nats. Every known witness at the window
centre, prime or not, eventually lives where these functionals are negative. The witnesses are "condensed" states
(orbits of a group), not typical ones. A NO proof through any Bethe-type inequality (Csikvári / Ruozzi type
bounds hold only for attractive or log-supermodular factors; 1[1 ≤ m ≤ C] is neither, because x∨y can overflow
the cap) is ruled out by the data at primes, not only at 3^r.

## 5. Loop series: where primality could enter, and why it does not help

**Prop 4 (solid; Chertkov–Chernyak loop calculus at the uniform fixed point).**
Z_Π(C,λ) = Z_B(q,C,λ)·[1 + Σ_Γ r_{q,C,λ}(Γ) · sub_Π(Γ)]. Γ runs over isomorphism classes of generalised loops
(bipartite graphs with minimum degree ≥ 2) and sub_Π(Γ) is the number of copies of Γ as a subgraph of Inc(Π).
r(Γ) = Π_{L∈Γ} μ_{deg_Γ L} · Π_{P∈Γ} ν_{deg_Γ P}, where μ_d is the normalised d-point central correlation of the line
belief and ν_d = E(σ−x)^d / (x(1−x))^{d/2}. So all dependence on the plane, and on primality, is in the subgraph
counts.

**Prop 5 (solid, classical).** Let ℓ be a prime power. sub_{PG(2,q)}(Inc PG(2,ℓ)) > 0 iff F_ℓ is a proper subfield of F_q,
or ℓ = q. In particular PG(2,p), p prime, contains no copy of Inc(PG(2,ℓ)) for any ℓ < p.

*Proof.*
1. A subgraph copy is an induced closed subplane. Two copy lines meet in a copy point (abstract structure) and
   meet in exactly one point of Π, so they meet in that copy point.
2. Suppose a copy point Q lay on a copy line M not containing it abstractly. Take R ∈ M a copy point. Then the
   copy line QR and M both contain Q and R, so they are equal as lines of Π. That contradicts injectivity on lines.
3. Subplanes of PG(2,F) are PG(2,F′) for subfields F′: coordinatise by a frame inside the subplane; closure under
   joins and meets is closure under + and ×. ∎

**Weights computed** (`loops.py`, `subplane_loop.py`):
- Pair correlation in the window: ρ = −0.044 (q = 11, C = 4, s = 21), −0.019 (27, 4, 54), −0.0065 (81, 4, 162),
  −0.00011 (1229, 9, 4915). Throughout, q|ρ| ≈ 0.14–0.53.
- The 6-cycle layer (one 6-cycle per triangle, degree-2 point factors = 1): Σ_6 = #triangles·ρ³ = −30 (q = 11),
  −462 (27), −1.3·10⁴ (81), −8.7·10⁵ (1229). It grows like q³ ≫ N. As a dilute loop gas,
  log Z ≈ log Z_B + Σ_6 + … would be super-extensive; that is impossible, so there are massive cancellations
  between loop layers.
- *Heuristic NO from truncation*: log Z ≈ log Z_B + Σ_6 < 0 for every bounded C and large q. **Refuted** by
  q = 3^r (it predicts no cap-4 sets at q = 27) and by the prime witnesses.
- Subplane loops Γ = Inc(PG(2,3)) (13+13 vertices, 4-regular), present only for q = 3^r. With μ_4 ≈ −8·10⁻⁵ and
  ν_4 ≈ 39 at q = 81, the term #subplanes·r(Γ) has size e^{−37.8}, e^{−43.5}, e^{−48.3}, e^{−53.5} at q = 9, 27,
  81, 243. The excess they would have to produce at q = 81 is ≥ e^{457.5}.
- Hesse loop Inc(AG(2,3)) (review counterexample): 9 points of degree 4, 12 lines of degree 3. It occurs in PG(2,3^r)
  (inside every PG(2,3) subplane) and is absent from PG(2,p) for every p ≡ 2 mod 3. Its total weight at the uniform
  fixed point is ≈ e^{−22.8}, e^{−22.5}, e^{−23.2} at q = 27, 81, 243 (order of magnitude), much larger than the
  subplane loops. So the subplane loops are only one family of characteristic-visible terms.
- Reading (**heuristic**): the p versus 3^r separation in the data looks non-perturbative (condensation onto orbits).
  The series is not absolutely convergent (the 6-cycle layer is super-extensive), so comparing one family of terms
  with the gap e^{457} proves nothing about what the sum sees.

**Mobius/configuration form (solid, checked).** Write w(m) = Σ_j a_j binom(m,j), with a_0 = 0, a_j = (−1)^{j+1} for
1 ≤ j ≤ C, and a_j = (−1)^j[(−1)^C binom(j−1,C) − 1] for j > C. Then
Z = Σ_{(T_L), T_L ⊆ L} Π_L a_{|T_L|} λ^{|∪T|}(1+λ)^{N−|∪T|}. This is checked against brute force at q = 2
(`misc.py mob:2:C`: Z(0.7) = 13.5591673 both ways for C = 3, and 0 for C = 2). Here the plane enters only through
|∪T| over families with T_L ∩ T_M ⊆ L∩M. The coefficients |a_j| ≈ binom(j−1,C) grow, so the expansion is not
absolutely convergent. This is a second exact representation with the same verdict.

## 6. Answer to the lens's two questions

- *Where does a convergent expansion break (YES)?* At the first step. Every two lines meet, so every polymer is
  incompatible with every other. Shearer/KP convergence ⇔ union bound ⇔ per-line defect ≤ 1/N, which for spread
  reference measures forces C ≥ C_UB(q) → 2e ln q (Erdős–Silverman–Stein). The lopsided LLL works on K_{N,N} and
  gains at most 1 in C at the tabulated q. This side is a repeat (W32 Prop 5 / BARRIERS row 29).
- *What term could see primality (NO)?* In the exact loop series it is the subgraph counts of
  characteristic-restricted loops: Fano/Heawood in characteristic 2 (classical), Inc(PG(2,ℓ)) for subfields, the
  Hesse configuration AG(2,3), and more generally rank-3 matroids with characteristic-restricted realisation spaces.
  Inc(PG(2,ℓ)) vanishes identically for PG(2,p), with weights e^{−38} to e^{−54} at the uniform fixed point;
  configurations realisable in char 0 (AG(2,3), non-Fano, …) do not vanish for all p (Hesse ≈ e^{−22.5} at q = 81).
  Both Bethe functionals are already beaten at primes, and the series is not absolutely convergent, so these terms
  give no inequality. That the separation is non-perturbative is a heuristic reading.

ROUTE TO PROOF: **no**. YES: the dependency graph is complete, so expansions give only the union bound and
Θ(log q). NO: Bethe-type upper bounds are refuted by prime witnesses (1229 for plain Bethe;
moment-Bethe: 41, 43, 191, 197, 461, 797, 1229), and the loop series is not absolutely convergent, so its
characteristic-visible terms (subplane e^{−38..−54}, Hesse ≈ e^{−22.5}) give no inequality.

## 7. Novelty

Not found in the repo or in the literature read (corrected in review):
- the two-sided refutation of plain uniform Bethe, with exact thresholds q_B(C) = 22, 48, 97, 185, 339, 603;
- the Lee–Yang data for q ≤ 5;
- the loop-series identity specialised to planes, with the computed subplane- and Hesse-loop weights and the
  super-extensive 6-cycle layer.

Already known or in the repo:
- the C_UB table is the Erdős–Silverman–Stein constant 2e at finite q; LLL parameter-blindness (lopsided included)
  is W32 Prop 5 / BARRIERS row 29;
- exact Z for q ≤ 5, including 640 = 360 Baer + 280 unitals: W31-modcount;
- moment-Bethe: a reformulation of W15-growth-firstmoment and the wave-24 moment row;
- Prop 5 (subplanes of PG(2,q) are PG(2,q0), F_{q0} a subfield): classical;
- "Bethe = annealed (blind)" (W24 lock screen); line-cover Shearer entropy (W31 E2).

## 8. TRIED_LOG entry draft

### W35-statmech — Lattice-gas / cluster-expansion / Bethe / loop-series lens
- **Wave / dir:** wave 35, 2026-12-12_wave35_statmech (count.c, plane.py, bethe.py, bethe2.py, large.py, misc.py, loops.py, subplane_loop.py)
- **Direction:** YES (expansions) and NO (Bethe-type upper bounds, loop terms that see primality)
- **Method & exact parameters:**
  - Z = Σ_S λ^{|S|} Π_L 1[1 ≤ |S∩L| ≤ C].
  - Shearer / Kotecký–Preiss (K_N) and lopsided LLL (K_{N,N}) on the line events.
  - Exact DFS counts n_s(q,C) for q = 2..5, all C, and Lee–Yang zeros.
  - Uniform BP fixed point: canonical Bethe entropy S_B = N[H_C(x) − q h(x)], and a moment-augmented S_B2 with both
    incidence identities. Thresholds scanned to q ≈ 1000; values at witness sizes for q = 9, 11, 13, 27, 81, 243,
    729 and the primes 41..1229.
  - Chertkov–Chernyak loop series at the uniform fixed point: pair correlation ρ, 6-cycle layer, weight of the
    Inc(PG(2,3)) subplane loop.
  - Mobius line expansion checked at q = 2.
  - Under 2 CPU-minutes.
- **Outcome:**
  - SOLID, REPEAT: (P1) the line-dependency graph is K_N, so Shearer = KP = union bound: C ≥ C_UB(q) = 9, 10, 14,
    22, 32, 37, 49 at q = 11, 13, 27, 101, 461, 1229, 10007 (C_UB/ln q from 3.6 to 5.3, → 2e: Erdős–Silverman–Stein;
    W32 Prop 5 / BARRIERS row 29). Lopsided LLL (corrected): the lopsidependency graph is K_{N,N}, condition
    (1−p_e)^N + (1−p_o)^N > 1, one below C_UB at q = 13, 211, 461, 1229, 4099, 10007; still Θ(log q).
  - SOLID (repeat of W31-modcount for the totals): exact Z at q ≤ 5. Totals 64; 468/4330; 640/370880/1234016; 14 611 075 (C = 4), 708 297 300 (C = 5),
    1 427 890 474 (blocking) at q = 5. q = 4, C = 3 = 360 Baer + 280 unitals. No Lee–Yang zeros with Re λ > 0
    except q = 5, C = 6 (4 zeros); the other uncapped cases are zero-free.
  - SOLID: the uniform Bethe fixed point is plane-independent. Thresholds q_B(C) = 22, 48, 97, 185, 339, 603 for
    C = 3..8. It is neither a lower bound (p = 13, C = 4: e^{54.6}, Z = 0) nor an upper bound (q = 81, C = 4: e^{−457};
    q = 243: e^{−8771}; p = 1229, C = 9: e^{−5055}; witnesses exist).
  - SOLID, REFORMULATION (W15-growth-firstmoment, wave-24 moment row): moment-Bethe gives −∞ at C = 3 (= the moment
    proof of c ≥ 4) and its C = 4 threshold lies between 11 and 13 (matches c(13) = 5). It is violated at q = 16, 27,
    81 (C = 4) and at the primes 41, 43 (C = 5), 191, 197 (7), 461 (8), 797, 1229 (9). No p = 47 witness (c(47) ≤ 6;
    +217.6 at C = 6).
  - SOLID: the loop identity puts all plane dependence in subgraph counts. Subplane loops are absent in PG(2,p)
    (classical). Their weight is e^{−38..−54} at q = 9..243, against a needed excess ≥ e^{457} at q = 81. The Hesse
    loop Inc(AG(2,3)) (absent for p ≡ 2 mod 3) weighs ≈ e^{−22.5} at q = 81. The 6-cycle layer is
    ≈ −(q|ρ|)³q³/6 with q|ρ| ≈ 0.5, super-extensive, so the series is not absolutely convergent.
  - REFUTED: "Z ≤ Bethe(+moments)" as a NO tool (prime witnesses), and the dilute-loop truncation NO heuristic.
  - HEURISTIC: "the p versus 3^r separation is non-perturbative".
- **Why it stopped:** YES reduces to the union bound (Θ(log q)), because any two lines meet. NO: every Bethe-type
  functional is beaten by condensed (orbit) witnesses at primes as well as at 3^r. The loop series is not absolutely
  convergent, so its characteristic-visible terms give no inequality.
- **Untried variants:**
  - Pirogov–Sinai around structured ground states: classify the "ground states" (orbit witnesses) and their excitation
    costs; it needs the classification itself.
  - A 1RSB / cavity computation with frozen variables, to test whether the cap-C satisfiability threshold lies below
    the Bethe threshold at primes (p = 13, C = 4 says it can).
  - Exact Z at q = 7, 8, 9 for C = 4 (the DFS is too slow; it needs orbit/transfer counting) to see whether the Bethe
    error separates q = 8, 9 from q = 7.
  - Barvinok interpolation of a soft model with w(0) = ε.
