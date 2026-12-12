# Adversarial review: W33-type1n-primepowers

Reviewer: independent reviewer, 2026-12-12. One core, nice 19, about 2 CPU-min of compute.
The reviewer code is in a scratch directory and is not committed. The C and Python sources are described below so
that anyone can rerun them.

## Independent checks run

1. **Own GF(p^r) and load counter** (`indep.py`). It builds GF(p^r) from a primitive polynomial found by brute
   force and counts loads on every affine (m,b) line, every vertical line and ℓ∞. It does not use `gf.py`.
   - Construction A at q = 9, 27, 25 (Q = p) and q = 16 (Q = 4), and construction B at q = 4, 8, 16, all with
     c1 = 1, c2 = x.
   - The histograms match `constructions_output.txt` exactly. For example, A at q = 27 gives {1:470, 2:27, 3:52, 4:208},
     and B at q = 16 gives {1:2, 2:181, 3:15, 4:30, 6:45}.
2. **SAT witnesses of F** (`F.py`). The loads were recomputed with projective dot products [a:b:c]·(x,y,z), a
   different encoding from `gf.loads`. All four witnesses match: (7,4) 12 points, (11,5) 24, (13,5) 29, (13,6) 32,
   with identical histograms and vertical affine counts in {1,2}, or exactly 2 for (13,6).
3. **Prop. C** (sympy). (1+n(q+1))² − 4n(q²+q+1), with n = m+1 and q = mt, equals m²E exactly, and E(t = m) = (m²−m−1)².
   - Extended search: all primes p ≤ 101, r ≤ 20, n = p^e+1, with integrality of s, x, y and t_n required.
   - The only solutions are Baer or unital sizes (2e = r), or e = r. There are no exceptions.
4. **G at q = 8, exhaustive** (`gB.c`). All 2^23 subsets of S_B (23 points) were enumerated in C.
   - Blocking subsets with max load ≤ 5: **0**. With max load exactly 6: 3179.
   - So "no cap-4 and no cap-5 blocking subset at q = 8" is now an exhaustive fact, not a bare solver verdict. At
     q = 8 every choice of {c1, c2, c1+c2} is equivalent under scaling, because F_8^* acts transitively on the
     2-dimensional F_2-subspaces. q = 16 and 32 remain solver verdicts.
5. **E3 at q = 32, exhaustive** (`dirs.c`). All 2^25 F_2-linear maps of GF(32) (x^5+x^2+1) were enumerated, with
   |D_f| and the maximum weight computed for each.

   | \|D_f\| | max weight | count |
   |---|---|---|
   | 1 | 5 | 32 |
   | 17 | 3 | 615,040 |
   | 17 | 4 | 30,752 |
   | 19 | 2 | 2,152,640 |
   | 21 | 2 | 7,380,480 |
   | 21 | 3 | 3,690,240 |
   | 23 | 2 | 12,300,800 |
   | 25 | 2 | 6,150,400 |
   | 25 | 3 | 307,520 |
   | 27 | 2 | 922,560 |
   | 31 | 1 | 3,968 |

   **The minimum of |D_f| with all weights ≤ 2 is exactly 19.** This confirms the sampled value, and size 17 occurs
   only with weight 3 or 4, as the memo says. The total runtime was 9 s.
6. **Moment bound c ≥ 4 for q ≥ 5, re-derived.** Σ(x_L−1)(x_L−3) ≤ 0 for loads in [1,3] gives
   s² − s(3q+4) + 3(q²+q+1) ≤ 0, with discriminant −3q²+12q+4 < 0 for q ≥ 5. This agrees with BARRIERS row 29 and
   Béres–Illés Állítás 2.1.
7. **Repo cross-checks.** We read TRIED_LOG W12-otherfamily, W25-nondesarguesian and W1-B02, the W1-B02 memo
   lines 140–160, W25 memo §3, PRIOR_ART lines 150–175, and BARRIERS rows 29, 64, 69, 71 and 74.
8. **Literature.** Asgarli–Ghioca–Yip, arXiv:2510.15332 (intro read via fetch), state the classical bounds in the
   convention "k = least number such that every line meets B in fewer than k points": Boros k ≤ p+2, Bruen–Fisher
   k ≤ 5, ISW k ≤ 6 (r even) and 7 (r odd). In our cap convention these are p+1, 4, 5 and 6, consistent with the memo.
   Their text misnames ISW as "Illés, Szőnyi, and Ferenc". No source with the explicit two-graph or trace
   constructions was found in the time available.

## Per-claim verdicts

