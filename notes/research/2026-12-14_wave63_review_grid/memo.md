# Wave 63 — Adversarial review of `grid_dispersion.md` (external notes, research/alteration, fc1a5e3)

Reviewed: `grid_dispersion.md` and `grid_checks.py` from the external notes (research/alteration, fc1a5e3), as a
read-only copy. Neither file has been reviewed elsewhere. Reviewer scripts and output are in this directory:
`scripts/review_checks.py`, `scripts/rerun_grid_checks.py` (the external script, changed only to read this
repo's data path), and `out_checks.txt`.
Context read: HANDOFF.md; TRIED_LOG entries W4-fp-greentao, W4-steiner, W5-medial, W11-green68,
W44-sg-core-bounded-kelly, W30-sumproduct (Theorem F / Barrier F-energy), W62-es-triples; the W5-medial memo and
`med_all.txt`; `cubic_joint.md` and `negative_concentration.md` (headers only).
Literature anchor: Asgarli–Ghioca–Yip, arXiv:2510.15332 (DCC 94 (2026) 217). Unions of a bounded number of curves
of bounded degree never block for large q. The theorem reviewed here is the "dispersed" counterpart. It says
nothing about blocking.

Labels: PROVED / SKETCH / HEURISTIC / NUMERICAL / FALSE. Verdicts: CORRECT / GAP_FIXABLE / GAP_SERIOUS / FALSE /
UNCHECKED.

## 0. Bottom line

* **Main theorem (§1–3 of the note): G(U) = o(n⁴) ordered grids for dispersed cap-C sets U ⊂ PG(2,p).**
  I re-derived every step line by line and tried to break each one. I found **no fatal gap**.
  Verdict: **GAP_FIXABLE**: correct at SKETCH level, with expository and citation repairs needed (R1–R6 below).
  Small-p computations cannot test an ineffective o(·) statement. What I could check numerically are the
  algebraic ingredients and the consistency tests (symbolic identity (3), the kernel lemma, the absence of charts
  on elliptic curves, and the char-3 example), and all of them pass.
* **Where primality is used.** Only in two places. (a) char p > deg V in §2.2, i.e. large characteristic. (b) The
  final Green–Ruzsa step of §3: a nontrivial subgroup of F_p³ contains a full line. Step (b) works equally well
  over F_{p^r} once the characteristic tends to infinity: an F_p-subspace is a union of F_p-lines, each inside an
  F_q-line, so the covering by O(n/p) lines still holds. So the theorem is really a **large-characteristic**
  theorem, and the note's sentence "the use of prime fields in this last step is essential" overstates it.
  Bounded characteristic is the real requirement for failure. The final step is in substance a repeat of
  **W30-sumproduct Theorem F** (Green–Ruzsa + "≤ C per line" ⇒ no bounded doubling in char > C·f(K)).
* **q = 3^{2j+1} counterexample y = x^{3^j}: CORRECT** (PROVED, checked geometrically at q = 27 and 243).
  Here the ratio λ is identically 1, so the chart is trivial. The argument breaks exactly at the last step
  (an F₃-subspace that is not an F_q-line), and this answers the q = 27 question.
* **Use for #1159: none by itself.** The theorem is an *upper* bound on a configuration count, derived from the cap
  and dispersion alone. The existing witnesses already satisfy it (grids at the random rate). This is the same
  shape as **Barrier F-energy** (W30). A contradiction needs a *lower* bound on grids, which is W5's "forward
  mediality". That lower bound is open. The small-p data contradict it for non-cubic near-STS, and random STS
  have only about n³ grids.
* **"Near-Steiner residual ⇒ positive grid density": HEURISTIC, implausible as a standalone statement.** Given the
  theorem, it is *logically equivalent* to "dispersed near-Steiner residuals do not exist", which is the target
  itself (PROVED, §5 below).

## 1. Statement checked

U ⊂ PG(2,p), |U| = n → ∞, p → ∞ prime, at most C points on each line. U is *dispersed*: for each fixed d, every
nonzero degree-d curve over F̄_p contains o(n) points of U, uniformly in the curve. A grid is a 3×3 array of 9
distinct points of U whose rows and columns are ordered collinear triples. The trivial bound is O_C(n⁴).
The claim is that there are o(n⁴) grids, also for any subfamily of the triples.

Sanity of the claim (HEURISTIC + NUMERICAL):
- A random set of size n ≍ p has about n⁴/p grids. A random STS has about n³ grids (§E of `out_checks.txt`:
  n·density = 0.90–0.99 for n = 19..99).
- Dense grids occur on cubics, which are not dispersed, and on the char-3 graphs, where the characteristic is
  bounded. Both are outside the hypotheses.
- A union of k cubics has grid density about 1/k³ and cap 3k, so with bounded cap it is not dispersed.

I found no candidate counterexample over primes.

## 2. Step-by-step verdicts

| # | Location | Claim | Verdict | Reason / repair |
|---|---|---|---|---|
| 1 | §1 | Trivial bound O_C(n³) completions per prescribed entry; affine chart; λ(x,y;z) well defined in F_p* | CORRECT (PROVED) | λ = (z₁−x₁)/(y₁−z₁) in any affine coordinate where y₁ ≠ z₁. λ ≠ 0 and λ ≠ −1 for distinct points |
| 2 | §2.1 | Pruning bottom triples with fewer than c₀n² grids keeps half | CORRECT | O_C(n²) triples × c₀n² ≤ δn⁴/2 |
| 3 | §2.1 | Views (Y,Z) and path maps A↦X↦C′, B↦W↦D with bounded fibres; "each input and view encode at most one grid" | GAP_FIXABLE (R1) | Correct, but the averaging over path choices is stated loosely. Write the random path choice inside the expectation. Every grid then survives with probability ≥ 1/O_C(1), and the k views stay independent |
| 4 | §2.1 | k = 4097 views; Jensen gives Ω(n²) inputs good in all k; O_{C,k}(n) inputs with an output collision | CORRECT | Fixed input and target: O_C(n) views (choose X, then Y on AX and Z on XC′). Collision probability O(1/n), so the expected count is O(n²)·k²·O(1/n). Markov gives a positive fraction of tuples |
| 5 | §2.1 | Dense bipartite graph rows A × columns B; on every edge the k lines v_i(A)w_i(B) pass through M | CORRECT | Bottom row (C′_i, D_i, M) is an edge for each view |
| 6 | §2.2 | Minimal-dimension irreducible V of bounded degree containing Ω(n) rows; every bounded-degree polynomial not vanishing on V vanishes at o(n) rows, uniformly | GAP_FIXABLE (R2) | The compactness is correct if the minimum runs over *all* degree bounds and sub-subsequences: a component of V∩Z(P) has degree ≤ deg V·D and smaller dimension. As written, "dimension as small as possible among all such subsequences" leaves the class implicit. State it as an ultraproduct, or as an explicit "fix D and ε, suppose not" argument |
| 7 | §2.2 | Each coordinate map V → A² is dominant | CORRECT | The image closure has degree ≤ deg V and contains Ω(n) points of U, because v_i has bounded fibres. Dispersion forbids a curve or a point |
| 8 | §2.2 | Tangent surjectivity at all but o(n) rows | CORRECT (char p > deg V) | Extend the transcendence basis. F(basis,u) is irreducible with ∂F/∂u ≠ 0 since deg_u F < p, and F ∤ ∂F/∂u. The rows where ∂F/∂u vanishes are o(n) by step 6. At the other rows dF kills T_vV, so T_vV injects into basis coordinates, and dim T_vV ≥ dim V gives bijectivity. **First use of large characteristic** |
| 9 | §2.2 | Columns where some 3-line concurrency determinant is not identically 0 on V carry o(n²) edges | CORRECT | Degree ≤ 3 in v; uniformity from step 6. In the char-3 example V is a plane and the determinants do vanish identically, so the step is non-vacuous |
| 10 | §2.2 | The intersection z(v) is regular near the row and lies on all k lines identically on V | CORRECT | Lines 1 and 2 are distinct by the exceptional-set clause in §2.3 |
| 11 | §2.3 | Identity (3): N_i(z) J = (1−t_i) N_i(z) A_i | CORRECT (PROVED; symbolic check §B) | Differentiate det(z−v_i, w_i−v_i) = 0 with w fixed. sympy gives residual 0 for generic data |
| 12 | §2.3 | For generic Z the kernel of the 3 equations det(N_iL, N_iA_i) = 0 is 1-dimensional and spanned by an invertible matrix; L(Z) has degree ≤ 6 and det L degree ≤ 12 | CORRECT (§C: 0 failures in 2000 random F_10007 instances) | A 2-dim solution space would contain a singular nonzero L, which can fix only one of three distinct point–image pairs. N_iA_i ≢ N_jA_j projectively because the base points differ |
| 13 | §2.3 | J ≠ 0 and J ∈ span L(z) at non-exceptional neighbours; det(N_iL, N_iA_i) ≡ 0 by dispersion (degree ≤ 8) | CORRECT | J = 0 would force N_iA_i = 0. The exceptional set must also include det L(z) = 0, c_j(z) = 0 and rank < 3: say so explicitly (R3) |
| 14 | §2.3 | N_iL = c_i N_iA_i with c_i ∣ det L; at most 2¹² divisors, so two indices with c_i/c_j constant; (1−t_i)/(1−t_j) = r ∈ F_p* | CORRECT | Coprime linear entries give divisibility (UFD). Adjugate: c_i ∣ det L·gcd(N_i) = det L. ∏(e_m+1) ≤ 2^{Σe_m} ≤ 2¹² < k = 4097 |
| 15 | §2.4 | H = [rV_{v_i} − V_{v_j}] lies on v_iv_j and w_iw_j and differs from the endpoints; a fixed H for Ω(n) rows (≤ 1/ε² rich points) | CORRECT | Subtract V_z = (1−t_i)V_{v_i} + t_iV_{w_i} for i and j. Counting pairs of lines bounds the rich points |
| 16 | §2.4 | Chart f = α(v_i), g = −γ(w_i): λ(v_i,w_i;z) = g/f on Ω(n²) edges, covering Ω(n⁴) grids | CORRECT | z = [αV_{v_i} − γV_{w_i}] by the two decompositions of H. Restricting to one row per v_i and one column per w_i costs O_C(1) |
| 17 | §2.4 end | Uniform gain c(δ) > 0 for large n | GAP_FIXABLE (R2) | A compactness argument, so ineffective: no rate for o(n⁴) can be extracted. State this explicitly |
| 18 | §3 | Bounded iteration gives three charts on Ω(n²) triples | CORRECT | Each pair is covered at ≥ 3/4, so all three at ≥ 1/4; pigeonhole over a bounded number of chart triples; O(n²) grids per bottom row |
| 19 | §3 | Group identity (4) in G = F_p³ ⋊ F_p* | CORRECT (PROVED; re-derived) | Multiply the dependency by h/a; c/b = (c/a)/(b/a). `grid_checks.algebra` is a tautology check. My derivation agrees |
| 20 | §3 | Energy ≫ n³ ⇒ noncommutative BSG gives a K-approximate group H, \|H\| = O(n), \|gH ∩ B\| = Ω(n) | GAP_FIXABLE (R4) | The result exists (Tao, "Product set estimates for non-commutative groups", Combinatorica 28 (2008), Thm 5.4, number recalled from memory and not re-checked; also Breuillard–Green–Tao). The note's pointer "Tao, Lemma 1.4.9" in the expansion book was **not verified** here. Fix the citation and the exact statement (energy of one symmetric set F of size ≤ 6n) |
| 21 | §3 | Λ is bounded: a non-commutative H gives \|B\|\|Λ\| ≤ C\|H⁷\|; a commutative H with a scalar ≠ 1 fixes a point and puts B on an affine line | CORRECT | The commutator is a translation in H⁴. Conjugation gives (λv,1) ∈ H⁶. An affine line in F_p³ carries ≤ C points of B: distinct directions on a projective line, or 1 if the line passes through 0 |
| 22 | §3 | One scalar class T has \|T−T\| = O(n) ⇒ Green–Ruzsa coset progression ⇒ covered by O(n/p) or o(n) lines ⇒ contradiction | GAP_FIXABLE (R5) | Needs a **proper** coset progression, or a volume bound (side-length product × \|H\| = O_K(n)). Use Green–Ruzsa plus the properness result already used in W30 Theorem F (Tao–Vu math/0701005, Thm 1.17 / Cor. 1.18). This is a repeat in substance of W30 Theorem F. **Second and last use of characteristic**: needs p > C·f(K) |
| 23 | §3 last line | "The use of prime fields in this last step is essential" | FALSE as worded (correction, not a gap) | Over F_{p^r}, a nontrivial subgroup H contains F_p·v, so its cosets lie on \|H\|/p F_q-lines and the same O(n/p) cover works. What is essential is that the **characteristic → ∞**. The char-3 counterexample (§5) fits this. Whether the theorem distinguishes p from p^r at large characteristic: it does not |
| 24 | §4 "arbitrary residual" | The residual of a full cubic in a cap-4 blocker has W5 mediality → 0 | UNCHECKED (depends on `cubic_joint.md` Thm 1 and `cubic_gap.md` §6, not reviewed here) | Given those inputs, applying the theorem is correct. It is consistent with the corrected W5 Lemma 2 and the W5 data |
| 25 | §4 "generic centre" | Every cap-4 blocker contains a dispersed T, \|T\| = p − o(p), with ≥ (1/30 − o(1))p² four-secants carrying ≥ 3 points of T | Arithmetic CORRECT; overall UNCHECKED | 1/2 − 1/3 = 5·(1/30). It relies on the removal statement of `negative_concentration.md`, which I did not review. The conclusion ("Ω(p²) triples, o(p⁴) grids") gives no contradiction, as the note itself says |
| 26 | §4 "Open" | Neither near-completion nor many triples forces closure | CORRECT (honest) | See §5 |
| 27 | §5 | q = 3^{2j+1}, U = {(x, x^{3^j})}: cap 3, exact Steiner rule x∗y = −x−y, q⁴ − O(q³) grids, dispersed | CORRECT (PROVED; NUMERICAL check) | The secant through x,y meets U where (z−x)^{t−1} = (y−x)^{t−1} and gcd(t−1, q−1) = 2, so z ∈ {y, −x−y}. Checked geometrically in F_27 and F_243 (§A): max load 3, the rule holds for all pairs, λ ≡ 1, and the grid count 320112 at q = 27 matches the note. Bézout gives ≤ d·3^j = o(q) on degree-d curves |
| 28 | §6 table | Grid counts | CORRECT (reproduced exactly) | STS19 = 4104 also matches W5 `med_all.txt` (4104/60192). Note: "W3 whole blocker, all triples" counts each 4-secant choice separately, so it is not a density comparable to the others |

### Required repairs

- **R1.** Write the random path choice in §2.1 inside the expectation, with independence across views.
- **R2.** Write the minimal-variety and uniform-gain compactness explicitly, for example as an ultraproduct. Add a
  sentence that the result is **ineffective**: no explicit o(n⁴) rate.
- **R3.** List the full exceptional set in §2.3: z = v_i, rank < 3, det L(z) = 0, c_j(z) = 0, and the two
  non-proportionality failures.
- **R4.** Replace the BSG citation with a verified theorem number and the exact form used (energy of a symmetric
  set, approximate group, one-sided coset).
- **R5.** Use a properness / volume statement with Green–Ruzsa, and cite W30 Theorem F as the same step.
- **R6.** Correct the sentence on primality: the requirement is *large characteristic*. State that §2.2 needs
  p > deg V and §3 needs p > C·f(K).

## 3. Consistency tests run (NUMERICAL)

All are in `out_checks.txt`, produced by `scripts/review_checks.py` (about 25 s) and `scripts/rerun_grid_checks.py`
(about 3 s).

- **A.** For the char-3 family, the collinearity structure computed from field arithmetic, not from the parameter
  rule, matches the note at q = 27 and q = 243. At q = 27 the geometric grid count is 320112.
  **λ ≡ 1**: the chart is trivial and the relation (4) reduces to V_x + V_y + V_z = 0, an F₃-affine
  structure. So in this example every step through §2.4 can hold, and the failure is exactly at step 22.
  This is a useful positive check that the earlier steps do not secretly need primality.
- **B.** Identity (3) holds symbolically.
- **C.** The kernel lemma has no failures in 2000 random instances.
- **D.** Chart test on cubics. For E: y² = x³+2x+1 over F_101 and F_211, the rank-one rate of λ is 0.96 and 1.00,
  the random level (a random 3p-subset gives 1.02). So cubic sets have *no* chart even though all their grids
  close. This fits the theorem's architecture: section 3, which needs no dispersion, says three charts cannot
  coexist for any cap-C set over F_p; and extraction (§2) must fail on cubics, and it does so at the dispersion
  steps 7 and 13.
- **E.** Random STS(n), n = 19..99: n · (grid density) = 0.90–0.99, i.e. about n³ grids. The KSTTG planar STS(19)
  at p = 11 gives 0.84. W5: non-cubic annealed near-STS at p = 11..31 give m·fraction with means 1.08–1.36.

## 4. Is the theorem new, and does it help?

- **Novelty.** "Dispersed + bounded cap ⇒ o(n⁴) grids over F_p at n ≍ p" was not found in TRIED_LOG or the
  literature read. W5-medial Prop C is the 99% version ("group model ⇒ cubic"), and W62-es-triples records that
  Elekes–Szabó-type results in positive characteristic need n ≤ p^c. The present statement is the 1%-closure
  contrapositive "positive grid density ⇒ non-dispersed" at n ≍ p, with no size restriction. Its last step
  repeats W30 Theorem F.
- **Help for NO_C: none by itself (PROVED, logical).** The theorem bounds grids from above using only the cap
  and dispersion. Every witness in the repo is already at the random grid rate. A contradiction would need a
  matching *lower* bound on grids, which is the missing W5 "forward mediality". This is the same structure as
  Barrier F-energy: upper bounds derived from "≤ C per line" are satisfied by the actual sets.

## 5. "Near-Steiner residual must have positive grid density": plausibility

- **PROVED (logic).** Let NS denote a sequence of near-Steiner residuals as in W5, i.e. all but O(p) pairs have
  exactly one third point. Combine this with the theorem (assumed correct after repairs). Then
  "NS ⇒ grid density ≥ δ > 0" holds iff no *dispersed* NS sequence exists: dispersed NS sets have density → 0,
  so the implication can only hold vacuously on them. So the implication is not an intermediate step. It is a
  restatement of "near-Steiner forces bounded-degree concentration", which is the open Conjecture-T-type input
  (W4-fp-greentao, W5-medial, W44).
- **HEURISTIC + NUMERICAL: no combinatorial mechanism.**
  - A random STS, the extreme near-Steiner object, has n·density ≈ 1, i.e. about n³ ordered grids (§E). So
    any proof must use planar geometry in an essential way.
  - The planar data show no such effect. The KSTTG STS(19) ⊂ PG(2,11) has n·density 0.84. The W5 non-cubic
    near-STS at p = 11..31 close grids at the random rate (means 1.08–1.36 of 1/m). Only cubic and
    cubic-plus-one sets are medial.
  - Caveat: at p ≤ 31, "dispersed" has no finite meaning, and annealed sets are biased toward random-like sets.
    The data are compatible with dispersed near-STS existing at all p, and also with their disappearing
    asymptotically.
- **Where it must fail at q = 27.** Over q = 3^{2j+1} the graph y = x^{3^j} is an exact, dispersed STS with dense
  grids, so the implication holds there trivially. The *theorem* fails there instead (step 22). Any
  combined argument "NS ⇒ grids ⇒ concentration" therefore has its prime-sensitive step in the theorem, as
  required.

## 6. Summary verdicts

| Claim | Verdict |
|---|---|
| Theorem G = o(n⁴), dispersed cap-C, primes | GAP_FIXABLE (correct as a SKETCH; R1–R6; ineffective) |
| §2.1 view extraction / averaging | GAP_FIXABLE (R1) |
| §2.2 minimal variety, tangent surjectivity, discarding | GAP_FIXABLE (R2), mathematically CORRECT |
| §2.3–2.4 factorisation of ratios (charts) | CORRECT |
| §3 noncommutative BSG + Green–Ruzsa | GAP_FIXABLE (R4, R5); repeat of W30 Theorem F in the last step |
| "Prime fields essential" | FALSE as worded: large characteristic suffices (R6) |
| §5 q = 3^{2j+1}, y = x^{3^j} counterexample | CORRECT (verified at 27, 243) |
| §4 consequences | UNCHECKED (rely on cubic_joint, cubic_gap, negative_concentration); the arithmetic is CORRECT |
| "Near-Steiner ⇒ positive grid density" | HEURISTIC: implausible as a standalone lemma; equivalent, given the theorem, to the open target |

Reference: S. Asgarli, D. Ghioca, C. H. Yip, arXiv:2510.15332, Des. Codes Cryptogr. 94 (2026) 217.
