# Wave 33: cross-wave synthesis and proof architecture (W33-synthesis)

Status: research memo, reviewed (review.md); reformulation, not a reduction: S*(C) is equivalent to NO_C at large primes (vacuity), the Closure Lemma is a routine extension of W1-A01-defin / AGY Thm 3.1, and the "algebra is a handicap, no extremal principle gives S*" argument is refuted for subsets (thinned curve unions beat m_K at p = 307); no route to proof. Review edits 1–7 are applied below.

Lens: read the whole barrier index, the TRIED_LOG table of contents and the memos of waves 24–33. Produce
(1) a map of the logical forms a NO proof can take, each with its blocking barrier(s) and the exact hypothesis
that would have to be added; (2) the weakest single inverse statement S* that closes NO for all large primes
together with a known prime-field theorem, plus evidence for and against it from the repo's witnesses;
(3) the same for YES; (4) a ranked list of five untried attacks, each with a falsifiable first step.

Labels: **solid** (proved here, or a direct consequence of a cited theorem, with the citation), **solid mod X**
(solid if the cited result X holds as stated), **heuristic**, **data** (finite computation, solver verdicts
without certificates unless said otherwise), **refuted**.

Compute: about 50 CPU-minutes, one core, nice 19 (most of it in two SAT runs whose time limits did not
trigger; see §6). Scripts are in `scripts/`, outputs in `out/`. Input point sets were read unchanged from earlier
wave directories (paths in `scripts/run_cover.sh`, `scripts/run_kappa.sh`). `scripts/pg.py` is a copy of
`2026-12-12_wave30_closure/scripts/pg.py`.

---

## 0. Summary

1. **Map (§2).** Seven logical forms of a NO proof were examined. Each is blocked by a barrier already in the
   repo, and every barrier is lifted by adding one hypothesis. Two of these hypotheses recur under different
   names: (H1) "bounded loads force a structured object of size ≍ p" and (H2) "the certificate contains an
   arithmetic constraint that is not polynomial in q on bounded types". (H2) is (H1) in disguise (§2.3). Two
   filters apply to any candidate key lemma (solid):
   - the *characteristic filter*: for cap C, the key lemma must be false in PG(2,p^r) for every odd prime
     p ≤ C − 1 (since c(PG(2,p^r)) ≤ p + 1, W33-type1n Thm A), in char 3 already at C = 4, and in char 2 for C ≥ 6;
   - the *centre filter*: it must act at |S| ≈ 2p..Cp, where D = t₂+…+t_{C−1} ≍ p and no low-excess line or
     clean point is forced (W32-target-cap4).
2. **Prime-side theorem (§3.1, solid mod Entin; AGY Thm 3.1/3.2).** For every union Γ of k distinct
   geometrically irreducible curves of degrees d_i ∈ [2, D], defined over F_p with p > D, the number of lines
   skew to Γ(F_p) is (∏ der(d_i)/d_i! + O_{k,D}(p^{−1/2}))·p² ≥ (3^{−k} − o(1))p².
3. **Closure Lemma (§3.2, solid mod Entin; a routine extension of W1-A01-defin / AGY Thm 3.1, not new).** If
   S ⊆ Γ(F_p) ∪ E with Γ as above (line components allowed, counted in E), all loads ≤ C, and |E| < 3^{−k}p/2, then
   S is not blocking for p > p₁(k, D, C).
