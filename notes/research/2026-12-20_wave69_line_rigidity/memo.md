# Wave 69: one blue line at a time — exact rigidity identity, local tightness of ZW, the 2-web wall

Date: 2026-12-20. Status: **no contradiction, no improvement on D ≥ (8/3 − o(1))p.** This memo records what was
learned and why each route stops. Setting and notation as in `2026-12-19_noncentral_zw` (non-central classes,
p ≡ 1 mod 3, blue lines = the defect colour with N_x ≡ 2 mod 3 off S and off o(p) red lines, k = D' + 2b − 2p,
ν = d − 2, G·B² = A U² + B₁ U V + C V², Q(X;δ) = A δ₁² + B₁ δ₁δ₂ + C δ₂²).
Literature anchor: Asgarli–Ghioca–Yip, arXiv:2510.15332 (DCC 94 (2026) 217).
TRIED_LOG / BARRIERS rows consulted: W68-*, W67-*, W66-*, W65-theorem-G, W26 (mod-p codes, Λ), W28-p1 (mod-3
stability), W16/W17 (near-cube, Wronskian). Greps "Stieltjes", "Padé", "Pell", "discriminant of Q", "δ*": 0 hits.
"Not found in TRIED_LOG" below means exactly that, not a novelty claim.

Labels: **PROVED** (written proof, checked once), **SKETCH**, **NUMERICAL**, **HEURISTIC**, **NEGATIVE** (route closed).

## 1. The mod-3 relaxation is not a simplification (PROVED, NUMERICAL)

For p ≡ 1 mod 3 the incidence matrix A of PG(2,p) satisfies **A⁻¹ ≡ Aᵀ + J (mod 3)**
(AAᵀ = pI + J ≡ I + J, N = p² + p + 1 ≡ 0, so (I + J)⁻¹ = I − J and A⁻¹ = Aᵀ(I − J) ≡ Aᵀ + J).
Checked exactly for p = 7, 13, 19 (`scripts/mod3_inverse.py`).

Consequences.
- A set T of lines with every point on N ≡ 2 (mod 3) lines of T must be all lines (A·1 = (p+1)·1 ≡ 2·1).
- With exceptions, T is determined mod 3 by the exception pattern: 1 − 1_T ≡ (Aᵀ + J)e. So "few lines, N ≡ 2 mod 3
  off a small set" is equivalent to the original problem, not a relaxation of it.
- Equivalent form of the cap-4 problem (PROVED): with e_L = (|S ∩ L| − 1) mod 3, the pencil sums
  σ(x) = Σ_{L∋x} e_L equal c + 1_S(x) mod 3, so σ avoids the class c + 2. Conversely, a weight vector e whose pencil
  sums avoid one class determines S (the minority class), and |S ∩ L| ≡ 1 + e_L up to one global constant. All the
  remaining content is the archimedean condition |S ∩ L| ≤ 4.

## 2. Exact centre of the window (PROVED)

From 8D = 24p + 9 − (2s − 4p − 5)²: writing s = 2p + 3 + i,
**D = 3p + 1 − i(i+1)/2 and c ≡ i (mod 3).** The extreme cases D = 3p + 1 are s = 2p + 2 (c = 2) and s = 2p + 3
(c = 0); D = 3p at s = 2p + 1, 2p + 4 (c = 1). At s = 2p + 2 one also gets t₃ + 3t₄ = p², hence t₃ ≡ 1 (mod 3).
**NUMERICAL:** the stored PG(2,7) cap-4 sets of sizes 16 and 17 have D = 22 = 3p + 1 (both colours large: t₂ = 9,
t₃ = 13 at s = 16). So the centre is attained at p = 7; any bound of the form D ≥ (3 − o(1))p leaves it open, and a
proof must exclude D ∈ [3p − O(1), 3p + 1] by an exact argument or reach D ≥ (3 + ε)p.

## 3. Local structure at the base points: ZW is locally sharp (PROVED)

