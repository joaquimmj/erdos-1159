# Review of deepen.md (W30-sumproduct-deepen)

Date: 2026-12-12. Reviewer scripts were written from scratch and run in a scratch directory; they are not
part of the lead. They use their own GF(p^k) arithmetic, their own plane, their own affine charts (a
different chart matrix from `dq_plane.energy_affine`), their own random seeds and their own CP-SAT models.

## Verdict per claim

| # | Claim | Verdict |
|---|---|---|
| 1 | Theorem F-explicit (Sanders + Ruzsa covering + Tao–Vu properness): \|A\| ≤ x₀(C f)^d = exp(O(log^b K (1+log C))) | **Confirmed, solid modulo constants.** Two small fixes below (E1, E2). |
| 2 | Energy corollary E₊ ≤ N³exp(−c(log N/(1+log C))^{1/b}); κ_C(p) ≥ exp(c(log p)^{1/b}) | **Confirmed**, but the characteristic-hypothesis sentence is garbled (E3). The conclusion holds by a case split. |
| 3 | Green–Ruzsa alone gives κ_C(p) ≥ (log p)^c | Confirmed (Φ = exp(K^{8+o(1)}), so K ≥ (log N)^{1/8−o(1)}). |
| 4 | Prop Q: generic box projections have ≤ C per line and E = ((2C³+C)/3)^d; δ*_C = 0.415/0.320/0.270/0.240 | **Confirmed.** Formula re-derived. Reproduced independently at p = 1000003 for (C,d) = (5,3), (3,5), (2,8), and also (6,3) (δ*_6 = 0.219). There is one proof slip (E4). |
| 5 | F-quant not proved; Rudnev route gives only C^{O(1)}N³ | Agreed (heuristic, as labelled). The GGMT PFR results cover bounded torsion and torsion-free groups, not F_p² with p → ∞. |
| 6 | Prop K(a) lower bound max(2N²−N, N⁴/q² + N²(1−N/q²)²/(1−q⁻²)) | **Confirmed.** Note that it holds for *every* N-subset of F_q² (pure Parseval), not only for (1..C)-sets. It was asserted at every line in the reviewer's runs. |
| 7 | Prop K(b–d) and kill criterion 2; numbers 8 / 229 / 6600 | **Confirmed.** Arithmetic re-done: N^{0.73}/6 = 8.03, 229.6 and 6.6·10³ for N = 202, 2·10⁴, 2·10⁶. |
| 8 | Measured energies table (§4.2) | **Reproduced exactly** (see below). |
| 9 | Test (ii): H = {(x,x³)} ⊂ F₂₇² breaks exactly step (i) | **Confirmed.** Reproduced: H+H = H, max load 3, E = 27³. The two-graph set has 54 points with loads 1..4 under both completions, and e(z=0) = e_max = 0.2917. Baer PG(2,3) ⊂ PG(2,9) has loads 1..4 and e = 1. "3 ≤ 3" is an illustration with x₀ = 1 and f = 1, not the literal f(1); this is harmless. |
| 10 | Test (iii): 54 classes, 38 INFEASIBLE (3 trivially), 16 UNKNOWN, no cap-4 set | Counts are internally consistent (21/19/14; 18+13+7 = 38; 3+6+7 = 16). The trivial-infeasibility argument for perspectivities of order > 4 was re-derived. Independent CP-SAT spot checks at q = 25 agree (see below). Label "data, undecided" is correct. |
| 11 | §6.2 heuristics (Baer and unital have 6-secants at q = 25; a coset of an additive subgroup forces a p-secant) | Confirmed (elementary). |

## Independent reproductions

* **Energies, all lines, independent code.**
  * q = 25, Singer-7 set: 63 points, loads 1..5, e_max = 0.12567, E/N² = 7.791, random level 8.150, lower bound 6.963. Ten fresh random samples gave 0.12893–0.13121, so the set is below all of them.
  * q = 49, Singer-19 set: 152 points, loads 1..6, e_max = 0.07469, E/N² = 11.278, random level 11.496, lower bound 10.375. Five fresh random samples gave 0.07552–0.07633, so the set is below all of them.
