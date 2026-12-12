# The xcc route: exact-cover search with an LRAT refutation of the direct CNF (compute/xcc, 2026-12-09)

Status: **in use: 9-29, 7-25, 7-26, 7-27, 7-28, 8-27, 8-28, 8-29, 8-30, 8-31, 9-30, 9-31, 9-32, 10-32, 10-33 and 11-34 closed by this route (see `results/q13_cap4_status.md`).** Items are the rows of `../allt4q/mkcaseq.py k s`
(same index map; 9-29: `../x929/items.sha` = `../c929_q/items.sha`). An item counts as closed only with an XITEM line
`UNSAT … c VERIFIED s VERIFIED` (the proof checked by BOTH pinned checkers of §3, all guards of §3 met) on the CNF whose
sha is logged and which acceptance rebuilds.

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
**Independent review (2026-12-09): sound.** A reviewer with own code (own PG(2,p), own normal-form frame map) rebuilt the
direct CNF from projective lines for 15 p = 13 rows (9-29 #2417 and rows of 7-25, 8-31, 7-27, 9-31) and 36 p = 7 / 11
items: equal to xccl's as clause sets; 1,224 normal forms of the known q = 7 and q = 11 sets and 5,776 renormalised q = 7
models violate 0 clauses of their own item CNF; point drops/additions are always rejected. Caveat taken over: `mkcol2.py`
(exploration) hard-codes p = 13, ignores the type and has a `noZ` relaxation; it is not used here (dcnf.py checks the row
against (k, s) and has no such flag).

## 3. Trust base, checkers and guards
**Defect of the unpatched lrat-check (found in review, 2026-12-09).** lrat-check of the drat-trim distribution, commit
`2e3b2dc0ecf938addbd779d42877b6ed69d9a985` (`lrat-check.c` sha256 `bf07c2ac96b9035d…`), does NOT require a lemma's hints
to reach a conflict: when the hints run out without a conflict, `checkRedundancy` returns SUCCESS and `checkClause`
accepts the lemma whenever the negated pivot was never introduced (the strict test on its line 161 is commented out).
For the empty clause the pivot is 0 and that test always passes, so **any empty-clause line is accepted**:
`p cnf 1 1 / 1 0` with the proof `2 0 0` gives `c VERIFIED`, exit 0, and so do xccl proofs whose root line lost some or
all of its hints, or a half proof with `id 0 0` appended. (Non-empty xccl lemmas were in practice checked as RUP, since
every variable occurs in both polarities; the gap is exactly the root step, i.e. xccl's top-level case split.) An earlier
version of this note said lrat-check prints `c VERIFIED` iff it derived the empty clause; that was wrong. **Every verdict
obtained with the unpatched checker (wave-2 9-29 #2417, 202 s; the first version of this directory) is void and has been
or must be re-run.** (The wave-2 run also had xccl write the CNF while lrat-check read it, a race.)

**Checkers now used, both on every item, both required** (`tools.sh`, `run_item.sh`: `xccl c.cnf | tee fifo |
lrat-check-strict c.cnf`, `lrat-trim --rup -S --no-trim -q c.cnf fifo`):
- **lrat-check-strict** = the pinned `lrat-check.c` + `lrat-check-strict.patch` (79 lines; patched source sha256
  `e22e60b14e4232d0…`), built `gcc -std=c99 -DLONGTYPE -O2` (drat-trim Makefile flags). The patch: every lemma must be
  RUP along its hints (hints ending without a conflict = failure; minimal fix = uncommenting line 161); RAT hints
  rejected (xccl never writes them); hint and deletion ids bounds-checked (unknown id = error instead of an out-of-bounds
  read); lemma ids strictly increasing; deleting an unknown or deleted id is an error; the number of CNF clauses read
  must equal the `p cnf` header and the CNF must be fully parsed; unparsed proof text is an error.
- **lrat-trim** 0.2.1-rc3 (Armin Biere), `test/cnf/lrat-trim.c` of CaDiCaL commit `e4d9bd93af444c6575a908a24da2c4130cb2a1c7`
  (sha256 `16236d5af885f24a…`), in streaming forward mode without trimming (`-S --no-trim`, ~28 MB; the default trimming
  mode keeps the whole proof in memory), `--rup`. Verdict: exit 20 and `s VERIFIED` (it exits 0 with no verdict on an
  empty or truncated proof). An independent code base, so a single checker bug does not close an item.
Both pins are checked by source sha in `tools.sh` (it uses `$TOOLS/drat-trim` / `$TOOLS/cadical` if they are at the pins,
else clones and checks out the pins; compute.yml itself clones HEAD unpinned).

**Guards in run_item.sh (verdict UNSAT only if all hold):** no timeout (exit 124/137); xccl exit 0 and its stderr has
`CNF matches the canonical CNF` and `refuted (empty clause emitted)`; lrat-check-strict exit 0, exactly one line
`c VERIFIED` and no line containing NOT VERIFIED / FAILED / ERROR / WARNING / STRICT; lrat-trim exit 20 and
`s VERIFIED`; and the count check: lrat-check-strict's `Added clauses` minus the CNF clause count equals xccl's node count
and `Deleted clauses` = nodes − 1 (one lemma per search node; for 9-29 #2417: 12,695,478 − 224,945 = 12,470,533 and
12,470,532). Otherwise TIMEOUT / RELAXED-SAT / ERROR-xccl<rc> / ANOMALY-xccl<rc> / CHECK-FAIL-<what>, with an XGUARD line
of the raw exit codes. Tests (c) and (f) of `test_xcc.py` run all review tampers against both checkers and fake xccl
binaries (root hints removed, only an empty clause, misreported node count, missing messages) through `run_item.sh`,
also with the unpatched checker plugged in: none gives UNSAT.

**Trust base.** The two checkers above (an item needs both); `dcnf.py` (the CNF; ~100 lines of Python, §1); the
`mkcaseq.py` rows (allt4q, reviewed); the argument of §2 and the allt4q coverage argument it rests on (typeprune plan,
harditems Lemma 2.3); the integrity of the CI job logs (proofs are streamed, never stored). **Not trusted:** xccl.c; its
proof is checked against the file built by dcnf.py. The CNF is bound by its sha: the checkers read numbers with `%i`
(lrat-check: a leading 0 would mean octal) and xccl with `%d`; only dcnf.py's plain-decimal output, rebuilt at
acceptance, guarantees they read the same formula. Clause ids are C `int` in lrat-check: xccl aborts (exit 6) past
2·10⁹ ids.

**Known defect of lrat-check-strict: heap overflow on long lemmas (found by the 2026-12-10 audit,
`notes/research/2026-12-10_q13_audit/report.md`, S3; documented, not fixed: the checker stays pinned).** In
`addClause` of the pinned source (patched sha256 `e22e60b14e4232d0…`; the line is not touched by
`lrat-check-strict.patch`), `if (tableSize + size >= tableAlloc) tableAlloc = (tableAlloc * 3) >> 1;` grows the
clause table once, by half, and then writes `size + 1` ints (the literals and a terminating 0). If
`size + 1 > tableAlloc/2` this writes past the end of the heap block. The literal count of a lemma is not bounded:
duplicate literals and literals of variables above `nVar` are accepted by the parser (the mask arrays grow, the table
does not grow enough). An adversarial proof with one very long lemma therefore has undefined behaviour (the audit
reproduced the overflow under AddressSanitizer). Why this cannot affect an accepted result:
- *Both checkers are required.* An item is UNSAT only if lrat-trim (an independent code base, pinned, streaming
  forward mode with `--rup`) also exits 20 with `s VERIFIED` on the same proof stream and the same read-only `c.cnf`
  (run_item.sh guards above; accept.py requires the verdict line of every item). The defect is in lrat-check-strict
  only. A wrong UNSAT would need lrat-trim to accept an invalid proof as well; so for any proof, honest or not, the
  soundness of an accepted item rests at worst on lrat-trim alone, which is the property claimed for the two-checker
  design ("a single checker bug does not close an item").
- *Honest proofs cannot reach the defect.* The direct CNF has nVar = 169 variables and no auxiliary variables (§1), and
  a clause with more than 169 distinct literals over 169 variables is impossible; xccl's lemmas are negated partial
  assignments of the 169 point variables, so `size` ≤ 169 (the audit observed at most 169). The table starts at
  `tableAlloc = 2·nCls` ints, about 4.4·10⁵ for the direct CNFs (≈ 2.2·10⁵ clauses), and only grows, and before each
  addition `tableSize ≤ tableAlloc`; so one growth by `tableAlloc/2 ≥ 2.2·10⁵ > 170` ints always suffices and nothing
  is written out of bounds. A proof that does trigger the overflow is not an xccl proof; it can only come from a
  defective or tampered xccl, and then lrat-trim still has to accept it.
- The count guard (lemmas = xccl nodes) and the CNF hash checks are unaffected.
A fix (grow the table in a loop, reject duplicate literals and lemmas longer than `nVar`, an ASan test in test_xcc.py)
would change the pinned checker and the source sha checked by tools.sh, so it is left for a future pinned version;
results already accepted do not need it, by the first point above.

**Input isolation (final review, F1).** run_item.sh hashes c.cnf, makes it read-only, gives xccl a private copy x.cnf, lets
the two checkers read c.cnf, and re-hashes c.cnf after the run (CHECK-FAIL-cnf-changed otherwise). So xccl is untrusted for its
proof and cannot alter the CNF the checkers read without being detected. accept.py also requires each log's
`TOOLS dcnf <sha> run_item <sha>` line to equal the current files (F2). Logs are collected with `collect.sh <run> <dir>`,
which strips GitHub's timestamp prefixes (F3).

## 4. Design: which CNF the checkers read
`run_item.sh`: `dcnf.py` writes `c.cnf` from the item row; its sha256/16 is logged; `xccl c.cnf | tee fifo |
lrat-check-strict c.cnf` and `lrat-trim … c.cnf fifo`.
The first line of the file, `c xccl-item p=13 c=… fix=… forb=…`, describes the item for xccl (lrat-check skips comment
lines before `p cnf`; so does lrat-trim). xccl rebuilds the canonical CNF of that header in memory and compares it clause by clause with
the file (exit 5 on any difference, before the search), so its hint ids refer to exactly the clause numbering of the
file lrat-check reads. The canonical order is documented in the header of `xccl.c` and in `dcnf.py` (units in listed
order; lines (a, b) lexicographic, ALO then the 5-subsets in colex order; columns μ ascending, AtMost then AtLeast,
subsets in colex order). Robustness: the CNF is built once, by the independent builder, and the same file is checked;
a numbering disagreement can only make the checkers fail, never verify a wrong CNF. Acceptance rebuilds every CNF with
dcnf.py from the mkcaseq row and compares the sha. (Rejected alternative: xccl writes its own CNF and a set comparison
with dcnf's; it puts xccl's writer into the trust base, or needs a second comparison step per item.)
Test (a) checks dcnf.py against `xccl -w` (from an xcc input written independently in the test, byte-identical) and
against a third, set-based builder and a fourth one built from the projective plane (lines by incidence, no affine line
formula), on 8-26 #0, 9-29 #0, #2417, #4619 and one item each of 7-25, 8-27, 11-34.

## 5. Files
- `xccl.c` (+ `Makefile`): search and proof; `xccl ITEM.cnf > proof`, `xccl -n ITEM.cnf` (check only),
  `xccl -w OUT.cnf [-n] < item.in` (xcc input format), `--version`. Exit 0 refuted, 4 RELAXED-SAT (prints `c SOL …` on
  stdout and `RELAXED-SAT SOL mu,z …` on stderr), 1 usage, 2 internal, 3 contradictory units, 5 CNF not canonical,
  6 id overflow. Behaviour of the exploration version kept (same branching and proof steps; output buffered; it now
  reads the CNF instead of writing it).
- `dcnf.py`: the CNF (`dcnf.py K S TYPE M T B2 B3 t Z`, `--idx K S IDX`, `--sha`, `--p 11` for q = 11 tests).
- `tools.sh`: builds xccl, lrat-check-strict (pinned source + `lrat-check-strict.patch`) and lrat-trim (pinned), plus
  the unpatched lrat-check for the defect test; prints `TOOLS …` lines (commit, source sha16, binary sha16).
- `run_item.sh K S IDX TYPE M T B2 B3 t Z`: one line
  `XITEM case idx type M;T;B2;B3 t Z verdict sha16_cnf nodes lrat_verdict trim_verdict search_s check_s` (14 fields,
  tabs); verdict UNSAT only under the guards of §3; RELAXED-SAT adds RSOL, RSOL-VERIFY and (verify OK) MODEL lines.
  search_s / check_s: wall seconds from the start until xccl / the later checker exits (they run piped, so they are close).
- `run.sh <chunk> <chunks>` (env CASE=K-S, DIR, PAR 4, XC 3600 s per item, BUDGET 16800 s), `mkdir_case.sh K S` →
  `compute/x<K><S>/run.sh` (compute.yml name `x<K><S>`), `../x929/` for 9-29.
- `accept.py k s <logs> [--subset …]`: plan check, TOOLS lines of both pinned checkers, every idx UNSAT + `c VERIFIED`
  + `s VERIFIED` with the row's data, CNF sha rebuilt by dcnf.py; MODEL/RSOL/RELAXED-SAT/ANOMALY lines, conflicting
  duplicates and 13-field lines (unpatched-checker version) rejected. `--drop d1|d1m1|d1r11d|d1m1r11d` (rule D1,
  `../allt4q/dropd1.py`) or `--drop d1o|d1or11d` (rule D1o, `../allt4q/dropd1o.py` alone with its pinned key table, both
  shas printed; run dirs `../y<KS>/`): the dropped items need no XITEM line.
- `test_xcc.py [--skip-long]`: tests (0), (a)–(f) of its docstring; ALL TESTS PASSED (2026-12-09: 74 checks in full,
  72 with --skip-long; with (g), accept.py --drop d1o on the 11-34 logs: 78 with --skip-long).

## 6. Measurements (this container: 4 cores shared with other jobs, load ≈ 10–13, nice 10)
Smoke run with both checkers (`run_item.sh`, 2026-12-09; every line UNSAT, `c VERIFIED`, `s VERIFIED`, all guards met;
`accept.py --subset` ACCEPTED for each case). CPU = user + sys of xccl + lrat-check-strict + lrat-trim together.
| item | nodes | CPU | wall (loaded) |
|---|---|---|---|
| 9-29 #0 (t 2, Z 1,2,3) | 14,749,428 | 144.7 s | 278 s |
| 9-29 #2417 (t 3, Z 9,10,12) | 12,470,533 | 122.6 s | 269 s |
| 9-29 #2358 (t 3, Z 4,9,10) | 12,707,184 | 137.7 s | 237 s |
| 9-29 #3070 (t 3, Z 8,9,10) | 12,947,672 | 135.4 s | 196 s |
| 9-29 #3428 (t 2, Z 3,8,11) | 13,075,324 | 130.3 s | 189 s |
| 8-26 #0 | 1,345,226 | 12.0 s | 15 s |
| 7-25 #71104 | 668,922 | 5.9 s | 7 s |
| 8-27 #24303 | 2,214,301 | 20.7 s | 28 s |
(9-29 #2358, #3070, #3428 drawn with seed 20261209; 7-25 and 8-27 items likewise; log: `smoke_20261209.txt`.) Previous route for comparison:
8-26 #0 drat-trim check alone 494 s; 9-29 #2417 kissat + drat-trim ≈ 5,000 s (exploration). The 9-29 items so far are
uniform (12–15·10⁶ nodes, ≈ 135 CPU s); the exploration's xcc node counts of other cases (`wave2/dual/res_xcc*.txt`) reach
2.6·10⁸ (11-34, xcc2 with Hall pruning switched off; round-2 measurements found Hall/flow/LP bounds fire only on small subtrees and do not pay off), so calibrate per case (`compute/x929cal`: 64 random 9-29 items).

xccl 1.2 (2026-12-09; branching heuristics + shortened lemmas with backjumping): same canonical CNF and `-n`/`-w`
behaviour, same run_item.sh guards (the `nodes` field now counts emitted lemmas). On 9-29 / 8-27 / 11-34 items, full
check (xccl + both checkers) 3.8–5x less CPU, proofs 3–4x smaller; every proof `c VERIFIED` and `s VERIFIED`. Adversarial
check: 4 Klein q=11 controls RELAXED-SAT, 300 instances satisfiable by construction all SAT, 500-item differential fuzz
against 1.0 with 0 discrepancies. Logs produced by 1.0 stay acceptable (accept.py pins run_item.sh, dcnf.py, the checkers).

xccl 1.3 (2026-12-09; folded forced chains): one lemma per search FRAME instead of per node. A frame follows forced
nodes (an unmet line with one alive point, or a column with alive = need) and the last child of every branching node
without recursion; its lemma replays the frame's derivation from the top state, writing only the facts the final
conflict needs, so 1.2's shortened lemmas and backjumping are kept. `nodes N` is still the number of lemmas emitted and
every lemma but the root is deleted once, so the guards Added − CNF = nodes and Deleted = nodes − 1 hold unchanged
(run_item.sh's comment "one lemma per node" now reads "one lemma per frame"; the file is left unchanged because its sha
is bound into the logs). Canonical-CNF code and `-n`/`-w` identical to 1.2. About 3.1x fewer lemmas, proofs 48–51%
smaller, full-check CPU 0.54–0.63 of 1.2 on 25 items from 11 cases, checker memory 2–4x lower on large items.
Adversarial checks (round 2): test_xcc.py full suite ALL TESTS PASSED; differential fuzz vs 1.0/1.2 (seeds 13, 2026,
777; 1,300 items) 0 discrepancies; ASan+UBSan fuzz 250 items clean; satisfiable-by-construction instances 800/800
RELAXED-SAT; Klein q=11 4-21 control (360 items) verdicts identical to 1.2 (356 UNSAT, 4 RELAXED-SAT with checked
models). Logs from 1.0, 1.2 and 1.3 are all acceptable (accept.py does not depend on the xccl version).

## 7. Open questions
1. Cost per case: eight p = 13 items measured end to end (§6). A calibration run (`compute/x929cal`, or a todo.txt
   sample per case) should precede full runs; items beyond XC = 3600 s come back TIMEOUT and need another route.
2. The route rests on two LRAT checkers that are new to the project (drat-trim was the only checker so far): the
   patched lrat-check (509 + 79 lines, reviewed; the review found the defect of §3) and lrat-trim (not line-reviewed
   here; it rejected every tamper of the review). A formally verified checker (cake_lpr) on a sample would add more.
3. The relaxation is argued in §2 and checked clause by clause by UP for one item (8-26 #0) and on units, columns and a
   sample for 9-29 #2417; a check over more items is cheap (about a minute per item in Python here) if a reviewer wants it.
