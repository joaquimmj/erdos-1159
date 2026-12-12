# Wave 25b: one-orbit and two-orbit Singer-subgroup sets, all primes p <= 2003

Date: 12 December 2026. Local run, at most 3 cores. The full enumeration took 55 s (24 s for the post-review rerun)
and the random-model runs about 4 min. Scripts are in `scripts/` (copies from local scratch, not committed). Raw
output is in `data/` (res.jsonl, symrand.jsonl and the two summary printouts). The per-prime table is `table.txt`.

Question: do Singer-subgroup sets made of ONE orbit (or TWO orbits) give blocking sets with bounded cap along an
infinite set of primes? Or does their best max line load grow with p? Background: wave 23 found a one-orbit cap-8 set
at p = 283 (singer:1101:1, 1101 points), and wave 25 found one at p = 461 (singer:571:1, 1713 points).

**This is a family-only statement.** It is about unions of one or two orbits of a subgroup of the Singer cycle
(with or without the Frobenius), with orbit sizes in 2.5p..6p. It says nothing about other groups, about unions of
many orbits, or about c(PG(2,p)) itself.

## Answer in one line
Within p <= 2003, the largest p with a one-orbit cap <= 8 is 461 and the largest with cap <= 9 is 631; every prime
in 701..2003 has a minimum of >= 10 (or no blocking orbit at all), and the family minimum is flat at 10 on 701..2003
(1823 still has 10). Two-orbit unions do no better: the largest p <= 2003 with cap <= 8 is 269 and with cap <= 9 is
499. The data fit a Poisson-type random-line model in which the probability of a hit with fixed cap K decays
exponentially in p. That the cap is unbounded along this family is a heuristic expectation only, not shown by the data.

## Method (exact)
- **Singer difference set.** Write GF(p^3) = F_p[x]/(x^3 - c x^2 - b x - a), with (a,b,c) from
  `compute/lsinv/groups.py singer_matrix(p)`, so the companion matrix is the Singer matrix used by lsinv. Point i of
  PG(2,p) is x^i, for i in Z_N, N = p^2+p+1. D = {i : the x^2-coefficient of x^i is 0} is a line with p+1 points.
  `scripts/dset.c` checks that it has exactly p+1 elements and that x has projective order N. Line j is D + j.
- **Subgroup of order d** (d | N, m = N/d). Its cosets are the residue classes mod m. Let L(r) = #{t in D : t = r mod m}.
  For a union S of cosets with residue set T, the load on line j is sum_{t in T} L(t - j mod m). So all loads are
  convolution counts on Z_m. The Frobenius acts on points as i -> p i, so singer:d:1 orbits are the orbits
  {t, pt, p^2 t} on Z_m. If p = 1 mod m, the Frobenius does not enlarge the orbits and the f = 1 case is skipped.
- **Window.**
  - f = 0: one coset, size d, with 2.5p <= d <= 6p.
  - f = 1: one orbit, size 3d (or d for a Frobenius-fixed coset), with that size in [2.5p, 6p].
- **Two-orbit unions, all pairs.** The ">= 60 orbits" restriction was not needed. Two variants:
  - (a) both orbits in the window, so the union has 5p..12p points;
  - (b) the union size is in the window, so each orbit is about 1.25p..3p (the meaningful one for small caps).
  - For f = 0, pairs were reduced mod translation to {0, delta}, which gives the same loads. When 2.5p <= d <= 3p
    the coset pairs belong to both (a) and (b) and are counted under both (corrected after review; the first scan
    filed them under (a) only, which affected 22 subgroups and 8 primes of the (b) table).
  - Totals: 4.7 M pairs in (a) and 23.8 M in (b) for f = 1, plus 41,877 translation classes for f = 0.
- **What was enumerated.** Every prime 3 <= p <= 2003 (303 primes), every divisor d of N.
  - Single orbits: 113 f = 0 subgroups, and 218 f = 1 subgroups with 27,015 in-window orbits.
  - For each one: blocks?, max load, histogram over the m line classes (in res.jsonl; each class stands for d lines).
- **Model check.**
  - The rebuilt orbit (p = 461, d = 571, f = 1, orbit of residue 32) is, as a projective point set, identical to the
    repo witness `2026-12-12_wave25_cap8_401/witnesses/p461_K8_singer_571_1.txt`. Its class histogram x 571 is
    the wave-25 line histogram.
  - The results also agree with the wave-25 lsinv verdicts: 431 singer:469:1 and singer:397:1 have no cap-8 set, and
    the best one- and two-orbit caps there are 9; 499 singer:327:1 has no cap-8 set, and its best pair here is 9.
  - The Singer difference set satisfies pD = D + s0 (checked at 283, 461, 1999).

