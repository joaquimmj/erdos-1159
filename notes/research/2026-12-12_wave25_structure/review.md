# Review of wave 25, lead "structure" (memo.md and witnesses/ in this directory)

Date: 12 December 2026. Adversarial review. One core, nice 19. My code is in local scratch (not
committed), w25side/structure_rev/, and shares no code with the lead's scripts:
- chk.c: a line-load checker for PG(2,p). It enumerates every line through every point.
- mu4.c / mum.c: brute force for the μm recipe over every r (no gcd filter) and every vertex set, using full line
  incidence.
- kr3.c: an exact counter for K_r curve unions. Its 1-D reduction was derived again here, and its vertex-line
  conditions were derived independently.
- build.py, wstruct.py, stabmono.py.

Logs are mu4_mine.txt, r3_mine.txt, r3K7_mine.txt, r3K8_k678.txt, allr_349.txt and allr_401.txt.

## Verdicts per claim

### 5. Six cap-9 witnesses: CONFIRMED (the novelty wording needs an edit)
- **Checksums.** `sha256sum -c SHA256SUMS` gives OK for all 6 files.
- **chk.c results.** At every prime the coordinates are valid, there are no duplicate points, min = 1 and max = 9.
  - Point counts are 1603, 1843, 2707, 2931, 3187 and 4915, as stated.
  - Both moment identities hold exactly (Σx_L = s(p+1), Σx_L² = s(p+s)).
- **Structure.** Each file equals {3 vertices} ∪ {(x, c x^r, 1) : c ∈ μ4, x ≠ 0} with the stated r (wstruct.py).
- **Brute force agrees.** mum.c gives min cap 9 at 1229 with r = 18 in the list. mu4.c gives min cap 9 at 401, 461,
  677, 733 and 797. So within the μ4 recipe, cap 8 fails at these primes.
- **Wording problem.** "These are the first repo witnesses above 397" / "There was no repo witness above 397" is
  wrong as the repo now stands.
  - notes/research/2026-12-12_wave25_cap8_401/ holds a reviewed **cap-8** set at p = 461 (singer:571:1, 1713 points).
    It was written before this memo.
  - So the p = 461 cap-9 witness is superseded. It gives no new bound.
  - At the other five primes (401, 677, 733, 797, 1229), cap 9 is the best bound in the repo.
- **Literature.** 401 lies inside the presumed Illés–Pisinger range (q up to about 600). 677..1229 lie outside it.
  "Not found, not new" is the right wording; keep it.

### 1. Inventory and stabilisers
- **Inventory (600 sets) and the exhaustive full-stabiliser claim for every set:** UNVERIFIED. I did not recompute the
  inventory and did not rerun a full PGL(3,p) stabiliser search.
- **Spot checks with stabmono.py.** This is the monomial part of the stabiliser, an exhaustive search over the 6
  permutations × diag(1, a, b).
  - p = 149 (r = 3, μ4): 4(p−1).
  - p = 173 (r = 7) and p = 197 (r = 19): 12(p−1).
  - These agree with the stated orders, but give only a lower bound on the full stabiliser.
  - Consistent with this, r² − r + 1 ≡ 0 mod (p−1)/4 holds at 173, 197 and 293, and fails at 149.
- **Wording slip.** "for 173, 197 and 293 (r=9)" reads as r = 9 for all three. Only 293 has r = 9.
- **Line-load gaps: CONFIRMED.** chk.c finds no load 4 at 173 and 197 (repo torus files). It finds no load 5 at 283
  for singer:1101:1, and also for singer:367:1. singer:73:1 at 283 has no gap.

### 2. One-dimensional form: CONFIRMED, with one small error
- **Substitution.** x = (b/m)u gives u^r = (m^r b^{1−r}/c)(u+1). u = 0 and u = −1 are excluded automatically. So the
  generic load is Σ_c f_r(s/c), and s covers F_p^*.
- **Validation.** One kr3 solution at p = 251 was expanded to points. chk.c gives cap 8 and min 1 for every
  vertex set with at least 2 vertices.
- **f_3.** The discriminant of u³ − tu − t is t²(4t − 27). At p = 10007 the densities are 0.3334 / 0.4999 / 0.1666
  for f = 0 / 1 / 3 (plus f = 2 only at t = 27/4). The discriminant rule has 0 violations.
- **Side-orbit argument (p > 65).** It is correct: side orbits have size at least (p−1)/gcd ≥ (p−1)/K > K once
  p − 1 > K².
- **Error.** "k = |C| <= K-1" is wrong. A line x = x0 carries k + [(0,1,0) ∈ V] points, so k = K is allowed with
  V = {(1,0,0), (0,0,1)}. The lead's own krenum.c allows k = K. The bound is k ≤ K.

### 3. Recipe enumerations
- **R1 (μ4): CONFIRMED for every finite value, with a wording fix.**
  - My unfiltered brute force over all p ≡ 1 mod 4 in 101..857 matches every numeric min cap in mu4.txt:
    - cap 7 at 149, 173 and 197;
    - cap 8 at 101, 157 and 293;
    - the cap-9 list.
  - Rerun outside 101..857: 1229 (cap 9) only. The rest of 881..1600 was not rerun.
  - **Wording fix.** "no blocking r at all" is false as stated. The lead's code skips r with gcd(r, p−1) > 8 or
    gcd(r−1, p−1) > 8. Without that filter, blocking sets do exist at those primes, but with huge caps: 457: 457,
    641: 161, 661: 45, 769: 65, 809: 405, and so on.
  - The filter is harmless for caps ≤ 9: a gcd of 9 or more forces cap ≥ 10. The wording should be "no blocking r
    with both gcds ≤ 8 (hence no cap ≤ 9)". The same applies to the μ3 statement "blocks at only 5 of 69 primes".
