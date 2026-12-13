# W44-wigner-mub-tensor-magic: discrete phase space, Wigner-positive operators with flat MUB marginals, and "magic" of (1..C)-sets

Status: research memo, reviewed (review.md); NO-GO as a route: the field-agnostic half (A) is false by proof (Theorem T: magic ‖ρ‖₁ ≈ 0.53√q on the char-3 cap-4 family), the prime-only bounded-trace-norm statement (A_p) is equivalent to NO_C given Corollary W (a restatement, not a target), Corollary W gives only √κ_C(p) (polylogarithmic) growth via Barrier F-energy, and the 13 prime witnesses sit at the random semicircle level.

Review corrections applied (review.md R1–R6): "(A) at primes refuted by the data" relabelled: (A_p) is equivalent to NO_C given Corollary W (R1); an elementary proof that the two-graph sets are (1..4)-sets for every odd r added to Theorem T (R2); 16 → 13 prime witnesses (16 sets including the three char-3 sets) (R3); Theorem S relabelled folklore in substance, Cor S_p cross-referenced to W30 Thm F(i) / W35-pfr-km, I5 to W38-joint-uncertainty / W12-radon (R4); the proved rate under Corollary W stated as √κ_C(p) (R5); the "BARRIERS row 107" file-line reference replaced by the row name, plus the optional nits (Hölder ratio 0.74–0.84, s ≥ q − O(1), p = 19 is 3.1% off RMT, constant 2 in I6 derivable) (R6).

Original status (superseded where it conflicts with the above): **No route to proof.** The field-agnostic half (A) is refuted by proof (Theorem T: an
explicit cap-4 family at q = 3^r has trace norm → ∞). The prime half (B), restricted to (1..C)-sets, is true:
Corollary W derives it from Theorem F′ of W30-sumproduct. But it sits on the satisfied side of Barrier F-energy,
it gives no contradiction, and its conclusion also holds at q = 3^r. The prime witnesses are at the random-matrix
(semicircle) level.

Labels: **solid** = proved here (or proved modulo the cited theorems); **heuristic** = argued, not proved;
**refuted** = disproved by proof or by the data stated. Every number below was produced by the scripts in
`scripts/`; outputs are in `data/`.

---

## 0. Set-up

q is odd, ψ(t) = exp(2πi Tr(t)/p) on F_q, and [u,v] = Tr(a b′ − a′ b) for u = (a,b), v = (a′,b′) in F_q². This is the
symplectic form of the F_p-space F_q² ≅ F_p^{2r}. The phase-point operators on C^q are

  ⟨x|A_u|y⟩ = [x + y = 2a] · ψ(b(x − y)),  u = (a,b)  (Wootters; Gibbons–Hoffman–Wootters).

For a point set S ⊂ PG(2,q), fix a line ℓ_∞ and let S_aff = S \ ℓ_∞ (as a set of q × q affine points), s = |S_aff|,
and k = s/q. Define

  ρ_S = (1/s) Σ_{u ∈ S_aff} A_u.

"Magic" here means the trace norm ‖ρ_S‖₁ = Σ|λ_i|. It equals 1 iff ρ_S ⪰ 0. The Wigner function is
non-negative by construction (I2), so the sum-negativity is 0 and the trace norm is the natural measure. The
two targets of the task were:

* (A, field-agnostic) bounded loads ⇒ ‖ρ_S‖₁ ≤ T(C);
* (B, prime-only) in prime dimension p, (1..C)-sets have ‖ρ_S‖₁ ≥ g(p) → ∞.

A NO proof would need both: (A) and (B) together contradict the existence of (1..C)-sets at large primes.

## 1. Exact dictionary (solid; `scripts/t1_identities.py`, `data/t1_identities_out.txt`)

**(I1)** Each A_u is Hermitian and unitary (a parity operator), Tr A_u = 1 and Tr(A_u A_v) = q[u = v].
*Proof:* the standard Weyl-operator computation for odd q. Checked numerically at q = 9, 11, 13, 27 (error ≤ 1e−14).

**(I2)** The Wigner function W(u) = (1/q) Tr(ρ_S A_u) equals 1_S(u)/s. *Proof:* (I1).

