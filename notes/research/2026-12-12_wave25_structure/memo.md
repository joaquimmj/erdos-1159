# Wave 25, lead "structure": what the verified small-cap witnesses are made of, and whether any recipe extends

Date: 12 December 2026. One core, nice 19. Scripts and raw logs: local scratch (not committed), w25side/structure/
(pg.py, stab.py, run1.py, krenum.c, kexist.py, runcensus.py, mumrecipe.py, mumulti.py, buildver.py; stab_out.txt,
table.txt, r3counts.txt, mu4.txt, mumulti_*.txt, census_k5*.txt, cmp1.txt). No repo code was edited.

**Verdict: no family.** Every witness is a few-orbit set of a group, and every recipe extracted from them thins out
with p (exact counts below). By-product: verified cap-9 sets at six primes from 401 to 1229; the one at 461 is
superseded by the reviewed cap-8 set in wave25_cap8_401, so cap 9 is the repo's best bound at 401, 677, 733, 797, 1229.

## 1. Inventory and stabilisers (solid, computed)
- **Inventory.** All point files in notes/research, drafts and compute were scanned. 600 distinct verified sets have
  cap 5..8 and 13 <= p <= 397. Analysed: every distinct set with p >= 29, plus 2 per prime below 29.
- **Method.** Full stabiliser in PGL(3,p): a backtracking search over images of a 4-point frame of S, pruned by
  pencil-load profiles and pair loads; each candidate matrix is checked on all of S. It is exhaustive, except three
  single-orbit Singer sets that hit the 60 s limit (229/singer:291, 283/singer:1101, 359/singer:499); there only the
  search group is certain.
- **Result: no hidden symmetry.** The stabiliser equals the group the set was searched under, in every best-cap
  witness for p >= 41 (table: table.txt, local scratch, not committed). The exceptions are the μ4 sets: for 149 (r=3)
  |G| = 4(p-1), and for 173 (r=7), 197 (r=19) and 293 (r=9) |G| = 12(p-1).
- **Review status.** The 600-set inventory and the exact stabiliser orders are the lead's computation and were not
  recomputed in review; the review confirmed only the monomial lower bounds (4(p-1) at 149, 12(p-1) at 173, 197).
- **Orbits used: 1 to 11.** By type (best cap per prime):
  - (a) **Split torus K_r = {diag(t, t^r, 1)}:** S = V ∪ ⋃_{c∈C} Γ_c, where Γ_c = {(x, c x^r, 1) : x ≠ 0} and V is
    2 or 3 triangle vertices.
    - Cap 7, |C| = 4, C = μ4: 149 (r=3), 173 (r=7), 197 (r=19).
    - Cap 8, |C| = 4, C with no visible structure: 151..193 (6 sets), 233, 251, 271, 277, 293, 311, 313 (r=22),
      317, 331, 347, 353, 397.
  - (b) **Singer subgroup H_d with Frobenius:** unions of 1-4 Frobenius-closed cosets of H_d in Z_{p²+p+1}.
    Single-coset sets occur at 67, 79, 107, 229, 283 and 359. All other Singer witnesses from 83 to 337 use 2-7 orbits.
  - (c) **Exceptional groups:** A5 (59, 89, 101), PSL(2,7) (37, 43, 71, 113), Hesse 216 (97, 139), order 36
    (73, 103), G48 (41).
  - (d) **Monomial (μm × μm) ⋊ C3/S3:** 127, 131, 199, 223, 239, 241. These use 5-11 orbits.
  - (e) Trivial stabiliser (local-search sets): only at p <= 43.
- **Line-load histograms.** Every value 1..cap occurs, except for gaps in the highest-symmetry sets: no load 4 at
  173 and 197, no load 5 at 283 (single coset). Beyond the two moment identities, the histograms show no regularity
  across primes.

