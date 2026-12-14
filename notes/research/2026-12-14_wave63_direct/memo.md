# Wave 63 (direct line): the two remaining obstacles of the external chain are one statement

Date: 2026-12-14. Status labels: PROVED / CONDITIONAL / CONJECTURE / NUMERICAL.
Working hypothesis requested for this line: the external notes
(research/alteration, fc1a5e3) are taken as correct. Their adversarial
review runs separately (wave 63, `2026-12-14_wave63_review_*`). Nothing
here depends on the external cubic-gap or conic theorems.
Context: Asgarli–Ghioca–Yip, arXiv:2510.15332 (DCC 94 (2026) 217),
contains the containment results this line builds on.

## 0. Where the external chain stopped

The last external note (grid_dispersion.md) proves, for p prime:

- **G (grid theorem).** A dispersed set U (o(n) points on every curve of
  fixed degree, uniformly) with at most C points per line has o(n⁴)
  ordered 3×3 grids.
- **Centre.** Every cap-4 blocking set S of PG(2,p) contains a dispersed
  T with |T| = p − o(p) carrying Ω(p²) collinear triples (via
  negative_concentration.md and the 4-secant count).

It leaves two obstacles open:
1. force a positive proportion of closed grids from the incidence
   constraints (cubic-residual branch);
2. handle the generic centre D ≈ 3p.

## 1. A triple count valid for every blocking set (PROVED)

**Lemma 1.** Let S be a blocking set of PG(2,q), |S| = s, with line loads
k_L ≥ 1. Then

    T3(S) := Σ_L C(k_L,3) ≥ Σ_L C(k_L−1,2)
          = ( s² − (2q+3)s + 2(q²+q+1) ) / 2
          ≥ ( q² − q − 1/4 ) / 2.

*Proof.* Σ k_L = s(q+1) and Σ k_L(k_L−1) = s(s−1). Then
Σ (k−1)(k−2) = Σ k(k−1) − 2Σ k + 2(q²+q+1), which gives the displayed
value. As a quadratic in s it is minimal at s = q + 3/2, with value
q² − q − 1/4. For k ≥ 3, C(k,3) = C(k−1,2)·k/3 ≥ C(k−1,2). For k ∈ {1,2}
both sides vanish. Blocking (k ≥ 1) is used exactly here: a line with
k = 0 would contribute C(−1,2) = 1 to the right side and 0 to the left. ∎

For cap-4 sets, s = 2p + O(√p), so T3(S) ≥ p² − O(p^{3/2}). This is
30 times the external constant (1/30)p², and it holds for every C. It is
not specific to primes: it is a counting fact, true at q = 3^r as well.

**NUMERICAL.** `scripts/triples_check.py` checks the identity and the
inequality on every stored set. All five checks give ok=True.

| Set | p | s | T3 | Σ C(k−1,2) |
|---|---|---|---|---|
| q7 cap 4 (two files) | 7 | 16 | 61 | 49 |
| q11 cap 4 | 11 | 21 | 112 | 91 |
| q17 cap 5 | 17 | 44 | 704 | 461 |
| q19 cap 5 | 19 | 50 | 916 | 606 |

## 2. Both obstacles reduce to one inverse statement (CONDITIONAL)

**Statement E_p(C)** (CONJECTURE). For fixed C and ε > 0, for all large
primes p, no set U ⊂ PG(2,p) has all four properties:

- |U| ≥ εp;
- at most C points on every line;
- at least ε p² collinear triples;
- dispersed, i.e. every curve of degree ≤ d(C,ε) contains < ε|U| points
  of U.

**Proposition 2 (CONDITIONAL on the external centre statement).**
If E_p(4) holds, then for all large primes p, PG(2,p) has no
(1..4)-set. The obstacle "D ≈ 3p" is then absorbed: the argument does not
look at D at all beyond s = 2p + O(√p).

*Proof.* Let S be a cap-4 blocking set. By the external centre statement,
S contains a dispersed T, |T| = p − o(p), with ≥ c p² collinear
triples (c = 1/30 there), and at most 4 points per line. This is exactly
the configuration that E_p(4) forbids. ∎

**Proposition 3 (CONDITIONAL on the grid theorem G).** For dispersed
bounded-cap U, the following are equivalent asymptotically:

- (i) U has Ω(n²) collinear triples **and** Ω(n⁴) closed grids;
- (ii) U violates dispersion.

So the external "obstacle 1" (force positive grid density from
incidence) is the grid form of E_p: a proof that Ω(n²) triples force
Ω(n⁴) grids, combined with G, proves E_p(C) for every C.

