# Wave 28, P4: violation-floor measurement (untried item 20)

Labels: SOLID = proved and checked; DATA = measured and independently re-checked; HEURISTIC = interpretation; REFUTED.

## 1. Target

Untried item 20 asks for the following. Run long non-invariant local search at caps C = 5, 6, 7 for p ≤ 400. Check whether the floor of violated lines stays ≤ αp with α < 1. Through W2-amplif, that would be a YES-direction signal.

The precise statement that would matter (W2-amplif, SOLID there):
- Let e_K(Π) be the minimum number of external lines over point sets with **every line load ≤ K** (a hard cap).
- If e_K < N^{1−1/m}, then c(Π) ≤ mK. In particular, e_K < √N ≈ p gives c ≤ 2K.
- #1159 for PG(2,q) holds iff e_K ≤ q^{2−a} for some fixed K and some a > 0.

Target statement T (heuristic form): for fixed K, e_K(p)/N → 0 polynomially. The measurable proxy is the local-search floor ê_K(p).

## 2. A prerequisite correction (SOLID, trivial)

**Prop 0.** Let S be a line ℓ of PG(2,p). Then every line other than ℓ has load exactly 1, and ℓ has load p+1. So, with "violations" counted as in the item text:
- the number of uncovered-or-overloaded lines is 1;
- the soft penalty Σ_L ([x_L = 0] + max(0, x_L − K)) used by W12 `ls2.c` equals p+1−K.

Proof: two lines meet in exactly one point. ∎

Consequences:
- **The "number of uncovered or overloaded lines" is not a meaningful floor.** It is ≤ 1 for every p. Our soft search `vf.c` can fall into exactly this state, even with overload weight 1000 once clause weights grow. At p = 101, K = 5 an independent re-run in review (20 s, seed 1, OV = 1 and OV = 1000) gave best_bad = 1 (unc 0, over 1) both times; no K = 5 vf log is saved in `data/`, so this is not tagged DATA. Whether vf reaches the line state depends on the setting: the saved K = 6 vf runs reach it only at p = 199 (best_bad = 1), while at p = 101, 307 and 401 best_bad is 315, 5262 and 9480.
- **DATA: the W12-kahn "cap-5 penalty plateau ≈ 0.65p–0.98p" matches the line bound p+1−K, undercut by up to 26%.** W12 measured 20, 52, 94, 145, 206 at p = 31, 61, 101, 151, 211. The line bound is 27, 57, 97, 147, 207, so the ratios are 0.74, 0.91, 0.97, 0.99, 0.995. Inspection of the best state in a re-run of W12 `ls2.c` (modified only to save the best state and print its load profile; 20 s, seed 1; done in review, not saved) shows one-heavy-line states: at p = 31, one line of load 22 and 2 uncovered lines (penalty 20); at p = 101, one line of load 99 and 0 uncovered lines (penalty 94). This is an empirical statement about ls2 trajectories, not a consequence of Prop 0.
- An overloaded line survives any union of random images, so these states carry no amplification signal. **The suggested amplification signal from W12 is REFUTED as evidence: it is an artefact of the penalty.**

The only quantity that feeds W2-amplif is the hard-cap e_K. Everything below measures e_K.

## 3. Method (DATA)

`scripts/hk.c` is a hard-cap weighted tabu search. It never leaves {max load ≤ K}.
- Each step picks a random external line L. For candidate points P on L it evaluates the compound move: add P and, on every line through P that already has load K, remove the cheapest point.
- It keeps the 4 best candidates by proxy and evaluates them exactly. Weights of external lines are bumped at local minima, with tabu 10 and noise 0.3.
- The start is a random greedy maximal cap-K set (column "greedy").

`scripts/vf.c` is a second, independent method: a soft weighted search with overload weight 1, followed by greedy hard-cap repair. It was used at K = 6.

Budget and checks:
- 60 s per (p, K), seed 1, one core at nice 19.
- One 300-s run at p = 151, K = 6 measured how the floor depends on the budget.
- Total CPU was about 35 min.
- Every best set is re-verified from scratch inside the C code.
- 4 sets (p = 53/K6, 101/K7, 199/K7, 401/K5) were re-checked by `scripts/verify_sets.py`, which uses numpy dot products mod p. All of them matched.

## 4. Results (DATA; `data/analysis.txt`, logs `data/hk_*.log`, sets `data/set_*.txt`)

ê_K is the local-search upper bound for e_K.

| p | ê_5 | ê_5/N | ê_6 | ê_6/N | ê_7 | ê_7/N | √N |
|---|---|---|---|---|---|---|---|
| 53 | 198 | 0.069 | 24 | 0.008 | **0** | 0 | 53.5 |
| 101 | 1239 | 0.120 | 438 | 0.043 | 65 | 0.006 | 101.5 |
| 151 | 3405 | 0.148 | 1510 | 0.066 | 459 | 0.020 | 151.5 |
| 199 | 6671 | 0.168 | 3171 | 0.080 | 1213 | 0.030 | 199.5 |
| 251 | 11565 | 0.183 | 5896 | 0.093 | 2463 | 0.039 | 251.5 |
| 307 | 18627 | 0.197 | 9737 | 0.103 | 4453 | 0.047 | 307.5 |
| 353 | 25908 | 0.207 | 13801 | 0.110 | 6432 | 0.051 | 353.5 |
| 401 | 34942 | 0.217 | 19567 | 0.121 | 9178 | 0.057 | 401.5 |

