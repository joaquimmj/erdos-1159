# Wave 26: cross-domain ideas for Erdős #1159 (eight lenses, adversarial screens, final judgement)

Date: 12 December 2026. Eight lenses (coding theory, ergodic/Loeb limits, topological combinatorics, arithmetic
geometry, algebra/representations, statistical physics, unconventional constructions, reformulations). Each lens
proposed one or two ideas and ran a cheap test. An independent screen then tried to kill each idea, and a final
judgement ruled on all of them. Lens and screen scripts are in local scratch (not committed). The only committed code
is `scripts/w26_checks.py` with its output `scripts/w26_checks.out`. It re-checks the three solid facts in §0
(exhaustive search at q = 3, Schur-square ranks, Smith forms). Nothing outside this directory was edited apart from
BARRIERS_INDEX.md and TRIED_LOG.md.

**Verdict: no idea survives as a route to a proof of YES or NO.** Every idea is either refuted, or tautological, or
already covered by a BARRIERS_INDEX row. Labels below follow the screens: **solid** (proved or computed and
re-checked), **heuristic** (argument or data without proof), **refuted**. Novelty is stated only as "not found in the
repo".

## 0. Solid facts worth keeping

- **Correction: c(PG(2,3)) = 3** (solid). Exhaustive search over all 2^13 subsets of PG(2,3) gives minimum cap 3
  (`scripts/w26_checks.py`). The topology lens found 468 blocking sets with cap ≤ 3, the projective triangle among
  them. The repo statement "c(PG(2,3^r)) = 4" therefore holds for **r ≥ 2 only**. BARRIERS_INDEX row 29 and
  TRIED_LOG are corrected; older memos are left as they are. The field-agnostic barrier still stands, since it uses
  q = 3^r with r large.
- **Mod-p code is blind beyond C = 2** (solid, one-line proof; not found in the repo). Let C_p be the F_p-code of
  PG(2,p) indexed by lines, spanned by the pencils. For P ≠ Q, pencil_P * pencil_Q = e_PQ, the unit vector of the
  line PQ. So C_p^{*2} = F_p^N in every projective plane. The vector 1 also lies in C_p, so a "mod-p box"
  {1..C}^N is met by C_p already at C = 1.
  - Consequence: no argument that works only modulo p (p-rank, weights, MacWilliams, Schur products, polynomial
    functions of the loads mod p) sees anything beyond C = 2. This is weaker than the moment bound c ≥ 4.
  - Check: rank C_p = (p²+p+2)/2 and rank C_p^{*2} = N for p = 3, 5, 7, 11, 13.
- **Integer lattice of line-load vectors** (solid). AAᵀ = pI + J gives |det A| = p^{(p²+p)/2}(p+1). For p prime, the
  Smith form of the incidence matrix A has factors 1 ((p²+p+2)/2 times), p ((p²+p)/2 − 1 times) and p(p+1) (once).
  Hence Λ = A·Z^N = {y ∈ Z^N : y mod p ∈ C_p, (p+1) | Σy}. This is checked for p = 3, 5, 7. For q = p^h with h > 1,
  higher powers of p appear (Chandler–Sin–Xiang). Primality enters the coding side only through this lattice.
- **No single dual-vector certificate for R1** (solid, hand proof by the screen). R1 is the signed relaxation in
  §1.2. Every nonzero class of Λ*/Z^N has fractional ℓ1-norm > 1:
  - classes u/p with u ∈ C_p^⊥ have norm ≥ wt(u)/p ≥ 2, using min distance 2p of C_p^⊥ (Assmus–Key; source not
    re-checked);
  - classes with an a/(p+1) component have every coordinate non-integral, so norm ≥ N/(p(p+1)) > 1.
  - So no flatness or Poisson certificate along a single dual vector exists for any C ≥ 2.

## 1. Per lens

### 1.1 Ergodic / ultraproducts / Loeb measure
- **Idea 1: Loeb or ergodic limits (NO side).** Claim: any argument insensitive to a Loeb-null set of lines, or to
  o(p²) incidences, cannot prove even c ≥ 2. Witness: S = a line, which every other line meets once.
  - Screen: correct but **folklore**. It is contained in the wave-24 moments row and in the waves 16–20 conclusion
    ("a NO proof must be exact, arithmetic, use primality"). The proposed "C-nuclei" conjecture was refuted by the
    lens itself (S = a line makes every outside point a 1-nucleus).
  - Kill reason: adds no barrier beyond existing rows; no lemma escapes the Rédei rows.
