# Counting exclusions for cap-4 blocking sets of PG(2,13) and PG(2,11) (2026-12-03)

Directory: `results/counting` (paths below are relative to it; only the certificate files and scripts are kept). Labels: **[proved]** = a proof is written here, or a computation checked
exactly with integer/rational arithmetic; **[solver]** = HiGHS MILP verdict, no certificate; **[heuristic]**.

## 0. Headline
- **[proved]** Line-pair equations (§2) plus a per-point type ILP, with exact Farkas certificates, remove
  **10 of the 37 (k, s) cases** of `gen_cube.py 13 --list`: 6-20, 6-21, 6-22, 6-26, 7-29, 9-33, 10-34, 11-35, 11-36,
  12-37. They also shrink the t4 window of most surviving cases (table §3).
- **[proved]** Case 7-22 is impossible, by a short proof by hand (§4). So **a minimal cap-4 blocking set of PG(2,13)
  has 23 ≤ |S| ≤ 34**, and 26 cases remain. The proof does not use the Blokhuis–Brouwer–Wilbrink (BBW)
  classification. It reproves s ≥ 22 and adds s ≠ 22 and s ≤ 34.
- **[proved]** Spin-off for q = 11 (task 1b): the same certificates exclude (5,18), (4,19), (5,19), (4,20). With
  (6,19) UNSAT with a drat-trim-verified proof (REVIEW.md), **the minimum size of a cap-4
  blocking set of PG(2,11) is 20 or 21**. Only **(5,20)** (t4 ∈ {21,22,23}) and **(6,20)** (t4 ∈ {22,23,26,27}) remain.
- c(PG(2,13)) itself is **not decided**. No set was found, and no literature result decides it.

## 1. Literature (what was checked this session)
Network: arxiv.org and export.arxiv.org could be read. sussex.figshare.com, core.ac.uk and web.mat.upc.edu do not
resolve from this session, so the full texts of Hamed's thesis and Ball's notes were **not** read. PRIOR_ART.md
(2026-12-02) is already thorough; the items below add to it or confirm it.
- Héger, Nagy, *Avoiding secants of given size in finite projective planes*, arXiv:2409.14213 (2024). Sizes of sets
  with no k-secant. It does not treat sets with intersections in [1,C] or Erdős #1159. Context only.
- Ball, *Multiple blocking sets and arcs in finite planes*, J. London Math. Soc. 54 (1996) 581–593 (citation corrected
  2026-12-12 from the reference list of Ball's ICM 2002 survey, arXiv:math/0304463, kept in
  notes/research/2026-12-10_wave3_sporadic_bohr/ref_W3-sporadic_2/b.txt; earlier text said "Desarguesian planes", JCTA)
  (statement from search snippets of
  web.mat.upc.edu/simeon.michael.ball/blocking.pdf): a t-fold blocking set with no line has ≥ tq+√(tq)+1 points. For
  the complement of S (t = 10, q = 13) this gives s ≤ 40, weaker than the count bound s ≤ 37 (ENCODING.md §2). The
  (t+½)(p+1) bound for prime p needs t < p/2, but here t = 10 > 6.5, so it does not apply. The Rédei/lacunary
  structure theory for blocking sets of PG(2,p) needs |S| < 3(p+1)/2 = 21, and our s ≥ 23. **[heuristic]**
  Conclusion: neither the standard polynomial-method results nor Ball's arc bounds bite at p = 13, C = 4.
- Hamed, *Arcs of degree four in a finite projective plane*, PhD thesis, Sussex (figshare 23460560): classifies
  (k;4)-arcs of PG(2,13) for k = 6..38, possibly not all classes. The abstract does not say whether some arc has
  t0 = 0, which would be a cap-4 blocking set. Unread (host blocked). It remains the main unread lead.
- Béres–Illés 1993 (Alk. Mat. Lapok): still not found online.
- Searched with no new hit: Erdős–Silverman–Stein follow-ups with small-order tables, "sets of type (1,n)",
  "blocking arc", arXiv API (abs: "blocking set" AND Erdős; "blocking arc"; "intersection numbers" AND blocking).
