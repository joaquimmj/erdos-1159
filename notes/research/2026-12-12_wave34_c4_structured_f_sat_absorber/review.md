# Adversarial review — W34-c4_structured_f_sat_absorber

Reviewer, 2026-12-13. Budget: about 35 min, ≤ 1 core, nice 19. No repository file was edited except this one. The reviewer's own code is
in the session scratchpad, not in the repo: `rls.c` and `rls2.c` (an independent prime-field local search with
an optional size cap) and `chk.py`. Their outputs are quoted below.

## Summary verdict

- **GO** for logging this wave as a **KILL** of the hybrid YES route, with Proposition N and Lemma M as minor solid by-products, once
the required edits R1–R10 are applied.
- **NO-GO** for any reading of this wave as progress towards a proof.
- The mathematics checks out (Prop. N and Lemma M re-derived).
- Several data statements in the memo are wrong or overstated. The most important:
  - **R1.** The C = 5 sweep *was* run to p = 47, and the unrestricted baseline also fails there from p = 23.
  - **R2.** The claim "structured f beat random f by 20–30%" fails at p ≥ 41.
  - **R3.** The claim "random controls do not solve at p = 17–19" is false.
- One improvement: **R5**, Segre removes the q > 49 hypothesis.
- One new control strengthens the memo's own "wrong size class" reading:
  - An *unrestricted* search capped at |S| ≤ 2p+C+1 fails at p = 29 and 31, with violation counts similar to the hybrid.
  - So what kills the shape is its size, not the choice of f.

## Per-claim verdicts

