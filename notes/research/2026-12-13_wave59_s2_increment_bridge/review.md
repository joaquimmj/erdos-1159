# Adversarial review of W59-S2-bridge (memo.md)

Reviewer, 13 December 2026. Independent code in `review_scripts/` (own GF(p^k) and PG(2,q) code, not the lead's
helpers): `h1.py` (H1, Cor B), `q9.py` (q = 9 Singer cosets), `q27.py` (q = 27 two-graph set), `rb243.py` (char-3
test of RB). Compute: about 6 CPU-min, one core, nice 19. AGY = Asgarli–Ghioca–Yip, arXiv:2510.15332
(Des. Codes Cryptogr. 94 (2026) 217). Every write-up must cite it.

## AGY check

- Abstract page re-downloaded on 2026-12-13. It lists v1 and v2, and there is no v3.
- The v2 HTML was re-downloaded and Thms 1.2, 1.3, 1.4, 3.1 and Remark 3.3 were read verbatim. They agree with the memo §1.
  - Small correction: Thm 1.3 is stated for d ≥ 3 (degrees in {2..d}, char p > d).
- Text search of v2:
  - 0 hits each: Singer, torus, cyclic, subgroup, invariant, Jacobi, Fourier, incidence, periodic, automorph, collineation.
  - "orbit" (4 hits) means Frobenius orbits.
  - "symmetr" (1 hit) is the symmetric group S_d.
  - "random" (6 hits) concerns the randomised proof of Thm 1.4.
- Nothing of AGY is re-proved. AGY enter only through the bounded-t branch of Strategy 1, with p > d.

## Per-claim verdicts

