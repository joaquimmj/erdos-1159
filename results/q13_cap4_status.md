# PG(2,13), cap 4: status of the 37 (k, s) cases

Encoding: `src/gen_cube.py 13 k s --drop pt,t4`. A case counts as decided only with drat-trim `s VERIFIED` (UNSAT)
or a model accepted by `src/verify.py` (SAT).

| case (k-s) | verdict | solver | time | sha256 cnf / proof | drat-trim | run |
|---|---|---|---|---|---|---|
| 6-20, 6-21, 12-37 | not started (twice: runs 46470231590, 46509850399) | cadical | — | — | — | [46470231590](https://github.com/joaquimmj/erdos-1159/actions/runs/46470231590): GitHub refused to start jobs (billing / spending limit on a private repo) |