* **Prop Q.** Energy equals the formula exactly, and the max load equals C, at p = 1000003. At p = 10007 with (C,d) = (2,6), one draw had a 4-point line. That is consistent with the proposition, whose probability bound 3C^{3d}/p is vacuous at that p. The lead's runs at p = 10⁹+7 are inside the valid range.
* **CP-SAT cap 4 at q = 25, own model.** The following classes are INFEASIBLE:
  * torus 13 (51 orbits, 0.0 s)
  * torus 26 (27 orbits, 0.0 s)
  * diag(1,ζ,ζ³) with ζ of order 8 (87 orbits, 4.4 s)
  * PSL(2,5) acting on the conic XZ = Y² (19 orbits, 0.0 s; conic invariance checked)

  Controls: the same PSL(2,5) class is OPTIMAL at C = 6 and at C = 7, so the model is not vacuous.
* **q = 9, 27 counterexample search.** All characteristic-3 claims reproduce. Nothing found contradicts a claim of the lead.

## Errata (non-blocking; apply at commit together with the 9 memo errata)

* **E1 (§2, |Q| bound).** "|Q| ≤ 2^d|M|" needs M to be proper. Sanders' abstract does not say "proper". Use |Q| = |M−M| ≤ |4A−4A| ≤ K⁸|A| (Plünnecke) instead. Then f(K) = x₀λ(d)K⁸, and nothing else changes.
* **E2 (§2, TV).** λ(d) = exp(O(d³ log d)) is a safe overestimate; the recalled Tao–Vu bound is d^{O(d²)}. Keep the label "constants recalled". Only "λ depends on d alone" is used.
* **E3 (§2, Corollary).** Replace "p > C·f(K′) … is then implied by p ≥ N^{1/2} ≥ p^{1/2}" with a case split:
  * If p ≤ C f(K′), then log K ≥ c(log(p/C))^{1/(3a+1+ε)} ≥ c′(log N)^{1/b}, because N ≤ Cp + C.
  * Otherwise, Theorem F applies.

  The conclusion is unchanged.
* **E4 (§3.2, Prop Q proof).** The Freiman-isomorphism failure event is Σε_iv_i = 0 with ε ∈ {−2(C−1)..2(C−1)}^d∖0, not {−2..2}^d. Its probability is ≤ (4C−3)^d/p², which is still negligible when C^{3d} < p.
* **E5 (§4.1, framing; recommended).** State that (a) is a universal Parseval bound for any N-set. The barrier is then cleaner: an energy upper bound proved from "≤ C per line" alone is satisfied by every actual ≤C-per-line set of size N (for example, unions of ⌊C/2⌋ translated parabolas give K = ⌊C/2⌋), so it can never fall below (a). An energy route can contradict only if its upper bound uses the blocking condition (≥ 1 per line). Such a bound would itself be a direct non-existence proof, and nothing in the lead supplies one. This is what "Barrier F-energy" should record.

## Overall

Every load-bearing claim checks out: Theorem F-explicit, Prop Q, Prop K, the energy table, test (ii) and the cap-4 counts. The kill criterion holds, and it holds for an even simpler reason than the lead gives (E5). Theorem F is correct, but it only says that a (1..C)-set in large characteristic is additively unstructured, which the data already show. It cannot produce a contradiction. The F-quant question and the "char > C versus q prime" question remain open, but neither of them would revive this as a route. Filing it as "Barrier F-energy" is correct.

SURVIVES AS ROUTE TO PROOF: no — any energy upper bound proved from "≤ C per line" (Theorem F, explicit or power-saving) is satisfied by actual sets and lies above the universal Parseval lower bound (1+K²)N² at the window centre. Only a super-random lower bound, or an upper bound that uses the blocking condition, could contradict, and all measured sets (q = 25 and 49 reproduced independently) are at or below the random level.
