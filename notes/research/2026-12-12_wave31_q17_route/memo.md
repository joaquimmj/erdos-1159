# W31-q17-route: the next data point c(PG(2,17)) ∈ {4,5}. Residual cases, cost of the q = 13 route, the sym1719 job

Status: research memo, reviewed (review.md); NOT FEASIBLE — refinement of W10-q17 with the same conclusion: deciding c(PG(2,17)) by the q = 13 route costs at least ~2·10⁵ and plausibly ~10⁹ core-hours, far beyond 10⁴; sym1719 is not to be dispatched on the strength of this memo.

Wave 31, lens "next data point". Direction: data / feasibility (computer-assisted). Compute: 1 core, nice 19,
about 47 CPU-minutes in total (level 1 ≈ 3 min, item counts and type pruning < 1 min, xccl timing ≈ 43 min).
Nothing was dispatched, committed or added. Raw outputs are in `scripts/out/`. Labels: **[solid]** = exact
computation or proof; **[solver]** = MILP verdict without a certificate; **[heuristic]** = estimate.

## 0. Bottom line

- **[solid]** I reran level 1 at q = 17 from scratch and reproduced the repo's result exactly. That is 87 exact Farkas
  certificates plus the existing level-2 certificate, and the same **30 open cases (of 44) with the same t4 windows**.
  So a minimal cap-4 blocking set of PG(2,17) has 30 ≤ |S| ≤ 43. q = 19 also reproduces: 100 certificates, 31 of 47
  cases open, 34 ≤ |S| ≤ 47.
- **[solid]** Exact item counts (Burnside over PGL(2,17)) for the xcc split of those 30 cases:
  **239,882,160 items** before pruning. This method reproduces the q = 13 pencil counts of the paper exactly.
- **[solver]** P0-type pruning (the compute/typeprune logic) cuts this to **32,019,120 items**, a factor 7.5 that
  W10-q17 did not use. At q = 13 the same exploration reproduces the paper's kept counts exactly in all 6 cases tested.
- **[heuristic]** Cost of the xcc route with xccl 1.3 at q = 17 is about **7.5·10⁸ core-hours** (lower bound for
  11-38/39/40) end to end on GitHub Actions. This is an order-of-magnitude estimate; the per-case error can exceed
  10× (OVER₂ from one item, a single kept type sampled per case, 2–5 heavy-tailed samples, three capped cases). The dominant cases are 10-36 (2·10⁸), 11-38, 11-39 (≥1.3·10⁸ each)
  and 11-40, 10-37, 9-36. Even the three smallest sizes s ≤ 32 alone cost about 1.2·10⁶ core-hours.
- **Deciding c(PG(2,17)) within ~10⁴ core-hours is not feasible.** This rests on a floor that uses no fitted
  constant: at the q = 13 mean per item (5,600 h / 575,148 ≈ 35 s), the 22.4 M kept items would already cost
  ≈ 2.2·10⁵ h, 20× over budget; break-even is about 1.6 s per item, below the ≈ 2 s needed just to generate the
  CNF. The point estimate puts the gap at about 5 orders of magnitude. Within
  10⁴ core-hours only the single case 10-31 fits (≈ 4·10³ core-hours), which would be a pipeline test, not a decision.
- `compute/sym1719` was checked (§4) and **not dispatched**. Its outcome does not change the feasibility verdict, and
  this memo does not recommend dispatching it.
- This is a refinement of W10-q17(C), with the same conclusion. New here: the exact item count, the P0-type
  pruning, the kept-type timings and the rounding-failure observation.
- Effect on #1159: none on the asymptotic question. Either value of c(PG(2,17)) is consistent with every hypothesis
  on the table (§5).

## 1. Level 1 at q = 17 (task 1) [solid]

Scripts: `scripts/level1_regen.py` imports the repo's `results/counting/cert.py` and `ilp_pairs.py` from a copy of
`results/counting` in local scratch (not committed); the repo files are not modified. It retries rounding failures with
random objectives and a slack of −10⁻³, then checks with the repo's stdlib `Fraction` verifier `verify_certs.py`
(which rebuilds every row) and with `final_status.py`.

