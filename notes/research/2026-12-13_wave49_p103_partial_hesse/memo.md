# Wave 49: dissecting the p = 103 "partial Hesse" cap-7 witness, and Hesse coset partial covers plus a remainder

Status: research memo, reviewed (review.md); NO-GO as a route: the 45/117 pieces are forced by the order-36 stabiliser hesse_sub plus a birthday coincidence (P ≈ 0.30), Lemma M is a repeat (W33 Closure Lemma / W38 Thm A / AGY 2510.15332) and vacuous at p ≈ 100 for k ≥ 3, and the p ≈ 140 frontier is a 60 s budget artefact. Review edits 1–10 applied below.

**Verdict.** The p = 103 witness is not a new mechanism.
- Its full collineation stabiliser is the Hesse subgroup G36 = H9 ⋊ ⟨F⟩ of order 36, and S is a union of 11 G36-orbits.
- The 45-point pieces on E_84 and E_72 are forced by this symmetry: each is the 9 flexes plus two G36-orbits.
- In the group law, each piece is the union of 5 of the 13 cosets of E[3], indexed by a ±-symmetric 5-subset of 3E ≅ Z/13. It is not a coset of any subgroup.
- That two orbits fall on the same member pair is a birthday coincidence: P ≈ 0.30 under random orbit choice. A second G36 cap-7 set at p = 103, found here, has no such doubling.

For the family "coset pieces on k Hesse members + bounded remainder" a Chebotarev lemma (Lemma M) gives: bounded k forces a remainder of at least (3^{-k} − o(1))p points. REPEAT: Lemma M is the W33-synthesis Closure Lemma, which is W38 Theorem A / Cor. A.2 with D = 3 and σ = 3^{-k}; the E = ∅ case is AGY 2510.15332. The new parts are only the short Goursat/dual-curve proof for cubics and the application to this witness. The bound is asymptotic only (W38: p₁ ≈ 7.8·10¹⁰ for k = 1) and numerically vacuous at p ≈ 100 for k ≥ 3. So a YES family of this shape needs unboundedly many members. HEURISTIC: with unboundedly many members it reduces to the existing hesse / hesse_sub sweep lottery only for collineation-induced coset choices; the regime k ≍ log p with non-invariant pieces is untested here.

Computation (DATA). Pure G36 (1..8)-sets were found at every p ≡ 1 mod 3 from 61 to 139. From p = 151 on the local search (60 s, one seed) only returned near-misses with 180–396 empty lines (5–11 line orbits), and CP-SAT proved INFEASIBLE every free-remainder repair it settled (157, 163, 181; p = 151 ended UNKNOWN). Cap 7 behaves the same way: pure G36 sets up to p = 103, none from 109 on. The p ≈ 140 edge at cap 8 is an artefact of the 60 s / single-seed budget: time to solution already reaches 52 s at p = 139.

**ROUTE TO PROOF: no.** The partial cover is G36 symmetry plus a birthday coincidence. Bounded-member coset families need a remainder linear in p (Lemma M, a repeat of the W33 Closure Lemma / W38 Thm A, asymptotic only). HEURISTIC: the unbounded case reduces to the group-invariant lottery only for collineation-induced coset choices; k ≍ log p with non-invariant pieces is untested here. The lottery's failure beyond p ≈ 140 at cap 8 in these runs is a budget artefact, not a frontier.

All scripts are in `scripts/` and all outputs in `out/`. Compute: about 55 CPU-min, at most 2 processes, nice 19.

---

## 1. Dissection of `2026-12-11_sweep_p41_151/witnesses/p103_K7.txt` (SOLID)

Script `scripts/dissect.py`, output in `out/dissect.txt`.

**Verification.** Two independent checks agree: line enumeration and pair counting (C(k,2) per line, with load-1 lines obtained by subtraction). |S| = 315 and every load lies in [1,7]. Histogram {1: 2232, 2: 2718, 3: 2004, 4: 1224, 5: 1512, 6: 537, 7: 486}, with 0 empty lines.

