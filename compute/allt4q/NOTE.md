# All-t4 split with kept P0 types and the frame-class lex-leader (allt4q, 2026-12-09)
Items: `mkcaseq.py k s` = the rows of `../allt4/mkcase.py k s` (ENCODING.md §20) whose P0 type τ has R_τ ≠ ∅ in the t4 plan
(`../allt4p/mkcasep.py`; plan cases from `../typeprune/plan_t4.txt`, other cases keep every type), same order,
re-indexed; no t4 column. CNF of an item: `../harditems/genh.py <allt4 item args> --clsvec --drop pt`.
**Coverage.** (a) Types: `../typeprune/NOTE.md` §6 (check_ranges.py PLAN VERIFIED): every minimal S of the case has a
k-point P0 of a kept type (with t4 ∈ R_τ; the t4 constraint itself is not encoded here, a relaxation; measured: no
speed-up from it, `../probe_allt4p`). (b) For that P0, `../harditems/NOTE.md` §2 (Lemma 2.3, frame-class lex-leader):
S has a normal form in the item of its canonical pencil, t and Z that also satisfies the `--clsvec` clauses.
(c) `--drop pt` deletes the per-point block, a relaxation (§3). So UNSAT of every item CNF excludes the case.
Review (workflow, 3 agents: proof, encoding, real/synthetic sets; 2026-12-09): sound. One agent's independent p = 13
end-to-end test: 14 (case, type) pairs with k = 6..11 incl. 2- and 3-secants at P0, 97 lex-leader normal forms accepted,
300 non-leader normal forms rejected.
Acceptance of a case = `accept.py k s <logs>` ACCEPTED (plan check for plan cases + every idx UNSAT and drat-trim
s VERIFIED) and `rehash.py k s <items> [jobs]` REHASH OK. `test_allt4q.py`: ALL TESTS PASSED. `mkdir_case.sh K S` →
compute/c<K><S>_q/ (run.sh may set PAR/SC/CC/BUDGET before exec).
Measured (local, under load, kissat + drat-trim, 6-25 items 100 (t=2) and 30000 (t=3)): base allt4 521+346 s and
534+356 s; allt4q 210+284 s and 316+397 s. 9-29 (harditems NOTE §4.2): t=4 items 25 s or trivial, t=2 ≈ 270 s,
t=3 ≈ 1,070 s solve (base 805-1,340 s + 1,417-1,967 s check).
**Drop rule D1 (optional, `dropd1.py`, 2026-12-09).** A filter of the `mkcaseq.py` rows (kept rows verbatim, same idx;
`--idx` gives a todo.txt): an item (τ, t, Z) is dropped if for some ordering (q, r) of S ∩ L1 \ P0 that keeps t fewer
than m = max(1, 2p+1−s) values e ∉ Z satisfy sorted((Z−e)/(r−q)) ≥lex Z (Lemma R8g: re-choosing (Q1, R, M1) inside the
lex-leader frame; Blokhuis–Brouwer for m = 2 at s = 25, `--m1` avoids it). Statement, proof, counts and tests in the
docstring of `dropd1.py`; `test_dropd1.py` ALL TESTS PASSED. Kept: 9-29 4,620 → 4,340; 7-25 84,480 → 71,168; all open
cases + 9-29 + 6-25: 852,720 → 787,536. `--r11d` also drops items already refuted by the empty clause of `--clsvec`.
