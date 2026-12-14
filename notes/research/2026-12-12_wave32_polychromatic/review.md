# Adversarial review — W32-polychromatic

Scope: memo.md, scripts/, data files in this directory. Checks: proofs re-derived by hand, literature IDs checked on arXiv, witnesses re-checked with my own load-checking code, an independent Singer-group construction (own GF(p³) code, mod-N difference sets), and independent CP-SAT runs on my own PG(2,q) incidence. Overlap checked against BARRIERS_INDEX.md and TRIED_LOG.md. Compute: about 18 CPU-minutes on 1 core at nice 19.

## Per-claim verdicts

| Claim | Verdict | Notes |
|---|---|---|
| Reference correction (1106.0731 is wrong; BPRS = 1009.6144) | CONFIRMED | arXiv abstract pages: 1009.6144 is "Cover-Decomposition and Polychromatic Numbers"; 1106.0731 is "Pistons modeled by potentials". |
| R1 (discrepancy form) | CONFIRMED, trivial | 1 ≤ x ≤ C ⟺ \|x − (C+1)/2\| ≤ (C−1)/2. **Repeat** of the W26-meta-spencer discrepancy reformulation; cite it. |
| R2 (pencil cover form) | CONFIRMED, trivial | Self-duality. |
| R3(a) | CONFIRMED | max load ≥ (q+1)/k by averaging over the k classes on a line. |
| R3(b) | CONFIRMED, with a missing hypothesis | Needs S to be blocking (cap(S) has to mean the cap of a blocking set). Orbits Hgx = g(Hx) since G is abelian. Add "S blocking". |
| R3(c), cpart(9) = 4 | CONFIRMED | The Baer witness (singer_part_q9_d13_k7_C4.json) was re-checked: a partition into 7 classes, each with loads in [1,4]. |
| R4 | CONFIRMED, trivial | |
| Prop. 2 (pc ≥ (q+1)/(ln(q+1)+O(ln ln q))) | CONFIRMED but **weak / misleading by omission** | pc(points, lines) = cd(lines, pencils), with δ = R = q+1; correct. For PG(2,q), however, a linear lower bound is already logged (W30-lit-typeset item (3): BMPS06 gives pc ≥ (1/3 − o(1))p). Prop. 2 is only an all-planes statement and should say so. |
| Prop. 3 (random partition, cap O(log q)) | CONFIRMED | The Chernoff bound with 1+δ = e² gives e^{−(e²+1)m}; the union bound over < q³ pairs works. Nit: the phrase "no LLL is needed because all lines intersect anyway" is a non-sequitur. The union bound alone suffices; drop the reason. |
| Theorem 1(a)–(c) | CONFIRMED (proof correct) / **NOT NEW in the repo** | Re-derived: at most one class contains a line (two lines meet). The other classes then avoid that line, so they are affine blocking sets (≥ 2q−1 by Jamison / Brouwer–Schrijver in AG(2,q); in a general plane Bruen's bound applies). The pc_bounds.txt numbers were recomputed: q = 7 → 4, q = 9 prime form → 6 < 7, q = 27 prime form → 18. **But** TRIED_LOG W30-lit-typeset item (3) already records "in PG(2,p) at most 2(p²+p+1)/(3(p+1)) disjoint blocking sets (Blokhuis), against Q²−Q+1 Baer classes", together with the prime-vs-square contrast. The memo's new content is only the line-containing case (Jamison), which makes the bound rigorous, and the exact value at q = 7. The phrase "not found in the literature read, probably folklore" must be replaced by a citation of W30 item (3). |
| "pc ~ 2p/3 is attained" (heuristic) | OK as heuristic | Mention the known lower bound (1/3 − o(1))p (BMPS06, via W30). |
| Prop. 5 (parametric blindness) | CONFIRMED, **repeat** | Same content as BARRIERS_INDEX row 29 ("any field-agnostic argument is capped by c(PG(2,3^r)) = 4") and W26-meta-spencer. Fine as a recap; label it as such. |
| Prop. 6(a) | CONFIRMED | Σ(x_L − t)² = s(q+s) − 2ts(q+1) + t²N. With loads in {1,2,3}: s² − (3q+4)s + 3N ≤ 0 has discriminant −3q² + 12q + 4 < 0 for q ≥ 5, so c ≥ 4 for q ≥ 5. Repeat of BARRIERS row 29. |
| Prop. 6(b) (determinant / volume) | PLAUSIBLE, **mislabelled** | "No volume argument applies because the rounding problem at one point has no covering structure" is an informal judgement, not a proof. Label it heuristic. |
| Prop. 6(c) (LP vacuous) | CONFIRMED | x = 1/(q+1)·1 is feasible. Higher levels: BARRIERS row 15 (Tarski–Seidenberg). |
| Prop. 6(d) | CONFIRMED | AᵀA = qI+J gives Σχ(L)² = qN + (Σχ)² ≥ qN. |
| Prop. 7 items (1)–(4) | CONFIRMED item by item | For (2), Ball's (t+½)(p+1) bound for t < p/2 holds because 2tp > (t+½)(p+1) for p > 3. |
| Prop. 7 "Hence a contradiction can only come from T …" | **HEURISTIC, mislabelled as solid** | The summary says "(Prop. 7, solid)". The concluding sentence quantifies over "every object the methods can build", which is not a closed list. §5 already separates (1)–(4); make the summary match. |
| (I_C) equivalent to the conclusion for t = 1 | CONFIRMED (trivial); "only input" heuristic, correctly labelled | |
| Data: c, pc, cpart, q = 2..9 | CONFIRMED where checkable, with one stale file | pc for q = 2, 3, 4, 5, 7 follows from Theorem 1 plus witnesses, so the solver INFEASIBLE verdicts are not needed (the memo says "solver-exact"; it can say "proved"). I independently confirmed: cpart(5) = 4 (my CP-SAT: k = 3, cap 4 OPTIMAL; k = 2 INFEASIBLE). cpart(7) = 4 via the 3 cosets of the order-19 Singer subgroup (own difference-set construction mod 57: every coset has loads in [1,4]), and the d3_k4 file checked (4 classes, loads [1,4]). **poly_q7.json says "cpart": 5** (cap-4 k = 3, 4 UNKNOWN), which contradicts the memo's cpart(7) = 4. The file is stale relative to the Singer witness; annotate it. The pc and cpart colourings for q = 2..8 are not saved (only their sizes), so "feasible colourings checked independently" cannot be reproduced from the directory. |
| q = 8 cap-4 partition undecided | CONFIRMED undecided | My independent CP-SAT runs (own GF(8) with x³+x+1, 1 worker, 150 s each) for k = 3, 4, 5 classes with cap 4 all returned UNKNOWN. Not evidence either way. |
| q = 27 UNKNOWN runs | OK, correctly labelled not-evidence | |

## Additional independent data (for the untried-variants line)

Singer-subgroup coset partitions (own construction): at p = 11, the 7 cosets of the order-19 subgroup are **not blocking** (min load 0, max 3). At p = 13, the 3 cosets of the order-61 subgroup have loads in [3,7], so cpart(13) ≤ 7 by this route. The memo's untried variant "p = 11, 13 Singer subgroups" is thus partly answered: no information at 11, and only the weak bound cap 7 at 13.

## Literature / overlap / novelty

- Theorem 1(b)/(c) and the prime-vs-square contrast in pc are already in TRIED_LOG (W30-lit-typeset (3)). The pc_C / k_C(q) computation is exactly the W30 untried variant "k_C(q) = max number of disjoint (1..C)-sets at q = 7, 8, 9, 11, 13". Credit it, and mark that variant as done for q = 7, 8, 9.
- R1, Prop. 5 and Prop. 6 repeat W26-meta-spencer and BARRIERS rows 15 and 29. New relative to the repo: the BPRS statements (correct ID), the Jamison line-case refinement, pc(7) = 4 exact, cpart data, R3(b), and Prop. 7's scale-mismatch list.
- Hygiene: no absolute paths, no tooling mentions in memo.md or the scripts. OK.

## REQUIRED edits

- E1. Replace "not found in the literature read, probably folklore" for Theorem 1 with: "the Blokhuis count is already in TRIED_LOG W30-lit-typeset (3); new here: the line-containing case (Jamison) and pc(PG(2,7)) = 4". Update the TRIED_LOG draft's Outcome to match.
- E2. Prop. 2: add that for PG(2,q) a linear lower bound pc ≥ (1/3 − o(1))p is known (BMPS06, via W30). Prop. 2 is an all-planes statement only.
- E3. Summary bullet (ii): change "(Prop. 7, solid)" to "(Prop. 7 (1)–(4) solid; the 'only from such a T' conclusion heuristic)". Relabel Prop. 6(b) as heuristic. Fix §5 accordingly.
- E4. Mark R1, Prop. 5 and Prop. 6(a)/(c) as recaps of W26-meta-spencer and BARRIERS rows 15 and 29, in the memo and in the TRIED_LOG draft.
- E5. R3(b): add the hypothesis "S blocking".
- E6. Data: annotate that poly_q7.json "cpart": 5 is superseded by the Singer witness (cpart(7) = 4). Either save the pc/cpart colourings for q = 2..8 or drop "feasible colourings checked independently". Say that pc for q ≤ 7 is proved (Theorem 1 + witness), not just solver-exact.
- E7. TRIED_LOG draft: credit the W30 untried variant k_C(q) as done for q = 7, 8, 9. Replace the "p = 11, 13 Singer subgroups" untried variant with this review's result: at p = 11 the cosets are not blocking; at p = 13 they give cap 7.
- Nit: Prop. 3, drop the "all lines intersect" justification.

## GO / NO-GO for commit

GO after E1–E7 (all are wording or bookkeeping edits; no mathematical error was found in any claimed proof).

SURVIVES AS ROUTE TO PROOF: no — the toolbox is parameter-blind existence (c = O(log q)) and repeats W26 and BARRIERS row 29 on the lower-bound side; the only prime-sensitive fact (Blokhuis count of disjoint blocking sets, already in W30) acts at |S| ≈ 1.5p, and the needed input (I_C) is the conclusion itself.
