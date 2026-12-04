# Independent re-check of case 6-27, t4 = 40 (q = 13)

- `reduction_check.py`: a reviewer's script re-deriving the reduction of `compute/e640d/DISPATCH.md` (spectrum
  t = (104,3,36,40); S-types; the three 2-secants form a path or a triangle, and in both some 2-secant XY has X, Y of
  type (3,2,3,6) with the other 2-secants through X or Y; the 12 other points of XY have types (9,1,0,4), (8,1,3,2),
  (7,1,6,0) and (E3) forces two of type (9,1,0,4); the D-frame column sizes and per-slope profiles; the 7 orbit
  representatives of F; the power-sum identity, checked on random 25-sets). No gap was found.
- `tomv.c` (+ `in627.py`, `run627.sh`, `run627.log`, `run627.sha`): a third search program, written without reading
  `tomod.c` / `tomo2d.c`. It uses the same power-sum lemma with a different slope order, candidate indexing and
  translation normalisation. 7 F × 4 jobs: 28/28 items rc = 0, leaves = 0, sols = 0 (1.04e10 nodes).
  Tests: `test_tomv.py` (brute force on AG(2,5)), `test_p13.py`, `control.py` (22 real-set frames from PG(2,7) cap-4
  sets and Klein's PG(2,11) set, all found).
- Not available: a DRAT proof (CaDiCaL gave no verdict on the D-frame CNF in 10–15 min per instance or cube).