- The equations of §2 are the classical "standard equations" of finite geometry (Hirschfeld, *Projective Geometries
  over Finite Fields*, Ch. 12; used for (k;n)-arcs by Hamed/Hirschfeld and Daskalov), applied dually. The *method*
  is classical. We did not find the case eliminations below in the sources searched.

## 2. The equations (all proved by double counting)
S is a minimal cap-4 blocking set of PG(2,p), |S| = s, and t_i = #lines with |ℓ∩S| = i. For a point P let
v_i(P) = #lines through P meeting S in i points (i = 1..4).
- (E0) P ∈ S: Σ_i v_i = p+1, Σ_i (i−1) v_i = s−1, v_1 ≥ 1 (minimality gives a tangent).
  P ∉ S: Σ_i v_i = p+1, Σ_i i·v_i = s.
- (E1) Σ_{all P} v_i(P) = (p+1) t_i ; Σ_{P∈S} v_i(P) = i·t_i.
- (E2) **Line-pair equations.** Two distinct lines meet in exactly one point, so
  Σ_P v_i(P) v_j(P) = t_i t_j for i ≠ j, and Σ_P C(v_i(P), 2) = C(t_i, 2).
- (E3) **Per-line equations.** For a line ℓ with |ℓ∩S| = i and every j:
  Σ_{Q∈ℓ} v_j(Q) = t_j + p·[i = j]. Every other line meets ℓ in exactly one point. Summed over the lines of type i,
  this gives (E2).
- Case data: k = max_{P∈S} v_4(P), and v_4(P) ≤ k on S.
(E0)–(E2) are linear in x_τ = #points of type τ = (in S?, v_1..v_4). This gives an ILP per (s, t[, k]).
(E2) is the ingredient not used in ENCODING.md. Without it, everything is feasible.

## 3. Theorem A [proved]: 10 of the 37 cases are impossible; t4 windows
For each (s, t) (and for each case (k, s)) the system (E0)–(E2) has no nonnegative *real* solution in the cases
listed. In every infeasible instance the LP relaxation is already infeasible. So each exclusion has a Farkas
certificate (y, z): w = Mᵀy + z·g ≤ 0 on every type column, and y·rhs + z > 0.
- `cert.py` (P=13 / P=11 env) produces the certificates, `certs_p13.json` (67) and `certs_p11.json` (55).
- `verify_certs.py 13|11` is independent: stdlib only, `Fraction`. It re-enumerates the types and rebuilds every row
  itself. Output: `verify_out_p13.txt`, `verify_out_p11.txt` (`67 certificates verified exactly`, `55 …`).
- Soundness checks: `check_known.py` asserts (E2) literally on the Klein 21-set of PG(2,11) and on the PG(2,7) sets in
  `results/`, and their (s, t, k) are ILP-feasible.

Excluded cases (q = 13): **6-20, 6-21, 6-22, 6-26, 7-29, 9-33, 10-34, 11-35, 11-36, 12-37.** In particular
**no minimal cap-4 blocking set has s ∈ {20, 21, 35, 36, 37}**, for every t.
Remaining t4 values per case (others certified impossible):

| case | t4 | case | t4 | case | t4 |
|---|---|---|---|---|---|
| 7-22 | 29 (killed in §4) | 7-26 | 36–45 | 8-30 | 54–60 |
| 6-23 | 32–34 | 8-26 | 36, 39–48 | 9-30 | 53–66 |
| 7-23 | 33–35 | 6-27 | 39–40 | 8-31 | 60–62 |
| 6-24 | 33, 35, 36 | 7-27 | 40–47 | 9-31 | 60–69 |
| 7-24 | 31–33, 35–40 | 8-27 | 39–52 | 10-31 | 60–71 |
| 6-25 | 35–37 | 7-28 | 44–49 | 9-32 | 66–72 |
| 7-25 | 35–43 | 8-28 | 45–56 | 10-32 | 66–77 |
| 8-25 | 35–44 | 9-28 | 45–56 | 10-33 | 73–82 |
| 8-29 | 48–58 | 9-29 | 48–61 | 11-34 | 82–84 |