Let x be a rational point with N_x ≥ 5 (not exceptional). Then F = G·B² has order ≥ 5 at x, so the 1-jet of
(A, B₁, C) at x lies in the syzygy module of (u², uv, v²):
A ≈ a·v, B₁ ≈ −a·u + c·v, C ≈ −c·u (local coordinates u, v at x). Hence

  ∇_X Q(x;δ) = (aδ₁ + cδ₂)·(−δ₂, δ₁).

- For every δ with aδ₁ + cδ₂ ≠ 0, Q_δ is **smooth** at x, its tangent is the line L_δ(x) through x in direction δ,
  and the contact is N_x − 2 (jet lemma of wave 68). So I_x(Q_δ, ∂_δQ_δ) = N_x − 3 exactly: the Teissier-type bound
  used in ZW is attained. Any gain beyond 8/3 must come from intersections of Q_δ with its polar **away from** the
  rational base points (about a third of the k² Bézout budget is needed to reach d = 3).
- **Singular direction.** δ*(x) = (c : −a) = (−C_x(x) : −A_y(x)) is **F_p-rational** (A, B₁, C have coefficients in
  F_p). Q_{δ*(x)} is singular at x, and the surface Y = V(Q) ⊂ A² × P¹ is singular at (x, δ*(x)) (quadratic part of
  rank ≤ 2: an A_{≥2} point, SKETCH).
- **NEGATIVE.** The extra polar intersection at (x, δ*(x)) lives in the slice δ = δ*(x). Summed over the p + 1
  rational slices this gains only #base/(p+1) = O(p) intersections per slice, against a needed Θ(p²). No gain unless δ*
  concentrates on few directions, which nothing forces.
- Base points are the common zeros of 12 polynomials: A, B₁, C; A_x, A_y + B_{1,x}, B_{1,y} + C_x, C_y (order 3 of F);
  A_xx, C_yy, B_{1,xx} + 2A_xy, B_{1,yy} + 2C_xy, 2B_{1,xy} + C_xx + A_yy (order 4). The order-3 set says that the
  polar cubic ∂_δQ(x;δ) vanishes identically in δ.

## 4. Discriminant of the 2-web (PROVED locally; not found in TRIED_LOG)

Δ = B₁² − 4AC (degree ≤ 2k).
- At a point with N = 2, Q(x;·) ∝ l₁(δ)l₂(δ) with rational directions, so Δ(x) is a **nonzero square**.
- At a base point, Δ has a double point with tangent cone **(au + cv)²** (cusp type).
- Hence B·Δ·(Δ^{(p−1)/2} − 1) vanishes on all of F_p² for a suitable B of degree o(p).

Limit: deg Δ ≈ 2νp, so Weil-type sums are useless; this is a Stepanov-type condition with no known tool at degree Θ(p).
Bounds on cusps of the branch curve (Varchenko / BMY type, characteristic 0 only) would give ν ≥ 4/15 at best.
Square values are automatic in any double-cover configuration (Δ(x) = κ(x)²·det(n₁, n₂)² at N = 2 points and
Δ = 0 elsewhere), so they carry no information by themselves.

**Local square criterion (PROVED to fourth order).** Let L = au + cv, q₂ = α₁u + β₁v (order-2 syzygy coefficients).
Then Δ = (L + q₂)² + P₄ + L·(…) + O(5), with P₄|_{L=0} = 4t⁴F₅(c, −a) on (u, v) = t(c, −a), where F₅ is the leading
form of F = G·B² at x. So **Δ is a square in the local ring at a base point x iff δ*(x) is the direction of one of the
blue lines through x**. Otherwise Δ has a tacnode-type point there.

