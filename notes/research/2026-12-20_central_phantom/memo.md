# Central class at cap 4: an exact phantom arrangement at d = 3 (negative result)

Date: 2026-12-20. Status: **no contradiction; the central class is not closed.** This memo explains why the
methods used so far cannot close it.
Follows `2026-12-19_noncentral_zw` and `2026-12-20_wave69_line_rigidity` (same notation) and the external notes §8
(forced correlation in the central class).
Literature anchor: Asgarli–Ghioca–Yip, arXiv:2510.15332 (DCC 94 (2026) 217).
TRIED_LOG rows consulted: W69-centre, W69-line-rigidity, W69-mod3-inverse, W68-zw-generic, W68-rh-quotient, W68-central-zw, W67-noncentral, W66-IT-status,
W16-nearcube, W17-abc; BARRIERS_INDEX rows "Mod-3 load stability for cap-4 sets (P1, wave 28)",
"Double-blocking / double-cover arguments for D", "Non-central classes beyond 8/3 via the 2-web Q".
Novelty wording: "not found in TRIED_LOG" = not found in TRIED_LOG, BARRIERS_INDEX or the literature read
(greps "Ceva", "cyclotomic pencil", "phantom": 0 relevant hits).
Proofs below were written and checked once by their author only (no independent review yet).

## 1. Setting

S blocking in PG(2,p), loads 1..4, p ≡ 1 mod 3, central class s ≡ p + 1 mod 3. Red = load-2 lines (weight 1),
blue = load-3 lines (weight 2), w(x) = Σ_{D∋x} e_D. Then w ≡ 1_S (mod 3) at every point, and S = {w ≡ 1 mod 3}.
d = lim D/p, b = lim min(t2, t3)/p. Known in the central class: min d = 2.6675 in the type LP, b ≥ 3/4 (external
notes §8.1), d = 3 feasible for b ∈ [0.76, 1.50].

## 2. An exact weighted arrangement at d = 3 (PROVED; NUMERICAL check `scripts/pencil_phantom.py`)

Take the triangle Q1 = (1:0:0), Q2 = (0:1:0), Q3 = (0:0:1) and Q4 = (1:1:1). Let ind(a) ∈ Z/3 be the index of
a ∈ F_p^* modulo the cubes. Give weights in Z/3:

- line x2 = a·x3 through Q1: ind(a); line x3 = b·x1 through Q2: ind(b); line x1 = c·x2 through Q3: ind(c) + 2;
- every line through Q4: + 1.

Weight 1 = red, 2 = blue, 0 = absent.

- **PROVED** At a point P = (x1 : x2 : x3) off the three sides, the three triangle lines through P have
  parameters a = x2/x3, b = x3/x1, c = x1/x2 with abc = 1 (Ceva), so their weights add up to
  ind(abc) + 2 = 2, and the line PQ4 adds 1: w(P) ≡ 0 mod 3. Lines of weight 0 contribute nothing, so P is
  covered unless all four lines through it vanish. That happens on (p − 1)/3 − 1 points, plus Q4 itself
  (w(Q4) = p + 1 ≡ 2). So the exceptional set is O(p).
- **NUMERICAL** For p = 13, 31, 61 (exact count, `scripts/pencil_phantom.out`): D/p = 2.769, 2.903, 2.951 → 3,
  min(red, blue)/p = 0.846, 0.935, 0.967 → 1, and 4, 10, 20 exceptional points off the sides. The types (R, B)
  off the sides tend to (1,1), (2,2) and (3,0), each with mass 1/3. On the three sides w takes the residues
  0, 1, 2 in equal parts.

Consequences (PROVED from the above):

1. Every constraint that only sees the defect arrangement off S is satisfied at d = 3, b = 1, up to O(p)
   exceptional points. This covers double cover, ZW, ZWc, ZW3, Teissier-type bounds, the 2-web Q and the
   windows k < p. The phantom lies exactly on d + b = 4, where the windows of C4–C7 close.
2. Only the side of S kills it. Here {w ≢ 0 mod 3} is about 2p points on three lines, against the cap of 4
   points per line.
3. Four cyclotomic pencils give (d, b) = (8/3, 4/3), the minimum of the central LP. That version leaves a
   fraction 1/27 of the points uncovered, which is excluded by the uncovered-points bound O(p) (external
   notes §8.1). So the phantom at d = 3 is the relevant one.
4. This is the global counterpart of the per-line observation of `2026-12-20_wave69_line_rigidity` §6: there
   the cubic-residue coset τ = (p − 1)/3 is the only exception size and sits exactly at d = 3. Here the whole
   off-S arrangement is cyclotomic and sits at the same boundary.

