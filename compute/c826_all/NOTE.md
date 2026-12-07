# q = 13, case 8-26, all t4 at once (k = 8, s = 26): same split as ../c826_t48, without the t4 sub-case (2026-12-06)

Status: **closed 2026-12-07: all 6,600 items UNSAT + DRAT-verified (Actions run 47643074726; §4).** 6,600 SAT items, the split of `../c826_t48/NOTE.md` §2 unchanged, with every
constraint that depended on t4 removed (no `--t4`, no `--t3`, no `--v4min`). If all 6,600 items are `s UNSATISFIABLE`
with drat-trim `s VERIFIED`, **case 8-26 is closed for every t4** (this would include t4 = 36, already excluded by
tomography without DRAT, and t4 = 48, already excluded by ../c826_t48 with DRAT).
Reviewers: three skeptic agents (programs, no human referee; lenses mathematics, encoding, pipeline), 2026-12-06: not
refuted; minor findings fixed (minimality stated in §1; accept826all.py skips drat-trim timeouts, rejects out-of-range
indices and exits 1 unless ACCEPTED; todo.txt and DISPATCH.md). One reviewer recomputed the 10 pencil orbits by
union-find over all 18,018 labelings and 2,184 elements of PGL(2,13), and checked the run.sh option set on 14
normalisations of the PG(2,11) and PG(2,7) test sets (all accepted; 56 wrong-Z / wrong-t variants rejected).
(The split itself: ../c826_t48, two skeptic agents, not refuted.)

## 1. Why the split of ../c826_t48 does not depend on t4
Setting: S a **minimal** cap-4 blocking set of PG(2,13) (every line meets S in 1..4 points; minimal: every point
of S is on a tangent, ENCODING.md §3) with |S| = 26 and k = max_{P∈S} v4(P) = 8; t4 arbitrary. Minimality is used by
normal-form step 4 (M1 = a tangent at Q1) and by R4 (any of the three points of S ∩ L1 \ {P0} may be Q1). In
../c826_t48 it also followed from t3 = 0 (v1 = 2v4 − 11 ≥ 1); for general t3, v1 = v3 + 2v4 − 11 can be 0, so here it
comes from minimality, which the global case framework assumes (ENCODING.md §3, §6).
- **P0.** Choose P0 ∈ S with v4(P0) = k = 8 (exists by the definition of k; ENCODING.md §5 step 1).
- **Type of P0.** For P ∈ S the 14 lines through P partition S \ {P}: v1 + v2 + v3 + v4 = 14 and v2 + 2v3 + 3v4 = 25.
  With v4 = 8: v2 + 2v3 = 1, so v3 = 0, v2 = 1, v1 = 5: **type (5,1,0,8)** whatever t4 and t3 are.
  (../c826_t48 §1 derived this as A0-3 using t3 = 0; the two equations alone suffice.)
- **Pencil, t = l1, Z.** ../c826_t48 §2 steps 2-4 use only the type (5,1,0,8) of P0 (8 four-secants, 5 tangents,
  1 two-secant, 0 three-secants through P0): the 10 lex-min pencils `reps.txt` (`pencilreps826.py 6 4 1 0`, checked by
  `split826.py`, Burnside over PGL(2,13): 10 orbits), Lemma R4 (t ∈ {2,3,4}), and the 220 sets Z. None of these
  uses t4, t3 or the types of the other S-points. Item count and index map: unchanged (6,600; idx = ((rep−1)·3 +
  pos(t))·220 + pos(Z)).
- **Encoding.** `gen826all.py` = ../c826_t48/gen826.py with one change: `--t4` is optional; when omitted, the
  cardinality constraint "exactly t4 lines are 4-secants" is not added. run.sh: `gen826all.py 13 8 26 --p0type 5,1,0
  --l1 t --l2 Z --p0 M --pencil "M;T;B2;-"`. What remains is the base CNF (line counters 1 ≤ |ℓ ∩ S| ≤ 4,
  y_ℓ ⇔ |ℓ ∩ S| = 4, the normal-form units, exactly k = 8 four-secants through P0, v4 ≤ 8 at every other S-point,
  |S| = 26), the type of P0 and the split. **No spectrum, no level-1/level-2 certificate, no Lemma T, no BB86.**
