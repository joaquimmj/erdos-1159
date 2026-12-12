# Review: wave 25b, one- and two-orbit Singer-subgroup sets, p <= 2003

Date: 12 December 2026. Adversarial review with independent code (local scratch (not committed): myD.c, myD2.c, ana.py,
build.py, chk.py; outputs single.jsonl, pairs.jsonl, rows_out.txt, chk_out.txt). At most 2 cores were used.
Nothing in the repo was edited except this file.

## Verdict: GO, but only after the required edits below

The exact one-orbit census is reproduced in full, both witnesses are valid, and the headline "largest p" numbers are
correct. Three things still have to change: a scan bug in variant (b) (8 table rows are wrong; the headline is not
affected), the in-family heuristic claim about log p growth (it contradicts the memo's own model), and some wording
that goes beyond the data.

## How the checks were done

- **Own Singer construction.** `myD.c` is written from scratch. It builds GF(p^3) = F_p[x]/(x^3 - c2 x^2 - c1 x - c0)
  and scans candidate polynomials in a different order from groups.py: c0 descending, cubic norms skipped, a root test
  first. It accepts a polynomial only when the first scalar power of x is x^N. It uses a different line functional
  from groups.py: D = {i : constant coefficient of x^i = 0}.
  - The construction was run for all 303 primes.
  - Difference-set property checked at 283, 461 and 631 (every nonzero difference occurs once).
  - Caveat: the first accepted polynomial turned out to be the x -> -x image of the groups.py polynomial, so it is
    the same projective generator. I therefore also used `myD2.c`, which skips to the 5th accepted polynomial and so
    gives a different primitive element. I re-ran it at p = 7, 11, 13, 47, 67, 79, 107, 283, 461, 631 and 1823.
    The minimum caps were identical and the orbit labels differed (for example 107: residue 43 against 28; 461: 110
    against 32), as expected under a multiplier.
- **Explicit point sets.** For individual rows I built the orbit as explicit coordinate triples (`build.py`) and
  counted all p^2+p+1 lines by brute force (`chk.py`: lines [0:0:1], [0:1:c] and [1:b:c], with a projective
  duplicate check).
- **Two-orbit census.** My own variant-(b) pair census covers all primes and all divisors. It pairs orbits of the
  same subgroup, with and without the Frobenius, whenever the union size is in [2.5p, 6p].

## Claims

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | One-orbit minimum cap per prime (table.txt column 2), all 303 primes | **CONFIRMED** | Own census matches every tabled prime. Eligible primes: 117. Rows: 27,128 = 113 f=0 + 27,015 f=1. Blocking: 1879 = 36 + 1843. |
| 2 | Largest p with one-orbit cap <= 7 / 8 / 9 / 10 is 107 / 461 / 631 / 1823; hit lists; counts 7 / 16 / 24 / 33 / 51 | **CONFIRMED** | Own census. |
| 3 | Shares 2.3 / 5.3 / 7.9 % of 303 primes; 6.0 / 13.7 / 20.5 % of 117; above 400: 1 / 3 / 10 | **CONFIRMED** | Arithmetic on the own census. |
| 4 | Medians 7.5 / 9 / 10 / 12 / 11 / 11, minima and "none" counts per range | **CONFIRMED** | Own census. |
| 5 | Row-level loads, including all 7 cap <= 7 hits | **CONFIRMED** | Brute-force all-lines checks on explicit coordinates, listed below. |
| 6 | Rebuilt p = 461 orbit is the repo witness | **CONFIRMED** (indirectly) | My orbit is in my own coordinates, so I could not compare point sets. Its full line histogram equals the wave-25 histogram exactly. Same-set identity rests on the wave-25 review. |
| 7 | pD = D + s0 | **CONFIRMED** | Own D at 283, 461 and 1999. |
| 8 | Two-orbit (b): largest p with cap <= 7 / 8 / 9 / 10 is 137 / 269 / 499 / 1231 (and 1913 for 11) | **CONFIRMED** | Own pair census. |
| 9 | Two-orbit (b) per-prime table, range table and "eligible 99"; "all pairs" were done | **REFUTED** (minor) | Scan bug, see below. 8 primes are wrong. |
| 10 | Two-orbit (a): >= 9 for p >= 11, >= 10 above 191, >= 11 above 991 | **UNVERIFIED** | Not recomputed independently. |
| 11 | Witness p631_K9_singer_921_1.txt: 2763 points, cap 9, blocking, one orbit of singer:921:1 | **CONFIRMED** | See witness section. |
| 12 | Witness p499_K9_singer_327_1_twoorbit.txt: 1962 points, cap 9, two orbits of singer:327:1 | **CONFIRMED** | See witness section. |
| 13 | Every cap <= 8 hit is already in the repo; 499 and 631 have no cap-9 witness elsewhere in the repo | **CONFIRMED** (spot check) | See below. |
| 14 | Model numbers 2.8 / 9.2 / 21.6 (Monte Carlo) and 3.5 / 11.1 / 26.5 (Poisson) above 400 | **CONFIRMED** | I recomputed the Monte Carlo expectations from symrand.jsonl. There are 40 draws per subgroup, as claimed. |
| 15 | "about 2.5 sigma" deficit at cap <= 10 | **INACCURATE** (understated) | See heuristic section. |
| 16 | "decay with p matches the model" | **CONFIRMED** (qualitative) | |
| 17 | "best cap should grow like log p" in this family | **REFUTED as stated** | See heuristic section. |
| 18 | "In this family the best cap grows with p"; "one- and two-orbit Singer sets do not give a bounded cap" | **OVERCLAIM** | This is heuristic, not data. In the data the family minimum is flat at 10 from 701 to 2003 (1823 still has 10). |
| 19 | Nothing committed or pushed | **CONFIRMED** | The memo dir is listed in .git/info/exclude, and no commit touches it. TRIED_LOG.md is unchanged. |
| 20 | Repo hygiene | **CONFIRMED** | No tooling mentions in the memo dir. No absolute scratch paths; scratch is written as local scratch (not committed). |

### Row-level checks (claim 5)

Each line gives p, d, f and residue r, the number of points, and the min and max line loads over all lines:

- 7, 19, 0, 0: 19 points, min 1, max 4.
- 11, 19, 1, 1: 57 points, min 3, max 7.
- 13, 61, 0, 0: 61 points, min 3, max 7.
- 47, 61, 1, 3: 183 points, min 1, max 7.
- 67, 217, 0, 0: 217 points, min 1, max 6.
- 79, 301, 0, 0: 301 points, min 1, max 6.
- 107, 127, 1, 28: 381 points, min 1, max 7.
- 461, 571, 1, 32: 1713 points, min 1, max 8. Its histogram equals the wave-25 histogram exactly.
- 631, 921, 1, 181: 2763 points, min 1, max 9. Its histogram equals the stored witness histogram exactly.
- 1823, 2899, 1, 565: 8697 points, min 1, max 10. Checked by a direct count on Z_N of |S ∩ (D+j)| for all j,
  without the reduction mod m.

### Scan bug in variant (b) (claim 9)

- **Cause.** In scan2.py, the pair records for f = 0 get mode 'a' whenever 2.5p <= d <= 6p, and 'b' otherwise. When
  2.5p <= d <= 3p, the coset pairs belong to both variants, but they were counted only under (a). This affects 22
  subgroups. Their union of two cosets (2d points) lies in the window, yet variant (b) never saw it.
- **Corrected variant-(b) minima** (my census):

  | p | table says | corrected | from |
  |---|---|---|---|
  | 281 | - | 10 | singer:727:0, cosets {0, 15} |
  | 337 | 12 | 11 | singer:883:0, cosets {0, 2} |
  | 653 | none | 11 | singer:1729:0 |
  | 811 | none | 13 | singer:2263:0 |
  | 1033 | none | 12 | singer:2677:0 |
  | 1367 | none | 13 | singer:4039:0 |
  | 1493 | - | 14 | singer:3787:0 |
  | 1511 | none | 14 | singer:4087:0 |

- **Effect on the memo's numbers.** Eligible primes for (b) go from 99 to 101. The all-p counts for cap <= 10 / <= 11
  go from 40 / 60 to 41 / 63. In the range table, 201-400 becomes eligible 13 with <= 10 / <= 11 at 11 / 13;
  401-700 at <= 11 becomes 9; 1001-1500 eligible becomes 28. The largest-p values (137 / 269 / 499 / 1231 / 1913)
  and the "701..2003 >= 10" statement do not change.
- **"All pairs".** No f = 1 pair class was skipped: there are no "skipped" records, and the MAXB limit never
  triggered. The 4.7 M (a), 23.8 M (b) and 41,877 f = 0 pair counts were re-summed from res.jsonl and match.

### Witnesses (claims 11, 12)

- `sha256sum -c SHA256SUMS`: OK for both files.
- My own all-lines checker (`chk.py`):
  - p = 499: 249,501 lines, min 1, max 9. The histogram equals the memo's.
  - p = 631: 398,793 lines, min 1, max 9. The histogram equals the memo's.
- Group structure. I used the groups.py matrices only to define the group: G = M^(N/d) together with the Frobenius
  matrix F, acting on column vectors.
  - The 631 set is invariant under both G and F and forms exactly 1 orbit of <G, F> with d = 921.
  - The 499 set is invariant under both G and F and forms exactly 2 orbits of <G, F> with d = 327.
- Hence c(PG(2,631)) <= 9 and c(PG(2,499)) <= 9 hold.
- Prior art: no p499 or p631 witness exists elsewhere in the repo. The stored wave-25 cap-9 witnesses are at 401,
  461, 677, 733 and 797. TRIED_LOG records only greedy cap 11 at 499.

### Prior bounds at the cap <= 8 primes (claim 13)

TRIED_LOG records equal or better bounds at 67 and 79 (cap 6, W4), 37 (cap 5), 163 (cap 7, W22C) and 229 / 283 /
359 (single-orbit Singer sets, W23). The cap-8 coset at 83 is already noted in W4. I did not trace every small prime
individually.

## Heuristic section

- **Exponent.** For f = 1 the code's exponent m/3 equals p/mu (approximately), as stated. For f = 0 (a single coset,
  mu = d(p+1)/N) we have p/mu ≈ m, but the code uses m/3. This is minor. The memo should say "about m/3 Frobenius
  classes of lines" rather than "p/mu".