**(I3)** For every affine line L, P_L = (1/q) Σ_{u∈L} A_u is a rank-one projector. The q lines of one parallel
class give an orthonormal basis, and the q + 1 classes give q + 1 mutually unbiased bases. Hence
⟨P_L, ρ_S⟩ = Σ_{u∈L} W(u) = |S ∩ L|/s: **the MUB marginals are exactly the affine loads divided by s.** So a
(1..C)-set is the same thing as a unit-trace Hermitian operator with Wigner function 1_S/s whose diagonals in
all q + 1 MUBs lie in [0, C]/s. (Affine loads are the projective loads minus [ℓ ∩ ℓ_∞ ∈ S], so they lie in [0, C].)
Checked for every line at q ≤ 11, and for 5 classes at q = 13, 27.

**(I4)** Tr ρ_S² = (1/s²) Σ_{u,v∈S} Tr(A_u A_v) = q/s = 1/k. So the effective rank is k.

**(I5)** ⟨x|ρ_S|y⟩ = Ŝ_a(x − y)/s with a = (x + y)/2, where Ŝ_a(d) = Σ_{b : (a,b) ∈ S} ψ(bd) is the Fourier
transform of the vertical fibre over a. Hence |⟨x|ρ_S|y⟩| ≤ n_a/s ≤ C/s (n_a = affine load of the line X = a).
By Clifford covariance (a symplectic map g of F_q² is implemented by a unitary U_g with U_g A_u U_g† = A_{gu},
for q odd), the same bound holds in the frame of every parallel class. (I5 is the projection–slice identity of
W38-joint-uncertainty and W12-radon in operator form.)

**(I6)** Tr(A_u A_v A_w A_z) = q · [u − v + w − z = 0] · ψ-phase ω^{2[u−w, v−w]} (ω = e^{2πi/p}; the constant 2
was first fitted and checked on 12 random quadruples at each q; the review derives it from
A_uA_v = ω^{2[u,v]}D_{2(u−v)}, since [u,v] + [w,z] = [u−w, v−w] when z = u − v + w, and re-checked it on
120 quadruples per q at q = 5, 7, 9, 11, 27). Hence

  Tr ρ_S⁴ = (q/s⁴) · E_φ(S),  E_φ(S) = Σ_{u−v+w−z=0, all in S} ω^{2[u−w, v−w]},  |E_φ(S)| ≤ E(S),

where E(S) is the additive energy of S_aff in (F_q², +). The spectral moments are therefore phased
parallelogram counts. Tr ρ^{2m} is a phased count of closed 2m-gons, weighted by their symplectic areas.

## 2. Subgroup states: the precise meaning of "no tensor factorisation" (solid; `scripts/t3_subgroups.py`)

**Theorem S (solid; folklore in substance: subsystem/gauge-group stabiliser algebra, the centre of the gauge group
Σ_{ξ∈G^⊥} D_ξ is rad G and P is the stabiliser-code projector of rad; cf. Poulin 2005, Bacon).** Let G be an additive subgroup (an F_p-subspace) of F_q², q = p^r odd, let G^⊥ be its
symplectic complement, and let rad G = G ∩ G^⊥. Then

  ρ_G² = (|rad G|/|G|) · P, P a projector of rank q/|rad G|,  so  ‖ρ_G‖₁ = q / √(|G|·|rad G|),

and the non-zero eigenvalues of ρ_G are ±√(|rad G|/|G|).

*Proof.* Write A_u = (1/q) Σ_ξ ω^{[u,ξ]} D_ξ with the symmetric Weyl operators D_ξ, which satisfy
D_ξ D_η = ω^{[ξ,η]/2} D_{ξ+η} and Tr D_ξ = q[ξ = 0]. Summing over G gives Σ_{u∈G} A_u = (|G|/q) X, where
X = Σ_{ξ∈G^⊥} D_ξ. Then

  X² = Σ_ζ D_ζ Σ_{ξ∈G^⊥} ω^{[ξ,ζ]/2} = |G^⊥| Σ_{ζ ∈ G^⊥ ∩ G^⊥⊥} D_ζ = |G^⊥| |rad| P,