**Stabiliser.** Computed with `scripts/stabiliser.py`. The method is complete:
- Points of S are classified by the histogram of loads on their p+1 lines (11 classes, sizes 9, 18, 18, 18, 36×7).
- A frame of 4 points of S is fixed, and every image frame with matching classes and matching loads on the 6 joining lines is enumerated.
- Each candidate projectivity is tested on S. Every collineation fixing S passes this filter, and PΓL = PGL for prime p.

Result: |Stab(S)| = 36, with element orders 1 (1), 2 (9), 3 (8), 4 (18). Stab(S) equals `hesse_sub(103)` = ⟨T, D, F⟩ from `compute/sweep/groups3.py`, as a set of projective matrices, and it lies inside the Hesse group G216.

Notation:
- H9 = ⟨T, D⟩ is the Heisenberg group of translations.
- F² = (x,y,z) ↦ (x,z,y) acts on every member as −1 about the flex (0:1:−1), i.e. x ↦ −x + T in O-coordinates (it fixes (0:1:−1), not O = (1:−1:0)).
- F swaps members in pairs; the G36-image of E_84 is {E_84, E_72}.

The witness was found by the sweep's G36 (`hesse_sub`) spec, and its stabiliser is no larger than that group.

**Orbit decomposition.** S consists of 11 G36-orbits:

| orbit size | where it lies (Hesse member x³+y³+z³ = t·xyz) |
|---|---|
| 9 | the 9 base points of the pencil (the flexes, i.e. E[3] of every member) |
| 18 | 9 on the singular member t = 3 (a triangle) + 9 on xyz = 0 |
| 18 | 9 on t = 67 + 9 on t = 34 |
| 18 | 9 on t = 100 + 9 on t = 50 |
| 36 | 18 on t = 84 + 18 on t = 72 |
| 36 | 18 on t = 84 + 18 on t = 72 |
| 36 ×5 | 18 + 18 on the pairs {97, 0}, {101, 80}, {87, 7}, {48, 86}, {13, 16} |

So |S ∩ E_84| = |S ∩ E_72| = 9 + 18 + 18 = 45, and |E_t(F_103)| = 117 for both members. Every other member carries at most 9 + 18 = 27 points.

**Group law.** Script `scripts/ecgroup.py`. The origin is O = (1:−1:0), and P*Q is the third intersection, computed from the restricted binary cubic so that tangency is handled exactly. Then E(F_103) ≅ Z/3 × Z/39 = E[3] ⊕ Z/13, and E[3] is exactly the set of base points, as expected. On each of the two members:
- S ∩ E_t is a union of E[3]-cosets.
- The multiplication-by-3 map sends S ∩ E_t onto a 5-element subset of 3E ≅ Z/13. In logarithms to a generator, this subset is {0, ±2, ±6} on E_84 and {0, ±3, ±4} on E_72. Each image point has exactly 9 preimages.

Consequences:
- H9 acts on each member as translation by E[3], so "union of E[3]-cosets" is just H9-invariance.
- F² acts as −1 (about the flex (0:1:−1)), so ±-symmetry is forced as well.
- 45 does not divide 117, so S ∩ E_t is not a coset of any subgroup. E[3] is the unique subgroup of order 9 and the largest subgroup whose cosets tile S ∩ E_t.
- The index sets are not cosets of a subgroup of (Z/13)^* either: {±2, ±6} is 4 of the 6 elements of 2·⟨±3⟩.
- The two index sets are the same set up to the choice of generator ({±2, ±6}·8 = {±3, ±4} in Z/13), as the F-swap predicts.

**Rest of the set.** The rest is 9 base points plus 9 other orbits:
- Three are 18-orbits, i.e. points with a non-trivial stabiliser. On a smooth member these are fixed points of an involution x ↦ −x + T, so 2x ∈ E[3]. One 18-orbit lies on the triangle t = 3 together with xyz = 0.
- Five are 36-orbits on distinct member pairs.

