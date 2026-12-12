# Adversarial review of wave-22 lead C (G-invariant first-moment model)

Date: 11 December 2026. Not committed. Reviewer scripts and outputs:
`scratch:w22/C_review/` (myverify.py, inv2.py, singerlib.py, count.py, few.py,
model107.py, plain.py, lineorb.py, few?.out, c_*.out). None of the lead's scripts were run. The group generators for
hesse/hesse_sub/klein/icosa/octa come from the repo's `compute/sweep/groups3.py`. The Singer and Frobenius matrices
were rebuilt by the reviewer's own code. The lead's memo is at `notes/research/2026-12-11_wave22_C/memo.md`, not at
the `_invariant_first_moment` path.

## Claim-by-claim

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | Cap-7 blocking set of PG(2,163), 513 pts, singer:57:1, orbits 171+171+171 | **CONFIRMED** | All 4 verifiers print OK (src/verify.py, verify_pairs.py, indep_check.py -I, own numpy myverify.py). Histograms match the lead exactly. sha256 matches. The reviewer's own companion-matrix code confirms invariance under C_57 and Frobenius, with orbits [171,171,171]. |
| 2 | Cap-7 blocking set of PG(2,191), 637 pts, singer:91:1, orbits 273+273+91 | **CONFIRMED** | Same four checks, all OK, histograms match. Invariant under C_91 and Frobenius, orbits [91,273,273]. (Under a different Singer cycle, from a field-primitive cubic, it is not invariant. This is expected: it is invariant under one conjugate.) Not in the repo before: the sweep went up to 151. Novelty against Illés–Pisinger: unchecked. |
| 3 | ≤3-orbit search reproduces sweep hits; no few-orbit cap-5 at 47..397, no cap-6 at p≥83, no cap-7 at 193..397 | **CONFIRMED on spot checks only** | Own few.py reproduces p=107 (2 sols), 137 (singer:73:1, 219+219), 163, 191. It finds 0 solutions for K=5 at p=47, 53, 61 (all listed groups), K=6 at p=83, 89, 97, and K=7 at p=193, 197, 199, 211. It does not cover the whole 41..397 range. Scope caveat below. |
| 4 | Exactly 2 singer:127:1-invariant cap-7 sets at p=107, each one orbit of 381 | **CONFIRMED** | CP-SAT full enumeration (n=31: one orbit of 127 and 30 of 381): count 2, both single 381-orbits. |
| 5 | Exactly 1 hesse-invariant cap-7 set at p=97 (9+12+216) | **CONFIRMED** | CP-SAT enumeration, n=61: count 1, orbits 9+12+216 (237 pts). |
| 6 | Exactly 1 klein-invariant cap-7 set at p=71 (21+168) | **CONFIRMED** | n=41: count 1, orbits 21+168. |
| 7 | 0 icosa-/octa-invariant cap-5 sets at p=41 | **CONFIRMED (solver verdict)** | CP-SAT INFEASIBLE for icosa (n=41) and octa (n=89). This is a solver verdict with no certificate. |
| 8 | fm2.py thresholds 11, 31, 79, 181, 373, 727, 1361 (K=4..10) | **CONFIRMED** | Re-ran the repo fm2.py (wave15) and got exactly these values. |
| 9 | Brauer/Block lemma (#point orbits = #line orbits) | **CONFIRMED as math; citation UNVERIFIED** | The lemma is standard. Own check gives m=n for tetra41 (155), octa43 (97), hesse37 (15), klein43 (19), icosa59 (75) and hesse_sub31 (37), and for every instance in count.py/few.py. "Hughes–Piper Thm 13.4" and "Dembowski 1968" could not be checked: Springer redirects to a login host outside the allowlist. The "489 structures" count was not recomputed. |
| 10 | c_5=0.123, c_6=0.083, c_7=0.056 | **CONFIRMED** | Own grid minimisation gives 0.1233, 0.0833, 0.0564 at μ = 2.61, 2.99, 3.38 (and c_4 = 0.1833). |
| 11 | (P1) Proposition and proof (product-measure model) | **CONFIRMED (model statement)** | Checked line by line. The inclusion {1≤X≤K} ⊆ {1≤Y≤K} holds. In Case 1, lines with large k_j are handled by Chernoff because M' ≥ 8 ln(2/c_K). In Case 2, M ≥ 8 ln2 + 2c_K suffices. m=n is used. k* ≈ 2M M'/c_K = 8.1·10³ for K=5, as stated. The Singer application is valid: Σ c(c−1) = d−1 exactly, so ≤ (d−1)/K points lie in unusable orbits. It covers C_d only, not C_d⋊Frob. The proposition is about the heuristic count, not about planes. |
| 12 | (P2) bounded |G|: log E_G = (1/g) log E_1 + O(p) | **UNVERIFIED (sketch)** | The steps are plausible: a non-identity collineation fixes ≤ p+2 points, and Σ c(c−1) ≤ g−1 on a regular line. But they are stated for x=λ/p with λ compact. The corollary K_G/K_1 → 1 at K = κ ln p needs x ~ ln p/p, which lies outside that hypothesis. It is a sketch, not a proof, of that corollary. |
| 13 | (P3) plain-model threshold K_1 ~ e ln p; K/ln p from 1.02 to 1.50 for K=3..15 | **CONFIRMED** | The derivation checks: κ ln(κ/a) − κ + a ≥ 1 with a ≥ 1 forces κ ≥ e. The own plain.py reproduces every threshold: 19, 47, 97, 181, 337, 601, 1051, 1789, 5059, 22307. |
| 14 | FALSE: "repo model predicts c ~ 1.05 ln p" | **CONFIRMED, but not new and argued with the wrong quantity** | The 1.05/1.07 figure is the slope of an *affine* fit C ≈ 1.07 ln p + 1.4 over K=4..7. The wave15 review already noted that all seven thresholds give 1.24 ln p + 0.76. The ratio K/ln p (1.35–1.39) is not a slope. The correct refutation is the local slope ΔK/Δln p between successive fm2 thresholds: 0.97, 1.07, 1.21, 1.38, 1.50, 1.60, rising steadily. That supports the conclusion more strongly than the lead's own argument. |
| 15 | FALSE: independent-orbit first moment explains the sweep (x1 = −16.2 at p=107 vs true count 2) | **CONFIRMED** | Own exact computation over all 2^15 usable-orbit subsets gives x1 = −16.17, fixr = +0.65 (log 1.9), true count 2. |
| 16 | Calibration table (80 instances, medians/sd/AUC) | **UNVERIFIED (one point spot-checked)** | Spot check hesse_sub p=19: exact counts 0/6/63/190 for K=4/5/6/7. ln = 1.79/4.14/5.25 matches the memo's 1.8/4.1/5.2. The aggregate statistics and AUCs were not recomputed. "mid" was fitted after seeing the data (the lead says so). |
| 17 | Growth table p=41..211 (tetra fixr +14 → −198, K=7 tetra +96, etc.) | **UNVERIFIED** | Not recomputed. Heuristic, and labelled heuristic. |
| 18 | K=5 predictions for lead B (ranked by mid) | **UNVERIFIED / heuristic** | Not recomputed. Calibration of mid at p ≥ 41 is poor by the lead's own admission: p=41 tetra is SAT yet mid = −5.5. |
| 19 | "Few-orbit lottery runs out; fits cap-7 hits at 107,137,163,191 and none after" | **OVERCLAIM (heuristic, biased by group list)** | The repo already has a verified cap-7 set at p=197 (787 pts, split-torus family K_r = diag(a, a^r, 1), wave 9, `notes/research/2026-12-10_wave9_construct_triangle/W9-construct/twit/torus_p197_r19_C7.txt`). It also has cap-7 sets at p=149 and 173 from the same family. Torus groups were not in the lead's search list. So "none after 191" is an artifact of which groups were searched, not evidence that the regime ends. The convergence argument n·e^{−c n} is a heuristic, not a statement about PG(2,p). |
| 20 | "Symmetry does not change the growth law" (headline) | **HEURISTIC, correctly qualified only in the memo body** | It is proved only inside the product-measure model, for bounded |G| (P2 sketch) or for k_min ≥ k* (P1). Large groups and the fixr model are not covered, as the lead admits. The report's headline phrasing ("in every version of the model") is stronger than what (P1)/(P2) give for fixr. |

## Overclaiming flags
- The only statements about real planes are c(PG(2,163)) ≤ 7 and c(PG(2,191)) ≤ 7. Everything else concerns heuristic
  counts or invariant-only searches restricted to the listed groups.
- The INFEASIBLE / "0 solutions" results (lead: cadical; reviewer: CP-SAT) are uncertified solver verdicts.
- The citation theorem numbers (Hughes–Piper 13.4) are not verified.
- The memo path differs from the one requested (wave22_C, not wave22_C_invariant_first_moment).

## Overall verdict
The computational core survives. The two new cap-7 witnesses are correct, and so are the exact invariant counts,
the c_K constants, the fm2 and plain thresholds, the (P1) proof and the p=107 model numbers. The "FALSE 1.05 ln p"
point is right in substance but was already raised in wave 15, and the lead argues it with the ratio K/ln p
instead of the local slope. The "lottery runs out after 191" narrative is contradicted in spirit by the repo's own
torus cap-7 set at p=197. Treat it as heuristic restricted to the searched groups. No progress on the YES/NO question.

Most important surviving fact: c(PG(2,163)) ≤ 7 and c(PG(2,191)) ≤ 7, verified by 4 independent programs, with
invariance under C_57⋊C_3 and C_91⋊C_3 confirmed. Novelty against Illés–Pisinger is unchecked.