with P = |rad|^{−1} Σ_{ζ∈rad} D_ζ. Since rad is isotropic, ζ ↦ D_ζ is a representation on rad, so P is a projector
of trace q/|rad| (rad G^⊥ = rad G because G^⊥⊥ = G). Hence ρ_G = X/q and ρ_G² = (|G^⊥||rad|/q²) P = (|rad|/|G|) P.
All non-zero eigenvalues have modulus √(|rad|/|G|), on a space of dimension q/|rad|. ∎

Check (data/t3_subgroups_out.txt): 10 random F_3-subspaces at q = 27, 81 (|G| = 9 … 2187, |rad| = 1, 3, 9). The
measured trace norm, rank and eigenvalue modulus agree with the formula exactly. Special cases: a Lagrangian G
(|G| = |rad| = q, e.g. an affine line) gives a pure stabiliser state, ‖ρ‖₁ = 1; G = F_q² gives I/q; G = 0 gives A_0,
‖·‖₁ = q.

**Corollary S_p (solid; not new: the same fact as W30 Theorem F(i) and W35-pfr-km, "F_p² has only line subgroups").** For q = p prime the only subgroups are 0, the q + 1 lines through the origin and F_p².
So subgroup operators have ‖ρ_G‖₁ ∈ {p, 1}, and nothing in between. This is the exact content of "C^p has no
tensor factorisation". For q = 3^r every value 3^j with 0 ≤ j ≤ r occurs.

**Corollary S_3 (solid).** Γ_r = {(x, x³) : x ∈ F_{3^r}} is a subgroup with |Γ_r| = q. Its form is
B(x, x′) = Tr(x x′³ − x′ x³) = Tr(x′(x^{1/3} − x³)), so rad Γ_r = {x : x⁹ = x} = F_9 ∩ F_q. Hence
‖ρ_{Γ_r}‖₁ = √(q/3) for r odd and √(q/9) for r even. Measured: 1, 3, 3, 9, 9 at r = 2..6; max|λ| = 3^{−d}
exactly, with 2d = r − 1 (r odd) or r − 2 (r even).

## 3. Target (A) is false: the char-3 YES family has unbounded magic (solid; refuted)

**Theorem T.** For odd r let S_r ⊂ PG(2,3^r) be the two-graph set {(x, ±x³)} plus the ideal point P = (0:1:0)
(the vertical direction). This is a (1..4)-set for every odd r (elementary proof below, added in review; loads
re-checked here at r = 3, 5; the r = 7 run did not compute loads). With d = (r−1)/2:

  ‖ρ_{S_r}‖₁ ≥ q / (2q·3^{−d} + 1) ≥ (1 − o(1)) · ½ √(q/3) → ∞.

*Proof.* Γ₊ = Γ_r and Γ₋ = {(x, −x³)} are subgroups that meet only in 0, and both have radical F_3 (the form of
Γ₋ is −B). So s = 2q − 1 and ρ_S = (qρ₊ + qρ₋ − A_0)/(2q − 1). By Theorem S, ‖ρ_±‖_∞ = 3^{−d}, and ‖A_0‖_∞ = 1.
So ‖ρ_S‖_∞ ≤ (2q·3^{−d} + 1)/(2q − 1). Then ‖ρ‖₁ ≥ Tr ρ²/‖ρ‖_∞, and (I4) gives Tr ρ² = q/s, which yields the
bound. ∎

*(1..4) property for every odd r (elementary, per review R2).*
- A non-vertical line y = mx + b meets graph(x³) in the roots of x³ − mx = b, a coset of ker(x ↦ x³ − mx), and
  graph(−x³) in a coset of ker(x ↦ x³ + mx). These kernels are F₃-subspaces of size 3 iff m (resp. −m) is a
  non-zero square, and of size 1 otherwise.
- −1 is a non-square in F_{3^r} for r odd, so for m ≠ 0 at most one kernel has size 3, and the affine load is
  ≤ 3 + 1 = 4 (≤ 3 when b = 0, since the two graphs share (0,0)); for m = 0 both maps x ↦ ±x³ are bijective and
  the load is ≤ 2.
- For m ≠ 0, the map x³ ∓ mx with trivial kernel is bijective, so every non-vertical line meets S (for m = 0
  likewise).
