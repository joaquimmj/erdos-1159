# Quartic curves are never cap-4 blocking sets for q = 11, 13, 17 (and 19)

**Statement.** For q ∈ {11, 13, 17, 19} there is no nonzero ternary quartic form f over F_q whose set Z(f) of
F_q-rational points meets every line of PG(2,q) in 1 to 4 points. Equivalently: no plane quartic curve over F_q
without an F_q-line component (smooth or singular, irreducible or reducible, e.g. two conics) has F_q-points that
block every line. Computer-assisted; every q is checked by two independently written programs.

**Context.** Asgarli, Ghioca and Yip (arXiv:2208.13299, Remark 3.8) write that they do not know whether smooth or
irreducible blocking quartics exist over F_q for q ∈ {11, 13, 16, 17} and that brute force is infeasible; their
Theorem 1.4 excludes smooth quartics for q ≥ 19. We did not find a later answer in the sources we could search
(arXiv; Semantic Scholar was not reachable), and make no claim of priority. q = 16 is not covered (prime q only).

**Reduction (proved by hand).**
1. A set S meeting every line in 1..4 points has a 4-secant when q ≥ 5: if t4 = 0, Σ_k (k−1)(3−k) t_k ≥ 0 gives
   N² − (3q+4)N + 3(q²+q+1) ≤ 0, impossible since the discriminant −3q² + 12q + 4 < 0.
2. On a 4-secant L, f|_L ≠ 0 (else L ⊂ Z(f)) has 4 distinct rational roots, so f|_L = c · product of 4 linear forms.
3. PGL(3,q) moves L to z = 0 and the 4 points to (0:1:0), (1:0:0), (1:1:0), (λ:1:0); reordering the points moves λ
   in its S3 cross-ratio orbit. Representatives: q=11: 2,3; q=13: 2,3,4; q=17: 2,3,4; q=19: 2,3,4,8.
   Dividing by c: f = h + z·g, h = xy(x−y)(x−λy).
4. x → x+az, y → y+bz fix z=0 pointwise and change the x³z, y³z coefficients by (b, λa): both can be made 0.
5. z → cz scales (coef x²yz, coef xy²z) by c: this pair can be taken in {(0,0), (0,1), (1,t)}.
6. The other 6 coefficients run over F_q⁶. Total (#λ)·(q+2)·q⁶ forms.

**Computation.** `quartic.c` (`gcc -O2 quartic.c -o quartic; ./quartic q`) tests every form of the family; a hit
needs every line to meet Z(f) in 1..4 points. Logs in `logs/`:

| q | forms tested | hits | fewest lines missed (cap-4 forms) | time (1 core) |
|---|---|---|---|---|
| 5 | 109,375 | 2,390 | 0 | <1 s (positive control) |
| 7 | 2,117,682 | 35 | 0 | <1 s (positive control) |
| 11 | 46,060,586 | 0 | 5 | 9 s |
| 13 | 217,206,405 | 0 | 7 (68 forms, 25 points; `near_q13/`) | 44–52 s |
| 17 | 1,375,841,433 | 0 | 29 | ~8 min |
| 19 | 3,951,854,004 | 0 | 35 | ~15 min |

Positive controls: q = 5 and 7 hits written as point sets pass `src/verify.py` (`q5_quartic_hit.txt`,
`q7_quartic_hit.txt`), and the AGY Theorem 1.8 quartic over F_5 normalises into the family and is found.

**Independent checks (`independent/`).**
- `qv.c` + `check.py`: written from the statement without reading `quartic.c`. Same counts and 0 hits for q = 11,
  13, 17, and for q = 19 on GitHub Actions (run 47400011646, `q19_qv_actions.out`: 3,951,854,004 forms, 0 hits, best 35); same positive-control hits; `check.py` normalises random quartics with a 4-secant (q = 5..17) by explicit
  projectivities and asserts they land on the family member with the same line spectrum.
- `indep.c`: direct evaluation at every point (no bucket trick); reproduces the full miss histogram of `quartic.c`
  for q = 5, 7, 11, 13. `rnd.py`: 8M random quartics from the full 15-coefficient space for q = 5 and 7; every
  cap-4 blocking one (19,494 and 16) normalises onto a found hit.
- Two-conic unions are a subfamily; `conics.py` also enumerates them directly at q = 13 (C1 = {xz = y²}, all 371,124
  nondegenerate C2): no blocking union, best misses 22 lines.

**For PG(2,13).** This excludes every cap-4 blocking set that is the point set of a quartic curve; it does not decide
c(PG(2,13)). Repairing the 25-point near-misses by local search (`src/bs.c`) stalled at cost 4.