| # | Claim | Verdict | Notes |
|---|---|---|---|
| A | S_A blocking, 2q points, loads {1,2,3,Q,Q+1}; c(PG(2,p^r)) ≤ p+1 (p odd, r ≥ 2), c(PG(2,4^s)) ≤ 5 | **CONFIRMED** | Proof re-derived line by line. The graphs meet only at (0,0) because ν ≠ 1 (1 ∈ G). The g-point differs from the f-points on b ≠ 0 lines. Spectra independently reproduced at q = 9, 25, 27, 16. **Prior-status column inaccurate (R2).** |
| B | S_B blocking, 3q−1 points, loads {1,2,3,4,6}; c(PG(2,2^r)) ≤ 6 | **CONFIRMED** | Im(cx²+mx) = (m²/c)·ker Tr checked. The three λ_i sum to 0, so each y lies in 1 or 3 of the H_i. W_m \ {0} ≠ ∅ needs q ≥ 8, which is consistent with cap 4 at q = 4. **"Replaces the repo's 14" is a misreading (R1).** |
| Cor | c*(3) = 4, 4 ≤ c*(2) ≤ 6, 4 ≤ c*(p) ≤ p+1 | **CONFIRMED** | r = 1 is covered trivially, because a line is a blocking set with cap p+1. c ≥ 4 was re-derived. |
| C | D = m²E; no type (1,4) for r ≥ 3 (p = 3); no type (1,3) for q ≥ 8; computation for p ≤ 47 | **CONFIRMED** | The p = 3 consecutive-integer argument is correct: a(a+1) = 2·3^{r−1} forces r ∈ {1,2}. Search extended to p ≤ 101, r ≤ 20 with no exception. Minor overstatement (R7). |
| D | Linear blocking sets have a load ≥ p+1; "additive two-graph sets can never beat p+1" | **PARTLY CONFIRMED** | The linear-set part is correct and is W12 Prop. L. The two-graph part is proved in the memo only as "≥ p" (last bullet of Lemma D). "≥ p+1" needs an extra step (R4). |
| E1/E2 | \|D_f ∩ D_g\| ≤ cap; cap ≤ 5 ⇒ weights ≤ 2; DBVdV ⇒ \|D_f\| ≥ 2^{r−1}+1 | **CONFIRMED** (small gap R6) | Σ_m(2^{k_m}−1) = q−1 holds because the kernels partition F_q^*. The 3 ∤ 2^r−1 argument is fine. |
| E3 | Min \|D_f\| (weights ≤ 2) at q = 32 is 19 (sampled) | **CONFIRMED and UPGRADED to exhaustive** | Hence, within scope, no additive two-graph set at q = 32 has cap 5 (now a theorem by exhaustive computation). Scope: f, g F_2-linear; graphs meeting only at the origin; the rest of S on ℓ∞. This does not cover affine shifts (x, g(x)+c) or graphs meeting in a larger subspace (R5). |
| F | Two-graph shape SAT at (7,4), (11,5), (13,5), (13,6); timeouts (11,4), (17,5) | **CONFIRMED** (witnesses) | The timeouts carry no information. The "= c(PG(2,13))" note relies on the Q13 pipeline, whose human-review audit items are still pending (R9). |
| G | No cap-5 subset of S_B at q = 8, 16, 32; no cap-4 at q = 8, 16 | **CONFIRMED at q = 8 (exhaustive)**; q = 16, 32 unverified solver verdicts | — |
| Crossover | p+1 beats ~1.05 ln q only for r ≳ (p+1)/(1.05 ln p) | **arithmetic OK; HEURISTIC** | 1.05 ln q is a first-moment model, not a proven upper bound (R9). |
| §7 reframing | Desarguesian NO ⇔ c unbounded along char → ∞; "PG(2,p²) looks like PG(2,p) for C < p" | **first part CONFIRMED (logic); second part HEURISTIC** | It largely repeats W12-otherfamily (0) and the TRIED_LOG untried variant at line ~1873 ("does c(PG(2,p^k)) for p > C behave like the prime case"). The memo acknowledges W12. |
| §7.4 window | "All fixed-characteristic examples sit at \|S\| = 2q" | **WRONG for B** | S_B has 3q−1 points (R3). |
| Novelty | not claimed new | **acceptable** | Wording needs R1, R2 and R8. |

## Repeat check

- **Not a repeat as a whole.** Parts were already in the repo:
  - W25-nondesarguesian §3 already has the two-additive-graph mechanism with witnesses `PG27_c4` and `PG243_c4`
    (54 and 486 points), GTF27 and GTF243.
  - PRIOR_ART lists Bruen–Fisher Thm 12 as [read].
  - W12-otherfamily has the large-characteristic framing and Prop. L.
- **New relative to the repo:**
  - written proofs for p ≥ 5 and for characteristic 2 (A with Q = p ≥ 5 or Q = 4, and B);
  - Prop. C closed form and the p = 3 argument;
  - E and its now-exhaustive q = 32 statement;
  - F witnesses;
  - A at q = 81 (Q = 3, ν a non-square). This also explains why the ±ℓ monomial ansatz of W25 failed at r = 4: −1 is
    a square in F_81, so ν = −1 is not allowed.
- No BARRIERS row already covers the "type (1,n)" angle.

## REQUIRED edits

