# Review of W38-fixedchar-falsifier (adversarial)

Reviewer compute: 1 core, nice 19, about 12 CPU-min. I wrote my own code for GF(27) and GF(81), using the same
irreducible polynomials so that the point indices decode. My code shares nothing with `scripts/`. The scripts
are in the reviewer scratchpad and are not added to the repo. Checks:
- all 130 q = 27 sets, the 2 q = 81 sets and both constructions;
- loads, line types and T(ℓ) / T_max;
- an affine F_3-subspace decomposition of class B;
- the non-essential points of the 55-sets;
- verdict counts against the JSON and log records.

## Per-claim verdicts

| # | Claim | Verdict |
|---|---|---|
| 1 | Window s² − (4q+5)s + 4N ≤ 0: [44,69] at q = 27, [143,186] at q = 81 | SOLID. Re-derived from Σx = s(q+1) and Σx² = s(s+q). Integer feasibility of (t1..t4) does not shrink the window: every s in [44,69] and [143,186] is feasible. |
| 2 | Line type has one free parameter. 54-sets have (470,27,52,208), 55-sets have (468,3,78,208) | SOLID. Recomputed independently on all 130 sets: all have loads in [1,4] and these exact types. |
| 3 | F_3-direction lemma: the 4th point d of the PG(1,3)-subline lies on ℓ iff the triple is an affine F_3-line in chart ℓ. ρ is chart-free | SOLID, with a nit. T(ℓ) also counts the C(\|S∩ℓ\|,3) triples that lie inside ℓ, so "T(ℓ) counts the F_3-lines of S in chart ℓ" holds only up to this term (≤ 4). T_max reproduced: 234 for the q = 27 construction, 2160 for the q = 81 construction. |
| 4 | "Every cap-4 set found is of two-graph (Bruen–Fisher) type", read as the construction and the construction plus a point | PARTLY REFUTED as worded. See A below. |
| 5 | Class B is "two cubic graphs with different F_3-charts" (HEURISTIC) | REFUTED. See A. |
| 6 | 55-sets have exactly 3 non-essential points, and deleting one gives a 54-type | CONFIRMED and sharpened. In all 62 sets, deleting one specific point gives class B (T_max 208) and deleting either of the other two gives class A (234). |
| 7 | Verdict counts: 73 models, 11 SAT / 38 UNSAT / 24 UNKNOWN; hits from orders 6, 12, 13, 26; [44,53] gives 11 UNSAT / 13 UNKNOWN | NOT REPRODUCED from the records. See B. |
| 8 | Re-solve: "[55,69] only s = 55, then UNSAT" | UNSUPPORTED. resolve.py stops at `maxenum`. The logs show 6 (res27) or 3 (dsym27) SAT lines per window and no terminal UNSAT. Only [44,53] ended in UNSAT. |
| 9 | Calibration: LS hits at q = 9 and 11, nothing at q = 16 after 6.5·10⁷ moves; full CP-SAT UNKNOWN at q = 16 and 27 | UNLOGGED. out/ has only ls27.txt. There is no log for q = 9, 11 or 16, and no fullsat log. |
| 10 | q = 11: "s = 21 only: Klein-type, the bottom of the window" | WRONG. The q = 11 window is [17,32]. "Klein-type" was not checked in this wave; the repo only says "likely Klein" (TRIED_LOG, the p = 11 21-set ⊃ E(F_11)). |
| 11 | q = 81: 14 random models, 11 UNSAT / 3 UNKNOWN; diag(a,a³,1) of order 40 gives two 162-sets | CONFIRMED by sym81.json and dsym81_log. |
| 12 | Detector table (κ, adim, cov2, conic, cubic, cov2cub) | Not re-run, apart from T_max/ρ, which was reproduced. It is plausible and consistent with A: a 2-cubic share of 0.98–1.00 fits two punctured graphs plus ideal points. |
| 13 | "ρ is not found in the repo or the literature read" | SOFTEN. The nearest repo relatives are W30-sumproduct (E₊ maximised over all charts, and harmonic 4-tuples; "char-3 sections are F₃-sublines" was refuted for the two-graph set, 0/208) and W32/Prop. K (level sets H_m). ρ is the char-3 specialisation (a+b+c = 0) of the chart-maximised additive count. |
| 14 | Bias: the groups that gave hits embed in two-graph stabilisers | TRUE BUT TAUTOLOGICAL. A group lies in the stabiliser of its own invariant hit by construction. The informative statement is the share of sampled groups that embed in some two-graph-family stabiliser. That was not computed. |
| 15 | Conjecture R27: s ≥ 54 and "contains a two-graph 54-set" | Acceptable only as CONJECTURE (HEURISTIC). The evidence covers invariant sets only. "Two-graph 54-set" must be defined so that it includes class B (see A). |
| 16 | ROUTE TO PROOF: no. C = 4 > p = 3, so nothing transfers to primes p > C (W33 vacuity) | AGREE. |

### A. Class B and the q = 81 hits are not the construction

T_max is a PΓL(3,q)-invariant: semilinear maps fix F_3 and so map F_3-sublines to F_3-sublines.

**q = 27.**
- 38 of the 68 distinct 54-sets have T_max = 208. They are therefore provably not projectively or
  semilinearly equivalent to the constructed two-graph set, which has T_max = 234.
- The other 30 (class A) have T_max = 234. Equivalence of class A to the construction is consistent with this
  but not checked.
