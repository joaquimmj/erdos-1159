# Review — W39 cutting planes (memo.md, scripts/, rs_logs/)

Reviewer: adversarial pass, 2026-12-13. Budget: about 13 CPU-min, nice 19, one core. Independent code is in the
reviewer scratchpad and is not part of the repo: own GF(p^k)/PG(2,q) builder, own OPB writer with a different point
order, own rank-1 separation MIP, and a check of the S_A sets at q = 9 and 27.

## Per-claim verdicts

| # | Claim | Verdict | Notes |
|---|---|---|---|
| 1 | Lemma U: P^(j) is G-invariant, and P^(j) ≠ ∅ iff it contains a uniform point | **HOLDS (standard)** | Correct. Lemma U is the orbit-barycentre / fixed-space argument for symmetric IPs (e.g. Bödi–Herr–Joswig, arXiv:1012.4941, which also discusses Gomory–Chvátal rank of symmetric polytopes). Calling it "standard" is right. Cite it rather than saying "not found". |
| 2 | Cor. U1: k-window, U_{j+1} ≤ ⌊U_j⌋ | **HOLDS, but near-tautological** | k ≤ U_j has integer coefficients, so it rounds to a rank-(j+1) cut. Correct. "CG rank = first level where the k-window is empty" just restates emptiness. The window that has to close is not [q+1, Cq]. For C = 4 the second-moment interval is 2q+5/2 ± √(6q+9/4), so "centre k ≈ 2p..Cp" is loose wording. |
| 3 | Moment floors ⌈N/(q+1)⌉ = q+1, ⌊CN/(q+1)⌋ = Cq | **HOLDS** (checked for 4 ≤ q < 40, 3 ≤ C ≤ 7, q ≥ C) | These are the first-moment linear rows only. The second-moment identity is quadratic and is not a CP row. "The floors of the moment identities carry no arithmetic" should say "of the linear (first-moment) rows". |
| 4 | Prop. Q: symbolic floors are eventually quasi-polynomial | **HOLDS for one level; multi-level statement imprecise; gloss REFUTED** | (a) Beyond level 1 the right-hand sides and the rounded coefficients are quasi-polynomials. So "each rhs is ⌊r(n)⌋ for a rational function r" is false for level ≥ 2. The proof needs induction per residue class, with period the lcm over levels. (b) The glosses "period D divides the denominators of the multipliers" (summary) and "dependence on q mod D appears only when the multipliers have constant denominators" (memo §2) are **false**. Counterexample: take u = 1/(2q+1) on the summed lower line rows −(q+1)k ≤ −N. Rounding the coefficient −(q+1)/(2q+1) down gives −1, so the CG cut is k ≥ ⌈N/(2q+1)⌉ = ⌊q/2⌋ + 1 (checked for q = 5..15). This has period 2, yet the multiplier has no constant denominator. In Prop. Q, D comes from the polynomial part of r = u·b, which includes the leading coefficients of non-monic denominators. |
| 5 | Prop. D: 3 \| D (C = 4); every prime ≤ C−1 divides D (C ≥ 5) | **HOLDS logically (conditional on W33 facts); NOVELTY OVERSTATED; "equivalently" wrong** | The Dirichlet argument is sound. Inputs: c(3^r) = 4 (W19/Bruen–Fisher); c(p^r) ≤ p+1 and c(4^s) ≤ 5 (W33 Thm A). Independently verified: S_A has loads {1,2,3,4} with 18 points at q = 9 and 54 points at q = 27. Its content is already in the repo: W19 conclusion ("a proof must contain integrality/congruences of q"), BARRIERS row 29 (field-agnostic capped by c(3^r) = 4), row 77 ("NO needs cap C ⇒ char ≤ F(C), F(C) ≥ C−1"), and row 82 (residue-class certificates; validity depending on q mod r). Prop. D translates these to CP floors via Dirichlet, so it is a **corollary/restatement**, not a new barrier. The conditions are necessary only, and they come from known constructions: for C = 4, 2 \| D would also be forced if c*(2) = 4, which is open. So "Equivalently: 3 for C = 4" must be "at least". Label collision: W33-type1n already has a "Proposition D". |
| 6 | "Rounding escapes W19 only through multipliers with denominator 3 / primorial" (ROUTE line) | **REFUTED as worded** | See 4(b): the arithmetic can come from rational-function multipliers such as 1/(3q+1). The correct statement concerns the denominator of the polynomial part of the rounded quantity. "Narrow" is not quantified: a period divisible by 3 is trivial to arrange, and the necessary condition says nothing about whether it is sufficient. |
| 7 | q ≡ 1, 2 mod 3 test is vacuous | **HOLDS** | The only chain found is k ∈ [q+1, Cq], which is nonempty for all q. The 54-point q = 27 set lies in [28, 108] and also in the second-moment interval [43.8, 69.2]. |
| 8 | Extended formulation: C = 3 rank-0 LP, C = 4 gives back the moment interval | **HOLDS (classical)** | Discriminants −3q²+12q+4 and 24q+9 are correct. For C = 4 the other quadratic rows (s−a)(s−a−1) ≥ 0, a = 1, 2, 3, have negative discriminants for q ≥ 4, so only the upper row binds. This is the W35 T1 variance argument in LP form. |
| 9 | Rank-1 at q = 5 midpoint: "no cut with \|α\| ≤ 4, heuristic rank ≥ 2" | **UPGRADE** | WLOG u ∈ [0,1], so \|α_j\| ≤ q+2 covers the full rank-1 closure. Own MIP with K = q+2 and δ = 1e-4: t = 21/62 at q = 5 is optimal with no violated cut (2.3 s), and t = 29/114 at q = 7 likewise (125 s). Sanity check: t = 3/31 gives violation 13. So both midpoints lie in P^(1) and **CG rank ≥ 2 for C = 3 at q = 5 and q = 7** (numerical: floating-point HiGHS, cuts with frac(u·b) > 1−10⁻⁴ excluded). Not exact-rational, so it stays numerical, but it no longer depends on bounded coefficients. |
| 10 | Endpoint MIPs inconclusive | **HOLDS** | Honest: the MIP did not even find k ≥ 6. |
| 11 | RoundingSat table | **REPRODUCED (orders of magnitude); one claim unsupported by memo's own data; summary typo** | With independent encoding and different point order: q = 4 SAT (5 conflicts); q = 5 plain UNSAT 24,305; q = 5 aggsb UNSAT 6,530; q = 7 aggsb UNSAT 969,773 (82 s); q = 7 plain TIMELIMIT at 420 s with 2.93·10⁶ conflicts. Counts depend on variable order by about 10–15%, and each is a single run. The memo says "aggregation is what makes q = 7 finish at all", but its own plain run stopped at 1.02·10⁶ conflicts, **fewer** than aggsb needed (1.04·10⁶), so its data did not support the claim. The 420 s rerun does support it. The summary table swaps the q = 11 plain/aggsb values: logs show plain 1,201,275 and aggsb 1,158,709. "Exponentially hard" rests on two finished data points; say "grows ×140 from q = 5 to 7". Conflict counts are not lower bounds on CP proof length. |
| 12 | Proof logging empty, nothing certified | **HOLDS (honest)** | Harmless: every UNSAT instance that finished (C = 3, q = 5, 7) is already refuted by the moments. |
| 13 | q = 17: 307 prime, normaliser Z₃₀₇⋊Z₃ (order 921) | **HOLDS; "cubes trivial" overstated** | The order-3 subgroups of the normaliser still give nontrivial invariant cubes. They are weak, but not "trivial". Not running q = 17 is reasonable. |
| 14 | Repeat check | **Not a repeat for CP measurement**: W35 row 82 explicitly lists "cutting planes were not measured", and TRIED_LOG proposed "W36-cuttingplanes". Prop. D is a near-repeat (see 5). |