- **R1 (B, Corollary, §2, TRIED_LOG draft, lead summary).** The repo's "14" (W1-B02 memo, Corollary C and review
  item 2) is the PBD cap bound 2c(Π)+2 with c(PG(2,2^r)) ≤ 6 taken from ISW. It is **not** a bound "c ≤ 14" on
  c(PG(2,2^r)).
  - Replace "replaces/upgrades the repo's proved bound 14" by: "gives a proof and witnesses for c(PG(2,2^r)) ≤ 6
    (ISW, previously only reported). W1-B02's PBD bound 14 = 2·6+2 rested on this value, and it is now proved
    within the repo."
- **R2 (A row "Prior status", §1, §8).** "No proof or witness in the repo" is false for p = 3:
  - W25-nondesarguesian §3 has the two-additive-graph mechanism, with witnesses `PG27_c4` and `PG243_c4`;
  - PRIOR_ART lists Bruen–Fisher Thm 12 as read.
  - Restrict the claim to p ≥ 5 and Q = 4, cite W25 §3, and add the q = 81 remark above.
- **R3 (§7.4 and "Why it stopped").** "All fixed-characteristic examples sit at |S| = 2q" is false: S_B has
  3q−1 points. Rewrite as "at |S| = 2q (A) or 3q−1 (B), near the lower end of the window [~q, ~Cq] for C = p+1".
  For p = 3 (C = 4), 2q is the centre of the cap-4 window |2s−4q−5| ≤ √(16q+17), so "lower edge" applies only
  for large C.
- **R4 (Prop. D statement and table row D).** Either weaken "additive two-graph sets can never beat p+1" to "≥ p",
  or add the missing step. The step, for f, g additive with graphs meeting only at the origin:
  - Take m ∈ D_f and 0 ≠ b ∈ Im(f−m). If g−m is bijective, the line carries p^k f-points and one distinct g-point.
  - If m ∈ D_g as well, (1:m:0) ∈ S by E1, so the load is ≥ p^k + 1.
  - Hence load ≥ p+1.
- **R5 (E row, §5 E3, TRIED_LOG Outcome and Untried).** Record the reviewer's exhaustive result:
  - all 2^25 F_2-linear maps at q = 32;
  - min |D_f| with weights ≤ 2 is exactly 19 (2,152,640 maps);
  - size 17 occurs only with maximum weight 3 (615,040) or 4 (30,752).
  - Relabel: "no additive two-graph set at q = 32 has cap 5: solid (exhaustive computation, review)". Scope:
    f, g F_2-linear, graphs meeting only at the origin, the rest of S on ℓ∞; affine shifts and larger graph
    intersections are not covered.
  - Move q = 32 out of "Untried variants" and keep q = 128 there.
  - Note that the code is reviewer-side and not in `scripts/`, or add it there.
- **R6 (E2).** "k = k′ = 1 for m ∈ D_f ∩ D_g" needs Im(f−m) ∩ Im(g−m) ≠ {0}. This holds once k, k′ ≤ 2 and r ≥ 5,
  since codim ≤ 4 < r. Add that sentence; the conclusion "all weights ≤ 2" does not depend on it.
- **R7 (§3, p = 3 bullet).** "necessarily use loads 2 and 3" → "necessarily use some load in {2,3}".
- **R8 (§8 Novelty).** Add Asgarli–Ghioca–Yip arXiv:2510.15332, which states Boros k ≤ p+2, Bruen–Fisher k ≤ 5 and
  ISW k ≤ 6/7 in the "fewer than k" convention, i.e. caps p+1, 4, 5 and 6 here. Say explicitly that the conventions
  differ by one, so that nobody later reads a discrepancy into it. Keep "not claimed as new".
- **R9 (labels).**
  - Mark the crossover and §7.1's "PG(2,p²) looks like PG(2,p)" as heuristic.
  - Attach "(Q13 pipeline; human-review audit items pending)" to every use of c(PG(2,13)) = 5 (§0 F, §6, TRIED_LOG).
  - G: "exhaustive at q = 8 (review); solver verdicts at 16, 32".

Optional: state in the TRIED_LOG draft that the reframing in §7 repeats W12-otherfamily (0) and the untried
variant in TRIED_LOG line ~1873.

## Hygiene

- The scripts and outputs are present and consistent with the memo.
- `sat_output.txt` records the outer timeouts honestly.
- There is no git action and nothing outside the directory was touched.
- Labels are mostly accurate, except the overstatements listed in R1–R4.

## GO / NO-GO

**GO**, after R1–R5 (R6–R9 are minor). Everything that is mathematical survives refutation attempts:
- A, B, C and E1/E2 were re-derived;
- all spectra and SAT witnesses were reproduced independently;
- G at q = 8 and E3 at q = 32 were made exhaustive, and both came out as claimed.

The errors are in bookkeeping against the repo: the "14", the p = 3 prior status and the |S| = 2q claim.

SURVIVES AS ROUTE TO PROOF: no — c is bounded in each fixed characteristic only because additive F_p-structure forces lines with p (in fact p+1) points; this is invisible to cap-C sets once p > C, and the needed inverse step "cap C ⇒ char ≤ F(C)" is exactly the missing step of waves 30–32. The wave supplies no tool for it.
