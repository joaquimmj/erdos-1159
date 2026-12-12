# Wave 25, side lead "singerbarrier": family barriers for split-torus (K_r) and Singer-coset blocking sets

Date: 12 December 2026. Scope: families of group-invariant sets only. Nothing here bounds c(PG(2,p)).
Scratch: local scratch (not committed), w25side/singerbarrier/ (kr1d.py, histchk.py, kr1d_search.c, vcheck.py,
runall.sh, singer.py, tab_*.txt). Copies of the solver and checker: `tools/`; raw result tables: `results/` (SHA256SUMS in this directory). The kr:2, K = 8 run was stopped after p = 337 (CPU budget).

## Literature checked first
- Asgarli–Ghioca–Yip, arXiv:2510.15332 v2 (text already in the repo, C01/agy.txt): Thm 3.1/1.3 (Entin's Chebotarev):
  a *bounded* number of reflexive curves of bounded degree is not blocking for q large; Thm 1.2: conics need ≥ c log q.
- 1337isnot1337/solved-conjectures, results/asgarli-ghioca-yip-blocking-pencil/REFLEXIVE.md (GitHub, PR 833,
  unrefereed, read 12 Dec): effective form, k ≤ log q/(8d log 2d) curves of degree ≤ d (char > d) leave ≥ q²/(2(d!)^k) skew lines for q large in d.
- Web search (Singer subgroup orbits, line intersections, Gauss sums): only small-case intersection-number papers
  (Drudge, EJC 9 (2002) R15; arXiv:0909.5669 §5); no barrier of the kind sought. msp.org host blocked (not read).
So for K_r with r fixed, "few orbits ⇒ not blocking" is known in substance (AGY Thm 3.1 + REFLEXIVE.md; the
closures of the Γ_c contain (0:1:0), (0:0:1) but not (1:0:0), so AGY does not literally cover S when (1:0:0) ∈ S).
What is added below is (i) a pencil lemma that makes "few orbits" automatic, (ii) an exact 1-D reduction, (iii) an
explicit, elementary, r-uniform constant, (iv) an exact solver that closes the census timeouts. Folklore-level; "not
found in the sources read", not "new".

## 1. K_r = {diag(t, t^r, 1)}, 2 ≤ r ≤ p−2: solid (proofs; numerical checks)
Let S be K_r-invariant with every line load in [1, C], C < (p−1)/r.
- **(K0) Sides.** A K_r-orbit on a side has size p−1, (p−1)/gcd(r,p−1) or (p−1)/gcd(r−1,p−1) ≥ (p−1)/r and lies on
  that side, so S ∩ sides ⊂ {vertices}. Hence S = V ∪ ⋃_{c∈T} Γ_c, Γ_c = {(x, c x^r, 1) : x ≠ 0}, |T| = k.
- **(K1) Pencil lemma: k ≤ C.** Each line x = x₀z (x₀ ≠ 0) through (0:1:0) meets each Γ_c in exactly one point,
  so its load is k + [(0:1:0) ∈ S]. (All 882 census SOLs: k ∈ {3, 4} ≤ K.)
- **(K2) Exact 1-D reduction.** A line y = αx + βz (αβ ≠ 0) avoids the vertices and S∩sides; with x = (β/α)u it meets
  Γ_c in N_r(cγ) points, γ = β^{r−1}α^{−r}, N_r(w) = #{u ∈ F_p : w u^r = u + 1}. (α,β) ↦ γ is onto F_p^* with fibres
  of size p−1. Lines through (1:0:0) have loads v + g·#{c ∈ T : β/c ∈ (F_p^*)^g}, g = gcd(r,p−1); lines
  through (0:0:1) have loads v + g'·#{c ∈ T : α/c ∈ (F_p^*)^{g'}}, g' = gcd(r−1,p−1). So a K_r-instance is: T ⊂ F_p^*,
  |T| = k ≤ C, with 1 ≤ Σ_{c∈T} N_r(cγ) ≤ C for all γ, plus vertex conditions. Check: the full load histogram from
  this formula equals the direct count on all 17 kr:3 witnesses of waves 23/24 (p = 151..397).