## Results (solid: exact enumeration of the stated family)
Minimum cap over blocking sets in the family, counted by primes. "Eligible" means some subgroup has an orbit in the
window.

| p range | #primes | eligible (one-orbit) | one-orbit cap <=7 / <=8 / <=9 / <=10 / <=11 | eligible (pair b) | pair (b) cap <=7 / <=8 / <=9 / <=10 / <=11 |
|---|---|---|---|---|---|
| 3-100 | 24 | 10 | 6 / 8 / 9 / 9 / 9 | 8 | 8 / 8 / 8 / 8 / 8 |
| 101-200 | 21 | 8 | 1 / 4 / 5 / 5 / 5 | 6 | 1 / 4 / 6 / 6 / 6 |
| 201-400 | 32 | 16 | 0 / 3 / 7 / 9 / 9 | 13 | 0 / 2 / 8 / 11 / 13 |
| 401-700 | 47 | 14 | 0 / 1 / 3 / 5 / 8 | 11 | 0 / 0 / 3 / 8 / 9 |
| 701-1000 | 43 | 18 | 0 / 0 / 0 / 1 / 3 | 14 | 0 / 0 / 0 / 5 / 9 |
| 1001-1500 | 71 | 28 | 0 / 0 / 0 / 3 / 10 | 28 | 0 / 0 / 0 / 3 / 9 |
| 1501-2003 | 65 | 23 | 0 / 0 / 0 / 1 / 7 | 21 | 0 / 0 / 0 / 0 / 9 |
| all | 303 | 117 | 7 / 16 / 24 / 33 / 51 | 101 | 9 / 14 / 25 / 41 / 63 |

- **Fractions over all 303 primes, one-orbit:** cap <= 7 at 2.3%, <= 8 at 5.3%, <= 9 at 7.9%. Among the 117 eligible
  primes these are 6.0%, 13.7% and 20.5%.
- **Fractions above 400** (226 primes, 83 eligible): one-orbit cap <= 8 at 1 prime (461), <= 9 at 3 primes (431, 461,
  631), <= 10 at 10 primes.
- **Largest prime with a one-orbit set of cap <= K:**
  - K = 6: p = 79. K = 7: 107. K = 8: 461. K = 9: 631. K = 10: 1823. K = 11: 1999.
  - One-orbit cap <= 8 hits: 7, 11, 13, 37, 47, 67, 79, 83, 107, 149, 163, 181, 229, 283, 359, 461.
- **Largest prime with a two-orbit (b) set of cap <= K:** K = 7: 137. K = 8: 269. K = 9: 499. K = 10: 1231.
  K = 11: 1913. These are unchanged by the post-review (b) correction, which changed the (b) minima at 281 (- to 10),
  337 (12 to 11), 653 (none to 11), 811 (none to 13), 1033 (none to 12), 1367 (none to 13), 1493 (- to 14) and 1511
  (none to 14).
- **Two-orbit (a)** (both orbits in the window, 5p..12p points): the minimum cap is >= 9 for all p >= 11, >= 10 for
  p > 191, and >= 11 for p > 991. Not useful. (Checked only by the original scan; not recomputed in review.)
- **Min cap per range, one-orbit** (min / median over primes with a blocking orbit; "none" = eligible primes with no
  blocking orbit):

  | p range | min | median | none |
  |---|---|---|---|
  | 3-200 | 4 | 7.5 | 4 |
  | 201-400 | 8 | 9 | 6 |
  | 401-700 | 8 | 10 | 6 |
  | 701-1000 | 10 | 12 | 11 |
  | 1001-1500 | 10 | 11 | 14 |
  | 1501-2003 | 10 | 11 | 13 |
- **Blocking is rare.**
  - Only 1843 of the 27,015 in-window f = 1 orbits block every line (6.8%).
  - Only 36 of the 113 f = 0 cosets block.
- **Eligibility is arithmetic.** 186 of the 303 primes have no divisor d of p^2+p+1 that puts an orbit in the window,
  for example every prime with p^2+p+1 prime or 3 x prime.