- First pass, plain `cert.py` with the installed SciPy/HiGHS: 85 certificates and 8 rounding failures. With those
  failures, 8-28, 8-32 and 13-42 t4 = 127 stay alive. This shows the archived set is not reproduced byte for byte by
  the plain script with a current LP solver.
- With the retry: **87 certificates, all verified exactly.** One system, (9-31, t = (210,3,34,60)), is LP-feasible but
  ILP-infeasible. It is the one closed by the archived level-2 certificate `cert_l2_p17_k9_s31_t60.json`
  (VERIFIED again).
- `final_status.py 17` on the regenerated set gives output **identical** (diff empty) to
  `results/counting/final_status_p17.txt`. The same holds for q = 19 (`final_status_p19.txt`).
- Controls:
  - q = 13: 67 certificates; 27 of 37 cases open, as in results/counting/NOTE.md §3.
  - q = 9: 45 certificates; 24 of 33 cases open. The Baer subplane PG(2,3) ⊂ PG(2,9) (s = 13, k = 4,
    t = (78,0,0,13)) is a cap-4 blocking set, and its case 4-13 with t4 = 13 survives. Positive control passed.
  - Level 1 is a set of double-counting identities valid in every projective plane of order q. It **does not use
    primality** and can never exclude q = 9 or q = 27 data, so it cannot by itself give a NO for #1159 (consistent with
    BARRIERS_INDEX: counting is blocked). I did not run q = 27, since it only bears on the barrier, not on this lens.

Residual list at q = 17 (k-s: t4 window), from `scripts/out/myfinal17.txt`:
9-30: 61–63; 9-31: 61, 65–69; 10-31: 59–61, 65–70; 9-32: 63–72; 10-32: 64–75; 8-33: 65–66; 9-33: 66–74;
10-33: 65–80; 9-34: 69–76; 10-34: 70–85; 11-34: 69–85; 10-35: 74–87; 11-35: 75–90; 9-36: 79–81; 10-36: 80–90;
11-36: 79–96; 10-37: 85–92; 11-37: 86–101; 12-37: 85–102; 11-38: 92–104; 12-38: 92–108; 11-39: 102–107;
12-39: 99–115; 11-40: 107–110; 12-40: 108–120; 13-40: 107–122; 12-41: 117–123; 13-41: 117–129; 13-42: 128–133;
14-43: 141–144.

## 2. Item counts: exact, and after P0-type pruning

### 2.1 Exact item counts [solid]

`scripts/itemcount_exact.py`. The counts are exact for the allt4q item scheme ported to p (t over the NT(p)
anharmonic representatives, Z over C(p−1,3)); the port itself is a modelling choice, not a theorem. An item of the
xcc split is (P0 type, PGL(2,p)-orbit of the pencil at P0, t, Z), the
rows of `compute/allt4q/mkcaseq.py` ported to p. The formula is
#items = Σ_types orbits × NT(p) × C(p−1,3), with NT(13) = NT(17) = 3 and NT(19) = 4.

Orbits are counted by Burnside over the conjugacy classes of PGL(2,p) acting on PG(1,p). Checks:
- brute-force orbit enumeration at p = 7 (5 colour vectors);
- at p = 13 the formula gives exactly the paper's counts whenever no type was pruned: 7-25 84,480; 8-27 25,740;
  8-28 48,840; 9-29 4,620; 9-30 12,540; 9-31 20,460.

Totals: q = 17: **239,882,160**; q = 19: 1,650,699,456. These agree with W10-q17's estimates (2.4·10⁸ and 1.6·10⁹),
which used an approximate formula.

### 2.2 P0-type pruning [solver]

`scripts/typeprune_explore.py`. Same logic as compute/typeprune NOTE §2: a set U of P0 types can be dropped if level 1
has no integer solution in which some S-point has v4 = k and every such point has a type in U, for each spectrum in the
certified t4 window. Types are tried greedily, most expensive first. HiGHS MILP, so no certificate yet.

