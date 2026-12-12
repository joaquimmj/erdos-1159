# Wave 29: minimum cap-4 violation cost Σ_L g(|S∩L|) in PG(2,q), q = 13..31 (TRIED_LOG id W29-violcost)

Date: 2026-12-12. Follows W28-p1-mod3stab §3 item 1 ("a lower bound on the near-cap-4 violation cost that grows with p").

Reviewed adversarially (`review.md`, GO after required edits R1–R10, all applied below).

Labels: **[SOLID]** proved here (elementary) or exact recomputation; **[SOLVER]** solver verdict, no proof checked; **[HEURISTIC]** interpretation; **[NOT EVIDENCE]** a number that cannot bear on the question.

## 0. Summary

- Quantity: V(q) = min over all S ⊂ PG(2,q) of cost(S) = Σ_L g(y_L), with g(y) = [y ≢ 1 mod 3] + (y−1)(y−4)/2 (W28-p1-mod3stab, identity I1). g ≥ 0, g = 0 exactly on loads 1..4, g ≡ 0 mod 3, g(0) = g(5) = 3, g(6) = 6, g(7) = 9, g(8) = 15. V(q) = 0 iff PG(2,q) has a cap-4 blocking set.
- Upper bounds (two searches; every best set re-verified from coordinates by `verify_best.py`, which shares the field code `gen_plane.gf` with the line-file builder, and independently re-verified in review with its own field arithmetic and pair-line enumeration, 20/20) [SOLID as upper bounds]:

| q | 13 | 16 | 17 | 19 | 23 | 25 | 27 | 29 | 31 |
|---|---|---|---|---|---|---|---|---|---|
| best cost found | 12 | 36 | 42* | 66 | 123 | 153 | 195 | 237 | 285 |
| best/N | 0.066 | 0.132 | 0.137* | 0.173 | 0.222 | 0.235 | 0.258 | 0.272 | 0.287 |
| true V(q) known | ∈ {3, 6, 9, 12} | **0** | ? | ? | ? | **≤ 108** | **0** | ? | ? |

  \* q = 17: the memo's sweep gave 45; a review rerun (`vt.c`, seed 99, 40 s) found cost 42 (37 points; t0 = 8, t5 = 2, t6 = 2), independently verified (§2).

  V(7) = V(11) = 0 is found by tabu (archived) in under a second; annealing also reaches 0 (review rerun, not archived).

  V(13) ∈ {3, 6, 9, 12}: V(13) ≥ 3 holds since c(PG(2,13)) = 5 (pipeline 24/24 accepted, `results/q13_cap4_status.md`; human-review audit items pending), and V ≡ 0 mod 3.
- Calibration [SOLID] (an extension of the W28-p4-violfloor barrier to the soft cap-4 cost, not a new barrier): the repo has cost-0 sets at q = 16 (39 points) and q = 27 (54 points), and a cost-108 set at q = 25 (the PG25_c5 witness). Both searches stay at 36, 195–201 and 153–162 there. The local-search floor sits on one smooth curve in q through primes and prime powers alike. It therefore cannot tell q = 16, 27 (V = 0) from q = 17, 29.
- Answer to the question [NOT EVIDENCE]: the best cost *found* grows steadily (roughly 0.3·N by q = 31, no plateau). The calibration shows this growth is a property of the search, not of V(q). The data neither support nor refute "V(p) grows with p".
- Lower bounds [SOLID / SOLVER]: every counting relaxation tried gives 0 for s = 22..35 at p = 13 (LP window f(s) ≥ 0 is [20,37]; the repo window of W1-A03-T1 is [21,36]). The point-profile + line-type ILP has cost-0 integer solutions for s = 22..35 at p = 13 (already W6-arith-P / W6-arith-B at a stronger P level) and s = 34..40 at p = 17 (exactly re-checked). The positive lower bound V(13) ≥ 3 holds, from c(PG(2,13)) = 5 (pipeline 24/24 accepted, human-review audit items pending); hence V(13) ∈ {3, 6, 9, 12}. The first open positive step is V(13) ≥ 6, i.e. excluding F2(a) and F2(b).

