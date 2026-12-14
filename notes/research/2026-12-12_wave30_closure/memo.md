# Wave 30, lens "projective closure depth" (W30-closure)

Question (Erdős #1159). Is there an absolute C such that every finite projective plane has a set S with 1 ≤ |S ∩ L| ≤ C for every line L? A cap-C set is such an S. In PG(2,p) the answer would be NO if c(PG(2,p)) → ∞.

Lens under test. In PG(2,p) the join–meet closure of a quadrangle is the whole plane, and getting there takes "about log p steps". In PG(2,3^r) the closure stops at a PG(2,3) after a bounded number of steps, and the cap-4 examples come from subfields. Heuristically c(PG(2,p)) ~ log p ~ closure depth. The task was to make this rigorous in some form, or to find out precisely where it breaks.

Status: research memo, reviewed (review.md); no route to a proof — the rigorous parts are known (W20, Bell–Funk–Kim–Mayhew) or tautological at primes, the closure statistics in S match random or are characteristic-blind, and descent is shown on one search-biased set. Required review edits 1–10 applied.

Labels used: **solid** (proved here or standard, and checked numerically), **heuristic**, **refuted** (a precise statement that the data contradicts), **tautological** (true, but equivalent to the original problem).

## 0. Summary

| # | Statement | Label |
|---|---|---|
| A | Round depth D(q) of quadrangle closure: D(p^h) = D(p); D(3^r) = 2 (closure PG(2,3)); D(5) = D(7) = 3; D(p) = 4 for 11 ≤ p ≤ 61; D(p) ≥ 5 for p ≥ 1231 (via the specialisation lemma); D(p) = Θ(log log p) (upper bound: proof sketch, c₀ unspecified) | solid |
| A′ | Ring-round depth R(p) for generating F_p from {0,1}: 1, 2, 3, 4, 5, 6 rounds over p < 3000; Θ(log log p) | solid (numbers + standard proof) |
| A″ | Scale correction: the parallel closure depth is log log p, not log p. k(p) is only known to lie between c·loglog p/logloglog p and 2log₂p+6 (W20; G1 open), and the straight-line length is between log p/loglog p and O(log p). c is not a function of D: D(11) = D(13) = 4 but c = 4 and 5 (c(PG(2,13)) = 5 computer-assisted, 24/24 accepted, human-review audit items pending). For the NO answer the rate does not matter | solid / heuristic |
| B | Closed sets of PG(2,p) under join–meet are ⊆ (line ∪ point) or the whole plane. So no cap-C set (C < p) in PG(2,p) contains a closed sub-configuration with a quadrangle | solid (classical) |
| C | Reduction "CD(C,m) ⇒ c(PG(2,p)) > C for all p outside a finite set P(m)", where CD(C,m) says every cap-C set contains a non-characteristic-0 sub-configuration on ≤ m points | solid, **known** (W20-gadgets-theory (A)+(C); Bell–Funk–Kim–Mayhew 1802.10262 Thm 2.2), and **tautological** for primes (§4) |
| H1 | "The cap-4 sets at q = 3^r are built from subplanes or sublines as configurations" | **refuted**: only the Baer subplane is. All 23 non-Baer cap-4 sets at q = 9 (s = 18, 19, 20, 22, 28) and the q = 27 set (s = 54) contain no PG(2,3) subplane (exhaustive; review.md). The q = 27 set has no harmonic triple on any of its 208 4-secants and is Frobenius-invariant. That the subfield acts through Galois descent is **heuristic**: it is shown for this one set only, which came from a Frobenius-invariant search class |
| H2 | "Relative S-internal closure cl_S(Q) of a quadrangle is abnormally large or closed in cap-C sets" | **refuted** as a signal: on 9 prime witnesses (p = 7..79) it matches random sets of the same size. It percolates to all of S for small p in witnesses and in random controls alike |
| H3 | "Excess of quadrangles with a diagonal point in S" | real (about 3σ against random controls at p = 11), but **characteristic-blind** (same excess at q = 9, 27). It is a bounded-configuration count, so the Tarski–Seidenberg barrier (W19) would apply (proved for ≤ 6-point types only; heuristic for 7-point types) |
| SP | Sum-product form: cap-C ⇒ an approximate subring A ⊂ F_p with p^α ≤ \|A\| ≤ p^{1−α} and doubling e^{O(C)}. With Bourgain–Katz–Tao this would give C ≳ log p, which is the conjectured rate | heuristic. No mechanism found, and the q = 3^r analogue only needs additive (F_3-linear) structure, which F_p does have approximately (progressions) |

**ROUTE TO PROOF: no.** Every rigorous form found is either (i) a bounded-depth or bounded-configuration statement, which Lemma LE (W19) shows cannot be characteristic-specific for ≤ 6-literal configurations at cap 4 (the extension to general bounded local arguments, cap C > 4 and m-point forcing configurations is heuristic), or (ii) equivalent to the original problem at primes (statement C).

Compute: under 2 CPU-minutes in total, 1 core, nice 19. Scripts are in `scripts/`, with outputs in `scripts/*.out` and data copies in `data/`.

## 1. Definitions

All statements are in PG(2,q), with N = q² + q + 1.

- **Round closure.** For a point set X, let J(X) be the lines containing ≥ 2 points of X, and X⁺ = X ∪ {L ∩ M : L ≠ M ∈ J(X)}. For a quadrangle Q, Q_0 = Q and Q_{k+1} = Q_k⁺. The **round depth** D(q) is the least k with Q_k = Q_{k+1}. D(q) does not depend on Q, since PGL(3,q) is transitive on ordered quadrangles.
- **Ring rounds.** A_0 = {0,1} ⊂ F_p and A_{k+1} = A_k ∪ (A_k + A_k) ∪ A_k·A_k ∪ (−A_k) ∪ (A_k∖0)^{−1}. R(p) is the least k with A_k = F_p.
- **Relative closure.** For S and a quadrangle Q ⊂ S, put X_0 = Q and X_{k+1} = X_k ∪ (S ∩ X_k⁺). cl_S(Q) is the stable value. Only meets that land in S are kept.
- **Closed set.** X with X⁺ = X.
- **k(F).** The least m such that some m-point rank-3 configuration (a simple matroid: collinear triples plus non-collinear triples) is realisable over F but not over ℂ. Known: k(p) ≤ 2 log₂ p + 6 (Brylawski 1982); k(p) ≥ c log log p / log log log p (Bell–Funk–Kim–Mayhew, arXiv 1802.10262); k(3^r) ≤ 9 (the ternary Reid geometry R9, W19); k(p) → ∞.

## 2. Closure depth: what the numbers really are (A, A′, A″)

**Theorem A (solid).**
(a) Q_∞ is the prime subplane PG(2,p₀), p₀ = char F_q. So D(p^h) = D(p), and closure at q = 9 or 27 is PG(2,3) after 2 rounds (sizes 4, 7, 13).
(b) log₄ log₄(p² + p + 1) ≤ D(p) ≤ c₁ log₂ log₂ p + c₂ for absolute constants c₁, c₂ (the upper bound is a proof sketch, with c₀ below unspecified; the result is a routine von Staudt exercise).
(c) Computed (`depth.py`, `depth_bound.py`):
  - D(3) = 2, D(5) = D(7) = 3, D(p) = 4 for 11 ≤ p ≤ 61.
  - Sizes 4, 7, 13, 97, N: the depth-3 closure has 97 points for every 11 ≤ p ≤ 61.
  - D(p) ≥ 5 for every prime p ≥ 1231 (proof below, via the specialisation lemma).

**Specialisation lemma (solid).** Q_k computed over F_p is contained in the reduction mod p of the characteristic-0 closure Q_k^{(0)} of the same frame: reduction commutes with join and meet whenever the reduced points or lines stay distinct, and coincidences only remove elements. The exact characteristic-0 closure has |Q_3^{(0)}| = 97 and |J(Q_3^{(0)})| = 1741 (review.md). Hence |Q_3^{(p)}| ≤ 97, |J(Q_3^{(p)})| ≤ 1741 and |Q_4^{(p)}| ≤ 97 + C(1741,2) = 1,514,767 < p² + p + 1 for p ≥ 1231, so D(p) ≥ 5. (With the cruder bound C(97,2) for the joins, the threshold is p ≥ 3292.) The per-p thresholds printed by `depth_bound.py` (909, 1095, 1197 at p = 41, 53, 61) are specific to each p and are not uniform bounds.

*Proof.* (a) Classical. A closed set containing a quadrangle is a subplane, and the closure of a frame is coordinatised by the prime field (von Staudt). Checked in `depth.out` for q = 9, 25, 27, 49.

(b) Lower bound. |X⁺| ≤ |X| + C(C(|X|,2), 2) ≤ |X|⁴ for |X| ≥ 2, so |Q_k| ≤ 4^{4^k}, which must be ≥ N.

(b) Upper bound. Use affine coordinates on the frame, and let X_k = {a : (a,0) ∈ Q_k}. The von Staudt constructions of a + b, ab, −a and a^{−1} use only the two input points and fixed auxiliary points of Q_3 (the axes, ℓ_∞, (0,1), (1,1)). Each takes a bounded number c₀ of rounds. So X_{k+c₀} contains X_k + X_k, X_k X_k, −X_k and X_k^{−1}. If {0,…,M} ⊂ X_k, then after 2c₀ more rounds X contains {aM + b : a, b ≤ M} = {0,…,M² + M}. So M_j ≥ 2^{2^{j−1}} after 2c₀ j rounds. By Thue's lemma every x ∈ F_p is ±a/b with 0 ≤ a, b ≤ √p, b ≠ 0. Once M ≥ √p, a bounded number of further rounds gives all of F_p on the axis, and then every point (x,y). ∎

(d) Ring rounds (`depth.out`). R = 1: p = 3. R = 2: p = 5, 7. R = 3: 11..19. R = 4: 23..113. R = 5: 109..2683. R = 6: from 2083 on. So R(p) ≈ log₂ log₂ p + O(1).

**A″ (scale correction).** The lens says "about log p steps". Rounds, in which all joins and meets are formed in parallel, need only Θ(log log p). The candidates for order log p are sequential, but neither is known to be of that order: the straight-line length of a von Staudt chain for one element lies between log p/loglog p (counting) and O(log p), and the size k(p) of a forcing configuration is only known to lie between c·loglog p/logloglog p and 2log₂p+6 (W20; G1 open). The repo data fit c(PG(2,p)) ≈ 1.05 ln p, but beyond p = 13 those values are upper bounds and heuristic models. The one rigorous point against "c is a function of round depth" is that D(11) = D(13) = 4 while c(PG(2,11)) = 4 (results/q11_cap4.txt plus the moment bound) and c(PG(2,13)) = 5 (computer-assisted: 24/24 cases accepted, human-review audit items pending). So c is not a function of D. As a rate heuristic, round depth (log log p) and the conjectured c (log p) differ in scale. I label **"c ~ round depth" refuted**: as a function of D by p = 11 vs p = 13, and as a rate heuristic by scale. Only sequential measures could match log p. For a NO proof the rate is irrelevant, since any unbounded lower bound suffices (a log log p bound would already answer #1159).

## 3. Closed sets (B) and the subplane mechanism (H1)

**Theorem B (solid, classical).** In PG(2,q) a closed set X either lies in a line together with one extra point, or is a subplane, which contains the prime subplane. In PG(2,p) the only closed sets are therefore the degenerate ones and the whole plane.

*Proof sketch.* A set with no quadrangle lies in a line plus one point. If X contains a quadrangle, it contains the prime subplane by (a). A closed set with a quadrangle is a subplane, because any two of its lines meet in X. ∎

Corollary: a cap-C set S ⊂ PG(2,p) with C < p contains no closed sub-configuration with a quadrangle. This is trivial, and it is exactly what the lens predicts. The question is whether a *quantitative* or *approximate* version survives. §5 and §6 test this.

**H1: do the cap-4 examples at q = 3^r contain subplane or subline configurations? (refuted)** Sources: `relclose.out`, `sublines.out`, `frob.out`.
- Baer subplane (q = 9, s = 13). Every quadrangle of S has its PG(2,3) closure inside S (234/234). All 13 of its 4-lines are harmonically closed.
- The 24 W19 cap-4 sets at q = 9 (s = 18, 19, 20, 22, 28). No PG(2,3) subplane among the quadrangles of S in any of the 23 non-Baer sets (exhaustive on all 24 sets, including the 6 sets with s = 28; review.md). Harmonically closed 4-lines, for one representative per size: 0/16, 6/24, 3/27, 3/33, 9/63 (other s = 22 sets have 6/33). The s = 28 set has loads exactly {1: 28, 4: 63}, so it is a unital, but only 9 of its 63 4-secants are F_3-sublines, so it is non-classical (consistent with a Buekenhout–Metz unital). A Hermitian unital would have 63/63.
- The q = 27 set (s = 54). No PG(2,3) subplane (exhaustive: 0 of 271,791 quadrangles in general position; review.md). Its 208 4-secants contain **zero** harmonic triples. In characteristic 3, harmonic and equianharmonic coincide (λ = −1 = 2), so none of its 4-lines is an F_3-subline. The set is Frobenius-invariant (x ↦ x³) and contains 6 of the 13 F_3-rational points.

Conclusion. (Solid on these sets.) At q = 3^r the subfield does not enter through closed or harmonically closed sub-configurations of S. (Heuristic.) It may enter through **Galois descent** (invariance under Frobenius, i.e. S defined over F_3 as a 0-dimensional scheme). This is shown for one set only: all 23 non-Baer q = 9 sets are *not* invariant under the standard Frobenius (`frob.out`), and conjugate Frobenius maps were not tested; the single descended example (q = 27) came from a Frobenius-invariant search class (W19 / XR-crossratio), so its invariance may be a search artefact rather than a mechanism. A join–meet closure of S-points cannot see that mechanism. At p prime the analogue of descent is vacuous: there is no proper subfield, so every set is F_p-rational. This is the precise sense in which "PG(2,p) has no subfield" is not a combinatorial closure statement about S.

## 4. The forcing-configuration reduction (C): solid but tautological

**CD(C,m).** Every cap-C set S in PG(2,q) contains ≤ m points whose induced configuration (the collinear and non-collinear triples among them) is not realisable over ℂ.

**Theorem C (solid, known).** If CD(C,m) holds for all primes p, then c(PG(2,p)) > C for all primes p outside a finite set P(m).

*Proof.* There are finitely many configurations on ≤ m points. For a configuration not realisable over ℂ, the realisation ideal (with Rabinowitsch variables for the non-collinearities) contains 1 over ℚ, so it contains a nonzero integer N. Hence it is realisable over F̄_p only for p | N. Let P(m) be the union of these prime sets. For p ∉ P(m), no cap-C set can contain such a configuration. ∎ This is W20-gadgets-theory (A)+(C) (Bell–Funk–Kim–Mayhew 1802.10262 Thm 2.2; finitely many characteristics goes back to Rado); known. Background: Cartwright–Varghese, "Characteristic sets of matroids", arXiv 2212.00095.

**Why it is tautological at primes (solid).** For p ∉ P(m), CD(C,m) restricted to PG(2,p) says "every cap-C set of PG(2,p) contains a configuration that does not exist in PG(2,p)". That is equivalent to "PG(2,p) has no cap-C set". So the reduction converts nothing. The content would have to sit in a **uniform proof** of CD that also works at q = 3^r, where it would have to produce R9- or PG(2,3)-type configurations, and at primes would have to fail by contradiction. Two obstacles:
1. **Lemma LE (W19, solid).** Every ≤ 6-literal local configuration (or m ≤ q points with no 4-point A-line) extends to a partial cap-4 set in every plane of order ≥ 11. So no such local argument can force a bounded configuration at cap 4. The extension to general bounded local arguments, to m-point forcing configurations with 4-point lines (R9 has them) and to cap C > 4 is **heuristic**. A proof of CD would have to be global (heuristic beyond LE's scope).
2. H1 shows the q = 27 example contains no subplane or subline. Whether it contains *some* other bounded non-ℂ-realisable sub-configuration (R9 or similar) was not tested here. That needs realisation-ideal Gröbner computations, which is an untried variant. If it contains none, CD is false at q = 27 for the relevant m, and the reduction cannot even be stated uniformly.

## 5. Relative closure (H2): refuted as a signal

Data: `relclose.out`, 150–300 random quadrangles per set (exhaustive when s ≤ 22), random controls of the same size in the same plane.

| set | s | cl_max | mean \|cl_S\| | frac grew | control mean |
|---|---|---|---|---|---|
| q = 9 Baer | 13 | 13 | 13.0 | 1.00 | 4.30 |
| q = 9, s = 19 | 19 | 10 | 4.91 | 0.57 | 4.66 |
| q = 27, s = 54 | 54 | 7 | 4.25 | 0.23 | 4.15 |
| p = 7 cap-4 | 16 | 16 | 5.42 | 0.60 | 4.97 / 4.60 |
| p = 11 cap-4 | 21 | 9 | 4.71 | 0.46 | 4.41 / 4.45 (control 1: cl_max = 21) |
| p = 13 cap-5 | 29 | 29 | 5.38 | 0.47 | 4.68 / 4.49 |
| p = 17 cap-5 | 44 | 44 | 4.63 | 0.41 | 4.54 / 4.41 |
| p = 19 cap-5 | 50 | 7 | 4.36 | 0.32 | 4.53 / 4.52 (controls cl_max = 50) |
| p = 37 cap-5 | 77 | 6 | 4.21 | 0.20 | 4.18 / 4.17 |
| p = 47 cap-6 | 129 | 6 | 4.15 | 0.14 | 4.18 / 4.15 |
| p = 53 cap-6 | 168 | 7 | 4.18 | 0.15 | 4.18 / 4.16 |
| p = 79 cap-6 | 301 | 6 | 4.16 | 0.15 | 4.19 |

Reading. The relative closure either dies after 1–2 rounds or percolates through all of S. Percolation happens for random sets as often as for witnesses (p = 11, 13, 17, 19). Above p ≈ 37 the witnesses are indistinguishable from random sets. Only the Baer subplane is closed. **H2 is refuted:** a cap-C set in PG(2,p) does not "close up" under internal join–meet in any measurable way.

## 6. Diagonal points (H3): a real, characteristic-blind excess

The quantity diag_any is the fraction of quadrangles Q ⊂ S having at least one of their 3 diagonal points in S. The baseline 1 − (1 − (s−4)/(N−4))³ is computed in `sublines.out`.

| set | observed | formula baseline | empirical random-set controls (review.md) |
|---|---|---|---|
| p = 11 | 0.458 (exhaustive) | 0.346 | 0.342 ± 0.039 over 30 draws (max 0.433; other seeds reach 0.461) |
| p = 13 | 0.473 (review: ≈ 0.461, sampled) | 0.363 | 0.34–0.38 |
| p = 37 | 0.200 (review: 0.212) | 0.148 | 0.146–0.158 |
| q = 9, s = 19 | 0.571 | 0.433 | 0.450 ± 0.044 |
| q = 27 | 0.227 (sampled; exhaustive 0.209) | 0.186 | — |

The formula baseline is not a random-set control; the empirical controls confirm the excess at about 3σ. H2's "frac grew" column (§5) is the same signal as H3 at round 1: first-round growth is exactly "a diagonal point lies in S".

The excess is the same in characteristic 3, so it carries no primality. It is a count of ≤ 7-point configurations, determined by the joint point–line load profile: through a point D, Σ_{L<M∋D} C(x_L − [D∈S], 2)·C(x_M − [D∈S], 2). The W19 specialisation barrier (Tarski–Seidenberg) covers aggregated counts of ≤ 6-point types with polynomial realisation counts. The barrier is proved for ≤ 6-point types only; the 7-point extension needs quasi-polynomial counts, so applying the barrier here is **heuristic**, but the q = 3^r data already show that no contradiction can come from this count alone.

Harmonic closure on secants (frac of ordered triples whose harmonic conjugate is in S): 0.11–0.33 at p = 7..37, with excess over the line-wise baseline at p = 11 and 37. This is the XR-crossratio statistic, attributed there to symmetry (uniform on 739 non-symmetric cap-5 sets). It is not re-analysed here.

## 7. Sum-product form (SP): heuristic only

The most promising rigorous shape for "depth ~ log p" in prime fields is sum-product. Suppose a cap-C set forced a set A ⊂ F_p with p^α ≤ |A| ≤ p^{1−α} and |A + A| + |A·A| ≤ K(C)|A|, with K(C) = e^{O(C)}. Then Bourgain–Katz–Tao / Bourgain–Glibichuk–Konyagin give K(C) ≥ |A|^{δ(α)}, so C ≳ δα log p, which is exactly the conjectured rate. It would also use primality correctly, since in F_{3^r} the set F_{3^s} is an exact subring.

Why it is not a route now:
1. The q = 3^r cap-4 constructions (Bruen–Fisher, unitals, the q = 27 descent set) use the **bounded** subfield F_3 and large **additive** (F_3-linear) structure, not large subrings. The F_p-analogue of "large approximately F_3-linear" (approximately additive and symmetric) exists: arithmetic progressions and Bohr sets. A sum-product contradiction needs multiplicative closure too, and nothing in the cap condition supplies it.
2. Incidence or sum-product bounds applied to S directly are out of range at |S| ~ Cp (BARRIERS_INDEX, wave 24: rich-line incidence; the Stevens–de Zeeuw condition m^{−2} n^{13} ≤ p^{15} fails by p^9).

(Remark, heuristic. With two outside points P, P′ sent to infinity and a third outside point P″ at the origin, the three pencils form the group 3-web of (F_p^*, ·). S becomes a set with 1..C points on every row, column and ratio class, plus every other pencil. Bounded-depth closure statements become Reidemeister/Thomsen closures in this web. This viewpoint was not developed further.)

## 8. Conclusion

- Closure depth separates p from 3^r **qualitatively**: D(3^r) = 2 with a proper closure, while closure in PG(2,p) reaches everything. But it does so at the level of the ambient plane, not of S.
- The cap-4 sets at 3^r do not use the subfield through closed sub-configurations; descent is a heuristic explanation, shown on one search-biased set. Only the Baer subplane is a closed sub-configuration. So a closure process "inside S's type structure" has nothing to close up to, even in the 3^r examples (H1, H2).
- Every bounded-depth form is local. Lemma LE kills characteristic-specific local statements with ≤ 6 literals at cap 4; the extension to all bounded local statements is heuristic. The unbounded form (CD) is equivalent to the problem at primes.
- The rate heuristic must be corrected. Round depth is log log p; only sequential or sum-product measures could give log p, and none is known to.

**ROUTE TO PROOF: no.** The bounded-depth versions are local, so the LE and Tarski barriers apply (proved for ≤ 6-literal configurations at cap 4 and ≤ 6-point types respectively; heuristic beyond), and they are refuted on the q = 3^r examples, which do not close up combinatorially. The unbounded version (CD) is a reformulation equivalent to the problem at primes. The sum-product version lacks any mechanism that forces multiplicative structure.

Novelty: the round-depth numbers (D(p) = 4 for 11 ≤ p ≤ 61, the 97-point depth-3 closure) and the H1/H2 tests on the repo witnesses were not found in the repo or in the literature read. "D(p) = Θ(log log p)" is a routine von Staudt exercise. Theorems A(a), B and C are classical or known (von Staudt; Brylawski; Theorem C is W20-gadgets-theory via BFKM 1802.10262 Thm 2.2). Background: arXiv 2212.00095 (Cartwright–Varghese, "Characteristic sets of matroids"). The R9-in-q = 27 test and the loglog-versus-log gap are inherited from W20's untried list, not new leads.

## 9. Files

- `scripts/pg.py`: GF(q) and PG(2,q) incidence (wave-19 encoding, so index sets load).
- `scripts/depth.py` → `depth.out`: D(q) and R(p).
- `scripts/depth_bound.py` → `depth_bound.out`: the 97-point depth-3 closure and its joins at p = 41, 53, 61. The thresholds it prints are per-p and non-uniform; the uniform bound p ≥ 1231 is the specialisation lemma in §2.
- `scripts/relclose.py` → `relclose.out`: relative closure, diagonal points, subplane quadrangles, random controls.
- `scripts/sublines.py` → `sublines.out`: diagonal baselines, harmonically closed lines.
- `scripts/frob.py` → `frob.out`: Frobenius invariance and F_3-rational points of the q = 9 and 27 sets.
- `data/`: copies of the witness files (results/, wave2, wave4, wave19).

Run from `scripts/` with `python3 <name>.py` (relclose: `python3 relclose.py 300`).

## 10. TRIED_LOG entry (draft)

```
### W30-closure — Projective closure depth (quadrangle closure, relative closure, forcing configurations)
- **Wave / dir:** wave 30, 2026-12-12_wave30_closure (scripts: pg.py, depth.py, depth_bound.py, relclose.py, sublines.py, frob.py)
- **Direction:** NO (lower bound): reduction attempt + data
- **Method & exact parameters:** (1) Round depth D(q) of join–meet closure of a quadrangle, q = 9, 25, 27, 49 and primes 3..61; ring-round depth R(p) of F_p from {0,1}, p < 3000; proof D(p) = Θ(log log p) (counting + von Staudt + Thue). (2) Classification of closed sets (classical). (3) Reduction CD(C,m) ⇒ c(PG(2,p)) > C off a finite prime set (Nullstellensatz). (4) Relative S-internal closure cl_S(Q), diagonal-point statistic, PG(2,3)-subplane quadrangles, harmonically closed 4-lines, Frobenius invariance: on the Baer subplane and 5 non-Baer W19 cap-4 sets at q = 9, the W19 cap-4 set at q = 27 (s = 54), and the cap-4/5/6 witnesses at p = 7, 11, 13, 17, 19, 37, 47, 53, 79, with same-size random controls (150–300 quadrangles each, exhaustive for s ≤ 22).
- **Outcome:** D(3^r) = 2 (closure PG(2,3)), D(5) = D(7) = 3, D(p) = 4 for 11 ≤ p ≤ 61 (depth-3 closure = 97 points), D(p) ≥ 5 for p ≥ 1231 (specialisation lemma: Q_k^{(p)} ⊆ red_p(Q_k^{(0)}), exact char-0 join count 1741); R(p) ≤ 6 for p < 3000. So round depth is log log p, not log p ("c ~ round depth" refuted as a rate). Only the Baer subplane contains PG(2,3) subplanes; the 23 non-Baer q = 9 sets and the q = 27 set contain none (exhaustive; 0 of 271,791 quadrangles at q = 27); the q = 27 set has zero harmonic triples on its 208 4-lines and is Frobenius-invariant (Galois descent: heuristic, one search-biased set; the non-Baer q = 9 sets are not invariant under the standard Frobenius). Relative closure of witnesses = random controls (percolates to all of S for small p in both). Diagonal-point excess (e.g. p = 11: 0.458 vs random controls 0.342 ± 0.039, ~3σ) is equally present at q = 9, 27: characteristic-blind. CD reduction (Theorem C) solid but known (W20-gadgets-theory (A)+(C); Bell–Funk–Kim–Mayhew 1802.10262 Thm 2.2) and tautological at primes (equivalent to non-existence). A (with specialisation lemma), B: solid; C: solid, known (W20); H1-descent: heuristic; sum-product version: heuristic.
- **Why it stopped:** bounded-depth closure is local (Lemma LE covers ≤ 6-literal configurations at cap 4, Tarski ≤ 6-point types; the extension to general bounded local arguments is heuristic) and does not even describe the 3^r examples; unbounded version is equivalent to the problem.
- **Untried variants:** (carried over from W20's untried list) Gröbner test whether the q = 27 set (and q = 81 sets) contain a bounded non-ℂ-realisable sub-configuration (R9 etc.): if none, CD fails uniformly; closing the loglog p vs log p gap for k(p). Reidemeister/Thomsen closure in the group 3-web picture (two outside points at infinity, one at the origin). A sum-product statement forcing multiplicative structure (not found). Sequential (straight-line) depth of S-coordinates in an S-frame.
```