Control at q = 13: the kept item counts equal the paper's (certified) counts **in all 6 cases tested**: 7-26 137,280;
7-27 258,720; 7-28 40,920; 8-29 75,240; 8-30 56,100; 8-31 20,460.

At q = 17: 239.9 M → **32.0 M items**. Examples:
- 8-33: only type (6,0,4) survives, 102 M → 3.3 M;
- 9-36: only (5,0,4), 48.8 M → 2.1 M;
- 9-34: 26 M → 1.4 M;
- 10-37: 12 M → 0.86 M.

To become solid, each case needs the certificate run of `compute/typeprune` (`l2bbK.py` / `verify_l2bbK.py`) ported
to p = 17. This is cheap: the q = 13 runs took minutes.

## 3. Cost of the xcc route at q = 17 (task 2) [heuristic]

Tools:
- the repo's `compute/xcc/xccl.c`, which already has `MP 17`; built `gcc -O2 -std=gnu99`;
- the CNF comes from the repo's `dcnf.py`: 1,823,921 clauses per item at q = 17, against about 2.2·10⁵ at q = 13;
- `scripts/sample_items.py`, `scripts/subsample.py` and `scripts/timeitem.sh` time the search only. The LRAT stream is
  written to /dev/null, so proof emission is included but checking is not.
- `scripts/cost_model.py` combines the measurements.

Calibration constants (all measured, files in `scripts/out/`):
- **RATE.** One full 10-31 item (type (8,0,0), seed 1): refuted in **358 s**, 116,889,374 search nodes, so
  3.26·10⁵ nodes/s. This matches W10-q17's 1.18·10⁸ nodes for the same row.
- **F = 2.17 (q = 13 bridge).** Local search-only time on 4 random q = 13 9-30 items is 15–37 s (mean 26 s). The
  paper's logged Actions time is 56.8 s mean, search plus both checkers. F is applied to every q = 17 item. It is
  heuristic, because the larger CNF may make checking relatively more expensive, and the 4 local q = 13 items were
  random rows, not restricted to D1o+R11d-kept rows, so F may be slightly biased.
- **Units.** The paper's 5,600 h, and hence F, are logged per-item wall times (one search and two checkers per item,
  four items per job on shared runners). So they are runner-slot hours, not measured CPU-core-hours. Throughout,
  "core-hours" means item-slot hours.
- **OVER₂ = 16.1.** Sub-items fix S on two more 4-secant columns. They partition the item into 560² parts but
  re-search shared prefixes. For the same 10-31 item, 560² × mean(24 sub-items) / actual nodes = 16.1 (W10: 11 on
  another item).
- **OVER₃ = 152** comes from 10 ncol = 3 sub-items of the same item. Those sub-items are tiny (15–280 nodes), so
  OVER₃ is the least reliable constant. It only affects the k ≥ 12 cases, which are cheap overall.
- **KEEP = 0.70.** D1o+R11d keeps about 70% of the items at q = 13 (8-30: 39,100/56,100; 7-27: 179,960/258,720). It
  is assumed to carry over, though the rules are not yet ported to q = 17 (D1's m = max(1, 2p+1−s) becomes
  m = 35 − s at q = 17, so the carry-over is untested).
- **11-34 check.** The sub-item estimate is 1.0·10⁹ nodes per item, about 3,100 s of search. The full item ran out
  its 420 s cap, which is consistent.

Samples: 2–5 sub-items per case, drawn on the most expensive kept P0 type, plus 24 on 10-31 and 24 on 11-34. Five
sub-items hit the 30 s cap (one each in 11-38, 11-39, 11-40). Those cases are lower bounds (≥).