- **Other μm: spot-CONFIRMED.**
  - μ3: cap 7 at 103, cap 8 at 157, cap 19 at 109.
  - μ6: cap 9 at 103.
  - All four agree with mumulti_101_1000.txt.
- **R2 (K_3, k = 3, 4, 5, K = 8, every prime 101..997): CONFIRMED.** kr3.c agrees with r3counts.txt on all 429
  (p, k) counts, with 0 differences.
  - **Table error.** The column "349..389 | 0" is wrong: p = 353 has N1 = 4, which is 1 class. This agrees with
    wave 24, which found a kr:3 SOL at 353. The correct reading is 349: 0, 353: 1, 359..389: 0.
  - "~716" etc. are N1/4. They are not integers because some classes have a nontrivial scaling stabiliser. Say
    "N1/4".
  - **Extension found in review.** k = 6, 7, 8 at K = 8 and r = 3 give 0 at every prime 101..997, with no timeouts.
    With k ≤ K, the r = 3, K = 8 statement is therefore complete in k: the last K_3 cap-8 curve-union set is at 397.
  - At K = 7 with k = 3..6, the only sets are k = 3 at 101..139 and the μ4 set at 149 (k = 4). This confirms
    "cap 7 in K_3".
- **R3 (all r, K = 8, k ≤ 5): spot-CONFIRMED at 349 and 401.** Every r passing the gcd filter was run (not one r
  per class), with k = 2..5 and a 20 s limit.
  - p = 349: 0 solutions and no timeouts, r = 2 at k = 5 included.
  - p = 401: 0 solutions. Only r = 2 and r = 399 (the same class) at k = 5 timed out, as the memo states.
  - The other 8 primes were not rerun.

### 4. "Why fixed recipes must die": CONFIRMED for fixed r. NOT NEW: known in substance
- **Proof completed.** The step "Goursat plus distinct branch loci gives S3^k" can be made rigorous as follows.
  - At s = 27c/4 only copy c ramifies, and it ramifies simply (tamely, p > 3). So an inertia generator is a
    transposition in coordinate c and trivial in the other coordinates.
  - Conjugating it by the group, which is transitive in each coordinate, gives all of S3 × 1 × … × 1. So the
    geometric monodromy group is S3^k.
  - Chebotarev (Weil on the compositum) then gives (1/3^k)(p−1) + O_k(√p) lines of load 0. The genus depends only
    on k, so the bound is uniform in C.
  - Since k ≤ K, this rules out K_3 for p > P0(K). So the sketch is correct.
- **Scope limit to state.** The argument is for fixed r. The genus grows with r, and the witnesses use r that varies
  with p (3, 7, 19, 23, 93, ...). So it says nothing about "μ4 with r chosen per p". "Astronomically large" is
  unquantified; say "not computed".
- **Literature.** Read on arXiv on 12 Dec 2026: Asgarli–Ghioca–Yip, arXiv:2510.15332, "Blocking sets from a union of
  plane curves".
  - Their Thm 1.3: for fixed d and p > d, the minimum number of curves of degree 2..d whose union blocks tends to
    infinity with q. They prove it with a Chebotarev-type density theorem (Entin) applied to fixed-point-free
    Frobenius classes, counting about q²∏(1/d_i) skew lines.
  - The memo's section 4 is a special case of this: k curves y = c x^r of degree r, plus 3 vertices that block only
    O(p) lines.
  - So section 4 must cite AGY Thm 1.3 as the known general result, not present it as a new argument. Wave 9's L5
    citation (AGY Thm 1.2 for conics) covers only r = 2.

## Other checks
- **No tooling mentions** in memo.md or witnesses/ (grep). Scratch paths are marked as local scratch.
- **Not rerun:** src/verify.py at 401. My chk.c independently covers all six witnesses.

## GO / NO-GO
**GO for commit after these edits (all text-only):**
1. Section 5 and the summary: drop "no repo witness above 397" and "first repo witnesses above 397". Note the
   reviewed cap-8 set at p = 461 (wave25_cap8_401), so the 461 cap-9 file is superseded. Either keep it as recipe
   data, labelled as superseded, or remove it and update SHA256SUMS.
2. Section 3, R2 table: 353 has 1 class. Change the column to 349: 0, 353: 1, 359..389: 0, and label the counts
   N1/4. Optionally add the review's extension: k = 6..8 are empty for r = 3 at 101..997, so the K_3 cap-8 result
   holds for all k.
3. R1 and μ3: replace "no blocking r at all" with "no blocking r with gcd(r, p−1), gcd(r−1, p−1) ≤ 8 (so no
   cap ≤ 9)".
4. Section 2: "k <= K-1" → "k <= K".
5. Section 1: fix the "(r=9)" parenthesis (293 only).
6. Section 4: cite Asgarli–Ghioca–Yip arXiv:2510.15332 Thm 1.3 as the general known result. Grade section 4 as
   "known in substance; specialisation verified". State explicitly that it does not cover r varying with p.
   Replace "astronomically large" with "not computed".
7. Exact stabiliser orders and the 600-set inventory stay as the lead's computation. The review confirmed only the
   monomial lower bounds at 149, 173 and 197. Mark them that way, or leave them as they are with this caveat.