What it buys the SAT side: drop 10 cases. Add t4 windows (sound via `--drop` semantics only if imposed as exact
windows, which needs the t4 counter: ENCODING.md found that the t4 counter slows CDCL). Per-case t1/t2/t3 ranges are in
`types_out.txt`. Some are very tight, e.g. 6-27: t2 ≤ 3; 8-31: t2 ∈ [3,9]; 11-34: t2 ∈ [3,9].

## 4. Theorem B [proved]: no minimal cap-4 blocking set of PG(2,13) has 22 points
By Theorem A (certificates), s = 22 forces the case 7-22 and t4 = 29. The §1 identities then give
t = (t1,t2,t3,t4) = (135, 0, 19, 29). In particular **there are no 2-secants**.
1. Types. P ∈ S: v_1+v_3+v_4 = 14 and 2v_3+3v_4 = 21, so v_4 ∈ {7,5,3,1} (types (7,0,0,7), (6,0,3,5), (5,0,6,3),
   (4,0,9,1)). P ∉ S: 2v_3+3v_4 = 8, so (v_3,v_4) ∈ {(4,0),(1,2)}. **Every outside point lies on 0 or 2 four-secants.**
2. Counts (α, β, γ, δ for the four S-types, u, w for the two outside types): (E1) gives w = 145, u = 16 and
   7α+5β+3γ+δ = 116, 3β+6γ+9δ = 57. (E2) gives 21α+10β+3γ+w = 406, 3β+15γ+36δ+6u = 171, 15β+18γ+9δ+2w = 551.
   The unique nonnegative solution is **α = 5, β = 15, γ = 2, δ = 0** (checked by hand and by brute force).
3. (E3) on a 4-secant ℓ: Σ_{Q∈ℓ} v_4(Q) = 29+13 = 42. Its 10 outside points each lie on ℓ, hence on exactly 2
   four-secants. So Σ_{Q∈ℓ∩S} v_4(Q) = 22, a sum of four values from {7,5,3} (δ = 0). The only solutions are
   {7,5,5,5} and {7,7,5,3}. **Every 4-secant has one or two points of type A = (7,0,0,7). If it has two, it contains a
   point of type G = (5,0,6,3).**
4. A point of A lies on 7 four-secants that cover all 21 other points of S. So the line through two A-points is a
   4-secant. By step 3 it contains no third A-point. The C(5,2) = 10 pairs of A-points therefore give 10 distinct
   4-secants, each containing a G-point. The 2 G-points lie on only 3 four-secants each, at most 6 lines.
   **10 > 6, contradiction.** ∎
Cross-checks: `level2.py 13 7 22` (E3 + S-pair equations, MILP) also finds no solution **[solver]**.
`case22.py` builds a SAT relaxation of this case; kissat gave no verdict in 15 min and was stopped, which is not needed.

## 5. q = 11 (task 1b) [proved, modulo the repo's (6,19) DRAT result]
`verify_out_p11.txt`: excluded (5,17), **(5,18), (4,19), (5,19), (4,20)**, (5,23), (6,26), (7,27), (10,31), (10,32).
s = 19 forces t4 = 24, so only k ≥ 6 (4·24 > 5·19). Remaining small cases: **(5,20), t4 ∈ {21,22,23}** and **(6,20),
t4 ∈ {22,23,26,27}**. Klein's case (4,21) survives with t4 = 21, as it must. Level 2 (§6) does not kill (5,20)
**[solver]**. Suggestion: run only (5,20) and (6,20), split by t4 or with the t4 window imposed.

## 6. Level 2 (E3 + pairs of S-points), solver verdicts only
`level2.py p k s maxsol`: enumerate the S-type count vectors from (E0)–(E2). Then solve an ILP over "line
compositions", i.e. the multiset of S-types on a line of type i. A composition is admissible iff (E3) can be completed
by outside points (DP). The ILP has the flag equations and Σ_lines n_τ n_σ = x_τ x_σ (each pair of S-points spans
exactly one line).
- Soundness: `check_l2.py` passes on the actual type counts of the Klein set and of two PG(2,7) sets.
- Results (`l2_p13.txt`, `l2_p11.txt`): kills 7-22 (agreeing with §4). It does **not** kill 6-27 (t = (105,0,39,39)
  is the unique type vector, t2 = 0 again, a good candidate for a hand analysis like §4), 11-34, 8-31 (partial), or
  q=11 (5,20) and (6,19). Loose cases have too many type vectors (> 400) for this naive enumeration.
