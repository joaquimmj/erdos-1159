# Adversarial review: wave 25 side lead "singerbarrier"

Date: 12 December 2026. The reviewer used independent code, all on one core under nice 19:
- an exact-cover solver with a different search strategy from `kr1d_search.c`, and its own vertex test;
- a direct all-lines checker on the whole plane;
- a separate construction of the Singer difference set.

Scratch: local scratch (not committed), w25side/singerbarrier_rev/ (xc.c, direct.py, dr.py, singer.py, r3C8.txt, r3C7.txt, r2C7.txt, r2C8.txt).

## Verdicts per claim

### Literature
- **AGY arXiv:2510.15332, Thm 3.1 / 1.2 / 1.3: CONFIRMED.** Checked against the repo copy (C01/agy.txt, lines 92-116 and 262-270).
  - Thm 3.1 covers bounded unions of reflexive curves of bounded degree, for q large.
  - The curves Γ_c close to y z^{r-1} = c x^r. This closure has degree r and is reflexive for p > r.
  - Caveat: the closure contains (0:1:0) and (0:0:1) but not (1:0:0). AGY therefore does not literally cover S when (1:0:0) ∈ S. "Known in substance" is still a fair description.
- **REFLEXIVE.md: CONFIRMED.** Fetched from GitHub today; it sits at results/asgarli-ghioca-yip-blocking-pencil/REFLEXIVE.md, added by PR 833.
  - Statement: if k ≤ log q/(8d log(2d)), then for q large in terms of d, at least q²/(2(d!)^k) lines miss the curves.
  - Hypotheses: degrees 2..d, Entin's hypotheses, satisfied when char > d.
  - The memo reports this accurately. Suggested edit: give the file's full path, since the top-level link does not show the file.
- **Novelty wording: CONFIRMED appropriate.** The memo says "folklore-level; not found in the sources read". Theorem K adds two things REFLEXIVE.md does not have:
  - explicit constants;
  - uniformity in r (REFLEXIVE.md needs q large in terms of d).
- Singer literature (Drudge EJC 2002; arXiv:0909.5669) and the blocked msp.org host: **UNVERIFIED**. Not load-bearing.

### Section 1 (K_r)
- **(K0) CONFIRMED.**
  - The orbit sizes on the three sides are p−1, (p−1)/gcd(r,p−1) and (p−1)/gcd(r−1,p−1), all ≥ (p−1)/r. A side is a line, so C < (p−1)/r excludes all side points other than the vertices.
  - Off the sides, y/x^r is invariant, so the orbits are exactly the Γ_c.
  - Direct check on the 17 witnesses: there are no side points, and S = V ∪ k curves with k = 4.
- **(K1) CONFIRMED.** The line x = x₀z meets Γ_c only at (x₀, c x₀^r, 1). Of the vertices it contains only (0:1:0), and it contains no side points.
  - The figure of 882 census SOLs: decomposing sol_size = k(p−1)+v gives k = 4 in 865 cases and k = 3 in 17 cases. CONFIRMED.
