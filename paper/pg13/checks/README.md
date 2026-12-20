# Checks added for the paper `paper/pg13/main.tex`

- `orbit_check.py` + `orbit_check_out.txt`: brute-force orbit check of the 1,711 frame configurations of Lemma
  `lem:t3frame` (`compute/lemmaT25/canon3.txt`); independent of `enum3.py`.
  Run: `python3 paper/pg13/checks/orbit_check.py compute/lemmaT25/canon3.txt` (about 2 minutes, one core).
- `check_cap5_witnesses.py` + `check_cap5_witnesses_out.txt`: line counts of stored cap-5 blocking sets of
  PG(2,p) for p = 23, 29, 31, 37 (files under `notes/research/`, named in the output with their sha256).
  Run once per set: `python3 paper/pg13/checks/check_cap5_witnesses.py coords <p> <file>` (points as `x y z`), or
  `... singer <p> <Dfile> <file>` (points as residues modulo p^2+p+1); see the docstring of the script.
- `run627.log`, `run627_par.sh`: complete output of the third search program `tomv.c`
  (`results/independent_checks/e640d_tomv/`) for case 6-27, t4 = 40: 7 frames x 4 jobs, inputs built by
  `in627.py` and checked against `run627.sha`.  The jobs were run in parallel (3 at a time) instead of the
  sequential loop of `run627.sh`; each line has the same content.
