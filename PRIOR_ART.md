# Prior art for c(PG(2,q)), checked 2026-11-30 (second, deeper pass)

Rule: nothing may be called "new" unless this file is re-checked first and updated with the date.
Local copies of every repository below: `prior_work/` (see `prior_work/PROVENANCE.md`).

## Bottom line
- **c(PG(2,13)) ∈ {4,5} is open in every source found.** Upper bound 5: Illés–Pisinger (1997, 24 points,
  `results/q13_cap5_illes_pisinger24.txt`, re-verified here) and Blokhuis–Brouwer–Wilbrink (2003, 21 points).
- The most serious attempt is pw/erdosproblemaday-verification: six cubes, three still without a verdict after
  6 h CaDiCaL, 1 h kissat, 40 min CP-SAT (logs end 2026-10-15, status confirmed 2026-10-24, repo synced 2026-11-29).
- Symmetric solutions are excluded for many groups (pw `orbitzoo/`, dvgyl's Lean theorem for the Singer subgroup of
  order 3). Solutions with no symmetry remain possible.
- q = 11: c = 4 is Klein's configuration, published by Illés–Pisinger (1997), maybe Béres–Illés (1993). Not new.
  **Open there: the minimum size of a cap-4 blocking set of PG(2,11), 19 ≤ min ≤ 21** (pw README item 6).
- q = 17, 19: c ∈ {4,5}, undecided (pw: plain CaDiCaL UNKNOWN at 1,200 s; orbit models infeasible).

## Source by source
| source | content | consequence |
|---|---|---|
| Klein 1879; Illés & Pisinger, DIKU TR 97-13 (1997) / J. Heuristics 7 (2001) 59–76 | simulated annealing, q ≤ 607; best ρ: 4 for q=7,8,9,11, **5 for q=13** (24 points); posted point files | q=11 known; q=13 ≤ 5 known |
| Béres & Illés, Alk. Mat. Lapok 17 (1993) | greedy ILP values for prime q ≤ 89 (body never opened by anyone) | possible hidden data, unread |
| Blokhuis, Brouwer & Wilbrink, Adv. Geom. 2003 §5.3 | 21-point blocking set of PG(2,13), cap 5 | upper bound |
| Bruen–Fisher 1974; Boros 1988; Illés–Szőnyi–Wettl 1991; Abbott–Liu 1985; Szőnyi parabolas; Ughi 1988 | constructions for q = 3^r, 2^r, p^r (r ≥ 2) | none reach cap 4 at q = 13 |
| Erdős–Silverman–Stein 1983; Heinz1729 (Lean, 2026-11-28) | O(log q) bounds, universal constant e | asymptotic |
| Asgarli–Ghioca–Yip, arXiv:2510.15332 v2 (2026-09-30), DCC 94 (2026) 217 | unions of curves; "still wide open" | no small values |
| arXiv:2605.23644 v2 (2026-09-01) | balanced intersection distributions, Θ(q^{3/2}) | not about caps |
| Ball 1996; Daskalov–Wassermann; Hamed thesis (Sussex) | (k,4)-arcs of PG(2,13), max 38–40; 523 arcs, fewest external lines 9 | complement viewpoint; seeds |
| plasma-ai/erdos E1159, L27 | cap 4 for q=5,7,11; 5 for 23,29; 6 for 31,37,67,79; count bound (unreviewed); q=13,17,19 "pending", no result | no q=13 value |
| arhancanli/quantavane (2026-11-21) | exact c for q ≤ 11, 16, order-9 planes; "PG(2,13) and PG(2,17) are not decided here" | no q=13 value |
| pw/erdosproblemaday-verification (2026-11-29) | see bottom line; referee says the six-cube reduction is sound; literature search (2026-10-14) "NOT FOUND" for q=13 | q=13 open; their cubes are a coarser split than ours |
| dvgyl/math-and-theory (2026-11-04) | Lean: H-invariant (Singer order 3) ⇒ cap ≥ 5 | symmetric case only |
| epoch-research LeanOpenProblems runs (2026-11-05) | 4 AI-agent attempts on the full formal problem, all failed | none |
| formal-conjectures, teorth, lefttosolve2, rjwalters, mathdb, ryantuck | formal statements, reductions, templates | none |
| erdosproblems.com/1159 (last edit 2026-04-10) | asymptotic question only; forum thread unreadable from here (robots), Wayback shows 1 comment (Green's list) | **check the live thread by hand before posting** |

## Searches run on 2026-11-30
GitHub code search: "PG(2,13)" blocking, "1159" erdos blocking, erdos1159, Erdos1159, erdos_1159, "Erdos 1159",
"c(PG(2,13))", "cap 4" "PG(2,13)", Illés Pisinger blocking, "shallow blocking". GitHub repo search: erdos 1159,
erdos-1159, blocking set projective plane, erdos problems (sorted by update). Web: Illés Pisinger 1997, arXiv 2026
blocking sets bounded intersections, erdosproblems.com/1159, Béres Illés, Bruen Fisher, (k,n)-blocking sets,
(k,4)-arcs PG(2,11)/PG(2,13).

## What would be new (as far as these searches go)
- deciding c(PG(2,13)) (and 17, 19);
- deciding the minimum size of a cap-4 blocking set of PG(2,11) (19, 20 or 21);
- the (k,s) reduction (t4 ≥ 29 four-secants, normalise at a point on the most 4-secants): not in any script or
  report found; the counting itself is elementary, present it as a method.