## 2. Exact 1-D form of the two families (solid; in substance wave 9 L2 and the wave-9 Singer-coset model)
- **K_r.** For p > 65 the side orbits of K_r are too long to use, so every K_r-invariant cap-K set (K <= 8) has the
  form V ∪ ⋃_{c∈C} Γ_c, and k = |C| <= K.
  - The line y = mx+b (m, b ≠ 0) meets Γ_c in f_r(s/c) points, where s = m^r b^{1-r} and
    f_r(t) = #{u ∈ F_p \ {0,-1} : u^r = t(u+1)}.
  - So the cap-K condition is: for every s ∈ F_p^*, 1 <= Σ_{c∈C} f_r(s/c) <= K. A multiplicative convolution on the
    cyclic group F_p^*, plus congruence conditions on C mod gcd(r, p-1) and gcd(r-1, p-1) for the vertex pencils.
  - For r = 3: f_3(t) = 1 if 4t-27 is a non-square, f_3(t) ∈ {0, 3} if it is a nonzero square (densities ½, ⅓, ⅙).
  - The family is a lottery over C ⊂ F_p^*/F_p^* of size about p^{k-1}/k!.
- **Singer.** A union of cosets T of the index-m subgroup has load Σ_{t∈T} μ_m(t-j) on line D+j, where μ_m is the
  distribution of the difference set D mod m. Bounded m forces cap >= (p+1)/m (wave 9), so the witnesses have
  m ~ p/4 and T is again a lottery set.

## 3. Recipes tested beyond the data (exact enumerations, new independent code)
- **Solver check.** `krenum.c` is an exact enumerator for the K_r model (bitset leaves). On all 124 resolved classes
  at p = 101 and 151, K = 7 and 8, it agrees with the wave-24 census (cmp1.txt). It also reproduces every K_r witness
  in the repo.
- **R1, μ4 recipe (C = μ4, all r, best vertex set).** Exact minimum cap per prime p ≡ 1 mod 4:
  - cap <= 7 only at 149, 173, 197;
  - cap 8 also at 101, 157, 293;
  - cap 9 at 113, 137, 181, 233, 257, 269, 277, 317, 389, 401, 461, 677, 733, 797, 1229;
  - otherwise 10-29, or no blocking r with gcd(r, p-1), gcd(r-1, p-1) <= 8 (so no cap <= 9): 457, 641, 653, 661,
    701, 709, 761, 769, 809, 821, 829, 853, 857, 929, 937, 953, 977, and 33 of the 39 primes ≡ 1 mod 4 in 1001..1600.
  - No arithmetic progression emerges. Other μm (all r, p <= 1600): m = 3 blocks (with both gcds <= 8) at only 5 of
    69 primes in 101..1000 (cap 7 at 103, cap 8 at 157); m = 5 has min cap 11-16; m = 6 has min cap 9-19 (9 only at 103);
    m = 8 has min cap 12-17.
