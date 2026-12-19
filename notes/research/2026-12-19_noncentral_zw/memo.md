# Non-central classes at cap 4: the weighted bound ZW without a squarefree hypothesis

Date: 2026-12-19. Status: **no contradiction**; non-central classes move from D ≥ 2.618p to **D ≥ (8/3 − o(1))p**
(2.6684p with the Lewko-conditional moment bound). The central class is unchanged.
Follows `2026-12-19_trilinear_lock_step2` §5 (same notation).
Literature anchor: Asgarli–Ghioca–Yip, arXiv:2510.15332 (DCC 94 (2026) 217).
TRIED_LOG rows consulted: W67-noncentral, W66-central-21-8, W66-lp-ceiling, W16-nearcube, W17-abc;
BARRIERS_INDEX rows "Rédei discriminant / subresultants / Wronskian", "Double-blocking / double-cover arguments for D",
"Non-central classes: bounding P(N ≥ 5) by jets of P0".
Novelty wording: "not found in TRIED_LOG" = not found in TRIED_LOG, BARRIERS_INDEX or the literature read
(greps "Teissier", "generic direction", "ZW": 0 hits).
Proofs below were written and checked once by their author only (no independent review yet).

## 1. Setting

S blocking in PG(2,p), loads 1..4, p ≡ 1 mod 3, class c = (s − p − 1) mod 3 ≠ 0, D = number of defect lines,
d = lim D/p, ν = d − 2. If D ≤ (3 − δ)p, the defect lines of weight c are o(p) (selection Th. 4 of the external
notes), so the remaining colour ("blue") governs: off S and off o(p) red lines, N_x ≡ 2 mod 3, where N_x is the
number of blue lines through x. Take a non-defect line as ℓ∞. G = product of the affine blue lines (squarefree,
degree D' = D + O(1)). B, of degree b = o(p), vanishes at the affine points that are not doubly covered (S and o(p²)
points on red lines). Then G·B² vanishes to order 2 on F_p², hence, with U = x^p − x, V = y^p − y,

  G·B² = Q(X; U, V) = A U² + B₁ UV + C V²,  deg A, B₁, C ≤ k := D' + 2b − 2p = νp + o(p)

(U², UV, V² is a Gröbner basis; this is the double-cover interpolation of the external notes).
Write Q_δ = Q(·; δ) for a direction δ = (δ₁ : δ₂).

## 2. Jets in every direction

- **PROVED** For x ∈ F_p² and every δ ∈ P¹(F̄_p): Q(x + tδ; δ) = O(t^{N_x − 2}).
  For rational δ and M = x + F_p δ not blue, U|_M = δ₁T, V|_M = δ₂T with T = t^p − t, so G B²|_M = T² Q(x + tδ; δ)
  and the order at t = 0 is ≥ N_x − 2. If M is blue, Q(x + tδ; δ) ≡ 0. The coefficient of t^j is a binary form of
  degree j + 2 in δ; for j ≤ N_x − 3 it vanishes at the p + 1 rational directions and j + 2 < p + 1, so it is 0.

The point is that the order is now known for a **non-rational** direction, where Q_δ has no special components.

## 3. Common components of Q_δ and its directional derivative, δ generic

- **PROVED** Over K = F̄_p(δ), a repeated factor of Q comes from g with g² | Q and deg_δ g ≤ 1.
  If deg_δ g = 0, g(X)² divides A, B₁, C, hence G B²; G is squarefree, so deg g ≤ b.
  If deg_δ g = 1, Q = h(X)(αU + βV)². A blue line l ∤ B divides G B² once; l | αU + βV would give l² | Q;
  so l | h and deg h ≥ D' − b > k, a contradiction.
- **PROVED** A reduced factor f with f | ∂_δ f is invariant: f = φ(det(x, δ), δ), of δ-degree ≤ 2. These are
  pencils or dual conics, of degree O(1) in X. Remove them and the repeated part: Q = g² Φ Q°, deg Q° = k° ≥ k − O(b).
  For generic δ, Q°_δ is reduced, shares no component with ∂_δ Q°_δ and contains no line L_δ(x) = x + F̄_p δ.

## 4. The weighted bound