| case | kept items | est. Actions s / item | core-h |
|---|---|---|---|
| 9-30 | 159,600 | 705 | 2.2e4 |
| 9-31 | 1,201,200 | 2.0e3 | 4.7e5 |
| 10-31 | 28,560 | 776 | **4.3e3** |
| 9-32 | 630,000 | 4.9e3 | 5.9e5 |
| 10-32 | 126,000 | 3.9e3 | 9.6e4 |
| 8-33 | 3,279,360 | 1.8e4 | 1.2e7 |
| 9-33 | 4,233,600 | 1.2e4 | 9.9e6 |
| 10-33 | 596,400 | 1.3e4 | 1.5e6 |
| 9-34 | 1,436,400 | 2.3e4 | 6.4e6 |
| 10-34 | 1,705,200 | 2.6e4 | 8.4e6 |
| 11-34 | 16,800 | 6.8e3 | 2.2e4 |
| 10-35 | 3,010,560 | 4.5e4 | 2.7e7 |
| 11-35 | 82,320 | 3.0e4 | 4.8e5 |
| 9-36 | 2,148,720 | 1.1e5 | 4.5e7 |
| 10-36 | 7,620,480 | 1.5e5 | **2.2e8** |
| 11-36 | 329,280 | 9.9e4 | 6.3e6 |
| 10-37 | 858,480 | 2.2e5 | 3.7e7 |
| 11-37 | 858,480 | 1.6e5 | 2.7e7 |
| 12-37 | 16,800 | 9.3e3 | 3.0e4 |
| 11-38 | 1,411,200 | ≥5.2e5 | ≥1.4e8 |
| 12-38 | 42,000 | 2.5e4 | 2.1e5 |
| 11-39 | 1,164,240 | ≥5.7e5 | ≥1.3e8 |
| 12-39 | 162,960 | 6.8e4 | 2.2e6 |
| 11-40 | 399,840 | ≥8.3e5 | ≥6.5e7 |
| 12-40 | 330,960 | 1.0e5 | 6.5e6 |
| 13-40 | 6,720 | 6.3e4 | 8.2e4 |
| 12-41 | 120,960 | 1.5e5 | 3.5e6 |
| 13-41 | 18,480 | 1.7e5 | 6.0e5 |
| 13-42 | 18,480 | 2.5e5 | 8.8e5 |
| 14-43 | 5,040 | 2.4e5 | 2.3e5 |
| **total** | 32.0 M | | **≥ 7.5·10⁸** (≈ 1.9·10⁸ 4-core job-hours) |

Reading of the table:
- The total is **≈ 7.5·10⁸ core-hours** (lower bound for 11-38/39/40), an order-of-magnitude estimate whose
  per-case error can exceed 10×. This is about 13× below W10-q17's 10¹⁰.
  - Most of the difference is type pruning (×7.5).
  - The rest comes from sampling the *kept* types. W10 drew random types, and the dropped types are harder: 8-33 kept
    type mean 1.2·10⁵ vs W10's 9.6·10⁵ level-2 nodes; 9-36: 6.8·10⁵ vs 8.7·10⁶.
  - It is **still about 7·10⁴ times** the 10⁴ core-hour budget, and about 10⁵ times the whole q = 13 effort (5,600 h).
  - The infeasibility verdict does not depend on this point estimate: the q = 13-mean floor (≈ 2.2·10⁵ h) already
    exceeds 10⁴ by 20×.
- Per-item cost grows about 10–100× from q = 13 to q = 17 at comparable relative position. Examples: 10-32 at q = 13
  is 290 s per item; at q = 17, 10-31 and 10-32 are 0.8–4 ks. Item counts grow by 1–2 orders of magnitude. The
  expensive region moves to the middle of the window (s = 35–40, k = 10–11), not the small-k cases W10 feared.
- What fits in 10⁴ core-hours: only 10-31 (≈ 4·10³). 9-30, 11-34 and 12-37 cost 2–3·10⁴ each.
  Every s ≤ 32 case together (9-30, 9-31, 10-31, 9-32, 10-32) costs ≈ 1.2·10⁶. Even "no cap-4 set of size ≤ 32" is
  out of budget.

What would have to change to get within 10⁴ core-hours (untested ideas, not claims):
- (i) Level-2 certificates for the dominant cases, as l2cat did for q = 13. They kill whole t4 values; note that 10-36
  has 11 values.
