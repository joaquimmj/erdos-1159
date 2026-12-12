# Review of W29-pg64cap4: cap-4 blocking sets in PG(2,64)

Reviewer run: 2026-12-12. Compute: 1 core at nice 19, about 4 CPU minutes, plus one aborted 5-minute sanity run.
Scope: memo.md, scripts/, data/, SHA256SUMS. I checked these against TRIED_LOG (W25-nondesarguesian, W28-p1-mod3stab) and BARRIERS_INDEX.
I recomputed independently: my own GF(2^18) with a different primitive polynomial (x^18+x^5+x^2+x+1), my own trace difference set, and my own search code (C exhaustive DFS and pysat CaDiCaL). The reviewer methods are described in the appendix, because the reviewer code is not stored in the repository.

## Verdict summary

The lead is **sound as data**. I found no overclaim about c(PG(2,64)), and the ROUTE TO PROOF: no line is correct.
The main open case of the lead, the **order-19 Singer translations (219 orbits)**, is now **CLOSED NEGATIVE** by two independent reviewer methods. The memo must be updated to say so.
There are a few label and typo errors that must be fixed before commit.

## Per-claim verdicts

| # | Claim | Verdict |
|---|---|---|
| 1 | Window 111 ≤ \|S\| ≤ 150 from Σ(y−1)(y−4) ≤ 0, i.e. s² − 261s + 16644 ≤ 0 | **CONFIRMED.** The roots are (261 ± √1545)/2 = 110.85 and 150.15. The q = 16 analogue s² − 69s + 1092 ≤ 0 gives 25..44 ✓. |
| 2 | Singer model: D is a planar difference set, 2D = D, and the normaliser is Z_4161 ⋊ Z_18 | **CONFIRMED.** I rebuilt D with a different polynomial and it is planar. ord_4161(2) = 18 (2^18 − 1 = 63·4161). |
| 3 | The subgroup enumeration ⟨x+m, 2^t x + a⟩ with a mod gcd(μ−1, m) covers every subgroup up to translation-conjugacy | **CONFIRMED** (argument). Conjugating by x+c changes a by c(1−μ). Lifts whose powers leave mZ generate a larger group that is already in the list (e.g. m = 219, t = 9, a = 1 gives 2 orbits). |
| 4 | Counts 352 / 124 / 109 INFEASIBLE / 9 UNKNOWN / 6 skipped | **CONFIRMED** from data/singer_models_pass1.jsonl and pass2. SHA256SUMS: all 17 entries OK. |
| 5 | 109/109 INFEASIBLE re-solved UNSAT by pysat CaDiCaL (no window) | **CONFIRMED as recorded** (control_crosscheck.out). It uses the same D, and no DRAT was produced, so the label stays [SOLVER]. |
| 6 | Spectra: 57-coset {0:2052, 1:513, 2:1596}; 73-coset {1:4088, 9:73} | **CONFIRMED** with my own D. The memo also calls the 57-arc "complete". The memo does not recompute this, so I did: every off-arc point lies on 24 or 28 secants ✓. The attribution (Kestenband 1981; Fisher–Hirschfeld–Thas 1986) is classical. arXiv 1705.10940 ("Planar arcs") confirms that (q−√q+1)-arcs not contained in a conic exist. I did not re-read the original sources. |
| 7 | "Pairs of 57-arcs never block" | **CONFIRMED and upgraded to SOLID (exhaustive direct count).** I checked all C(73,2) = 2628 pairs of order-57 cosets against all 4161 lines. None blocks, and every pair leaves at least **912** external lines. |
| 8 | "Counting … against the 2052 external lines of the first is tight (57·36 = 2052) [SOLID, elementary]" | **IMPRECISE.** The bound "at most 36 external lines per off-arc point" is not proved in the memo. Computed: off-arc points lie on 32 or 36 external lines of the arc. The sentence only shows that counting does *not* exclude pairs. It should not carry a SOLID label as an argument (see R3). |
| 9 | Pairs of Baer subplanes excluded by the 9-point Baer lines | **CONFIRMED** (trivial). |
| 10 | Unions of cosets of the subgroups of order 219, 1387, 4161 are excluded | **CONFIRMED but trivial.** A single coset has more than 150 points, so the window excludes these without any solver. Order 73 is excluded by claim 9. Say so (R5). |
| 11 | **Order-19 translations alone: UNKNOWN** | **NOW RESOLVED NEGATIVE (reviewer).** This is the model ⟨x+219⟩: 219 cosets, each a 19-arc, a subset of a 57-arc, with spectrum {0:3097, 1:893, 2:171}. The problem reduces to the cyclic problem on Z_219: find X with load(j) = Σ_{c∈X} A[(c−j) mod 219] ∈ [1,4] for all j, where A = residue histogram of D mod 219 (support 56, nine 2's). Translations fix 0 ∈ X. **(a)** Exhaustive C DFS (branch on the uncovered line with the fewest admissible cosets, forbid earlier siblings, prune on load ≤ 4): **0 solutions, 15083 nodes, 5.6 s**. The node count is the same for \|X\| = 6 and \|X\| = 7. The tree dies on the load/coverage pruning alone, so no union of order-19 cosets of *any* size is a cap-4 blocking set. Positive control: the same program on PG(2,16) with order-13 cosets (Z_21) finds exactly X = {0,7,14}, the order-39 coset. **(b)** Independent pysat CaDiCaL 1.5.3 encoding: clause ≥1 plus seqcounter ≤4, x_0 = 1, no window. Result **UNSAT in 25.5 s**. Status: exhaustive computation plus a solver verdict, both independent of the author's code. No DRAT was produced. |
| 12 | Family 2 counts (conic 25/6/6, torus 64/0/0, Baer 8/1/0, unitary 6/0/2) | **CONFIRMED** from the jsonl. The memo has 62 distinct torus partitions plus 2 of order 21 = 64. The lead summary's "all 63 groups … plus 2" counts 63 groups for 62 partitions (k = 32 is a DUPLICATE_PARTITION). |
| 13 | Torus: "all 63 cyclic groups diag(ζ, ζ^k, 1)" | **CONFIRMED up to conjugacy.** Every cyclic subgroup of order 63 of the torus has a generator with a unit exponent difference, by pigeonhole mod 3 and mod 7, so a coordinate permutation and a change of generator bring it to this form. Add the sentence (R6). |
| 14 | Conic family list: "E4·C7, E8·C3" | **MISLABELLED.** sym2(z^9) (order 7) does not normalise E4 = GF(4), and sym2(z^21) does not normalise E8 = GF(8). The groups generated are **E64 ⋊ C7** (21 orbits, the same partition as E16+C7 and E32+C7) and **E64 ⋊ C3** (45 orbits, the same as E16+C3 and E32+C3). The verdicts stand, but they refer to these larger groups (R2). |
| 15 | Orbit/line-orbit construction in groups64.py (line images via the cross product of two image points, semilinear action) and the moment constraints | **CONFIRMED** by reading the code. The moment identities hold for every point set, so they are sound redundant constraints. |
| 16 | Two hyperovals never form a blocking set (≤ 16·66 = 1056 < 2016) | **CONFIRMED.** An off-O₁ point lies on 32 external lines of O₁. External lines of O₁ meet O₂ in 0 or 2 points. |
| 17 | c(PG(2,64)) ∈ {4,5}, with the upper bound from PG64_c5 | **CONFIRMED by reference.** W25 check_witness.out records 129 points, min 1, max 5, OK, and the W25 review confirmed 21/21 witnesses. I did not recount it myself; it is prior reviewed work. |
| 18 | Table typo "⟨x+19, 2^9x⟩ (146 orbits, 59 s)" | **WRONG.** The data record is m = 219, t = 9: ⟨x+219, 512x⟩ (order 38). §2 elsewhere has it right (R1). |
| 19 | PG(2,16) "225/225 semilinear groups of order 4" | **CONFIRMED** against the W25 memo and review (225 PG16, 45 Hall16). |
| 20 | Heuristic toward c(PG(2,64)) = 5 | **Correctly labelled HEURISTIC.** It is marginally stronger now that the order-19 case is closed, but the small-group region (order ≤ 9) is still untouched, and that is where q = 16 has cap-4 sets. |
| 21 | ROUTE TO PROOF: no; no barrier for W28 Prop 3 | **AGREE.** |
| 22 | Novelty / literature | The wording is appropriately modest. Illés–Pisinger is still unread (consistent with W25-lit). I made no "new" claim. |

Hygiene: SHA256SUMS verifies. There is no stray __pycache__ or pkl. groups64_conic_torus.log has the same byte size as the .jsonl but is a dict-format duplicate; keeping it is harmless (optional removal). TRIED_LOG and BARRIERS_INDEX do not yet mention W29-pg64cap4, which is expected before commit.

## REQUIRED edits (memo.md and TRIED_LOG draft)

- **R1.** §2 table, INFEASIBLE row: change "⟨x+19, 2^9x⟩ (146 orbits, 59 s)" to "⟨x+219, 512x⟩ (order 38, 146 orbits, 59 s)".
- **R2.** §3 conic list and the TRIED_LOG draft: replace "E4·C7, E8·C3" by "E64⋊C7 and E64⋊C3 (the generators named E4+C7 / E8+C3 generate the full translation group)". The count of 25 distinct partitions is unchanged.
- **R3.** §2 "Consequences": replace the "tight (57·36 = 2052) [SOLID, elementary]" sentence with: "Counting does not exclude pairs, because off-arc points lie on 32 or 36 external lines. Exclusion is by exhaustive direct count (reviewer): all 2628 pairs of order-57 cosets fail to block, each leaving ≥ 912 external lines [SOLID, exhaustive]."
- **R4.** The order-19 case is resolved. In §0, §2, §4, the UNKNOWN row and the TRIED_LOG draft, move "order-19 translations alone (219 orbits)" from UNKNOWN to excluded, with this text: "no union of any number of order-19 Singer cosets is cap-4 blocking. Reviewer: exhaustive C DFS on the Z_219 reduction, 0 solutions in 15083 nodes, with the PG(2,16) order-13 control recovering {0,7,14}; plus an independent CaDiCaL UNSAT in 25.5 s with x_0 = 1 and no window; no DRAT". The UNKNOWN count becomes 8. Delete it from "Two cases are left open" and from "Untried variants". Also update the lead summary line "The main one is the order-19 translations…". Add the reviewer DFS (appendix below) to scripts/ (e.g. scripts/review_s19.c, together with A219 generated from singer64.D mod 219) and re-hash SHA256SUMS, or cite review.md as the source.
- **R5.** §0/§2: say that orders 219, 1387 and 4161 are excluded by the window alone (coset size > 150), and order 73 by the 9-point Baer lines. Say that only orders 57 and 19 needed computation.
- **R6.** §3 torus row: add "every cyclic subgroup of order 63 of the torus is conjugate to some diag(ζ, ζ^k, 1)". In the lead summary, use "62 distinct partitions" rather than "all 63 groups … plus 2 = 64".
- **R7.** TRIED_LOG draft: change "(no review.md)" to "(review.md)". Change Outcome to "Singer normaliser: 110 excluded (109 CP-SAT + CaDiCaL; order-19 translations by the reviewer's exhaustive DFS + CaDiCaL), 8 UNKNOWN".

## Final

**GO for commit after R1–R7** (all are text edits; no result changes direction).

SURVIVES AS ROUTE TO PROOF: no

## Appendix: reviewer reproduction

1. **Difference set.** Primitive x^18+x^5+x^2+x+1 over GF(2). D = {i < 4161 : Tr_{2^18/2^6}(ω^i) = 0}, |D| = 65, planar.
2. **Residue histogram.** A[r] = #{d ∈ D : d ≡ r mod 219}. Support 56, nine 2's. (Any Singer difference set gives an equivalent model, since the order-19 subgroup is unique.)
3. **DFS core (C).** Fix 0 ∈ X. At each node:
   - pick the uncovered line j (load 0) with the fewest admissible cosets c. A coset c is admissible if c ∉ X, it is not forbidden, A[(c−j) mod 219] > 0, and adding it keeps every load ≤ 4.
   - If some uncovered line has no admissible coset, return.
   - Branch over the admissible c. After each branch, mark c forbidden for the later siblings, and unmark them on exit.
   - When nothing is uncovered, count a solution if |X| = K.

   Completeness for K = 7 follows from K = 6 having no solutions: a blocking subset reached early would itself be a cap-4 set with ≤ 6 cosets, and the window forces at least 6 cosets.
4. **SAT.** One var per coset. Per line j: clause OR{c : A[(c−j)] > 0}, plus atmost(multiset lits, 4) with seqcounter, plus the unit clause x_0. CaDiCaL 1.5.3 gives UNSAT in 25.5 s.