- **Witness verification.**
  - Every hit with cap <= 8 already has a repo witness or a recorded bound at least as good
    (small p: W3/W4/W9/W22 bounds; 83, 107, 137, 149, 163, 191 cap 7; 181, 211, 229, 269, 283, 359, 461 cap 8).
    So no cap-8 witness was added.
  - Two cap-9 sets at primes with no cap-9 witness in the repo (greedy gives 11 at 499; only kr:3 tables mention
    631) were checked and stored in `witnesses/` (SHA256SUMS, `sha256sum -c` OK):
    - `p631_K9_singer_921_1.txt`: 2763 points, one orbit of singer:921:1 (631^2+631+1 = 398793 = 433 x 921;
      residues {181, 181p, 181p^2} mod 433).
      - Checkers: verify_lines.py OK, verify_pairs.py OK, `python3 -I indep_check.py` (local scratch, not committed) OK (2 min 36 s).
        src/verify.py was not run (p > 600).
      - Histogram {1: 27630, 2: 58023, 3: 63549, 4: 71838, 5: 58023, 6: 53418, 7: 30393, 8: 22104, 9: 13815}.
      - verify_lines at cap 8 gives FAIL, as expected.
    - `p499_K9_singer_327_1_twoorbit.txt`: 1962 points, two orbits of singer:327:1 (249501 = 763 x 327; residues
      17 and 316 mod 763, each with its Frobenius images).
      - Checkers: verify_lines OK, verify_pairs OK, indep_check OK, src/verify.py OK (6 min 19 s).
      - Histogram {1: 24525, 2: 42183, 3: 45453, 4: 51993, 5: 34335, 6: 19620, 7: 18639, 8: 6867, 9: 5886}.
    - So c(PG(2,499)) <= 9 and c(PG(2,631)) <= 9: "not found in the repo" (Illés-Pisinger unread), not claimed new.

## Heuristic (stated; not a proof)
- **Exact facts used.**
  - sum_r L(r) = p+1.
  - sum_r L(r)^2 = p + d, because every nonzero difference occurs once in D. So Var L = (p/m)(1 - 1/m), the
    multinomial/Poisson value.
  - pD = D + s0, so the loads of a Frobenius-invariant (or single-coset) set are constant on the Frobenius orbits of
    line classes. That leaves about m/3 independent classes (the Frobenius classes of lines).
- **Model.** For an orbit with |S| points, mu = |S|(p+1)/N ~ |S|/p. The loads at about m/3 Frobenius classes of lines
  are independent Poisson(mu), so P(blocking with cap <= K) ~ P(1 <= Y <= K)^{m/3}. (For f = 1, m/3 ~ p/mu; for a
  single f = 0 coset, p/mu ~ m, but the computation uses m/3.) This is exponentially small in p for fixed K, while
  the number of candidate orbits per prime is only O(p). So the expected number of primes with a hit at fixed K is
  finite.
- **No log p growth inside the window.** The window fixes mu in [2.5, 6], so even with no cap restriction the factor
  P(Y >= 1)^{p/mu} = (1 - e^-mu)^{p/mu} decays exponentially in p (at mu = 6: 0.44 at p = 2000, 2.6e-4 at
  p = 20000, 1e-18 at p = 1e5). Within the window the model predicts that blocking members disappear entirely for
  large p (heuristically around p ~ 10^4 to 10^5); caps of order log p would need orbits of size about p log p,
  outside the window. The data already lean this way: the share of eligible primes with no blocking orbit is 4/18,
  6/16, 6/14, 11/18, 14/28 and 13/23 across the ranges.
- **Two random versions were compared with the data:**
  - (i) analytic Poisson as above;
  - (ii) Monte Carlo, 40 draws per (p, d, f): D is replaced by a random Frobenius-invariant (p+1)-subset of Z_N
    (a union of random orbits of i -> p i). A plain random subset ignores the m/3 structure and underestimates hits.

  Expected number of eligible primes with one-orbit cap <= 7 / 8 / 9 / 10 / 11:

  | range | observed | model (ii) | model (i) |
  |---|---|---|---|
  | all p <= 2003 | 7 / 16 / 24 / 33 / 51 | 13.9 / 22.6 / 34.8 / 49.7 / 64.8 | 18.0 / 27.3 / 38.7 / 55.2 / 72.4 |
  | 401..2003 | 0 / 1 / 3 / 10 / 28 | 0.4 / 2.8 / 9.2 / 21.6 / 36.2 | 0.5 / 3.5 / 11.1 / 26.5 / 43.1 |

  The decay with p matches. The real Singer sets do somewhat WORSE than the random models: for p > 400 at cap <= 10
  there are 10 hits against 21.6 expected, a deficit of about 3.6 sigma under an independent-Bernoulli approximation
  (2.6 sigma at cap <= 9: 3 against 9.2). This is suggestive only: it assumes independent subgroups within a prime,
  and each per-prime probability comes from only 40 draws. Possible cause: the exact second moment of a difference
  set; not investigated.

