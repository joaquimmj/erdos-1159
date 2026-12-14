# Where the external chain stopped (resume point)

**Snapshot.** Branch `research/alteration` of the private repo
erdos-1159-research, head `bf806bc`.
- Read-only for us. Re-fetch with
  `git fetch origin research/alteration`, then
  `git archive FETCH_HEAD notes`.
- A working copy of the notes was exported to the session scratchpad
  (`ext_bf806bc/`). That copy is ephemeral, so re-export when resuming.
- Nothing after `fc1a5e3` has been reviewed. Wave 63 reviewed the chain
  up to `fc1a5e3`; see `2026-12-14_wave63_review_*` and
  `2026-12-14_wave63_judge`.
- When citing these notes, cite Asgarli–Ghioca–Yip arXiv:2510.15332
  (DCC 94 (2026) 217).

## 1. The 20 commits after fc1a5e3 (claims as stated by their author, unreviewed)

| Commit | Note | Claim (short) |
|---|---|---|
| 9f86d5a | grid_barrier.md | An abstract configuration (2p+4 points, D = 3p, two exact STS) has o(p⁴) grids, so pure counting cannot force grids. A local lifting obstruction (Hirzebruch-type b₂ + ¾b₃ ≥ v for small subsets, via the arithmetic Nullstellensatz) excludes it from PG(2,p). |
| 4316aae | sts_sign.md | An exact collinear STS in PG(2,p), p ≡ 3 mod 4, p ≥ 19, has ≤ (p−1)/2 points (quadratic characters). Bounded-defect systems split into almost-closed classes. |
| 263b8bd | hexagon.md | Cyclic labels + multidimensional Szemerédi give Ω(p⁴) closed grids, which excludes triangular defects in dispersed residuals (p ≡ 3 mod 4). |
| 4ae7a6e | pencil_capacity.md | Dispersed U with 4 exceptional vertices has n ≤ (2/3+o(1))p. Sign bounds when the number of exceptions h ≤ p^{1/(8m)}. |
| 4ad93cf | double_defects.md | Central case, p ≡ 1 mod 3, s ≡ p+1 mod 3: D ≥ (5/2)p − O(√p) (cubic characters, double-cover lemma). |
| f7604c3 | triple_defects.md | At s = 2p+3, p ≡ 1 mod 3: t₂, t₃ ≥ p/2 − O(√p); disjoint 2/3-line intersections. |
| 3b12cdf | square_cost.md | t₂, t₃ ≥ (3/4 − o(1))p via squared resultant multiplicities; partial extension to fixed C. |
| 184ed1e | deficit.md | z₂ ≥ (9/128)p²; for every C, t₁/p² ≥ (8/25)(5/2 − α)₊² − o(1); n ≥ (3/2 − o(1))p. |
| 483e7af | upper_repair.md | z₂/p² ≤ ab/3 + o(1); two pencils carry ≤ 1.90284p defect lines; disjoint low-load lines for |S| = Ap. |
| c467517 | mixed_packing.md | z₂ ≥ (149/576)p²; the moment method provably cannot close the gap [1/3, 3/4]; fractional matching (Kahn). |
| 834c0fd | mesoscopic.md, pencil_removal.md | Intermediate pencils (size K..p^{3/7+ε}, Stevens–de Zeeuw). |
| 1c80ce0 | local_tail.md | Lower bound (9−√33)/12 ≈ 27.13%; forced local concentration at both endpoints. |
| 7e8e318 | strata.md | Dual-curve conditioning, 38.47% ≤ Z ≤ 74.62%; if α > C − 4/3, at most one rich conic. |
| e2319b0 | open_rows.md | For every C: a dispersed part of size p − o(p) with Ω(p²) triples; for C = 4, Ω(p⁴) five-of-six-aligned frames but o(p⁴) closed grids. |
| ded4c7d | five_dense.md | Five alignments forced at every density; no set of O(p) points captures a positive share of the missing sixth intersections. |
| 4b379ce | binary_spread.md, ratio_cycles.md | **Counterexample over F_{2^r}**: dispersed blocking (1..10)-sets where missing intersections need Ω(q²) points. Over primes, cycle-ratio products escape every bounded list. |
| 4817995 | rich_maps.md | Over F_p, for cap-C sets A of size n: #{affine scalar maps g with |A∩gA| ≥ n/L^B} < n/L^B, with L = exp((log n)^{1/8}) (Tao + Sanders). |
| 5c11561 | reciprocal_axes.md | Same with independent axes per centre: fewer than n²/L^D reciprocal pairs, for every D. |
| bf806bc | global_reciprocity.md | Blocking forces R_k(S) ≥ c·n·min(k,n) reciprocal pairs, and this is sharp over all finite fields: a binary family of blocking (1..10)-sets has R_k ≤ 451nk + 1. |