- Vertical lines x = a contain (a, a³), (a, −a³) (one point if a = 0) and P: load 3 (or 2). ℓ∞ contains only P:
  load 1.
This does not rely on the W25 "reconstruction". The trace norm ‖ρ_S‖₁ depends only on S_aff, hence not on where
the ideal point lies.

| r | q | ‖ρ_Γ‖₁ | two-graph ‖ρ_S‖₁ | bound of Thm T | random sets of equal size | RMT 0.849 q/√s | ‖ρ_S‖₁/√q |
|---|---|---|---|---|---|---|---|
| 3 | 27 | 3.000 | 2.788 | 1.42 | 3.130 | 3.148 | 0.537 |
| 5 | 243 | 9.000 | 8.352 | 4.42 | 9.349 | 9.366 | 0.536 |
| 7 | 2187 | 27.000 | 24.749 | 13.42 | 28.07 (1 set) | 28.07 | 0.529 |

(r = 4, 6 are not (1..4)-sets: with one ideal point the best max load is 6 at q = 81, consistent with W30; their
trace norms are 3.30 and 8.86.)

So the YES family at q = 3^r has trace norm of order √q, about 0.89 of the random level. **(A) is refuted as a
field-agnostic statement, by proof.** At primes (corrected in review, R1): a bound ‖ρ‖₁ ≤ T(C) is a constant, so
finite data cannot refute it. Moreover, given Corollary W, the prime-only statement (A_p) is *equivalent* to NO_C:
NO_C makes it vacuous, and (A_p) + Corollary W gives NO_C. So (A_p) is a restatement, not a target. The data
(witnesses to p = 139, trace norm ≈ 0.849 q/√s, rising like √p; at fixed C = 5 it rises 2.07 → 3.65 for
p = 11 → 43, exactly as for random sets) show that any proof of (A_p) must go through non-existence.

Upper bound, for comparison (solid): by Cauchy–Schwarz on the spectrum, ‖ρ‖₁ ≤ √q·‖ρ‖₂ = q/√s for every S.
Random sets reach 0.849 of this maximum. This is the semicircle value 8/(3π) (heuristic: the entries of ρ are
fibre Fourier coefficients of variance 1/(qs), so ρ is GUE-like with radius 2/√s). The two-graph sets reach 0.75.
Every bounded-load set seen has trace norm Θ(√(q/k)): YES sets at 3^r, prime witnesses and random sets alike.

## 4. Target (B) on (1..C)-sets: true, but on the satisfied side (solid modulo W30 Theorem F′)

**Lemma H (solid).** For every S,
  ‖ρ_S‖₁ ≥ (Tr ρ²)^{3/2}/(Tr ρ⁴)^{1/2} ≥ (q/s)·√(s³/E(S)).
*Proof.* Hölder on the spectrum gives (Σλ²)³ ≤ (Σ|λ|)²(Σλ⁴). Then apply (I4) and (I6) with |E_φ| ≤ E. ∎

**Corollary W (solid modulo the theorems cited in W30-sumproduct: Balog–Szemerédi–Gowers, Green–Ruzsa, Tao–Vu
properness).** For fixed C and a (1..C)-set S in PG(2,p), W30 Corollary F′ gives E(S) ≤ s³/κ_C(p) in every chart,
with κ_C(p) → ∞. Hence

  ‖ρ_S‖₁ ≥ (q/s)·√κ_C(p) ≥ √κ_C(p)/(C + 1) → ∞.

The proved rate is only √κ_C(p) (review R5): κ_C(p) ≥ (log p)^c (Green–Ruzsa) or exp(c(log p)^{1/b}) (Sanders), so
the guaranteed growth is polylogarithmic or quasi-polylogarithmic, far below the observed Θ(√p). W30 Corollary F′
is itself "solid modulo recalled constants" (W30 deepening).

In particular, for p ≥ p₀(C) no (1..C)-set gives a PSD ρ_S, i.e. no "Wigner-positive quantum state with flat MUB
marginals" exists. PSD would force Tr ρ⁴ ≥ (Tr ρ²)³, hence E ≥ E_φ ≥ s³/k², which is the maximal-energy regime.