**ROUTE TO PROOF: no.** The growth seen is algorithmic: it is equally present at q = 16 and 27, where cost-0 sets exist. Counting relaxations are 0 for s = 22..35 (p = 13). V(13) ≥ 3 follows from c(PG(2,13)) = 5; the next step, V(13) ≥ 6, needs F2(a) (W17-affine-sat11, open) and F2(b) excluded.

## 1. Setting

- PG(2,q) with N = q²+q+1, S a point set, y_L = |S∩L|.
- cost(S) = Σ_L g(y_L) = E(S) − f(s), where E is the number of lines with y ≢ 1 mod 3 (W28 I1) [SOLID, from W28].
- Facts used here [SOLID, elementary]:
  - (F1) cost ≡ 0 mod 3 (not new: W28-p1-mod3stab §I1). (y−1)(y−4)/2 ≡ 0 (mod 3) if y ≡ 1 (mod 3) and ≡ 2 otherwise: (y−1)(y−4) ≡ (y−1)² mod 3, and 2^{-1} ≡ 2. The indicator adds 1 exactly when y ≢ 1, so g ≡ 0 mod 3 (also checked for y = 0..12).
  - (F2) (immediate corollary) cost = 3 iff either (a) exactly one external line and all other loads in 1..4, i.e. S is a cap-4 blocking set of the affine plane AG(2,q) = PG(2,q) minus that line; or (b) exactly one 5-secant and all other loads in 1..4. Reason: g(y) ≥ 6 for y ≥ 6, g(y) = 3 only at y = 0, 5, and g(y) = 0 only at 1..4.
  - (F3) (immediate corollary; essentially W3-supersat4 T1) cost ≤ 3·e_4, where e_4 is the hard-cap external-line minimum of W2-eK / W3-supersat4. A cost-K set has at most K/3 external lines and maximum load ≤ 4 + √(2K).
- The p = 13 near-misses in `results/q13_nearmiss` have cost 12 (4 external lines, hard cap 4) and 15 (one 8-secant) (W28).

## 2. Upper bounds (DATA; `data/runs/`, `data/verify_best.txt`)

Methods:
- `scripts/vt.c` (tabu). It keeps the exact flip gain of every point, flips the best non-tabu point (with aspiration), and uses tenure 7 + q/2 + rand(q+1). A round stops after 20000 non-improving steps. Each round starts every 5th time from a fresh random set (density 2.2/q), otherwise from a kick of q/2+2 random flips of the best set.
- `scripts/vc.c` (annealing). Single-point flips, geometric cooling T = 2 → 0.15 over 30000 sweeps per restart, fresh random start.
- Both programs read the line file made by `scripts/gen_plane.py`. For q = 16, 25, 27 that script builds GF(q) from a brute-force irreducible polynomial (x⁴+x³+1 for 16, x²+x+1 over F₅ for 25, x³+2x²+1 for 27; recorded in the `.pts` header).
- Budgets (one core, nice 19): vt 60 s at q = 13; 120 s at 16, 17; 150 s at 19; 180 s at 23, 25, 27; 240 s at 29, 31. vc 60 s per q.
- Checks:
  - Each program recomputes the cost of its best set from scratch.
  - `scripts/verify_best.py` recomputes all 20 best sets from coordinates, testing incidence of every dual triple with the field tables. It uses neither the line files nor the C code, but it imports `gen_plane.gf`, the same field code that built the line files. Result: 20/20 OK. Independently re-verified in review (own field arithmetic, pair-line enumeration), 20/20.
  - Before the sweep, a ~3-minute pilot at p = 13 (vc with 300 / 3000 / 30000 / 300000 sweeps, and vt for 30 s; logs not kept) also ended at 12 every time.