In total, S meets 16 Hesse members off the base points, plus 2 of the 4 triangles. The number of members grows with p: about |S|/18.

**Birthday test.** Script `scripts/pairstats.py`, outputs `out/pairstats_*.txt`. At p = 103 there are 240 generic G36 36-orbits on 50 member pairs. If 7 of them are drawn uniformly, the probability that some pair carries ≥ 2 of them is 0.30; the observed count is 1. At p = 73 the same probability is 0.275, also with 1 observed.

The new cap-7 G36 set at p = 103 found in §3 (`out/witnesses/p103_K7_G36.txt`, 315 points, 11 orbits) has no doubled pair. Among the other new sets, p = 97 has 1 (P = 0.31), p = 127 has 0, and p = 139 has 1 (P = 0.59).

Label: SOLID (exact computation) that the 45/117 cover is a consequence of G36 symmetry. DATA (4+2 sets) that the doubling is a coincidence, not a preference of the solutions.

**Other sweep witnesses** (`out/stab_all.txt`; the run timed out after p = 103):

| p | |Stab| | stabiliser |
|---|---|---|
| 41 | 48 | |
| 59 | 60 | A5 |
| 71 | 168 | Klein |
| 73 | 36 | G36 |
| 83 | 57 | Singer-type C19 ⋊ C3 |
| 89 | 60 | A5 |
| 97 | 216 | Hesse G216 |
| 101 | 60 | A5 |
| 103 | 36 | G36 |

None of the 9 witnesses analysed (p ≤ 103) has a trivial stabiliser; the witnesses at p = 107, 109, 113, 137, 139 were not analysed (the run timed out).

## 2. Lemma M: boundedly many cubics need a remainder linear in p (SOLID, standard Chebotarev; REPEAT)

**REPEAT.** Lemma M is the W33-synthesis Closure Lemma, which is W38 Theorem A / Cor. A.2 with D = 3 and σ = 3^{-k}; the E = ∅ case is AGY 2510.15332. The new parts are only the short Goursat/dual-curve proof for cubics below and the application to this witness.

**Strength and scope.** The bound is asymptotic only. W38's explicit thresholds are astronomical (p₁ ≈ 7.8·10¹⁰ for k = 1, 4.6·10²⁰ for k = 2). At p = 103 the bound gives |R| ≥ 4.1 for k = 3 and 0.5 for k = 5, so it is numerically vacuous at p ≈ 100 for k ≥ 3 and says nothing about the 16-member witness. It covers smooth cubics only. The witness also uses two singular members (triangles), which every line meets; these are not covered, but the cap puts at most 3K points per triangle into R.

**Lemma M.** Let p > 3 and let E_1, …, E_k be distinct smooth plane cubics over F_p, for example k smooth Hesse members. Let N_0 be the number of lines of PG(2,p) that contain no F_p-point of any E_i. Then

N_0 = 3^{-k} p² + O_k(p^{3/2}).

Hence, if S ⊆ A ∪ R with A ⊆ ∪_i E_i(F_p) arbitrary (whole curves, coset pieces, anything) and S blocking, then |R| ≥ N_0/(p+1) = (3^{-k} − o(1))·p.