## Reading
- **Solid** (exact enumeration of the family, model checked against the repo witness and lsinv verdicts):
  - No one-orbit set with cap <= 8 at 462 <= p <= 2003, and no cap <= 9 at 632 <= p <= 2003.
  - No two-orbit set (union in window) with cap <= 8 at 270..2003, and no cap <= 9 at 500..2003.
  - From 701 to 2003 the family minimum is 10.
- **Heuristic:** this family does not give bounded cap along an infinite set of primes. The cap-8 hits at 283 and 461
  are the expected tail of a Poisson lottery. Within the 2.5p..6p window the model predicts that blocking members
  disappear entirely for large p, rather than a minimum cap of order log p (that would need orbits outside the
  window). Unbounded cap is a heuristic expectation only; in the data the family minimum is flat at 10 on 701..2003.
- **Not covered:** caps of unions of 3+ orbits (where lsinv found multi-orbit cap-8 sets, e.g. 283 singer:73:1),
  orbit sizes outside 2.5p..6p, and all non-Singer groups. Nothing here bears on c(PG(2,p)) beyond the two cap-9
  upper bounds.

## Untried
- Extend to 3-orbit unions with the union size in the window. The convolution method costs O(k^3 m) for k orbits.
- Explain the deficit against the random model (a third-moment / Jacobi-sum effect? see W25-singer-S1-S4).
- Push the one-orbit scan beyond p = 2003. It is cheap: the whole scan to 2003 took 55 s.

---

### W25b-singer-oneorbit — One- and two-orbit Singer-subgroup sets, all p <= 2003 (family census)
- **Wave / dir:** wave 25b, 2026-12-12_wave25b_singer_oneorbit (memo.md, table.txt, data/, scripts/, witnesses/)
- **Direction:** NO for the family (data, heuristic), plus two cap-9 upper bounds
- **Method & exact parameters:**
  - Singer difference set D from groups.py's Singer polynomial (point i = x^i, D = {i : [x^2] x^i = 0}).
  - The loads of coset unions of the order-d subgroup are convolutions of L = image of D in Z_m, m = N/d; the
    Frobenius is i -> p i.
  - All primes 3..2003 and all d | p^2+p+1. Single orbits of singer:d:0 (size d) and singer:d:1 (size 3d or d) with
    size in [2.5p, 6p]. All pairs of orbits: (a) both in the window, (b) union in the window (4.7 M + 23.8 M f = 1
    pairs, and 41,877 f = 0 translation classes). Variant (b) corrected after review (f = 0 pairs with d in
    [2.5p, 3p] now also counted under (b)).
  - Random models: Poisson with m/3 independent classes, and Monte Carlo with 40 random Frobenius-invariant
    (p+1)-subsets per subgroup. 55 s on 3 cores.
- **Outcome:**
  - Solid (exact for the family): the largest p with one-orbit cap <= 7 / 8 / 9 / 10 is 107 / 461 / 631 / 1823;
    the two-orbit (b) values are 137 / 269 / 499 / 1231 (largest p <= 2003). Every p in 701..2003 has family
    minimum >= 10, and the minimum is flat at 10 there.
  - Fractions over 303 primes, one-orbit cap <= 7 / 8 / 9: 2.3% / 5.3% / 7.9%. Only 117 primes are eligible at all.
  - Decay consistent with the random-line model; the Singer data are somewhat below the model (10 vs 21.6 hits at
    cap <= 10 for p > 400, about 3.6 sigma under independent Bernoulli; suggestive only).
  - Every cap <= 8 hit is already covered in the repo. Not found elsewhere in the repo (not claimed new):
    c(PG(2,631)) <= 9 (one orbit of singer:921:1, 2763 points) and
    c(PG(2,499)) <= 9 (two orbits of singer:327:1, 1962 points), each checked by 3-4 checkers.
- **Why it stopped:** finished; family-only answer: no cap <= 9 member for 632 <= p <= 2003 (one orbit) or
  500 <= p <= 2003 (two orbits); unboundedness is heuristic (Poisson model).
- **Untried variants:** 3-orbit unions with the union size in the window; orbit sizes outside 2.5p..6p; explaining
  the deficit against the random model; the scan beyond 2003.
