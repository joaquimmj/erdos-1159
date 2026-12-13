# Adversarial review: W38-thinning-extremal

Reviewer: independent reviewer, 2026-12-13. Budget: one core, nice 19, about 25 min (about 8 CPU-min of reruns).
Scratch code, not stored in the repo: an independent numpy line checker (`ver.py`), an independent full-union counter
(`union.py`), an independent GF(27) implementation (`q27.py`) and an independent SLSQP solver for m_K(p) (`mk.py`).
I edited no other file and committed nothing.

## 0. Verdict

**GO, as a data plus heuristics memo for TRIED_LOG, once the REQUIRED edits below are made.**

The numbers hold up:
- Every grid value I re-checked reproduces.
- The blocking sets are genuine.
- σ(K) and m_K(p) reproduce with independent code.

Several interpretive sentences are false or overstated:
- the thinning criterion k > K−3;
- "LS beats or matches m_K(p)";
- "K = 6, k = 3 sits at its dead floor";
- "cubics plus at most one conic";
- "W33 value reproduced";
- the novelty of m_K(p), which is the W15-growth-firstmoment model extended to u > 0.

The "random-like class" is in fact the floor of one local-search algorithm. In every u > 0 run that floor is reached in
≤ 1.6 s and never improves afterwards, so the "rising in p / crossover" statements are about this algorithm, not about
random-like sets. This is the algorithmic-LS-floor barrier already recorded (W28-p4, W29).

ROUTE TO PROOF: no (agreed).

## 1. Independent checks

| check | result |
|---|---|
| Blocking sets: reran `tl` with an outfile for (503, 12, R, seed 1), (401, 12, R, seed 2), (307, 10, R, seed 1); independent numpy checker over all q²+q+1 lines from the equations ax+by+cz = 0 | all three are blocking. Min load 1; max load 12, 12, 10; sizes 2845, 2327, 1445. **CONFIRMED.** |
| Full unions, independent code (random coefficients, direct per-slope bincount), p = 307, 503, 1009 | 3+2: 0.1656–0.1668; 3+3: 0.1107–0.1120; 3+3+2: 0.0545–0.0557; 3+3+2+2: 0.0274–0.0282; 4 cubics: 0.0122–0.0126. Flat in p and equal to σ(K) within O(p^{−1/2}). **CONFIRMED.** |
| q = 27: own GF(27) (modulus x³ − x − 1), graphs y = x³ and y = c x³ plus the point (0:1:0) | for all 13 non-square c: 54 points, max load 4, blocking. For all 12 square c: max load 6 and 156 affine lines missed (157 with the line at infinity, as in the memo). **CONFIRMED.** Note: the memo should add that the square-ratio union also has load 6, so it is not a cap-4 set at all. |
| m_K(p), independent SLSQP (direct minimisation of h₀ under the moment, KL ≤ log binom(N,s)/N and simplex constraints, μ step 0.05) | (5, 307) 0.1179; (5, 503) 0.1431; (6, 307) 0.0470; (8, 307) 0; (8, 401) 0.00054; (4, 307) 0.2405. Matches `gibbs.txt`. **CONFIRMED (numerics).** |
| Budget sensitivity: reruns at 2–10× the budget, same seed | (503, 8, R) at 60 s: best 7072, identical to the 15 s run, tbest 0.7 s, current state drifts up to 8495. (503, 5, R) at 60 s: 60413, identical, tbest 0.7 s. (503, 12, C, 7 cubics) at 30 s: 266 (0.00105) against 0.00114 at 6 s; the dead floor is 98. (503, 10, C, 7 cubics) at 30 s: identical 2657, tbest 0.3 s. |
| Repo cross-checks | (307, 8): kr:3 SOL at K = 8, p = 307 in W24-kcensus and W25-kr1d-census. **CONFIRMED.** Also cap-9 at p = 401 (W25-structure-recipes, μ4 recipe r = 3, 1603 points) and cap-8 at 461 (W25-cap8-401). |

## 2. Per-claim verdicts

1. **σ(K) upper bound e_K(p)/N ≤ σ(K) + O(p^{−1/2})** (solid modulo Chebotarev). **CONFIRMED as an upper bound; not new.**
   - It is W25-structure-recipes §4, the W33 Closure Lemma and Prop 3.6, and AGY. The memo says this.
   - "Generic" should be stated as "f_i outside a proper Zariski-closed set of coefficient tuples (Goursat: the joint
     group is S_{d_1}×…×S_{d_k} unless quadratic resolvents coincide or two covers are isomorphic)".
   - **Error:** the parenthetical "(cubics plus at most one conic)" is false. The optimum uses two conics when K ≡ 1 mod 3:
     K = 4 is 2+2, K = 7 is 3+2+2, K = 10 is 3+3+2+2. The memo's own K = 10 row uses two conics.

2. **Static m_K values.** **CONFIRMED** (reproduces W33). The sentence "m_K is its unphysical p → ∞ value" (§2) is
   wrong: the p → ∞ limit of m_K(p) is 1 by the memo's own claim. m_K is the value obtained when the entropy budget is
   dropped, not a limit of m_K(p).

