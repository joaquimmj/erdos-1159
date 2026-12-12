# Adversarial review of W28-p1-mod3stab (mod-r load stability, P1)

Date: 2026-12-12. Scope: memo.md, scripts/, data/. Checked against BARRIERS_INDEX.md, TRIED_LOG.md and the wave 1, 3, 16, 17 and 25 memos. Compute: about 4 CPU-minutes, one core, nice 19.

Independent checks (own code, written separately from the memo's scripts; not committed):
- PG(2,p) for p = 5, 7, 11. Ranks of A mod r for r = 2, 3, 5, 7. I1 and Prop 1 on 900 random point sets. Rédei inequality (I2) on 12 649 (blocking set, P0) pairs from random greedy blocking sets.
- PG(2,9) over GF(9), built from scratch: Baer subplane and Hermitian unital.
- Simulated annealing at p = 13, objective Σg. 6 runs of 2·10^7 steps.
- Simulated annealing at p = 13, objective E, restricted to sets that are not line-like (max load ≤ 4, 7, 10). 9 runs.
- Sympy check of the s = 2p standard-equation solution and of f(s).
- PG16_c4 re-checked with the wave-25 checker, which rebuilds the plane and the axioms.
- Full rerun of load_patterns.py and summarize.py.

## Per-claim verdicts

| Claim | Verdict | Notes |
|---|---|---|
| Prop 1, identity q·1_S = Aᵀy − s, det(A)² = (q+1)²q^{N−1}, rank N−1 mod r when r ∣ q+1 | **CONFIRMED** | 0 failures on random sets. Ranks mod r: p = 5 (r = 2, 3) 30/31; p = 7 (r = 2) 56/57; p = 11 (r = 2, 3) 132/133. Full rank otherwise. |
| Prop 1, "adds one congruence Σe ≡ −c, weaker than W14-M3" | **REFUTED (in substance)** | Σe = Σy − cN = s(q+1) − cN ≡ −c (mod r), because N ≡ 1 when r ∣ q+1. The congruence is implied by the first standard equation and adds nothing. |
| Prop 1, "loads mod r determine S" | CONFIRMED with a gap | True when r ∤ q+1. When r ∣ q+1 the two W-values are s and s−1 mod r, and s mod r is not determined by y mod r. The memo should say "given s mod r". |
| Prop 1, novelty "general-r form not found in the repo" | **REFUTED** | It follows from the Smith normal form of A: W12-radon P3 (lattice exponent p(p+1)); W26 lattice Λ = A·Z^N = {y : y mod p ∈ C_p, (p+1) ∣ Σy}; W13-galois Th. 1. It is also classical (Black–List). |
| I1, E(S) = f(s) + Σg, the values of g, g ≥ 0, g = 0 exactly on {1,..,4} | **CONFIRMED** | Checked on 900 random sets. f(s) is the W1-A03-T1 identity 8D = 24q+9 − (2s−4q−5)² (checked with sympy). I1 belongs to the moment-penalty family of W3-supersat4 T1/T4 (Kt0 = Φ_K + Σ(i−1)(K−i)t_i). Neither is cited. |
| I1 addendum (new, found in review) | CONFIRMED | g(y) ≡ 0 (mod 3) for every y, so Σg ∈ 3Z and E(S) ≡ f(s) (mod 3). Hence slack K = 1, 2 is equivalent to K = 0, and the near-miss costs 12 and 15 are 3·4 and 3·5. The memo should say this. |
| I1(b), "Σg ≤ K is the e_4-type quantity of W1-A13/W2-eK" | **overstated** | e_4 counts external lines under a hard cap of 4. Σg is a soft cost that also charges overloaded lines. They agree (Σg = 3t0) only on sets with max load ≤ 4, so min Σg ≤ 3·(min t0 at max load ≤ 4). "Related", not "the same". |
| I1(c), K = 0 ⇔ c(PG(2,p)) ≥ 5 | **CONFIRMED** | |
| Cor 1, "E ≤ f(s) + K impossible for p ≥ 13" is false for every constant K ≥ 12 | **CONFIRMED** | Repo near-misses: Σg = 12 and 15. Own annealing at p = 13 found two further, different sets with Σg = 12: loads {0:2, 1:87, 2:25, 3:23, 4:44, 5:2} at s = 28, and {0:3, …, 5:1} at s = 29. The floor in all 6 runs was 12. |
| Cor 1, "a proof would have to be exact at the scale of single lines" / "robust forms are false at p = 13" | **overstated** | Only constant K ≥ 12 is refuted. K ∈ {3, 6, 9}, and K(p) with K(13) < 12 that grows with p, are not refuted. More important, the logged item (TRIED_LOG untried #11 and W16-nearcube: "except on ≤ 3p lines") is an **absolute** threshold, E ≤ c·p, not f(s) + K. Under that form the p = 13 near-misses have E = 52 and 55, both above (24p+9)/8 = 40.1. Own annealing found min E = 51 at p = 13 over sets that are not line-like, so the absolute form is not refuted there. It does imply A03 and is false at q = 7, 8, 11, 16, so it still needs primality, and the route verdict stands. The memo must separate the two forms. |
| Prop 2, f(2p+δ) = 3p − 2 + (5δ−δ²)/2 | **CONFIRMED** | |
| Prop 2, "across the window ½√(16p+17) D has size between about 3(p+1)/2 at the ends and 3p+1" | **REFUTED** | At the ends of that window f = p − 1 exactly. That is how W1-A03-T1 (D ≥ q−1) defines the window. The lower bound 3(p+1)/2 is W1-A05 Thm 2, and it holds in case (A) only. |
| Prop 2, conclusion (SW/Blokhuis trims only the window ends; no structure theory for dual blocking sets of size 1.5p–3p) | CONFIRMED, **duplicate** | This is the W1-A05 memo's own conclusion ("isolated obstruction: no structure theory for dual blocking sets of PG(2,p) with size between 1.5p and 3p") together with Prop V. The memo should say "restates W1-A05", not present it as "the precise break point". |
| Prop 3 (field-agnostic within q mod 3; needs an ingredient false in PG(2,16)) | CONFIRMED, **duplicate** | PG16_c4 re-checked: loads {1:117, 2:39, 4:117}, E = f = 39. PG(2,9) Baer subplane and unital, own code: E = f = Σg = 0, W constant mod 3. The statement already appears in W3-supersat4 O1 ("c = 4 at every PG(2,3^r), q = 8 and 16 … a stability proof must use primality, not just 3 ∤ q") and in the W1-A03 memo §2. The q ≡ 2 (mod 3) list omits q = 8 (Béres–Illés 1993, 18 points, PRIOR_ART.md). |
| Prop 3, "mod 3 does escape the 3^r obstruction" | needs rewording | At q = 9 the cap-4 sets satisfy the mod-3 condition perfectly (E = 0). Mod 3 is not available there only because Prop 1 needs 3 ∤ q. Say "a P1 proof must use 3 ∤ q (Lemma 0); this removes q = 3^r but not q = 8, 16". |
| I2, Σ_{L∌P0}(y_L−2)_+ = p(d−p) + t1′(P0) | **CONFIRMED** | Algebra re-derived. The inequality Σ ≤ d(d−1) held on all 12 649 random pairs, with equality at p = 5, s = 9 and p = 7, s = 12. |
| I2, s = 2p values t1 = (2p²−4p+8+t3)/3, t4 = ((p−1)²−t3)/3, bound p²−2p+2, ratio → 2/3 | **CONFIRMED** | Checked with sympy. |
| I2, novelty "closed form not found in the repo" | **REFUTED / overstated** | W17-abc P5 already gives the closed-form count over all p fibres, (2/3)(pd − E) ≤ d² − d, i.e. s ≥ 5p/3, and calls it "the same 2/3 barrier W16 found". The W16 memo also has (I2) 4t1 − 2(t3+t4) = s² − (6q+7)s + 10N. The t1′ formulation may be a new phrasing only. |
| I2, hypotheses | gap | The step Σ_m ord_m Disc ≤ d(d−1) needs Disc_T G ≢ 0, i.e. G squarefree. Lemma Δ / W17 also need e ≤ p−2 and minimality in places. The memo should state the hypothesis or cite where it is proved. |
| D1 table (caps 4–9; Θ(p²) exceptions; ρ 0.21–0.38; φ3 0.25–0.62) | **CONFIRMED** (as data) | The rerun reproduces every row for the memo's 553 files. The bound #{y ∉ {1,C}} ≥ 4Q_C/(C−1)² was re-derived. |
| D1, "475 distinct" | minor | summarize.py deduplicates on (p, s, off, ex3/p), an invariant key, not on set equality. Say "475 invariant-distinct". |
| D1, "ρ matches random sets, as I2 predicts" | loose | The random baseline sets are mostly not blocking, and for those the I2 closed form does not hold (it uses min load ≥ 1). Keep this as an empirical comparison only. |
| Reproducibility of run.sh | **FAILS as written** | `find` is not pinned. Rerun today: 556 rows, 483 unique, 7 non-blocking. It now picks up wave28_p2_pplus1/witnesses/p7_B4.txt (counted as a C = 7 set at p = 7), p11_B4 and p19_B5. The random-baseline RNG stream shifts too (C = 4 rand_rho becomes 0.32–0.58). |
| Compute statements | inconsistent | run.sh says "about 1 CPU-minute", memo §4 says "under 2", the lead summary says "about 3". The measured load_patterns step is 52 s. |
| Untried leads | partly not new | (1) A lower bound on min Σg is already logged: W2-eK "structured-class proof of e_4 ≥ cq²", the W3-supersat4 T5 requirement β4 ≥ p^{2−o(1)}, and the concurrent W28-p4 violfloor. (3) c(PG(2,4^k)) follows from W3-supersat4 O1. (2) has not been tried before. |
| Hygiene | **CONFIRMED clean** | No absolute paths in memo, scripts or data. No out-of-scope mentions. Labels are present. Cor 1 carries both "[SOLID, REFUTED]"; use "[SOLID] (refutes robust P1)". |

## REQUIRED edits

1. **Prop 1, r ∣ q+1:** replace "adds one congruence Σe ≡ −c, weaker than W14-tangents-M3" with "the extra congruence Σe ≡ −c is implied by Σy = s(q+1), so it adds nothing". Add "given s mod r" to "loads mod r determine S".
2. **Prop 1, novelty:** delete "the general-r form was not found in the repo". Cite the SNF of A (W12-radon P3; W26 lattice Λ; W13-galois Th. 1; Black–List).
3. **I1:** cite W1-A03-T1 (8D = 24q+9 − (2s−4q−5)²) for f(s) and W3-supersat4 T1/T4 for the moment-penalty form. Add the observation g ≡ 0 (mod 3), so Σg ∈ 3Z, E ≡ f(s) (mod 3), and K ∈ {1, 2} is equivalent to K = 0. In I1(b), replace "is the e_4-type quantity" with "is related to e_4 (they coincide, as Σg = 3t0, on sets with max load ≤ 4)".
4. **Cor 1:** restrict the claim to the relative form with constant K ≥ 12. Delete "a proof would have to be exact at the scale of single lines". Add a paragraph on the absolute form E ≤ c·p, which is the form logged in TRIED_LOG untried #11 and W16-nearcube:
   - it is not refuted at p = 13 (near-misses have E = 52, 55 > 40; review annealing gives min E = 51 over sets that are not line-like);
   - it implies A03 and is false at q = 7, 8, 11, 16;
   - so it is a strengthening of A03, not an intermediate step.
5. **Prop 2:** correct the window-end sentence. At |s − (2p+5/2)| = ½√(16p+17), f = p − 1. The 3(p+1)/2 lower bound is W1-A05 Thm 2, in case (A) only. State that the conclusion restates the W1-A05 memo (no structure theory for dual blocking sets of size 1.5p–3p).
6. **Prop 3:**
   - cite W3-supersat4 O1 and the W1-A03 memo §2 as prior statements of the same conclusion;
   - add q = 8 (Béres–Illés 1993) to the q ≡ 2 list;
   - reword "mod 3 does escape the 3^r obstruction" as in the table;
   - PG16_c4 has now been re-checked (this review), so "not rechecked here" can point to this review.
7. **I2:**
   - replace "The closed form was not found in the repo" with "cf. W17-abc P5 (closed-form RH count (2/3)(pd−E) ≤ d²−d) and the W16 identity 4t1 − 2(t3+t4) = …; the t1′ form is a restatement";
   - state the hypothesis Disc_T G ≢ 0, or cite paper.tex Lemma Δ with its hypotheses, for the inequality Σ ≤ d(d−1).
8. **D1:**
   - write "475 invariant-distinct";
   - drop "as I2 predicts" for the random baseline, or restrict the baseline to blocking random sets.
9. **run.sh:** pin the input list, for example a committed data/inputs.txt with the 553 paths, so that later witness directories (wave28_p2 B-sets) do not change the table. Seed the random baseline per file, not per stream.
10. **Compute:** make run.sh, memo §4, the lead summary and the TRIED_LOG draft agree.
11. **TRIED_LOG draft:**
    - mark Prop 2 and Prop 3 as restatements of W1-A05 and W3-supersat4 O1;
    - change "robust P1 (slack K ≥ 12) false" to "relative-slack P1 with constant K ≥ 12 false; absolute form E ≤ cp not refuted at p = 13 but stronger than A03";
    - cross-reference untried lead 1 to W2-eK, W3-supersat4 T5 and W28-p4.

## Overall

The mathematics is correct. Prop 1, I1, I2 and the Prop 2 formula were re-derived and checked independently. The data reproduce. Most of the content restates known repo results: W1-A03-T1, W1-A05, W3-supersat4 O1, W17-abc P5 and the SNF results. Two novelty claims are wrong ("general-r form not found in the repo"; "closed form of I2 not found in the repo"). One numerical statement in Prop 2 is wrong (the window-end size of D). Cor 1 refutes only the relative-slack form, not the absolute "≤ cp exceptional lines" form that the logged untried item asks for. That form is not refuted at p = 13, but it is strictly stronger than A03 and false in PG(2,7), PG(2,8), PG(2,11) and PG(2,16). So it gives no intermediate step either, and the negative route verdict stands.

SURVIVES AS ROUTE TO PROOF: no
