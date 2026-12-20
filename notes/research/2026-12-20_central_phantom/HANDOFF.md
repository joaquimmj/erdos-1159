# Central class at cap 4: state of the problem for the next reader (2026-12-20)

Literature anchor: Asgarli–Ghioca–Yip, arXiv:2510.15332 (DCC 94 (2026) 217).

## Where things stand
- Non-central classes: D ≥ (8/3 − o(1))p (SKETCH, `2026-12-19_noncentral_zw`; not independently reviewed).
- Central class (s ≡ p + 1 mod 3): type LP minimum (d, b) = (2.6675, 1.33375); d = 3 feasible for b ∈ [0.76, 1.50].
  Extremal laws at d = 3, 2.9, 2.8: `scripts/lp_phantom_laws.out` (z = P(1,1) ∈ [0.28, 0.75]; zmin laws need rays).
- The exact centre s = 2p + 3 gives D = 3p + 1 (W69-centre), attained at p = 7.

## Why the centre does not close (this folder, memo §§2–3)
1. An exact cyclotomic arrangement (memo §2) realises d → 3, b → 1 with w ≡ 0 mod 3 off three lines. So every
   constraint on the defects alone (double cover, ZW, Teissier, 2-webs, windows k < p) is consistent there.
2. The only remaining input is that S = {w ≡ 1 mod 3} meets every line in ≤ 4 points and is a set (weight 1).
3. The forced correlation (6) of the external notes is a lower bound; the matching upper bound is not expected
   to hold in the central class (memo §3, HEURISTIC).

## The precise open question
Show that no weighted line arrangement with weights in {1, 2}, D ≤ (3 + o(1))p, w ≢ 2 mod 3 everywhere and
{w ≡ 1 mod 3} meeting every line in 1..4 points exists for large p ≡ 1 mod 3.
Equivalently, kill the phantom of §2 by using the cap on S. Any argument must use primality and the fact that S
carries weight 1; weighted triangle versions exist.

## Routes already closed (do not retry without a new ingredient)
Tame-symbol, Segre-type and slope identities (tautological); Stepanov / Hanson–Petridis (no fixed second flag);
triple-cover cohomology; polynomial cube root; cube lemma on the side of S (weaker than C4); absolute mod-3
stability (BARRIERS wave 28, false at q = 7, 8, 11, 16); incidence bounds (constant richness);
Hirzebruch-type inequalities (satisfied). See TRIED_LOG W66–W70 and BARRIERS_INDEX.

## Untested leads (author's ranking, low confidence)
1. Use the S side of the phantom: on each side of the triangle, {w ≡ 1} has about 2p/3 points. Find the
   smallest perturbation of the arrangement that spreads S to ≤ 4 per line and measure its cost in D
   (numerically, p = 13..61). If every perturbation costs Ω(p) extra defects beyond 3p + 1, that is a
   stability statement worth proving.
2. Decide p = 13 at the exact centre s = 30 (D = 40) by SAT with the cyclotomic structure as a seed or a
   side constraint.
3. Per-line rigidity of `2026-12-20_wave69_line_rigidity` combined with §2: the exception τ = (p − 1)/3 there
   and the arrangement here may be the same object; check whether the blue lines of §2 satisfy n·T′² + ρ = 0.