- **(K2) CONFIRMED.**
  - The substitution x = (β/α)u gives cγ u^r = u+1 with γ = β^{r−1}α^{−r}. The map (α,β) ↦ γ is a homomorphism onto F_p^*, because gcd(r−1, r) = 1, so each fibre has p−1 elements.
  - The vertex-line formulas were rederived independently.
  - The reviewer's direct all-lines count gave load histograms equal to the formula on all 17 kr:3 witnesses (11 from wave 23, 6 from wave 24). Every witness is K_3-invariant and blocking with cap 8.
  - Nit: for lines through (0:0:1), the memo should write α/c ∈ (F_p^*)^{g'} with g' = gcd(r−1,p−1). It currently writes β/c for both families of vertex lines.
- **(K3) CONFIRMED.**
  - From w = (u+1)/u^r: ∞ gives an r-cycle (u = 0), 0 gives an (r−1)-cycle plus a fixed point (u = ∞, u = −1), and the critical point u = r/(1−r) gives w₀ = (1−r)^{r−1}/r^r.
  - Riemann–Hurwitz: (r−1)+(r−2)+1 = 2r−2, so the cover is tame with no other branch points when p > r.
  - The group is 2-transitive (from the (r−1)-cycle) and contains a transposition, so it is S_r.
  - Goursat step: the tame π₁ of G_m is procyclic, and the abelianisation of S_r is C₂ (this also holds for r = 4, where V₄ ◁ S₄ has a non-abelian quotient). The sign field ramifies at w₀/c_k. So the group is S_r^k.
- **(K4) / Theorem K: CONFIRMED.** Re-derived line by line:
  - Genus: R–H with defect < D_J at each of 0 and ∞ and ≤ D_J/2 at each w₀/c_i gives g ≤ 1 + kD_J/4.
  - Error: (2 + kD_J/2)√p + 1 + (k+2)D_J ≤ (k+3)D_J(√p+1).
  - Σ_J D_J/Π j_c! = Π_c Σ_j binom(r,j) = 2^{rk}.
  - d_r ≥ 1/3: d_2 = 1/2, d_3 = 1/3, d_4 = 3/8, d_5 = 11/30, with limit 1/e.
  - The step from the bound to κ_r with (k+4)(3·2^r)^k is valid.
  - The companion statement (load rk) is also valid.
  - Minor:
    - The J = ∅ term loses k+1 points (γ = 0 and B), not k. This is absorbed by the slack, so the bound stands.
    - "Smallest of the six representatives" should read "smallest representative that exists". 1/r and similar representatives need gcd(r,p−1) = 1. The representative 1−r always exists.
- **Numerical claim "κ₃ ≥ 9 only for p ≳ 10^27": REFUTED (off by one, harmless).**
  - With the memo's own κ, the threshold is (k+4)·24^k·(√p+1) = p at k = 8, which gives p ≈ 1.74·10^24.
  - 1.2·10^27 is the threshold for k = 9, which would beat cap 9.
  - Edit: "p ≳ 1.7·10^24".
- **d_r^k check: CONFIRMED.** At p = 10007, r = 3, k = 4, over 300 random T, the mean number of uncovered γ is 124.2. The prediction is 123.5, and the lead reported 121.5 on its own sample. N_3 takes the values 0, 1, 3 with frequencies 0.3334, 0.4999, 0.1666.

### Section 2 (exact 1-D census)
- **CONFIRMED.** The reviewer's exact-cover solver (xc.c) agrees with the lead's tables on all 339 (p, r, K) cases it covers, down to the counts per k:
  - kr:3 at K = 8 and K = 7 for 101..997 (143 primes each);
  - kr:2 at K = 7 for 101..397.
- In particular:
  - kr:3, cap 8: no solution at any prime 401..997;
  - kr:3, cap 7: none at 151..997 (last at 149: k = 4, T = μ₄, one set);
  - kr:2, cap 7: none at 101..397;
  - the counts 2872 (p = 101) and 4 (331, 347, 353, 397) are reproduced exactly.
- Wave-24 census agreement: 140/140 resolved verdicts agree. 62 census timeouts are resolved, all "none"; this is the memo's 61 plus kr:2 at p = 337, K = 8.
- **kr:2, cap 8: CONFIRMED, and the reviewer closed the gap.** On all 53 primes 101..397, the reviewer's solver found only p = 103 (20 sets, k = 4; 10 more generic-valid T with k = 5 fail the vertex test). This agrees with the lead on 101..337. The lead did not run 347..397; the reviewer found none there, at 25-40 s per prime. These 10 primes are the 10 census timeouts the lead left open, all resolved as "none". The rows are in w25side/singerbarrier_rev/r2C8.txt (local scratch, not committed).
- Status: these are solver verdicts from two independent programs, with no certificate. The memo's label ("exhaustive by construction, no certificate") is accurate.
- Nit: the table cell "k = 4 at every p >= 131" should read "k = 4 solutions at every SAT prime ≥ 131 (p = 139 also has k = 3)".

### Section 3 (Singer)
- **(S1) CONFIRMED.** The reviewer built the Singer difference set from a primitive cubic over F_p:
  - p = 283, m = 73: |L̂(χ)|² = 283.000 for all 72 χ ≠ 1, and L takes values in [1, 8];
  - p = 211, m = 403: |L̂(χ)|² = 211.000.
  - Theory: a nontrivial character of Z_m lifts to a nontrivial character of Z_N.
- **(S2) CONFIRMED.** By Parseval, Σ(Λ−λ)² = (q/m)(mk−k²). With Bhatia–Davis this gives only C ≳ 4, the minimum of λ + λ/(λ−1).
- **(S3) CONFIRMED as stated, with a wording edit.**
  - H is semiregular, and the mean-load bound k ≤ Cm/(q+1) holds.
  - The witness p211 singer_111_1 has 777 = 7·111 points and is blocking with cap 8 (direct check).
  - "The only bound" overclaims. Edit to "the only bound we have".
- **(S4) CONFIRMED numerically; the argument is heuristic.**
  - Third central moments of L: 197.86 at p = 283, m = 73, and 241.17 at p = 211, m = 403. The "trivial bound" q^{3/2}(m−1)(m−2)/m² equals 4566.9 and 3042.2. All four numbers match.
  - The phrase "sieve error ≥ 2^{dk}√q, vacuous" describes why the K_r method does not transfer. It is not a theorem that no barrier exists. The memo's framing ("why the method stops") is acceptable.
  - The lead's report calls S2 and S3 "démontré". S2 is; S3 is an observation together with a trivial bound. Keep that distinction in the memo.
  - The Möbius-map description of L(c) was not checked: UNVERIFIED, not load-bearing.

### Heuristic section
- Labelled "not evidence". The independence-model numbers were not recomputed: UNVERIFIED, acceptable as labelled.

### Hygiene
- SHA256SUMS: all 7 files OK.
- **Problem:** results/tab_r2C8_337.txt contains a Python BrokenPipe traceback with an absolute local scratch path. That path is not marked as local scratch, and its directory name breaks the no-tooling-mention rule
- No other tooling mentions and no third-party text pasted. The REFLEXIVE.md statement is paraphrased with its formula, which is acceptable.

## Decision: GO for commit, after these edits
1. results/tab_r2C8_337.txt: delete the traceback lines, keep only the result line(s), and regenerate SHA256SUMS.
2. memo §1 "Effective size": replace "p ≳ 10^27" with "p ≳ 1.7·10^24" (κ₃ ≥ 9 ⇔ the k = 8 inequality fails).
3. memo (K2): for the (0:0:1) pencil, write α/c ∈ (F_p^*)^{gcd(r−1,p−1)}.
4. memo (K4): "smallest of the six representatives" → "smallest available representative (1−r always; 1/r etc. when invertible mod p−1)".
5. memo §2 table: reword "k = 4 at every p >= 131" (p = 139 also has k = 3).
6. memo (S3): "the only bound" → "the only bound we have".
7. Optional: give the full REFLEXIVE.md path (results/asgarli-ghioca-yip-blocking-pencil/REFLEXIVE.md, PR 833). Note that AGY Thm 3.1 does not literally cover the vertex (1:0:0).
8. Optional: in §2, record that kr:2 at K = 8 for p = 347..397 is now closed as "none" by the reviewer's independent solver. The kr:2 and kr:3 census at K ≤ 8 is then complete on 101..397 (kr:3 to 997). Label it as a reviewer computation, not part of the lead's tables.