- **The log p claim (claim 17) contradicts the model.** The family is restricted to orbit sizes 2.5p..6p, so
  mu = |S|(p+1)/N lies in [2.5, 6]. In the memo's own model, the factor P(Y >= 1)^(p/mu) = (1 - e^-mu)^(p/mu)
  already decays exponentially in p even with no cap restriction. At mu = 6 it is 0.44 at p = 2000, 2.6e-4 at
  p = 20000 and 1e-18 at p = 1e5.
  - So the model predicts that this family eventually has no blocking member at all, at about p ~ 10^4 to 10^5
    (heuristically). It does not predict a minimum cap of order log p.
  - Log p growth would need orbits of size about p log p, which is outside the family.
  - The data already lean this way: the share of eligible primes with no blocking orbit is 4/18, 6/16, 6/14, 11/18,
    14/28 and 13/23 across the ranges.
  - Required: replace "best cap grows like log p (in this family)" with "within the window the model predicts that
    blocking members disappear entirely for large p; caps of order log p would need orbits outside the window".
- **The 2.5 sigma figure (claim 15).** The memo divides by sqrt(E). I treated the primes as independent Bernoulli
  variables with the Monte Carlo probabilities and got these z-scores for p > 400 (83 eligible primes):
  - cap <= 8: z = -1.2 (1 observed, 2.8 expected);
  - cap <= 9: z = -2.6 (3 observed, 9.2 expected);
  - cap <= 10: z = -3.6 (10 observed, 21.6 expected, sd 3.2).

  The deficit is therefore larger than stated. It is still not a test: it assumes independent subgroups within a
  prime, and each per-prime probability comes from only 40 draws. Keep the "suggestive only" label but correct the
  number.