4. **S\* (§3.3).** S\*(C): there are k, D, p₀ such that every (1..C)-set S ⊂ PG(2,p), p > p₀ prime, satisfies
   |S ∖ Γ(F_p)| < 3^{−k}p/2 for some union Γ of at most k curves of degree ≤ D. With the Closure Lemma,
   S\*(C) for all C implies NO. S\*(C) is equivalent to NO_C at large p (vacuity), so this is a reformulation, not
   a reduction. As an inverse statement S\*/S\*⁺ is the W30-dichotomy untried variant ("ε-close to a union of
   bounded-degree curves or torus orbits"; also W28-p3-char0 "robust Thm 5"). S\* is *characteristic-free in form*, and all primality sits in the known theorem
   (Entin's hypothesis p > d). That hypothesis is sharp exactly at the known fixed-characteristic families: every
   known bounded-cap family is a union of non-reflexive curves (Observation 3.4).
5. **Evidence (§3.5, data).**
   - For: the q = 27 cap-4 set (54 points) is covered by two cubics (28 + 26 points, `out/cover.txt`). The kr:3
     cap-8 witness at p = 151 consists of 4 cubic curves y z² = c x³ (150 points each) plus 2 vertices
     (`out/kr3_control.txt`), so S\*-structure does occur at a prime with a small cap.
   - Against (in the only form testable at primes): the free prime witnesses (cap 5 at p = 29..43, cap 6 at
     47, 79, cap 8 at 101, cap 9 at 151) have a best cubic share of 0.04–0.28 and a best 2-cubic share
     0.07–0.52, equal to random controls of the same size (e.g. p = 101: 0.062/0.119 against 0.057/0.114).
   - Pencil concentration κ: maximal at q = 9, 27 (26 of 28 lines through one point have load 3, ratio 0.93)
     and at random level at every prime witness (ratio ≤ 0.59 for p ≥ 23, at most 3 lines above the random
     control) (`out/kappa.txt`).
   - Entin in action: the char-3 two-graph set {y = x³} ∪ {y = νx³} ∪ {(0:1:0)} has 0 skew lines at q = 27 and a
     skew fraction of 0.107–0.133 (≈ 1/9) at p = 29, 101, 233, 1009. Four random cubic graphs y = c_i x³ already
     block every non-vertical line in 1 of 300 trials at p = 233, but have at least 5376 skew lines
     (0.43·N/81) in 60 trials at p = 1009 (`out/eta.txt`).
6. **Vacuity (§3.3, solid, elementary).** Every inverse statement whose structured alternatives are killed at
   primes is equivalent to NO_C for large p, because under NO it holds vacuously. S\* can therefore be tested
   non-vacuously only where bounded caps exist: in fixed characteristic (PG(2,3^r), PG(2,2^r), PG(2,5^r)) and at
   small p. This is the most useful consequence for the next waves (attack 1).
7. **Full curve sets vs random-like sets (§3.6).**
   - Solid mod Entin: a full union S = Γ(F_p) of reflexive curves with all loads ≤ K has asymptotic skew fraction
     at least σ_alg(K) = min ∏ der(d_i)/d_i! over Σd_i ≤ K, which is 0.25, 0.167, 0.111, 0.083, 0.056, 0.037 for
     K = 4..9.
   - Heuristic: the two-moment maximum-entropy law gives a smaller skew fraction, m_K = 0.184, 0.109, 0.063,
     0.036, 0.020, 0.011 (`out/maxent.txt`).
   - So at large primes *full* curve sets are worse than random-like ones. This does not extend to S\*, which is
     about subsets S ⊆ Γ(F_p) ∪ E: subsets of k curves are bounded below only by 3^{−k} and can beat m_K. Reviewer
     test: at p = 307, unions of 7 general cubic graphs thinned to loads ≤ 12 have skew fraction 0.0007–0.0008,
     below m₁₂ = 0.0016 and 16× below σ_alg(12). Whether an extremal or variational principle forces S\* is
     therefore an open question (the earlier claim "no extremal principle can produce S\*" is REFUTED as an
     argument). The W28-p4 local-search floors cross m_K at p ≈ 91, 144 and 233 for K = 5, 6, 7.
8. **YES (§4).** A YES family must at once:
   - escape the Closure Lemma for every (k, D);
   - avoid bounded-index torus invariance (Theorem K/K\*) and p-elements in its stabiliser;
   - beat every parametric (LLL, nibble, SR) method;
   - control all p² loads by an exact mechanism, not a statistical one;
   - and, for YES as stated, exist in every projective plane.

   No mechanism of that kind is known. The only unexcluded structured candidates are Singer orbits of order ≍ p
   (conditional on Conjecture J) and descriptions that grow with p (empirically random-like).
9. **Pencil subproblem (§5, attack 2, data).** Shape A: S has a point O through which every line but one has
   load 3, |S| = 2p + 1. Shape B: the two-graph shape with |S| = 2p, in which two lines through O are not of load 3.
   - Shape B, C = 4: SAT at q = 9; UNSAT at q = 5, 7; no verdict at q = 11, 13, 17, 27 (75 s external kill;
     CaDiCaL).
   - Shape A: SAT at (q, C) = (5, 4) and (11, 5); UNSAT at (7, 4); no verdict at q = 9.
   - The looser "Boros shape" (1 or 2 affine points per vertical line) was already run by W33-type1n Prop F: SAT
     at (7,4), (11,5), (13,5), (13,6).
10. **Five ranked attacks (§5):** (1) test S\* where it is non-vacuous (fixed characteristic); (2) the
    pencil-uniform subproblem at the window centre via direction spectra; (3) Chebotarev skew density uniform in
    degree up to p^θ (enlarges the kill class); (4) the robust constant e_K(p)/N against m_K (Gibbs test);
    (5) explicit closure constants p₁(k, D, C) for general (non-monomial) curve unions.

**ROUTE TO PROOF: no.** S\*(C) ("bounded loads ⇒ almost all of S lies on boundedly many bounded-degree curves")
is equivalent to NO_C at large p (vacuity), so this is a reformulation, not a reduction. The prime side of the
argument is a known theorem (Entin/AGY plus the Closure Lemma, a routine extension of W1-A01-defin). S\* itself has
no mechanism. Full curve sets cost skew lines at primes (σ_alg(K) > m_K), but thinned subsets of curve unions can
beat m_K, so whether an extremal principle forces S\* is open. The prime witnesses show no k ≤ 2, D ≤ 3 curve
structure above the random level.

---

## 1. Inputs read

- `BARRIERS_INDEX.md` in full (69 rows, waves 16–31).
- The TRIED_LOG table of contents in full, and its "Untried variants" list (26 items).
- The memos of waves 24–33, at least their summaries and verdicts; in full for wave 32 (classify_small,
  target_cap4, vosper_critical, mobius_helfgott, polychromatic, program_search) and for the two wave-33 siblings
  (sdp_prime_axioms, type1n_primepowers).
- AGY arXiv:2510.15332 v2, §1 and §3 (statements of Thm 1.2, 1.3, 3.1, 3.2), read on arXiv on 12 Dec 2026.
- Repo notation: c(Π), (1..C)-set, t_j, s = |S|, N = p² + p + 1, e_K (W2-amplif), "window centre".

---

## 2. Map of the logical forms of a NO proof

### 2.1 The table

Each row gives: the canonical shape of the argument, the attempts in the repo, the barrier, and the hypothesis
that would have to be added for the form to close. Column "≡NO?" says whether the added hypothesis is itself as
strong as NO (circular).

| # | Form | Canonical shape | Repo attempts (IDs) | Barrier(s) | Hypothesis that must be added | ≡NO? |
|---|---|---|---|---|---|---|
| F1 | Density / counting | Linear or semidefinite constraints on counts of bounded types (t_j, point profiles, flags, ≤ 6-point types), with infeasibility via Farkas | W1-A03-T2, DS2-a03lp, W5-sdp, W6-arith, W8-flag, W14-A22count, W26-momentLP, W29-violcost, W33-sdp-prime-axioms, Q13 counting | Moments give c ≥ 4 only (W24). Tarski–Seidenberg: feasible at q = 3^r ⇒ feasible for all large real q (W19). Prime-only counting axioms (Blokhuis, Ball t-fold) have Θ(p²) slack at the centre (W28-p6, W33-sdp) | A row that is *not* semialgebraic in q on bounded types: types of size → ∞ with p, or an arithmetic predicate (e.g. "char > C") that cuts the closed-form two-graph type t = (2q(q−1)/3 + 2, q, 2(q−1), (q−1)(q−3)/3) out of the feasible region | yes in practice: the only known such rows come from size-p sub-configurations (H1) |
| F2 | Local-to-global | Every (1..C)-set contains a bounded configuration that is not realisable in char p | W19-proofmining, W20-gadgets, W30-closure, W31-ultra-approx | Lemma LE: bounded local configurations extend (≤ 6 literals at cap 4, heuristic beyond). Local genericity holds for every set (W20). Closure depth D(p) = Θ(log log p), and c is not a function of D | Configurations of unbounded size (≥ ω(1), e.g. closure depth ≳ log log p) that must be realised inside S, plus their non-realisability at primes | yes: "S forces an unbounded configuration" is H1 |
| F3 | Algebraic / polynomial | Rédei / Szőnyi–Weiner / Stepanov / Nullstellensatz / Wronskian / BMY / mod-p codes applied to S | W8-redei, W16–W18, W20-bmy, W26-coding, W28-p1/p2/p6, W30-stepanov, W31-bbm, W31-directions, W32-target-cap4 | 2/3 barrier (Δ implied by counting for s ≥ (5q+w+5)/3 + 1). Weight-linear blindness (C_p^{*2} = F_p^N). Upper Rédei empty in the window for p > p_C. r = 4 neutrality. Lemma T\* void at the centre (no clean points when D ≈ 3p) | A low-excess object at the centre: a line with e ≤ 2(p+1−w)/3; or ≥ (5/9+ε)p clean points on a line; or a p-subset with ≤ (p+1)/2 determined directions | yes (W31-directions Prop 2.1: the direction version is equivalent to NO) |
| F4 | Group / symmetry | A (1..C)-set has a large stabiliser; symmetric sets are excluded | W14-A17p, W15-lemmaP, W25-theoremK, W28-p5-torusK, W31-modcount (Theorem D) | Excludes only symmetric S. Centre witnesses have stabiliser ≤ 2 (W32 L4). p³ \| N(p,C) is satisfied by N = 0. Singer of order ≍ p needs Conjecture J | A symmetrisation principle: existence of a (1..C)-set ⇒ existence of an H-invariant (1..C′)-set, H a torus or Singer subgroup of bounded index | no, but no mechanism is known and the data are against it |
| F5 | Additive-combinatorial inverse | Bounded loads ⇒ small doubling / energy / critical pairs ⇒ Freiman/Vosper/BSG structure ⇒ contradiction | W30-sumproduct (Thm F, T), W30-dichotomy, W31-entropy, W32-vosper, W32-mobius | Barrier F-energy: cap-implied energy bounds lie above the random level. Theorem T: sum-product holds at intermediate scales in F_{3^r}, so prime sensitivity must sit in the structure step. Bounded loads give expansion, not criticality. Increments along pencils are pinned | A *super-random* lower bound on an additive statistic forced by blocking (e.g. E₊(S ∩ chart) ≥ (1+ε)·random), or an inverse theorem for a collinear-correlation deficit at density 1/p | yes (H1) |
| F6 | Analytic / probabilistic | Spectral, discrepancy, LLL, entropy, containers, ergodic or ultraproduct limits | W24, W26-ergodic-loeb, W31-ultra-approx, W31-entropy, W32-polychromatic, Nie 2609.07736 | AAᵀ = qI + J, so spectral data are blind. Parametric blindness (W32 Prop 5): hypotheses read only degrees and codegrees, so the arguments give upper bounds O(log q) only. Containers are field-agnostic. Loeb limits are defeated by S = a line | An input using F_p beyond second order, e.g. a character-sum identity for an object determined by S. Known only when S is algebraic or torus-invariant (Weil, Entin, Theorem K) | yes: it reduces to "S is algebraic", i.e. S\* (§3) |
| F7 | Computational induction / transfer | Finite verification at p ≤ p₀, plus a transfer to all p | Q13 pipeline (c(13) = 5), W10-q17, W31-q17-route | No map between planes of different prime orders. Certificates that are polynomial in q are impossible (W19). q = 17 costs ≥ 2·10⁵ core-hours | A uniform-in-p certificate family whose dependence on p is not polynomial, or an inductive step p → p′. None is known | no, but no candidate exists |

### 2.2 Two filters for any key lemma (solid)

**Lemma 2.1 (characteristic filter).** Let L(C) be a statement of the form "PG(2,q) contains no (1..C)-set for
every q in a class Q". If Q contains p^r with r ≥ 2 and an odd prime p ≤ C − 1, then L(C) is false. The same
holds if Q contains 2^r (r ≥ 2) and C ≥ 6, or 3^r (r ≥ 2) and C ≥ 4.

*Proof.* W33-type1n Theorem A (proved and verified there for q ≤ 729): c(PG(2,p^r)) ≤ p + 1 for odd p and r ≥ 2,
and c(PG(2,4^s)) ≤ 5. W33-type1n Theorem B: c(PG(2,2^r)) ≤ 6. W33-type1n Theorem A with p = 3, plus the moment
lower bound c ≥ 4 (order ≥ 5): c(PG(2,3^r)) = 4 for r ≥ 2. (The two-graph sets {y = ±x³} are (1..4)-sets only for r
odd, W30-sumproduct.) These characteristic-level bounds are probably classical (Boros; Bruen–Fisher;
Illés–Szőnyi–Wettl), not found in the repo before W33-type1n. ∎

So a NO argument for cap C must use char(F_q) ≥ C (odd case) as a hypothesis. A primality hypothesis is more than
is needed, but "q prime" is the natural class where char → ∞. Entin's hypothesis p > d (§3.1) has exactly this
shape. W33-type1n D adds that F_p-linear structure always costs a line of load ≥ p + 1, so additive mechanisms
vanish once p > C.

**Lemma 2.2 (centre filter; restated from W32-target-cap4 Prop 2.1 and §5, solid there).** For C = 4 and p ≥ 31,
every polynomial lemma of the repo (Δ, P, T\*, Ball on U) is void inside the W1-A03-T1 window
(2s − 4p − 5)² ≤ 16p + 17. For C ≥ 5, every Ball row has excess Θ(p²) at the centre (W33-sdp Thm 2). A key lemma
must therefore have content at s ≈ 2p..Cp, where t₂ + … + t_{C−1} ≍ p.

### 2.3 What the rows have in common

Rows F2, F3, F5 and F6 each need a *structured object of size ≍ p* forced by the loads (H1). Row F1 needs a
constraint that is not polynomial on bounded types (H2). Every such constraint known in the repo arises from a
sub-configuration of size ≍ p: Rédei directions, Blokhuis/Ball applied to derived sets, Lemma T\*'s cube
directions. So (H2) reduces to (H1) in practice. Rows F4 and F7 are not circular, but they have no mechanism
(F4) or no transfer principle (F7). This is the precise form of the wave-30..32 conclusion
"bounded loads ⇒ intermediate-scale structure is the missing step". §3 makes it quantitative.

---

## 3. The weakest inverse statement S\*

### 3.1 The known prime-field theorem

**Theorem E (Entin, as quoted in AGY arXiv:2510.15332, Thm 3.2; AGY Thm 3.1).** Let Γ ⊂ P² be a reflexive
plane curve over F_q with geometrically irreducible components Γ₁, …, Γ_m of degrees d_i, and let U be the set
of lines not tangent to Γ. For each conjugacy class 𝒞 of S_{d₁} × … × S_{d_m},

  #{L ∈ U(F_q) : Frob(Γ ∩ L) = 𝒞} = |𝒞| / ∏ d_i! · q² (1 + O_{deg Γ}(q^{−1/2})).

A geometrically irreducible curve of degree d < p is reflexive (AGY, citing [17] there).

**Lemma 3.1 (solid, elementary).** der(d)/d! = Σ_{j=0}^{d} (−1)^j/j! ≥ 1/3 for every d ≥ 2, with equality
exactly at d = 3. Hence, under the hypotheses of Theorem E with all d_i ≥ 2, the density of lines skew to Γ
(Frobenius a derangement on every component) is ∏ der(d_i)/d_i! ≥ 3^{−m}.

### 3.2 Closure Lemma

**Lemma 3.2 (solid mod Theorem E).** Fix k, D, C. There is p₁(k, D, C) such that the following holds for every
prime p > p₁. Let S ⊂ PG(2,p) have all line loads ≤ C. Suppose S ⊆ Γ(F_p) ∪ E, where Γ is a union of at most k
geometrically irreducible curves of degree ≤ D (lines allowed) and |E| < 3^{−k}p/2. Then some line misses S.

*Proof.*
- Put each line component ℓ of Γ into E; this adds |S ∩ ℓ| ≤ C points per component.
- Let Γ′ be a geometrically irreducible component that is not defined over F_p. Its F_p-points lie in
  Γ′ ∩ σ(Γ′), where σ is Frobenius, so there are at most D² of them by Bézout; put them into E.
- The rest Γ₀ is a union of m ≤ k geometrically irreducible curves over F_p of degrees in [2, D]. Each is
  reflexive since p > D.
- By Theorem E and Lemma 3.1, at least (3^{−m} − c_{k,D} p^{−1/2}) p² lines are skew to Γ₀(F_p).
- The enlarged E has fewer than 3^{−k}p/2 + k(C + D²) points. Each point lies on p + 1 lines, so E meets fewer
  than (3^{−k}p/2 + k(C + D²))(p + 1) of those lines.
- This is less than (3^{−k} − c_{k,D}p^{−1/2})p² once p is large. ∎

Remark. Lemma 3.2 is the robust form of AGY Thm 1.3/3.1 (AGY: E = ∅). The same split (rational lines /
non-geometrically-irreducible components via Bézout / reflexive components via Entin) is W1-A01-defin; the only
addition is the exceptional set E, a one-line extension. The constant in O_{d̃} must be uniform over all curves of
degree ≤ kD, which AGY's statement gives. Theorem E's product formula carries the joint-independence (full product
monodromy) content implicitly, as quoted by AGY. The threshold 3^{−k}p/2 is sharp up to a
constant factor for this proof: if E has about 3^{−k}p points, they can in principle block all the skew lines.

### 3.3 The statement, and in what sense it is weakest

> **S\*(C).** There are k = k(C), D = D(C) and p₀ such that for every prime p > p₀ and every (1..C)-set
> S ⊂ PG(2,p) there is a union Γ of at most k geometrically irreducible curves of degree ≤ D with
> |S ∖ Γ(F_p)| < 3^{−k}p/2.

**Proposition 3.3 (solid mod Theorem E).** If S\*(C) holds for every C, then c(PG(2,p)) → ∞ along the primes.
(S\* and S\*⁺ as inverse statements are the W30-dichotomy untried variant and W28-p3-char0 "robust Thm 5".)
*Proof:* Lemma 3.2 with the given k, D. ∎

Why this is the weakest *closable* form:
1. *Covering, not correlation.* "δp points of S on one curve" cannot be closed. The leftover S ∖ Γ need not
   block anything, and a density-increment iteration is pinned along pencils (W30-dichotomy). Covering up to
   3^{−k}p/2 points is the least the Closure Lemma needs.
2. *Kill class.* Entin's class (reflexive curves of bounded degree) is the largest algebraic class with a
   *proportional* skew-line theorem. Theorem K (W25) extends the kill class to at most C monomial orbits
   y = c x^r with r = o(log p). That gives the variant S\*⁺(C): "covered, up to 3^{−k}p/2 points, by ≤ k pieces,
   each a curve of degree ≤ D or a K_r-orbit with r = o(log p)". S\*⁺ needs a robust (proportional) form of
   Theorem K: sketch level, not checked here. Singer orbits of order ≍ p would enlarge the class further only if
   Conjecture J holds (W28-p5, W29).
3. *Characteristic-free in form.* S\*(C) mentions no characteristic. In char 3 it is consistent with all data
   (§3.5). All prime-sensitivity is in Theorem E, whose hypothesis p > d is sharp (AGY: Boros' two curves of
   degree p give cap p + 2).

**Vacuity (solid, elementary).** If NO holds, then for each C there are no (1..C)-sets at large p, so S\*(C)
holds vacuously. With Proposition 3.3, S\*(C) for large p is *equivalent* to NO_C. This is not special to S\*:
every inverse statement whose structured conclusions are killed at primes is equivalent to NO by vacuity. The
meaningful questions are therefore
- (i) whether S\* is the *right* statement: true wherever bounded-cap sets actually exist, including fixed
  characteristic; and
- (ii) whether it has a *mechanism*.

(i) is testable only in fixed characteristic and at small p. (ii) is the open problem.

### 3.4 Observation: every known bounded-cap family is non-reflexive algebra

**Observation 3.4 (solid for the families listed; the list is that of AGY §1, W12, W25, W33-type1n).** Every
known infinite family of blocking sets with bounded maximal load in PG(2,q), q → ∞, is, up to O(1) points, a
union of boundedly many non-reflexive curves:
- Boros / Theorem A: the graphs of y = x^Q and y = νx^Q with Q = p^e. These are strange curves (dy/dx = 0, all
  tangents parallel).
- Bruen–Fisher at q = 3^r: additive graphs; for Q = 3, the cubics y = ±x³.
- Illés–Szőnyi–Wettl in char 2, and W33-type1n Construction B (y = c_i x², q = 2^r): unions of conics in char 2,
  which are non-reflexive (all tangents pass through the nucleus).

In each case the joint Frobenius statistics of the line sections contain no joint derangement, because the
roots of additive polynomials form subspaces. Entin's theorem fails exactly there. At a prime p > D there are no
non-reflexive curves of degree ≤ D. (Families with unbounded cap, such as Baer subplanes and unitals, are not
relevant. The q = 9 Hermitian unital is non-reflexive too.)

So S\* + Theorem E is the architecture that "explains" all existing bounded-cap families and predicts NO at
primes. The open content is only whether bounded caps *force* algebra.

### 3.5 Evidence from the repo's witnesses (data)

**Curve covering** (`scripts/curvecover.py`, `out/cover.txt`). Greedy covering by conics and by cubics, each
found by random (n−1)-point interpolation over GF(q) (n = number of monomials: 6 for conics, 10 for cubics).

*Detection limit.* A curve holding a fraction f of the remaining points is hit with probability ≈ f^{n−1} per
sample. With 20,000 cubic samples the detection threshold is f ≈ 0.40, and with 6,000 it is f ≈ 0.47; for conics
with 10,000 samples it is f ≈ 0.25. *Positive control:* the kr:3 set at p = 151 (4 cubics with f = 1/4 each) was
**not** detected: best cubic 21 points. The direct invariant y z²/x³ shows four classes of exactly 150 points
plus 2 vertices (`out/kr3_control.txt`). The data below therefore test S\* only for k ≤ 2, D ≤ 3.

| set | q | s | best conic | best 2 cubics (fraction) | random control (same q, s) |
|---|---|---|---|---|---|
| Bruen–Fisher / two-graph (W19) | 27 | 54 | 12 | **54 (1.000)** | 34 (0.63) |
| q = 9 sets (5 classes) | 9 | 18, 28 | 8–10 | 18/18, 27/28 | (q = 9 too small: any 9 points lie on a cubic) |
| W16 cap-5 sets (7 sets) | 29–43 | 75–101 | 12–16 | 0.38–0.52 | 0.43 (p = 43, s = 101) |
| cap 6 (W4) | 47 / 79 | 148 / 301 | 14 / 16 | 0.27 / 0.15 | — / 0.17 |
| cap 8, free anneal | 101 | 385 | 16 | 0.12 | 0.11 |
| cap 8, kr:3 | 151 | 602 | 16 | 0.07 (not detected, see control) | — |
| cap 9, free anneal | 151 | 644 | 18 | 0.07 | — |

**Pencil concentration** (`scripts/kappa.py`, `out/kappa.txt`). κ is the largest number of lines through one
point with the same load:
- q = 27: 26/28. The point O = (0:1:0) of the two-graph set: q − 1 lines of load 3.
- q = 9 classes: 8/10 or 9/10.
- Prime witnesses p = 7..47: 4/12 (Klein, on S) to 22/38 (p = 37, off S). Never more than 3 above the random
  control of the same size (largest excess: p = 37 off S, 22 against 19; typical: p = 43, 22/44 against 23/44;
  p = 47, 17/48 against 21/48).

**Chebotarev at work** (`scripts/eta.py`, `out/eta.txt`). The two-graph construction transplanted to primes:

| q | skew fraction | 3^{−2} | max load |
|---|---|---|---|
| 27 | 0 | — | 4 |
| 29 | 0.133 | 0.111 | 5 |
| 101 | 0.108 | 0.111 | 6 |
| 233 | 0.115 | 0.111 | 6 |
| 1009 | 0.107 | 0.111 | 6 |

Four random cubic graphs y = c_i x³ (the kr:3 shape):
- p = 233: mean 641.9 skew lines (N/81 = 670); minimum over 300 random choices **0**.
- p = 1009: mean 12,835 (N/81 = 12,569); minimum over 60 choices 5,376.

So the effective threshold p₁(4, 3, C) of Lemma 3.2 for monomial cubics lies between a few hundred and about 1000.
This agrees with the exact kr:3 census (cap 8 none at 401..997, W25-kr1d).

**Reading.**
- *For S\* (form):* where bounded caps hold in char 3 (q = 27) the set is exactly algebraic. The q = 27 cap-4 sets
  in the repo (the W19 search set; W25-nondesarguesian's enumeration of all additive two-graph sets at q = 27; and
  W33-type1n Thm A sets at q = 81, 243) are algebraic: weak evidence that cap-4 sets there are algebraic. The smallest-cap
  structured prime sets (kr:3, cap 8 at p ≤ 397) are algebraic.
- *Against any quantitative S\* with small p₀:* the free witnesses at the smallest known caps (5..9) carry no
  algebraic structure above the random level. Hilbert genericity is in W30-dichotomy and W32-classify; curve
  shares and κ are here. These witnesses live at C ≍ log p, so they do not refute S\*(C) for fixed C. The data
  exclude only k ≤ 2, D ≤ 3 coverings at the witness primes (and not kr:3-type k = 4 structure, per the failed
  control).

### 3.6 The robust, non-vacuous companion; full curve sets against random-like sets

Write u(S) = (number of lines missing S)/N. By W2-amplif (solid there), NO ⇔ e_K(p) ≥ p^{2−o(1)} for every K.

**Max-entropy constant (heuristic; `scripts/maxent.py`, `out/maxent.txt`).** Every set of size s = μq satisfies
E[x] = μ and E[x(x−1)] = μ² in the limit. Take the maximum-entropy load law on {0..K} with these two moments,
h_k ∝ e^{ak + bk(k−1)}/k!. Its smallest h₀ over μ is m_K (the max-entropy law itself is already in W30-dichotomy
and W1-A06 H5; only the min-over-μ table is new):

| K | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|
| m_K | 0.184 | 0.109 | 0.063 | 0.036 | 0.020 | 0.011 | 0.0058 | 0.0031 | 0.0016 |
| argmin μ | 2.26 | 2.88 | 3.50 | 4.14 | 4.80 | 5.46 | 6.14 | 6.82 | 7.52 |
| σ_alg(K) | 0.250 | 0.167 | 0.111 | 0.083 | 0.056 | 0.037 | 0.028 | 0.019 | 0.012 |

**Proposition 3.6 (solid mod Theorem E).** Let Γ be a fixed union of reflexive curves of degrees d_i ≥ 2 with
all line loads of Γ(F_p) at most K, for p large. Then Σ d_i ≤ K, because the identity class has density
∏ 1/d_i! > 0 by Theorem E, so some line meets every component in d_i rational points. The skew fraction is
∏ der(d_i)/d_i! + o(1) ≥ σ_alg(K) := min{∏ der(d_i)/d_i! : Σ d_i ≤ K, d_i ≥ 2}. The minimum uses cubics,
since the rate der(d)^{1/d}/d!^{1/d} is smallest at d = 3 (0.693), so σ_alg(K) ≈ 3^{−K/3}, while m_K decays like
≈ 0.577^K.

**Consequence (heuristic, restricted to full curve sets S = Γ(F_p)).** σ_alg(K)/m_K = 1.36, 1.53, 1.76, 2.3, 2.8,
3.4, 4.8, 6.0, 7.6 for K = 4..12. At large primes, *full* curve sets lose to random-like sets by a factor that grows
exponentially in K. In char 3 the situation is reversed (two cubics give u = 0 < m₄).

**Correction (review).** S\* covers *subsets* S ⊆ Γ(F_p) ∪ E, not only full curve sets. Subsets of k > K/3 curves
can have loads ≤ K while their skew fraction is bounded below only by 3^{−k}, far under σ_alg(K). Reviewer test
(greedy thinning of unions of k random general cubic graphs y = f_i(x) to loads ≤ K, with add-back and swaps):
p = 307, K = 12, k = 7: skew 0.0007–0.0008 (two seeds), below m₁₂ = 0.0016 and 16× below σ_alg(12) = 0.0123;
K = 12, k = 6: 0.0017–0.0018 (≈ m₁₂); K = 9, k = 5: 0.023 (< σ_alg(9) = 0.037, > m₉ = 0.011); p = 503, K = 12,
k = 7: 0.0019. So S\*-structured sets are not provably worse than random-like ones. The earlier conclusion "S\*
cannot come from an extremal principle" is REFUTED as an argument; whether an extremal principle forces S\* is
an open question.

**Gibbs form G_K (heuristic, falsifiable; already the W30-dichotomy untried variant "a local Gibbs model").** For fixed K, e_K(p)/N → m_K as p → ∞ along the primes. G_K for
every K implies NO. G_K is false at q = 3^r (u = 0 for K = 4).

Data (W28-p4 hard-cap local search, 60 s runs): ê_K/N rises with p and crosses m_K between p = 53 and 101
(K = 5, about 91 by linear interpolation), between 101 and 151 (K = 6, about 144) and between 199 and 251
(K = 7, about 233). Below the crossover, unstructured sets beat m_K: a finite-size effect, since a random-like
set can deviate by about p^{3/2}√log p lines. Above it, short runs stay above m_K, reaching 2.0·m₅, 1.9·m₆ and
1.6·m₇ at p = 401. Short runs give only upper bounds on e_K, so this neither confirms nor refutes G_K.

### 3.7 Verdict on S\*

- S\* + Theorem E is a complete and correct architecture for NO (solid mod Entin).
- It explains every known bounded-cap family (Observation 3.4) and agrees with the q = 27 data.
- S\* has no mechanism. At primes it is vacuous if true (equivalent to NO_C). Prop. 3.6 shows only that full
  curve sets lose to random-like sets; thinned subsets can beat m_K (review), so whether a variational principle
  supports S\* is open.
- Its testable content lives in fixed characteristic: are bounded-cap sets in PG(2,3^r), PG(2,2^r) and
  PG(2,5^r) always algebraic? That is attack 1.

---

## 4. YES: the weakest structural property a family must have

A YES family (S_p) with c ≤ C along the primes must satisfy all of the following.

| # | Necessary property | Source | Label |
|---|---|---|---|
| N1 | For every k, D and large p: \|S_p ∖ Γ(F_p)\| ≥ 3^{−k}p/2 for every union Γ of ≤ k curves of degree ≤ D | Lemma 3.2 (robust AGY) | solid mod Entin |
| N2 | Not invariant under a bounded-index split torus K_r (r = o(log p)) or a bounded-width diagonal group H_{s,t} | Theorem K (W25), K\* (W28-p5) | solid (K), sketch (K\*) |
| N3 | Stabiliser has no element of order p once p ≥ ((C−1)2^{C−2})² | W14-A17p | solid |
| N4 | Not produced by independent PGL placements, SR measures, nibble or random greedy (these give cap ≳ c·ln q: e·ln q for nibble-type processes, (2e−δ)ln q for SR measures) | W2-bulk, W2-pencil, W1-B05, W12-kahn, W26-spencer | solid (as stated there) |
| N5 | Its existence proof cannot use only parameter-level tools (LLL, Beck–Fiala, partial colouring, entropy compression) | W32-polychromatic Prop 5 | solid |
| N6 | Not definable by a short uniform formula (that reduces to N1) | W1-A01, W32-program-search | solid / data |
| N7 | If Singer-invariant with subgroup order ≍ p: requires Conjecture J to fail | W28-p5, W29 | conditional |
| N8 | Its loads must be controlled *exactly*. A deviation of h₀ from m_K by Θ(p²) lines is far beyond the O(p^{3/2}√log p) reach of statistical mechanisms | §3.6 | heuristic |
| N9 | For YES as stated (every plane): the mechanism must exist in every projective plane, so either a uniform argument that uses the plane axioms beyond parameters (none known; N5), or plane-specific constructions for all planes | problem statement + N5 | solid (logic) |

**The weakest single property Y\*.** "An exact, non-statistical mechanism controlling all p² line loads that is
neither reflexive-algebraic of bounded complexity nor a bounded-index torus orbit."

In fixed characteristic the mechanism is non-reflexivity: additive polynomials, whose root sets are subspaces.
At a prime p > C no curve of degree < p is non-reflexive, and over F_p every function has degree ≤ p − 1, so
"algebraic of degree ≥ p" is not a class. No mechanism of type Y\* is known in any prime plane. The remaining
structured candidates are:
- Singer orbits of order ≍ p (one- and two-orbit censuses: family minimum ≥ 10 on 701..2003, W25b; random-line
  model predicts the family stops blocking around 10⁴–10⁵);
- descriptions that grow with p (W30-yes-recursive: they collapse to the random capped fill);
- unions mixing structured pieces with repairs. By Lemma 3.2, repair needs ≥ 3^{−k}p/2 points, which is itself
  a positive-proportion blocking problem (self-similar).

N9 is worth stating plainly. Even a YES construction for all PG(2,p) would not answer #1159 positively without
the non-Desarguesian planes, and every plane-uniform tool in the repo is parametric.

---

## 5. Ranked next attacks (untried; each with a falsifiable first step)

Ranking criterion: how much the outcome changes the architecture of §2–§4, per unit of cost.

**1. Test S\* where it is non-vacuous: is algebra forced in fixed characteristic?**
- Statement to test, S\*_char(3): every cap-4 blocking set of PG(2,3^r) (r ≥ 3) has all but O(1) points on ≤ 2
  curves of degree ≤ 3 (or ≤ 3^{r−1}, Bruen–Fisher type). Also cap-5 sets in PG(2,81), cap-5/6 in PG(2,25),
  PG(2,125) and cap-6 in PG(2,2^r).
- First step (low cost, hours): unconstrained hard-cap tabu search for cap-4 sets in PG(2,27) from ≥ 50 random
  starts, and for cap 5 in PG(2,81). Classify every hit by `curvecover.py` (2-cubic share) and `kappa.py`
  (κ = 26/28 for the known set), and add a degree-Q additive-graph detector (or vertex-κ), since at q = 81 the
  Q = 9 Thm-A sets lie on curves of degree 9, which `curvecover.py` cannot see.
- Falsifier: a cap-4 set at q = 27 or 81 with κ at random level, no cubic carrying ≥ 40% of its points, and no
  covering by boundedly many degree-Q additive graphs. Then
  S\* is false in char 3, so the inverse step itself must use p > C. That would demote the whole §3 architecture
  and point back to prime-only structure statements.
- Supporter: every hit is algebraic or reflexivity-defective.
- Repo status: W25-nondesarguesian enumerated all additive two-graph sets at q = 27, and W33-type1n Thm A gives
  cap-4 sets at q = 81, 243; the W19 set came from a biased search. Unconstrained search at q = 27 seems untried
  (W30-sumproduct ran CP-SAT at q = 25, 49, 121 only); not tried as a classification question.

**2. The pencil-uniform subproblem at the window centre (C = 4).**
- Statement P4(p): PG(2,p), p prime ≥ 11, has no (1..4)-set S with a point O such that every line through O but
  one has load 3. This is shape A, |S| = 2p + 1, all vertical lines with 2 affine points. Shape B is the
  two-graph shape: one vertical line with 1 affine point, |S| = 2p.
- In coordinates, S = {O} ∪ graph(f) ∪ graph(g) with f, g : F_p → F_p and f(x) ≠ g(x) (shape A). Put
  F(m,b) = N_f(m,b) + N_g(m,b), where N_f(m,b) = #{x : f(x) − mx = b}.
- Per-direction identity (solid, elementary, any field): Σ_b F = 2p and
  #{b : F(m,b) ∈ {2,3}} = D(m) = 2p − R(m)/2, with R(m) = r_f(m) + r_g(m) + 2c(m) and Σ_m D(m) = 2p.
  Here r_f(m) counts ordered pairs x ≠ x′ of f-slope m, and c(m) counts pairs (x, x′) with
  f(x) − g(x′) = m(x − x′).
- Prime input: the direction spectrum of every transversal h ∈ {f, g}^{F_p}: Rédei / Lovász–Schrijver
  (≥ (p+3)/2 directions unless affine) and Gács' gap (next value ≥ ⌊2(p−1)/3⌋ + 1).
- In char 3 the transversal x³ determines only (q−1)/2 directions, which is why the char-3 set exists (W33-sdp
  §5). Counting all 2^p transversals at once is too weak (bijective choices number ≤ 2^{p/2} per direction;
  checked here by hand). The proof must use specific transversals.
- Data here (`out/sat_pencil3.txt`, CaDiCaL, no proof logging):
  - shape B, C = 4: SAT at q = 9; UNSAT at 5, 7; no verdict at 11, 13, 17, 27 (75 s external kill; q = 27 is SAT
    by construction, so 75 s is far too short);
  - shape A: SAT at (5, 4) and **(11, 5)** (so the C = 5 analogue is false at p = 11); UNSAT at (7, 4); no verdict
    at q = 9 (killed).
  - Partial repeat: W33-type1n Prop F already ran SAT on the looser "Boros shape" (1 or 2 affine points per
    vertical line) and found it SAT at (7,4), (11,5), (13,5) and (13,6); its reading is that the shape does not
    separate primes from prime powers at SAT scale.
- First step (medium): decide shape A and shape B at p = 11, 13, 17, 19, 23 for C = 4 with DRAT-certified
  cube-and-conquer. Instances have p² variables, with symmetry x ↦ ax + c, y ↦ y + mx + d.
- Falsifier: a shape-A or shape-B (1..4)-set at some prime ≥ 11. That kills the subproblem and shows that the
  char-3 local shape is available at primes.
- Then the stability step: κ ≥ (1 − δ)(p+1) ⇒ contradiction, as a first theorem that uses primality at the
  centre. It is not NO itself: witnesses have κ ≈ 0.4–0.5.

**3. Chebotarev skew density uniform in degree (enlarging the kill class).**
- Statement T_θ: for k fixed and every union Γ of ≤ k geometrically irreducible curves of degree
  ≤ p^{θ(k)}, at least c_k p² lines are skew to Γ(F_p).
- Route: Bonferroni with moments up to order J ≈ 3k. A single curve needs J = 3 only: 1 − 1 + 1/2 − 1/6 = 1/3.
  The j-th moment counts collinear j-tuples on Γ(F_p), a surface of degree poly(d) whose point count has
  Lang–Weil error poly(d)·p^{3/2} against a main term p². Uniform position supplies the irreducibility.
- T_θ would let D in S\* grow to p^θ. It turns "intermediate-scale structure" into algebraic degree p^θ with
  θ < 1/2. θ = 1/2 is trivial: every s-set lies on a curve of degree about √(2s), and irreducible blocking curves
  of degree about 2√p exist (W26-alg-deltairr).
- First step (low cost): skew fraction and collinear-triple counts for random and for *interpolated* curves
  (through half of a known cap-C witness) of degree d = p^{0.2..0.45} at p ≈ 500–1000.
- Falsifier: an irreducible curve, or a union of 2, of degree ≤ p^{0.4} with skew fraction < 0.1 at p ≥ 500.
- Repo status: W26-alg-deltairr is the k = 1, θ = 1/2 extreme only.

**4. The robust constant: e_K(p)/N against m_K (Gibbs test).**
- First step (low–medium): hard-cap search with 10× the W28-p4 budget, K = 6 and 7, p = 307, 401, 503. Seed from
  random sets and from algebraic sets (3 cubic graphs for K = 9; 2 cubics plus repair for K = 6).
- Falsifier of G_K: ê₆/N < 0.9·m₆ = 0.057 or ê₇/N < 0.032 at p ≥ 400. If ê_K/N kept falling polynomially, that
  would be the first YES-direction signal (W2-amplif).
- Supporter: stabilisation at or above m_K.
- Repo status: near-repeat of the W30-dichotomy Gibbs untried variant. W28-p4 measured floors without a reference
  value; only the m_K table is new here. Include thinned curve unions as seeds (review: they beat m₁₂ at p = 307).

**5. Explicit closure constants p₁(k, D, C) for general curve unions.**
- First step (low cost): extend `eta.py` from random sampling to coefficient optimisation (hill climbing on the
  skew count) for unions of 2–3 general cubics and 3–4 conics, at p from 50 to 2000. Record the largest p at
  which a blocking union exists.
- Falsifier of "the error term is the truth": blocking unions of 2 general cubics at p ≥ 200, or of 4 cubics at
  p > 1009.
- This fixes the p₀ any S\*-based theorem would inherit. It also extends the exact kr:3 census (monomial cubics
  only) to non-monomial unions, which the census did not cover.

Not ranked (pre-empted or low value):
- more structure detectors on prime witnesses (energy, closure, Hilbert, curves, κ: all random-level);
- symmetry searches (N2/N3 barriers);
- q = 17 exhaustive (W31-q17-route).

---

## 6. Files and reproducibility

- `scripts/maxent.py` → `out/maxent.txt`: m_K for K = 4..12 (moment errors ≤ 5·10⁻⁸).
- `scripts/curvecover.py`, `scripts/run_cover.sh` → `out/cover.txt`: conic and cubic greedy covers (random
  interpolation, batched elimination over GF(q) tables; seeds fixed).
- `scripts/kr3_control.py` → `out/kr3_control.txt`: positive control (4 × 150 points on y z² = c x³).
- `scripts/eta.py` → `out/eta.txt`: skew fractions of cubic-graph unions (exact load counts over all lines
  y = mx + b).
- `scripts/kappa.py`, `scripts/run_kappa.sh` → `out/kappa.txt`: pencil concentration with random controls.
- `scripts/sat_pencil3.py` → `out/sat_pencil3.txt`: shapes A and B. CaDiCaL 1.5.3 via pysat, sequential-counter
  cardinalities, symmetry breaking (0,0) ∈ S, no proof logging.
  - The in-process time limit did not interrupt the solver. A first run at q = 9 (shape A) ran for about 13
    CPU-minutes before it was killed.
  - The final runs used an external 75-s kill; "KILLED" in the output means no verdict.

Honesty notes:
- The curve sampler cannot see curves carrying < 40% (cubics) or < 25% (conics) of the points; the kr:3
  control demonstrates this.
- Solver verdicts carry no certificates.
- m_K is a heuristic reference, not a bound.
- The Closure Lemma depends on Entin's theorem as quoted in AGY. Entin's paper was not read here.

Novelty (corrected in review): the following were not found in the repo or the literature read:
- the vacuity analysis of S\* (S\* itself as an inverse statement is the W30-dichotomy untried variant and
  W28-p3-char0 "robust Thm 5");
- Observation 3.4 (non-reflexivity of all known bounded-cap families) as a unifying statement;
- Proposition 3.6 for full curve sets and the comparison σ_alg(K) > m_K (which does not extend to subsets);
- the min-over-μ m_K table (the max-entropy law is W30-dichotomy / W1-A06 H5);
- the per-direction identity for the pencil-uniform subproblem (the looser shape SAT runs are W33-type1n Prop F);
- the κ invariant.

Not new: the Closure Lemma is a routine extension of W1-A01-defin / AGY Thm 3.1 (only the exceptional set E is
added). The Gibbs model is the W30-dichotomy untried variant. Observation 3.4 is a reading of known constructions.

---

## 7. TRIED_LOG entry draft

### W33-synthesis — Cross-wave synthesis: map of NO-proof forms, inverse statement S\*, Closure Lemma, YES requirements, ranked attacks
- **Wave / dir:** wave 33, `2026-12-12_wave33_synthesis/` (memo.md; scripts/maxent.py, curvecover.py, run_cover.sh, kr3_control.py, eta.py, kappa.py, run_kappa.sh, sat_pencil3.py, pg.py; out/*.txt)
- **Direction:** reduction / architecture (NO and YES), plus data
- **Method & exact parameters:**
  - Read BARRIERS_INDEX (69 rows), the TRIED_LOG table of contents and untried list, the memos of waves 24–33,
    and AGY 2510.15332 §1, §3.
  - Map: 7 proof forms (counting, local-to-global, algebraic, symmetry, additive inverse, analytic,
    computational), each with its barrier and the hypothesis to be added. Characteristic filter (Lemma 2.1) and
    centre filter (Lemma 2.2).
  - Closure Lemma: robust AGY via Entin's Chebotarev, der(d)/d! ≥ 1/3.
  - S\*(C) and the vacuity analysis. Observation 3.4: non-reflexivity of known families. Proposition 3.6:
    σ_alg(K) for reflexive unions against the max-entropy m_K.
  - Data:
    - max-entropy m_K for K = 4..12;
    - greedy conic/cubic covers (random interpolation; 20,000/10,000 samples at q ≤ 47, 6,000–10,000 above) on
      the q = 9, 27 sets, 7 W16 cap-5 sets (p = 29..43), cap 6 at 47 and 79, cap 8 at 101 (free) and 151
      (kr:3), cap 9 at 151, plus random controls;
    - kr:3 positive control;
    - skew fractions of {y = x³} ∪ {y = νx³} at q = 27, 29, 101, 233, 1009, and of 4 random cubic graphs at
      p = 233 (300 trials) and 1009 (60 trials);
    - pencil concentration κ on 17 sets;
    - SAT (CaDiCaL, 75 s external kill) for pencil-uniform shapes A (|S| = 2q+1) and B (two-graph, |S| = 2q).
- **Outcome:**
  - Every NO form needs either a structured object of size ≍ p (H1) or a constraint that is not polynomial on
    bounded types (H2), and H2 reduces to H1.
  - A key lemma for cap C must fail in PG(2,p^r) for odd p ≤ C−1, and in char 3 at C = 4.
  - Closure Lemma (solid mod Entin; routine extension of W1-A01-defin / AGY Thm 3.1 by an exceptional set E):
    S ⊆ Γ ∪ E with Γ ≤ k curves of degree ≤ D, loads ≤ C and |E| < 3^{−k}p/2 ⇒ not blocking for p > p₁(k,D,C).
  - S\*(C) (covering up to 3^{−k}p/2 points by ≤ k curves of degree ≤ D) ⇒ NO; it is equivalent to NO_C for
    large p by vacuity, so this is a reformulation, not a reduction. S\*/S\*⁺ = W30-dichotomy untried variant.
  - Every known bounded-cap family is a union of non-reflexive curves (exactly where Entin fails).
  - Data:
    - q = 27 cap-4 set = 2 cubics (54/54); kr:3 cap-8 set at p = 151 = 4 cubics + 2 vertices;
    - free prime witnesses at random level: 2-cubic share 0.07–0.52 against random 0.11–0.43; κ ≤ 22/44
      (ratio ≤ 0.59 for p ≥ 23) against 26/28 at q = 27; this excludes only k ≤ 2, D ≤ 3 coverings;
    - two-graph set at primes: skew 0.107–0.133 ≈ 1/9 (0 at q = 27);
    - 4 random cubic graphs: min skew 0 at p = 233, ≥ 5376 lines at p = 1009;
    - m_K = 0.184, 0.109, 0.063, 0.036, 0.020, 0.011 (K = 4..9) against σ_alg = 0.25, 0.167, 0.111, 0.083,
      0.056, 0.037: at primes *full* curve sets are worse than random (heuristic comparison). REFUTED for subsets
      (review): 7 general cubic graphs at p = 307 thinned to loads ≤ 12 have skew 0.0007 < m₁₂ = 0.0016, so
      whether an extremal principle gives S\* is open;
    - W28-p4 floors cross m_K at p ≈ 91/144/233 (K = 5/6/7);
    - SAT: shape B (C = 4) SAT at q = 9, UNSAT at 5, 7, no verdict at 11, 13, 17, 27; shape A SAT at (5,4) and
      (11,5), UNSAT at (7,4), no verdict at q = 9; the looser Boros shape is SAT at (7,4) (W33-type1n Prop F).
  - YES needs an exact, non-algebraic, non-torus load mechanism, valid in every plane; none is known.
  - ROUTE TO PROOF: no.
- **Why it stopped:** synthesis complete. S\* has no mechanism and is vacuous at large primes (reformulation). The free prime
  witnesses show no algebraic structure above random. Budget: about 50 CPU-min, part of it lost to a SAT time
  limit that did not trigger.
- **Untried variants:**
  - (1) S\* in fixed characteristic: classify cap-4 sets of PG(2,27) and PG(2,81) and cap-5/6 sets of
    PG(2,25), PG(2,2^r) by unconstrained search plus curvecover/κ and a degree-Q additive-graph detector.
  - (2) Pencil-uniform subproblem: certified shapes A/B for p = 11..23, then theory via per-direction identity
    D(m) = 2p − R(m)/2 and the Rédei/Gács direction spectra of transversals.
  - (3) Degree-uniform Chebotarev T_θ (Bonferroni J = 3k, Lang–Weil on collinear tuples), with numerics on
    interpolated curves of degree p^{0.2..0.45}.
  - (4) Gibbs test (near-repeat of the W30-dichotomy untried variant): ê_K/N against m_K with 10× W28-p4 budget at
    p = 307..503, including thinned curve unions.
  - (5) Explicit p₁(k,D,C) by coefficient optimisation for unions of general cubics and conics.
  - Robust (proportional) Theorem K for S\*⁺.
  - Reading Entin's paper for the dependence of the error term on degree.