| q | vt best (size) | vt rounds hitting best | vc best (size) | best load profile (t0 … t7) |
|---|---|---|---|---|
| 13 | 12 (28) | 2133 / 3083 | 12 (27) | vt: t0=2, t5=2; vc: t6=2; review rerun: t0=3, t5=1; pilot only (no archived set): t0=1, t5=1, t6=1 |
| 16 | 36 (34) | 2357 / 4498 | 36 (35) | t0=10, t5=2 / t0=7, t5=5 |
| 17 | 45 (37) | 3276 / 4729 | 45 (36) | t0=6, t5=4, t6=1, t7=1; review rerun (vt, seed 99, 40 s): **42** (37), t0=8, t5=2, t6=2 |
| 19 | 66 (40) | 3250 / 4962 | 69 (42) | t0=9, t5=9, t6=2 |
| 23 | 126 (49) | 3329 / 4651 | **123** (48) | t0=24, t5=12, t6=1, t7=1 |
| 25 | 162 (53) | 2879 / 4062 | **153** (53) | t0=26, t5=16, t6=3, t7=1 |
| 27 | 201 (57) | 2381 / 3280 | **195** (58) | t0=30, t5=24, t6=4, t7=1 |
| 29 | 240 (60) | 2731 / 3804 | **237** (62) | t0=41, t5=25, t6=2, t7=3 |
| 31 | 288 (64) | 824 / 3666 | **285** (63) | t0=52, t5=21, t6=2, t7=6 |

Review set at q = 17 (cost 42, independently verified; indices into `data/planes/pg17.txt.pts`): 4 20 28 29 33 40 56 72 74 80 82 86 109 123 133 141 145 152 157 163 165 169 171 188 198 220 234 235 252 255 256 257 260 280 283 287 299. A seed-99 rerun at q = 16 gave 36 again.

Readings:
- [DATA] The per-round agreement (e.g. 3276/4729 rounds at 45 for q = 17) measures the basin of a seed, not convergence: another seed improves q = 17 to 42. For q ≥ 23 annealing beats tabu by 3–9.
- [DATA] At p = 13 at least four cost-12 load types appear: {two 0-lines, two 5-lines}, {two 6-lines} (archived), {three 0-lines, one 5-line} (review rerun), and the repo's {four 0-lines}; {one 0-, one 5-, one 6-line} was seen only in the pilot, with no archived set. Neither search found cost 3, 6 or 9 in about 6400 rounds/restarts.
- [DATA] Comparison with 3·e_4 (F3, W3-supersat4 upper bounds e_4 ≤ 4, 20, 56, 108 at p = 13, 17, 23, 29): 12, 60, 168, 324 against 12, 42, 123, 237 here. Allowing overloads helps by about 25%.
- [DATA] best/N rises from 0.066 to 0.287 over q = 13..31. This matches the e_4/N trend of W3 (0.022 → 0.15–0.19 for p ≤ 61) and of W28-p4 at larger caps.

## 3. Calibration against prime powers (SOLID; `data/witness_cost.txt`)

`scripts/witness_cost.py` evaluates g on the wave-25 witnesses using the wave-25 plane builder.

| witness | q | |S| | cost | load profile |
|---|---|---|---|---|
| PG16_c4 | 16 | 39 | **0** | t1=117, t2=39, t4=117 |
| PG27_c4 | 27 | 54 | **0** | t1=470, t2=27, t3=52, t4=208 |
| PG25_c5 | 25 | 45 | **108** | t1=450, t3=120, t4=45, t5=36 |

- The searches report 36 at q = 16, 195 at q = 27 and 153 at q = 25. These are far above the true minima (0, 0, ≤ 108).
- On the q-axis these values interpolate smoothly between the prime values (13: 12, 17: 42–45; 23: 123, 29: 237).
- Hence [HEURISTIC, strongly supported]: an unstructured local search sees PG(2,16) and PG(2,27) exactly like neighbouring prime planes. Its floor is set by q, not by whether a cost-0 set exists. A growing search floor at primes is therefore **not evidence** that V(p) grows. This extends the W28-p4-violfloor barrier (hard-cap e_K at caps 5–8) to the soft quadratic cost at cap 4; it is not a new barrier.
- The cost-0 set at 16 is invariant under the Singer subgroup of order 39 (wave 25); the group of PG27_c4 is [UNSOURCED] here. A search restricted to group orbits would be the right instrument at primes, but that is the repo's existing invariant-search line (W22B/W23/W25); not repeated here.

