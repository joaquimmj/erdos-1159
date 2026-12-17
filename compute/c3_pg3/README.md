# c₃(p): sets of PG(3,p) meeting every line in 1..C points (2026-12-15)

`gen.py n p` writes the line incidences of PG(n,p). `cap.c` (exact DFS with line counters), `cap_rev.c` (same
search, opposite point and value order), `ls.c` (local search, SAT side only), `verify.py` (witness checks).
Build: `gcc -O3 -march=native -o cap cap.c` (same for `cap_rev.c`, `ls.c`).

| space | exact / bounds | evidence |
|---|---|---|
| PG(2,2) | c = 3 | cap.c: C = 2 UNSAT, C = 3 SAT |
| PG(2,3) | c = 3 | cap.c |
| PG(2,5) | c = 4 | cap.c: C = 3 UNSAT (4.0M nodes) |
| PG(3,2) | c₃ = 3 = p + 1 | C = 2 UNSAT (cap.c); only the whole space works |
| PG(3,3) | **c₃ = 4 = p + 1** (> c(PG(2,3)) = 3) | C = 3 UNSAT: cap.c (6.18M nodes) and cap_rev.c (484M nodes, reversed order); witness = whole space |
| PG(3,5) | **c₃ = 4** | lower bound by slicing (c(PG(2,5)) = 4); C = 4 witness `w35_c4.txt` (56 points, verify.py) |
| PG(3,7) | 4 ≤ c₃ ≤ 6 | slicing (c(PG(2,7)) = 4); C = 6 witness `w37_c6s.txt` (157 points); C = 4 and C = 5: local search found nothing in 250 s and 500 s (no conclusion) |

Notes.
- c₃(3) = p + 1 means: every set of PG(3,3) meeting all lines contains a full line. In the literature this is the
  question of line-blocking sets of PG(3,q) containing no line (a separate body of results to mine: smallest such
  sets, existence for small q). Check it before treating c₃(3) = 4 as new.
- Slicing lemma: c₃(p) ≥ c(PG(2,p)). At p = 5 the 3D sibling gives nothing more; at p = 3 it does.
- Next: an exact solver for PG(3,7) at C = 4, 5 (needs a SAT solver; none in the environment used here), and the
  literature on line-blocking sets of PG(3,q) without lines.

## CP-SAT attempt, 2026-12-17
`cpsat_c3.py 3 7 C 1800` (OR-Tools 9.15, 1800 s each): C = 5 UNKNOWN, C = 4 UNKNOWN
(`cpsat_37_c5.out`, `cpsat_37_c4.out`). No witness, no refutation: 4 <= c3(7) <= 6 unchanged.