- **Idea 2: skew-product "band" sets (YES side).** S = {(x, φ(x)+t) : 0 ≤ t < w} ∪ {(0:1:0)}, φ: Z/p → Z/p arbitrary.
  This reduces cap C to a 1-D window problem for the shears φ(x) − mx. A variant uses k graphs with w = 1.
  - Test: simulated annealing, 3–6 M moves per run. Results:
    - bands reach cap 5 at p = 7 (w = 3);
    - nothing at cap 5 for 13 ≤ p ≤ 31;
    - cap 8 at p = 31 (94 and 125 points; the screen re-ran the checker);
    - C = 6 at p = 53 is left with cost 207;
    - k-graphs give cap 5 only up to p = 13.
  - Compare: the repo has c(31) ≤ 5, so bands lose about 3 caps at p = 31.
  - Screen kill reason (heuristic for unstructured φ, rigorous for structured φ):
    - only p^p choices of φ against p² window constraints, so the first moment forces w ≳ log p;
    - for quadratic or bounded-degree φ, Weil gives runs of non-values of length about ½·log₂ p, hence empty windows.
  - Verdict: **refuted as a construction family**.

### 1.2 Coding theory
- **Idea 1: mod-p codes and Schur powers.** See §0. Solid, but it is a barrier, not a route.
- **Idea 2: signed lattice relaxation R1.** Find y ∈ Λ ∩ [1,C]^N, i.e. integer multiplicities m of any sign with all
  line sums in [1, C].
  - Properties: R1 is a relaxation (R1 infeasible ⇒ NO); it keeps c ≥ 4; it is integer, so it escapes
    Tarski–Seidenberg; it is feasible with C = 4 at q = 3^r.
  - Test (CP-SAT, 1 core): full R1 with m ∈ [−1, 2], C = 4, 330 s gives UNKNOWN at p = 11 (where c(11) = 4 is known)
    and at p = 13; C ≤ 3 is INFEASIBLE at p = 5, 7, 11. Singer-subclass runs at p = 13, 19, 31 (index 61, 127, 331),
    60 s each: C = 4 UNKNOWN everywhere; C = 5 OPTIMAL at p = 13 (the signed solution has no negative entry) and 0/1
    OPTIMAL at p = 19.
  - Screen kill reason: single dual-vector certificates are impossible for C ≥ 2 (§0, solid). Geometry-of-numbers
    tools (Banaszczyk, transference) prove existence only, i.e. the YES direction. The CP-SAT runs are uninformative.
  - Status: **certificates refuted; separating power untested numerically**.

### 1.3 Topological combinatorics
- **Idea 1: homology / Fadell–Husseini index gap (YES criterion).** Let Δ_C be the complex of sets with cap ≤ C and N
  the complex of non-blocking sets. The criterion ℓ(Δ_C) > hdim(Δ_C ∩ N) would force a blocking set with cap ≤ C.
  - Test: exact F_2 homology, each run ≤ 10 s. At q = 3, C = 3: ℓ = 5 = hdim. At q = 4, C = 3: ℓ = 6 < hdim = 8.
    So the degree version fails in both YES cases: **refuted**.
  - Equivariant (Z_r-index) version, screen kill reasons:
    - (i) Bruen: every face with ≤ q+√q points is non-blocking, so Δ_C ∩ N contains the skeleton of dimension
      ≈ q+√q; the index would have to come from top-dimensional classes that nothing computes (solid);
    - (ii) the action is free on Δ_C only if a prime r | q²+q+1 exceeds (C−1)(q+1)+1; this fails at q = 16, and
      non-Desarguesian planes have no Singer group;
    - (iii) it yields only finite-q certificates.
- **Idea 2: Singer discrete-log intervals.** S = α⁻¹·[0, L) in Z_N.
  - Test: all units α, primes 5 ≤ q ≤ 127. Best cap: 4, 5, 5, 5 at q = 5, 7, 11, 13; 6 at 17–29; 7 at 31–59; 8 at
    61–109 (7 at 71); 9 at 113 and 127. So the cap grows like ≈ 1.85·ln q. Random (q+1)-subsets give 7 at q = 127.
    The screen re-checked the values at q = 5, 7, 13, 31 independently.
  - Verdict: **refuted** (log growth, worse than random).
- Side result: c(PG(2,3)) = 3 (§0).

### 1.4 Arithmetic geometry and character sums
- **Idea 1: Frobenius coset / exceptional covers (YES side).** A fixed algebraic recipe of cap ≤ C would need a twisted
  coset σG_g ⊂ G_a ≠ G_g whose elements all fix between 1 and C points. Lemma L1 claims G_a = G_g for unions of
  plane curves.
  - Test (mu4.py, μ4–K_r family, generic lines, cap 9, the 48 primes p ≡ 1 mod 4 in 101..677): 1840 good r observed
    against 1888 predicted by independent phases. For p ≥ 400: 572 against 471. Per-prime spread is large (397: 6 vs
    34). The per-s failure rate is 0.016–0.036 and stable, so the family dies like e^{−≈0.006p}.
  - Screen kill reason:
    - L1 is **false as stated**: ∏S_{d_i} is not self-normalising when two components have equal degree;
    - the conclusion still holds, but only via AGY (already row 33) and A01;
    - the remaining object (joint Katz equidistribution of Jacobi sums J(χ^r, χ̄)) is already listed open in row 33,
      and it concerns only the K_r/μ_m family.