3. **m_K(p) (c2), its limit 1 and 1 − m_K(p) ≍ ((K+1)! ln p/p)^{1/K}.** **Numerics CONFIRMED; heuristic, and NOT new as a model.**
   - It is the W15-growth-firstmoment model (binomial base, exact moments, exact ln binom(N,s), KL dual), extended from
     h₀ = 0 to h₀ > 0. W15's thresholds p_C (373 for C = 8) agree with m_8(307) = 0 and m_8(401) > 0.
   - W15's review found that model uncalibrated: known witnesses beat it by about e^33 to e^220. W38 must cite this.
   - From W15 one can also infer heuristically that m_10(p) = m_12(p) = 0 at p ≤ 503 (p_10 = 1361). The "not computed"
     cells are therefore model-zero, and LS falls short of the model at (401/503, 10).
   - The limit-1 rate matches the Bennett–Bohman random-greedy independent-set bound applied to the (K+1)-uniform
     hypergraph of collinear (K+1)-sets: size ≈ p^{1−1/K}(log p)^{1/K}. That is a consistency check worth one sentence.
     Novelty wording must change.

4. **"LS beats or matches m_K(p) where it is defined" (§4.1).** **REFUTED by the memo's own tables.**
   R lies above m_K(p) at every (K, p) where both exist:
   - K = 5, 307: 0.197 against 0.118;
   - K = 6, 307: 0.102 against 0.047;
   - K = 8, 307: 0.016 against 0;
   - K = 8, 401: 0.023 against 0.0005.

5. **"W33's 'thinned cubics beat random' is an artefact."** **Partly CONFIRMED, overstated.**
   - Correct: at K = 12 the comparison with static m₁₂ is meaningless, and e_12 = 0 at all three primes.
   - But e_12(307) = 0 (indeed e_8(307) = 0) was already implied by the W24 kr:3 cap-8 set, and e_12(401) = 0 by the W25
     cap-9 set at 401. The new LS runs are not needed for the point.
   - The precise consequence: both W33's original "algebra is a handicap" argument and its review refutation compared
     against static m_K, so both are void. W33's final status ("whether an extremal principle forces S\* is open") is
     unchanged. Say this instead of "artefact".
   - "W33's thinned 7-cubic value is reproduced (0.00039–0.00057)": not a reproduction. W33 reported 0.0007–0.0008; W38
     finds sets about 2× better. Say "improved".

6. **Thinning criterion "real thinning iff k > K − 3; with slack the union sits at 3^{−k}".** **REFUTED as stated.**
   - The memo's own example K = 10, k = 7 has k = K − 3, so it is "slack" by the criterion, yet it is listed as
     real thinning.
   - Slack by the criterion but far above the dead floor:
     - K = 8, k = 4 and 5: 0.036–0.050, against floors 0.012 and 0.004;
     - K = 12, k = 6 and 7 at 401/503: 0.0020–0.0027 against 0.0014, and 0.0011 against 0.00046.
   - "K = 6, k = 3 sits at its dead floor" is false: the floor is 3^{−3} = 0.037; the value 0.110 = 1/9 comes from
     keeping two full cubics.
   - The only clean floor case is K = 12, k = 9, where thinning plus add-back reaches the floor in 0 s.
   - Keep the data ("thinned unions rise and never win"); drop the K − 3 rule, or state it as an observed pattern with
     these exceptions.

7. **"Full unions flat; random-like sets rise ≈ p^{1.1}; crossover ≈ 10³ at K = 8."**
   - The full-union flatness is CONFIRMED but known (Chebotarev; W33 two-graph skew ≈ 1/9; W25 §4).
   - "Random-like rises" is a statement about one algorithm. In every u > 0 R run, tbest ≤ 1.6 s, and doubling to
     quadrupling the time leaves the best unchanged while the current state drifts upward. So R ≈ greedy plus a short
     descent. Hybrids beat R by 12–14 % at (307/401, 6), and known structured sets beat it by 100 % at (307, 8) and
     (401, 10). This is the recorded barrier "LS floor is algorithmic" (W28-p4, W29 BARRIERS row).
   - The crossovers must be labelled "crossover against this LS", not against random-like sets.

8. **Per-K findings (K = 5 algebraic wins; K = 6 crossover between 307 and 401; hybrid 0.090/0.101).** **CONFIRMED as data**
   (values match `grid_p*.txt`).

9. **"Random-like sets are the only sets that reach u = 0" (lead summary).** **REFUTED as worded.**
   - The additive pair at q = 27 reaches u = 0, and so do kr:3 at (307, 8) and the μ4 set at (401, ≤ 10). The memo
     itself notes the first two.
   - At K = 10/12 the CF runs from cubic seeds also reach 0.
   - Reword to "in this grid, only unconstrained or hybrid search reached u = 0".

