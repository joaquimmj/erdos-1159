# W42 — Two absorbers on a cubic at the window centre (lens: twoabsorber-cubic-centre)

Status: research memo, reviewed (review.md); KILL by search data: the shape fails from p = 41 like every three-graph
shape, its only distinctive constraint (the load-≤3 pencil at V) reproduces the failure alone under unrestricted
moves, nothing uses primality, and no new cap is reached. Review edits R1–R6 applied.

Direction: YES (construction). Parent: W34-c4_structured_f_sat_absorber, which listed this as its first untried variant: "two absorbers g_1, g_2 with f cubic (|S| ≈ 3p, centre of the window), against free three-graph and unrestricted controls of the same size".

Verdict: **killed as a YES route.** The cubic shape is a little better than the free three-graph control (the brief's KILL test, read literally, is not triggered). But it is clearly worse than unrestricted search at the same or smaller size, and it solves nothing new. The handicap is not the size class, as it was at 2p in W34. It is the column structure: the shape forces a point V whose pencil carries ≤ 3 points on every line but one.

Compute: about 31 CPU-minutes on one core at nice 19 (sweep 16 min, follow-ups 8.5 min, tuning and analysis about 6 min). The brief's protocol (5 seeds × 60 s for every cell) would have taken about 10 h, so the sweep uses 3 seeds × 8 s, stops early on a solve, and adds 60 s spot checks at p = 41 and 53.

## 1. Shape and controls

Coordinates: affine (x, y), slope points (m), V = (0:1:0), ℓ∞. All shapes are of the form S = Γ_{h_1} ∪ Γ_{h_2} ∪ Γ_{h_3} ∪ I, where each h_i: F_q → F_q ∪ {⊥} and I ⊆ ℓ∞. Coincident points are counted once.

| name | h_1 | h_2, h_3 | |S| max |
|---|---|---|---|
| CUBIC (the lens) | x³ fixed | free (local search) | 3q + |I| |
| FREE3 (control) | free | free | 3q + |I| |
| RANDF (control) | fixed uniformly random function | free | 3q + |I| |
| UNRES (control) | any point set, no column structure | — | 3q + C + 1 (cap; optionally lower) |
| CUB27b (q = 27 only) | 2x³ + x fixed | free | 3q + |I| |

The search is known to be weak (review R2): it misses sets known to exist. Cap 5 is known at every prime 23..43
(c(41) ≤ 5 with 99 points), and c ≤ 6 at p = 47, 53, 61 (the W2 53-witness has 168 ≈ 3.17p points, the same size
class). Every variant failing there measures search strength, and C = 5 does not discriminate (as already noted in
W34).

Search: `scripts/ls3.c`, min-conflicts with an optional tabu tenure. A violated line is picked at random and every repair is evaluated exactly: for a slot in that line's column, a move to each value or ⊥; for an infinity point, a toggle; under UNRES, an add or a swap. Noise is 0.01 and the tenure 0; both were tuned on p = 37, 53 with C = 6 over 9 settings. The penalty is 1 for an empty line and (k−C)(k−C+1)/2 for load k > C. The quadratic overload term was needed: with a linear penalty the search collapsed onto one nearly full line at C = 5. Every reported solution (207 sets) was re-verified by `scripts/verify.py`, which uses its own field arithmetic (it checks that the F_9 and F_27 moduli are irreducible) and its own homogeneous-coordinate lines: 207 OK, 0 failed.

## 2. Results

### 2.1 Main sweep (`data/sweep.txt`, `data/table.md`)

Each cell gives solved/seeds, min/median of the best number of violated lines, and the size range (of the solutions if any run solved, else of the best states). T = 8 s.

| p | C | CUBIC | FREE3 | UNRES (cap 3p+C+1) | RANDF |
|---|---|---|---|---|---|
| 17, 19 | 5 | 3/3 | 3/3 | 3/3 | – |
| 23 | 5 | 0/3, v=3 | 0/3, v=3 | 0/3, v=1 | – |
| 29 | 5 | v=15 | v=17 | v=13 | – |
| 31 | 5 | v=20 | v=21 | v=22 | – |
| 37 | 5 | v=44 | v=50 | v=50 | – |
| 17..37 | 6 | 3/3 (s = 49..110) | 3/3 | 3/3 | 3/3 up to 31; 0/3 at 37 (v=1) |
| 41 | 6 | 0/3, v=2 | 0/3, v=2 | **3/3** (s=122..125) | v=5 |
| 43 | 6 | v=4 | v=3 | **3/3** (s=126..129) | v=7 |
| 47 | 6 | v=8 | v=13 | v=3 | v=18 |
| 53 | 6 | v=23 | v=25 | v=20 | v=32 |
| 59 | 6 | v=45 | v=54 | v=46 | v=59 |
| 61 | 6 | v=49 | v=60 | v=54 | v=68 |
| 31..61 | 7 | 3/3 everywhere | 3/3 | 3/3 | – |

Characteristic 3 (same protocol):

| q | C | CUBIC | CUB27b | FREE3 | UNRES |
|---|---|---|---|---|---|
| 9 | 4 | 3/3 (s=18) | – | 3/3 (s=22..23) | 3/3 (s=18) |
| 9 | 5 | 3/3 | – | 3/3 | 3/3 |
| 27 | 4 | **3/3 (s=54)** | **3/3 (s=54)** | 0/3, v=73 | 0/3, v=77 |
| 27 | 5 | **3/3** (s=64..65) | 3/3 | 0/3, v=11 | 0/3, v=8 |
| 27 | 6 | 3/3 | 3/3 | 3/3 | 3/3 |

### 2.2 Follow-ups (`data/extra.txt`)

- **Reviewer control (review §2, R6; HEURISTIC, search data).** UNRES moves kept exactly, plus only "vertical lines
  have load ≤ k, V ∉ S" (C = 6, 8 s, noise 0.01, tenure 0): vertical cap 3 gives **0/9** at p = 41 (best v = 2–4)
  and **0/6** at p = 43 (best v = 5–8); vertical cap **4** solves **3/3** at p = 41 (0.5–3.3 s, 119–122 points,
  verified). So the column constraint alone reproduces the column-shape failure with the same move set and size,
  and relaxing it to 4 removes it. Repo witnesses: the W2 cap-6 sets have min #{load ≥ 4 lines through P ∉ S} = 16
  (p = 53, 168 points) and 20 (p = 61, 195 points); the cap-5 p = 37 set (77 points) has 3. None admits the
  three-graph shape (which needs ≤ 1).
- 60 s runs at C = 6: p = 41: CUBIC best 1, 1; FREE3 best 2, 3. p = 53: CUBIC best 25, 21; FREE3 best 28, 27. No solves. Longer runs change the picture only slightly.
- Eight seeds in total at p = 47, C = 6 (8 s): CUBIC best {8, 8, 9, 9, 9, 10, 11, 11}, against FREE3 {11, 12, 13, 13, 13, 13, 15, 15}. The ranges touch only at 11 (medians 9 vs 13), so the edge over FREE3 is real at this budget.
- **Size-class test:** UNRES with its size cap lowered to 3p (123 at p = 41, 129 at p = 43) and to 3p − 3 (120 at p = 41, 126 at p = 43) solves C = 6 in **12/12 runs**, in 0.05–7.9 s (solutions of 119–129 points). CUBIC and FREE3 at the same sizes (117–122 and 123–127 points in their best states) fail even in 60 s.

### 2.3 Structure of the solutions

- q = 27, C = 4 (`data/fit27.txt`): all three CUBIC solutions are exactly Γ_{x³} ∪ Γ_{a x^{3^i} + d} ∪ {one point of ℓ∞}, with (i, a) = (2, 21), (2, 17) and (1, 23). The second graph shares one point with Γ_{x³}, so 27 + 26 + 1 = 54 = 2q (review R5). These are the known characteristic-3 two-graph sets (W25 §3 / W33 S_{3^r}; c(PG(2,27)) = 4). The second absorber is unused (⊥). The search rediscovers the additive construction, and the unstructured controls cannot find any cap-4 set. This is a positive control for the method. It is not new.
- q = 9, C = 4 (corrected in review R3): 18-point sets Γ_{x³} ∪ Γ_{a x³ + 7} ∪ {pt}, a ∈ {4, 5, 8}, the two graphs sharing one point (9 + 8 + 1), with extra point (1:0:0) or V. This is the two-additive-graph construction of W33 at q = 9; W34's q = 9 object was the 13-point Baer subplane, a different set.
- Primes (`data/analyze27.txt`): the absorbers in the CUBIC solutions at p = 41..53, C = 7, have no fit by a·x³ + b·x + c (0 points fitted). Columns are almost all full (column profile {3: p} or {3: p−1, 2: 1}), and |I| = C.

## 3. Statements

**Lemma 1 (solid; elementary, folklore).** Let p > 3 be prime. Among the p² non-vertical lines y = mx + b, the numbers meeting Γ_{x³} in exactly k points are
T_3 = (p−1)(p−2)/6, T_2 = p − 1, T_1 = (p² − p + 2)/2, T_0 = (p² − 1)/3.
Γ_{x³} ∪ {V} is the cuspidal cubic yz² = x³, so every line meets it in ≤ 3 points.

*Proof.* The line meets the graph at the roots of x³ − mx − b, which has no x² term. Three distinct roots means a 3-subset {a, b, c} of F_p with a + b + c = 0. There are p² ordered solutions; 3p − 2 of them have a repeated entry (since 3a = 0 forces a = 0 when p ≠ 3), which gives T_3 = (p² − 3p + 2)/6. Exactly two roots means (x − a)²(x + 2a) with a ≠ 0, which gives T_2 = p − 1 (a = 0 is the triple root, counted in T_1). Counting incidences: each of the p graph points lies on p non-vertical lines, so 3T_3 + 2T_2 + T_1 = p², which gives T_1. Then T_0 = p² − T_1 − T_2 − T_3 = (p² − 1)/3. Checked by brute force at p = 17..41 (`data/verify.txt`; verify.py computes T0 as p² − Σ, so T0 is not checked independently there; the review's own brute force agrees at every prime 5..53). ∎

**Lemma 2 (solid; standard second moment).** A (1..C)-set of size s in a plane of order q satisfies s² − s(C(q+1) + 1) + C(q² + q + 1) ≤ 0. Asymptotically this is s/q ∈ [(C − √(C² − 4C))/2, (C + √(C² − 4C))/2], with centre Cq/2. For C = 5 the window is [1.38q, 3.62q], for C = 6 it is [1.27q, 4.73q], and for C = 7 it is [1.21q, 5.79q].

*Proof.* Σ_l k_l = s(q+1) and Σ_l k_l(k_l − 1) = s(s−1). Since 1 ≤ k ≤ C on every line, Σ_l (k_l − 1)(C − k_l) ≥ 0, and expanding gives Cs(q+1) − s(s−1) − C(q² + q + 1) ≥ 0. ∎

So |S| ≈ 3p is the asymptotic centre for C = 6 (the exact centre of the quadratic is (C(q+1)+1)/2 = 3q + 3.5), above the centre for C = 5, and below it for C = 7. This corrects the brief's loose "≈ 3p is the centre" to: the centre for C = 6.

**Lemma 3 (solid, trivial; the actual constraint of the shape).** In any CUBIC / FREE3 / RANDF set S with V ∉ S, every vertical line carries at most 3 points of S. The p vertical loads lie in [1, 3] and sum to |S| − |I|, so at least |S| − |I| − 2p of them equal 3. At the observed sizes (|S| − |I| ≥ 3p − 6) at least p − 6 vertical lines have load exactly 3. Hence ν(S) ≤ 1, where ν(S) = min over points P of #{lines through P with load ≥ 4}: only ℓ∞ can be heavy at V. (If V ∈ I the bound is 4 per vertical line instead; then the shape still forces ≤ 1 line of load ≥ 5 through V ∈ S, against 11–15 such lines through every point of S in the UNRES solutions at p = 41 (review R4). These V ∈ S cases are exactly the 6 of 72 prime column-shape solutions with ν = 6..11 in pencil.txt; they are not an escape from the obstruction.)

**Observation 4 (data, heuristic interpretation; corrected in review R4).** `data/pencil.txt` covers all prime solutions with p ≥ 29. Every column-shape solution has ν(S) ≤ 1 at V, except the 6 seeds with V ∈ S (ν = 6..11), where the shape still forces ≤ 1 line of load ≥ 5 through V (Lemma 3). All **51** UNRES solutions (27 at C = 6, 24 at C = 7; at p = 59, 61 only C = 7) have ν(S) between 6 and 16, rising with p: 6–7 at p = 29, 8–11 at 41, 15–16 at 61, i.e. the minimum ν is ≈ 0.2–0.27p. The per-point **mean** number of heavy lines is ≈ 0.35q (14.4–16.5 at p = 41), matching the random-set prediction q·P(Poisson(3) ≥ 4) ≈ 0.35q. So unconstrained solutions near |S| = 3p never contain a point whose pencil is nearly uniform at load 3, while the three-graph shapes impose one. Together with §2.2 (UNRES at the same size 3p − 3 solves at p = 41, 43; the column shapes do not, even in 60 s), the evidence says the handicap is the imposed low-variance pencil at V, not the size. The reviewer control of §2.2 (same UNRES moves, vertical cap 3: 0/9 at p = 41, 0/6 at p = 43; cap 4: 3/3 at p = 41) localises the handicap to the load-≤3 pencil much more sharply. This is heuristic: it is search data, not a SAT verdict, and the counting identities do not forbid such a pencil, since it involves only p + 1 of the p² + p + 1 lines. It ties in with W38-pencil-uniform-c4 (all lines through a point at load 3) and the W43 pencil-variance study. No theorem was proved here.

**Proposition 5 (heuristic; random-absorber model, `data/poisson_model.txt`).** Take the exact line types of Lemma 1 and add two independent uniformly random absorbers (Binomial(2p, 1/p) extra points per line). The expected fraction of violated non-vertical lines is then 0.127 / 0.075 / 0.054 at C = 5 / 6 / 7 (p = 37..61). For a free or random three-graph (Binomial(3p, 1/p)) it is 0.129 / 0.079 / 0.058. So the cap-3 structure of the cubic is worth only 2% / 5% / 8% at the random level. The observed edge of CUBIC over FREE3 at C = 6 is larger (residual violations about 0.8×: 8 vs 13 at p = 47, 45 vs 54 at 59, 49 vs 60 at 61). Local search exploits the cubic's lack of overloaded lines (the same effect as the CUBIC > RANDF gap, which is 8 vs 18 at p = 47). The edge is a constant factor on the residual count. It does not move the solvability threshold, which stays between p = 37 and p = 41 at C = 6 for all column shapes.

## 4. Size-class effect (requested record)

- At |S| ≈ 2p (W34) the obstruction was the size class: capped UNRES failed at the same level as the shapes.
- At |S| ≈ 3p (here) it is **not** the size class. UNRES capped at 3p − 3 solves C = 6 at p = 41, 43 in seconds, where every three-graph shape fails, so the column/pencil constraint (Lemma 3) is the handicap. At p ≥ 53 every variant fails within the budget at C = 6. UNRES (capped at 3p + 7) leads at p ≤ 53, and CUBIC has fewer residual violations at p = 59, 61 under 8 s. Nobody solves there.
- Solution sizes are pushed to the maximum the shape allows: column profile {3: p}, |I| = C at C = 7. UNRES solutions sit at 3p + 2 .. 3p + 6 when allowed, and at 3p − 4 .. 3p when capped.

## 5. Brief criteria

- KILL ("no better than the free three-graph control at p ≥ 37"): **not triggered literally.** CUBIC has about 10–25% fewer residual violations than FREE3 at p = 37 (C = 5) and at p = 47..61 (C = 6), with seed ranges touching only at 11 at p = 47 (medians 9 vs 13). But CUBIC never solves a cell that FREE3 fails, and it loses to UNRES at the same size at p = 41..53. As a YES route the shape is dominated by the unrestricted search.
- SUCCESS ("C ≤ 6 solved at p ≥ 53, beyond the repo's best cap"): **not met** (corrected in review R1). c(53), c(61) ≤ 6 are known (W2, 168 and 195 points), but no cap-6 set is known at p = 59 (wave-28 p4, W22B), so a C = 6 solve at 59 would have counted. CUBIC's best there is v = 45; cap 5 at p ≥ 47 is also unknown. The shape fails at C = 6 already from p = 41, and at C = 5 from p = 23 (where the search also misses known cap-5 sets).
- Primality: nothing here uses that p is prime. The only characteristic-sensitive phenomenon is the q = 27 success, where x³ is additive and recovers the known W33 construction.

## 6. Labels

- Lemma 1, Lemma 2, Lemma 3: solid. All are elementary or folklore; none is claimed as new.
- Observation 4 (pencil handicap): heuristic, supported by search data.
- Proposition 5: heuristic random model.
- q = 27 rediscovery: solid, verified, known.
- Every "fails" in this memo is a local-search failure within the stated time, not an UNSAT certificate.

## 7. Reproduction

From this directory: `sh scripts/sweep.sh` (about 16 min), then `sh scripts/extra.sh` (about 8.5 min), then `python3 scripts/verify.py data/sols.txt`, `python3 scripts/table.py data/sweep.txt`, `python3 scripts/pencil.py data/sols.txt`, `python3 scripts/analyze27.py data/sols.txt`, `python3 scripts/fit27.py data/sols.txt` and `python3 scripts/poisson_model.py`. The output column format of ls3 is documented in sweep.sh.

ROUTE TO PROOF: no — the cubic two-absorber shape is a column (three-graph) shape. Its handicap at |S| ≈ 3p is the forced load-≤3 pencil at V (the reviewer control reproduces the failure with that constraint alone, and relaxing it to 4 removes it), not anything arithmetic, and nothing uses primality. Cap 6 at p = 59 was open, but the shape fails there (v = 45).

---

## TRIED_LOG entry draft

### W42-twoabsorber-cubic-centre — Cubic plus two local-search absorbers at |S| ≈ 3p (window centre)
- **Wave / dir:** wave 42, `2026-12-13_wave42_twoabsorber_cubic_centre/` (memo.md; scripts/ls3.c (compile with `cc -O2`), sweep.sh, extra.sh, verify.py, table.py, pencil.py, analyze27.py, fit27.py, poisson_model.py; data/)
- **Direction:** YES (construction) → kill
- **Method & exact parameters:**
  - Shape S = Γ_{x³} ∪ Γ_{g1} ∪ Γ_{g2} ∪ I (g_i ∈ F_q ∪ {⊥}, I ⊆ ℓ∞), the first untried variant of W34-c4. Controls: free three-graph, a fixed random f plus two absorbers, unrestricted with |S| ≤ 3p+C+1 (also capped at 3p and 3p−3). At q = 27 also f = 2x³ + x.
  - Min-conflicts search (noise 0.01, no tabu, quadratic overload penalty), 3 seeds × 8 s with early stop: C = 5 at p = 17..37, C = 6 at p = 17..61, C = 7 at p = 31..61, q = 9 (C = 4, 5), q = 27 (C = 4..6). 60 s spot checks at p = 41, 53 (C = 6); 8 seeds at p = 47. 207 solutions re-verified independently. About 31 CPU-min. The brief's 5 × 60 s protocol was scaled down for the 60-min cap.
- **Outcome:**
  - DATA: at C = 6 all three-graph shapes solve up to p = 37 and fail from p = 41 (CUBIC best 1 violated line at p = 41 in 60 s; 8, 23, 45, 49 at p = 47, 53, 59, 61). C = 7 is solved by every variant up to 61 (uninformative). C = 5 fails from p = 23 for every variant. The search is weak: it misses known cap-5 sets at 23..43 and known cap-6 sets at 47, 53, 61.
  - CUBIC beats FREE3 by about 10–25% in residual violations (p = 47: 8–11 vs 11–15 over 8 seeds each) and beats random f by more. The random model predicts only 5% at C = 6. The edge is a constant factor and does not move the threshold.
  - Size class is NOT the obstruction at 3p: unrestricted search capped at 3p − 3 (120 / 126 points) solves C = 6 at p = 41, 43 in 12/12 runs (≤ 8 s), where every three-graph shape fails in 60 s.
  - SOLID (trivial): the column shapes force a point V with ≤ 3 points on every line but ℓ∞ (pencil variance ≈ 0); if V ∈ S, ≤ 1 line of load ≥ 5 through V. DATA: all 51 unrestricted solutions have ν(S) = min_P #{heavy (load ≥ 4) lines through P} = 6..16 (≈ 0.2–0.27p; the per-point mean ≈ 0.35p is the random level); the column shapes have ν ≤ 1. Reviewer control: UNRES moves with vertical cap 3 and V ∉ S fail at p = 41 (0/9) and 43 (0/6); with cap 4 they solve 3/3 at p = 41. Heuristic: the imposed uniform pencil is the handicap (cf. W38-pencil-uniform-c4, W43 pencil variance).
  - SOLID (folklore): line types of Γ_{x³} at p > 3: T_3 = (p−1)(p−2)/6, T_2 = p−1, T_1 = (p²−p+2)/2, T_0 = (p²−1)/3. Moment window s/q ∈ [(C−√(C²−4C))/2, (C+√(C²−4C))/2], so 3p is the (asymptotic) centre only for C = 6.
  - q = 27: CUBIC solves C = 4 in 3/3 runs (54 points) and every solution is Γ_{x³} ∪ Γ_{a x^{3^i}+d} (the known W33 two-graph); FREE3 and unrestricted fail (73, 77 violations). Positive control, known.
  - ROUTE TO PROOF: no.
- **Why it stopped:** two absorbers lift the W34 size-class obstruction but replace it with the column (pencil-uniform) constraint, which unrestricted search avoids at the same size; no primality used; no new cap (c(53), c(61) ≤ 6 known; cap 6 at p = 59 is open, but CUBIC reaches only v = 45 there; cap 5 at p ≥ 47 not approached).
- **Untried variants:**
  - Cubic plus absorbers without column structure (absorbers as free point sets of size about 2p), which isolates the cubic's contribution from the pencil constraint.
  - Exact SAT on the three-graph shape at p = 41, C = 6 (best 1 violated line) to turn "fails" into an UNSAT statement about pencil-uniform (1..6)-sets.
  - Count prime cap-5/6 witnesses in the repo by ν(S), to see whether some real witnesses have a nearly uniform pencil (later: the review did this for the W2 p = 53, 61 and the p = 37 cap-5 witnesses: ν = 16, 20, 3; none admits the shape).