- **Relaxation.** Every clause of this CNF is a clause of the ../c826_t48 CNF for the same item (with t4 and t3 set
  to any values): `test826all.py` checks that the clause list is a proper prefix of the c826_t48 clause list with
  `--t4 T --t3 (144 − 3T)` for T = 48, 47, 43, 39, 36 (the dropped clauses are exactly the two cardinality
  constraints, appended last), and that with `--t4 48 --t3 0 --v4min 6` gen826all.py prints the same clauses as
  gen826.py. Removing clauses only enlarges the set of models, so the set of cap-4 sets each item admits contains every
  set of every t4 sub-case. (Soundness of the base encoding on real sets: ../c826_t48/test826.py.)

## 2. Measurements (this machine, 1 core per item, nice 10; kissat 4.0.4)
- Solve only (`-n`, not checked), items 0, 2417, 4417, 6599: 57, 62, 69, 63 s, all `s UNSATISFIABLE`.
  For comparison, with t4 fixed (../c826_t48 gen826, same items): t4 = 48 mean ≈ 50 s (c826_t48 §5); t4 = 47: 71-76 s;
  t4 = 46: 75, 79 s; t4 = 43: 68 s; t4 = 39: 72 s. Dropping t4 is not slower than fixing it.
- Through run.sh with drat-trim (PAR = 4, `CALIBRATION_local.tsv`): items 0, 1234, 2417, 3333, 4417, 5000, 5555,
  6599 (all 10 reps not covered; 8 reps, all three t): **8/8 `s UNSATISFIABLE` + `s VERIFIED`**, solve 52-72 s, check
  53-89 s. (Item 6599's hash fields are missing: a reviewer's dry run of run.sh used the same /tmp paths at the same
  time; the verdict lines are kissat's and drat-trim's, but this local sample is calibration only, not evidence.)
- Projection: like ../c826_t48 (Actions mean 65 + 66 s per item, 24 jobs of 275 items, ≈ 1 h 50 each, ≈ 44 job-hours).

## 3. Reproduce
    python3 compute/c826_all/test826all.py           # ~6 s
    python3 compute/c826_all/split826.py; python3 compute/c826_all/pencilreps826.py --orbits 6 4 1 0
    TOOLS=<dir with kissat, drat-trim> bash compute/c826_all/run.sh 0 1     # items of todo.txt
    python3 compute/c826_all/accept826all.py <files with the ITEM lines>   # ACCEPTED iff 6,600/6,600 UNSAT + VERIFIED
`reps.txt`, `pencilreps826.py`, `split826.py` are byte copies of ../c826_t48.

## 4. Result (2026-12-07)
- Actions run 47643074726 (`compute.yml`, name=c826_all, chunks=24, tools=yes): 25/25 jobs success; 24 lines
  `summary chunk c: 275 unsat-verified, 0 not started, 0 models, of 275`.
- 6,600 ITEM lines, one per idx 0..6599, every one `s UNSATISFIABLE` + drat-trim `s VERIFIED`, with the (rep, t, Z)
  that run.sh derives: `python3 compute/c826_all/accept826all.py results/q13_826_all/items_done.txt` -> **ACCEPTED**
  (`results/q13_826_all/acceptance.txt`).
- CNF hashes: `rehash826all.py` rebuilds each of the 6,600 CNFs from the repository and compares sha256 (16 hex
  digits) with the ITEM line: **6,600/6,600 equal** (`results/q13_826_all/rehash.txt`). So each verified proof refers to
  the CNF this repository generates for that item.
- Per item on Actions: solve mean 81.9 s (max 173), drat-trim mean 90.1 s (max 198).
- With §1 (the split is exhaustive for every minimal cap-4 blocking set with |S| = 26 and k = 8, whatever t4) this
  **excludes case 8-26**. It re-proves t4 = 36 (previously exact search without DRAT) and t4 = 48 (../c826_t48) inside
  one DRAT-checked computation. Reviewers of the split: see the header of this note (agents, programs; no human referee).