10. **(X_K) extremal statement.** **Heuristic, correctly caveated.** Add one caveat: (401, 10) is a second
    counterexample to "search dominance describes the true minimiser" (W25 cap-9 set at 401, so e_10(401) = 0, while
    the table shows 0.0004).

11. **Small q.** **CONFIRMED.**
    - q = 27: u = 1/757 in the C run (line at infinity), and 0 after adding one point at infinity. I verified this
      independently. The summary's "u = 0" should say "+1 point".
    - The commands for `smallq.txt` (T, seeds, specs) are not recorded, and `smallq.txt` is a hand summary rather than
      raw RESULT lines.

12. **Repeat check.** Not a repeat:
    - this is W33-synthesis untried variant (4), "Gibbs / subset-thinning test";
    - m_K(p) is the W15 model extended;
    - the R floors repeat W28-p4, and the memo acknowledges this.

    W33 (4) asked for **10×** the W28-p4 budget (60 s); W38 used 15 s (R) and 6 s (C/CF). The rerun shows the budget does
    not matter for R, but the memo should state the deviation.

13. **Hygiene.**
    - Nothing outside the directory changed.
    - The memo states "re-verified from scratch" without saying it is the same incidence code. It should mention that the
      review checked three sets with independent code.

## 3. REQUIRED edits

1. §2 (a′) and the lead summary: replace "(cubics plus at most one conic)" with "cubics, plus two conics when K ≡ 1 mod 3".
   State "generic" as Zariski-generic with the Goursat condition.
2. §2 (c2): replace "m_K is its unphysical p → ∞ value" with "m_K is the value with the entropy budget dropped
   (m_K(p) → 1, not m_K)".
3. §2 (c2), §5 novelty, §6 and the TRIED_LOG draft: cite **W15-growth-firstmoment** as the same model at h₀ = 0. Record
   the W15 review verdict (uncalibrated; witnesses beat it by e^33 to e^220). Note that W15 thresholds imply
   m_10(p) = m_12(p) = 0 at p ≤ 503. Drop "not found in the repo" for m_K(p); keep only "extension to u > 0 and the
   limit-1 statement". Optionally note the Bennett–Bohman consistency of the rate.
4. §4.1: delete "LS beats or matches it where it is defined". It is false; R is above m_K(p) in every computed cell.
5. §4.1, lead summary, TRIED_LOG draft:
   - replace "artefact" with "the comparison with static m_K is void in both directions; W33's status (open) is
     unchanged";
   - note that e_12(307) = 0 already followed from the W24 kr:3 cap-8 set;
   - replace "reproduced" with "improved (0.00039–0.00057 against W33's 0.0007–0.0008)".
6. §4.2, lead summary, TRIED_LOG draft: remove the k > K − 3 rule and the "K = 6, k = 3 at dead floor" example. State
   instead: only K = 12, k = 9 reached the dead floor; all other thinned unions sit above it (K = 8, k = 4/5;
   K = 10, k = 7; K = 12, k = 6/7 at 401/503) and, apart from K = 12, k = 7 (0.0004 → 0.0004 → 0.0011), rise steadily
   with p.
7. §3/§4/§5 and the TRIED_LOG draft: relabel class R as "this LS (tl.c)". Add that best is reached in ≤ 1.6 s with no
   later improvement (review rerun: identical floors at 60 s for (503, 5) and (503, 8)). State that "rising" and the
   crossovers p×(K) are statements about this algorithm, under the existing barrier "LS floor is algorithmic"
   (W28-p4/W29). Record the budget deviation from W33 (4) (15/6 s against the requested 10× of 60 s).
8. Lead summary: replace "only sets that reach u = 0" with "in this grid only unconstrained/hybrid search reached u = 0;
   structured sets reach 0 at q = 27, (307, 8) and (401, ≤ 10)".
9. §5 (X_K) caveat (iii): add (401, 10), where e_10(401) = 0 by the W25 cap-9 μ4 set, a second point where search
   dominance misdescribes the minimiser.
10. Reproducibility:
    - add the compile line (`gcc -O2 -o tl tl.c`) to run_grid.sh or the memo;
    - record the exact commands for `smallq.txt`;
    - note that the q = 27 square-ratio union has max load 6;
    - write "u = 0 after adding one point at infinity".

Optional:
- Add a run of a stronger optimiser (simulated annealing, or LS seeded from kr:3 / μ4 sets at 401/503) to the untried
  list. This is the test that would separate "random-like" from "this LS".

## 4. GO / NO-GO

**GO** for logging as a data/heuristic lead (not reviewed → reviewed, required edits 1–10 applied). **NO-GO** for any
reading of it as a route to proof or as evidence about true extremisers.

SURVIVES AS ROUTE TO PROOF: no — what it adds is a comparison of one local-search floor (algorithmic: reached in ≤ 1.6 s and flat under 4× budget) with Chebotarev unions and an uncalibrated first-moment model (W15's, extended to u > 0); it gives no lower bound on e_K(p), and known structured sets at (307, 8) and (401, 10) show that search dominance does not describe the true minimisers.
