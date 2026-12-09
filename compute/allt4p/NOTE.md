# Pruned all-t4 pencil split (2026-12-08)
Same items as `../allt4` (ENCODING.md §20, several P0 types), with two reductions, both from `../typeprune`:
1. **P0 types.** For the cases of `../typeprune/plan_t4.txt`, a type τ ∈ T(k, s) gets the t4 set R_τ of the plan; types
   with R_τ = ∅ are not split. `check_ranges.py plan_t4.txt` (exact verifier `verify_l2bbK.py` on one certificate per
   spectrum; all 14 plans PLAN VERIFIED on 2026-12-08) proves: every minimal S of the case with spectrum t has a k-point
   of a type τ with t4 ∈ R_τ (../typeprune/NOTE.md §2, §6). Choosing that k-point as P0 (any k-point is admissible,
   ../typeprune/NOTE.md §2), the normal form of S lies in an item of type τ and satisfies t4 ∈ R_τ.
2. **t4 constraint.** Each item's CNF carries `--t4set R_τ` (`../typeprune/gen826allR.py`: the number of 4-secants is in
   R_τ; without the option the output is byte-identical to `../allt4/gen826all.py`, `test_t4set.py`). For cases not in
   the plan, R_τ is the set of t4 values of the spectra of the case (standard equations and 4 t4 ≤ k s), which every S of
   the case satisfies; no certificate is needed.

Items: `mkcasep.py k s` (`idx type M T B2 B3 t Z R`, the allt4 rows of the kept types in the same order, re-indexed).
`run_case.sh K S DIR chunk chunks` (DIR/items.sha = sha256/16 of mkcasep output; 16-field ITEM lines with R),
`accept.py k s <logs>` (also re-runs check_ranges.py for plan cases), `rehash.py k s <items> [jobs]` (a case is
accepted only with both: accept.py ACCEPTED and rehash.py REHASH OK, which shows each CNF carried `--t4set R`),
`mkdir_case.sh K S` → compute/c<K><S>_p/. `test_allt4p.py`: ALL TESTS PASSED (row subsets, R sets, byte identity and
clause-prefix of the t4 option, acceptance on fabricated logs).

| case | items allt4 → allt4p | kept types: R |
|---|---|---|
| 6-25 | 749,100 → 54,780 | (5,0,3): 35-37 |
| 7-25 | 84,480 → 84,480 | (4,3,0): 35-38,43; (5,1,1): 35-42 |
| 7-26 | 178,200 → 137,280 | (4,2,1): 42-45; (5,0,2): 36-43 |
| 7-27 | 283,800 → 258,720 | (3,3,1): 40-41; (4,1,2): 40-47 |
| 8-27 | 25,740 → 25,740 | (4,2,0): 40-52; (5,0,1): 39-49 |
| 7-28 | 386,760 → 40,920 | (4,0,3): 44-49 |
| 8-28 | 48,840 → 48,840 | (3,3,0): 45-56; (4,1,1): 45-54 |
| 8-29 | 94,380 → 75,240 | (3,2,1): 56-58; (4,0,2): 48-56 |
| 8-30 | 118,800 → 56,100 | (3,1,2): 54-60 |
| 9-30 | 12,540 → 12,540 | (3,2,0): 54-66; (4,0,1): 53-63 |
| 8-31 | 141,240 → 20,460 | (3,0,3): 60-62 |
| 9-31 | 20,460 → 20,460 | (2,3,0): 60-64,68-69; (3,1,1): 60-67 |
| 9-32 | 32,340 → 7,920 | (3,0,2): 66-72 |
| 10-32 | 1,980 → 1,980 | (3,1,0): 66-77 (spectral) |
| 10-33 | 5,940 → 1,980 | (3,0,1): 73-82 |
| 11-34 | 660 → 660 | (3,0,0): 81-89 (spectral) |
| total (16 cases) | 2,185,260 → 848,100 | |

Review 2026-12-09 (three agents: logic, encoding, tooling): sound; minor items fixed in docs. The 7-27 plan also uses
level-2 certificates (t4 = 42, U = {(2,5,0),(3,3,1)}: 100 level-1 vectors, each excluded at level 2 by the reviewed
l2cat verifier code). Two runs of run_case.sh must not share a machine (fixed /tmp paths, as in allt4).
