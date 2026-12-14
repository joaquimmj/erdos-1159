# Adversarial review: W35-pfr-km (PFR/Marton, Kelley–Meka, Croot–Sisask, Bogolyubov–Ruzsa, regularity)

Reviewer date: 2026-12-12. I wrote independent code in `review_scripts/`. It does not import the memo's scripts: it has its own PG(2,p) incidence, its own charts and its own FFT statistics. Compute was about 4 CPU-minutes at nice 19 on one core.

## Verdict: GO, filed as a no-route / barrier entry after the REQUIRED edits below. NO-GO as a route to proof.

## Per-claim verdicts

| claim | verdict | notes |
|---|---|---|
| Prop 1.1 (subgroup census) | **SOLID**, elementary | I recomputed 56 630 = 2·364 + 2·11 011 + 33 880 (Gaussian binomials of F_3^6). I re-derived the two-graph loads: x ↦ x³ ∓ mx is F_3-linear, and −1 is a non-square in F_27, so every load is in {1..4}. The Baer affine part is F_3². |
| Prop 1.2 (ĥ(u,v) = q·fibre transform) | **SOLID, NOT NEW** | Numerical check at p = 31 gives max error 3·10⁻¹². This is the finite projection–slice / Radon identity. It is already in the repo: W12-radon ("Fourier-slice / Parseval gives back only the variance inequality"), W12-flat T1 ("flatness is automatic"), and the sibling memo W35-linearforms §3 ("projection–slice identity"). The "consequence" holds equally for random sets, so it does not separate them. |
| "A sparse, h uniform: no dense non-uniform object" | **OVERSTATED** | Prop 1.2 controls only the linear function h. The dense sets that KM or regularity would actually act on are level sets {h = k} or nonlinear functions such as h². These are not covered by Prop 1.2. The reviewer's new probe (below) finds them uniform *empirically*, but the claim is not proved. |
| Prop 2.1 (KM/BS vacuous; conic) | **SOLID modulo citations; justification wrong** | "Fourier coefficients ≤ √p+1" does not bound Bohr-set increments: you need Σ\|μ̂_B\| or an incomplete-sum/completion bound. The correct bound is excess ≤ O(√p log²p) per box, so there is no increment on Bohr sets of size ≫ p^{3/2}log²p. The threshold is sharp up to logs: the parabola y = x² has increment ≈ p/a² on the box [−a,a]×[0,a²], whose size is ≈ 2a³. |
| Prop 2.2 (fixed-pattern blindness) | **SOLID, trivial, partly a straw man** | The first-moment computation is correct. But Kelley–Meka is a 3-AP theorem, and no KM-type theorem exists for (C+1)-term patterns with C ≥ 4. So "KM-style sifting hypothesis" is not an existing tool. |
| Prop 2.3 (rank-1 Bohr budget) | **first sentence SOLID; two sentences FALSE** | (i) "Increments are possible only on Bohr sets of rank ≥ 2" is false. Rank-1 sets allow increments up to C/c > 1, and the data show them; KM increments are only 1+ε. (ii) "A 2-D GAP of any side lengths exists in F_p² and in F_{3^r}²" is false: in torsion 3 a proper progression has length ≤ 3, and Bohr sets in F_3^n are subspaces. The F_p versus char-3 contrast is exactly this, so it must be stated correctly. |
| Prop 3.1 (torsion dichotomy) | **SOLID modulo citations; largely NOT NEW** | I checked the (2K)^{O(m³)} bound against the 2404.02244 abstract. W30 already found the char-3 failure (H = graph of x³, two-graph e = 0.292, "step (i) ℓ ≤ C f(K) becomes 3 ≤ 3"), and W32 found the Kneser index-3 subgroups. (b) is better stated as: the subgroup form of Marton is *false* in F_p² for unbounded p (an AP of length p/10 has K ≤ 2 and needs \|A\| cosets of {0}). |
| Prop 3.2 (collapse lemma) | **SOLID**, elementary | Proof checked. It is essentially the "≤ C per line + proper progression" step of W30 Theorem F (Tao–Vu properness); credit W30. |
| Cor 3.3 (PFR ⇒ E ≤ \|A\|³exp(−c√log\|A\|)) | **SOLID conditional**; value nil | I re-derived both cases (H a line needs \|A′\| ≥ p, then K ≥ (p/C)^{Ω(1)}; H = 0 uses Prop 3.2). It lies on the satisfied side of Barrier F-energy. W30 Prop Q already shows that the truth is polynomial (N^{3−δ}, δ ≤ δ*_C), so this bound is weak as well as useless. |
| Data: loads | **REPRODUCED** | All 19 prime sets are independently (1..C) with the stated C. |
| Data: "prime witnesses random on every statistic" | **HOLDS, with a scope correction** | See R1 and R2. The chart-robust check (below) strengthens it. |
| Bohr z at p = 11, 13 "5-sample sd, not a signal" | **EXPLANATION REFUTED; conclusion survives** | With 60 random samples: z = +2.70, +2.52, +2.75, and empirical p = 0.017, <1/60, <1/60. The cause is the statistic itself: z divides by the variance v of the fibre counts, and bounded loads shrink v. With a set-independent (Poisson) normaliser: z = +0.34, +0.18, +1.77. The raw excess per line is *below* random (−2.3σ to −4.7σ), as the cap forces. |
| Doubling "within 0.3%" | **FALSE as stated** | q = 13, C = 5: 4.611 vs 4.656 (−0.97%, −1.8σ). At p ≤ 13, A+A is (nearly) saturated (dbl·N = p²), so the statistic is uninformative there. |
| Fourier max "within 2σ except q=13" | **minor error** | q = 9, C = 5: 1.414 vs 1.733 ± 0.142, which is −2.25σ. |
| 3-AP "0.89–1.07×" | correct, but incomplete | Several deficits are significant (q = 53: −3.3σ; q = 23: −2.9σ). The T₃ explanation (load truncation) is fine and is the hypothesis itself; say so. |
| §5 Baer remark "Baer-line chart … increment 6.75 = 1/α" | **WRONG** | In the Baer-line chart the increment is 9 (A = F_3², \|A\| = 9, α = 1/9). The value 6.75 is the d1 value in the *tangent* chart, which equals the random value. |
| Cube probe (heuristic negative) | label OK, evidence very weak | At p = 61 there were only ~1000 hill-climb iterations in 30 s. The p = 61, d = 9 run repeats the generator (8,24). No point at infinity is ever added, so the line at infinity is always counted empty. |
| Overlap/novelty wording | **needs edits** | See R5. |
| Hygiene | OK | Everything is inside the wave directory; nothing is outside it. Nit: weak PFR over Z is cited as "2306.13403 together with 2311.05762". 2306.13403 is GMT "Sumsets and entropy revisited", and weak PFR over Z is stated in GGMT 2404.02244. Check the source and fix the citation. |

