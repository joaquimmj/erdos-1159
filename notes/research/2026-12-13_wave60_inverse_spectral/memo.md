# Wave 60: spectral / combinatorial inverse statements for Strategy 2 (W60-inverse-spectral)

Date: 13 December 2026. TRIED_LOG id: **W60-inverse-spectral**. Sibling: W60-inverse-algebraic
(`../2026-12-13_wave60_inverse_algebraic/memo.md`). Parents: wave-59 synthesis (`../2026-12-13_wave59_synthesis/plan.md`
§4.3), the bridge second round (`../2026-12-13_wave59_s2_increment_bridge/deepen2.md`, meta-theorems M1–M3, F1, the
1% split G) and the torus second round (`../2026-12-13_wave59_s1_torus_invariant/deepen2.md`, Theorem B♭).
Scripts in `scripts/` (run them from that directory; compile the annealer first with `gcc -O2 -o anneal anneal.c -lm`;
the witness list for `run_witnesses.py` is the output of `find . -path '*witness*' -name '*.txt'` plus the `wit/`,
`coords/`, `twit/`, `ver/` directories and `results/q*_cap*.txt`, run at the repo root), raw output in `out/`. Compute: about 20 CPU-minutes on one core at
nice 19.

Labels: **solid** (complete proof here, or a cited solid statement), **solid (logic)**, **computed** (exact or LP
computation, no proof certificate), **sketch**, **heuristic**, **data**, **open**, **refuted**.

Status: research memo, reviewed (review.md; required edits 1–12 in the errata section below); Q_J for J ≥ 2⌈C/2⌉ is NO_C verbatim (Theorem E), for J < j0* false (sketch), and in the middle range MNO_J is a nonexistence statement with no mechanism (MNO_5(5), MNO_6(7), … untested); "order 2 is blind" is overstated (false for E_H); "Q_4(6), Q_4(7) refuted" has no asymptotic content; "C = 5 open and plausible" is a search failure (a (1..5)-set is known at p = 43). Not a route to proof. Cites Asgarli–Ghioca–Yip, arXiv:2510.15332, Des. Codes Cryptogr. 94 (2026) 217 ("AGY"); the comparison is in the section "AGY check" at the end.

## Errata after review.md (authoritative where they differ from the text below)

1. **Order 2 (§0 V2 and ROUTE paragraph, §2, §8, TRIED_LOG).** "All order-2 spectral data are fixed by |S|" / "all
   E_H carry no information" are false as stated. Read: "the incidence spectrum and the total non-trivial spectral
   power are fixed by |S|; the (1..C) property is invisible to m_1, m_2. Whether it forces a large E_H is the open
   1%-form S2 question." (E_H, ratioF and the large spectrum are order-2 quantities that vary with S.)
