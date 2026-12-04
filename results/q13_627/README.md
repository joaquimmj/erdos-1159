# q = 13, case 6-27 with t4 = 39: all 3,346 cubes UNSAT, drat-trim s VERIFIED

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
Two reviewers reproduced a 12-cube sample (one with an independently written CNF). The written proof of steps 1–2
for ENCODING.md is under adversarial review; until it is accepted, treat the exclusion as computed, not settled.
An earlier exclusion of the same subcase by an exhaustive exact search (two implementations) is described in
`NOTE_structure.md` §5. With the counting certificates (t4 ∈ {39, 40} for 6-27), case 6-27 reduces to t4 = 40, which
is open.