*Proof.*
1. For each i, the incidence cover X_i = {(ℓ, x) : x ∈ ℓ ∩ E_i} → P²* has degree 3. X_i is irreducible, and the generic line is transversal, so the monodromy group is transitive. A simple tangent line gives a transposition. So the geometric monodromy group is S_3.
2. The quadratic resolvent of X_i is the square root of disc_i. The divisor of disc_i is the dual curve E_i^*, an irreducible sextic; E_i is reflexive for p > 3.
3. Distinct cubics have distinct duals. So no non-empty product of the disc_i is a square times a constant in F̄_p(P²*), and the sign map G → (Z/2)^k is onto.
4. Induct on k with Goursat's lemma. The quotients of S_3 are 1, Z/2 and S_3, and both non-trivial quotients would make the sign map non-surjective. Hence G = S_3^k, also geometrically.
5. In S_3 the elements with no fixed point (the 3-cycles) have proportion 1/3. Chebotarev for function fields (Lang–Weil) gives the count with error O_k(p^{3/2}).
6. Each point of R lies on p+1 lines, which gives the bound on |R|. ∎

**Numerical check.** Script `scripts/lemma_check.py`, output `out/lemma_check.txt`. The table gives N_0/(q²+q+1) ÷ 3^{-k}. The p = 61 row of `out/lemma_check.txt` drew members with replacement, which violates "distinct", and is deleted here (its ratios were inflated). The review's independent run with distinct members gave p = 31: 0.97 / 1.21 / 1.53 / 1.42, p = 61: 0.98 / 1.12 / 1.15 / 1.55, p = 103: 0.95 / 1.07 / 1.16 / 1.17 (k = 1..4), with a positive bias at k ≥ 2 that shrinks with p.

