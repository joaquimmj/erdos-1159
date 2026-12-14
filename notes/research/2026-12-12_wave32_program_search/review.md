# Adversarial review — W32-program-search

Scope: memo.md, scripts/, data/. Checks were run with independent code: our own field arithmetic for F_p, F_9, F_27, F_81 and F_243, our own construction of formula #6 and our own line-load checker. Budget: one core, nice 19.

## Independent checks run

1. **Witnesses.** All 9 data/wit_*.txt were re-checked with an independent numpy line counter that normalises projective coordinates. Each one blocks (0 missed lines) with the claimed cap: 10/11/13 at p = 127/211/499 for #0, #4 and #6. Sizes match the table. **Confirmed.**
2. **Formula #6** was rebuilt from its text: S = {1 − y² − 2xy² ∈ {g², g³, g⁴}} ∪ {(1:0:0), (0:1:0)}, with g the least primitive root by rep.

   | q | pure cap | missed fraction | memo |
   |---|---|---|---|
   | 9 | 5 | 0 | 5, 0 |
   | 27 | 7 | 0 | 7, 0 |
   | 31 | 7 | 0.040 | — |
   | 127 | 9 | 0.0181 | 9, 0.018 |
   | 211 | 9 | 0.0407 | 9, 0.041 |

   **Confirmed.**
3. **Score distribution.** The ga_s1{1,2,3}.jsonl files were deduplicated by formula text. That gives 16 379 distinct formulas, minimum fitness 33, and 1 % / 10 % / 50 % quantiles of 33 / 34 / 58. **Confirmed.**
4. **Extension to q = 81 and 243 (new).** Formula #6 is again a *pure* blocking set at both, with cap 7. Full table:

   | q | 9 | 27 | 81 | 243 | 29 | 31 | 101 | 127 | 211 |
   |---|---|---|---|---|---|---|---|---|---|
   | missed fraction | 0 | 0 | 0 | 0 | 0.064 | 0.040 | 0.019 | 0.018 | 0.041 |

   Each single curve misses about 1/3 of the lines in both regimes: 0.264, 0.309, 0.325, 0.331 at q = 3^r, and 0.32–0.33 at the primes.
   - At primes the three skew-line sets behave roughly independently (0.33³ ≈ 0.036).
   - In characteristic 3 they are **disjoint**.
   - At q = 243 (59 293 lines) the prime-level rate would predict about 2 000 missed lines, and 0 are observed.