- **Idea 2: factorial-moment LP up to order C (NO side).** The constraints are the identities m₁ = σ, m₂ = σ² plus
  Poisson-type lower bounds m_r ≥ (1−ε)σ^r for r ≤ C on support {1..C}.
  - LP result: feasible for C = 5..12. Windows: σ ∈ [1.41, 3.58] at C = 5, [1.31, 5.78] at C = 7, [1.24, 6.81] at
    C = 8.
  - Witness data (18 witnesses, p = 41..677): m₃/σ³ ∈ [0.912, 1.096], m₄/σ⁴ ∈ [0.680, 1.207].
  - Screen kill reason: **tautological**. m_{C+1} = 0 by definition, and a truncated Poisson law meets every
    constraint of order ≤ C. This refines row 29 by one sentence; it is not a lead.

### 1.5 Algebra / representations
- **Idea 1: δ_irr reduction.** δ_irr(p) is the least degree of an absolutely irreducible curve whose F_p-points block.
  - Claim: YES ⇒ δ_irr = O(√p), via interpolating S in degree ≈ √(2s) plus an unproved "Bertini with base points"
    lemma (b). Contrapositive: δ_irr/√p → ∞ ⇒ NO.
  - Test: interpolation through repo witnesses at p = 41 (D = 13, 3/3 absolutely irreducible), 101 (D = 24) and 139
    (D = 29). D/√p is 2.03–2.46, and all loads of Γ(F_p) lie in [1, 12]. The screen accepts the certificates; the
    curves were not recomputed independently.
  - Screen kill reason:
    - the curve does not keep the cap (up to ≈ √(2Cp) by Bézout), so δ_irr = ω(√p) is strictly stronger than NO;
    - it is contradicted up to √(log p) by the random constructions combined with (b);
    - it is the AGY heuristic (arXiv:2208.13299);
    - Stöhr–Voloch gives ≈ Dp/2 points, compatible with blocking.
  - Verdict: **refuted as a route**; the curve data are off-topic for #1159.
- **Idea 2: mixed torus F_{p²}^* ⊂ PGL(3,p).**
  - Test: CP-SAT, all orbits of size d ≥ p/4, K = 6, 7, at p = 41, 53, 61, 73, 83, 101 gives INFEASIBLE (solver
    verdicts, no certificate). At p = 61 it is still infeasible up to K = 10. Small groups (d = 12, 24) give cap 6
    at p = 41 (124 points) and p = 53 (151 points), no better than known.
  - Verdict: **dead family** (few-orbit row). Heuristic: no structural infeasibility lemma was proved.

### 1.6 Statistical physics
- **Measurement (computed; the screen re-checked the logic but did not re-run it):** the repo witnesses at p = 41, 113, 139, 191, 199 are "locked".
  - Each has 0 removable points, 0 addable points and 0 one-for-one swaps, and every point of S lies on ≥ 2 tangents.
  - Exceptions: p = 59 has 150 addable points, p = 89 has 40, and p = 233 has 1 addable point and 2 swaps.
  - At p = 191 there is an excess of full lines (3276 lines with 7 points against 2275 with 6).
- **Idea: locked first moment as a calibrated predictor.** Screen kill reason: restricting to locked configurations
  can only lower E. The wave-24 gap is an underestimate (700 vs E_fixr = 3.3 at (101, 7, kr:3); 196 vs 0.004 at
  (197, 7, kr:19)), so calibration within a factor of 10 is impossible. Locking is explained by density: the
  expected number of addable points is ≈ 10⁻³ at p = 191 (heuristic).
- **Five side routes, all dead:**
  - MacWilliams mod p is vacuous;
  - Chevalley–Warning with restricted variables fails its degree condition by a factor of ≈ pC;
  - orbit congruences under an elation group of order p give |Sol| ≡ 0 mod p (empty);
  - the Bethe/replica fixed point equals the annealed count, so it is blind to primality;
  - locking count constraints add O(1/p) to the moment LP.

