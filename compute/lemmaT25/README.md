# compute/lemmaT25: Lemma T on 3-secants (s = 25) and 4-secants (s = 26), q = 13 (exploration branch)

Status words: **proved** (by hand, written below), **computed** (DRAT-verified UNSAT / exact verifier), **pending**.

## 1. Triple points at s = 25 and s = 26 (proved)

Lemma T (`results/counting/lemmaT/lemmaT.py`) needs only a line l with |S \ l| = p + 3f, 3f <= p - 2. At q = 13 with
|A| = |S \ l| = 22 (f = 3) this is: s = 24 and l a 2-secant; **s = 25 and l a 3-secant; s = 26 and l a 4-secant**.

A cube direction R on l is a point of l outside S whose other 13 lines meet A in 1 or 4 points. Since R is not in S,
a line through R other than l meets S exactly in its A-points, so 13 = a + b, 22 = a + 4b: 10 tangents and 3 four-lines.
Hence the cube directions on l are exactly the outside points of l of type

| s | l | type of R (v1,v2,v3,v4) | LI-secants through R (MULT) |
|---|---|---|---|
| 24 | 2-secant | (10,1,0,3) | 1 |
| 25 | 3-secant | (10,0,1,3) | 1 |
| 26 | 4-secant | (10,0,0,4) | 4 (R is a cube direction for each of its four 4-secants) |

Conversely every outside point of that type on an LI-secant is a cube direction of it. Call them triple points; n =
number of triple points on l.

**Direct bound n <= 6** (the corollary of `lemmaT.py`, re-done): the 3n F-lines are distinct 4-secants with all four
points in A, so sum over Q in A of #F(Q) = 12n. A non-centre Q has #F(Q) <= 3; a centre Q has #F(Q) <= n; a centre
outside S lies on n distinct 4-secants (one F-line through each triple point), and an outside point has v4 <= 3 at
s = 25 (3 v4 + 14 <= 25) and v4 <= 4 at s = 26, so for n >= 5 all centres are in A. With d centres (d <= 3):
12 n <= 3(22 - d) + d n gives n <= 5 for d <= 1, and d = 2 forces d = 3 (H = L1 L2 L3, the third factor is monic
linear in X, distinct from L1, L2 because H(X, m) has 3 distinct roots at a triple slope), so n <= 6, and n = 6
forces three distinct centres in A. Same as s = 24.

**T6 and T5 transfer (proved, using the s = 24 computations).**
- T6 (`compute/n6tomo`) is a pure tomography statement (three centres in A, 6 directions, X-rays 4 on the centre lines
  and 1 elsewhere); it does not mention s. So n = 6 is impossible at s = 25, 26.
- T5 (`compute/n5h`) enumerates all 22-sets A with 5 given triple slopes (only that condition); all 72 solutions are
  images of A*. The last step needs: a direction with an empty line (0 points of A) must be in S. Recomputed here on
  `results/counting/lemmaT/n6_n5/h5_out.txt`: **all 72 solutions have empty lines in exactly 9 directions** (and no
  5-line), but S meets l in at most 4 points. So n >= 5 is impossible at s = 25, 26.
- Hence **TMAX = 4 holds at s = 25 and s = 26** (no new computation beyond the 9-direction recount).

## 2. T3: n >= 3 is impossible (computed, DRAT-verified: 1,711/1,711)

Frame of `compute/n4h/enum4.py` with three triple slopes: l = line at infinity, V = a point of S on l (so V is not
triple), triple slopes {0, 1, m3}, e1 = 0 (translation; e1 has degree <= 1 by Lemma T), the root set at slope 0
scalar-minimal, root sets = zero-sum 3-subsets of GF(13). With n = 3 Lemma T gives no further condition (e2, e3 of
degree <= 2, 3 are free given three values). `enum3.py` (= enum4.py with 3-subsets and no interpolation step) gives
**1,711 canonical candidates** (`canon3.txt`; T = {0,1,2}: 485, {0,1,3}: 916, {0,1,4}: 310); the orbit reduction is
the same group as T4 and asserts that every minimal image is a candidate.

CNF (`cnfr.py`, `buildr` = `cnf4.build` with only the |S cap l| count changed): lean (every line meets S in 1..4
points), |S \ l| = 22, V in S, the triple slopes not in S with exact X-rays (4 on the three root intercepts, 1 on the
other ten lines), and **between 1 and 3 of the other ten slope points in S**, i.e. |S| in {24, 25, 26} in one CNF.
Since only "these 3 slopes are triple" is imposed, UNSAT of all candidates gives n <= 2 on every line l with
|S \ l| = 22, at all three sizes at once. `buildr(.., 2, 2)` reproduces byte-for-byte the CNF of `cnf4.build` with
s = 25 (checked on candidate 500, sha 2ae101611d676a0e).

Run: `runT3r.sh` / `resumeT3.sh` (`run3r.py`, CaDiCaL default options with DRAT proof, then drat-trim). Output per
candidate: ITEM idx T R verdict sha16(cnf) sha16(proof) drat-trim solve_s check_s.

**Result:** all 1,711 candidates `UNSATISFIABLE` with drat-trim `s VERIFIED` (`results/counting/lemmaT25/t3_items.txt`;
`check3.py canon3.txt t3_items.txt` rebuilds every CNF hash: `t3_acceptance.txt`; 77,853 s solve + 64,197 s check, max
203 s / 207 s per item). Tests: `test_buildr.py` (Klein q = 11, the PG(2,7) sets), `test_enum3.py cand3.txt 2000 canon3.txt`.
**Consequence (computed):** on every line l with |S \\ l| = 22 of a cap-4 blocking set of PG(2,13) with |S| in {24,25,26}
(2-, 3-, 4-secants) there are at most 2 triple points: TMAX = 2 at s = 24, 25, 26. At s = 24 this improves the T4
bound TMAX = 3. What rests on hand arguments: Lemma T, the frame normalisation (as in T4) and the type table above.

## 3. Level 2 with the TMAX filter (computed)

`l2bbTg.py` / `verify_l2bbTg.py`: copies of `compute/c724_l2box/l2bbT4.py` / `verify_l2bbT4.py` generalised to
s = 24, 25, 26 (LI-secant, TRIPLE type and MULT from the table above). Filter: an LI-secant composition contains at
most TMAX points of type TRIPLE. Root bound (B4): x_TRIPLE <= floor(TMAX * t_LI / MULT) (count pairs (triple point,
LI-secant through it)). Regression: 7-24-39 with TMAX = 3 reproduces 120 vectors, 109 certified, 11 survivors.
`itemg.py k-s-t4` (env TMAX) = generator + exact verifier; `runl2.sh items25.txt`.

Results: see RESULTS.md.