| q | k = 1 | k = 2 | k = 3 | k = 4 | k = 5 |
|---|---|---|---|---|---|
| 103 (Hesse members) | 0.99 | 1.03 | 1.08 | 1.13 | 1.29 |
| 27 (random cubics; outside the lemma's hypotheses, char 3; F_q-smoothness filter only) | 0.92 | 0.88 | 0.81 | 0.70 | 0.70 |
| 9 (random cubics; outside the lemma's hypotheses, char 3; F_q-smoothness filter only) | 0.93 | 1.04 | 1.38 | 1.93 | 0.89 |

Notes on the table:
- Only 3 to 6 trials per cell were run. Large k at small q is dominated by the O(p^{3/2}) error.
- The p = 61 row (members drawn with replacement) is removed; see above.
- Agreement is claimed only at p = 103 (k ≤ 4); the small-q rows are noise or outside scope.
- The q = 9, 27 rows use random cubic forms with no singular F_q-point. The filter rejects only F_q-rational singular points, so reducible cubics (conic + line meeting in conjugate points) and cubics singular over F̄_q can pass; the lemma needs p > 3 anyway. In characteristic 3 there is no Hesse pencil (ω = 1), and x³+y³+z³ = (x+y+z)³.
- At k = 1, p = 103 a single member already forces |R| ≥ 34.

**Consequences.**
- (i) No YES family of the form "partial covers of boundedly many cubics + O(1) points" exists, whatever the covers are. This is the quantitative form of the AGY containment barrier: a remainder of Θ(p) is needed, not just a single missing line.
- (ii) A remainder of r points needs at least k ≥ log_3(p/r) − O(1) members, if the error term were uniform in k. This uniformity is HEURISTIC: Lemma M is stated for fixed k only.
- (iii) Once the number of members is unbounded, "union of partial covers of Hesse members" is no restriction at all. Every point set off the base triangle has that form. All content then sits in the coset condition.

**Coset uniformity.** SOLID (classical): on a plane cubic embedded by |3O|, translation τ_P is induced by a collineation iff 3P = 0, because τ_P^*O(3O) ≅ O(3O) iff 3P ~ 0 (likewise x ↦ −x + Q is projective iff 3Q = 0). HEURISTIC, and a repeat of the W31-elliptic-pencil dichotomy (which W31 itself labels heuristic framing): "H9 (E[3]-translations), extended by −1 and the automorphisms of the pencil, is the only pencil-uniform coset structure". E_t[m] is canonical on every member (W31 Prop. 4: ⋃_t E_t[2] is a line), so "union of E[m]-cosets" is also a uniform condition; it is just not induced by a collineation. Cosets of other subgroups (E[2], E[13], subgroups of bounded index) are per-member choices. These are the incoherent choices that W31-elliptic-pencil found to be Poisson (and, if made coherently along a curve in t, they are bounded-degree, i.e. AGY). Bounded-index cosets on boundedly many members are definable sets of bounded complexity, and Lemma M kills them directly.

## 3. Search: G36 core + free remainder, p ≡ 1 mod 3, 61..211 (DATA; NOT_FOUND is not evidence)

**Model.** Script `scripts/hybrid.py` with `scripts/lscore.c`.
- Step 1 (core): tabu/min-conflicts local search over G36 point orbits. Every 36-orbit is the coset pair ±a + E[3] on a member pair, so this is "subgroup cosets on several Hesse members". The cost counts empty line orbits plus 4 × the overload, weighted by orbit size. The best state with zero overload is kept. Run for 60 s, seed 1.
- Step 2 (remainder): CP-SAT, 1 worker, 60–90 s, minimising |R|. R must meet every empty line, and every load must stay ≤ K. A final check is run on the complete set.
- `run_sweep.sh` is the driver; `run_slack.sh` gives the core cap K−1.

**Results.** Full lines are in `out/sweep_K8_G36.txt`, `out/sweep_K7_G36.txt` and `out/slack_K7_G36.txt`. "Pure" means R = ∅.

| p | K = 8 | K = 7 |
|---|---|---|
| 61 | pure, 270 pts (8 orbits) | pure, 195 pts |
| 67 | pure, 276 pts | pure, 243 pts |
| 73 | pure, 261 pts | pure, 252 pts |
| 79 | pure, 294 pts | pure, 243 pts |
| 97 | pure, 423 pts | pure, 303 pts |
| 103 | pure, 369 pts | pure, 315 pts (new set, see §1) |
| 109 | pure, 369 pts | core with 36 empty lines; remainder INFEASIBLE |
| 127 | pure, 465 pts | core with 288 empty lines; remainder INFEASIBLE |
| 139 | pure, 513 pts (17 orbits) | no zero-overload core found |
| 151 | core with 216 empty lines; remainder UNKNOWN (CP-SAT 60 s, 17k candidate points) | no zero-overload core found |
| 157 | core with 180 empty lines; remainder INFEASIBLE | not run |
| 163 | core with 252 empty lines; remainder INFEASIBLE | not run |
| 181 | core with 396 empty lines; remainder INFEASIBLE | not run |
| 193, 199, 211 | no zero-overload core found in 60 s | not run |

Notes on the results:
- At K = 7, p = 139 and 151 were stopped; p ≥ 157 was not run.
- "No zero-overload core found" (`NO_CORE`) is a weakness of the tool, not a result: the search state never had zero overload when sampled.
- Slack variant (core cap 6, remainder cap 7) at p = 109: the core has 6 orbits and 2145 empty lines, so |R| ≥ 21, and CP-SAT returned UNKNOWN. At p = 127 no core was found.

Four sets were checked by two programs, `src/verify.py` (line enumeration) and `compute/sweep/verify_pairs.py` (pair counting), with all four OK (`out/verify_witnesses.txt`). They are stored in `out/witnesses/`: p97_K7 (303 points), p103_K7 (315), p127_K8 (465) and p139_K8 (513).

Every set found is pure G36; no free remainder was ever both needed and feasible. The caps are not new: cap 7 is already known at 97 and 103, and cap 8 is known up to 461 in the repo.

The INFEASIBLE verdicts are CP-SAT proofs, but only for the one core the local search returned, with R allowed only on points of the empty lines. This choice of candidates is no restriction, since any useful remainder point must lie on an empty line. Extra points of R elsewhere could only raise loads. So for that core, no remainder of any size works.

**Mechanism (HEURISTIC, not computed).** No script computes saturation and the cores were not saved, so the following is unverified. The near-miss cores are presumably saturated. Every point on an empty line also lies on a line of load K, which is the expected state of a locally optimal core. A "bounded remainder" cannot add to a saturated core: it would have to replace part of it, and then it is no longer a remainder.

**Interpretation (heuristic).** The pure G36 lottery behaves like the other group sweeps (W22/W23/W25: hesse closest misses at 199). The apparent success edges (p ≈ 105 at cap 7, p ≈ 140 at cap 8) are artefacts of the 60 s / single-seed local-search budget: at cap 8 the time to solution is 1, 1, 2, 2, 2, 2, 2, 6, 52 s at p = 61..139 (`out/sweep_K8_G36.txt`), so the failure at 151 is the budget running out. The real (still DATA) support is the repo's long-budget lsinv runs (`results/lsinv/run_*`), which list hesse_sub as an unresolved timeout at K = 7/8 for p ≥ 199. (An earlier sentence comparing this with c ≈ 1.05 ln p was incoherent, since that trend predicts caps 5–6 at 151, and is deleted.) Nothing here suggests a bounded-cap family.

## 4. What is solid, heuristic, refuted

- SOLID: Stab(p103 witness) = G36 = hesse_sub (order 36, complete frame search). S is 11 G36-orbits. The 45-point pieces are E[3] plus two ±-coset pairs, i.e. a union of 5/13 E[3]-cosets indexed by {0,±2,±6} and {0,±3,±4} ⊂ Z/13. They are not subgroup cosets.
- SOLID but REPEAT: Lemma M (proof sketch with standard Chebotarev/Goursat) = W33-synthesis Closure Lemma = W38 Thm A / Cor. A.2 (D = 3, σ = 3^{-k}); E = ∅ case in AGY 2510.15332. Asymptotic only, vacuous at p ≈ 100 for k ≥ 3. Numerical agreement at p = 103 (k ≤ 4); small-q rows are noise or outside scope.
- SOLID (classical): translations by non-3-torsion points are not projective. HEURISTIC (repeat of W31-elliptic-pencil): "H9 is the only pencil-uniform coset structure".
- DATA: the doubling on {84, 72} is a birthday event (P ≈ 0.30). The new p = 103 cap-7 G36 set has no doubling.
- DATA: pure G36 cap-8 sets at all 9 primes p ≡ 1 mod 3 with 61 ≤ p ≤ 139. None found at p = 151..211 within the 60 s single-seed budget (a tool artefact, not a frontier). The free-remainder repairs that CP-SAT settled were INFEASIBLE (157, 163, 181 at cap 8; 109, 127 at cap 7); p = 151 cap 8 was UNKNOWN.
- NOT SUPPORTED: "the p = 103 partial Hesse cover signals a YES-type coset construction outside AGY containment". The witness is explained by G36 symmetry plus a P ≈ 0.30 coincidence. This does not refute non-invariant partial-cover mechanisms at k ≍ log p (AGY Thm 1.4 regime), which are untested here.
- HEURISTIC: the near-miss cores are saturated (not computed).
- Novelty: the dissection was not found in the repo / literature read (it executes the W46-curve-incidence-test untried variant). Lemma M is a REPEAT: the W33-synthesis Closure Lemma, which is W38 Theorem A / Cor. A.2 with D = 3 and σ = 3^{-k}; the E = ∅ case is AGY 2510.15332. The new parts are only the short Goursat/dual-curve proof for cubics and the application to this witness. The coset/pencil discussion repeats W31-elliptic-pencil.

## 5. Untried variants

- Proving uniformity in k for Lemma M, which would give a remainder ≥ p^{1−k log 3/log p}. This needs a degree-uniform Chebotarev (W38 territory).
- Pure H9 (order 9, finer granularity) or H18 cores at p = 151..211 with a longer local search. `hybrid.py` supports the groups `H9` and `H18`; they were not run.
- An exact (DFS/CP-SAT) G36 search at p = 151, 157, cap 8, with a long budget, to replace the budget artefact by a real frontier.
- Non-invariant coset partial covers on k ≍ log p members (the AGY Thm 1.4 regime), untested here.
- Save the near-miss cores and compute their saturation.
- A core with an exchange remainder (delete core points as well as add free points), which is no longer "bounded remainder".

---

## TRIED_LOG entry draft

### W49-p103-partial-hesse — Dissection of the p = 103 cap-7 witness (45/117 on two Hesse cubics) and coset partial covers on Hesse members + free remainder
- **Wave / dir:** wave 49, `2026-12-13_wave49_p103_partial_hesse/` (memo.md; scripts/pg.py, stabiliser.py, ecgroup.py, dissect.py, stab_all.py, pairstats.py, lemma_check.py, hybrid.py, lscore.c, run_sweep.sh, run_slack.sh; out/)
- **Direction:** structure analysis of a witness, plus a YES-construction test (coset partial covers + bounded remainder)
- **Method & exact parameters:**
  - Complete stabiliser computation: point-load-histogram classes, frame enumeration, projectivity test.
  - Hesse group law with origin (1:−1:0); [3]-image in 3E ≅ Z/13.
  - Birthday Monte Carlo (20,000 draws).
  - Lemma M: Chebotarev with monodromy S_3^k; checked at p = 103 (Hesse members), k ≤ 5 (the p = 61 row drew members with replacement and is deleted; q = 9, 27 rows are outside the hypotheses).
  - G36 core: tabu local search 60 s, then a CP-SAT minimum free remainder (60–90 s, 1 worker) at p ≡ 1 mod 3, 61..211, K = 8 (and K = 7 to 151); slack variant (core cap K−1).
  - About 55 CPU-min, ≤ 2 processes, nice 19.
- **Outcome:**
  - SOLID: Stab = hesse_sub G36 (order 36); S = 11 G36-orbits. The 45-point pieces on t = 84, 72 are E[3] ∪ two ±a + E[3] coset pairs (index sets {0,±2,±6}, {0,±3,±4} in 3E ≅ Z/13), forced by H9 and −1 invariance, and not subgroup cosets.
  - SOLID but REPEAT: Lemma M, N_0 = 3^{-k}p² + O_k(p^{3/2}), so a remainder ≥ (3^{-k} − o(1))p is needed for any bounded number of cubics. It is the W33-synthesis Closure Lemma = W38 Thm A / Cor. A.2 (D = 3, σ = 3^{-k}); E = ∅ case in AGY 2510.15332; asymptotic only, vacuous at p ≈ 100 for k ≥ 3.
  - Classical: only E[3]-translations are projective. HEURISTIC (repeat of W31-elliptic-pencil): H9 is the only pencil-uniform coset structure.
  - DATA: the doubling is a birthday event (P = 0.30). A new G36 cap-7 set at 103 has no doubling. Pure G36 cap-8 sets at 61..139; none at 151..211; remainder repair INFEASIBLE (CP-SAT, for the returned cores) at 157, 163, 181 (cap 8) and 109, 127 (cap 7), UNKNOWN at 151. The p ≈ 140 edge is a 60 s budget artefact. "Near-miss cores are saturated" is HEURISTIC (not computed).
  - 4 sets verified by 2 checkers (out/witnesses/).
- **Why it stopped:** the partial cover is symmetry plus coincidence. Bounded members need a remainder Θ(p) (known Closure Lemma). HEURISTIC: unbounded members reduce to the group-invariant lottery (W22/W23/W25) only for collineation-induced coset choices; its apparent end near p ≈ 140 at cap 8 is a budget artefact. No bounded-cap mechanism.
- **Untried variants:** degree-uniform Lemma M; H9/H18 cores at 151..211; exact long-budget G36 search at 151/157 cap 8; non-invariant pieces on k ≍ log p members; saturation of saved cores; exchange (non-additive) remainders.