Why this is no progress:
1. The conclusion of (B) is not prime-specific: Theorem T gives the same growth at 3^r. A NO proof would need a
   field-sensitive upper bound (A), and (A) is false.
2. The prime-only mechanism behind Corollary W is exactly Corollary S_p / Theorem F: at primes the only high-energy
   structures are lines and the whole plane. This is the known char-filter / Barrier F-energy statement (W30,
   W35-pfr-km), on the satisfied side: it is an upper bound on structure that random-like sets meet with room to
   spare. The Wigner lens adds the phases ω^{2[u−w,v−w]} to the energy. At the generic level they reduce E ≈ (k² + 2)s²
   to E_φ ≈ 2s², which does not change the picture: the Hölder bound is 0.74–0.84 of the truth for prime witnesses (p = 19 gives 0.74, p = 13 gives 0.77).
3. Lemma H is weak in the data (the energy form gives 0.9–1.9 against true values 2–5.5). The real size comes
   from the semicircle (§5), which needs no structure at all.

## 5. Data: trace norms, energies and moments (`scripts/t2_tracenorm.py`, `scripts/t4_semicircle.py`)

Trace norm of ρ_S against 5 random affine sets of the same size (exact eigenvalues). E/s³ is the normalised additive
energy. μ_max = sλ_max/q is the largest Wigner mass Σ_{u∈S} W_ψ(u) of any pure state ψ on S.

| set | q | loads | s_aff | k | ‖ρ‖₁ | random (5) | z | RMT | E/s³ (random) |
|---|---|---|---|---|---|---|---|---|---|
| Baer PG(2,3) | 9 | 1..4 | 9 | 1.00 | 3.000 | 2.548±0.086 | +5.3 | 2.55 | 1.000 (0.276) |
| Hermitian unital | 9 | 1..4 | 24 | 2.67 | 1.366 | 1.528±0.050 | −3.3 | 1.56 | 0.328 (0.335) |
| two-graph | 27 | 1..4 | 53 | 1.96 | 2.788 | 3.133±0.035 | −9.9 | 3.15 | 0.292 (0.105) |
| q11_cap4 | 11 | 1..4 | 20 | 1.82 | 2.072 | 2.077±0.055 | −0.1 | 2.09 | 0.218 (0.232) |
| q13_cap5 | 13 | 1..5 | 28 | 2.15 | 2.058 | 2.062±0.043 | −0.1 | 2.09 | 0.209 (0.213) |
| q17_cap5 | 17 | 1..5 | 42 | 2.47 | 2.265 | 2.189±0.038 | +2.0 | 2.23 | 0.182 (0.181) |
| PG2_19 cap5 | 19 | 1..5 | 28 | 1.47 | 2.955 | 3.038±0.031 | −2.7 | 3.05 | 0.144 (0.137) |
| PG2_23 cap5 | 23 | 1..5 | 49 | 2.13 | 2.781 | 2.754±0.037 | +0.7 | 2.79 | 0.134 (0.128) |
| PG2_29 cap5 | 29 | 1..5 | 76 | 2.62 | 2.807 | 2.782±0.011 | +2.4 | 2.82 | 0.111 (0.112) |
| PG2_31 cap5 | 31 | 1..5 | 72 | 2.32 | 3.056 | 3.074±0.013 | −1.4 | 3.10 | 0.103 (0.099) |
| PG2_37 cap5 | 37 | 1..5 | 74 | 2.00 | 3.619 | 3.629±0.026 | −0.4 | 3.65 | 0.078 (0.079) |
| p41_K5 | 41 | 1..5 | 97 | 2.37 | 3.543 | 3.507±0.017 | +2.1 | 3.53 | 0.083 (0.077) |
| PG2_43 cap5 | 43 | 1..5 | 99 | 2.30 | 3.653 | 3.661±0.012 | −0.7 | 3.67 | 0.073 (0.071) |
| p59_K7 | 59 | 1..7 | 189 | 3.20 | 3.647 | 3.618±0.020 | +1.5 | 3.64 | 0.068 (0.064) |
| p101_K7 | 101 | 1..7 | 321 | 3.18 | 4.759 | 4.766±0.007 | −1.0 | 4.79 | 0.041 (0.037) |
| p139_K7 | 139 | 1..7 | 448 | 3.22 | 5.547 | 5.566±0.010 | −2.1 | 5.57 | 0.028 (0.027) |