- **R2, K_3 with arbitrary C (k = 3, 4, 5), every prime 101..997.** Number of cap-8 solution classes up to scaling
  (k = 4; k = 3 adds a few cap-8 classes only at 101..139; k = 5 never gives cap 8):

  | p | 101 | 149 | 199 | 251 | 293 | 313 | 347 | 349 | 353 | 359..389 | 397 | 401..997 |
  |---|---|---|---|---|---|---|---|---|---|---|---|---|
  | classes (N1/4) | ~716 | ~236 | ~38 | ~14 | 3 | 0 | 1 | 0 | 1 | 0 | 1 (the wave-23 set, unique) | 0 |

  - The counts are N1/4 (solutions with 1 ∈ C, divided by 4); they are not integers where a class has a nontrivial
    scaling stabiliser. 353 has N1 = 4, i.e. 1 class (agrees with the wave-24 kr:3 SOL at 353).
  - Review extension (reviewer's kr3.c): k = 6, 7, 8 at K = 8, r = 3 give 0 at every prime 101..997. With k <= K,
    the K_3 cap-8 result therefore holds for all k: the last K_3 cap-8 curve-union set is at 397.
  - Cap 7 in K_3: k = 3 sets at 101..139, then only μ4 at 149, and none above.
  - The decay is roughly exponential, about e^{-0.022p}. The independent-f model (all-zero 1/81, three 3's 1/54)
    predicts extinction near p ≈ 500. Observed: last at 397.
  - This confirms the wave-24 kr:3 EXHAUSTED verdicts at 313, 349, 359..389 within k <= 5, with a second, independent
    solver.
- **R3, all K_r classes, K = 8, k <= 5.** Exact, except the r = 2 class at k = 5 (30 s timeout). No solution at
  p = 349, 359, 367, 373, 401, 409, 419, 421, 431, 433.

## 4. Why fixed recipes must die (known in substance; specialisation verified)
- Fix r and k. Then Σ_c f_r(s/c) counts F_p-points in the fibre over s of k twisted copies of the cover
  u ↦ u^r/(u+1). Their finite branch points c·v0 are distinct.
- For r = 3, each copy has group S3, and Goursat plus distinct branch loci gives group S3^k. Chebotarev over F_p(s)
  then gives #{s : load 0} = (p-1)/3^k + O_k(√p) for every C.
- So no K_3 cap-K family can exist for p > P0(K). P0 is not computed.
- Scope: this is for fixed r only (the genus grows with r). It says nothing about recipes with r varying with p,
  such as μ4 with r chosen per p, as in the witnesses (r = 3, 7, 19, 23, 93, ...).
- The same applies to any fixed algebraic recipe whose monodromy coset contains derangements (Jordan). A bounded
  recipe would need an exceptional-cover structure. None is visible in any witness.
- This is a special case of the known general result: Asgarli–Ghioca–Yip, arXiv:2510.15332, Thm 1.3 (for fixed d and
  p > d, the minimum number of curves of degree 2..d whose union blocks tends to infinity with q; Entin's
  Chebotarev-type density theorem). It matches wave 9's L5 for r = 2 (attributed there to Szőnyi; AGY Thm 1.2).

## 5. New witnesses (solid)
- `witnesses/`: μ4 recipe, V = all 3 vertices, cap exactly 9 (each fails cap 8):
  - p = 401 (r=3, 1603 points);
  - 461 (r=7, 1843; superseded: kept as recipe data only, see below);
  - 677 (r=23, 2707);
  - 733 (r=14, 2931);
  - 797 (r=93, 3187);
  - 1229 (r=18, 4915).
- **Checks.**
  - All six pass compute/lsinv/verify_lines.py, compute/sweep/verify_pairs.py and the scratch builder's full load
    table.
  - p = 401 also passes src/verify.py. src/verify.py was not run on the other five; it is too slow on one core.
  - SHA256SUMS included.
- So c(PG(2,p)) <= 9 at these six primes. At p = 461 this gives no new bound: the reviewed cap-8 set in
  notes/research/2026-12-12_wave25_cap8_401/ (singer:571:1, 1713 points) predates this memo. At 401, 677, 733,
  797 and 1229, cap 9 is the best bound in the repo. They are not checked against the Illés-Pisinger tables
  (status: not found, not new).

## Strength summary
- **Solid:** stabilisers and orbit types (section 1; lead's computation, review confirmed only the monomial lower
  bounds at 149, 173, 197); the 1-D reformulations (section 2, restated); exact recipe counts R1-R3 within the stated
  scopes; six cap-9 witnesses (461 superseded by a cap-8 set).
- **Known in substance:** section 4 (special case of AGY Thm 1.3; the specialisation was verified in review).
- **Heuristic:** the extinction fit.
- **Not evidence:** absence outside the enumerated scopes. This covers k >= 6 curves (except r = 3, K = 8, closed in
  review), r = 2 at k = 5, the primes 379, 383 and 389 in R3, and all non-K_r, non-μm groups at p > 397.