## 3. Re-reading the forced correlation (6) (identities PROVED, conclusion HEURISTIC)

For E = off-S points on exactly one red and one blue line, the external notes prove
(6): Re Σ_{P∈E, x∈S} r_x(P) ≥ (7/384 − o(1))p³.

- **PROVED** The tangents contribute exactly what compensates the −1/2 lower bound on 4-secants. Hence
  Re Σ_x r_x(P) = (3/2)·N_1(P) + O(error), where N_1(P) counts the pairs (4-secant L ∋ P, x ∈ S ∩ L) with
  r_x(P) = 1 (cubic position).
- **PROVED (Weil)** On each 4-secant, one third of the pairs (P, x) are cubic, up to O(√p). So N_1 has mean
  (4/9)p over the whole plane.
- **HEURISTIC** In the non-central class "Σ = o(p³)" is a theorem because each E-point has one defect and the
  sum factorises (external notes §7). In the central class nothing forces E to avoid cubic positions. An
  unbiased law gives Σ ≈ (2/3)|E|p, between 0.17p³ and 0.5p³, far above 7/384 ≈ 0.018p³. So the "opposite
  estimate" asked for in the open question of the external notes §8.3 is not expected to hold, and (6) is not
  a contradiction waiting to be found.
- **HEURISTIC** In coordinates (a ∩ b, a ∩ b′) the box-norm kernel of §8.3 is a product of two Paley-type
  kernels on F_p² restricted to sets of p points. This is the square-root regime, where only 100 % structures
  are known to be treatable; here the correlation is about 0.4 %.

## 4. Small orders (NUMERICAL, `scripts/small_sizes.py`, output `scripts/small_sizes_p7.out`)

p = 7, CP-SAT, 60 s per size: cap-4 blocking sets exist for every s = 12, ..., 20, in all three classes,
including the exact centre s = 17 (t1..t4 = 18, 16, 6, 17; consistent with W69-centre, D = 3p + 1 at p = 7). s = 10, 11 are infeasible, and s = 21..23 are
undecided in 60 s. These models were not passed to `src/verify.py`. This gives no asymptotic information.

## 5. What would close it, and why that is not new

The natural closing statement is "if |S| ≤ Cp and at most Cp lines have load ≢ 1 mod 3, then O(1) lines carry
almost all of S". This is the absolute form of mod-3 load stability. It is already logged as a dead end:
BARRIERS_INDEX "Mod-3 load stability for cap-4 sets (P1, wave 28)" says the absolute form implies the cap-4
statement itself and is false at q = 7, 8, 11, 16. Section 4 confirms this at p = 7. It is therefore a
reformulation, not a route. The phantom of §2 also shows that any proof must use that S is a set (weight 1 on
S, no multiplicities): weighted versions on a triangle are realised by cyclotomic pencils.

## 6. Other items checked this round (all negative)

- **PROVED, no information** Tame-symbol formula r_x(z) = χ(Π_{D∌x,z}(l_D(z)/l_D(x))^{e_D}). There are also a
  Segre-type triangle identity (defect product at the vertices = χ of the Carnot product of the other S-points
  on the sides) and a slope law on tangent grids. All of these are consequences of the divisor condition
  (Weil reciprocity).
- **PROVED** For simple x, x′ ∈ S on distinct red lines, Σ_{z∈F_p³} Φ_x(z) conj Φ_{x′}(z) = 0 with
  Φ_x(z) = η_x χ(f_x(z)). So Θ = Σ_x Φ_x is O(√p) in L² mean. Not decisive.
- **SKETCH** Cube lemma on the side of S: the quotient Q(·; z) restricted to a non-defect line through a rational
  direction z is (Π_{S∩L})·cube. Riemann–Hurwitz then gives d + b ≥ 11/3 inside the window d + b < 4, which is
  weaker than C4 (6d + 4b ≥ 21).
- **Closed routes.** Stepanov / Hanson–Petridis need a one-parameter family with a fixed second flag, but the
  blue line through an E-point is free. Cohomology of the triple cover Z³ = H only gives a trace
  Σ η_z S_z = O(p^{5/2}) and no inequality. The polynomial cube root (H/l_R = P_x³ + τ_x E_1) is an exact
  reformulation with no gain in degree.

## 7. Barrier

At d → 3 with b → 1 the off-S arrangement is realisable (§2). Every polynomial or character bound on the defects
alone is consistent there. The remaining content is the trilinear cubic-character correlation on S, in the
square-root regime at about 0.4 % density, with all exact relations tautological. No tool known to us acts
there. Updated estimates (author's guess): central lock about 2 %, full cap 4 below 1 %.
