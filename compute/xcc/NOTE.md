# The xcc route: exact-cover search with an LRAT refutation of the direct CNF (compute/xcc, 2026-12-09)

Status: **tooling and tests; no case closed by this route yet.** Items are the rows of `../allt4q/mkcaseq.py k s`
(same index map; 9-29: `../x929/items.sha` = `../c929_q/items.sha`). An item counts as closed only with an XITEM line
`UNSAT … c VERIFIED` (lrat-check, pinned below) on the CNF whose sha is logged and which acceptance rebuilds.

## 1. The direct CNF of an item
Item row: P0 type (v1,v2,v3), pencil M;T;B2;B3 (slopes 2..12 of the 4-, 1-, 2-, 3-secants through P0), t, Z.
Affine picture of the normal form (ENCODING.md §5): P0 = (0,0,1), L0 = {x = 0}; the affine point (1,μ,z) is variable
X(μ,z) = 13μ + z + 1 (169 variables). The **column** μ is the line y = μx minus P0; its size is
c_μ = 3 for μ ∈ {0,1} ∪ M, 0 for μ ∈ T, 1 for μ ∈ B2, 2 for μ ∈ B3. Clauses (`dcnf.py`, canonical order, §4):
1. fixed points: (1,0,0) = Q1, (1,0,1) = R, (1,0,t), (1,1,z) for z ∈ Z;
2. forbidden points: (1,μ,0), μ = 1..12;
3. every line z = aμ + b (a, b ∈ F_13): at least one of its 13 affine points; no 5 of them (all C(13,5) = 1,287 subsets);
4. every column μ: exactly c_μ points (all (c+1)-subsets negative; for c ≥ 1 all (14−c)-subsets positive).
About 224k clauses (224,945 for 9-29 #2417). No auxiliary variables. For a tangent column (c = 0) the AtMost clauses are the
13 negative units of the column, so the forbidden unit (1,μ,0) of that column occurs twice (harmless; kept so that the
order rule has no exception).

## 2. Why UNSAT of the direct CNF closes the item (relaxation argument)
By `../allt4q/NOTE.md` (coverage (a), (b)) every minimal cap-4 set of case (k, s) has, for some item of `mkcaseq.py k s`,
a normal form S (an image under PGL(3,13)) with: P0 = (0,0,1) ∈ S, L0 = {x = 0} a tangent at P0, L1 = {y = 0} and
L2 = {y = x} 4-secants, Q1 = (1,0,0), R = (1,0,1), (1,0,t) ∈ S, M1 = {z = 0} a tangent at Q1, S ∩ L2 = {P0} ∪ {(1,1,z) : z ∈ Z},
and |S ∩ {y = μx}| = 4, 1, 2, 3 for μ in {0,1} ∪ M, T, B2, B3 (the item's pencil; `genh.py --pencil`). We show that the
0/1 vector of S on the affine points satisfies every clause:
- **Units.** Q1, R, (1,0,t), (1,1,z) (z ∈ Z) are in S by the normal form. (1,μ,0), μ ≠ 0, lies on M1 = {z = 0}, a tangent
  at Q1 ≠ (1,μ,0), so it is not in S.
- **Columns.** Every affine point (1,μ,z) lies on exactly one line through P0, namely y = μx; P0 ∈ S lies on each of these
  lines, so the column μ contains |S ∩ {y = μx}| − 1 = c_μ points of S.
- **Lines not through P0.** A line αx + βy + γz = 0 misses P0 iff γ ≠ 0; scaling γ = −1 it is z = αx + βy, with affine
  points (1,μ,βμ + α) and the single further point (0,1,β) on L0. These are exactly the 169 lines z = aμ + b
  (a = β, b = α). (0,1,β) ∈ L0 \ {P0} is not in S (L0 is a tangent at P0), so |ℓ ∩ S| = number of affine points of S on
  ℓ, which is in 1..4 because S is a cap-4 blocking set: the ALO clause and all AMO 5-subset clauses hold.
Hence every S of the item is a model; UNSAT of the direct CNF excludes the item, and all items of `mkcaseq.py k s` UNSAT
exclude case (k, s) exactly as for allt4q (plan check for plan cases included in `accept.py`).
Dropped (relative to `genh.py … --clsvec --drop pt`): the 4-secant counters (v4 ≤ k off P0, exactly k 4-secants at P0),
|S| = s (implied: 1 + Σc_μ = s, asserted by dcnf.py), the P0-type constraint (implied by the pencil), the frame-class
lex-leader `--clsvec`, minimality. Each omission only enlarges the model set.
**Mechanical check** (test (e)): every clause of the direct CNF of 8-26 #0 (all 224,165), and every unit and column clause
plus 3,000 random line clauses of 9-29 #2417, is refuted by unit propagation in the genh item CNF (point variables mapped
(1,μ,z) ↦ gen_cube index), i.e. is a consequence of the reviewed item CNF; three clauses that are not consequences are
not refuted (control). The line block (§1.3) is the same text in every item and comes from the base line counters.
**Converse.** Every model of the direct CNF is a cap-4 blocking set of PG(2,13): lines through P0 carry 1 + c_μ ∈ 1..4
points, L0 carries P0 only, every other line 1..4 by the clauses. So `RELAXED-SAT` (xccl found a model) is not an
artefact of the relaxation: `run_item.sh` then runs `src/verify.py` on S = P0 + model and prints a MODEL line; that would
answer the question positively (it is rejected by acceptance as a closure, of course).

## 3. Trust base
- **lrat-check** of the drat-trim distribution, commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985` (marijnheule/drat-trim
  master, 2024-11-25; the HEAD that compute.yml clones today), `lrat-check.c` sha256 `bf07c2ac96b9035d…` (full value in
  `tools.sh`), built with the Makefile flags `gcc -std=c99 -DLONGTYPE -O2`. It numbers the CNF clauses 1..N in file order,
  checks every added lemma by RUP along the given hints (RAT only with negative hints, which xccl never writes), and prints
  `c VERIFIED` iff it derived the empty clause and met no failed check. Clause ids are C `int`: xccl aborts (exit 6) past
  2·10⁹ ids. lrat-check does not compare the `p cnf` clause count with the file (the CNF text is fixed by its sha anyway).
- **dcnf.py** (the CNF; ~100 lines of Python, §1), **mkcaseq.py** rows (allt4q, reviewed), the argument of §2 and the
  allt4q coverage argument it rests on (typeprune plan, harditems Lemma 2.3).
- **Not trusted:** xccl.c. Its proof is checked by lrat-check against the file built by dcnf.py.
- The integrity of the CI job logs (proofs are streamed, never stored).

## 4. Design: which CNF lrat-check reads
`run_item.sh`: `dcnf.py` writes `c.cnf` from the item row; its sha256/16 is logged; `xccl c.cnf | lrat-check c.cnf`.
The first line of the file, `c xccl-item p=13 c=… fix=… forb=…`, describes the item for xccl (lrat-check skips comment
lines before `p cnf`). xccl rebuilds the canonical CNF of that header in memory and compares it clause by clause with
the file (exit 5 on any difference, before the search), so its hint ids refer to exactly the clause numbering of the
file lrat-check reads. The canonical order is documented in the header of `xccl.c` and in `dcnf.py` (units in listed
order; lines (a, b) lexicographic, ALO then the 5-subsets in colex order; columns μ ascending, AtMost then AtLeast,
subsets in colex order). Robustness: the CNF is built once, by the independent builder, and the same file is checked;
a numbering disagreement can only make lrat-check fail, never verify a wrong CNF. Acceptance rebuilds every CNF with
dcnf.py from the mkcaseq row and compares the sha. (Rejected alternative: xccl writes its own CNF and a set comparison
with dcnf's; it puts xccl's writer into the trust base, or needs a second comparison step per item.)
Test (a) checks dcnf.py against `xccl -w` (from an xcc input written independently in the test, byte-identical) and
against a third, set-based builder in the test, on 8-26 #0, 9-29 #0, #2417, #4619 and one item each of 7-25, 8-27, 11-34.

## 5. Files
- `xccl.c` (+ `Makefile`): search and proof; `xccl ITEM.cnf > proof`, `xccl -n ITEM.cnf` (check only),
  `xccl -w OUT.cnf [-n] < item.in` (xcc input format), `--version`. Exit 0 refuted, 4 RELAXED-SAT (prints `c SOL …` on
  stdout and `RELAXED-SAT SOL mu,z …` on stderr), 1 usage, 2 internal, 3 contradictory units, 5 CNF not canonical,
  6 id overflow. Behaviour of the exploration version kept (same branching and proof steps; output buffered; it now
  reads the CNF instead of writing it).
- `dcnf.py`: the CNF (`dcnf.py K S TYPE M T B2 B3 t Z`, `--idx K S IDX`, `--sha`, `--p 11` for q = 11 tests).
- `tools.sh`: builds xccl and the pinned lrat-check (from `$TOOLS/drat-trim`'s checkout if it is at the pin, else a
  clone), prints `TOOLS …` lines (source sha16, binary sha16, commit).
- `run_item.sh K S IDX TYPE M T B2 B3 t Z`: one line
  `XITEM case idx type M;T;B2;B3 t Z verdict sha16_cnf nodes lrat_verdict search_s check_s` (tabs); verdict UNSAT only if
  lrat-check printed `c VERIFIED` and xccl exited 0; RELAXED-SAT adds RSOL, RSOL-VERIFY and (verify OK) MODEL lines.
  search_s / check_s: wall seconds from the start until xccl / lrat-check exit (they run piped, so they are close).
- `run.sh <chunk> <chunks>` (env CASE=K-S, DIR, PAR 4, XC 3600 s per item, BUDGET 16800 s), `mkdir_case.sh K S` →
  `compute/x<K><S>/run.sh` (compute.yml name `x<K><S>`), `../x929/` for 9-29.
- `accept.py k s <logs> [--subset …]`: plan check, pinned-checker TOOLS line, every idx UNSAT + `c VERIFIED` with the
  row's data, CNF sha rebuilt by dcnf.py; MODEL/RSOL/RELAXED-SAT/ANOMALY lines and conflicting duplicates rejected.
- `test_xcc.py [--skip-long]`: tests (0), (a)–(e) of its docstring; ALL TESTS PASSED (2026-12-09, 4 min 42 s here,
  2 min with --skip-long).

## 6. Measurements (this container: 4 cores shared, load ≈ 7–9, nice 10)
| item | nodes | xccl+lrat-check (piped, wall) | previous route |
|---|---|---|---|
| 8-26 #0 (rep 1, t 2, Z 1,2,3) | 1,345,226 | 19.8 s | kissat + drat-trim: drat-trim alone 494 s |
| 9-29 #2417 (t 3, Z 9,10,12) | 12,470,533 | 178.2 s, 167.1 s (two runs) | kissat + drat-trim ≈ 5,000 s (exploration) |
| q = 11 (4,21) Klein items | 15,515 | 0.4 s (RELAXED-SAT, model verified) | |
xccl alone on 9-29 #2417 (exploration build, output to /dev/null): 68 s CPU; lrat-check is the larger share.
The exploration measured xcc node counts of other cases (`wave2/dual/res_xcc*.txt`): up to 2.6·10⁸ nodes (11-34) for
the variant with Hall pruning; xccl has no v4/Hall pruning, so node counts of hard items are larger. Calibrate per case
before a full run (open question 1).

## 7. Open questions
1. Cost per case: only two p = 13 items measured end to end. A calibration run (a few hundred items per case, e.g.
   through todo.txt) should precede full runs; items beyond XC = 3600 s come back TIMEOUT and need another route.
2. lrat-check is now a second checker in the trust base (drat-trim was the only one so far). Its source is small
   (509 lines); a review of it, or a second LRAT checker (e.g. cake_lpr) on a sample, would strengthen the claim.
3. The relaxation is argued in §2 and checked clause by clause by UP for one item (8-26 #0) and on units, columns and a
   sample for 9-29 #2417; a check over more items is cheap (about a minute per item in Python here) if a reviewer wants it.
