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
**Drop rule D1o (optional, `dropd1o.py`, 2026-12-09).** D1 with the lex order on Z replaced by a pinned total order
K_t per t (`d1o_keys.tsv`, sha256/16 17a251b6c22c0e3d, checked on load; rebuilt byte-identically by `build_key`): drop
(τ, t, Z) if for some admissible (q, r) fewer than m values e ∉ Z give K_t(sorted((Z−e)/(r−q))) ≥ K_t(Z). Proof
(docstring §3): dropd1.py §§1-4 verbatim with "lexmin Z" replaced by "K_t-min Z" over N(F*) (Lemma R8g never uses
lex-minimality; any permutation K_t is sound). Same rows/idx/CNF; combines with R11d. Never union its drop set with that
of another key (D1 included; for m = 1 D1 ⊆ D1o per t anyway) and never use it with `--elz`. Per pencil: t = 3 drops 0,
t = 2 80, t = 4 120 of 220 Z. `test_dropd1o.py` ALL TESTS PASSED (2 independent refuters: sound). Acceptance:
`compute/xcc/accept.py k s <logs> --drop d1or11d` (drop set from dropd1o.py alone; prints its sha and the key-table sha).
Kept (D1 → D1o + R11d), run dirs `compute/y<KS>` (todo.txt = `dropd1o.py k s --r11d --idx`): 7-26 128,960 → 95,440;
7-27 243,040 → 179,960; 7-28 38,440 → 28,280; 8-28 45,880 → 33,920; 8-29 70,680 → 52,080; 8-30 52,700 → 39,100;
8-31 19,220 → 14,140; 9-30 11,780 → 8,620; 9-31 19,220 → 14,260; 9-32 7,440 → 5,520; 10-33 1,860 → 1,380
(these 11 cases: 639,220 → 472,700, −26 %). 10-32 stays on D1 (`compute/x1032`, `--drop d1`).