| # | Claim | Verdict |
|---|---|---|
| 1 | SAT at 10 s times out at p = 17, including unrestricted; local search substituted | CONFIRMED (data files). The label "search rate, not SAT/UNSAT" is correct and must stay prominent. |
| 2 | All 7 LS solutions are valid | CONFIRMED by an independent re-check of every SOLVED record in `ls_sweep_sols.jsonl`: all loads in [1, C], the column constraint holds, and graph(f) ⊆ S. |
| 3 | C = 6: structured f solve only at p ≤ 19; every f fails from p = 23 | CONFIRMED as DATA, but the search is weak. Reviewer LS (`rls.c`, independent code): cube and D3 at p = 23 fail in 45 s × 2 seeds (best 1–2 violated lines), sq best 8–9; cube at p = 29 fails in 60 s (best 7). But cube at **p = 19 solves in < 0.01 s** with the reviewer's code, whereas the memo's single 5-s seed left v1. So "solves only at p ≤ 19" is right, and the memo's p = 19 row understates the structured f. |
| 4 | "Minimum violated lines ≈ 0.6p–0.75p" | WRONG as stated. Cube: 2/23 = 0.09p, 6/29 = 0.21p, … 30/47 = 0.64p. The ratio grows; it is not a constant fraction. Say instead "grows roughly by one per unit of p (cube: 2 → 30 from p = 23 to 47)". |
| 5 | Cubic-type f beat random f of the same cap by 20–30% at p = 23–41 | WRONG / overstated. Cube against rand3 (mean of the two fseeds): 43% fewer at 23 and 29, about 20% at 31 and 37, **8% at 41, 6% at 43, 0% at 47**; cube = rand4 = 22 at p = 41. At C = 5 (`ls_sweep.txt`) cube is no better than rand3 from p = 37 (29 vs 28, 35 vs 33–34, 38 vs 36, 41 vs 40). The advantage fades to zero. |
| 6 | "At p = 17–19 they solve while random controls do not" | FALSE. rand3 with fseed 2 **solved** at p = 19 (S0.06, 44 points; it is even one of the 7 g analysed in §4). |
| 7 | C = 5 "only partly run, stopped at p = 19" | FALSE (hygiene). `data/ls_sweep.txt` contains the full C = 5 sweep p = 17…47. In it the **unrestricted baseline also fails from p = 23** (v1, 14, 17, 25, 30, 32, 36 at p = 23…47). So at C = 5 the 5-s search does not tell the shapes apart, and "C = 5 is harder" cannot be read as evidence against the hybrid specifically. |
| 8 | Unrestricted sizes 2.5p–3.0p; hybrid at the lower edge of the window | Sizes CONFIRMED, except the upper end is 3.1p (97/31, 127/41). "Window" is a reading of what LS lands on, not a theorem: HEURISTIC. New reviewer control (`rls2.c`, unrestricted with \|S\| ≤ 2p+7): **p = 23 SOLVED (53 points); p = 29 FAIL best 8; p = 31 FAIL best 14**; \|S\| ≤ 49 at p = 23: FAIL best 4. These counts sit at the level of the hybrid with cube/D3 (6–8 at p = 29, 8–10 at p = 31). The crude size-cap move makes this HEURISTIC, but it supports "size class, not f" more directly than anything in the memo. |
| 9 | rand4 / rand5 controls | DUPLICATE. At p = 17 and 23, "rand5" is the identical function to rand4 (cap 4, same \|M_f\| and the same flip count 197 at p = 17), because min-conflicts stopped at cap 4. The controls are fewer than the table shows. |
| 10 | q = 9: x³ gives the 13-point Baer subplane, cap 4 | CONFIRMED. graph(x³) = F₃-span of (1,1), (ω,ω³), and det = ω³ − ω ≠ 0, so it is the affine part of a Baer subplane; loads {1: 78, 4: 13}. Classical (Baer subplanes block, with loads √q+1). Note: the *unrestricted* search failed (v1) at q = 9, C = 4, where this solution exists. This is further evidence that the LS is weak. |
| 11 | q = 27: x³ additive, loads {0,1,3}, closest to cap 4 | CONFIRMED (x³ − mx is F₃-linear with kernel of size 1 or 3). Characteristic-3 effect already in W25/W33: not new. |
| 12 | Proposition N (a) | CONFIRMED (re-derived): Σ_passants n_L ≤ ((q+1)/2)\|T\| + ((q−1)/2)\|I\|, so \|T\| ≥ (q−1)(q−C)/(q+1) and E ≤ q + C(q−1)/2. Incidence facts re-checked with independent code at q = 11, 13, 47 (internal/external classes (q±1)/2, each class of size q(q−1)/2). |
| 13 | Proposition N (b): C = 4 impossible for odd q ≥ 47 | CONFIRMED. Per-point capacities (C−3 on non-vertical secants, C−2 on tangents, partners off the vertical line) are correct. Σπ = Σ t_L(t_L−1) ≤ Σ n_L(n_L−1) ≤ C·E uses n_L ≥ 1, which the covering guarantees. Independent exact-rational recomputation gives threshold **47** (the asymptotic inequality is q² − 49q + 130 > 0). The argument is field-agnostic and shape-specific; the label SOLID is fine. |
| 14 | "for q > 49 every cap-2 f is the conic case, by Segre" | CORRECT BUT WEAKER THAN TRUE. graph(f) ∪ {(0:1:0)} is a (q+1)-arc for *every* cap-2 f: lines through (0:1:0) are the verticals (2 points) and ℓ∞ (1 point). By Segre's theorem (q odd) it is a conic. No q-arc completion and no q > 49 are needed. So Prop. N applies to **every** cap-2 f for **every** odd q, and "a cap-2 random control does not exist" holds for all odd q. |
| 15 | Proposition N (c): near "secant-triple system", about q²/6 secants | CONFIRMED in substance. The per-point statement is proved only for *internal* P. For external P the slack is about 11 + π(P) (two tangents of capacity C−2 = 3), so the q²/6 count is approximate and should be stated for both types. |
| 16 | Exact-once limit = Giulietti / Aguglia–Korchmáros | CONFIRMED with a precision. arXiv math/0607118 is Giulietti, *Line partitions of internal points to a conic in PG(2,q)*. Its theorem is about **line sets partitioning the internal points**; the memo's version (point sets meeting every passant exactly once) is its **dual under the conic polarity**. The three classes dualise to: chord minus Q (polar of an external point), tangent minus its point, and the Baer case. Say "dual of Giulietti's theorem". Note that ℓ∞ minus (0:1:0) is itself such a set (tangent minus point), which is consistent. "Stability version is OPEN": fair. |
| 17 | Analytic form of (c) | Derivation CONFIRMED: the discriminant of x² = m(x−x₀)+g is (m−2x₀)² + 4(g−x₀²). The Weil/AGY exclusion of bounded-degree g is HEURISTIC, as labelled. |
| 18 | Lemma M | CONFIRMED (re-derived; elementary, folklore-level, as the memo says). Numeric slip: the bound q(q−1)/a + 1 is **91.7** at p = 17 and **547.7** at p = 41 for a = 3. The memo quotes 90.7 and 546.7, i.e. without the "+1". \|M_f\| = 97 and 561 re-computed independently. |
| 19 | "Lemma M explains why cubics absorb best" | NOT SUPPORTED as SOLID; at best HEURISTIC. (i) At p = 17, pow4 (\|M_f\| = 109) solves while rand3 (\|M_f\| = 109) fails. (ii) The memo's own slack numbers rank rand3 (95, 302) **above** cube (79, 263), yet rand3 does worse. (iii) The edge vanishes at p ≥ 41 (#5). Lemma M is solid; the explanatory claim must be labelled HEURISTIC and softened. |
| 20 | Structure of g: generic degree, no affine/cubic relation | CONFIRMED as DATA (`analyze_g.txt`), with the memo's own caveat that p ≤ 19 cannot tell. |
| 21 | inv at p = 17: g(x) = c/x, c ∈ {7,5,8,8} on μ₄-cosets, torus-invariant | CONFIRMED by independent re-check: xy ∈ {7,5,8,8} on the cosets of {1,4,13,16}; the affine part is invariant under (x,y) ↦ (ζx, ζ⁻¹y), ζ ∈ μ₄; I = {±1, ±2, ±8} is closed under m ↦ ζ⁻²m = ±m. It is an instance of the torus-invariant families already searched (W1/W25 `torus:m`, W31-elliptic-pencil); not new. |
| 22 | Novelty and repeat check | Not a repeat, but a **sub-case of W33's two-graph shape** (W33: SAT at (7,4), (11,5), (13,5), (13,6); timeouts at (11,4), (17,5)). The natural control is the free two-graph (f and g both free), which the memo does not run. Reviewer run (`rls.c`, at most 2 free points per column): **p = 23 best 2, p = 29 best 8, p = 31 best 11, p = 37 best 17** (30 s each). That is the same level as fixed cubic f, so fixing f costs almost nothing, and the failure belongs to the two-graph shape and size class (W33's "Untried: two-graph at p = 17..23, C = 5, longer runs" is now partly answered, negatively, at C = 6). Proposition N: no prior version found in the repo; Lemma M: folklore. Novelty wording in §5 is acceptable once it says "dual of Giulietti". |
| 23 | No primality used | CONFIRMED. Prop. N, Lemma M and the counting slack are all characteristic-free; the data shows no prime-specific effect. |

