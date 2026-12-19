# Cap-4 chain (external notes): review, new bounds, barriers and the trilinear lock

Date: 2026-12-19. Status: **no contradiction**. The cap-4 case of #1159 (p ≡ 1 mod 3) stays open.
Literature anchor: Asgarli–Ghioca–Yip, arXiv:2510.15332 (DCC 94 (2026) 217).
TRIED_LOG / BARRIERS rows consulted: wave 63 (centre of window, E_p, q = 3^r calibration),
wave 64 (amplification, central case review), wave 65 (Theorem G, general C, NoCubic4),
wave 60 (inverse statements). Novelty wording: items marked "not found in TRIED_LOG" were not found
in TRIED_LOG, BARRIERS_INDEX or the literature read; this is not a claim of novelty.

Labels: **PROVED** (written proof, read at least once), **SKETCH** (argument written, not reread),
**NUMERICAL** (computation only), **HEURISTIC**, **FALSE**.

Setting throughout: S ⊂ PG(2,p) blocking, every line meets S in 1..4 points, p ≡ 1 mod 3, s = |S|.
t₂, t₃ = numbers of lines of load 2, 3; D = t₂ + t₃ ("defects"); d = lim D/p.
Identity: 8D = 24p + 9 − (2s − 4p − 5)², so D ≤ 3p + 1. Class c = (s − p − 1) mod 3; c = 0 is the
"central" class. E = points outside S on exactly two defects; z = lim |E|/p².
χ is a cubic character; r_x(P) is the cubic correlation of the external notes.

## 1. Review of the external cap-4 chain

| Step | Verdict |
|---|---|
| Lewko v3 Th. 1: I ≤ 3(mn)^{2/3} + m + n + mn/p | correct; 4 uses correct; the only sensitive constant is the 3 (the bound 11/40 survives up to ≈ 3.03) |
| Mixing lemma 1/17 (selection note §2 eq. 2) | correct, explicit constant, all p |
| Selection Th. 1 (§§3–6) | correct, asymptotic; vacuous below p ≈ 10¹²–10⁴⁵ (to be checked) |
| Selection §7 eq. (18) | **FALSE**, off the critical path (cost p^{3+15/17}/L; repair with exponent 2 − 1/272) |
| Threshold 2/9 (tangent note) | correct; swept p ≤ 151 |
| b ≥ 3/4 | correct; proof now written (depends on Theorem G lemmas 1 and 4, wave 65) |
| Sylvester-type inequality (5) | statement correct, original proof insufficient; replaced by Theorem G lemma 3 |
| Selection Th. 4 (D ≥ 2.6103p), Th. 5 (2.5092p), 149/576, 7/384 | correct |
| Upper bound J₆ ≤ 0.003888 | correct |
| Status-file comparison "first moment vs order-12 energy" | **FALSE**: the two sides differ by ≈ 30 orders of magnitude (1.7·10⁻³³ vs 3.9·10⁻³) |

Line-by-line review of the tangent note §§3–5 and the mixed-moment note §§4–5: not done.

## 2. New bounds on D

- **PROVED (3 independent reads)** Central class: D ≥ (21/8 − o(1))p. Conditional on Selection Th. 1
  and Theorem G. Window |s − 2p − 5/2| ≤ 0.8828√p. No effect on 11/40, 7/384, 19/720.
- **SKETCH (1 read)** Mixed lemma 3: Σ a_ℓ a′_ℓ ≤ r j′ + r′ j, giving 4D + min(t₂,t₃) ≥ 12p − o(p)
  when d + b < 4, hence D ≥ (8/3 − o(1))p in the central class (window 0.8165√p).
  Not found in TRIED_LOG.
- Non-central classes stay at 2.6103p. A contradiction needs D > 3p + 1 in every class.
- **NUMERICAL** `scripts/lp_types.py` (output `scripts/lp_types.out`) reproduces these thresholds as
  minima of a linear programme over limit type laws: 2.5092 (selection Th. 5), 21/8, 2.6675 ≈ 8/3 with
  the mixed lemma (central), 2.6104 (non-central). Constraint labels marked NEW are those of this memo.

## 3. Universal identities (no cap information)

- **PROVED** Complement identity: r^{S^c}_P(x) = r^S_x(P) for every S, every p ≡ 1 mod 3, every lift
  (Wilson + χ(−1) = 1). Defects are the same. S^c has loads p+1−n, so the cap bounds do not transfer.
- **NUMERICAL** (exact, p ≤ 10009) The product of r over the four points of a 4-secant equals
  χ(λ(λ−1)), λ the cross-ratio.