Other measurements:
- **Second method (vf + repair, 30 s, K = 6):** 441 at p = 101, 3315 at 199, 10164 at 307, 19340 at 401. This is within 5% of hk at every p, so the floor is not specific to one method.
- **Budget dependence:**
  - p = 151, K = 6: 1520 after 1 s, 1520 after 100 s, 1500 after 300 s.
  - p = 101, K = 7: 72 → 65 between 1 s and 60 s.
  - For K = 5, 6 at p ≥ 199 and K = 7 at p ≥ 251 the best set is reached within 1 s and never improves; at (199, 7) it improves 1222 → 1213 at about 26 s (and review runs at (199, 8) and (251, 8) had tbest = 48 s and 37 s). The floor is essentially "greedy + short descent" and is budget-insensitive at these budgets.
- **Fits:**
  - ê_K ∝ p^b on p ≥ 199 gives b = 2.36 (K = 5), 2.58 (K = 6) and 2.88 (K = 7). Every slope is > 2.
  - ê_K/N **increases** monotonically in p for each K. Over 101 → 401 it grows by about 0.07 per unit of ln p for K = 5 and 6.
  - ê_K ≤ αp with α < 1 holds only at (53, 6) [α = 0.45], (101, 7) [α = 0.64] and the trivial (53, 7) [0].
- **Concurrency:** the maximum number of external lines through one point (maxconc) is about the average (p+1)·ê/N plus fluctuation. The external lines are spread out, not a pencil.
- **Comparison with invariant witnesses already in the repo:**
  - Known blocking sets (e_K = 0): cap ≤ 5 at the primes 11..43; cap ≤ 6 at 47, 53, 61, 67, 79; cap ≤ 7 at 101, 103, 107, 109, 113, 127, 131, 137, 139, 149, and at 163, 173, 191, 197; cap ≤ 8 at every prime 101..353 except 349, and at 397 and 461. No cap-6 set is known at 59, 71, 73 (W22B-ls2-sweep); no cap-7 set is known at 151, 157, 167, 179, 181, 193 or 199 (W24-kcensus, W22B, K_r census); no cap-8 set is known at 349, 367..389 or 401..457 (W25-cap8-401).
  - Non-invariant LS reports ê_6(53) = 24, where c(53) ≤ 6 (W2-eK-sandwich) gives e_6(53) = 0, and ê_7(101) = 65, where a cap-7 set at 101 is in the repo. Review runs at K = 8 (`./hk 199 8 60 1 out 0.3`, `./hk 251 8 60 1 out 0.3`; not saved) gave ê_8(199) = 250 and ê_8(251) = 736, while the repo has cap-8 sets at both primes (W23), so e_8 = 0 there. **The LS floor is algorithmic, not structural.**
- **Amplification bound from the LS sets** (rigorous for each p given W2-amplif and the verified sets): c ≤ 7 at p = 53 (the (53, 7) set is a cap-7 blocking set; the repo already has c(53) ≤ 6) and c ≤ 14 (p = 101). From p = 199 onward the bound is c ≤ 28..40. This is far weaker than the known witnesses (cap 8 ≤ 461).

## 5. Comparison with e·ln q and C_alg (HEURISTIC)

Suppose ê_K/N tended to a constant β_K. Then amplification would give c ≲ (2K/ln(1/β_K))·ln p.

With the p = 401 fractions:
- K = 5: 6.5 ln p;
- K = 6: 5.7 ln p;
- K = 7: 4.9 ln p.

Each is worse than:
- the plain first-moment model threshold e·ln q (W22C, P3);
- the direct local-search cap C_alg ≈ 2.07 ln p − 1.31 (W12).

The fractions are still rising at p = 401, so the true LS constant at fixed K is worse still. Taken together, the data fit the standard picture: for unstructured search, every fixed K has e_K/N bounded below, and slowly increasing, as p grows. This is exactly the "c = Θ(log p) for spread/random-like sets" regime (W12 Theorem R, Lemma N) and carries no amplification signal.

## 6. Verdict