2. **Prop. 3.1 "conversely".** This is the definition of the argument class ("arguments that use S only through
   m_1..m_J"), not a theorem; E_H, weighted J-linear forms and large-spectrum/BSG quantities are outside it. NG1 is a
   no-go only for that class.
3. **NG1 growth.** "Bounded-order spectral methods cannot reach c → ∞" needs j0*(C) → ∞, which is inferred from 17
   computed values: label it **heuristic** (a rigorous route is sketched in review.md: Poisson(K) conditioned to
   [1, C], K ≈ √C, has an interior factorial-moment vector up to fixed J). Same barrier in substance as W30-dichotomy
   and W35-linearforms.
4. **j0* table.** Repeat for C ≤ 14 (W28-p5-torusK: 4 for C ≤ 7, 6 for C ≤ 11; W59 torus/bridge: 8 for 12–14). The
   entries for C ≥ 11 and the "odd orders add nothing" observation there are float-LP results at margin < 10⁻⁴, not
   reliable without exact arithmetic (as W28 flagged for C = 11).
5. **Theorem S.** The M = 30 cut-off justification is wrong (a line of load ≥ 31 contributes 31⁴/N → 0). The correct
   q → ∞ closure makes the top moment an inequality m_J(X) ≤ m_J(Y); the σ values are unchanged (review recomputation).
   The LP is ill-conditioned at large M (spurious σ_+ at M = 200), so the values stay "computed".
6. **Middle range for C = 8** is {6, 7}, not {4, …, 7}. Theorem E's order 2⌈C/2⌉ is sharp for C = 5, 6, 7
   (σ(5,5) = 0.028, σ(6,5) = 0.088, σ(7,7) = 0.010); W30-dichotomy Lemma 3 already has the order-C identity under the
   cap hypothesis ("not found as stated", not "new").
7. **D4 reading (§0, §4, lead summary).** "MNO_4(6), MNO_4(7) false / Q_4(6), Q_4(7) refuted at p ≤ 101" → "data:
   A_4(C,0) contains non-(1..C), random-spectrum sets at p ≤ 101". MNO/Q are asymptotic, so finite p refutes nothing.
   For C = 7 (all tested p) and C = 6 (p ≤ 79) this already follows from known (1..C)-witnesses, including the
   non-invariant wave-52 sets; only C = 6 at p = 83, 101 goes beyond known B_C.
8. **C = 5.** "MNO_4(5) is open and plausible" and the stall-based evidence are withdrawn: B_5(43) ≠ ∅
   (`2026-12-10_wave15_growth_squareorder/W15-growth/wit/p43_K5_klein.txt`, loads 1..5), so the p = 43 stall is a
   search failure. MNO_4(5) is open with no evidence either way.
9. **"The only exception" is false.** Untested middle-range statements: MNO_5(5), MNO_5(6), MNO_6(7) (σ = 2.4%),
   MNO_7(7), MNO_6(8), MNO_7(8), and C ≥ 8 generally.
10. **Novelty.** Repeats: R (AAᵀ = qI + J, TRIED_LOG), V2(c,d) (C = 4 interval and corner law, TRIED_LOG CG-closure
    entries; W26 via W30-dichotomy), j0* for C ≤ 14, and the "witnesses at random level except the collinearity
    deficit" data (W30-dichotomy, W35, W59-S2-data). "Not found in the repo / literature read" only for the A_J/MNO_J
    framing, P_C as stated (with sharpness), j0* for C = 15..20 (float) and the σ table.
11. **Numbers.** §7.2 "33 runs" → 30 (10 (q,C) pairs × 3; q = 9 runs are not primes). The phase-blind overshoot range
    includes the random rows 70.0 and 85.7 at q = 59, 71 (random sets are 2.5q points, not size-matched). The median
    ratioF range "2.4–3.0" excludes p = 29 (3.62) and p = 43 (5.78), where orbit witnesses dominate.
12. **q = 27 / q = 9.** "The spectral S2 conclusion holds at q = 27" → "holds for the known (1..4)-sets S_3, S_9 at
    q = 27" (not known for every member of B_4(27)); the annealed (1..4)-sets at q = 9 have random-level spectra and
    violate it (finite, harmless).

## 0. Summary

The brief: find an inverse statement Q(C), of spectral or combinatorial type (Fourier analysis on F_p², on the torus
F_p^* × F_p^*, on the Singer group; the H1/H2 Jacobi-transfer identities; spectra of the incidence graph restricted to
S; arithmetic regularity; Balog–Szemerédi–Gowers), whose conclusion lands in the torus class K covered by R*/B♭, which
is not provably equivalent to NO_C; prove a weak or conditional form, or a no-go theorem.

By the repo's M1/M2 (bridge deepen2 §3), once the Strategy-1 partner is proved, an inverse statement with hypothesis
class B_C (the (1..C)-sets) is equivalent to NO_C whatever its conclusion. A non-equivalent Q must therefore **enlarge
the hypothesis class**. The spectral angle supplies a canonical enlargement: Fourier analysis of order J sees a set
only through its load moments m_1, …, m_J (Proposition 3.1: these are exactly the J-linear forms in the Singer or
torus spectrum with difference-set / Jacobi multipliers). This gives a hierarchy of classes A_J(C) ⊇ B_C and of
statements MNO_J(C) = "A_J(C) is empty for p large". The results:

| # | statement | label | beyond AGY? |
|---|---|---|---|
| R | **Incidence rigidity.** In every projective plane of order q and for every S: A_S A_S^T = qI + J. All spectral data of the point–line incidence graph restricted to S are functions of (q, \|S\|) only | solid (one line) | not about curves |
| V2 | **Order-2 rigidity.** Σ L = \|S\|(q+1), Σ (L)_2 = \|S\|(\|S\|−1); in the Singer/torus models the total non-trivial spectral power of the load function is fixed (H1). The (1..C) property is invisible below order 3. For C = 4: \|S\| = 2q + 5/2 ± √(6q + 9/4) and the load law is within O(q^{−1/2}) of (2/3)δ_1 + (1/3)δ_4 for **every** (1..4)-set | solid (elementary; the general-set form of the C = 4 law not checked against the whole repo) | — |
| P | m_j(S) is a j-linear form in the Singer spectrum Ŝ with multipliers D̂ (\|D̂\| = √q), exactly, in every cyclic plane (q = 27 included) | solid (standard) | — |
| E | **Exactness.** (1..C) ⟺ Σ_ℓ P_C(L_ℓ) = 0 with an explicit P_C ≥ 0 on Z≥0 of degree 2⌈C/2⌉. Hence A_J(C,0) = B_C for J ≥ 2⌈C/2⌉ and every q; for those J every Q_J is NO_C | solid | — |
| J0 | **Order threshold.** j0*(C) := least J at which no law on {1..C} has Poisson factorial moments up to order J: 4,4,4,4 (C = 4..7), 6 (8..11), 8 (12..14), 10 (15..18), 12 (19, 20) | computed (LP, K-grid of 4000 points) | — |
| NG1 | **No-go below j0*.** For J < j0*(C) and every ε > 0, uniformly random sets of the right size lie in A_J(C, ε) with probability → 1: MNO_J(C, ε) is false and no argument that uses only order-J spectral information can prove NO_C. Since j0*(C) grows linearly in the computed range, c(p) → ∞ cannot be reached by spectral arguments of bounded order | solid modulo two standard steps (concentration; continuity of the moment polytope), both sketched | — |
| S | **Sandwich in the middle range** j0* ≤ J < 2⌈C/2⌉: Empty{S : ≤ σ N lines with load ∉ [1, C]} ⇒ MNO_J(C) ⇒ NO_C, with σ = σ_0 + σ_+ from an LP: (C, J) = (5,4): 0.031 + 0.031; (5,5): 0.028; (6,4): 0.100 + 0.087; (7,4): 0.128 + 0.137; (7,6): 0.012 + 0.012; (8,6): 0.029 + 0.027 | solid (logic) + computed (LP, loads ≤ 30) | — |
| Q | **The candidate.** Q_4(C): "every S ∈ A_4(C,ε) is invariant under (or Hamming-close to invariant under) some window H". With the proved partner (B♭ + certificate) Q_4(C) ⟺ MNO_4(C,ε). It is stronger than NO_C, not known equivalent | solid (logic) | conclusion = window torus class, e or t unbounded |
| D4 | **Data.** Annealing enters A_4(C,0) exactly for C = 6, 7 at every tested prime p = 13..101 (and for C = 5, 6 at q = 9, 27), with sets that have skew lines (up to 4.5% of lines), overloaded lines and random-level spectra: MNO_4(6), MNO_4(7) are false at p ≤ 101 and Q_4(6), Q_4(7) (99% and 1% forms) are false there. For C = 5 annealing enters only at p ≤ 31 and stalls at distance 0.007–0.029 for p = 43..101, as the LP (σ = 3%) predicts for a near-exact relaxation | data; refutes Q_4(6), Q_4(7) at p ≤ 101, heuristic beyond | — |
| F | **Fourier L∞ / BSG.** (a) max_{χ≠1} \|f̂(χ)\| ≥ √(m(n²−m)/(n²−1)) for every m-subset of the torus (Parseval), so any "large coefficient at scale √p" conclusion is vacuous; the moment certificate pushed through the triangle inequality only reaches that scale. (b) The phase-blind bound on the cubic load form overshoots the true value by a factor growing roughly linearly in q, ≈ (1–2)·q at q = 9..101 (computed). (c) BSG needs multiplicative energy ≥ η\|S\|³; non-invariant witnesses sit at the random level \|S_T\|/n² + 2/\|S_T\| | (a) solid, (b) computed, (c) data | — |
| N | **Measurements** on 556 repo witness files (p = 5..101) plus size-matched random sets, annealed random (1..C)-sets at p ≤ 101, and q = 9, 27: torus max-coefficient ratio, best torus-subgroup energy (all cyclic subgroups of the torus, 21 frames), multiplicative energy, Singer max coefficient and subgroup energy, additive max coefficient, normalised 3- and 4-point collinearity ρ_3, ρ_4. Non-invariant witnesses are indistinguishable from random sets in every spectral quantity, but have ρ_4 ≈ 0.80–0.87 (a 13–20% deficit of collinear 4-tuples) against ρ_4 ≈ 1.00 for random sets. At q = 27 the two-graph set has E_H = 1 for \|H\| = 26, multiplicative energy 1 and ρ_4 = 0.58 | data | — |
| 27 | At q = 27 the spectral conclusion holds (maximal torus structure), and so does every moment statement; the step that fails is S1 (Theorem B♭ needs char > t, and H_{1,3} has width 3 = char) | data + solid (cited) | AGY's p > d hypothesis |

**ROUTE TO PROOF: no.** Spectral data of order 2 (the incidence spectrum, Parseval, H1/H2 power, all E_H) carry no
information on the (1..C) property (R, V2). Order-J data for J below j0*(C) cannot exclude random sets (NG1). At order
≥ 2⌈C/2⌉ the spectral statement is NO_C verbatim (E). In the middle range the natural inverse statement is false at
p ≤ 101 for C = 6, 7 (D4); for C = 5 the middle range is so thin (σ ≈ 3%) that MNO_4(5) is a nonexistence statement
squeezed between NO_5 and a few-bad-lines statement. Nothing here gives a mechanism for "bounded loads ⇒ torus
structure", and the data at primes (random-level spectra of the non-invariant witnesses) point against one.

## 1. Setting

- q a prime power, p a prime, N = q² + q + 1, n = q − 1. S a point set, s = |S|, L_ℓ = |S ∩ ℓ| the load.
- (x)_j = x(x−1)⋯(x−j+1). m_j(S) = N^{−1} Σ_ℓ (L_ℓ)_j (factorial load moments over **all** lines).
  K := m_1 = s(q+1)/N. ρ_j(S) := m_j(S) / E_rand m_j, where E_rand m_j = (q+1)_j (s)_j / (N)_j is the mean over
  uniformly random s-sets (so ρ_j ≈ 1 for random sets at every q, without the finite-size drift of m_j/m_1^j).
- B_C(q): (1..C)-sets. NO_C: B_C(p) = ∅ for all large primes p. D(C, g), X_C, the window W(C,p), the class K and the
  partner results R*, B♭, the certificate j0(C) and the margins are as in the bridge and torus second rounds.
- Torus of a frame: for three non-collinear points V (sent to the coordinate triangle), T = {(x : y : 1) : xy ≠ 0} ≅
  Z_n² via discrete logarithms; f = 1_{S∩T}, f̂(χ) = Σ_x f(x) χ(x). For a subgroup H ≤ T,
  E_H(S) = (|S_T||H|)^{−1} Σ_{h∈H} |S_T ∩ hS_T| = (n²|S_T|)^{−1} Σ_{χ ∈ H^⊥} |f̂(χ)|² (the energy of W59-S1-robust L1;
  random level 1/|H| + |S_T|/n²).
- Singer model: points labelled by Z_N through a Singer cycle, D a planar difference set, lines = translates of D, so
  L = 1_S ⋆ 1_D and L̂(a) = Ŝ(a) conj(D̂(a)), |D̂(a)| = √q for a ≠ 0 (H1 of the bridge memo).

## 2. Order 2 carries no information

**Theorem R (incidence rigidity; solid).** Let Π be any projective plane of order q, S a set of s points and A_S the
s × N point–line incidence matrix of S. Then A_S A_S^T = qI_s + J_s. Hence the non-zero singular values of A_S are
√(q+s) (once) and √q (s − 1 times), and A_S^T A_S has the same non-zero spectrum.

*Proof.* (A_S A_S^T)_{xy} is the number of lines through x and y: q + 1 if x = y, 1 otherwise. ∎

*Consequence.* Every quantity built from the spectrum of the incidence graph restricted to S (expansion, eigenvalue
gaps, the bipartite adjacency spectrum, Gram determinants) is a function of (q, s). It is the same for a (1..C)-set, a
uniformly random set, and the q = 27 two-graph set. Load information enters only when the line side is also
restricted by load (secants, tangents, …), and that is already a statement about the load law. Checked numerically
(`scripts/phaseblind.py`, column `gram_qI+J`).

**Theorem V2 (order-2 rigidity; solid).** In any projective plane of order q:
(a) Σ_ℓ L_ℓ = s(q+1) and Σ_ℓ (L_ℓ)_2 = s(s−1); hence Σ_ℓ (L_ℓ − K)² = sq(1 − s/N).
(b) Singer model: Σ_{a≠0} |L̂(a)|² = N·sq(1 − s/N); torus model on generic lines: the same up to the degenerate mass
of H2(d). The total non-trivial spectral power of the load function is a function of s. The energies E_H only describe
how this fixed power is split among characters (F1 of the bridge memo).
(c) If S is a (1..C)-set then Var(L) ≤ (C − K)(K − 1) (Bhatia–Davis), i.e. sq(1 − s/N)/N ≤ (C − K)(K − 1); for C = 4 this reads
s² − (4q+5)s + 4N ≤ 0, i.e. s ∈ [2q + 5/2 − √(6q + 9/4), 2q + 5/2 + √(6q + 9/4)], so K = 2 + O(q^{−1/2}).
(d) For C = 4 the laws on {1..4} with first two factorial moments (K, m_2) form a segment that shrinks to the single
law (2/3)δ_1 + (1/3)δ_4 as (K, m_2) → (2, 4). Hence every (1..4)-set has load law within O(q^{−1/2}) of it, and
m_3/m_1³ → 1, m_4/m_1⁴ → 1/2.

*Proof.* (a) Count incident pairs and pairs of points (each pair spans one line). (b) Parseval with (a). (c) For X with
values in [1, C], E(X − 1)(C − X) ≥ 0 gives Var X ≤ (C − EX)(EX − 1); substitute (a). (d) Solving
Σ p_i = 1, Σ i p_i = 2, Σ i(i−1)p_i = 4 on {1..4} gives p_3 = 1 − 3p_4, p_2 = 3p_4 − 1, so p_4 = 1/3, p_3 = p_2 = 0,
p_1 = 2/3; the solution set depends continuously (affinely) on (m_1, m_2), and (c) gives
(m_1, m_2) = (2, 4) + O(q^{−1/2}). ∎

The (1..C) property therefore lives entirely in the factorial moments of order ≥ 3. At q = 27 the two-graph set has
the forced law up to finite size: {1: 470, 2: 27, 3: 52, 4: 208} (generic part 2/3, 1/3; Prop. 3M of the torus memo
proves this law only for invariant sets with |H| ≥ p^{3/4}).

## 3. The moment hierarchy

**Proposition 3.1 (spectral form of the moments; solid, standard).** In the Singer model,
Σ_ℓ L_ℓ^j = N^{1−j} Σ_{a_1+⋯+a_j = 0} Π_i Ŝ(a_i) conj(D̂(a_i)). So m_1, …, m_J are polynomial functions of degree ≤ J of
the spectrum Ŝ, with the fixed multipliers D̂ (|D̂(a)| = √q, a ≠ 0). In the torus model the same holds on generic lines
with Jacobi-sum multipliers (H2). Conversely, a "Fourier argument of order J" (Hölder, large-spectrum or BSG
arguments applied to these J-linear forms) uses S only through m_1..m_J. ∎

**Definition.** For a set size s let R_J(C; s) ⊂ R^{J−2} be the set of vectors (E(X)_j / m_1^j)_{3 ≤ j ≤ J} over laws
X on {1..C} with E X = s(q+1)/N and E(X)_2 = s(s−1)/N (a polytope; for J = 4 a polygon in the (u, v) plane).
A_J(C, ε) := {S : dist((m_j(S)/m_1^j)_{3≤j≤J}, R_J(C; |S|)) ≤ ε}. MNO_J(C, ε): A_J(C, ε)(p) = ∅ for all large primes p.
Clearly B_C ⊆ A_J(C, 0) ⊆ A_J(C, ε), so MNO_J(C, ε) ⇒ NO_C.

**Theorem E (exactness; solid).** Let P_C(x) = Π_{i=1}^C (x − i) if C is even and
P_C(x) = Π_{i=1}^C (x − i)·(x − C − 1/2) if C is odd. Then P_C ≥ 0 on Z≥0, and for integers x ≥ 0, P_C(x) = 0 iff
x ∈ {1..C}. Consequently:
(a) S is a (1..C)-set iff Σ_ℓ P_C(L_ℓ) = 0;
(b) A_J(C, 0) = B_C for every J ≥ 2⌈C/2⌉ and every q (prime or not).

*Proof.* At x = 0 the product is C! > 0 (C even) or (−1)^C C!·(−(C+1/2)) = C!(C + 1/2) > 0 (C odd). For integers
x ≥ C + 1 every factor is positive. On {1..C} it vanishes, and nowhere else on Z≥0. (a) is immediate. (b): P_C has
degree ≤ 2⌈C/2⌉ ≤ J, so Σ_ℓ P_C(L_ℓ) is a fixed linear combination of N m_0, …, N m_J; if these moments coincide with
those of a law Y on {1..C}, then N^{−1}Σ_ℓ P_C(L_ℓ) = E P_C(Y) = 0, and (a) applies. ∎

So for J ≥ 2⌈C/2⌉ any spectral inverse statement is NO_C written in Fourier coordinates (a reformulation). For C = 4
this already happens at J = 4.

**Order threshold j0\*(C) (computed).** `scripts/j0_lp.py`: for K on a 4000-point grid of the (1..C) window, an LP
decides whether a law on {1..C} has E X = K, E(X)_2 = K² and E(X)_j = K^j for 3 ≤ j ≤ J (asymptotic Poisson values).
j0*(C) is the least J for which this fails for every K. Output `out/j0_lp.txt`:

| C | 4 | 5 | 6 | 7 | 8–11 | 12–14 | 15–18 | 19–20 |
|---|---|---|---|---|---|---|---|---|
| j0*(C) | 4 | 4 | 4 | 4 | 6 | 8 | 10 | 12 |
| order-j0* margin (min_K max_j \|m_j/K^j − 1\|) | 0.5 | 0.083 | 0.031 | 0.0093 | 0.011, 0.0037, 0.0011, <10⁻⁴ | ≤ 6·10⁻⁴ | ≤ 10⁻⁴ | ≤ 10⁻⁴ |

(For C = 4 the window is the single point K = 2 and the grid entry "3" in the raw output is a tolerance artefact: the
unique law has m_3 = 8 = K³, m_4 = 8 ≠ 16, so j0*(4) = 4.) This agrees with the repo's even certificate orders
j0(C) = 4, 6, 8 for C ≤ 14 and shows that the odd orders 5, 7, 9 give nothing new up to C = 20. The margins at order j0*
collapse super-exponentially (this is the tolerance ξ(C) used by the chain theorem CH).

**Theorem NG1 (no-go below the threshold; solid modulo two standard steps).** Let J < j0*(C) and choose K_0 in the
window with a law on {1..C} having Poisson factorial moments up to order J. Let S be a uniformly random set of size
⌊K_0 q⌋ in PG(2,q). Then for every ε > 0, P(S ∈ A_J(C, ε)) → 1 as q → ∞. Hence MNO_J(C, ε) is false, and every
statement Q whose proof uses only m_1..m_J (equivalently, only J-linear spectral forms) and whose conclusion is false
for random sets cannot be combined with any S1 to give NO_C.

*Proof sketch.* (i) Concentration: j!·#{collinear j-subsets of S} = N m_j; its mean is N (q+1)_j(s)_j/(N)_j and its
variance is O(mean²/q) for fixed j and K (pairs of j-subsets on the same line or sharing a point); Chebyshev gives
m_j/m_1^j → 1 in probability. (ii) Continuity: the polytope of laws on {1..C} with prescribed (m_1, m_2) varies
continuously (Hausdorff) near (K_0, K_0²) because it has non-empty relative interior there (checked on the grid), so
R_J(C; s) contains points within o(1) of (1, …, 1). ∎

*Consequence for the program.* An inverse theorem that produces the torus class from bounded loads must use load
information of order at least j0*(C), which is ≥ 4 and grows (4, 6, 8, 10, 12 in the computed range, roughly C/2 + 2).
In Gowers-norm language the needed "arithmetic regularity" is of unbounded complexity as C → ∞. This is consistent with
Theorem B (which works with all j ≤ t) and is the precise sense in which bounded-order Fourier analysis (U², or any
fixed U^k) cannot reach c(PG(2,p)) → ∞.

**Theorem S (the middle range; solid (logic) + computed).** For j0*(C) ≤ J < 2⌈C/2⌉ let σ_0(C,J) (resp. σ_+(C,J)) be
the largest mass at 0 (resp. on [C+1, M]) of a law on {0..M} whose factorial moments up to order J coincide with those
of some law on {1..C} with the same (K, K²), maximised over K in the window. Then every S ∈ A_J(C, 0) has at most
(σ_0 + σ_+ + o(1))N lines with load outside [1, C], and
  Empty{S : at most σN lines have load ∉ [1, C]} (σ = σ_0 + σ_+) ⇒ MNO_J(C, 0) ⇒ NO_C.
LP values (`scripts/relax_lp.py`, `out/relax_lp.txt`, M = 30, 240-point K-grid):

| (C, J) | (5,4) | (5,5) | (6,4) | (6,5) | (7,4) | (7,5) | (7,6) | (7,7) | (8,6) |
|---|---|---|---|---|---|---|---|---|---|
| σ_0 | 0.031 | 0.028 | 0.100 | 0.088 | 0.128 | 0.117 | 0.012 | 0.010 | 0.029 |
| σ_+ | 0.031 | — | 0.087 | — | 0.137 | — | 0.012 | — | 0.027 |

At J = 2⌈C/2⌉ the LP returns 0, as Theorem E requires. (The cut-off M = 30 is harmless in practice: one line of load
≥ 31 contributes ≥ 31⁴/N to m_4, i.e. ≫ the window of R_4 for q ≤ 10⁵; it is not a proof for all q, hence
"computed".)

**The candidate inverse statement Q_J(C) (solid (logic)).** For j0*(C) ≤ J < 2⌈C/2⌉:
  Q_J(C): for p ≥ p0, every S ∈ A_J(C, ε) is invariant under some H in the S1 window (exact form), or δp-close to such
  an invariant set (robust form), or has E_H(S) ≥ η for such an H (1% form).
- Exact form: the partner is Theorem B♭ (window-invariant sets have generic-line moments M_j = μ^j(1 + O(p^{−ε}))
  for j ≤ t, and the certificate puts R_J(C) at distance ≥ ξ_J(C) from (1, …, 1)). By M2, Q_J^{ex}(C) ⟺ MNO_J(C, ε)
  for ε < ξ_J(C)/2. This is solid on generic lines; the O(p) lines through the vertices of the triangle contribute
  O((max load)^j/p) to m_j, and bounding that for sets of A_J (which carry no cap) needs the window inequality —
  **sketch**, not written out.
- Robust form: the same with R*; the perturbation of δp points moves m_j/m_1^j by O(δ·C^{j−1}/K^j) only if the loads
  of S are bounded, which A_J does not guarantee; so the robust partner on A_J is a **sketch**.
- 1% form: the partner is S1% of the bridge memo, **open**.
- Relation to NO_C: MNO_J(C) ⇒ NO_C; the converse is not known for J < 2⌈C/2⌉. Q_J is thus "not provably equivalent
  to NO_C", but, like every bridge with a proved partner, it is a nonexistence statement: by Theorem S it lies
  between NO_C and a few-bad-lines statement.

This is the answer to the brief inside the spectral family: the only inverse statements with a K-conclusion that are
not reformulations of NO_C are the middle-range Q_J(C), and they are the moment-relaxation nonexistence statements
MNO_J(C). The middle range is empty for C = 4 (j0* = 4 = 2⌈4/2⌉), is {4, 5} for C = 5, 6 and {4, …, 7} for C = 7, 8.

## 4. Data on the middle range: Q_4(6), Q_4(7) are false at p ≤ 101

`scripts/run_random.py moment` (annealer `scripts/anneal.c`, swap moves at fixed size, objective = Euclidean distance
of (u, v) = (m_3/m_1³, m_4/m_1⁴) to the exact polygon R_4(C; s); s chosen to minimise the distance from the
random-set expectation). Two seeds per (q, C), 2·10⁷ swaps. Output `out/moment_relaxation.tsv` (columns as in the
header of `run_random.py`; the last four are #overloaded lines, ρ_3, ρ_4, final distance).

| q | C | s | final distance | skew lines | max load | overloaded lines | ρ_3 | ρ_4 | torus ratioF / ex / Singer max |
|---|---|---|---|---|---|---|---|---|---|
| 13 | 5 | 34 | 0, 0 | 4, 3 | 6 | 1, 2 | 0.98 | 0.80–0.83 | 2.6–2.8 / 2.2–2.5 / — |
| 31 | 5 | 78 | 0, 1.5·10⁻⁴ | 19, 22 | 6 | 6, 3 | 0.98 | 0.74 | 2.5–2.6 / 2.0 / 2.4 |
| 43 | 5 | 107 | 7.2·10⁻³, 7.4·10⁻³ | 59, 63 | 6 | 17, 15 | 0.97 | 0.73 | random level |
| 61 | 5 | 148 | 1.6·10⁻², 1.8·10⁻² | 171, 180 | 6 | 46, 50 | 0.97 | 0.74 | random level |
| 83 | 5 | 199 | 2.4·10⁻², 2.5·10⁻² | 394, 408 | 6 | 109, 112 | 0.96 | 0.74 | random level |
| 101 | 5 | 241 | 2.8·10⁻², 2.9·10⁻² | 639, 666 | 6–7 | 187, 177 | 0.96 | 0.75 | random level |
| 13, 23, 31, 43, 61, 83, 101 | 6 | 39, 68, 91, 125, 175, 234, 283 | **0 at every q, both seeds** | 5–6, 14–15, 20–28, 44–53, 99–107, 201–207, 302–315 (≤ 3.1% of lines) | 6–8 | 0–1, 7, 11–13, 20–32, 45–47, 72–79, 108–111 | 0.96–1.00 | 0.82–0.92 | ratioF 2.2–3.9, ex 1.46–2.05, maxS 1.9–3.9 |
| 13, 23, 31, 43, 61, 83, 101 | 7 | 34, 65, 94, 132, 186, 253, 307 | **0 at every q, both seeds** | 9–11, 25–27, 36–42, 71–76, 146–166, 273–297, 441–463 (≤ 4.5%) | 6–10 | 0–96 | 0.98–1.03 | 0.86–1.11 | ratioF 2.2–3.8, ex 1.49–1.99, maxS 2.0–3.3 |
| 9 | 4 | 19 | 0 | **0** | 4 | 0 | 1.01 | 0.58 | the annealer finds a genuine (1..4)-set, as Theorem E predicts (A_4(4,0) = B_4) |
| 9 | 5, 6 | 25 | 0 | 1, 1–3 | 5–7 | 0–1 | 0.97–1.03 | 0.79–1.12 | random level |
| 27 | 4 | 49 | 9.5·10⁻² | 63 | 5 | 15–16 | 1.05 | 0.75–0.77 | (the true (1..4)-set S_3 is not found) |
| 27 | 5 | 68 | 0 | 13–15 | 6 | 2–6 | 0.98 | 0.75 | random level |
| 27 | 6 | 80 | 0 | 19–20 | 7–8 | 9 | 0.98–0.99 | 0.86–0.90 | random level |

"Random level": torus max-coefficient ratio 2.2–3.9 and best subgroup-energy excess 1.5–2.0 (size-matched random
sets: 2.2–3.1 and 1.5–2.3), Singer max-coefficient ratio 2.3–3.0, no frame among 21 with E_H above the random level.

Reading.
- **Refuted at p ≤ 101 (data):** MNO_4(6, 0) and MNO_4(7, 0), hence Q_4(6), Q_4(7) in all three forms. The sets that
  reach R_4 exactly have a positive fraction of skew lines (up to 3.1%), overloaded lines, and random-level spectra in
  every frame tested. They realise the collinear-4-tuple deficit that the certificate demands (ρ_4 = 0.82–0.92 at
  C = 6), without any torus, Singer or additive structure. So a deficit of collinear 4-tuples (the spectral content of
  the certificate at order 4) does **not** imply structure, at least up to p = 101. Heuristic: the same for all p,
  since the skew fraction needed stays well inside the LP slack (C = 6: 3.8% at p = 13, 3.0% at p = 101, LP slack 10%;
  C = 7: ≤ 4.5%, slack 12.8%).
- Caveat: for C = 7 and p ≤ 31 a uniformly random set already lies in R_4(7) at finite size (d0 = 0 in the tag), the
  finite-q effect m_j/m_1^j = 1 − O(1/q + 1/s); the statement is asymptotic, and the p ≥ 43 rows are the relevant ones.
- **C = 5:** the relaxation is nearly exact (σ_0 + σ_+ = 6%), and the annealer reaches it only at p ≤ 31 (where
  (1..5)-sets exist: c(p) = 5 for p ≤ 43 in the repo). For p ≥ 43 it stalls at a distance that grows with p
  (0.007 → 0.029) with ρ_4 ≈ 0.74 but ρ_3 ≈ 0.96 too small: it cannot keep the collinear triples at the random level
  while removing 26% of the collinear 4-tuples. MNO_4(5) is therefore **open and plausible**, a moment version of NO_5
  that is weaker than "no set with ≤ 6% bad lines". It is the only non-reformulated, not-refuted spectral inverse
  statement found; it has no mechanism and is, like NO_5, a nonexistence statement.
- At q = 27, C = 4 the annealer stalls far from R_4(4) (which by Theorem E equals B_4); the true (1..4)-sets there are
  the structured two-graph sets, invisible to unstructured local search (as in the bridge deepen2 data).

## 5. Fourier L∞, phase-blind bounds and BSG

**Proposition F(a) (Parseval floor; solid).** For every m-subset of T ≅ Z_n²,
max_{χ≠1} |f̂(χ)| ≥ √((n²m − m²)/(n² − 1)). *Proof.* Σ_{χ≠1}|f̂(χ)|² = n²m − m². ∎
So any spectral conclusion of the form "some non-trivial coefficient is ≥ c√p" (for c below √K) holds for every set of
size Kp and gives no structure. To land in K one needs a coefficient (or an H-energy) of order |S_T|, i.e. √p larger.

**What the moment certificate yields through the triangle inequality (computed).** In the Singer model the centred cubic
form Σ_ℓ (L_ℓ − K)³ = N^{−2} Σ_{a+b+c=0, abc≠0} L̂(a)L̂(b)L̂(c) is exact; the phase-blind bound replaces each term by
q^{3/2}|Ŝ(a)Ŝ(b)Ŝ(c)|. `scripts/phaseblind.py`, `out/phaseblind.txt`: the bound overshoots the true value by a factor
that grows roughly linearly in q (10–16 at q = 9..13, 110–140 at q = 59..101) for witnesses, random sets and the
q = 27 two-graph set alike (table in §7.3). A deviation of
size ξ·N·K^j can therefore never be converted into a large Fourier coefficient by modulus-only arguments; the
cancellation in the Jacobi / Gauss-sum phases is essential at every density. This is the Singer-model counterpart of
Proposition L of the torus deepen2 (sharpness of the triangle inequality for thin profiles).

**BSG / arithmetic regularity (data + logic).** A BSG step needs multiplicative energy E_×(S_T) = Σ_g |S_T ∩ gS_T|² ≥
η|S_T|³ with η fixed; its output (via Green–Ruzsa in Z_n²) is a dense piece in a coset progression H·P of bounded rank,
which is in K only when P is trivial and H is in the window, and even then only a 1% piece, whose partner S1% is open.
Data: E_×/|S_T|³ for the non-invariant witnesses equals the random level |S_T|/n² + 2/|S_T| (ratio 0.95–1.0 median,
§7); invariant constructions reach 0.1–0.6 at bounded |H|; the q = 27 two-graph set reaches **1.0**. So at primes the
BSG input is absent in every frame tested, while at q = 27 it is maximal.

## 6. How this plugs into the chain, and where q = 27 stops it

Chain (W59 synthesis §1): S2 conjecture (bounded loads ⇒ close to H-invariant, H ∈ K) + S1 class (R*/B♭) ⇒ NO.
- Spectral S2 candidates: Q_J(C) above (hypothesis A_J(C) ⊇ B_C). With the proved partner Q_J ⟺ MNO_J(C).
  - J < j0*(C): false (NG1).
  - j0* ≤ J < 2⌈C/2⌉: for C = 6, 7 false at p ≤ 101 (D4); for C = 5, open (MNO_4(5)), sandwiched by Theorem S.
  - J ≥ 2⌈C/2⌉: reformulation of NO_C (E).
- S1 input used: Theorem B♭ and the certificate (exact form); R* (robust form, sketch on A_J); S1% (1% form, open).
- **q = 27 (c = 4).** Every moment statement behaves at q = 27 as at a prime: the two-graph set S_3 lies in
  B_4 = A_4(4, 0) and has the forced law (u, v) = (0.879, 0.414) at finite size (limit (1, 1/2)). The spectral
  conclusion holds there in the strongest possible form (E_H = 1 for H = H_{1,3} of order 26, multiplicative energy 1,
  12 torus coefficients equal to |S_T|). The step that fails is **S1**: Theorem B♭ (moments of invariant sets ≈ μ^j)
  needs the tame monodromy of Lemma M1 (char > t), and H_{1,3} has width 3 = char; indeed M_4/μ⁴ = 0.46 for this
  invariant set (torus deepen2, item Q). So the q = 27 example satisfies the spectral S2 conclusion but escapes S1 —
  the opposite of the prime case, where the witnesses escape the S2 conclusion (random-level spectra).
- At q = 9 the same: S_3 (18 points, cap 4) has E_H = 1 for |H| = 8, multiplicative energy 0.75.

## 7. Numerics

**7.1 Repo witnesses** (`scripts/run_witnesses.py`, `out/witness_spectral.tsv`). All coordinate files under the
witness directories of the repo with p prime ≤ 101 that parse and are blocking: 556 distinct sets (p = 5..101;
180 at p = 13, 119 at p = 17, 86 at p = 19, 43 at p = 23, 1–18 at each larger prime), each with a size-matched uniformly
random set, plus the two-graph sets at q = 9, 27. Per set and per frame (the coordinate frame and 20 random frames):
ratioF = max_{χ≠1}|f̂(χ)| / (Parseval rms); ex = max over all cyclic subgroups H of T with |H| ≥ 3 of
(E_H − |S_T|/n²)|H| (≈ 1 for random sets before maximisation); Ebig = max E_H over |H| ≥ √n; mE = E_×/|S_T|³;
maxS = Singer max coefficient / rms; sing_ex = best Singer-subgroup energy excess; A = additive max coefficient /
rms. Medians by p (witness | random):

| p | #wit | ratioF | ex | Ebig | maxS | mE/rand | ρ_3 | ρ_4 | random: ratioF, ex, Ebig, ρ_4 |
|---|---|---|---|---|---|---|---|---|---|
| 13 | 180 | 2.42 | 1.96 | 0.53 | 2.16 | 0.93 | 1.00 | 0.83 | 2.49, 2.01, 0.54, 0.99 |
| 17 | 119 | 2.49 | 1.95 | 0.42 | 2.35 | 0.94 | 1.00 | 0.80 | 2.55, 1.99, 0.42, 0.96 |
| 19 | 86 | 2.56 | 1.97 | 0.33 | 2.40 | 0.94 | 1.00 | 0.78 | 2.51, 1.97, 0.33, 0.98 |
| 23 | 43 | 2.98 | 2.21 | 0.23 | 2.52 | 1.00 | 0.99 | 0.75 | 2.54, 1.89, 0.23, 0.98 |
| 29 | 17 | 3.62 | 2.18 | 0.29 | 2.56 | 1.34 | 1.07 | 1.05 | 2.60, 1.87, 0.26, 0.98 |
| 31 | 18 | 2.82 | 1.91 | 0.29 | 2.52 | 0.97 | 1.06 | 1.03 | 2.61, 1.81, 0.29, 0.98 |
| 37 | 18 | 2.92 | 1.82 | 0.25 | 2.52 | 0.98 | 1.02 | 0.90 | 2.64, 1.81, 0.25, 1.01 |
| 41 | 13 | 2.95 | 1.67 | 0.21 | 2.63 | 0.98 | 0.99 | 0.84 | 2.68, 1.69, 0.20, 0.96 |
| 43 | 8 | 5.78 | 6.67 | 1.00 | 2.81 | 2.00 | 0.98 | 0.81 | 2.80, 1.74, 0.24, 0.99 |
| 47–101 | 1–7 each | 2.6–5.6 | 1.6–4.7 | 0.08–0.30 | 2.7–3.3 | 0.98–2.1 | 0.91–1.07 | 0.65–1.12 | 2.7–3.1, 1.5–1.7, 0.07–0.16, 0.98–1.04 |
| 9 (S_3) | 1 | 4.23 | 6.0 (\|H\| = 8) | 1.00 | 2.08 | 2.00 | 1.09 | 0.73 | 2.15, 1.68, 0.48, 1.05 |
| 27 (S_3, S_9) | 2 | 7.50 | 24.0 (\|H\| = 26) | 1.00 | 2.69–2.85 | 8.67 | 1.03 | 0.58 | 2.77, 1.86, 0.18, 1.02 |

Individual sets (selection; full list in the tsv):
- The asymmetric witnesses of wave 52 (p = 59, 71, 73; cap 7, trivial stabiliser): ratioF 2.5–3.4, ex 1.47–1.74,
  Ebig at the random value (0.100 at |H| = 29 for p = 59, random 0.096; 0.15–0.16 at |H| = 10 for p = 71, random
  0.15), mE/rand ≈ 1.0, Singer maxS 2.6–3.3: **indistinguishable from random sets in every spectral quantity**, while
  ρ_4 = 0.85–0.87 and the loads are capped.
- Group-orbit witnesses show E_H = 1 at the orbit group, which has bounded order or is a width-r subgroup:
  torus_p*_r* (W9, H of order p − 1, width r = 2, 3, 8, 11: ex = |H| − 2 exactly), F21 sets (|H| = 7), Klein / Hesse
  (|H| = 7, 9), p53_K6_mm_4 (E_H = 1 at |H| = 52, mE = 1). These are bounded-index / bounded-width orbit unions, i.e.
  AGY-type or invariant constructions, not evidence for an inverse theorem.
- The sweep witnesses p = 83, 89, 97, 101 (cap 7): ex 1.6–3.8, Ebig 0.08–0.31 at |H| = 10–41.

Additive spectrum (affine charts of the same frames): witness/random max-coefficient ratios 2.7 / 2.85 (median),
max 4.0 / 4.05. The additive Fourier transform detects lines (a line has an additive coefficient of full size) and
nothing else relevant here; it is flat on torus orbits (Weil), as expected.

**7.2 Annealed random (1..C)-sets** (`scripts/run_random.py cap`, `out/random_capsets.tsv`; single-flip annealing of
#skew + #excess from a random start, 4·10⁷ flips, three seeds; these are the "random (1..C)-sets" of the brief).
All 33 runs at primes succeeded; q = 27 failed at C = 4 and 5 (final objective 24 and 8–13), as in the repo.

| q | C | sizes | ratioF | ex (\|H\|) | Ebig (\|H\|; random level) | ρ_3 | ρ_4 |
|---|---|---|---|---|---|---|---|
| 13 | 6 | 46–50 | 2.2–2.6 | 1.8–2.0 | 0.58–0.64 (3) | 0.96–0.97 | 0.81–0.83 |
| 17 | 6 | 57–58 | 2.0–2.7 | 1.5–1.8 | 0.44–0.47 (4) | 0.96–0.98 | 0.80–0.84 |
| 23 | 6 | 74–78 | 2.3–3.1 | 1.7–1.9 | 0.24–0.26 (11) | 0.96–0.99 | 0.79–0.86 |
| 31 | 7 | 113–119 | 2.3–3.2 | 1.6–1.7 | 0.31–0.34 (5) | 0.97–0.98 | 0.85–0.87 |
| 43 | 7 | 156–163 | 2.7–2.9 | 1.7–2.0 | 0.25–0.28 (6) | 0.96–0.98 | 0.82–0.86 |
| 53 | 7 | 189–193 | 2.6–3.2 | 1.6 | 0.15–0.16 (13; 0.14) | 0.97–0.98 | 0.85 |
| 61 | 8 | 254–257 | 2.7–3.3 | 1.5–1.7 | 0.17–0.18 (10; 0.17) | 0.98 | 0.89 |
| 73 | 8 | 299–306 | 2.7–3.0 | 1.5–1.6 | 0.18–0.19 (8; 0.18) | 0.98 | 0.88–0.89 |
| 83 | 8 | 333–343 | 2.8–3.1 | 1.5–1.6 | 0.077–0.078 (41; 0.074) | 0.98 | 0.88–0.90 |
| 101 | 8 | 401–410 | 2.8–3.0 | 1.5–1.6 | 0.14–0.15 (10; 0.14) | 0.98 | 0.88–0.90 |
| 9 | 4 | 23 | 1.9–2.5 | 1.8–2.5 | 0.50–0.58 (4) | 0.94 | **0.55** |
| 9 | 5 | 26–29 | 2.3–2.6 | 1.7–2.0 | 0.61–0.63 (4) | 0.94–1.00 | 0.71–0.89 |

Every annealed (1..C)-set at a prime is at the random level in every spectral quantity (compare the random columns
of §7.1), with a 10–20% deficit of collinear 4-tuples (ρ_4 = 0.79–0.90) and ρ_3 ≈ 0.96–0.98. At q = 9, C = 4 the
annealed sets have ρ_4 = 0.55, the forced law of Theorem V2(d) at finite size, and also random-level spectra: so even
at q = 9 a (1..4)-set need not carry torus structure (the structured S_3 is one of several).

**7.3 Phase-blind overshoot** (`scripts/phaseblind.py`, `out/phaseblind.txt`). Exact cubic load form Σ_ℓ(L_ℓ − K)³
(the Fourier side agrees to the printed precision) and the phase-blind bound B_3:

| set | q | s | Σ(L−K)³ | B_3 | overshoot B_3/\|Σ(L−K)³\| |
|---|---|---|---|---|---|
| S_3 two-graph | 9 | 18 | 102.6 | 1041 | 10.1 |
| random | 9 | 22 | 101.3 | 1321 | 13.0 |
| random | 13 | 32 | 288.1 | 4580 | 15.9 |
| S_3 two-graph | 27 | 54 | 1256.7 | 3.45·10⁴ | 27.5 |
| random | 27 | 68 | 1261.7 | 4.73·10⁴ | 37.5 |
| p31_K5_singer_3_1 | 31 | 75 | 2189.7 | 7.06·10⁴ | 32.2 |
| random | 31 | 78 | 1562.5 | 7.09·10⁴ | 45.4 |
| p59_C7_f1_r0 (asymmetric) | 59 | 208 | 7089 | 8.48·10⁵ | 119.6 |
| random | 59 | 148 | 7555 | 5.29·10⁵ | 70.0 |
| p71_C7_f1_r0 (asymmetric) | 71 | 249 | 10733 | 1.53·10⁶ | 142.5 |
| random | 71 | 178 | 10983 | 9.41·10⁵ | 85.7 |
| p101_K7 | 101 | 327 | 36169 | 3.96·10⁶ | 109.5 |
| random | 101 | 252 | 23728 | 2.71·10⁶ | 114.2 |

The overshoot grows roughly linearly in q (≈ 1–2·q) for structured, witness and random sets alike: the triangle
inequality on the Singer spectrum loses a factor ≍ q at the density K/q, so no constant-factor deviation of a load
moment can be turned into a large Fourier coefficient by modulus-only means. All 13 sets also pass the Gram check
A_S A_S^T = qI + J (Theorem R).

## 8. Assessment

- **Proved:** R, V2 (order ≤ 2 is blind), E (order ≥ 2⌈C/2⌉ is NO_C verbatim), F(a); the logic of S and Q_J.
- **Computed:** j0*(C) for C ≤ 20 and the middle-range looseness σ_0, σ_+.
- **Sketch:** NG1 (random sets satisfy low-order relaxations).
- **Refuted at p ≤ 101 (data):** the order-4 inverse statements Q_4(6), Q_4(7) in exact, robust and 1% forms.
- **Open:** MNO_4(5) (equivalently Q_4(5) with the proved partner), MNO_J(C) in the middle range for C ≥ 8.
- **No mechanism** for "bounded loads ⇒ torus structure": at primes the non-invariant witnesses have random-level
  torus, Singer and additive spectra, random-level multiplicative energy and random-level subgroup energies, and differ
  from random sets only in the 4-point collinearity deficit — which moment-annealed sets also have, without structure.
- Estimates: route to proof about 1% (unchanged); the exactness/threshold picture (R, V2, E, NG1, S) is a clean
  "barrier" paragraph for a barriers note (about 30% useful as such), not a result about c(PG(2,p)).

## AGY check (for novelty_log.md)

- Source: Asgarli, Ghioca, Yip, *Blocking sets from a union of plane curves*, arXiv:2510.15332 (v2), Des. Codes
  Cryptogr. 94 (2026), Paper 217. Not re-downloaded here; statements as recorded in the bridge and torus second rounds
  (re-read there on 2026-12-13): Thm 1.2 (q odd, < c₀ log q conics never block), Thm 1.3 (char p > d: ℓ(q) → ∞),
  Thm 3.1 (bounded total degree, reflexive components of degree ≥ 2: not blocking for q large; positive skew fraction
  from the proof, via Entin's Chebotarev), Thm 1.4 (≈ c_d log q curves of degree d do block).
- Overlap: none of the statements here is about unions of boundedly many bounded-degree curves. R, V2, E, F(a) hold for
  all point sets in any plane of order q. NG1, S, Q_J and MNO_J concern arbitrary sets with prescribed load moments.
  The conclusion class of Q_J is the S1 window class (split-torus subgroups with index e or width t unbounded,
  t^{j0}e^{j0−1} ≤ p^{1/2−ε}); with e and t bounded it would be AGY's class (≤ Ce + 3 curves of degree t), which is
  not claimed.
- The one place where AGY's mechanism is visible: Entin's equidistribution (proof of AGY Thm 3.1) is what makes a
  union of independent bounded-degree curves have Poisson-like factorial moments up to its degree; this is the AGY
  analogue of NG1 (such unions are "random-like" at low order), and is not re-proved here.
- Novelty wording: the exactness polynomial P_C (Theorem E), the order threshold table j0*(C) for C ≤ 20 with odd
  orders, the middle-range sandwich (Theorem S) and the moment-relaxation statements MNO_J are **not found in the repo /
  literature read**; R is classical (one line); V2(a)–(c) is standard (Bhatia–Davis); the C = 4 law for general sets
  is elementary and may duplicate a repo remark (Prop. 3M proves it for invariant sets).
- Required citation in any write-up: AGY, with the sentence "all statements here concern arbitrary point sets or the
  window torus class with index or width unbounded, and are asymptotic in p prime; bounded e and t is AGY's class".

## TRIED_LOG entry (draft)

### W60-inverse-spectral — Spectral/combinatorial inverse statements: order hierarchy, exactness, moment relaxations
- **Wave / dir:** wave 60, `notes/research/2026-12-13_wave60_inverse_spectral/` (memo.md; scripts/, out/)
- **Idea:** find a spectral inverse statement Q(C) (Fourier on F_p², torus, Singer; H1/H2 Jacobi transfer; incidence
  spectra; BSG/regularity) with conclusion in the window torus class, not equivalent to NO_C.
- **Result:** (i) incidence spectra restricted to S are rigid (A_S A_S^T = qI + J) and all order-2 spectral data are
  fixed by |S| (solid): no information. (ii) Order-J spectral arguments see only the load moments m_1..m_J; the
  (1..C) property is exactly an order-2⌈C/2⌉ identity Σ P_C(L) = 0 (solid), so at that order every Q is NO_C.
  (iii) Below j0*(C) (4,4,4,4,6,…,12 for C = 4..20, LP) random sets satisfy the relaxation (sketch): no-go for
  bounded-order Fourier methods. (iv) In the middle range the relaxation MNO_J(C) is sandwiched between NO_C and a
  few-bad-lines statement (σ = 6% for (5,4), 19% for (6,4), 27% for (7,4)); annealing refutes MNO_4(6), MNO_4(7) at
  every p ≤ 101 with random-spectrum sets; MNO_4(5) open. (v) 556 repo witnesses (p ≤ 101): non-invariant witnesses
  are at the random level in every spectral quantity measured and differ from random sets only by a 13–20% deficit of
  collinear 4-tuples; q = 27 two-graph set: E_H = 1 (|H| = 26), multiplicative energy 1.
- **Status:** no route to proof; R, V2, E solid; NG1 sketch; Q_4(6), Q_4(7) refuted at p ≤ 101 (data); MNO_4(5)
  open. Cites AGY (no overlap: arbitrary sets / unbounded index or width).
- **q = 27:** spectral S2 conclusion holds maximally; S1 (Theorem B♭, char > t) fails for width 3 = char.
- **Do not retry:** U²/large-spectrum/BSG inverse steps from bounded loads (Parseval floor; non-invariant witnesses
  have random-level spectra and energies); incidence-eigenvalue arguments restricted to S (rigid); order-4 moment
  relaxations for C ≥ 6.