- Allowed point types per case (`types_allowed.json`, `types_out.txt`) **[solver]**. Example 6-24: only 8 of 24
  S-types can occur and v_4 ∈ {3..6}. 11-34: v_4 ∈ {7..11} on S. A SAT encoding could forbid the other types, but
  that is only sound after the type exclusions are certified (LP-certify as in `cert.py`, not done).

## 7. Not done / risks
- The hand proof of §4 depends on the certificates for the t4 values ≠ 29 of case 7-22 (in `certs_p13.json`,
  verified exactly) and on ENCODING.md §§3–6 (minimality, the case split). A human should re-read §4.
- I did not re-check the (6,19) DRAT proof for q = 11 that REVIEW.md reports.
- I did not try the mod-p / Rédei conditions myself. Files `pencil.c`, `dp2.c`, `test_thmA*.py`, `global.py`,
  `pats_*.txt` in this directory were **not written in this session** (timestamps 00:29–00:42, before my files) and
  were not reviewed. Their "Lemma B" (lacunary e_j conditions on pencils) is unverified here.
- The literature hosts listed in §1 were unreachable. Hamed's thesis and Béres–Illés remain unread.

## 8. q = 17 and q = 19 (added 2026-12-04) [proved, exact certificates]
Same method, same verifier (`verify_certs.py 17`, `verify_certs.py 19`; outputs `verify_out_p17.txt`,
`verify_out_p19.txt`), plus level-2 certificates checked exactly by `verify_l2.py` (stdlib, Fraction; it re-derives the
type bounds from dual certificates, re-enumerates the integer box by a pruned search, and checks one level-2 Farkas
vector per integer type vector). `final_status.py p` combines both (outputs `final_status_p17.txt`, `final_status_p19.txt`).
- Case lists: `gen_cube.py 17 --list` gives 44 cases (s = 28..46), `gen_cube.py 19 --list` 47 cases (s = 31..50).
  The count identities alone allow s = 27 (q=17) and s = 30 (q=19), Blokhuis's bound 3(q+1)/2; these sizes go out
  because of 4·t4 ≤ k·s together with 1+3k ≤ s (s = 27 forces k ≤ 8, and k·s ≤ 216 < 4·55).
- q = 17: 87 level-1 certificates exclude 14 cases (8-28, 9-28, 8-29, 9-29, 8-30, 8-31, 8-32, 9-35, 10-38, 12-42,
  13-43, 14-44, 14-45, 15-46); level 2 removes t4 = 60 from 9-31. **A minimal cap-4 blocking set of PG(2,17) has
  30 ≤ |S| ≤ 43.**
- q = 19: 100 level-1 certificates exclude 13 cases (10-31, 9-32, 10-32, 9-33, 9-34, 9-35, 10-38, 11-41, 12-44, 13-45,
  14-47, 15-48, 16-50); level 2 excludes 10-33 (t4=81), 9-36 (t4=81) and 16-49 (t4=185), the only t4 left by level 1.
  **A minimal cap-4 blocking set of PG(2,19) has 34 ≤ |S| ≤ 47.** 31 of 47 cases remain.
- Hand proof of 9-36 at q = 19 (`hand_p19_k9_s36.py`, each step checked by brute force): t4 = 81 is forced, so
  t = (252,0,48,81) and every point of S has type (v1..v4) = (7,0,4,9); the outside counts are forced, and (E3) on a
  3-secant needs 17 values in {0,4} with sum 54, impossible.
- Checks: three separate re-implementations (own row builders, own type enumeration, Fraction arithmetic) reproduce
  all 87 + 100 level-1 certificates and the 4 level-2 files; the rows were tested on real sets (Klein's 21-set, cap-4
  sets of PG(2,7), random sets); perturbing a certificate makes it fail. c(PG(2,17)) and c(PG(2,19)) stay open.
