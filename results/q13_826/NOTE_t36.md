# Case 8-26, t4 = 36: excluded by exhaustive tomography (two programs), 2026-12-05

- Run: Actions 47522162043, 20/20 items `rc=0 leaves=0 sols=0` (tomo14 and tomo14b, 10 vertical orbits each); input
  sha 2c4c5bf64eb2ed62 from `compute/t826_36/in_826.py`. No DRAT (same standard as 6-27 t4 = 40 and 8-27 t4 = 39).
- Programs: `tomo14.c` and `tomo14b.c` are byte-identical to those of `compute/t827_39`, reviewed on 2026-12-05
  (`notes/workflow_2026-12-05/`).
- Reduction (checked by hand 2026-12-05): s = 26, t4 = 36 forces t = (110, 1, 36, 36) (t2 + 3t3 = 109, t2 + 2t3 = 73).
  A point P0 with v4 = 8 satisfies v2 + 2v3 = 25 − 24 = 1, so its type is (5,1,0,8) and P0 lies on the unique
  2-secant l. (E3) on l: Σ_{Q∈l} v2(Q) = t2 + 13 = 14 and v2 ≥ 1 on l, so v2 = 1 at every point of l. Outside points
  of l: 2v3 + 3v4 = 11, types (8,1,4,1) and (9,1,1,3), A-size multisets {1^8,3^4,4} and {1^9,3,4^3}; P0: {0^5,3^8}.
  Frame: l → l_inf, P0 → vertical, the other S-point → slope 0 (PGL(2,13) is 2-transitive on l); normalisation by the
  pointwise stabiliser of l_inf as in t827_39 (n1 = vertical, n2 = slope 2). `in_826.py` asserts the spectrum, the
  P0 type and v2 = 1 on l.
- Note on node counts: tomo14b's per-depth counts equal those of the 8-27 t4 = 39 run. Explanation (tested): tomo14b uses
  a static order (vertical, slope 2, then outside slopes by index); the count at depth j depends only on the affine
  class of the set of directions visited (the outside lists are all arrangements of one size multiset), and the sets
  {∞,2,1,3,…,8} (8-26) and {∞,2,3,…,9} (8-27) are images of each other under m ↦ m + 1; the search dies before the
  S-point directions. A control with the S-lists moved to slopes 5, 9 (visit set {∞,2,0,1,3,4,6,…}) gives the same
  counts up to depth 6 and different counts from depth 7 on. tomo14 (dynamic order) gives different counts, as expected.