| # | claim | verdict | notes |
|---|---|---|---|
| H1 | Singer transfer identity Σ(L − P_H L)² = q\|S\|(1 − E_H) | **CONFIRMED** | Re-derived (convolution, \|D̂\|² = q off 0, Parseval). Independent code at p = 7, 11, all proper subgroups, 30 random sets: error ≤ 6·10⁻¹⁴. p = 5 is vacuous because N = 31 is prime. |
| H2 | torus model with Jacobi multipliers, two-sided transfer | **CONFIRMED with wording fix** | Re-derived (a)–(d). The degenerate mass is ≤ 3C/(p−1) times the total mass of f, which is (3C/((p−1)(1 − E_H)))·M_tot relative to the mass of f − P_H f. The lead summary, table row H2 and the TRIED_LOG draft say "≤ 3C/(p−1) of the total" without saying which total. |
| B | d_1 ≍ q·F_H, constants 1/2 and 2(C−1)² | **CONFIRMED** (Singer model) | Re-derived. Independent check at p = 7, 11 over all subgroups, with the constants applied to the observed load span: 0 violations. Also checked: \|S\|(1−E) ≤ d_1 ≤ 4\|S\|(1−E). The torus version ("same constants up to O(C/p) …") is only a sketch and must be labelled as one. |
| W | weak correlation is automatic | **CONFIRMED in substance, proof misattributed** | Parseval gives some j ≠ 0 with \|Ŝ(j)\| ≳ \|S\|^{1/2}, but that j may have trivial kernel (gcd(j,N) = 1), and then a "coset of ker j" is a single point. The automatic correlation with H ∈ K comes from the identity term, E_H ≥ 1/\|H\| (> random level \|S\|/N when \|H\| < N/\|S\|). |
| A | random (1..⌈12 ln q⌉)-set with d_1 ≥ (3/4 − o(1)) q ln q for every H ≠ 1 | **CONFIRMED** (two nits) | Re-derived: fixed points ⊆ line ∪ point; 3-matching split; factor 2 for 2-cycles; union bound over q⁸ elements; d_1 ≥ \|S\|(1 − E_H). Nit 1: (5e ln²q/√q)^{√q} should read (10e ln²q/√q)^{√q}, since Nπ² ≤ 10 ln²q; harmless. Nit 2: in Cor A1 the prime p ≥ p₀ need not equal p₀; by Bertrand the conclusion is p₀ ≥ e^{C/12}/2 (up to rounding). Novelty: an elementary first-moment argument. "Not found in repo / literature read" may stay, but call it elementary. |
| P | c(p) ≥ a ln p ⇒ e_K/N ≥ e^{−(2+o(1))K/a} | **CONFIRMED, REPEAT in substance** | It is a one-line rearrangement of the displayed W2-amplif bound c ≤ K(⌊ln N/ln(N/e_K)⌋ + 1) (TRIED_LOG W2-amplif). σ(5) ≈ 8.7·10⁻⁵ and σ(8) ≈ 3.2·10⁻⁷ were checked for a = 1.07; a itself is heuristic. Novelty label must change. |
| R | RB(C) + S1(i) ⇒ X_C ⇒ NO_C; X_C ⇒ RB (vacuous); so RB ⟺ X_C | **CONFIRMED as a conditional reduction** | Bookkeeping checked: \|S''\| ≤ (C+1)(p−1) needs (1−δ₁)p ≥ C+2, true; the killed lines number ≤ (δ₁p + 3C)(p+1). (i) uses W59-S1-robust S1(i). That rests on W59-S1-torus Theorem B, which is solid only given W28 K\*3, whose Goursat step was reviewed at sketch level. The label must say so. The vacuity is the same as W59-S1-robust review item 7, W33 S\* and W38 X_K: a reformulation, not progress. "Robust enough for regularity-type losses" is heuristic. |
| Q-data | q = 9 coset unions; q = 27 two-graph set | **CONFIRMED** (independent) | q = 9: order 7 gives 13 sets of size 21, histogram (42,0,28,21), and 13 unitals of size 28; order 13 gives 7 Baer subplanes. All match. q = 27: \|S\| = 54, loads {1:470, 2:27, 3:52, 4:208}. E_{H_{1,3}} = 1 and F = 0. E = 1/9 and F = 0.3804 for H_{1,2}, H_{1,5}, H_{2,3}, and also for H_{1,9}. With (0,0) included the set has 55 points and loads 1..4. |
| Q-claim | "the bridge need not use primality; for the 99% chain the q = 27 failure is in Strategy 1" | **REFUTED for RB** | See §q = 3^r below. RB as defined in Prop R uses the class K^{(1)} (split-torus subgroups with t ≥ r(C+1), t^r e^{r−1} ≤ p^{1/2−ε}). Read over q = 3^r, it is **false**, so any proof of RB must use primality (or char ≠ 3). The memo's statement holds only for the 100% bridge with the full class K. |
| S | 704/9590 primes < 10⁵ with N prime; 258/428 below 3000 | **CONFIRMED** (sympy) | 2 and 3 are excluded; with them the counts are 706/9592 and 430. Nit: "the bridge must output a torus" means a split or mixed torus, not necessarily split. |
| N2 | overlaps at the random level, p = 31..151 | **plausible, not re-run** | The overlaps 135–158 are close to the random level \|S\|²/N ≈ 113 at p = 31. Nit: d1_lower is certified for subgroups of the Singer group, the coordinate torus and the perspectivity groups scanned. It is not certified for the random PGL samples, which are not a group. |
| §6 | standard tools fail | **REPEAT** (known) | Consistent with W12-flat, W30, W35 and BARRIERS. Nothing new is claimed. |
| prime-field facts | additive subgroups of F_p² are lines; PG(2,p) has no proper subplanes | **CONFIRMED** (classical) | — |

## q = 3^r: does the argument fail where it must?

Yes, but the failing step differs from the one the memo names for the 99% chain.

- **100% chain, full class K.** At q = 27 the two-graph set is H_{1,3}-invariant, so the bridge holds there.
  - The failing step is the bounded-t branch of Strategy 1: AGY Thm 3.1 needs reflexive components, and y = cx³ is a flex at every point in char 3 (tangent y = ca³, (x−a)³ = 0).
  - It is not S1 proper. H_{1,3} lies outside S1's range by hypothesis (t = 3 < j0(4) = 4), so naming "S1's t < p, t ≥ j0" as a failure is beside the point.
  - The memo is right here once the step is attributed to the AGY branch.
- **99% chain (Prop R).** RB is restricted to K^{(1)}, which requires t ≥ r(C+1) (r(5) = 17).
  - Two-graph (1..4)-sets exist for every q = 3^r (Bruen–Fisher; W49).
  - For H = H_{s,t}^{(e)} with t ≠ 3s, an orbit meets S ∩ torus in at most 2·gcd(t − 3s, |H|) ≤ 6t points. That is far fewer than |H|/2 whenever t^r e^{r−1} ≤ q^{1/2}.
  - So d_1(S,H) ≥ |S ∩ torus| ≈ 2q > δ₁q for every H in K^{(1)}.
  - Computed at q = 243 (`rb243.py`): over all coprime (s,t) with t < 70 and e ∈ {1,2}, excluding the subgroups of H_{1,3}, the minimum torus d_1 is 1.992q.
  - Hence RB(4), read at q = 3^r, is false: the set has loads ≤ 4 and no skew lines, yet it is ≈ 2q from every K^{(1)}-invariant set.
  - At q = 27, K^{(1)} is empty, and the representation of a group as H_{s,t} is ambiguous (H_{1,29}^{(2)} = H_{1,3}^{(2)}). Asymptotically the small-t representative is unique.