- (ii) A stronger normal form: choose P0 among the k-points by type, or use a second frame point.
- (iii) Per-case side constraints, as listed in plan item 9 (W8-flag compositions, W9-triangle rows, W14-tangents-M3).
- (iv) An xccl with a better column order at q = 17.

A gain of 10⁵ is not in sight from any single one of these.

## 4. compute/sym1719 (task 3)

What it is: `compute/sym1719/run.sh` runs `lexgsat.py` on the 6 cyclic classes of prime order 2 or 3 of PGL(3,q) that
are still open: q = 17: class 0 (d = 2) and class 1 (d = 3); q = 19: class 0 (d = 2) and classes 1–3 (d = 3).
I checked these indices locally with `cyc.classes`, and the class count of 6 matches W10-q17.

- Each chunk runs two variants in parallel: plain orbit CNF, and with 300 lex-leader clauses from the normaliser.
- Limits: CaDiCaL up to SOLVE = 11,000 s, then drat-trim up to DRAT = 8,000 s. That is 317 min, inside the 355 min job
  limit of `compute.yml`.
- Proofs go to `/mnt/sym1719` when it is writable, else to `./sym1719_out`.
- Evidence standard: drat-trim `s VERIFIED`, or `src/verify.py` OK for a model.
- Imports checked: `gsat.solve(q, C, gens, timeout, tag, outdir, proof, order_cap, drat_timeout, solver)`,
  `orbsat.normalizer(A, q, r)` and `lex_clauses` all resolve.
- The directory is committed on `dev` and pushed (`origin/dev` has b1c2da1). `compute.yml` exists on the default
  branch, so `workflow_dispatch` works.

Size of the job, for reference only: one class per chunk, 6 jobs, at most 6 × 2 × 5.3 h ≈ 64 core-hours. **This memo
does not recommend dispatching sym1719.** It is cheap, but it does not advance #1159 and does not change the cost of
§3 (see Risks); whether to run it is a separate decision outside this lead. It was **not run here**.

Risks:
- At q = 23 the analogous order-2 class gave no verdict in 19,000 s, and order-4 runs wrote 10–12 GB DRAT files in
  11,000 s (`results/symmetric_q17_19_23/runs/actions_47364859531.txt`). The order-2 classes at q = 17/19 may also end
  UNKNOWN, and disk space is a real constraint if `/mnt` is unavailable.
- Even a full success gives only "trivial stabiliser" at q = 17 and 19. It removes no item from the xcc route: the
  route never assumed symmetry, so the cost in §3 is unchanged.

## 5. What deciding c(PG(2,17)) would tell about #1159

Background: cap-5 witnesses at q = 17 are in `results/q17_cap5.txt`, so c(PG(2,17)) ∈ {4, 5}.

- **c = 5**, i.e. all 30 cases UNSAT. Then q = 13 and q = 17 both sit at 5. This fits the log p trend of the
  cap-8/cap-9 data (log₂ 17 ≈ 4.1), but one more value says nothing about boundedness. The question is
  whether c → ∞, and 5 at q = 17 is compatible with both answers.
