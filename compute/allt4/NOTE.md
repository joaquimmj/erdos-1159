# All-t4 pencil split for every case, several P0 types (2026-12-08)
Generalises ENCODING.md §20 (../c826_all, ../c929_all). Case (k, s): P0 ∈ S with v4(P0) = k (§5 step 1). Its type
(v1, v2, v3, k) satisfies v1 + v2 + v3 + k = 14 and v2 + 2v3 = s − 1 − 3k (the two point equations) and v1 ≥ 1 (minimality:
P0 is on a tangent, §3); the list of types is finite and every minimal S of the case has a P0 of one of them. For each type,
the normal form of §5 sends a tangent L0 and two 4-secants L1, L2 at P0 to x = 0, y = 0, y = x; the remaining 11 lines of
the pencil carry (k − 2) four-secants, (v1 − 1) tangents, v2 two-secants, v3 three-secants; their lex-min labelings under
the frame changes are `pencilreps826.py (k−2) (v1−1) v2 v3`; then t ∈ {2,3,4} (R4, §12.4) and Z (§9, 220 sets). Items:
`mkcase.py k s` (one line per item, fixed order; its sha256/16 is stored in each case directory as items.sha and checked by
run_case.sh). Encoding: gen826all.py (byte copy of ../c826_all) with `--p0type v1,v2,v3 --pencil "M;T;B2;B3"`, no t4 or t3
constraint (relaxation of every t4 sub-case; test_allt4.py (3)).
- `test_allt4.py`: byte copies; mkcase reproduces the 8-26 and 9-29 item maps and the 8-26 evidence hashes; for every open
  case the types satisfy the equations and a sample CNF relaxes `--t4`.
- `mkdir_case.sh K S` creates compute/c<K><S>_all/{run.sh, items.sha}; `accept.py k s <logs>`; `rehash.py k s <items> [jobs]`.
- Item counts per case: ../probe_allt4/NOTE.md. Soundness of the CLI options on real sets, including types with
  2- and 3-secants at P0: ../c929_all/testcli929.py.