No set is PSD. The table has 16 sets: 13 prime witnesses (p = 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 59, 101, 139)
plus the three char-3 sets. Prime witnesses: |z| ≤ 2.7, and the trace norm equals the RMT value 0.849 q/√s to
within about 1–3% (p = 19 is 3.1% below).
The q = 9 Baer set is the subgroup F_3² with rad = 0, so Theorem S gives exactly 3 = √9. The two-graph is
9.9σ *below* random. So the YES sets differ from random in both directions, and never by "low magic".

Semicircle moments M_m = (s^m/q) Σ(λ − 1/q)^{2m} (Catalan 1, 2, 5, 14):

| set | M_1..M_4 | random | ‖ρ‖₁/(q/√s) (random) |
|---|---|---|---|
| two-graph q = 27 | 0.93 2.07 5.64 16.80 | 0.93 1.75 4.22 11.46 | 0.752 (0.845) |
| two-graph q = 243 | 0.99 2.45 7.24 22.90 | 0.99 1.96 4.86 13.44 | 0.757 (0.849) |
| p31 witness | 0.93 1.76 4.21 11.39 | 0.93 1.72 3.95 10.17 | 0.837 (0.846) |
| p43 witness | 0.95 1.77 4.09 10.54 | 0.95 1.83 4.46 12.29 | 0.845 (0.838) |
| p101 witness | 0.97 1.87 4.49 12.17 | 0.97 1.89 4.61 12.58 | 0.844 (0.845) |
| p139 witness | 0.98 1.92 4.71 12.99 | 0.98 1.90 4.61 12.49 | 0.845 (0.848) |

The char-3 YES family has a heavier-tailed (non-semicircle) spectrum, a trace of its subgroup structure
(Theorem S). Prime witnesses follow the semicircle like random sets. This is a real 3^r-versus-prime separator,
but in the wrong direction for NO: it is a property that YES sets at 3^r have and prime YES sets (would) lack.
Its absence costs nothing at primes.

## 6. Why the lens cannot reach the centre of the window (barrier analysis)

* **Load-only tests are bounded (solid).** Take any unitary that is monomial in some Clifford frame
  (a permutation with phases). By (I5) it detects at most |Tr(ρV)| ≤ q·C/s ≤ C(1 + o(1)) (s ≥ |S| − C ≥ q + √q + 1 − C, i.e. s ≥ q − O(1), for a
  blocking set). So every witness built from loads alone, in any of the q + 1 frames, is O(C), while ‖ρ‖₁ ≍ √q.
  The trace norm is carried by cross-fibre correlations, i.e. by the phased polygon counts (I6), which are not
  weight-linear and not bounded-type counts. This is the "bounded loads ⇒ intermediate-scale structure" gap again.
* **Flat MUB marginals are the original problem.** For a GUE-like ρ with radius 2/√s, the MUB diagonals fluctuate
  like Poisson loads. "Diagonals ≤ C/s in all q + 1 MUBs" is exactly the bounded-maximum-load condition, whose
  random version fails at the e·ln q scale (W1-B05). The operator language adds no inequality between the
  marginals and the spectrum beyond Tr ρ² = q/s and I5.
* **Field-blindness.** All spectral invariants are functions of the phased polygon counts. Their phases come from
  the F_p-symplectic form, which exists for every q. The only field-sensitive input is the subgroup lattice of
  (F_q², +) (Theorem S). At primes it is trivial (Corollary S_p), and its consequence for bounded-load sets is
  Theorem F (W30), already known and on the satisfied side.
* **Witness trap.** The prime witnesses up to p = 139 are at the semicircle level (|z| ≤ 2.7, no trend in p). So any
  field-agnostic statement strong enough for NO would have to fail on them; asymptotics beyond the witnesses have
  no data support.

## 7. Screened out before testing (not proposed as routes)