- **(K3) Monodromy.** f_w(u) = w u^r − u − 1 over F̄_p(w) (p > r, tame) is branched only at w = ∞ (r-cycle), w = 0
  ((r−1)-cycle + fixed point), w₀ = (1−r)^{r−1}/r^r (transposition). Hence Gal = S_r (2-transitive + transposition).
  For distinct c₁..c_k the covers f_{c_iγ} of the γ-line have distinct third branch points w₀/c_i; a common subfield
  of M_k and M_1⋯M_{k−1} is tame and ramified only over {0, ∞}, hence cyclic, hence inside the sign (quadratic)
  field of M_k, which is ramified at w₀/c_k (odd inertia): contradiction unless trivial. By Goursat, Gal = S_r^k,
  geometric = arithmetic.
- **(K4) Sieve (Theorem K).** For γ outside B = {w₀/c}, 1[N=0] = Σ_{j≤r} (−1)^j binom(N, j) exactly (N ≤ r). Expand the
  product over c ∈ T; each term counts F_p-points of the curve X_J of ordered distinct root tuples, which is
  geometrically irreducible (S_r^k is transitive on them), of degree D_J = Π (r)_{j_c} over the γ-line and genus
  ≤ 1 + kD_J/4. Hasse–Weil on the normalisation, minus ≤ (k+2)D_J points over B ∪ {0,∞}, gives error ≤ (k+3)D_J(√p+1);
  Σ_J D_J/Π j_c! = 2^{rk}. Result:
  #{γ : every Γ_c misses all lines of class γ} ≥ d_r^k p − (k+3)2^{rk}(√p+1) − k, d_r = Σ_{j≤r}(−1)^j/j! ≥ 1/3.
  **Theorem K.** If S is K_r-invariant and blocking with cap C, then C ≥ (p−1)/r or C ≥ k ≥ κ_r(p), where
  κ_r(p) = min{k : (k+4)(3·2^r)^k(√p+1) ≥ p} ~ ln p / (2 ln(3·2^r)). So the cap tends to infinity uniformly for
  r = o(log p) (apply with the smallest available coordinate-permutation representative of r: 1−r always; 1/r etc. when
  invertible mod p−1).
  Companion (same proof, 1[N = r] = binom(N, r)): if (k+4)(r!)^k(√p+1) < p, some generic line has load rk.
- **Effective size is useless at census scale.** κ₃(p) ≥ 9 (needed to beat cap 8) only for p ≳ 1.7·10^24 (where the
  k = 8 inequality fails); empirically the uncovered fraction is d_r^k (r = 3, p = 10007: 121.5 uncovered γ on average
  for k = 4 vs 123.5 predicted).

## 2. Exact 1-D census of kr:2 and kr:3 (solid as computation; solver verdicts, no certificate)
`kr1d_search` enumerates T ∋ 1 (scaling T ↦ sT is a symmetry) with load pruning, for every k ≤ C; `vcheck.py` then tests
the 8 vertex choices. Exhaustive by construction.
| family | K | primes | solutions found (count of T containing 1, all k <= K) | none at |
|---|---|---|---|---|
| kr:3 | 7 | 101..397 (53) | 101: 6, 103: 7, 107: 3, 109: 15, 113: 3, 127: 3, 139: 6 (k = 3); 149: 1 (k = 4) | the other 45, incl. the census timeouts 347, 353, 383, 389 |
| kr:3 | 7 | 401..997 (90) | none | all 90 |
| kr:3 | 8 | 101..397 (53) | every prime except those at right; counts fall from 2872 (101) to 290 (197), 24 (263), 4 (331, 347, 353, 397); k = 4 solutions at every SAT prime >= 131 (p = 139 also has k = 3) | 313, 349, 359, 367, 373, 379, 383, 389 |
| kr:3 | 8 | 401..997 (90) | none | all 90 |
| kr:2 | 7 | 101..397 (53) | none | all, incl. census timeouts 307..397 |
| kr:2 | 8 | 101..331 (42) | 103 only (20, k = 4) | the other 41 (census: dfs timeouts) |