- SOLID: Prop 0. The soft "violated-lines" floor is trivially ≤ 1, and the soft penalty floor is ≤ p+1−K.
- DATA: W12's αp plateau states are one-heavy-line states (re-run inspection, §2). The candidate signal of item 20 is REFUTED as evidence.
- This confirms the barrier already recorded for item 20 ("local-search floor is algorithmic, not evidence") and the W12 review caveat ("glassy floor is algorithmic"). This lead adds the concrete mechanism (Prop 0 plus heavy-line states) and the hard-cap numbers; the conclusion itself is not new.
- DATA: the hard-cap floor ê_K(p) for K = 5, 6, 7 and p = 53..401 grows like p^{2.4–2.9}. ê_K/N rises with p, and ê_K ≫ p for every p ≥ 151. Two independent methods agree, and the sets were re-verified.
- HEURISTIC: non-invariant local search behaves like a random/greedy process. Its floor tells us nothing about the true e_K, which is 0 in measured cases with known witnesses: (53, 6) [ê = 24] and (101, 7) [ê = 65], and at K = 8 (199 [ê = 250] and 251 [ê = 736], review runs). **The measurement gives no YES-direction signal and cannot give one:** where witnesses exist, the floor this method reaches is dominated by them.
- Reviewed adversarially (`review.md`); all required edits applied.

ROUTE TO PROOF: no. The only quantity that feeds amplification (hard-cap e_K) is far above √N for unstructured search, and the observed "αp floor" was an artefact.

## 7. Files

- `scripts/hk.c`: hard-cap local search (build with `gcc -O2 -o hk hk.c`; usage `./hk p K seconds seed out [noise]`).
- `scripts/vf.c`: soft search plus repair (also documents the Prop 0 trap).
- `scripts/run_main.sh`: the exact sweep.
- `scripts/analyse.py`: table, fits and amplification bound.
- `scripts/verify_sets.py`: independent numpy checker.
- `data/`: logs, `analysis.txt`, best sets (point index convention in `verify_sets.py`). Binaries were not kept.

## 8. TRIED_LOG entry draft

```
### W28-p4-violfloor — Violation-floor measurement (untried item 20): soft-penalty artefact and hard-cap e_K floor, K = 5..7, p = 53..401
- **Wave / dir:** wave 28, 2026-12-12_wave28_p4_violfloor
- **Direction:** YES-signal test (data) + correction
- **Method & exact parameters:**
  - Prop 0: S = a line gives 1 bad line and soft penalty p+1−K.
  - hk.c: hard-cap (max load ≤ K) weighted tabu search, compound add/remove moves, random-greedy start, 60 s/run, seed 1, noise 0.3.
  - p ∈ {53, 101, 151, 199, 251, 307, 353, 401}, K ∈ {5, 6, 7}; one 300-s run (151, 6).
  - vf.c: soft search + greedy hard repair, K = 6, 30 s, p = 101, 199, 307, 401.
  - Checks: sets re-verified in C and by numpy (4 sets); all 25 sets re-checked in review by an independent pure-Python checker.
- **Outcome:**
  - SOLID: Prop 0 (S = a line: 1 bad line, soft penalty p+1−K). The count of uncovered-or-overloaded lines is ≤ 1 for all p, so it is not a usable floor.
  - DATA: W12 plateau states are one-heavy-line states (W12 cap-5 plateau 20, 52, 94, 145, 206 vs line bound 27, 57, 97, 147, 207, ratios 0.74–0.995; re-run ls2 best states have a load-22 line at p = 31 and a load-99 line at p = 101). The item-20 signal is refuted as evidence. This confirms the barrier already recorded for item 20 ("local-search floor is algorithmic, not evidence") and the W12 review caveat; it adds the mechanism and hard-cap numbers, not a new conclusion.
  - DATA: hard-cap floors ê_5/N = 0.069 → 0.217, ê_6/N = 0.008 → 0.121, ê_7/N = 0 → 0.057 over p = 53 → 401; slopes p^{2.36}, p^{2.58}, p^{2.88} on p ≥ 199. ê ≤ αp (α < 1) only at (53, 6), (101, 7) and trivially (53, 7). Two methods agree within 5%. Budget-insensitive for K = 5, 6 at p ≥ 199 and K = 7 at p ≥ 251 (151/6: 1520 at 1 s, 1500 at 300 s; (199, 7) improves 1222 → 1213 at about 26 s). LS amplification bound c ≤ 7 at p = 53 (repo already has c(53) ≤ 6), c ≤ 14 at 101, c ≤ 28..40 from 199.
  - The LS floor is algorithmic: ê_6(53) = 24 and ê_7(101) = 65, where known witnesses give e = 0 (c(53) ≤ 6, W2-eK-sandwich; cap-7 set at 101); review runs ê_8(199) = 250 and ê_8(251) = 736, where W23 cap-8 sets give e_8 = 0.
  - HEURISTIC: amplification from LS sets gives about 5–6.5 ln p, worse than the plain first-moment threshold e·ln q (W22C, P3) and C_alg ≈ 2.07 ln p.
  - Reviewed adversarially (review.md): data re-verified independently; witness list and examples corrected; ROUTE TO PROOF: no confirmed.
- **Why it stopped:** finished; no YES signal, and none is obtainable this way. ROUTE TO PROOF: no.
- **Untried variants:** hard-cap e_K floors seeded from invariant witnesses at the next prime up (perturbative continuation, p → p'); exact e_K for K = 5 at p = 47..61 by ILP to calibrate LS; e_K of unions of two invariant cap-4/cap-5 near-misses.
```
