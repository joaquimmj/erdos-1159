# q = 13, case 8-25: all 6,600 items UNSAT, drat-trim s VERIFIED

`8-25.tsv`: one line per item (k-s-t-M-Z) of `compute/q13_8_25`, GitHub Actions run
[47406096813](https://github.com/joaquimmj/erdos-1159/actions/runs/47406096813) (20 jobs): CaDiCaL verdict, times,
sha256 prefixes of the CNF and the DRAT proof, and the drat-trim line. All 6,600 items of the split are present once
and all are UNSAT with `s VERIFIED`; no model. Each job checked that `src/gen_cube.py` has the expected hash.

The split: t ∈ {3, 2, 4} (R4), M = K \ {0,1} with K canonical (R5), Z = S ∩ L2 \ {P0} lexmin under the elations
fixing the frame (R8, `--elz`), and |S| counted on the pencil of P0 (R9, `--size2`), on top of the normal form and the
splits `--l1`, `--p0`, `--l2` of ENCODING.md §5–10. Arguments: `compute/q13_8_25/NOTE.md` and `NOTE_R8_R9.md`; tests
`test_G.py` and `test_elz.py` (real normal forms of Klein's 21-set of PG(2,11) and of PG(2,7) cap-4 sets are accepted,
non-canonical ones rejected). No lemma (P or Δ) and no counting certificate is used.

Status: the written proofs of R4, R5, R8, R9 are being moved into ENCODING.md and are under adversarial review; until
that is done, treat 8-25 as excluded by computation with tested but not yet reviewed reductions. A second, independent
split of the same case (cube-and-conquer, `compute/w_cnc8`) is queued as a cross-check.