- **NUMERICAL** (exact, p = 7) Re Σ_{E×S} r = (3/2)V₁ − (s − 2p − 3)|E|.
- **NUMERICAL** (exact, 1 334 four-secants at p = 7, 31, 61) Complete-pencil identity:
  Σ_{P∈M∖S} r_x(P) = χ(disc(S∩M))·J(χ,χ) − 1, independent of x.
- **SKETCH** All χ-algebra of the chain holds for every S of class s ≡ p + 1 mod 3, whatever the cap
  (checked on cap 6–7 blocking sets at p = 31, 61). Only the quantitative inputs (D = O(p),
  N(x) ≤ 4, z ≥ 11/40) are specific to cap 4.

## 4. Barriers (negative results)

- **Random-model barrier (SKETCH, 2 reads).** Cubic patterns placed independently and uniformly on each
  4-secant, any admissible skeleton, satisfy every constraint used by the chain (D ≤ 3p + 1, the
  universal identity, Weil line by line). They give J₆(E) ∈ [2.7·10⁻¹³, 1.4·10⁻⁷], strictly between
  the chain's lower and upper bounds. So combinatorics + per-line Weil + universal identity +
  convexity cannot make J₆, L₁ or M₁₂ cross.
- **Inter-line rigidity does not help (NUMERICAL).** Exact cross-ratio, Ceva–Menelaus and 4-cycle
  relations are universal; an example with 4 lines and one moved point keeps J₆(E) ≈ 0.022 at p = 61.
- **LP ceiling of the types programme (NUMERICAL; search script not included).** Types (R,B) + moments +
  Theorem G (G1, G2 without the window restriction) + tangents give min d = 2.70 < 3 in the central
  class. Widening the Theorem G window cannot suffice.
- **Theorem G lemma 3 is FALSE for j ≥ p (NUMERICAL).** The projective triangle gives ratio → 1.19
  (same family as W65-golden-false).
  Not found in TRIED_LOG.
- **Double blocking ceiling.** Csajbók–Héger give double blocking sets of size 3p − 1, so any
  "double cover" argument stops at 3p − 1 < 3p + 1.
- **Characteristic 3.** The two-graph cap-4 sets of PG(2,3^r) (e.g. q = 27, s = 54, D = 79) are already
  excluded by the chain; the step that fails there is the residue shift between S and its outside.
  Every prime-separating step uses characteristic > 3 (consistent with wave 63).
- **General-C leads, all dead as proofs:** Rédei/Ball (same as wave 65 Lemma 2.0; dead zone
  3p ≤ s ≤ (C−2)p), Kummer covers of order ℓ > C (universal identity), codes/Radon (blocked by the
  char-3 two-graph set), stability (Θ(p²) exceptional lines), real Fourier relaxation (feasible; a
  contradiction must use phases on ≥ 3 directions).

## 5. Lower bound on |E| without Lewko

**PROVED (exact rational certificate, `scripts/cert_z.py`, output `cert_z.out`)** At d = 3, for
b ∈ [3/4, 3/2]: z ≥ 0.27023. Dual certificate: f(R,B) = y₀ + y₁R + y₂B + q₁₁R(R−1) + q₂₂B(B−1) + q₁₂RB
≤ 1[(R,B) = (1,1)] on all admissible types, −Q strictly copositive; then z ≥ g(a,b). Earlier bound
without Lewko: 149/576 ≈ 0.2587. SDP optimum z* = (9 − √33)/12 ≈ 0.27129 (NUMERICAL). With Lewko v3
the external notes have 11/40 = 0.275. The memo's extension to d ∈ [8/3, 3] is NUMERICAL.

## 6. The trilinear lock (central class)

- **SKETCH** Central class is excluded iff ‖T_H·1_E‖_□ < 19/3240 − 0.55/H, where T_H is the χ(det)
  tensor on three families of Θ(p) lines (red defects, blue defects, lines through E); the effective
  threshold is ≈ 0.0073 (to be certified).
- **SKETCH** (6b Th. 1/3) The box norm is small when one family is algebraic of bounded degree;
  the exceptions are concurrent lines and tangents of one conic (Steiner–Chasles).
- **SKETCH** Lemma C1: O(p^{2−1/16}) points of E have both defects tangent to one conic, uniformly.
- **NUMERICAL** Size-only bounds cannot reach the threshold: the best spectral bound is 0.83, a factor
  ≈ 114 off; ≈ p tangents of a conic attain the trivial bound (Vandermonde).
- **NUMERICAL** No counterexample at p = 31..61 (algebraic families up to 1021). Random families and
  bounded pencils: norm ∼ p⁻²; grids n^{−0.75}; cubics, Hesse, Singer, tori ∼ p⁻¹; only conics and
  common pencils keep the norm constant.

**Conjecture IT** (not found in TRIED_LOG). For families ℛ, ℬ, 𝒟 of Θ(p) lines of PG(2,p) with
maximal concurrence o(p) and o(p) lines tangent to any one conic, ‖χ(det)‖_□ → 0 (weights included).