**Split webs (SKETCH, conditional).** If Δ is a square in F̄_p[X], then Q = g·F₁·F₂ with F₁, F₂ linear in δ (two
foliations). By the resultant count of the external selection note §6, each non-radial factor carries at most 3j_i
lines (resultant degree (2r + 1)j with r = 1, instead of 5k for an irreducible 2-web). Radial factors are pencils,
and the external Th. 1 limits these to (d − 5/2 + o(1))p lines in total. So

  D′ ≤ 3k + (d − 5/2)p + o(p), hence **d ≥ 17/6 ≈ 2.833** in the split case (d ≥ 3 if no heavy pencil).

A split web needs δ*(x) to be a blue direction at every base point. On a blue line M this happens exactly at the
roots of A₁|_M (§5): at most k − 1 points, against ω ≈ (p + k)/3 base points on M. This is not contradictory for
ν > 1/2. Whether Q splits is not decided. The irreducible case keeps the 5k resultant count (he-coefficient barrier
of wave 68).

## 5. One blue line at a time: an exact rigidity identity (PROVED)

Take a blue line M = {y = 0} (rational affine change, ℓ∞ non-blue), A = y·A₁. Restricting the identity to M:

  h_M := (F/y)|_M / U = A₁|_M·(x^p − x) − B₁|_M,   deg ≤ p + k − 1,

and h_M = Π_{a∈M} (x − a)^{N_a − 2} · (B|_M)². Let R ⊂ M be the non-exceptional points with N ≥ 5
(triple roots or more), ω = |R|, w = Π_{a∈R}(x − a), T = F_p ∖ R (as abscissae), τ = p − ω, T(x) = Π_{b∈T}(x − b),
so U = w·T. Put f₁ = A₁|_M, φ = −B₁|_M.

- w | φ, w | φ′ − f₁, w | φ″ − 2f₁′ (U′ = −1, U″ = U‴ = 0, p > 3).
- Write φ = w n and φ′ − f₁ = w m, and put s = m − n′ (deg n ≤ k − ω, deg s ≤ k − 1 − ω). Then 2w′s = w″n on R.
  Using U″ = 0, i.e. w″T = −2w′T′ on R, the polynomial Z = sT + nT′ vanishes on R. So Z = wρ with
  deg ρ ≤ p + k − 1 − 3ω.
- **(a)** 3ω ≤ p + k − 1. Otherwise Z = 0 forces T | n, hence n = 0, then s = 0, φ = f₁ = 0 and h_M = 0.
- **(b) Rigidity identity.** w(b)T′(b) = −1 for b ∈ T, so

    **n(b)·T′(b)² + ρ(b) = 0 for every b ∈ T**,  deg n ≤ k − ω, deg ρ ≤ p + k − 1 − 3ω.

Equivalently, the Stieltjes sums satisfy Σ_{c∈R∖{a}} 1/(a − c) = −T′(a)/T(a) = s(a)/n(a) on R.

## 6. What the rigidity identity can give (HEURISTIC + NUMERICAL + NEGATIVE)

- **Counting.** The budget is (k − ω + 1) + (p + k − 3ω) coefficients against τ = p − ω conditions. With
  3ω ≈ p + k − o(p) the system is overdetermined by ≈ p − k = (1 − ν)p conditions. So "generic" T fail iff ν < 1:
  the per-line identity sits exactly at d = 3.
- **But the count is not a proof.** There are C(p, τ) ≈ e^{0.64p} candidate sets T, so heuristically random solutions
  exist as soon as (1 − ν) < 0.64/ln p. A single line can give at best d ≥ 3 − O(1/log p), never the centre.
- **Structured exceptions (PROVED).** Any solution of a polynomial Pell–Abel equation T² − 𝔇Q² = c with T′ = Q·L
  gives n = 𝔇, ρ = cL².
  - deg 𝔇 = 2 gives cosets of multiplicative subgroups and Dickson/Chebyshev sets, with (x² − 4)D_m′(x)² = −4m² on
    the roots (`scripts/dickson_check.py`, exact at p = 31, 61).
  - deg 𝔇 = 3, 4 gives elliptic torsion cosets.
  - Genus ≥ 2: hyperelliptic Jacobian torsion; whether such T split over F_p with size Θ(p) is unknown.