- **Consequence.** In the 99% chain the q = 3^r escape sits in RB itself. A proof of RB must use that p is prime (or char > 3). A field-agnostic robust bridge would need the full class K plus a robust Strategy 1 on the bounded-t branch. That branch is AGY's (p > t, positive fraction of skew lines), it fails in char 3, and it is not available for unbounded index e, since AGY Thm 1.4 shows that unions of about log q curves block.

## REQUIRED edits

1. **§5.1, §8 (bullets "Plug into the chain" (4) and "Step that fails at q = 27"), table row Q, summary (iv), novelty_log entry, TRIED_LOG draft.**
   - Replace "the bridge need not use primality / the q = 27 escape sits in Strategy 1 / for the 99% chain the same step" with the following. For the 100% bridge with the full class K, the q = 3^r failure is the bounded-t (AGY, reflexivity) branch of Strategy 1. RB as used in Prop R (class K^{(1)}) is false at q = 3^r (two-graph sets, d_1 ≈ 2q; computed 1.992q at q = 243), so any proof of RB must be prime-sensitive.
   - Drop "S1's t < p, t ≥ j0(4) fail" as the failing step: H_{1,3} is outside S1's range by hypothesis.
2. **Prop R label:** "solid (reduction), conditional on W59-S1-robust S1(i) ⇐ W59-S1-torus Theorem B ⇐ W28 K\*3 (Goursat step at sketch level)". Add that RB ⟺ X_C is the same vacuity as W59-S1-robust (review item 7), W33 S\* and W38 X_K. Mark "robust enough for regularity-type losses" as heuristic.
3. **Prop P novelty:** change it to "repeat in substance of W2-amplif (rearrangement of c ≤ K(⌊ln N/ln(N/e_K)⌋ + 1))". Remove it from the "not found in the repo" list in §8, the table and the TRIED_LOG.
4. **H2 / summary / TRIED_LOG:** say "degenerate mass ≤ 3C/(p−1) times the total mass of f, i.e. a fraction ≤ 3C/((p−1)(1 − E_H)) of the H-variance". Label the torus version of Cor B "sketch".
5. **Lemma W:** replace the "density increment on a coset of ker(j)" sentence. Parseval's large coefficient can have trivial kernel. The automatic correlation with H ∈ K is E_H ≥ 1/|H| (the identity term).
6. **Theorem A:** in the proof of (c) write (10e ln²q/√q)^{√q}. In Cor A1 state p₀ ≥ e^{C/12}/2, or quantify over primes in [p₀, 2p₀]. Call the argument elementary (first moment plus union bound).
7. **§7 N2:** d1_lower is certified only for subgroups of the scanned groups (Singer, coordinate torus, perspectivity groups), not for the random PGL samples.
8. **Small:** AGY Thm 1.3 is stated for d ≥ 3. §5 S: "split or mixed torus". Keep the AGY citation (arXiv:2510.15332, DCC 94 (2026) 217) in every write-up.

## Final assessment

The harmonic identities (H1, H2, Cor B) and Theorem A are correct. Theorem A is the only genuinely new statement, and it is elementary.

- Prop P repeats W2-amplif.
- Prop R is a conditional reformulation (RB ⟺ X_C).
- The claim that the robust bridge is field-agnostic is false: RB with the Strategy-1 class fails for every large q = 3^r. So the open inverse step "bounded loads ⇒ 99%-periodic load colouring" must also be prime-sensitive, and nothing in the repo supplies such a step.

SURVIVES AS ROUTE TO PROOF: no — the solid content is reformulation (RB ⟺ X_C, conditional on S1/Theorem B), a repeat (Prop P = W2-amplif) and an elementary barrier (Theorem A). The needed inverse theorem is open, and since RB is false at q = 3^r, that theorem must also use primality.