**SKETCH (chain M0–M13, 1 read)** IT (weighted form IT°_Λ) + Selection Th. 1 + C1 + 6b Th. 1/3 ⇒ no
cap-4 set in the central class for p ≥ p₀ (p₀ ≳ 10^{100} heuristically). To certify: M10 (b ≥ 3/4,
Lewko constant) and M12 (C1 line by line). 143 exact checks at p = 7, no failure.

**Caveat (SKETCH): circularity.** Restricted to families coming from a cap-4 set S, IT°_Λ is
*equivalent* to the nonexistence statement: W = W_tan + W_4 with W_tan = |E|(p − 1 − f) ≈ (2/3)zp³,
and Λ ≥ (z − 2/9)/2 − o(1). So the conditional theorem has content only with a general IT.

## 7. Status of IT

- **FALSE over F_{q²}, q ≡ 2 mod 3 (exact computation).** A Baer subplane makes χ(det) = 1 off
  collinear triples, box norm → 1. Any proof of IT must use primality. Not found in TRIED_LOG.
- **SKETCH** Fixed-m version of IT implies a bipartite Paley graph bound at √p (open). IT escapes this
  only by averaging over Θ(p²) lines.
- **SKETCH** Product weights, one pair, two pairs sharing a variable: gain K/√p. Only the "triangle"
  u(a,r)v(a,b)w(r,b), i.e. the box norm itself, is open.
- Tools checked, none crossing the square-root barrier for χ(det) on families of size ≍ p: Hanson,
  Bourgain–Garaev–Glibichuk, Karatsuba, Chang/Kerr, Fouvry–Shparlinski, Rudnev, Mohammadi–Pham–Warren
  (arXiv:2111.04072, outside the regime); some cited from memory, to be checked.
- **PROVED (bracket identity, exact checks p ≤ 97)** For six points,
  [arb][a′r′b][ar′b′][a′rb′] − [ar′b][a′rb][arb′][a′r′b′] = −D₆ (6×6 Veronese determinant).
  Hence the box-norm phase χ(μ) equals 1 iff the six points lie on a conic, and
  ‖F‖⁸_□ = E_q |(1/|ℬ|) Σ_t χ(t) m_q(t)|², m_q(t) = profile of ℬ on the conic pencil with base q.
- **NUMERICAL + SKETCH (diagonal barrier)** First-moment point–conic incidence counting is trivial for
  families of size Θ(p) (proved for |ℬ| ≤ (p−1)/2) and unusable in principle (LP impossibility).
- **FALSE as first stated (correction, SKETCH)** "IT ⇐ (ENERGY): Σ_v ρ(v)² = (1 + o(1))(Σρ)²/(p − 1)".
  R − 1 = Σ_{m≠0} Box_m²/Box_0², so (ENERGY) implies IT for every character at once and is stronger
  than IT; the "factor p of margin" was the diagonal only. Counterexample to (ENERGY): K = p^{15/16}
  points of A and of ℛ on one line plus a √p × √p grid (concurrence o(p), conic richness O(√p)) gives
  R ≥ c·p^{1/2}; it does not contradict IT. Corrected form (SKETCH, 1 read): (ENERGY*) = (ENERGY) with
  the value v = 1 removed, plus a co-conic count ρ(1) ≤ n⁵(1+k) + 25n⁴K², implies IT for all
  characters. (ENERGY*) is open; random families: R* − 1 ≈ 1.8e-7, 4e-9, 3.9e-10 at p = 31, 61, 97.
  The earlier suggestion "two conic pencils share ≤ 4 members" was wrong: two distinct pencils
  (lines in the P⁵ of conics) share at most one conic.
- **SKETCH (1 read)** Prop. W: if one family lies on J lines, ‖χ(det)‖⁸_□ ≤ 28J²/p (positivity + Weil,
  any finite field). This gives a power saving for J ≤ p^{1/3−ε}. The Baer subplane breaks it at
  J = √N, so exponent 1/2 is optimal for any argument that ignores primality.
  Not found in TRIED_LOG: the counterexample, (ENERGY*), Prop. W.

## 8. Data conjecture R(K)

**HEURISTIC** From search data at small p: conjecture R(K) gives c(p) ≥ ln p − (1 + o(1)) ln ln p.
Predictions of R(2): no cap-5 set for p ≥ 71, no cap-6 for p ≥ 191, no cap-7 for p ≥ 419. Falsifiable.

## Files

- `scripts/lp_types.py` (numpy, scipy/HiGHS; output `scripts/lp_types.out`; comments in French).
- `scripts/cert_z.py` (numpy, cvxpy/Clarabel, fractions; output `scripts/cert_z.out`).