## Required edits (needed before GO)

1. **Fix variant (b).** Count f = 0 coset pairs with 2.5p <= d <= 3p under (b) as well. Then fix table.txt rows 281,
   337, 653, 811, 1033, 1367, 1493 and 1511, the memo's range table (column "eligible (pair b)" and the cap counts)
   and "99 eligible". State that the largest-p values are unchanged.
2. **Remove "grows" as a fact.** The memo's one-line answer and the summary say "the minimum cap grows with p" and
   "one- and two-orbit sets do not give a bounded cap". Replace them with what the data show: within p <= 2003, no
   one-orbit cap <= 8 after 461 and no cap <= 9 after 631; the family minimum is 10 throughout 701..2003. Unbounded
   cap is a heuristic expectation only. Also write "largest p <= 2003", not "the last prime".
3. **Fix the heuristic paragraph** as described in the heuristic section: within the window, blocking itself becomes
   exponentially rare, so the model does not give a log p minimum cap in this family. Correct the exponent wording
   for f = 0.
4. **Fix the deficit figure.** Replace "about 2.5 sigma" with "about 3.6 sigma under an independent-Bernoulli
   approximation (2.6 sigma at cap <= 9); suggestive only".
5. **Fix the TRIED_LOG entry `W25b-singer-oneorbit`.**
   - The novelty claim for c(PG(2,631)) <= 9 ... becomes "Not found elsewhere in the repo (not claimed new): ...".
   - "Why it stopped: ... do not give bounded cap (empirically to 2003 ...)" becomes "no cap <= 9 member for
     632 <= p <= 2003 (one orbit) or 500 <= p <= 2003 (two orbits); unboundedness is heuristic".
   - Add "variant (b) corrected after review (f = 0 pairs with d in [2.5p, 3p])".
6. **Optional.** Mark the variant-(a) figures as checked only by the original scan.