- **NUMERICAL** (`scripts/stieltjes_rigidity.py`). Minimal degree budget (deg n, deg ρ) for T of size (p − 1)/3:

  | p | random T | arithmetic progression | coset of cubic residues |
  |---|---|---|---|
  | 31 | (5, 4) | (4, 4) | (2, 1) |
  | 43 | (7, 6) | (6, 6) | (2, 1) |
  | 61 | (10, 9) | (10, 9) | (2, 1) |

  Random T and arithmetic progressions are at the generic count; cubic cosets are nearly free.
- **Sizes.** Coset/Dickson/elliptic sizes divide p ± 1 or #E(F_p). In the relevant range p/3 < τ ≤ 4p/9 only
  τ = (p − 1)/3 (cubic residues, p ≡ 1 mod 3) fits, exactly at the boundary d = 3. This matches the cubic-character
  obstructions of the central class.
- **NEGATIVE.** Proving the rigidity in the regime deg n ≈ p/9..p/3 is a "no-conspiracy" statement of the same nature
  as IT (wave 66). The route is closed as a stand-alone proof.

## 7. Per-line multiplicity gap (PROVED; superseded)

h_M has low part of degree ≤ k + 1 < p, so a root multiplicity strictly between k + 1 and p is impossible. Every point
a on a blue line therefore has N_a ≤ k + 3 or N_a ≥ p + 2 − 2b. This is weaker than the external bound
max N ≤ (1/2 + o(1))p (selection Th. 1 / eq. (20)) whenever d < 3, so it adds nothing.

## 8. The wall: invariant lines of 2-webs in characteristic p (literature + NEGATIVE)

The blue lines are invariant lines of the 2-web of degree k defined by Q (as in wave 68).
- In characteristic 0, Jouanolou-type arguments bound invariant lines by O(k).
- In characteristic p this fails: generic vector fields have invariant hypersurfaces (Pereira, arXiv:math/0009019).
  Infinitely many invariant hypersurfaces force a non-trivial first integral (Brunella–Nicolau, as quoted by Bonnet).
- The quantitative bound dim_{F_p} Π(A,F) ≤ Σ l(deg D_i) (Bonnet, arXiv:math/0602338, Cor. 1.5) is ≈ k²/2 here,
  far above the ≈ 3p lines.
- The singularity-count (Jouanolou-style) argument, done here, gives ν ≥ 1/2 only (D ≥ 5p/2), as in wave 68.
- A rational-slice Zeuthen–Segre count (Σ_δ n_δ(k − n_δ) against a discriminant of degree ≈ 6k²) also gives about
  ν ≥ 1/2 (SKETCH; wild fibres not controlled).

Needed and open: "a 2-web of degree k < p over F_p that is not p-closed has at most ~3k rational invariant lines, and
p-closed ones are pencil-like". This is a statement in characteristic-p foliation theory not found in the literature
read.

## Summary

Nothing here moves 8/3 unconditionally. The new exact facts are:
- A⁻¹ ≡ Aᵀ + J (mod 3);
- the exact-centre table, with D = 3p + 1 attained at p = 7;
- local sharpness of ZW, with the rational singular direction δ*;
- the local square criterion for Δ, and the conditional bound d ≥ 17/6 when the 2-web splits;
- the per-line rigidity identity n·T′² + ρ = 0 on T, with its Pell–Abel / Dickson exceptions.

The resultant Res_δ(Q, ∂_δQ) (degree 5k − 2) has order ≥ 5 at every base point (degree 3 in the coefficients of Q
and degree 2 in those of ∂_δQ, all of order ≥ 1), and generically exactly 5. The 5 blue lines through an N = 5 point
already account for that order, so there is no spare vanishing at base points either (lower bound PROVED, generic
equality SKETCH). Spare order e at every base point would give ν ≥ 2/3, 0.711, 0.82 for e = 2, 3, 4, and a
contradiction for e ≥ 6 (curve of degree (4ν − 2)p with (ν/3)p² points of multiplicity ≥ e).

