# Independent re-checks (separately written code, separate CNFs)

- `sym_odd_classes_nolex/`: the 7 classes of prime-order subgroups of PGL(3,13) of odd order (results/q13_symmetric),
  re-encoded at point level with **no symmetry-breaking clauses**: one variable per <g>-orbit, for every one of the
  183 lines "at least one point" and "not all 5 of any 5 points". `mycnf.py` (classes 1, 4, 5, 6, 7, kissat) and
  `enc.py` (classes 2, 3, CaDiCaL). All UNSAT, drat-trim `s VERIFIED`: summary `VERDICTS.txt` (sha256 of each CNF); raw drat-trim output tails in
  `drat_trim_tails/` and `res23.txt`. (`results.txt` is the log of `run.sh`; its empty `drat:` fields come from a grep in
  `run.sh` that missed drat-trim's line, the `.check` tails show the verdicts.)
  Usage: `python3 mycnf.py ../../q13_symmetric/classes_q13.json`; `TOOLS=<dir> sh run.sh`.
- `sym_involution/`: the involution class re-encoded (`mine.py`; `mine11.py` is the q = 11 positive control, which
  finds a 21-point cap-4 set). 18 cases (orbits of S ∩ fixed points under the normaliser, plus "≥ 6 fixed points"),
  own lex-leader clauses over the stabiliser of each case. All UNSAT, drat-trim `s VERIFIED`: `results.txt` (q = 13).
- `counting_checker/`: a second exact checker of the Farkas certificates of results/counting
  (`python3 -I mycheck.py 13 ../../counting/certs_p13.json`; outputs `mycheck_out_p13.txt`, `mycheck_out_p11.txt`, which
  also check the row identities on 30 random point sets), plus `sanity.py p certs setfile` (Klein's 21-set satisfies
  every row and is not excluded: `sanity_out_klein.txt`).