- Agreement with the wave-24 census (dfs, orbit level): 140/140 resolved (p, K, r) verdicts agree; 61 census timeouts
  are resolved, all as "none". kr:2 at K = 8: p = 337 also none; 347..397 not done (stopped; ~5 min per prime on one core).
  Review computation (independent solver, not part of the tables above): kr:2 at K = 8 is "none" at all 10 primes
  347..397, so the kr:2 and kr:3 census at K ≤ 8 is complete on 101..397 (kr:3 to 997).
- **kr:3 has no cap-8 set at any prime 401..997** and no cap-7 set at any prime 151..997: group-only, but exhaustive.
  With k <= C (K1) and the 1-D form, this is a complete search of the family, not a timeout.
- Runtime: under 1 s per (p, k) for kr:3 at p <= 997; kr:2, K = 8 is the slow case (k up to 8, weak pruning).

## 3. Singer subgroups H (order d, index m = N/d): what holds and why the method stops
- **(S1) Solid, folklore (= A16(A)).** For a union of cosets T ⊂ G/H ≅ Z_m: Λ = L ∗ 1_T with L the image of the Singer
  difference set in Z_m, |L̂(χ)|² = q for every χ ≠ 1 (Gauss sums over F_{q³}). Checked: p = 283, m = 73 (d = 1101):
  |L̂|² = 283.000 for all 72 χ; loads in [1, 8] (the wave-23 single-orbit cap-8 set); p = 211, m = 403: |L̂|² = 211.000.
- **(S2) Solid: magnitudes give exactly the second moment.** Σ_c(Λ(c) − λ)² = qk(m−k)/m is the global identity
  Σx_L² = s(q+s) divided by d; with Bhatia–Davis it only gives C ≥ 4 (the wave-24 moment barrier).
- **(S3) No pencil lemma.** H is semiregular on points and lines, so no point sees each orbit a fixed number of times;
  the only bound we have is k ≤ Cm/(q+1) (mean load). Data: p = 211, singer:111:1, cap 8 with 7 orbits.
- **(S4) Why the K_r sieve fails (precise).** The analogue of N_r is L(c) = #{z ∈ P¹(F_q) : μ(z)^d = c}, μ a Möbius
  map over F_{q³}: a degree-d condition, and blocking forces d ≥ (q+√q+1)/k. The sieve error is ≥ 2^{dk}√q, vacuous.
  The third moment already needs cancellation among ~m² Jacobi sums of size q^{3/2}: at p = 283, m = 73 the actual
  third central moment is 198 against the trivial bound 4567 (p = 211, m = 403: 241 vs 3042). No theorem supplies
  that cancellation; this is the repo's Obstruction (O) in exact form.

## Not evidence (heuristic)
- Independence model for kr:3 (N iid with P(0,1,3) = 1/3, 1/2, 1/6): expected solution classes, log10 E:
  cap 7, k = 3: +0.2 at p = 197, −1.5 at 307; cap 8, k = 4: +1.4 at 397, +0.4 at 499, −0.6 at 601, −4.9 at 997.
  It overcounts (397: E ≈ 25, actual 1 class up to scaling) and puts the kr:3 cap-8 cutoff near p ≈ 550; the exact
  search (section 2) puts it at 397/401. The cap-7 cutoff it predicts (~200) matches the data (last SOL 149).
- d_r is smallest at r = 3 (1/3 vs 1/2 at r = 2 and → 1/e): this is why kr:3 is the most productive class.

## Summary by strength
- Solid: (K0)–(K4) with Theorem K (K_r cap → ∞ for r = o(log p)); exact 1-D reduction verified on 17 witnesses;
  (S1)–(S3). Known in substance: the fixed-r qualitative case (AGY Thm 3.1) and a log bound for bounded-degree unions
  (REFLEXIVE.md).
- Solver verdicts (exhaustive, no certificate): section 2; in particular kr:3 is dead at cap 8 on 401..997.
- Not proved: any Singer-coset barrier for bounded k with d ≍ q (needs Gauss/Jacobi-sum phase cancellation).