### 1.7 Unconventional constructions
- **Idea 1: Rédei-transversal decomposition.** S = ∪A_i, each A_i a function graph that is exactly a transversal of
  the pencils at its undetermined directions Π_i, with loads ≤ B. This needs N_B(p) ≥ εp.
  - Test: CP-SAT, 60 s per case. N_3 = 1, N_4 = 2 at p = 11; N_3 = N_4 = 2 at p = 13 (both OPTIMAL). Only timeouts
    for p ≥ 17.
  - Screen re-test: annealing (3 restarts × 20k swaps). B = 4: N = 2 at p = 11, 13, 17 and N = 1 at p = 19–37. At
    p = 31, N = 1 even for B = 5, 6, 8.
  - Screen kill reason: no example with N_B ≥ εp; the reduction is only "⇒"; B = 2 is Segre (N_2 = 1); the barrier
    lemma N_B = O(log p) would block only this self-made mechanism.
  - Verdict: **refuted** as a construction (heuristic, solver data).
- **Idea 2: Singer segments × cosets (Bohr sets in the Singer group).** S = θ⁻¹(eZ_n + [0, L)).
  - Test: exhaustive over θ and over divisors e ≥ p/8. Minimum segment cap: 5, 5, 6, 7, 7, 8, 8, 8, 9 at
    p = 7, 13, 17, 31, 41, 61, 101, 151, 199. Coset versions give cap 6 at p = 67, 79 (known singer:d sets) and 8–9
    at p = 101..191. The screen re-checked p = 7, 13, 17 independently.
  - Kill reason: dominated by known singer:d witnesses (cap 5 at 41, 7 at 163 and 191); lottery behaviour.

### 1.8 Reformulations (meta)
- **Idea 1: additive reformulation in Z_N.** c(PG(2,q)) ≤ C iff the Singer difference set D has an additive
  complement S with r_{S−D} ∈ [1, C]. This is a reformulation, not a reduction (no theorem on bounded-multiplicity
  complements of a perfect difference set was found).
  - Test: Singer progressions λ⁻¹[0, L), all λ mod {±p^i}. Minimum cap: 4, 5, 5, 5 at p = 5, 7, 11, 13; 6 at 17–29;
    7 at 31–59; 8 at 61–101 (7 at 71); 9 at 127; 8 at 151; 9 at 197.
  - Random baseline: 29 → 5, 53 → 6, 97 → 7, 151 → 8, 197 → 8. The cap-5 set at p = 13 adds nothing, since
    c(13) = 5 is already settled in the repo.
  - Screen kill reason: polynomial-size families (q^{O(1)} members) fall under the first-moment barrier (wave 15
    row); rank-2 progressions do too.
- **Idea 2: biased Spencer / constructive rounding.**
  - Heuristic first-moment argument: on a random d-regular bipartite graph with d = √n, the cap is ≳ log d w.h.p.,
    so a "parametric" biased Spencer is false.
  - Screen kill reason: this is the known tightness of the log factor (Spencer, Banaszczyk, Lovett–Meka). The claimed
    consequence "must use λ = 1 non-spectrally" is muddled, because λ = 1 is AAᵀ = qI+J. The proposed Lovett–Meka
    experiment cannot separate PG(2,p) from random.

## 2. Final judgement

None of the eight lenses yields an idea that (a) passed its screen, (b) could lead to a proof of YES or NO, and
(c) is not already covered by BARRIERS_INDEX. Wave 26 confirms the index's joint conclusion: a NO proof must be exact
and arithmetic and use primality. Density, Loeb or ergodic limits, moments to any order ≤ C, mod-p codes,
polynomial-size families and bounded-complexity recipes are all blocked. Every screen put the probability of an
answer to #1159 at ≤ 1–2 %.

## 3. Kept for later (tests or directions, not leads)

- **R1 against 0/1 with lsinv.** Run compute/lsinv in dfs mode on K_r/Singer subclasses, allowing orbits of weight
  −1, and compare with the wave-24 census (p = 199..397, C = 7).
  - If R1 finds solutions where 0/1 is EXHAUSTED, R1 is too weak and dies.
  - If R1 stays EXHAUSTED, we get data only, with no certificate in view (the K_r barrier, row 33, already covers
    the subclass).
  - Probability of leading to #1159: ≤ 1 %.
- **Borsuk–Ulam direction.** (F_p, +) = Z_p acts freely on spheres, but (Z_3)^r with r ≥ 2 acts freely on no sphere
  (Smith theory). A test map whose zero is a heavy line would therefore see primality, consistent with
  c(PG(2,3^r)) = 4 for r ≥ 2. No candidate map exists: this is a direction only.
- **δ_irr data.** Certified absolutely irreducible blocking curves with D/√p ≈ 2.0–2.5 at p = 41, 101, 139. They are
  of interest for curve geometry (they improve the empirical upper bound of AGY from 65 to 13 at p = 41), but are
  off-topic for #1159.
