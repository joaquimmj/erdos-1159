# Review: W29-violcost (minimum cap-4 violation cost V(q))

Date: 2026-12-12. Reviewer compute: about 12 CPU-minutes, one core, nice 19. All reviewer scripts and outputs were kept outside the repository and are not committed. No repo file other than this one was written.

## Verdict

**GO for commit after the REQUIRED edits below.** These are all wording, label, staleness and novelty fixes. No mathematical error was found in the core claims. The upper bounds, witness costs, F1–F3 and the LP and ILP zero results all recompute. The conclusion ("the search floor is algorithmic, not evidence") holds and is, if anything, strengthened: a reviewer rerun beats the memo's q = 17 bound (see R4).

## Per-claim verdicts

| # | Claim | Verdict | How checked |
|---|---|---|---|
| 1 | The 20 best sets have the stated costs and load profiles | **CONFIRMED 20/20** | Own GF(p^e) arithmetic: decode from the `.pts` header polynomial, check it is a field by unique inverses, use first-nonzero normalisation (different from gen_plane). Loads come from cross products of all pairs of S-points; t1 and t0 follow from Σy = s(q+1) and Σt = N. This uses no code from gen_plane, verify_best or the C programs. |
| 2 | Upper-bound table 12, 36, 45, 66, 123, 153, 195, 237, 285 | **CONFIRMED as upper bounds; q = 17 not the best** | A reviewer tabu rerun (`vt.c`, seed 99, 40 s) found **cost 42 at q = 17** (37 points; loads t0=8, t5=2, t6=2), confirmed by the independent checker. Indices into `data/planes/pg17.txt.pts`: 4 20 28 29 33 40 56 72 74 80 82 86 109 123 133 141 145 152 157 163 165 169 171 188 198 220 234 235 252 255 256 257 260 280 283 287 299. A seed-99 rerun at q = 16 gave 36 again. |
| 3 | p = 13 floor 12 and its load types | **CONFIRMED (floor); types partly unarchived** | 6 reruns (vc and vt, seeds 11–13, 20 s each) all ended at 12, with types {2×6}, {2×0, 2×5} and also **{3×0, 1×5}**, which the memo does not list. The {0, 5, 6} type comes only from the pilot, whose logs were not kept. |
| 4 | V(7) = V(11) = 0 "found by both searches" | **TRUE but only tabu is archived** | `data/runs` holds only vt files for q = 7 and 11. A reviewer vc run (5 s) reaches 0 at both. |
| 5 | Witness costs 0 / 0 / 108 at PG16_c4, PG27_c4, PG25_c5 | **CONFIRMED** | Own pure-Python count on the wave-25 line lists, plus a full pairwise check that any two lines meet exactly once (273, 757 and 651 lines). The planes being Desarguesian rests on the wave-25 review (§1: "the 8 PG are Desarguesian"). |
| 6 | Calibration conclusion: the floor cannot separate q = 16, 27 from the primes | **CONFIRMED [HEURISTIC, well supported]** | The q = 17 improvement (45 → 42 with another seed) also shows that the per-round agreement (3276/4729 rounds at 45) measures the basin of a seed, not convergence. |
| 7 | F1: g ≡ 0 mod 3 | **CONFIRMED, NOT NEW** | Already in W28-p1-mod3stab memo §I1 ("g(y) ≡ 0 (mod 3) for every y, so Σg ∈ 3Z") and in its TRIED_LOG entry (I1 line). |
| 8 | F2: cost 3 ⇔ one 0-line or one 5-line, all others in 1..4 | **CONFIRMED** (immediate from g = 0 on 1..4, g = 3 only at 0 and 5, g ≥ 6 elsewhere) | F2(a) is the open question W17-affine-sat11 (c_aff(AG(2,13)) ∈ {4,5} undecided); the memo should cite it. |
| 9 | F3: cost ≤ 3e_4; at most K/3 0-lines; max load ≤ 4 + √(2K) | **CONFIRMED** | Load bound: (3+t)t/2 ≤ K implies t ≤ √(2K). The values 3e_4 = 12, 60, 168, 324 match W3-supersat4 (e_4 ≤ 4, 20, 56, 108). |
| 10 | Line-type LP value 0 "in the window" | **CONFIRMED**; window needs defining | HiGHS LP over loads 0..q+1: value 0 exactly for s = 20..37 at p = 13 (f(s) ≥ 0) and s = 27..46 at p = 17. |
| 11 | P-level ILP: cost 0 for s = 22..35 (p = 13) and 34..40 (p = 17) | **CONFIRMED**; NOT NEW at p = 13 | All 25 t-vectors satisfy the three moments exactly and cost = 3t0. Cost-0 P-level feasibility at p = 13 on [22,34] is already W6-arith-P, at a stronger P level, and W6-arith-B gives P-level witnesses for all p ≡ 1 mod 3. |
| 12 | P-level positive values 9, 6, 9, 9 at s = 20, 21, 36, 37 ("outside the window, minimum 6–9") | **MISLABELLED** | (a) These are minima with loads restricted to 0..4, i.e. of 3·t0 (a hard-cap e_4 relaxation), **not** lower bounds on the cost relaxation. Reviewer rerun with loads 0..6 (HiGHS status 0, optimal) gives 6, 6, 6, 9. (b) s = 21 and 36 lie **inside** the repo's window (W1-A03-T1, f ≥ q − 1: [21,36] at p = 13), and s = 20 and 37 lie inside the LP window [20,37]. |
| 13 | "V(13) ≥ 3 ⇔ c(PG(2,13)) ≥ 5, waiting on case 8-30" | **STALE** | `results/q13_cap4_status.md` (entry 17:12 UTC, file mtime 17:13; memo mtime 18:04) records **8-30 closed and ACCEPTED, 24 of 24 cases, "Open: none"**, with only the human-review audit items left. So V(13) ≥ 3 now holds (with the same status as c(PG(2,13)) = 5), and V(13) ∈ {3, 6, 9, 12}. |
| 14 | V(13) ≥ 6 needs F2(a) and F2(b) excluded | **CONFIRMED** | Equivalence from F1 and F2. F2(a) is W17-affine-sat11. |
| 15 | Rule 2 / W10-q17 (about 10¹⁰ CPU-h) justification for not running CP-SAT | **CONFIRMED** | OBJECTIVE_1159 rule 2; W10-q17 outcome (C). |
| 16 | q = 16 field polynomial "x⁴+x+1" | **WRONG (cosmetic)** | The `.pts` header is [1,0,0,1,1] (low→high), i.e. x⁴+x³+1. For q = 27 it is x³+2x²+1. Results are unaffected: any irreducible polynomial gives PG(2,q), and the reviewer field check passed. |
| 17 | verify_best "shares no code with the C searches", "verified three ways" | **TRUE but overstated** | verify_best imports `gen_plane.gf`, the same field code that built the line files. The reviewer's independent check (row 1) closes this gap. |
| 18 | PG27_c4 invariant under "a group of order 6" | **UNSOURCED** | The order-39 Singer subgroup for PG16 is in wave 25 (memo l.139, review l.148). No source was found for order 6 at q = 27. |
| 19 | ROUTE TO PROOF: no | **AGREED** | The conclusion is the W28-p4-violfloor barrier (BARRIERS_INDEX row "Local-search violation floor") carried over to the soft cap-4 cost. |

