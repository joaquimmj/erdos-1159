# Least size of capped blocking sets, p = 7, 11, 13 (CP-SAT, 240 s per case)

Status: data only, not a proof. Cite Asgarli–Ghioca–Yip, arXiv:2510.15332 (DCC 94 (2026) 217).

Script: `scripts/minsize.py p C seconds` (CP-SAT, OR-Tools 9.15). Output: `minsize.out`.
"best" is the smallest set found, "lower" the solver bound; only p = 7, C = 8 is proved optimal
(a full line, allowed since C = p + 1).

| p | C=4 | C=5 | C=6 | C=7 | C=8 |
|---|---|---|---|---|---|
| 7  | 12 | 12 | 12 | 12 | 8 (line) |
| 11 | 21 | 20 | 19 | 18 | 18 |
| 13 | none in 240 s | 21 | 21 | 21 | 21 |

Reference values: 2p = 14, 22, 26; 3(p+1)/2 = 12, 18, 21.

Reading:
- Cap 4 stays near 2p (p = 11: 21 = 2p − 1), as the cap-4 window predicts.
- From cap 5 on, sizes reach 3(p+1)/2 (p = 13: 21 at C = 5). So the wave-65 heuristic
  "capped blocking sets have s >= 2p − c(C)" holds only with c(C) of order p/2 for C >= 5,
  i.e. it is not a useful constraint beyond cap 4. At p = 13, C = 5 the found size 21 is
  consistent with the bound s/p >= 1.5226 of the external cap-5 note (19.8).
- Lower bounds from the solver (10–11) are weak; no case is certified minimal except the line.
