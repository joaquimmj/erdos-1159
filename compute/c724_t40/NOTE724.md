# q = 13, case 7-24, t4 = 40 only (k = 7, s = 24): structure, encoding, measurements (2026-12-04)

Scope: **only t4 = 40** of case 7-24. The other t4 values of 7-24 (33, 35, 36, 37, 38, 39) are untouched and remain open.
Status: **not closed.** 18 sub-sub-cases closed locally with drat-trim `s VERIFIED` (a sample, see §5); the full split has
50,160 items, prepared as a GitHub Actions experiment (`compute/c724_t40/run.sh`), not dispatched.

## 1. Counting facts (exact)
S minimal cap-4, |S| = 24, k = max_{P∈S} v4(P) = 7, t4 = 40. Then t = (113, 27, 3, 40) (unique solution of §1 of
ENCODING.md). `l2bb.py 7 24 40` without LEMMAS lists **19** integer level-1 type vectors x, and `verify_l2bb.py`
(stdlib, Fraction) checks that its branch-and-bound tree is exhaustive (`unconditional (no lemma filters)`; 1 of the 19 has a
verified level-2 Farkas certificate, 18 are LP-feasible). With LEMMAS=1 the list is **15** x, all level-2 LP-feasible (the
15 survivors). `facts724.py l2nl.json l2.json` asserts, over **all 19** lemma-free x (integer checks only):
- F1: every S-point has v4 ≥ 5 (so v4 ∈ {5,6,7} on S).
- F2: every outside point has v4 ≥ 1 (and v4 ≤ 3 by (E0): v2 + 2v3 + 3v4 = 10).
- F3: at least 13 S-points have type (v1,v2,v3,v4) = (5,2,0,7).
- F4/F6: #(S-points with v4 = 5) + #(outside points with v4 = 1) = 1 exactly (so at most one S-point with v4 = 5).
- F5: Σ_{P∈S} (7 − v4(P)) = 168 − 4·40 = 8 (this one is just (E1)).
- F7: 82 ≤ #(outside points with v4 = 3) ≤ 83.
F6, F7 also follow by hand: with n_j outside points of v4 = j ∈ {1,2,3}, n5 = #S-points with v4 = 5, (E1),(E2) give
Σ n_j = 159, Σ j n_j = 14·40 − 160 = 400, Σ C(j,2) n_j = C(40,2) − (456 + n5); hence n1 = 1 − n5, n3 = 83 − n5.
- The union of S-types over the 19 x is {(1,8,0,5), (2,6,1,5)} ∪ U15 and over the 15 survivors it is
  U15 = {(3,4,2,5), (4,2,3,5), (3,5,0,6), (4,3,1,6), (5,1,2,6), (5,2,0,7), (6,0,1,7)}: exactly the lemma-free union cut by
  v1 ≥ 3 = 2q+1−s (Blokhuis–Brouwer 1986 = Lemma P (P1)). For s = 24 the other parts of Lemma P and all Lemma Δ bounds
  are vacuous (β_1, β_2 < 0, β_3 = 2, β_4 = 11 ≤ 4·3). So **nothing below depends on Lemmas P/Δ beyond the published
  Blokhuis–Brouwer bound** (used only through `--tan 3`, which could be dropped at some cost).

## 2. Normal form (refines ENCODING.md §5, §8, §9)
- P0: by F3 choose P0 of type (5,2,0,7) (it has v4 = 7 = k, so ENCODING §5 step 1 allows it): through P0 there are
  7 four-secants, 5 tangents, 2 two-secants, no 3-secant.
- Pencil: canonical frame exactly as compute/c624_t36 (pencil of P0 = sizes of the 14 lines through P0; the normalising
  collineation acts on it by the Möbius map (L0,L1,L2) ↦ (∞,0,1); every frame with L0 a tangent and L1 ≠ L2 four-secants is
  reachable; choose the frame with lexicographically minimal string (size of y = μx, μ = 2..12)). `pencilreps724.py 5 4 2 0`
  keeps **38 of 6,930** pencils (`reps.txt`). The script is an independent rewrite (explicit PGL(2,13)) and its `--test`
  reproduces compute/c624_t36/reps.txt (236 of 34,650) exactly.
- l1 ∈ {2,3,4,5,6,12} (§8: diag(1,1,1/t) fixes every line through P0, so the pencil is unchanged).
- Z = S ∩ L2 \ {P0} as a 3-subset of {(1,1,z): z = 1..12}, **all 220** (§9: (t,Z) ↦ (1/t, Z/t)).
Items: 38 × 6 × 220 = 50,160; their disjunction is the whole t4 = 40 sub-case (each split is a partition).