## Do the steps compose?

- **YES side.** The chain is: fixed f → cover M_f with one g → local search fails from p = 23 → kill. It composes only as
  a heuristic kill.
  - The LS is too weak to be a non-existence argument. It misses the Baer subplane at q = 9 unrestricted. It misses a
    solution at p = 19 (cube) that independent code finds instantly. It fails unrestricted at C = 5 from p = 23.
  - The kill is still credible for a different reason: three different shapes at the same size all reach the same
    violation level. These are fixed f, free two-graph, and unrestricted with |S| ≤ 2p+7.
  - So the obstruction is the size class |S| ≈ 2p, not the choice of f.
- **NO side.** Proposition N is a theorem about a thin shape (a conic plus one point per column, at C = 4). It does
  not reach the window centre and does not use primality, as the memo says. Nothing composes towards NO.

## REQUIRED edits

- **R1** (§1 "C = 5" and the TRIED_LOG draft): replace "sweep stopped at p = 19" by the actual data, which runs p = 17…47 in
  `ls_sweep.txt`. State that at C = 5 the unrestricted baseline **also fails from p = 23**, so C = 5 does not discriminate.
  Fix the "Local search … p = 17, 19 at C = 5" parameter line.
- **R2** (§1 verdict, §5, TRIED_LOG): replace "≈ 20–30% fewer violations at p = 23–41" by the actual trend, which is
  43% → about 20% → 0% from p = 23 to 47, and say the edge disappears by p ≈ 41–47.
- **R3**: delete "at p = 17–19 they solve while the random controls do not". rand3 (fseed 2) solved at p = 19.
- **R4**: replace "≈ 0.6p–0.75p" by "grows by roughly 1 per unit of p from p = 23 (cube: 2 → 30)".
- **R5** (§0, §2, TRIED_LOG): use Segre directly. graph(f) ∪ {(0:1:0)} is a (q+1)-arc, so it is a conic for every cap-2 f and
  every odd q. Drop "q > 49". Prop. N then covers every cap-2 f.
- **R6** (§3): the bound values are 91.7 (p = 17) and 547.7 (p = 41), not 90.7 and 546.7. Relabel "why cubics absorb best" as
  HEURISTIC, and mention the counter-evidence: pow4 vs rand3 at 17, slack ordering, and the edge vanishing.
- **R7** (§2): cite math/0607118 correctly, as Giulietti, *Line partitions of internal points to a conic*. The point-set
  statement is its **dual**. State (c) for external points as well (slack about 11 + π(P)), or restrict the q²/6 claim.
- **R8** (§1 table): mark rand5 = rand4 at p = 17 and 23 (the same function). Add a footnote that the cube p = 19 "v1" is a
  1-seed artefact (independent LS solves instantly).
- **R9** (§1 "window" and §5): add the reviewer controls as the main evidence for the size-class reading. These are the
  unrestricted search with |S| ≤ 2p+7 (S at 23, v8 at 29, v14 at 31) and the free two-graph (v2/8/11/17 at 23/29/31/37).
  Label them HEURISTIC (crude size-cap move, 1 seed, 30 s).
- **R10** (TRIED_LOG draft): add "sub-case of W33 two-graph shape" to the method line. Replace "Untried: long SAT at p = 17,
  19 for cube/D3 at C = 5" with the stronger untried item that is still open: **exact SAT/DRAT for the size-capped
  unrestricted instance |S| ≤ 2p+C+1 at p = 29, C = 6**. This is the one experiment that would turn the size-class
  heuristic into data. Keep "two absorbers, cubic f (|S| ≈ 3p)" as an untried variant.

## Labels and hygiene

- The labels SOLID for Prop. N and Lemma M are correct.
- The DATA labels for the sweeps are correct.
- "explains" in §3 must become HEURISTIC (R6).
- No stray files besides `scripts/__pycache__/`; remove it before commit.
- Nothing was committed; nothing outside the directory was touched (confirmed by the lead's statement; not contradicted by
  anything seen).

SURVIVES AS ROUTE TO PROOF: no — the hybrid is killed at |S| ≈ 2p for every f, and independent controls show that this is the size class rather than the choice of f. Proposition N (now valid for every cap-2 f and every odd q ≥ 47) and Lemma M are correct but field-agnostic, shape-specific results that do not reach the window centre or use primality.
