# q = 13, case 9-29, all t4 at once (k = 9, s = 29): the split of ../c826_all with P0 of type (4,1,0,9) (2026-12-08)

Status: **prepared; review and calibration before the full run (DISPATCH.md).** 4,620 SAT items; if all are
`s UNSATISFIABLE` with drat-trim `s VERIFIED`, case 9-29 (t4 window [48, 61], `src/gen_cube.py 13 --list`) is closed for
every t4. Reviewers: see §5 (agents, programs; no human referee).

## 1. Why the split is exhaustive (same argument as ../c826_all §1, ENCODING.md §20)
Setting: S a **minimal** cap-4 blocking set of PG(2,13) (ENCODING.md §3) with |S| = 29 and k = max_{P∈S} v4(P) = 9.
- **P0.** P0 ∈ S with v4(P0) = 9 (ENCODING.md §5 step 1). k = 9 is the largest k with 1 + 3k ≤ s = 29, so case 9-29
  means max v4 = 9 exactly; the CNF has exactly 9 four-secants through P0 and v4 ≤ 9 at every other S-point.
- **Type of P0.** v1 + v2 + v3 + v4 = 14 and v2 + 2v3 + 3v4 = 28 give, with v4 = 9, v2 + 2v3 = 1: **type (4,1,0,9)**
  (9 four-secants, 4 tangents, 1 two-secant, 0 three-secants), whatever t4, t3 and the other types are.
- **Pencil.** Normal form (ENCODING.md §5): L0 a tangent at P0 -> x = 0, L1, L2 four-secants -> y = 0, y = x; the other
  11 lines through P0 (slopes 2..12) carry 7 four-secants, 3 tangents, 1 two-secant. Of the 1,320 such labelings, the 7
  lex-min representatives under the frame changes (PGL(2,13) on the pencil) are `reps.txt` = `pencilreps826.py 7 3 1 0`
  (orbit check `--orbits`: 7 orbits, all 1,320 labelings covered). Independently (reviewer, own PGL(2,13), 2,184
  Möbius maps): Burnside and union-find over all 10,010 labelings of PG(1,13) with 4 tangents, 1 two-secant, 9
  four-secants give 7 orbits, sizes 546, 728, 1,092, 1,092, 2,184, 2,184, 2,184; the normalised members per rep are
  144, 96, 72, 288, 144, 288, 288 (sum 1,320), and min over all frames gives exactly the 7 strings of reps.txt.
- **t = l1 ∈ {2,3,4}** (Lemma R4, ENCODING.md §12.4; minimality is used only here and in normal-form step 4, for a
  tangent M1 at whichever point of S ∩ L1 \ {P0} becomes Q1; L0 exists because v1(P0) = 4) and **Z** (§9): all 220 3-subsets
  of {1..12}. idx = ((rep − 1)·3 + pos(t))·220 + pos(Z), 7 × 3 × 220 = 4,620 items.
None of these steps uses t4 or the value of s beyond the type equations; they are the steps reviewed for 8-26.

## 2. Encoding
`gen826all.py` is a byte copy of ../c826_all/gen826all.py (generic in p, k, s; reviewed there). run.sh: `gen826all.py 13 9
29 --p0type 4,1,0 --l1 t --l2 Z --p0 M --pencil "M;T;B2;-"`: base CNF (1 ≤ |ℓ ∩ S| ≤ 4, y_ℓ ⇔ |ℓ ∩ S| = 4, normal-form
units, exactly 9 four-secants through P0, v4 ≤ 9 at every other S-point, |S| = 29), the type of P0 and the split. No
t4, no t3: for each item the clause list is a proper prefix of the CNF with `--t4 T` (T = 48, 55, 61, 50 tested), so
UNSAT here gives UNSAT for every t4.

## 3. Tests and measurements
- `python3 compute/c929_all/test929all.py`: byte copies, reps reproduced + orbit check, unique P0 type, index map
  identical in run.sh / accept929all.py / rehash929all.py and bijective, relaxation prefix (ALL TESTS PASSED, 3 s).
- `python3 compute/c929_all/testcli929.py` (reviewer agent): the run.sh option set through the CLI on real cap-4 sets
  (q = 7 test sets, PG(2,7), PG(2,11)): every sampled normal form satisfies its CNF, wrong t / Z / s variants are
  rejected (ALL CLI SOUNDNESS CHECKS PASSED, 28 s). Includes q = 7 sets with v2 + 2v3 = 1 at P0 (types (1,1,0,6)).
- Inherited text: gen826all.py prints the header `c gen724` and its docstring mentions s = 26 options;
  pencilreps826.py's usage line says pencilreps724.py. Byte copies, kept unchanged; none of it applies here.
- Local cost probe (../probe_929_1032/MEASURE.md): kissat 805-1,340 s per item, drat-trim 1,417-1,967 s, proofs
  0.84-1.17 GB; item 4000 `s UNSATISFIABLE` + `s VERIFIED`.

## 4. Reproduce and accept
    TOOLS=<dir with kissat, drat-trim> bash compute/c929_all/run.sh <chunk> <chunks>
    python3 compute/c929_all/accept929all.py <files with ITEM lines>     # ACCEPTED iff 4,620/4,620 UNSAT + VERIFIED
    python3 compute/c929_all/rehash929all.py <items file> [jobs]         # rebuild every CNF, compare sha256/16

## 5. Review (2026-12-08)
Three skeptic agents (programs; lenses mathematics, encoding, pipeline): **not refuted**, no blocker.
- Mathematics: type, pencil count and orbits (independent PGL(2,13)), R4 for p = 13, Z, case meaning re-derived;
  end-to-end normal-form test on PG(2,7) analogues with s − 1 − 3k = 1. Minor wording fixes applied (§1).
- Encoding: every clause of the run.sh option set holds on case-9-29 normal forms; no 8-26 option is active.
  Added its CLI soundness test as `testcli929.py`.
- Pipeline, two majors, fixed: (1) `rehash929all.py` now reads the same lines as `accept929all.py` (UNSAT + VERIFIED
  only) and flags two verified lines for one index with different CNF hashes; (2) run.sh prints the repo commit, the
  sha of gen826all.py / reps.txt and the commit of the kissat and drat-trim builds in every job log (tools are built
  from upstream HEAD; rehash929all.py ties every verdict to the CNF this repository generates). Minors: BUDGET lowered
  to 9,000 s; Actions is ≈ 1.5x slower than this machine, so chunks are sized from the calibration run (DISPATCH.md);
  a `s NOT VERIFIED` line stays BAD in accept929all.py on purpose (investigate, never overwrite).