- **PROVED** (Teissier-type bound in characteristic p, degrees < p). If f is reduced at x, L_δ ⊄ f and
  m = I_x(f, L_δ) < p, then I_x(f, ∂_δ f) ≥ m − 1. Per branch γ (multiplicity e_γ, contact m_γ, transverse coordinate
  c chosen generic): ord(∂_δ f_γ|_γ) = ord(∂_c f_γ|_γ) + (m_γ − 1) − (e_γ − 1) ≥ m_γ − 1. Summing over branches with
  the cross terms Σ I(γ, γ') gives ≥ m − n + n(n − 1) ≥ m − 1.
- **SKETCH** (ZW). For generic δ and x ∉ V(g) with Φ(x; δ) ≠ 0, §2 gives contact ≥ N_x − 2 of Q°_δ with L_δ(x),
  hence I_x(Q°_δ, ∂_δ Q°_δ) ≥ N_x − 3. Bézout, plus Σ N_x = o(p²) over the excluded points, gives

    Σ_{N_x ≥ 5} (N_x − 3) ≤ k°(k° − 1) + o(p²),  i.e.  Σ_{N ≥ 5} (N − 3) x_N ≤ ν² + o(1).

  This is the weighted Lemma Z of the previous memo, which was conditional on the slope-m polynomial being
  squarefree. The obstruction there (a cube W³ with W tangent to the slope-m line costs 1 instead of N − 3) belongs
  to one rational direction and disappears in the generic direction.
- **SKETCH** Consequences. N − 3 ≥ 2 for N ≥ 5, so ZW implies Lemma Z: P(N ≥ 5) ≤ ν²/2. The first moment
  Σ (N − 2) x_N = ν turns ZW into P(N ≥ 5) ≥ ν(1 − ν). Together: **ν ≥ 2/3, D ≥ (8/3 − o(1))p**.

## 5. Second route to 8/3 (SKETCH)

For rational δ, Q_δ restricted to each non-defect line of direction δ is Π_{N_x ≥ 5}(t − t_x)^{N_x − 2} times
O(b) exceptional factors: a cube up to O(b). Let R_δ be the reduced product of the components whose multiplicity is
not divisible by 3, of degree r. Every non-exceptional root of R_δ on a rational line costs at least 2/3 of its
multiplicity in Disc_t(R_δ); Disc(R₁R₂) = Disc R₁ · Disc R₂ · Res(R₁, R₂)² handles mixed roots. Hence
(2/3) r p ≤ r² + o(p²): either r = o(p) or r ≥ (2/3 − o(1))p. Near-cube directions (r = o(p)) are O(1). Each gives
a curve of multiplicity ≥ 2 inside Y = V(Q) ∩ V(∂_δ Q) ⊂ P² × P¹, whose class is k(k − 1)h² + (5k − 2)he. The D
blue lines already use D of the he-coefficient. So some direction has r ≤ k with r ≥ (2/3 − o(1))p.
This is the 2/3 Riemann–Hurwitz barrier of W16/W17, applied to the double-cover quotient (degree D − 2p) instead of
the Rédei polynomial (degree s − p).

## 6. LP (NUMERICAL, `scripts/lp_zw.py`, output `scripts/lp_zw.out`)

| non-central constraints | min d |
|---|---|
| C2 | 2.6103 |
| C2 + Z | 2.6180 |
| C2 + ZW | 2.6665 (analytically 8/3; the gap is solver tolerance, about 2·10⁻⁴) |
| C2 + Z + ZW + LEW1 (Lewko-conditional) | 2.6684 |
| C2 + Z + ZW, no second-moment deficit | 2.6669 |

Extremal law at 8/3: x₂ = 7/9, x₅ = 2/9. The LP stays feasible from 8/3 to 3.

Central class: the analogue ZWc (double cover by all defects), Σ_t (R + B − 3)_+ x_t ≤ (d − 2)², changes neither
the minimum (2.6675) nor the feasible range of b. It only lowers max z at d = 2.7 (0.8445 → 0.7900).

## 7. Barrier

In Y the D blue lines are invariant lines of the 2-web defined by Q (degree k). The he-coefficient 5k − 2 then only
gives D ≥ 5p/2. Beyond d = 8/3 one needs either inflections of Q_δ off the multiple points (a(Y_hor) ≥ c k²), or
"at most 3k invariant lines". The latter is the minimum-size problem for double blocking sets in PG(2,p) (3p − O(1)),
which is open. Neither the central class nor the trilinear lock is affected.