## 4. Lower-bound attempts

### 4.1 Line-type LP [SOLID]

The only exact linear data on line types are Σt_i = N, Σ i·t_i = s(q+1) and Σ i(i−1)·t_i = s(s−1).

- Here Σ g(i) t_i = −f(s) + Σ_{i≢1 (3)} t_i, and the first term is fixed by s.
- Inside the LP window f(s) ≥ 0, i.e. s = 20..37 at p = 13 and s = 27..46 at p = 17 (the repo window of W1-A03-T1 is [21,36] at p = 13), loads {1,2,3,4} meet the three moments with t ≥ 0. So the LP value is 0, and it remains 0 with integrality (examples in 4.2).
- This is the W24 judgement ("the two moment identities give c ≥ 4 and nothing more") restated for the cost.

### 4.2 Point-profile + line-type ILP ("P level") [SOLVER, solutions exactly re-checked; `scripts/plevel_ilp.py`, `data/plevel_ilp.txt`]

Variables:
- t_i (line types);
- counts of S-points by profile a (a_i = number of lines of load i through the point, with Σa_i = q+1 and Σ(i−1)a_i = s−1);
- counts of off-S points by profile b (Σb_i = q+1, Σ i·b_i = s);
- double-counting rows Σ n_a a_i = i·t_i and Σ m_b b_i = (q+1−i)·t_i.

Loads were restricted to 0..4, and the objective was min Σ g t (here = 3·t0). With this restriction the positive values below are P-level lower bounds on 3·e_4(s) (a hard-cap relaxation), **not** on the cost. A review rerun with loads 0..6 gives 6, 6, 6, 9 at s = 20, 21, 36, 37. Solver: HiGHS MILP; each returned solution was re-checked in exact integers.

| p | s | min 3·t0 (P level, loads 0..4) |
|---|---|---|
| 13 | 20, 21 | 9, 6 |
| 13 | 22..35 | **0** (every s) |
| 13 | 36, 37 | 9, 9 |
| 17 | 34..40 (only range run) | **0** (every s) |

- This P level is weaker than W6-arith's, which also has mod-3 pencil identities and excludes s = 35 at p = 13. The cost-0 P-level feasibility at p = 13 is not new (W6-arith-P on [22,34]; W6-arith-B gives P-level witnesses for all p ≡ 1 mod 3). New here: the cost-0 range at p = 17 (s = 34..40) and the restricted-load numbers. No counting layer of this kind can exceed 0 for s = 22..35 (p = 13).
- The wave-19 Tarski barrier explains why: such systems are feasible at q = 3^r, so a q-polynomial certificate cannot exist.
- At a fixed q the only escape known in the repo is the exhaustive SAT/xcc pipeline.

### 4.3 What a positive lower bound would cost [SOLID reasoning, no computation]

- V(13) ≥ 3 ⇔ c(PG(2,13)) ≥ 5. This now holds: V(13) ≥ 3 (from c(PG(2,13)) = 5, pipeline 24/24 accepted, human-review audit items pending); hence V(13) ∈ {3, 6, 9, 12}.
- No new PG(2,13) compute was started. CP-SAT with symmetry breaking at p = 13 or 17 would have to reprove at least this (W10-q17 estimates about 10¹⁰ CPU-h for the cap-4 case at q = 17 without a better normal form), so it was not attempted under the 75-minute cap.
- V(13) ≥ 6 needs, by F1 and F2, the cap-4 exclusion plus two cost-3 exclusions: (a) no cap-4 affine blocking set in AG(2,13) (open: W17-affine-sat11, c_aff(AG(2,13)) ∈ {4,5} undecided), and (b) no set with a single 5-secant and all other loads in 1..4. Neither is in the repo (c_aff is known only for q ≤ 9, W17-affine), and each is a SAT problem of the same size as the projective one.
- So the first open positive step, V(13) ≥ 6, is F2(a) + F2(b): each is a SAT problem of the size of the (now closed) projective pipeline.

