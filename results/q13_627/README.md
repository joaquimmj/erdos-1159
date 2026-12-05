# q = 13, case 6-27: t4 = 39 by 3,346 DRAT-verified cubes, t4 = 40 by exhaustive exact search

`6-27-t39.tsv`: one line per cube (i, j) of the double-lex selector split, from GitHub Actions run
[47400317213](https://github.com/joaquimmj/erdos-1159/actions/runs/47400317213) (`compute/e627t39`, 10 jobs × 4
workers): CaDiCaL verdict, drat-trim line, times, sha256 of the CNF and of the DRAT proof. All 3,346 cubes
(0..3345, each exactly once) are UNSAT with `s VERIFIED`; no model.

What the exclusion of 6-27 with t4 = 39 rests on:
1. the counting identities forcing t = (105, 0, 39, 39) and the point types (`compute/e627t39/NOTE_structure.md` §2,
   checked by `tests/check_counts.py`);
2. the constraints (C1)–(C5), the power-sum lemma and the exhaustiveness of the 3,346-cube split
   (`compute/e627t39/NOTE_split.md` §1–4, 3.6; tests `test_gentomo.py`, `test_lex2.py`, `test_powers.py`,
   `test_sel.py`, all passing on Klein's 21-set of PG(2,11) and the PG(2,7) sets);
3. these DRAT proofs.
Two reviewers reproduced a 12-cube sample (one with an independently written CNF). The written proof of steps 1–2 is
ENCODING.md §14–17, reviewed by two independent readers (no soundness error). The acceptance checker
`compute/e627t39/check627.py` rebuilds every cube CNF and compares its sha256 with this table full run on Actions
[47445502240](https://github.com/joaquimmj/erdos-1159/actions/runs/47445502240): all 3,346 rebuilt CNFs match, 0 mismatches,
table and pinned sources OK (`check627_actions_47445502240*.txt`).
An earlier exclusion of the same subcase by an exhaustive exact search (two implementations) is described in
`NOTE_structure.md` §5. **t4 = 40** (`compute/e640d`, `6-27-t40-local.txt`): with the middle 2-secant XY at infinity and a point of type
(9,1,0,4) of XY as vertical direction, the columns are rigid and a power-sum condition applies; an exhaustive exact
search finds no set (two programs, 112 items, all leaves = 0, sols = 0). The reduction was re-derived by an independent
reviewer, and a third program written independently gives the same result
(`results/independent_checks/e640d_tomv/`). No DRAT proof exists for this part. The confirmation run on Actions
([47432469250](https://github.com/joaquimmj/erdos-1159/actions/runs/47432469250), `6-27-t40-actions_47432469250.txt`) gives the
same: 112/112 items rc = 0, leaves = 0, sols = 0 (sources tomod.c 67327e6e…, tomo2d.c bdf72312…, in_d.py 134eec48…;
the current tomod.c/tomo2d.c differ from these only in a header comment).

With the level-1 counting certificates (`results/counting/`: t4 ∈ {39, 40} for 6-27), **case 6-27 is excluded**:
t4 = 39 by DRAT-checked cubes, t4 = 40 by exhaustive exact search (three implementations).
