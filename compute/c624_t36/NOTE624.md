# Case 6-24 of PG(2,13) (k = 6, s = 24): notes of this session (2026-12-04)

Status: **not closed.** What follows is proved (exact checks in `facts624.py`) or measured.

## 1. Facts (double counting only; `facts624.py` checks each by brute force)
S minimal cap-4, |S| = 24, k = max_{P in S} v4(P) = 6, notation of results/counting/NOTE.md.
- F1 (deficit). Σ_{P∈S} v4(P) = 4 t4 and v4 ≤ 6 on S, so Σ_{P∈S} (6 − v4(P)) = 144 − 4 t4.
  t4 = 36 ⇔ every point of S lies on exactly six 4-secants; t4 = 35 ⇔ deficit 4.
- F2. A point of S with v4 = 6 has type a = (3,5,0,6), b = (4,3,1,6) or c = (5,1,2,6) (E0). So for v4 = 6:
  type c ⇔ v1 = 5 ⇔ at least 5 tangents.
- F3. t4 = 36 forces t = (117,15,15,36) and (E1) gives (a,b,c) ∈ {(0,3,21), (1,1,22)}: at least 21 points of type c,
  at most 3 others. (Agrees with the 425 level-2 survivors: S-parts {4:1,8:1,10:22} and {8:3,10:21}.)
- F4. t4 = 36: every outside point has v2 + 2v3 + 3v4 = 10, so v4 ≤ 3, and (E1),(E2) give 60 ≤ n3 ≤ 69 outside points
  with v4 = 3, all of type (10,1,0,3) (one 2-secant, no 3-secant).
- F5. t4 = 36, (E3) on a 4-secant: its 10 outside points have v4 ∈ {1,2,3} summing to 25: 5 to 7 of them are of type
  (10,1,0,3).
None of F3–F5 is contradictory on its own (level 2 is integer-feasible).

## 2. SAT encoding `gen624.py` (base = gen_cube.py with --drop pt,t4, same point variables)
Added clauses, each implied for every normalised minimal cap-4 set in the stated situation:
- `--def D`: Σ_{P∈S} min(D, 6 − v4(P)) ≤ D. Implied by F1 whenever t4 ≥ 36 − D/4. D = 0: every point of S has v4 = 6
  (t4 = 36). D = 4 covers t4 ∈ {35, 36}; D = 12 covers t4 ≥ 33.
- `--tan m`: every point of S on ≥ m tangents. m = 3 = 2q+1−s is the Blokhuis–Brouwer bound (1986) = Lemma P (P1).
- `--ctan 5 --nonc 3` (only with D = 0): P0 and all points of S on L1 ∪ L2 have ≥ 5 tangents; at most 3 points of S
  have < 5 tangents. Justification: by F3 choose P0 of type c in ENCODING.md §5 step 1 (any point has v4 = 6 = k).
  The six 4-secants through P0 carry 18 further points of S, at most 3 not of type c, so at least three of these lines
  are entirely of type c; choose L1 and L2 among them (steps 2 and 5 allow any 4-secant through P0). Types are
  collineation invariant, so the --l1 symmetry t ↔ 1/t (diag(1,1,1/t) fixes L1, L2 as sets) and the --p0 split are
  unchanged. By F2, type c ⇔ ≥ 5 tangents.
Soundness tests (`test624.py`, `test624c.py`): every sampled normalisation of Klein's 21-set (q = 11, k = 4, D = 0,
all v4 = 4) and of the five PG(2,7) cap-4 sets in results/ satisfies the CNF with the exact D, tangent minimum, l1/p0
subcase, ctan and nonc; tightening D, tan, ctan or nonc by one rejects them (the clauses are not vacuous).

- `--pencil "M;T;B2;B3"` (with D = 0): the sizes of all 14 lines through P0 are fixed (L0 tangent, slopes M ∪ {0,1}
  4-secants, T tangents, B2 2-secant, B3 3-secants). Justification: P0 of type c (F3) has pencil 5/1/2/6. The pencil map
  of the normalising collineation depends only on the frame (L0, L1, L2) (ENCODING.md §5: steps 3, 4, 6 fix every line
  through P0) and is the Möbius map L0, L1, L2 ↦ ∞, 0, 1; every frame (L0 tangent, L1 ≠ L2 four-secants) is reachable.
  Choose the frame whose string (size of y = μx, μ = 2..12) is lexicographically minimal. `pencilreps.py` lists the
  pencils kept: **236 of the 34,650** (= 330 choices of M × 105). The l1 symmetry diag(1,1,1/t) fixes every line through
  P0, so t ∈ {2,3,4,5,6,12} stays valid: t4 = 36 ⇔ 236 × 6 = 1,416 subcases (instead of 330 × 6 = 1,980 with the other
  7 slopes free). `pencilreps.py` self-tests that its frame map is a Möbius map onto (∞,0,1).
- `--trip` (experimental, D = 0, F4/F5): outside points v4 ≤ 3, every 4-secant has ≥ 5 outside points with v4 ≥ 3. Not
  tested on real sets (the constants are specific to 6-24); no result depends on it.
Encoding tests: `test624p.py` (--pencil: actual pencil accepted, swapped pencil rejected, Klein + q7_cap4).

## 3. Level-3 counting (pencil compositions), negative
`pencil3.py`: every point type of the first 5 t4=36 survivors has an integer pencil (14 admissible line compositions
through it partitioning the other points). `colgen3.py`: LP with line compositions y and pencil compositions z (flags
coupling, column generation with MILP pricing) is **LP-feasible** for t4=36 survivor 1 and the first 10 t4=35
survivors (floats, screening only). So the linear level-3 relaxation does not kill these x either.

## 4. Measurements (this machine, shared, ≤ 2 cores, cadical 3.1.0 / kissat, wall clock)
- whole case D=0 (`--def 0 --tan 3`, no split): kissat and cadical, no verdict in 900 s.
- subcase D=0 `--ctan 5 --nonc 3 --l1 2 --p0 2,3,4,5`: cadical default no verdict at ~600 s; cadical `--unsat`
  no verdict after 32 CPU-min (killed at 37 min wall); kissat default no verdict in 900 s; with `--trip` no verdict in 10 min.
- 8 random (l1, M) subcases (D=0, ctan/nonc): none solved within 60 s each.
- fully typed canonical pencil subcases (rep 1, l1 = 2): no verdict in 900 s.
Conclusion: no subcase finished. If the 1,416 subcases behave like the measured ones, a DRAT proof of t4 = 36 alone
needs more than 1,416 × 15 min ≈ 350 CPU-hours (an extrapolation, not a measured bound).

## Running on GitHub Actions
`compute.yml` with name `c624_t36`, tools `yes`. `run.sh` prints one `ITEM` line per item (index, rep, l1, pencil,
solver verdict, drat-trim line, times, sha256 prefixes). `todo.txt` restricts the run to a list of indices; the first
run is a calibration sample of 49 items (every 29th index) with a 3,600 s solve cap. Only `s UNSATISFIABLE` with
`s VERIFIED` closes an item; t4 = 36 is closed only when all 1,416 items are. Tests: `python3 test624.py`,
`test624c.py`, `test624p.py`, `facts624.py` (all pass locally on Klein's 21-set and the PG(2,7) cap-4 sets).