## REQUIRED edits

1. Delete or correct "dependence on q mod D appears only when the multipliers have constant denominators" (§2), and the summary and ROUTE wording "only through multipliers with denominator 3 / primorial". Replace with: "only through rounded quantities whose polynomial part has a denominator divisible by 3 (C = 4) / by every prime ≤ C−1 (C ≥ 5)". Add the counterexample u = 1/(2q+1) ⇒ k ≥ ⌊q/2⌋+1 (period 2).
2. Prop. Q: state it per residue class and by induction over levels. Coefficients and right-hand sides become quasi-polynomials after the first rounding, and the period is the lcm over levels.
3. Prop. D: relabel it to avoid clashing with W33-type1n Prop. D (e.g. "Prop. D′" or "Prop. P"). Change the novelty to "corollary of W19 Thm 1 + W33 Cor (F(C) ≥ C−1) + Dirichlet; restatement of BARRIERS rows 29/77/82 for CP floors". Replace "Equivalently" by "necessarily at least". Note that 2 | D for C = 4 is open (c*(2)).
4. Lemma U: cite it as standard (symmetric-IP fixed-space argument, e.g. arXiv:1012.4941). Soften "the centre of the size window" and state the actual C = 4 second-moment interval.
5. "Moment floors": restrict to the first-moment (linear) rows.
6. Rank-1 data: replace "heuristic, K ≤ 4" by the full-range result. P^(1) contains the midpoint for q = 5 and 7 (C = 3), so CG rank ≥ 2 (numerical, float MIP). Credit the review run, or rerun `rank1.py` with K = q+2.
7. RoundingSat: (a) fix the swapped q = 11 values in the summary; (b) replace "what makes q = 7 finish at all" with the review's evidence (plain still TIMELIMIT at 420 s / 2.93·10⁶ conflicts) or drop it; (c) "exponentially hard" → "rapid growth (two data points)"; (d) note that the counts are order-dependent single runs.
8. q = 17: "Singer-orbit cubes trivial" → "only Z₃-invariant cubes from the normaliser; Singer subgroups trivial".
9. TRIED_LOG draft: apply items 1, 3, 6 and 7. Mention that this executes the W35 untried variant "W36-cuttingplanes".

## Hygiene

Files are only inside the lead dir. No other repo files were touched; the repo root is not a git checkout here.
`cg.py` writes `../out_cg_*.json` relative to the cwd, so it needs to run from `scripts/` (minor). Labels in the memo
are used consistently, apart from item 3.

## GO / NO-GO

**NO-GO as a route to proof. GO to file as data plus partial barrier after the REQUIRED edits.** What survives:
- Lemma U, a standard tool.
- CG rank ≥ 2 at q = 5 and 7 (C = 3), now on the full coefficient range.
- The finding that CP-CDCL solvers do not find the moment argument.
- Prop. D, as a restatement of known barriers in CP language.

The "narrow loophole" characterisation must be corrected (item 1).

SURVIVES AS ROUTE TO PROOF: no — CG/CP measurements give rank ≥ 2 and search-dominated solver data only; Prop. D just restates the known W19/W33 barrier ("cap C ⇒ char ≤ F(C)") for CP floors. Its "multipliers with denominator 3" gloss is false: non-monic rational multipliers also give periodic floors. No cut acting at the window centre was found.