They locate the obstruction precisely: on each blue line the degree budget balances exactly at d = 3, and the
extremal pattern there is the cubic-residue coset. Closing the gap needs either a global coupling of the ≈ 3p blue
lines (all restrictions of the same A, B₁, C) or an exact argument for D ∈ [3p − O(1), 3p + 1].

## Files

- `scripts/mod3_inverse.py` (numpy): A⁻¹ ≡ Aᵀ + J (mod 3) for p = 7, 13, 19.
- `scripts/stieltjes_rigidity.py` (stdlib): minimal (deg n, deg ρ) for given T; usage `python3 -I stieltjes_rigidity.py 31`.
- `scripts/dickson_check.py` (stdlib): Dickson-root identity.

## Addendum (same day): partner curves, flag-variety form, calibration

- **Flag-variety form (PROVED).** Using the projective ideal of PG(2,p) (Hilbert–Burch generators), Q(X;δ) =
  L*ᵀM(X)L*, where L* = X × (δ, 0) is the line through X in direction δ and M(X) is a symmetric 3×3 matrix of forms
  of degree k − 2, defined modulo uXᵀ + Xuᵀ. Equivalently, Ψ(X, ℓ) = ℓᵀM(X)ℓ is a (k − 2, 2) form on the flag variety
  Fl ⊂ P² × P²* with two properties:
  - for every non-blue rational line ℓ, Ψ(·, ℓ)|_ℓ has divisor Σ_{x∈ℓ} (N_x − 2)[x] (plus exceptional terms);
  - for every rational point X with N_X = 2, Ψ(X, ·)|_{X*} vanishes exactly at the two blue lines through X.

  Blue lines are contracted by pr₂ and base points by pr₁. These are Z ⊂ Fl containing ≈ 3p curves with self-intersection
  −(k − 2) and (ν/3)p² disjoint (−2)-curves. The Hodge index only gives ν ≥ 1/2 when the partner graph is bipartite.
- **Partner curves (PROVED).** On a blue line a, the second blue line through x ∈ a (N_x = 2) has direction
  (−C, B₁)|_a / w_a, a polynomial map of degree ≤ m_a = k − ω_a. In the dual plane the 2-partners of a lie on a
  rational monoid curve Γ_a of degree ≤ m_a + 1 ≈ (2ν − 1)p/3 with vertex a. At a base point X ∈ a the limit partner
  is the line through X in direction δ*(X), common to the N_X curves Γ_{a_i} (a_i the blue lines through X).
  Vieta: the two blue slopes t₁, t₂ at an N = 2 point satisfy t₁t₂ = A/C and t₁ + t₂ = −B₁/C.
- **Split ⇒ bipartite (PROVED).** If the 2-web splits, every blue line is a leaf of one of the two foliations and
  the two blue lines at every N = 2 point belong to different foliations. So the partner graph is bipartite.
- **Calibration (literature).** Up to the o(p²) exceptional lines, the dual set ℒ* of blue lines is a double blocking
  set with all intersection numbers ≡ 2 mod 3.
  - For plain double blocking sets in PG(2,p) the best lower bound is Ball–Blokhuis 5(p + 1)/2, a problem noted as
    stuck in arXiv:math/0304463 (Szőnyi).
  - Csajbók–Héger, arXiv:1805.01267, construct minimal double blocking sets of size 3q − 1 for q = 13, …, 43.
  - The mod-3 condition is what lifts 5/2 to 8/3 (ZW). Reaching 3 would be a finite-geometry theorem in its own right,
    a mod-3 strengthening of a question open since the 1990s.
- **Data attempt.** A scipy/HiGHS MILP for the relaxed problem at p = 13 (≤ 2p exceptions, N ≤ 7) did not finish in
  10 min. By §1 the relaxation is not easier than the original, so this was dropped.