5. **Hygiene.** No absolute paths and no tooling or assistant mentions in memo.md, scripts/ or data/*.log / *.txt.

## Per-claim verdicts

| claim | verdict |
|---|---|
| Lemma D (order-free bounded formulas are ring-definable with parameters, so AGY applies for char > p0) | **SURVIVES**, solid modulo the TRIED_LOG theorem W1-A01-defin and its uniformity in parameters. The memo cites a non-existent id "W1-def" (R1). |
| Proposition O (order filters do not escape AGY), labelled heuristic | **SURVIVES, but the label and the proof are wrong in the conservative direction.** A 3-line monotonicity argument proves it, with no Weil or Erdős–Turán input (R3). The Weil + Erdős–Turán sketch, and in particular its "Bohr-type, definable again" step, is unnecessary and unproved; remove it. |
| "Any grammar of bounded size is covered" / "not definable in (F_p,+,·) with order predicates of bounded complexity" | **OVERCLAIM.** It is covered only because every clause of *this* grammar contains a sparse ring atom, i.e. it lies in a bounded union of bounded-degree curves. Order-sparse atoms such as bands \|rep(y) − rep(f(x))\| < K, and mixed ring+order sets with no sparse ring atom, are not covered. That case is TRIED_LOG open item 22, W2-nondef, W3-bohr and the BARRIERS skew-product band row (R4). |
| Score distribution: formulas no better than random; order atoms no help | **SURVIVES** (data). Nit: the formula minimum is taken over 16 k formulas but the random minimum over only 3–5 seeds. That bias favours the formulas, so the conclusion is conservative. The 30 validated top entries are near-duplicates of #0, so the held-out comparison effectively covers 3 formulas. |
| Held-out repaired caps 10/11/13 vs random 10–12 vs known 7/8/9; 9 witnesses, no record | **SURVIVES** (independently verified). |
| "Stable 4–7 % missed fraction = AGY δ seen numerically" | **WEAKEN.** This holds for #0 and #4 only. #6 goes 0.018 → 0.047. Reading the numbers as "AGY δ" is a heuristic interpretation; the independence/Poisson product of single-curve rates explains them equally well (R6). |
| §3.4 item 3: #6 blocks at q = 9, 27 only because "the small fields are too small", so the search is "field-agnostic, as Lemma D predicts" | **REFUTED.** #6 blocks with 0 missed lines and cap ≤ 7 at q = 3^r for every r = 2..5 tested. At q = 27, 81 and 243 the prime-level rate predicts about 30, 250 and 2 000 missed lines; none occur. This is a characteristic-3 effect: the skew-line sets of the three curves are disjoint. Lemma D/AGY only applies for char > p0, so it predicts nothing about char 3. There is no conflict with AGY, and it is not a prime-using NO step: bounded-cap families in char 3 are known (Bruen–Fisher, c(PG(2,3^r)) = 4). But the formula search does see the characteristic (R2). |
| ROUTE TO PROOF: no | **Agreed.** |
| Novelty: "formula-search framing and Proposition O not found" | **REMOVE.** Proposition O is a short corollary of AGY / the bounded-union-of-curves barrier (BARRIERS row 33, W25). Searching program or formula space for extremal constructions is prior art (FunSearch: Romera-Paredes et al., Nature 2024, which treats cap sets). Either cite it or drop the framing claim (R5). |

## REQUIRED edits

- **R1.** Replace "W1-def" with **W1-A01-defin** everywhere (memo §2, §4, §3.4, ROUTE line, TRIED_LOG draft). Also cite W2-nondef and TRIED_LOG open item 22, "Mixed ring+order definable sets". State that this wave settles item 22 only for clauses that contain a sparse ring atom.
- **R2.** Rewrite §3.4 item 3, the Summary and the TRIED_LOG draft as follows. Formula #6 is a pure blocking set with caps 5, 7, 7, 7 and 0 missed lines at q = 9, 27, 81, 243 (checked for r ≤ 5). At every prime tested (29..499) it misses 2–6 % of lines. The cause is characteristic 3: the single-curve skew sets have density ≈ 1/3 each and are disjoint, not independent. This is consistent with AGY (whose hypothesis is char > p0), is a known kind of phenomenon (bounded-cap families in char 3, Bruen–Fisher), and gives no prime-using NO step. Delete "too small for δq² to show", "small primes 31..53 misses also small" (p = 31 misses 4 %) and "field-agnostic, as Lemma D predicts". Optional: record as data that this answers the W1-A01-defin untried variant ("are fixed-characteristic examples uniformly definable?"). A uniformly definable cap-7 family in char 3 is observed for r = 2..5; it is not proved for all r.
- **R3.** Replace the Proposition O sketch with the following proof, and relabel it "solid modulo W1-A01-defin (uniform in parameters)".
  - Every clause is contained in its sparse atom set, so S ⊂ D ∪ I, where D is the union of the atom sets: at most 4K curves of degree ≤ 3, ring-definable with parameter g. The filters are irrelevant.
  - Let D' be D minus its line components. Let B = S ∩ (line components). Then |B| ≤ C·#(line components), which is bounded.
  - T = D' ∪ B ∪ I is definable with boundedly many parameters. Its cap is at most 12K + |B| + |I|. It contains S, so it blocks whenever S does.
  - AGY then gives a contradiction for char > p0.

  Update the labels table, the ROUTE line and the TRIED_LOG draft, and delete the untried variant "degenerate case of Proposition O".
- **R4.** Narrow "any grammar of bounded size is covered", "YES family needs description size growing with p" and §3.4 item 4 to grammars in which each clause lies in a bounded union of bounded-degree curves. State explicitly that order-sparse (band / Bohr) atoms are outside this result.
- **R5.** Novelty: drop the claim about Proposition O; call it a corollary of AGY / BARRIERS row 33. For the formula-search framing, cite FunSearch (Romera-Paredes et al., Nature 2024) or drop the claim.
- **R6.** Label "missed fraction = AGY δ seen numerically" as a heuristic interpretation. Restrict "stable 4–7 %" to #0 and #4. For #6 give 0.018 → 0.047, and note that it matches the independence product ≈ 0.33³.

## GO / NO-GO for commit

**GO after R1–R6.** They are text edits. Data, scripts and witnesses are verified and need no changes.

SURVIVES AS ROUTE TO PROOF: no — bounded formulas whose clauses lie on boundedly many bounded-degree curves are excluded by AGY through a simple containment argument (which upgrades Proposition O to solid), and the data sit at the random level. The one non-random signal, formula #6 blocking with cap ≤ 7 at q = 3^r for r = 2..5, is a characteristic-3 effect, not a prime-using NO step.