- **c = 4**, i.e. some case SAT. A cap-4 set at a prime q > 11 would be the first one known beyond
  q = 11 (Klein's 21-set). It would weaken the "subfield or nothing" intuition, but that is still not evidence for a
  bounded C.
- Neither outcome touches the centre-of-window NO argument the brief asks for. That argument needs |S| ≈ 2p..Cp with
  growing C, whereas a cap-4 statement at one prime is a finite check.

**ROUTE TO PROOF: no.** This is a finite computation at one prime. It costs at least ~2·10⁵ and plausibly ~10⁹
core-hours, not 10⁴, and either answer leaves #1159 open.

## 6. Files

- `scripts/level1_regen.py`: level-1 certificate regeneration, with rounding retry. Run in a copy of
  `results/counting`.
- `scripts/itemcount_exact.py`: Burnside item counts; `--selftest` runs the p = 7 brute force.
- `scripts/typeprune_explore.py`: P0-type pruning [solver].
- `scripts/sample_items.py`, `scripts/timeitem.sh`, `scripts/subsample.py`: item and sub-item CNFs and xccl timing.
- `scripts/cost_model.py`: the table of §3 (`python3 cost_model.py out`).
- `scripts/out/`:
  - `myverify17.txt`, `myfinal17.txt`, `myfinal19.txt`: level 1;
  - `items17.txt`, `prune17.txt`: item counts and pruning;
  - `cal17.txt`, `cal17_ncol3.txt`, `hard17.txt`, `more17.txt`, `q13cal.txt`: timings.

Novelty: the exact q = 17 item counts, the q = 17 type pruning and the kept-type timings were not found in the repo or
the literature read. Everything else reproduces repo results (W10-q17, results/counting §8).

## TRIED_LOG entry draft

### W31-q17-route — q = 17 cap 4: residual cases, exact item counts, type pruning, xcc cost re-estimate, sym1719 check
- **Wave / dir:** wave 31, `2026-12-12_wave31_q17_route/`
- **Direction:** data / feasibility (computer-assisted); a refinement of W10-q17(C), with the same conclusion. New: exact item count, P0-type pruning, kept-type timings, rounding-failure observation.
- **Method & exact parameters:**
  - Level-1 Farkas certificates regenerated with the repo's cert.py, a rounding retry, and an exact check by
    verify_certs.py / final_status.py, at q = 17, 19, plus controls at q = 13 and 9 (Baer subplane survives).
  - Burnside count over PGL(2,p) of the xcc items (rows of allt4q/mkcaseq.py ported to p), checked against the q = 13
    paper counts and brute force at p = 7.
  - Greedy P0-type pruning by HiGHS MILP (typeprune logic), checked on 6 q = 13 cases.
  - xccl 1.3 search-only timing at q = 17: one full 10-31 item (358 s, 1.17e8 nodes), sub-item sampling (ncol = 2, 3)
    on the most expensive kept type of all 30 cases.
  - A cost model with OVER₂ = 16.1, RATE = 3.26e5/s, Actions factor 2.17 from q = 13 9-30, KEEP = 0.7.
  - The sym1719 job was checked, not dispatched (not recommended by this memo).
- **Outcome:**
  - SOLID: the 30 open cases and t4 windows of results/counting reproduce exactly; the plain cert.py run has 8 rounding
    failures, fixed by the retry. Exact item count 239,882,160 at q = 17 (1.65e9 at q = 19).
  - SOLVER: type pruning gives 32.0 M items (8-33: 102 M → 3.3 M; 9-36: 48.8 M → 2.1 M).
  - HEURISTIC: ≈ 7.5·10⁸ core-hours (item-slot hours) total, an order-of-magnitude estimate whose per-case error can exceed 10×, dominated by 10-36, 11-38, 11-39, 11-40, 10-37, 9-36. Within 10⁴
    core-hours only 10-31 (≈ 4·10³). The s ≤ 32 cases alone cost ≈ 1.2·10⁶.
  - Robust floor: q = 13 mean per item (≈ 35 s) × 22.4 M kept items ≈ 2.2·10⁵ h > 10⁴ (break-even ≈ 1.6 s per item, below the ≈ 2 s CNF generation cost).
- **Why it stopped:** Deciding c(PG(2,17)) is about 5 orders of magnitude beyond a 10⁴ core-hour budget, and either
  answer is one finite data point that does not bear on #1159.
- **Untried variants:**
  - Certify the q = 17 type pruning (port typeprune l2bbK/verify_l2bbK).
  - Port the D1o+R11d drops and measure their q = 17 keep ratio.
  - Level-2 (l2cat) certificates on 10-36, 11-38..11-40, 10-37 to remove t4 values.
  - More samples per case, especially the k = 11 cases where sub-items hit the cap.
  - Measure F with real LRAT checking on the 1.8M-clause CNF.
  - Run 10-31 (≈ 4·10³ core-hours) as the engineering test (carried over from W10-q17).
  - (sym1719, carried over from W10-q17: not recommended here, since it does not change the cost or advance #1159.)
