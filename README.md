# erdos1159: c(PG(2,13)) = 5, no blocking set of PG(2,13) meets every line in at most 4 points

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25298161.svg)](https://doi.org/10.5281/zenodo.25298161)

Erdős problem [#1159](https://www.erdosproblems.com/1159) asks whether some constant C works for every finite
projective plane: a point set S with 1 ≤ |S ∩ ℓ| ≤ C for every line ℓ. It is open. For one plane Π let
c(Π) be the least such C. This repository settles the smallest open Desarguesian case: **c(PG(2,13)) = 5** (computer-assisted proof,
`paper/pg13/main.pdf`).

## Known small values (see PRIOR_ART.md for sources)
| q | c(PG(2,q)) | note |
|---|---|---|
| 2, 3, 4 | 3 | |
| 5, 7, 8, 9, 11, 16 | 4 | q=11: Klein's 21-point configuration (Illés–Pisinger 1997); `results/q11_cap4.txt` re-finds it |
| **13** | **5** | cap 5 known (Illés–Pisinger 1997, `results/q13_cap5_illes_pisinger24.txt`; Blokhuis–Brouwer–Wilbrink 2003); cap 4 excluded by computer-assisted proof, `paper/pg13/main.pdf` |
| 17, 19 | 4 or 5 | cap 5: `results/q17_cap5.txt`, `results/q19_cap5.txt` |
| 23, 29 | ≤ 5 | plasma-ai/erdos |

No plane of order q ≥ 5 has cap 3 (ENCODING.md §2).

Second question settled here: the **minimum size of a cap-4 blocking set of PG(2,11) is 21**, so Klein's set is
optimal (the seven small cases (k,s) = (5,18), (4,19), (5,19), (6,19), (4,20), (5,20), (6,20) are all excluded).

Everything public on the problem is summarised in PRIOR_ART.md; local snapshots of the other repositories are in
`prior_work/` (gitignored, reference only).

## The reduction (ENCODING.md)
Earlier work (pw/erdosproblemaday-verification) split q=13, cap 4 into six cubes; three of them ran 6 h without a
verdict. Here the count identities give **t4 ≥ 29 four-secants** in any cap-4 blocking set of PG(2,13), so some
point of S lies on k ≥ 6 of them. Normalising at a point with the most 4-secants leaves **37 cases (k, s)**,
each with strong extra constraints (every point on ≤ k and ≥ s−27 four-secants, |S| = s, a t4 window).
The whole question is UNSAT iff all 37 are UNSAT; 13 fall to exact certificates and lemmas, and the remaining 24 are
refuted in `paper/pg13/` (Section 7).

## Reproduce
```sh
python3 src/verify.py results/q11_cap4.txt 11 4   # independent checker (stdlib only)
python3 src/test_encoding.py                       # basic CNF encoding tests
python3 src/test_cube.py                           # cube encoding accepts sampled normalisations of known q=11, q=7 sets
python3 src/gen_cube.py 13 --list                  # the 37 cases
python3 src/gen_cube.py 13 6 21 > c.cnf            # one case
gcc -O2 -o bs src/bs.c && ./bs 13 4 600 1          # local search (SAT side)
```
GitHub Actions: `cubes.yml` (all cases in parallel, kissat or CaDiCaL, drat-trim check), `sat.yml` (single
instance from `gen_cnf.py`).

## Paper: c(PG(2,13)) = 5
`paper/pg13/main.pdf` (sources in `paper/pg13/`, check scripts in `paper/pg13/checks/`) gives the full proof that no
cap-4 blocking set of PG(2,13) exists: reductions, certificates, the 24 case refutations (DRAT/LRAT-checked), and in
Section 9 an exact list of what is proved by hand, what is computed and what has to be trusted. Problem #1159 itself
remains open.

## Working notes (earlier draft)
`paper/paper.tex` (compiled: `paper/paper.pdf`) explains the problem, the reductions and every result so far, with the status of each claim. It is updated as computations finish.

## Current results
- PG(2,11): **the minimum size of a cap-4 blocking set is 21** (Klein's set is optimal): the last case (5,20) is excluded
  by exact certificates using two polynomial-method lemmas (Rédei / lacunary polynomials), `results/counting/polynomial/`;
  the other cases by counting certificates and DRAT proofs, `results/q11_cap4_min_status.md`.
- PG(2,13): **all 24 remaining cases are closed (12 Dec 2026), so c(PG(2,13)) = 5**: `paper/pg13/main.pdf`,
  `results/q13_cap4_status.md`.
- PG(2,13): a minimal cap-4 blocking set has 24 ≤ |S| ≤ 34 (24 of the 37 cases remained after this step): exact Farkas certificates,
  `results/counting/` and `results/counting/polynomial/`.
- PG(2,13): no cap-4 blocking set has a nontrivial collineation stabilizer: `results/q13_symmetric/`.
- PG(2,13), case 8-25 is excluded by two independent DRAT-checked splits (`results/q13_825/`, reductions in
  ENCODING.md §12, reviewed). Case 9-28 is excluded: all 4,620 Z-items DRAT-verified UNSAT, split argument in
  ENCODING.md §19 (`results/q13_928/`).
- PG(2,13), case 7-24 is excluded: t4 = 33, 35..38, 40 by level-2 certificates with Lemma T (t4 = 38 given the
  BB86 bound) and t4 = 39 by 18,480 DRAT-verified items (`compute/c724_t39`, `results/counting/c724_l2box/`).
- PG(2,13), case 8-26 is excluded for every t4 at once: P0 has type (5,1,0,8), so one split of 6,600 SAT items
  covers all t4; all DRAT-verified UNSAT, all CNF hashes rebuilt (`compute/c826_all`, `results/q13_826_all/`).
- PG(2,13), case 8-27 with t4 = 39 is excluded by exact search (no DRAT).
- PG(2,13), case 10-31 is excluded: 1,980 Z-items (435,600 leaves), all DRAT-verified UNSAT, all base CNF hashes
  rebuilt (`compute/q13_10_31_lx`, `results/q13_1031/`).
- PG(2,13), case 6-25 is excluded, and 7-25 with t4 = 33..36: a 3-secant (s = 25) carries at most 2 triple points
  (Lemma T + T3: 1,711 frames, all DRAT-verified UNSAT, CNF hashes rebuilt), then lemma-free level-2 certificates
  (`compute/lemmaT25/RESULTS.md`, `results/counting/lemmaT25/`).
- Detailed, dated log of every case: `results/q13_cap4_status.md`.
- **State of the work and next steps: `paper/paper.pdf`, section "State of the work on 5 December 2026".**
- PG(2,13), case 6-24 is excluded and 7-24 with t4 = 33 is excluded: Lemma T on 2-secants with DRAT-checked
  tomography computations (at most 3 triple points on a 2-secant at s = 24) and level-2 certificates
  (`results/counting/lemmaT/`, `compute/n4h`, `compute/n5h`, `compute/n6tomo`).
- PG(2,13), case 6-27 is excluded: t4 = 39 by 3,346 DRAT-verified cubes, t4 = 40 by an exhaustive exact search
  (three independent programs, no DRAT proof); splits written in ENCODING.md §14-17 and reviewed (`results/q13_627/`).
- PG(2,11), independent check of (5,20) by SAT without the lemmas: subcase t=2 complete (all 10,080 items
  DRAT-verified UNSAT, none SAT); t=3: 8,692 of 10,080 items so far; t=5, 7, 10 not started.
- Quartic curves (`results/quartics/`): for q = 11, 13, 17, 19 no plane quartic over F_q without an F_q-line
  component has F_q-points blocking every line (exhaustive up to PGL(3,q), two independent programs).
- PG(2,17): a minimal cap-4 blocking set has 30 ≤ |S| ≤ 43; PG(2,19): 34 ≤ |S| ≤ 47 (exact certificates, `results/counting/` §8).
- Near misses for PG(2,13): `results/q13_nearmiss/`.

## Files
`src/gen_cube.py` (cases + CNF), `src/test_cube.py`, `src/gen_cnf.py` (plain encoding), `src/test_encoding.py`,
`src/verify.py`, `src/extract_model.py`, `src/bs.c`, `results/`, `ENCODING.md`, `PRIOR_ART.md`.