Delsarte LP on the translation scheme, Lovász θ, Sidorenko/flag inequalities: their data are polynomial in q, so the
W19 Tarski barrier and the BARRIERS row "Continuous / convex relaxations with Borsuk–Ulam-type test maps" (wave 40) apply. Stable/NIP regularity: S is sparse (density 1/p),
and the ultraproduct is already in W31-ultra-approx. Matroid representability: rank 3, χ = {p} generic (W21). Galois
cohomology: W39 H¹. Katz equidistribution: needs algebraic S (W29). Bombieri–Stepanov: W30-stepanov. Entropy
compression: YES side only; its NO form (count ≤ p^{8−ε} vs orbit size ≥ p⁸/|Stab|) is equivalent to NO.

## 8. Summary of labels

| statement | label |
|---|---|
| I1–I6 (Wigner = 1_S/s, MUB marginals = loads/s, purity q/s, fibre-FT entries, Tr ρ⁴ = phased energy) | solid |
| Theorem S (subgroup operators: ‖ρ_G‖₁ = q/√(\|G\|\|rad G\|)); Corollaries S_p, S_3 | solid (Theorem S folklore in substance; S_p = W30 Thm F(i)) |
| Theorem T (two-graph (1..4)-sets at 3^r, r odd: ‖ρ‖₁ ≥ q/(2q·3^{−d}+1) → ∞), with the elementary (1..4) proof | solid |
| (A) "bounded loads ⇒ bounded trace norm", field-agnostic | **refuted** (proof, Thm T) |
| (A_p), bounded trace norm at primes | **equivalent to NO_C** given Corollary W (restatement, not a target); unsupported by data (witnesses to p = 139 grow like √p) |
| Lemma H; Corollary W ((B) for (1..C)-sets at primes; no PSD ρ_S for p ≥ p₀(C)) | solid modulo W30 Theorem F′; proved rate only √κ_C(p) |
| (B) for general S (no load bound) | refuted (a union of parallel lines gives a PSD ρ) |
| semicircle law for prime witnesses, ‖ρ‖₁ ≈ (8/3π) q/√s | heuristic (data match to 1–3%) |
| load-only / monomial tests are O(C) | solid |
| ROUTE TO PROOF | no |

Novelty: the phase-space encoding of (1..C)-sets and Theorem T were not found in the repo or the literature read.
Theorem S is folklore in substance (subsystem / gauge-group stabiliser algebra; review R4); Cor S_p repeats W30
Thm F(i) / W35-pfr-km; I5 is the projection–slice identity of W38-joint-uncertainty / W12-radon; Corollary W is
Barrier F-energy rewritten spectrally. Phase-point operators, MUBs and the discrete Hudson theorem are classical in quantum
information (Wootters 1987; Gibbons–Hoffman–Wootters 2004; Gross 2006). Theorem S is probably known there in some
form (sums of Weyl operators over non-isotropic subgroups), but no source was checked.

## 9. Reproduction

From this directory (1 core, nice 19; total about 12 min, of which 9.5 min is q = 2187):
- `python3 scripts/t1_identities.py` → `data/t1_identities_out.txt` (seconds)
- `python3 scripts/t2_tracenorm.py` → `data/t2_tracenorm_out.txt` (seconds)
- `python3 scripts/t3_subgroups.py 6` → `data/t3_subgroups_out.txt` (about 1.5 min); `python3 scripts/t3_subgroups.py 7 7` → `data/t3_r7_out.txt` (q = 2187, 9.5 min)
- `python3 scripts/t4_semicircle.py` → `data/t4_semicircle_out.txt` (about 20 s)
`scripts/gfq.py` is GF(p^r) via exp/log tables; `scripts/wlib.py` holds ρ_S, the Wigner function, loads and energy.
Witness files are read from the repository (`results/`, wave-16 and sweep witness directories).

---

## TRIED_LOG entry draft