*Proof.* (ii) ⇒ not dispersed is a tautology. Under dispersion, G gives
o(n⁴) grids, so (i) fails. ∎

**The q = 3^r discipline (PROVED in the external notes, §5).** At
q = 3^{2j+1}, U = {(x, x^{3^j})} is dispersed, has cap 3, and is an exact
Steiner triple system: about q²/6 triples and q⁴ − O(q³) grids. So
E_q(3) is false at these q. Any proof of E_p must use primality. This is
consistent with c(PG(2,3^r)) = 4.

## 3. What E_p is, and why it is the right target

- **Nature of E_p.** E_p is the F_p analogue, at scale n ≍ p, of
  Elekes's "many collinear triples" problem. Over R this direction is
  known in several forms (Elekes–Szabó; Green–Tao on few ordinary lines;
  Bays–Breuillard on Elekes–Szabó in projective geometries). Over F_p at
  n ≍ p, no such theorem was found in the literature read.
- **Relation to our barriers.** E_p is our universal missing step
  "bounded loads ⇒ structure" (BARRIERS_INDEX), now without the
  blocking condition. That is the gain:
  - every statement tried in waves 26–62 involved the blocking property,
    which is what made them collapse to NO_C;
  - E_p does not mention blocking, so it is a pure incidence inverse
    problem;
  - it is stronger than NO_4 (it may fail while NO_4 holds), and it is
    not of the forms shown equivalent to NO_C in BARRIERS rows W59–W62
    (to be checked by the judge).
- **Random sets are no counterexample.** A random set of size ≍ p has
  maximal line load ~ log p / log log p. Making the cap bounded needs
  Θ(p²) deletions (≈ 0.0037p² overloaded lines when n = p), far more than
  n. So E_p's hypotheses exclude random sets. This is the cap that the
  universal barrier ("dense statistics cannot separate (1..C)-sets from
  random sets") does not see.
- **Combinatorics alone cannot prove E_p.** A random abstract Steiner
  triple system has ~n³ grids, i.e. o(n⁴). So E_p (or its grid form) must
  use the embedding in the plane.
- **Data against the grid form at small p.** W5-medial found non-cubic
  near-STS at p = 11..31 closing grids at the random rate ~1/m. This does
  not refute E_p, which is asymptotic, but it is evidence against
  attacking E_p through grids at small p.

## 4. Status and next steps

PROVED here:
- Lemma 1, with its numerical check;
- Proposition 3, given G.

CONDITIONAL here:
- Proposition 2, given the external centre statement.

Open:
- **E_p(4).** This is now the single remaining obstacle for C = 4.
- **General C.** For C ≥ 5 a dispersed T carrying many triples is not yet
  available. Lemma 1 gives many triples in S, but T is not blocking.

Next attacks, to check against TRIED_LOG before starting:
1. **Two pencils.** E_p via the projection map from two points of U: many
   triples give many solutions of a·x + b·y = c in the projected
   coordinates, then sum–product in F_p. the Stevens–de Zeeuw / Rudnev incidence
   bounds only apply for n well below p; quantify the gap to n ≍ p.
2. **Prime-field tangent argument.** Mimic grid_dispersion §2.2–2.3
   (minimal variety, tangent surjectivity) directly on the collinearity
   relation of U, instead of on grids.
3. **Search at small p.** Compute at p ≤ 61 for dispersed cap-4 sets with
   many triples, using SAT with forbidden heavy conics and cubics, to see
   whether E_p is plausible numerically.

Novelty: Lemma 1 and the reduction to E_p were not found in TRIED_LOG or
the literature read. W3-supersat4 T1 and W4-steiner contain related
identities for cap-4 sets, not the triple bound for all blocking sets.

## 5. Correction after the wave-63 judge (same day)

- **E_p(4) is very probably FALSE (NUMERICAL).** The judge's annealing
  (`../2026-12-14_wave63_judge/scripts/ep_anneal.py`) finds sets with
  n = p points and cap 4, for p = 31..211. They carry
  T3 ≈ 0.20 → 0.17·p² collinear triples, and no rich conic was seen.
  The dispersion test was weak: random 5-point conics, no cubic test.
- **§3 "random sets are no counterexample" was misleading.** It is true
  that random sets do not have bounded cap. But structured,
  dispersed-looking cap-4 sets with many triples do exist, at least up to
  p = 211.
- **Consequence.** Proposition 2 stays a correct implication, but its
  hypothesis is very probably false. The reduction does not remove the
  blocking condition: a NO argument must use blocking. The route returns
  to the NO_C-equivalent family (BARRIERS, wave 63).
- **What survives.** Lemma 1 (PROVED, checked) and Proposition 3, given
  G.