Literature: the memo makes no external literature claims (Blokhuis and Szőnyi–Weiner appear only through W28), so nothing needed fetching from arXiv. Hygiene: 380 KB, no binaries, no `__pycache__`, line files regenerable. Labels are present on every section. TRIED_LOG and BARRIERS_INDEX have no W29-violcost entry yet, as expected.

## REQUIRED edits

- **R1 (staleness, 8-30).** Case 8-30 is closed: 24/24 ACCEPTED, 17:12 UTC, `results/q13_cap4_status.md`. In §0 (table row "true V(q) known" for q = 13, Summary, Lower bounds), §4.3, §5, §7 and the lead summary, replace "≥ 3 if 8-30 closes / waits on 8-30 / 23 of 24" with: "V(13) ≥ 3 (from c(PG(2,13)) = 5, pipeline 24/24 accepted, human-review audit items pending); hence V(13) ∈ {3, 6, 9, 12}." The first open positive step is now V(13) ≥ 6 = F2(a) + F2(b). Remove the rule-2 phrasing that suggests 8-30 is still running.
- **R2 (novelty).** Delete "F1 … not found in the repo". F1 is W28-p1-mod3stab I1. Say F2 and F3 are immediate corollaries; F3 is essentially W3-supersat4 T1. Cite W6-arith-P and W6-arith-B for the P-level cost-0 results; the only new ILP items are the cost-0 range at p = 17 (s = 34..40) and the restricted-load numbers. Describe §3 as an extension of the W28-p4 barrier, not a new barrier.
- **R3 (ILP positives and window).** In §4.2, §5, §7 and the lead summary:
  - State that the 9, 6, 9, 9 values are for loads restricted to 0..4, i.e. P-level lower bounds on 3·e_4(s), **not** on the cost. With loads 0..6 they become 6, 6, 6, 9.
  - Define "window" explicitly: LP window f(s) ≥ 0 is [20,37]; repo window W1-A03-T1 is [21,36].
  - Replace "outside the window" with "at s = 20, 21, 36, 37".
  - Scope "no counting layer of this kind can exceed 0 inside the window" to s = 22..35.
- **R4 (q = 17 bound).** Either update the q = 17 entry to ≤ 42 (reviewer set, listed above, independently verified) or footnote it. Delete "the floor is very stable for q ≤ 19 … the two methods agree for q ≤ 17". The best/N at q = 17 becomes 0.137 if updated.
- **R5 (p = 13 types).** Mark the {0, 5, 6} type as pilot-only with no archived set, or drop it. Write "at least four types" and add the reviewer-found {3×0, 1×5}. The "four different load patterns" sentence in the lead summary must change accordingly.
- **R6 (q = 7, 11).** Change "both searches" to "tabu (archived); annealing also reaches 0 (reviewer rerun, not archived)", or archive vc runs for q = 7 and 11.
- **R7.** Correct the field polynomials in §2: q = 16 is x⁴+x³+1, q = 27 is x³+2x²+1.
- **R8.** Reword "three ways / shares no code": verify_best shares `gen_plane.gf` with the line-file builder. Add "independently re-verified in review (own field arithmetic, pair-line enumeration), 20/20".
- **R9.** Source the "group of order 6" for PG27_c4, or drop it or label it [UNSOURCED].
- **R10.** Cite W17-affine-sat11 (c_aff(AG(2,13)) ∈ {4,5} undecided) at F2(a) in §4.3 and §7.

## Final

- Verdict: GO for commit after R1–R10. NO-GO as written, because of the stale 8-30 status, the false novelty claim for F1 and the mislabelled ILP positives.
- Main reviewer findings:
  - 8-30 closed before the memo was finalised, so V(13) ≥ 3 now holds.
  - The q = 17 upper bound improves to 42.
  - The P-level positive values are hard-cap (loads 0..4) values and drop to 6 at s = 20 and 36 when loads up to 6 are allowed.

SURVIVES AS ROUTE TO PROOF: no