- My decomposition, for all 38 class-B sets: take the unique top line ℓ, which has |S∩ℓ| = 2. Each of the 52
  affine points lies on exactly 12 F_3-lines of S. The F_3-line graph has two components of 26 points. Each
  component plus one point m is a 27-point affine F_3-subspace (dimension 3), and m is the same point for both
  components.
- So class B = (G1 ∪ G2) ∖ {G1 ∩ G2} ∪ {two points of ℓ}: the two additive graphs in the same chart, with
  their common point deleted and a second ideal point added. This gives T = 2·26·12/3 = 208.
- The memo's reading ("different F_3-charts") is wrong. Class B is still in the two-additive-graph family
  (a punctured variant).

**q = 81.** Both found sets have T_max = 2080 = 2·80·39/3, with |S∩ℓ| = 2 on the top line. The construction has
2160. So both search hits at q = 81 are the punctured variant, not the construction. The component
decomposition was not run at q = 81; the count is consistent with it.

**55-sets.** Each is the construction plus a second ideal point. Its three non-essential points are the common
affine point and the two ideal points.

The qualitative headline survives (every hit is built from two additive graphs), but the wording must change.

### B. Bookkeeping against out/

- **Random-group models at q = 27.** sym27.json + sym27b.json = 58 + 12 = 70 models: 10 SAT, 37 UNSAT,
  23 UNKNOWN. The memo has 73 (11/38/24).
- **Orders that gave SAT.** Only 12 (e = 1, five models), 13 (three) and 26 (two). There is no order-6 SAT
  anywhere in sym27*, res27 or dsym27.
- **Window [44,53].** The random models with hi ≤ 53 give 6 UNSAT and 8 UNKNOWN. The re-solves give 10 UNSAT
  (res27) and 4 UNSAT (dsym27). None of these combinations gives "11 UNSAT, 13 UNKNOWN".
- **Enumeration.** It is capped (`maxenum`), so "130 distinct sets" is a lower bound on the invariant sets of
  those groups, not a census.

## Repeat / novelty check

- **TRIED_LOG.** No earlier entry tests the W33 falsifier by search at q = 27 or 81, so this is not a repeat
  as a whole.
- **Partial repeat.**
  - The detectors on the constructed Bruen–Fisher set duplicate W33-synthesis and W30 (corr.py; "Bruen–Fisher
    on a sextic", E₊ 2.3–2.9× random).
  - That two-graph sets are cap 4 only for suitable ν/r duplicates W25-nondesarguesian, W33-type1n and W30.
- **New.**
  - The search census of invariant cap-4 sets in PG(2,27) and PG(2,81).
  - The class-B punctured variant, which this review identifies.
  - The ρ detector, wording softened as in #13.
- **Literature.** One web search found nothing on the minimum size of cap-4 sets in PG(2,27). The Bruen–Fisher
  1974 attribution follows the repo's existing usage.

## REQUIRED edits

1. **Headline, §1, §5, §7.** Replace "every cap-4 set found is of two-graph type (the 54-point sets, and those
   sets plus one point)" with:
   - class A (T_max 234; consistent with the construction, equivalence not checked);
   - class B (T_max 208; provably inequivalent to the construction; the two additive graphs in one chart with
     the common point deleted and two ideal points; verified on 38/38);
   - 55-sets = construction plus an ideal point;
   - q = 81: both hits have T_max 2080, i.e. the punctured variant, not the construction.
2. **§4.** Delete the class-B heuristic "two cuspidal-cubic graphs with different F_3-charts" and replace it
   with the verified decomposition. State that T_max is a PΓL-invariant.
3. **§3.2 and summary.**
   - Correct the counts to the records: 70 models, 10 SAT / 37 UNSAT / 23 UNKNOWN.
   - SAT orders: 12, 13, 26. Drop "order 6" unless a log is added.
   - Reconcile the [44,53] tally with an explicit counting rule.
   - Replace "[55,69] only s = 55, then UNSAT" with "enumeration capped at maxenum = 6 (3 for the diagonal
     groups); no exhaustion". Call the 130 sets a lower bound.
4. **§3.1.**
   - Add the logs for the q = 9, 11, 16 LS calibration and the fullsat runs, or label these lines "unlogged".
   - Fix q = 11: the window is [17,32], and s = 21 is not its bottom. Write "Klein-type" as "likely Klein
     (repo), not checked".
5. **§2.** Add the nit: T(ℓ) = #F_3-lines in chart ℓ + C(|S∩ℓ|,3).
6. **Novelty.** Soften the ρ claim and cite W30-sumproduct (chart-maximised E₊, harmonic 4-tuples) and
   W32/Prop. K as the nearest repo relatives.
7. **Bias paragraph.** Note that "the hit groups embed in a two-graph stabiliser" is tautological. Either
   compute the share of sampled groups that embed in some two-graph-family stabiliser, or drop the claim.
8. **R27.** Define "two-graph 54-set" so that it covers class B, or state R27 as "contains two 26-point
   punctured additive graphs".

## GO / NO-GO

GO as a DATA / negative TRIED_LOG entry once the required edits are applied. The core conclusion (no random-like
falsifier found; the test is not decisive; nothing transfers to primes) survives. Several factual and
bookkeeping statements do not survive as written.

SURVIVES AS ROUTE TO PROOF: no — the evidence covers group-invariant sets in characteristic 3 only, where C = 4 > p lets the additive mechanism act, and nothing transfers to the prime centre window, where the needed inverse step is equivalent to NO (W33).