## 2. Exact stopping point

The upper bound over primes (reciprocal_axes) and the lower bound from
blocking (global_reciprocity) do not meet:

    lower bound from blocking:  R_k(S) = Ω(n k)
    upper bound over primes:    R_k(S) < n² / L^D,   for k ≤ L^B

The missing step is a **prime-specific amplification**: show that
simultaneous blocking at a prime forces about n²/L^{O(1)} reciprocal
pairs, or find another incompatible statistic. The binary family shows
that no argument valid in every finite field can do it.

## 3. What we already know that bears on this (wave 63)

- **Primality.** The grid-type steps need only large characteristic,
  not primality (review_grid). Every step that fails at 3^r fails
  because the characteristic is 3 (qmodel_test). Check whether rich_maps
  / reciprocal_axes really separate F_p from F_{p^r} with p large: the
  "additive subgroup contains a full F_p-line" argument also works over
  F_{p^r} (review_grid, primality item).
- **Dispersed + many triples is not contradictory.** Our annealing found
  cap-4, size-p, dispersed-looking sets with ≈ 0.17p² triples up to
  p = 211 (judge; E_p very probably false). So open_rows / five_dense
  alone give no contradiction; blocking must enter. The author says the
  same.
- **Grid forcing.** Forcing closed grids in the cubic-residual class is
  equivalent to NoCubic4 (grid_truth).
- **Lemma 1** (wave63_direct): every blocking set has
  T3 ≥ (s² − (2q+3)s + 2(q²+q+1))/2 collinear triples. This is a
  ready-made input for the lower-bound side.
- **Known error in the chain.** defect_deletion "D ≥ 2q − O(√q) for
  q ≡ 2 mod 3" is false for class C (q = 8, D = 10). Check whether
  later notes (double_defects, triple_defects) quote it without the class
  restriction.

## 4. Plan for when we resume

1. **Verify before building.** Adversarial review of the post-fc1a5e3
   notes, in this priority order:
   - rich_maps, reciprocal_axes, global_reciprocity: the current
     frontier;
   - sts_sign, hexagon, pencil_capacity: grid closure;
   - deficit, square_cost, double_defects, triple_defects: central
     case.

   Quick numerical tests:
   - sts_sign bound (p−1)/2: search for exact STS in PG(2,19), PG(2,23);
   - binary (1..10)-family at q = 32, 64, compared with known c(PG(2,2^r));
   - R_k on stored prime sets (p = 7, 11, 13).
2. **Continue where the author stopped.** The target is a
   prime-specific amplification of reciprocal pairs (§2). Angles to check
   against TRIED_LOG first:
   - use Lemma 1 (many triples in every blocking set) to feed
     global_reciprocity with k ≈ L^B per centre;
   - exploit invertibility of 3 / absence of subfields inside the
     reciprocity identity (the untried "Rédei cube" item of
     wave63_deep);
   - look for a statistic the binary family violates only because of
     σ²(F) = F² (the Frobenius twist that global_reciprocity §5 says it
     relies on).
3. **Record and report.** TRIED_LOG rows `W64-*`, journal entry,
   honest odds.