## Reviewer computations (new, independent)

1. **Chart robustness (new for 3-APs; extends W30's energy check from p ≤ 19 to p ≤ 31).** The memo tests one chart (minimum-load line at infinity), although its own Baer example shows that structure depends on the chart. I computed E and the 3-AP count in **all p²+p+1 charts** for the 12 witnesses with p ≤ 31, against 12 random projective N-sets (`t2_charts.py`). Results: chart-max energy z ranges from −2.9 to +0.8; chart-max 3-AP z from −3.1 to +1.0; chart-min 3-AP z from −2.3 to −0.1. No chart reveals additive structure, so the memo's data conclusion survives this stronger test.
2. **Bohr resampling and normalisation** (`t3.py`, `t4.py`): see the table above.
3. **New probe: level sets of the dual load function** (`t5.py`). I computed max nontrivial \|FT\|/√\|L_k\| of 1_{h=k}, k = 1..C, and max\|FT(h²)\|/p for p = 31, 43, 61. Baselines were random N-sets (30) and level-set-preserving shuffles (30). Every k ≥ 1 and h² gives \|z\| ≤ 1.8. So the dense, nonlinear objects are also Fourier-uniform on the data. This is the U² test of the memo's untried "level sets" variant; it supports the barrier empirically, though it is not a proof.
4. **Prop 1.2 identity**: max error 3·10⁻¹² at p = 31; max\|ĥ\|/q² = 0.146 ≤ C/q = 0.194.

## REQUIRED edits

- **R1 (scope).** Replace "the prime sets look random" with "the search-found prime witnesses (min-conflicts from random starts) look random". Random-start local search is biased toward random-like sets. No structured prime (1..C)-set is known that could be tested.
- **R2 (Bohr).** Replace the "5-sample sd" explanation with the variance-normalisation artifact. Cite the 60-sample result (z ≈ +2.5 to +2.75, p ≤ 0.017) and the Poisson-normalised result (z = +0.2 to +1.8).
- **R3 (Prop 2.3).** Change "increments are possible only on rank ≥ 2" to "increments exceeding C·p/|A| are possible only on rank ≥ 2". Delete or correct "2-D GAP of any side lengths exists in F_{3^r}²": in char 3, proper GAPs have sides ≤ 3 and Bohr sets are subspaces.
- **R4 (Prop 2.1).** Replace the "by Gauss sums" justification with a completion/incomplete-sum bound with log factors. Add the parabola-box example that shows the threshold p^{3/2} is sharp.
- **R5 (novelty).** Prop 1.2 is the projection–slice/Radon identity: cite W12-radon, W12-flat T1 and W35-linearforms §3, and drop it from "new". Credit W30 for the char-3 failure and the two-graph e = 0.292 in Prop 3.1. Credit W30 Theorem F for the collapse step in Prop 3.2. Fix "no torsion argument found" accordingly. Rephrase Prop 2.2 so that it does not suggest an existing KM theorem for (C+1)-patterns.
- **R6 (numbers).** Doubling: change "within 0.3%" to "within 1% (saturated for p ≤ 13)". Fourier: change "within 2σ" to "within 2.3σ, except +2.9σ at q = 13". Fix the Baer "6.75 = 1/α" remark (the increment is 9 in the Baer-line chart). Mention the significant 3-AP deficits (−3.3σ at q = 53).
- **R7 (dichotomy claim).** In §1 and §6, add that Prop 1.2 covers only h. For level sets and nonlinear functions of h, uniformity is empirical (reviewer probe 3), not proved.
- **R8 (cube probe).** Add caveats: ~1000 iterations at p = 61, a duplicate generator, and no points at infinity.
- **R9 (TRIED_LOG draft).** Apply R1–R8. Also add the reviewer's chart-max and level-set results to the Outcome.

## GO / NO-GO

GO to file as W35-pfr-km ("KM-radius / torsion" barrier, a restatement of Barrier F-energy and of the standard missing step) after R1–R9. NO-GO as a route to proof.

SURVIVES AS ROUTE TO PROOF: no — every tool here gives either positive-radius Bohr structure, which F_p² has at every scale, or coset structure with torsion-dependent bounds, which are vacuous in F_p². Prop 1.2 is the classical projection–slice identity. The data, re-checked in all p²+p+1 charts and on the level sets of h, show the prime witnesses at the random level. So the lens again reduces to the missing step "bounded loads ⇒ intermediate-scale structure".