## 5. Verdict

- SOLID:
  - F1 (cost ≡ 0 mod 3), F2 (characterisation of cost 3), F3.
  - The upper bounds in §2 (20 sets verified by `verify_best.py` and independently in review; q = 17 improved to 42 in review).
  - The witness costs 0, 0, 108 at q = 16, 27, 25.
  - The line-type LP value 0 in the LP window [20,37] (p = 13).
  - V(13) ≥ 3 (from c(PG(2,13)) = 5, pipeline 24/24 accepted, human-review audit items pending); hence V(13) ∈ {3, 6, 9, 12}.
- SOLVER: P-level ILP min cost 0 for s = 22..35 (p = 13) and s = 34..40 (p = 17). The solutions are exactly re-checked, so "0 is attained by the relaxation" is solid. The positive entries 9, 6, 9, 9 at s = 20, 21, 36, 37 are solver verdicts for loads restricted to 0..4 (P-level lower bounds on 3·e_4, not on the cost); with loads 0..6 they are 6, 6, 6, 9.
- NOT EVIDENCE: the rising search floor (12 → 285, best/N 0.066 → 0.287). It is reproduced at q = 16 and 27, where V = 0.
- HEURISTIC: the near-misses at 13 come in at least four load types, all of cost 12. This suggests 12 is a robust search floor at p = 13 rather than the true V(13).
- Novelty: F1 is W28-p1-mod3stab I1; F2 and F3 are immediate corollaries (F3 essentially W3-supersat4 T1); the P-level cost-0 results at p = 13 are W6-arith-P / W6-arith-B. New: the cost tables for q = 13..31, the calibration, the p = 17 ILP range and the restricted-load numbers. §3 extends the W28-p4 barrier. Reviewed (`review.md`).

ROUTE TO PROOF: no. The best cost does not plateau in the data, but the same growth occurs where cost-0 sets exist (q = 16, 27). Counting relaxations give 0 for s = 22..35 (p = 13); V(13) ≥ 3 holds via c(PG(2,13)) = 5, and V(13) ≥ 6 needs F2(a) (W17-affine-sat11) and F2(b).

## 6. Files

- `scripts/gen_plane.py`: PG(2,q) for q ≤ 64 (prime or prime power). It writes `pg<q>.txt` (lines) and `pg<q>.txt.pts` (points). Only the `.pts` files are kept; `run_main.sh` regenerates the line files.
- `scripts/vt.c`, `scripts/vc.c`: tabu and annealing searches (`gcc -O2 vt.c -o vt`, `gcc -O2 vc.c -o vc -lm`).
- `scripts/run_main.sh`: the exact sweep (run from `scripts/`).
- `scripts/verify_best.py`: coordinate check (shares `gen_plane.gf` with the line-file builder; paths relative to the script).
- `scripts/witness_cost.py`: wave-25 witness costs (reads the wave-25 directory, paths relative to the script).
- `scripts/plevel_ilp.py`: P-level ILP (`plevel_ilp.py q 4 s_lo s_hi`).
- `data/runs/`: best sets (point indices into `data/planes/pg<q>.txt.pts`) and logs. Per-round tabu lines are compressed into a `round_best_hist` table; annealing logs are kept per restart.
- `data/verify_best.txt`, `data/witness_cost.txt`, `data/plevel_ilp.txt`, `data/run_main.out`.
- Compute: about 60 CPU-minutes on one core at nice 19 (sweep about 42 min, ILP about 2 min, checks and pilots the rest).

## 7. TRIED_LOG entry draft