## 3. Encoding `gen724.py` (point variables and base clauses as gen_cube.build with --drop pt,t4)
Base: every line 1..4 points (Sinz counters), units of the normal form, exactly k 4-secants through P0, v4 ≤ k on S \ {P0},
|S| = s; `--l1`, `--l2`, `--p0`, `--pencil` as in gen_cube / gen624. Added (sound by §1–2):
`--t4 40` (exactly 40 four-secants), `--t3 3` (exactly 3 three-secants), `--v4min 5` (F1), `--outv4 1` (F2),
`--def 8` (F5, exact), `--n5max 1` (F4), `--tan 3` (BB86), `--p0type 5,2,0` (P0 choice; implied by the pencil).
Optional, also sound: `--pcount` (for every point, Σ_{l∋P}(|l∩S|−1) = s−1 or s−p−1: double counting, valid for every set),
`--defect 1` (F6), `--out3 82-83` (F7). Measured slower (§5), not used in run.sh.
Tests: `test724.py` takes Klein's 21-set (q = 11) and the five PG(2,7) cap-4 sets of results/, normalises them (random
admissible choices, P0 of each occurring type with v4 = k), and checks that the CNF with the set's **exact** parameters
(t4, t3, v4min, outv4, D, n5max, tan, P0 type, defect, out3, pcount, l1, p0, l2, pencil) accepts the image, and that each
tightened parameter (t3 ± 1, t4 + 1, v4min + 1, D ± 1, n5max − 1, tan + 1, other P0 type, defect ± 1, out3 ± 1, a swapped
pencil) rejects it. All pass (18 normalisations). The 7-24-40 constants themselves cannot be tested on a real set (none is
known); they come from §1.

## 4. Reproduce
    python3 -m venv v && v/bin/pip install --only-binary :all: numpy scipy highspy
    v/bin/python compute/l2cat/l2bb.py 7 24 40 l2nl.json; LEMMAS=1 v/bin/python compute/l2cat/l2bb.py 7 24 40 l2.json
    python3 compute/l2cat/verify_l2bb.py l2nl.json; LEMMAS=1 python3 compute/l2cat/verify_l2bb.py l2.json
    python3 facts724.py l2nl.json l2.json; python3 pencilreps724.py --test; python3 test724.py

## 5. Measurements (this machine, shared 4 cores, load ~2-3, one core per run, wall clock; cadical 3.1.0, kissat local build)
No verdict (timeout):
- whole sub-case, all §3 clauses, no split: cadical 900 s.
- l1 = 2, p0 = {2,...,6} (no pencil): kissat 900 s.
- pencil rep 1, l1 = 2: cadical 900 s and 3000 s; pencil rep 20, l1 = 5: kissat 900 s.
- pencil rep 1, l1 = 2 with --pcount --defect 1 --out3 82-83: cadical 900 s, kissat 900 s.
- pencil rep 1, l1 = 2, only min Z = 1 fixed (55 of the 220 Z): cadical 1200 s.
Closed, drat-trim `s VERIFIED` (item index of run.sh; solve + check seconds):
| item | rep | l1 | Z | cadical | kissat |
|---|---|---|---|---|---|
| 0 | 1 | 2 | 1,2,3 | 20 + 10 | |
| 55 | 1 | 2 | 2,3,4 | 27 + 14 (with --pcount..: 101 + 45) | 19 + 11 |
| 124 | 1 | 2 | 3,7,11 | 29 + 19 (69 + 30) | 17 + 15 |
| 181 | 1 | 2 | 5,9,12 | 31 + 19 (91 + 46) | 26 + 20 |
| 3000 | 3 | 3 | 4,5,10 | | 18 + 17 |
| 25740 | 20 | 5 | 1,2,3 | 33 + 21 | |
| 25895 | 20 | 5 | 4,8,10 | 26 + 13 | |
| 25929 | 20 | 5 | 6,7,12 | 28 + 19 | |
| 49970 | 38 | 12 | 1,5,9 | 28 + 17 | |
| 50023 | 38 | 12 | 2,6,11 | 38 + 26 | |
| 50067 | 38 | 12 | 3,8,10 | 28 + 15 | |
| 50159 | 38 | 12 | 10,11,12 | 22 + 14 | |
| 5000 | 4 | 6 | 4,9,12 | | 22 + 18 |
| 10000 | 8 | 5 | 3,4,5 | | 18 + 14 |
| 15000 | 12 | 4 | 1,7,8 | | 20 + 18 |
| 20000 | 16 | 2 | 7,8,9 | | 16 + 10 |
| 30000 | 23 | 6 | 2,6,8 | | 18 + 18 |
| 35000 | 27 | 5 | 1,4,6 | | 14 + 13 |
| 40000 | 31 | 3 | 5,9,11 | | 18 + 14 |
| 45000 | 35 | 2 | 3,6,12 | | 14 + 12 |
20 of 50,160 items closed (13 pencils sampled). Per item: cadical ~47 s, kissat ~33 s (≈18 s solve + 15 s drat-trim), max 46 s;
very uniform. Extrapolation (not a measured bound): 50,160 × 33 s ≈ 460 core-hours with kissat.

## 6. GitHub Actions (prepared, not dispatched)
`compute.yml`, name `c724_t40`, tools `yes`. run.sh prints one ITEM line per item and a summary per chunk; only
`s UNSATISFIABLE` + `s VERIFIED` closes an item; t4 = 40 of 7-24 is closed only when all 50,160 are (or a MODEL line passes
src/verify.py, which would be a cap-4 set). See DISPATCH.md for the suggested chunking.