### W44-wigner-mub-tensor-magic — Discrete phase space: S as a Wigner-positive operator with flat marginals in all q+1 MUBs; "magic" (trace norm) and the prime dimension
- **Wave / dir:** wave 44, `2026-12-13_wave44_wigner_mub_tensor_magic/` (memo.md; scripts/gfq.py, wlib.py, t1_identities.py, t2_tracenorm.py, t3_subgroups.py, t4_semicircle.py; data/)
- **Direction:** NO (attempted)
- **Method & exact parameters:**
  - ρ_S = (1/s) Σ_{u∈S_aff} A_u with the Wootters/GHW phase-point operators on C^q.
  - Exact eigenvalues at q = 9, 27 (Baer, unital, two-graph), 81, 243, 729, 2187 (Γ_r, two-graph), and for 13 prime witnesses p = 11..139 (C = 4, 5, 7; 16 sets including the three char-3 sets). Each against 1–5 random sets of the same size.
  - Hölder/energy bounds, semicircle moments M_1..M_4.
  - Theorem S checked on 10 random F_3-subspaces at q = 27, 81.
  - About 12 CPU-min, 1 core, nice 19.
- **Outcome:**
  - SOLID: dictionary. Wigner function = 1_S/s; MUB marginals = affine loads/s; Tr ρ² = q/s; entries = fibre Fourier coefficients, so |ρ_xy| ≤ C/s in every Clifford frame; Tr ρ⁴ = (q/s⁴)·Σ_{u−v+w−z=0} ω^{2[u−w,v−w]} (phased energy).
  - SOLID (folklore in substance: subsystem/gauge-group stabiliser algebra): Theorem S. For an additive subgroup G, ‖ρ_G‖₁ = q/√(|G||rad G|). At primes only the values {p, 1} occur (= W30 Thm F(i) / W35-pfr-km), which is the exact content of "no tensor factorisation". Γ_r = {(x,x³)} has ‖ρ‖₁ = √(q/|F_9 ∩ F_q|).
  - SOLID, REFUTES (A): Theorem T, with an elementary proof of the (1..4) property for every odd r (added in review). The two-graph (1..4)-sets at q = 3^r, r odd, satisfy ‖ρ‖₁ ≥ q/(2q·3^{−(r−1)/2}+1) → ∞. Measured 2.79, 8.35, 24.75 at q = 27, 243, 2187 (≈ 0.54√q; random 0.60√q).
  - (A_p) (bounded trace norm at primes) is equivalent to NO_C given Corollary W: a restatement, not refutable by data.
  - DATA: the 13 prime witnesses are at the random-matrix level, ‖ρ‖₁ ≈ (8/3π) q/√s within about 1–3% (p = 19: 3.1%), |z| ≤ 2.7; the trace norm rises 2.07 → 5.55 for p = 11 → 139. No set is PSD.
  - SOLID modulo W30 Thm F′: Corollary W. At primes, ‖ρ_S‖₁ ≥ (q/s)√(s³/E) → ∞, so no PSD ρ_S for p ≥ p₀(C). This is (B) for (1..C)-sets, but the proved rate is only √κ_C(p) (polylogarithmic), it is on the satisfied side (Barrier F-energy), and it is not prime-specific in its conclusion.
  - Load-only (monomial) tests detect ≤ C(1+o(1)) of the trace norm.
  - The two-graph spectrum is non-semicircle (M_2 = 2.45 at q = 243 vs 2); this separates char 3 from primes only on the YES side.
  - Novelty: the phase-space encoding and Theorem T not found in the repo / literature read; Theorem S is folklore in substance; I5 = W38-joint-uncertainty / W12-radon projection–slice.
  - ROUTE TO PROOF: no.
- **Why it stopped:** (A) is false at q = 3^r by proof (magic of order √q on a cap-4 family); at primes, (A_p) is equivalent to NO_C given Corollary W, so it is a restatement, not a target. (B) holds but follows from Theorem F (Barrier F-energy, satisfied side), so there is no contradiction. The lens restates Fourier analysis on (F_q², +) with symplectic phases. Its single prime-specific feature, the trivial subgroup lattice, acts only on high-energy sets, which bounded loads already exclude. The flat-MUB-marginal condition is the original max-load condition.
- **Untried variants:**
  - Other magic monotones: stabiliser rank, robustness against the stabiliser polytope, mana of the *Clifford-twirled* ρ_S. Robustness ≥ ‖ρ‖₁, so it is unbounded too; only a monotone insensitive to the semicircle bulk could help.
  - Spectral statistics beyond moments, e.g. edge eigenvalue λ_max vs the semicircle edge 2/√s (μ_max is 0.3–0.8 and tracks random).
  - Wigner functions on non-Desarguesian planes (no phase space, so no lens).