```
### W29-violcost — Minimum cap-4 violation cost V(q) = min_S Σ_L g(|S∩L|), q = 13..31 incl. 16, 25, 27
- **Wave / dir:** wave 29, 2026-12-12_wave29_violcost
- **Direction:** NO-direction test (data) + lower-bound attempt
- **Method & exact parameters:**
  - g(y) = [y≢1 mod 3] + (y−1)(y−4)/2 (W28-p1-mod3stab I1). F1: cost ≡ 0 mod 3 (= W28-p1-mod3stab I1). Immediate corollaries: F2: cost 3 ⇔ cap-4 affine blocking set in AG(2,q) (W17-affine-sat11 at q = 13) or exactly one 5-secant with other loads in 1..4; F3: cost ≤ 3e_4 (essentially W3-supersat4 T1).
  - Upper bounds: tabu vt.c (exact gains, tenure 7+q/2+rand(q+1), 20000 no-improve, kicks) 60–240 s/q; annealing vc.c (T 2→0.15, 30000 sweeps/restart) 60 s/q; q = 7, 11, 13, 16, 17, 19, 23, 25, 27, 29, 31; one core, nice 19.
  - Verification: all 20 best sets recomputed from coordinates (verify_best.py; shares gen_plane.gf with the line-file builder) and independently in review (own field arithmetic, pair-line enumeration), 20/20.
  - Calibration: g evaluated on wave-25 witnesses PG16_c4, PG27_c4, PG25_c5.
  - Lower bounds: line-type LP (LP window f(s) ≥ 0: s = 20..37 at p = 13); point-profile + line-type ILP (HiGHS, loads 0..4, exact re-check) at p = 13 (s = 20..37) and p = 17 (s = 34..40).
- **Outcome:**
  - Best costs: 12, 36, 42, 66, 123, 153, 195, 237, 285 at q = 13, 16, 17, 19, 23, 25, 27, 29, 31 (best/N 0.066 → 0.287; q = 17: 45 in the sweep, 42 in a review rerun with another seed, so round agreement measures a seed's basin, not convergence); V(7) = V(11) = 0 found by tabu (archived; annealing also reaches 0 in review, not archived).
  - p = 13: 12 is hit in 2133/3083 tabu rounds; at least four cost-12 load types (two 0 + two 5; two 6; three 0 + one 5 (review); the repo's four 0-lines; 0+5+6 pilot only, not archived); nothing below 12.
  - Calibration (SOLID): witnesses give cost 0 at q = 16 and 27, and 108 at q = 25, while the searches give 36, 195–201 and 153–162, smoothly interpolating the primes. The rising floor is algorithmic, NOT EVIDENCE for growth of V(p).
  - ILP min cost 0 for every s = 22..35 (p = 13; not new, W6-arith-P / W6-arith-B) and 34..40 (p = 17); LP 0 on the LP window [20,37] (repo window W1-A03-T1 is [21,36]). The positive ILP values 9, 6, 9, 9 at s = 20, 21, 36, 37 are for loads restricted to 0..4 (lower bounds on 3·e_4, not on the cost); with loads 0..6: 6, 6, 6, 9.
  - V(13) ≥ 3 (from c(PG(2,13)) = 5, pipeline 24/24 accepted, human-review audit items pending); hence V(13) ∈ {3, 6, 9, 12}. The first open positive step is V(13) ≥ 6 = F2(a) (W17-affine-sat11, c_aff(AG(2,13)) ∈ {4,5} undecided) + F2(b).
  - Reviewed adversarially (review.md): GO after R1–R10 (8-30 status, novelty of F1, ILP labels, q = 17 bound, load types, field polynomials); ROUTE TO PROOF: no confirmed.
- **Why it stopped:** the upper-bound growth is reproduced where cost-0 sets exist (an extension of the W28-p4-violfloor barrier); counting relaxations are 0 for s = 22..35; any further positive lower bound needs new exhaustive SAT work (F2(a), F2(b)). ROUTE TO PROOF: no.
- **Untried variants:** group-orbit-restricted minimisation of the cost at primes (Singer subgroups, small diagonal groups) to get structured upper bounds comparable with q = 16, 27; F2(a), i.e. c_aff(AG(2,13)) ≤ 4? (W17-affine-sat11), and F2(b) as SAT problems; cost floors seeded from the q = 16 and 27 witnesses' group types at nearby primes.
```
