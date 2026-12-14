# Review of W32-target-cap4-deepen (deepen.md, deepen_scripts/, deepen_out/)

Scope: adversarial check of every claim in deepen.md. Independent code is in `review_deepen_scripts/`:
- `indep_lp.py`: a level-one type LP written again from the definitions. It has its own spectrum solver, its own type
  enumeration, its own (E0)–(E2) rows and its own cube-direction incidence ("all other lines through R have load 1
  or 4", with no case split by residue).
- `chk_cert.py`: checks the stored Farkas vectors exactly against the rows of `indep_lp.py`.
- `sweep.py`: re-runs every s ≡ p+1 spectrum.
- `cleanmin.py`: minimum number of clean points.
- `q9b.py`: own line construction and cube counts at q = 9.

Compute was about 4 CPU-minutes at nice 19. memo.md, deepen.md and every other repo file are unchanged. Nothing was
committed.

## Per-claim verdicts

| # | Claim | Verdict | Notes |
|---|---|---|---|
| 1 | Cor T\* is a valid linear cut of the type LP, by residue: clean types on tangents and 4-lines when s ≡ p+1; types with u_2 = 1, u_3 = 0 on their 2-line; types with u_3 = 1, u_2 = 0 on their 3-line | HOLDS | Re-derived. Let R be off S on a w-line ℓ. R is a cube direction of ℓ iff the other p lines through R all have load 1 or 4. So the type minus one w-line must have u_2 = u_3 = 0. My generic incidence gives exactly the three cases in deepen.md. Lines through R and pairs (R, ℓ) are counted correctly, and the bound is ⌊(p+2f)/3⌋·t_w. The constraint ℓ ∩ S ≠ ∅ from review.md item 5 holds because w ≥ 1. For the clean class at the centre, f is outside the paper's range (p = 17, s = 36, w = 1: 3f = 18 > 15). The cut there rests on Lemma T\*, which review.md item 5 found mathematically correct. |
| 2 | s ≡ p+1 gives zero gain: 0/91 at p = 17 and 0/122 at p = 19; ρ ≤ 0.76 and ≤ 0.62; about 0.45 at the centre | CONFIRMED independently | `sweep.py` re-ran all 213 spectra. Killed: 0 and 0. Baseline: all feasible. Max ρ per s matches deepen.md to 3 decimals: p = 17 gives 0.756, 0.548, 0.460, 0.443, 0.418 (s = 30, …, 42); p = 19 gives 0.617, 0.531, 0.433, 0.435, 0.497 (s = 35, …, 47). Caveat: ρ ≤ 1 shows the cut is redundant for the level-one LP only, not for level 2 or for integer points. With ρ about 0.45 at the centre, this does not change the conclusion. |
| 3 | Other residues: p = 17 10-31 loses t_4 ∈ {60, 61} and 9-31 loses 61; p = 19 11-34 loses 85 and 86. These are the only kills | PARTLY CONFIRMED | My LP reproduces infeasibility with the cut for 10-31/60, 10-31/61, 9-31/61, 11-34/85 and 11-34/86, and feasibility for 10-31/{59, 65, 70}, 9-31/65 and 11-34/{76, 80}. The ρ values match deepen.md exactly (1.6806, 1.3708, 1.349, 1.4444, 1.6389). I did not re-run the full sweep over the other residues, so "these are the only kills" was not checked independently. |
| 4 | Rational certificates for 10-31/60, 10-31/61, 9-31/61 and 11-34/85 are exact; 11-34/86 failed | UPGRADED: now checked with two implementations | `chk_cert.py` checks the stored y against my own rows (same meaning, rebuilt from scratch) in Fraction arithmetic: all four give value −1 and are valid. 11-34/86 fails in my check too (its value is +1.09, so the rounding broke it). Its infeasibility is still shown by the floating-point LP in both implementations, and the paper covers it anyway. deepen.md calls these EXACT "(one implementation)"; "EXACT (two row builders)" is now justified. |
| 5 | 9-31/61 (p = 17) and 11-34/86 (p = 19) are already removed by the paper | HOLDS | Thm poly(c) is in paper/pg13/sec_10_related.tex and results/counting/polynomial/NOTE.md. At q = 17 it removes t_4 ∈ {60, 61} from 9-31; at q = 19 it removes t_4 = 86 from 11-34. Those certificates use Lemmas P and Δ (λ on D2/D3/D4), not Lemma T. So 10-31/{60, 61} and 11-34/85 are new. The polynomial LP leaves 10-31 untouched (`lp_p17.txt`). |
| 6 | The new kills use the paper's Lemma T (f = 4, 3f ≤ p−2), not T\* | HOLDS | 2-lines at p = 17, s = 31: f = (31−2−17)/3 = 4, and 12 ≤ 15. 3-lines at p = 19, s = 34: f = 4, and 12 ≤ 17. Novelty claim: the repo uses Lemma T only at p = 13, and Thm poly uses P and Δ, so the claim is plausible. These are three spectra and no case closes; this is a minor pipeline result. |
| 7 | "Net gain 3 of 721, none at the centre" | HOLDS | 3 = 10-31/60, 10-31/61, 11-34/85. **Untried, worth one line in TRIED_LOG:** the T-cut was not combined with the Δ/P rows of Thm poly in one LP. At the lower end both are active (9-31 is hit by both), so together they might remove more t_4 values. This still cannot close the centre, where ρ is far below 1. |
| 8 | B1: q = 9, s = 19 has a tangent with 6 cube directions against a bound of 5 (ratio 1.20); all 6 clean points lie on it | CONFIRMED (own lines) | `q9b.py` uses its own line construction by dot product and its own cube test. Spectrum {1: 40, 2: 27, 4: 24}, D = 27. Exactly one violation (w = 1, f = 3, n = 6, bound 5). 6 clean off-S points. The independent field code in review.md item 7 already confirmed this. |
| 9 | B1 prime data: Klein 0.80; p = 13 ≤ 0.29; p = 17 and 19 near-misses have 0 | PLAUSIBLE (not re-run); WEAK as evidence | The code (`cube_counts.py`) is straightforward and I read it. The local-search sets at p = 17 and 19 have 18–31 bad lines (loads 0 or ≥ 5), and any bad line through R destroys cubeness. So "0 clean points" there is close to an artefact of roughness, not prime evidence. The p = 13 sets are near-misses, not cap-4 sets: none exist at the centre for p = 13. deepen.md says "weak evidence" itself. Keep that label and do not call the B1 counts a barrier on their own. |
| 10 | "BARRIER: at primes T\* has slack Θ(p) at the centre" | OVERSTATED as worded; downgrade to HEURISTIC | Nothing proves Θ(p) slack. The rigorous facts are: (i) LP ρ ≈ 0.45 at the centre (claim 2), which means the LP allows such slack, not that real sets have it; (ii) the B1 counts on non-cap-4 or rough sets. The defensible wording: "in the level-one LP, and on all available prime data, T\* is far from tight at the centre; no mechanism forcing aligned clean points is known". The stop condition of the brief is still met in substance. |
| 11 | B2 mod-3 identity: non-clean points lie on ≥ 2 defect lines; Σ(u_2+u_3) = t_2(p−1) + t_3(p−2) ≈ Dp; nothing is forced when D ≈ 3p | HOLDS | Re-derived: u_2 + 2u_3 + 3u_4 = s−p−1 ≡ 0, so (u_2, u_3) ≠ 0 gives u_2 + u_3 ≥ 2. Each 2-line has p−1 off-S points and each 3-line has p−2. So #non-clean ≤ Dp/2 ≈ 3p²/2 > N−s, and the lower bound on clean points is negative. This matches review.md item 11. |
| 12 | B2 LP: minimum clean points is 0 at the centre in every open case except 9-36 at p = 17 (minimum 10) | HOLDS per (k,s) case; MISLEADING per spectrum | `cleanmin.py`: p = 17, 9-36, t_4 = 79/80/81 gives min 27/22/10. 10-36 gives 16.7/0/0 at t_4 = 80/85/90. p = 19, 12-41, t_4 = 108/115/123 gives 8/0/0. p = 17, 9-30 gives 54/37/51 (deepen.md says ≥ 37, matching the minimum over t_4). deepen.md's numbers are minima over t_4 within a case. Several centre spectra do force a few clean points (up to 27), but far fewer than any per-line bound could use. Wording fix: say "minimum over t_4". |
| 13 | B3: the missing step is a theorem forcing clean points onto one line, the same gap as waves 30–31; no new lemma | AGREE (HEURISTIC) | Consistent with BARRIERS_INDEX and the waves 30–31 log entries. |
| 14 | Literature | Nothing external needed | Lemma T and Thm poly are the paper's own; T\* is the relaxation from review.md. All other claims are measurements. No external claim of novelty is made, beyond the three spectra, which are checked against the repo. |
| 15 | ROUTE TO PROOF: no | AGREE | — |

Hygiene: the scripts use relative repo paths only, nothing was committed, and memo.md is untouched (deepen.md says so; not
contradicted).

## Required edits (wording only)
1. Status/BARRIER bullet and TRIED_LOG "Why it stopped": change "T\* has slack Θ(p) at the centre" to "in the level-one
   LP (ρ ≈ 0.45) and on all available prime data T\* is far from tight at the centre (HEURISTIC; no proof of Θ(p) slack)".
2. EXACT label: "checked with two independent row builders (deepen tstar_cert.py; review_deepen_scripts/chk_cert.py)".
3. B2: "minimum number of clean points, minimised over t_4 within each (k,s) case". Note that single spectra force up to
   27 (9-36/79) or 17 (10-36/80) clean points, which is irrelevant to Cor T\*.
4. B1: state explicitly that the p = 17/19 local-search sets have so many bad lines that 0 clean points is uninformative.
5. TRIED_LOG untried variants: add "T-cut combined with the Thm poly Δ/P rows in one LP at the lower window end".

SURVIVES AS ROUTE TO PROOF: no — the Cor T\* cut for s ≡ p+1 was re-run with independent code and is inactive on all 213 open spectra at q = 17 and 19 (0 kills, ρ ≤ 0.76, about 0.45 at the centre). Its only gain is 3 new lower-end spectra from the paper's Lemma T, with certificates now checked by two implementations, and no case closes. Nothing known forces the aligned clean points that T\* would need at the centre: the q = 9 char-3 alignment is the only example.
