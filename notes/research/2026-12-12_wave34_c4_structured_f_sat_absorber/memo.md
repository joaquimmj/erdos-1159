# Wave 34: hybrid two-graph sets — fixed structured f, absorber g by SAT and local search

Status: research memo, reviewed (review.md); KILL of the hybrid YES route (search data, not SAT verdicts) — every f
fails from p ≈ 23 at |S| ≤ 2p + C + 1, and capped unrestricted and free two-graph controls fail at the same level,
so the obstruction is the size class |S| ≈ 2p (heuristic), not f; Prop. N (every cap-2 f, odd q ≥ 47) and Lemma M
(folklore) are correct but field-agnostic and off-centre; the "20–30% advantage" of cubic f is false (it fades to 0%
by p = 47). Required review edits R1–R10 applied (marked "corrected after review").

**Direction:** YES (construction). **Outcome:** KILL for the hybrid shape at C = 5, 6 on the tested primes.
Two by-products: Proposition N, a solid field-agnostic theorem that excludes the conic version at C = 4,
and Lemma M, a solid (folklore-level) moment bound that heuristically suggests why cubic f absorb slightly better at
small p.

## 0. Setting

Fix f : F_q → F_q. Look for S = graph(f) ∪ graph(g) ∪ I, where g : F_q → F_q ∪ {⊥} (at most one extra point
per vertical line) and I ⊆ ℓ∞. Write a(L) = |graph(f) ∩ L| and M_f for the set of lines with a(L) = 0. The
conditions are:

* every L ∈ M_f meets graph(g) ∪ I;
* a(L) + |(graph(g) ∪ I) ∩ L| ≤ C for every line L.

Choices of f: x², x³, x^{-1} (with 0 ↦ 0), x^r with r | p−1 and r ∈ {3,…,6} (pow3 or pow4), the Dickson
polynomials D_3 = x³−3x and D_5 = x⁵−5x³+5x. Controls:

1. random f of the same cap, found by min-conflicts local search (rand3 with two seeds, rand4, and "rand5",
   which came out with cap 4 or 5);
2. unrestricted cap-C blocking sets ("none").

Note: a random control with cap 2 does not exist. For every cap-2 f and every odd q, graph(f) ∪ {(0:1:0)} is a
(q+1)-arc (the vertical lines carry 2 points and ℓ∞ carries 1), so by Segre's theorem it is a conic; every cap-2
graph is, up to the obvious maps, the x² case (see §2; corrected after review, no q > 49 needed).

Scripts are in `scripts/`:

* `fixedf.py` is the SAT encoding: one-hot columns, at-least-one clauses on M_f, sequential-counter caps
  C − a(L). The copy `scripts/sat_shape.py` has a new mode `fixedf` that calls it.
* `ls_fixedf.c` + `run_ls.py` are a tabu/WalkSAT local search (the compiled binary is not kept; rebuild it with
  `cc -O2 -o scripts/ls_fixedf scripts/ls_fixedf.c` before running `run_ls.py`) on the same constraints. Every solution is
  re-verified in Python: all loads in [1, C], and the column constraint holds.
* `feasibility.py` checks counting feasibility.
* `conic_count.py` checks the incidence facts behind Proposition N and computes its threshold.
* `analyze_g.py` runs the structure tests on g.

Data are in `data/`.

## 1. SAT runs: the planned 1-h SAT sweep was not affordable, so local search was used

With CaDiCaL 1.9.5 and a 10 s timeout, **every** instance at p = 17 timed out, including the unrestricted
baseline. This holds for C = 5 (all 10 f) and for C = 6 (the 7 f tried before the sweep was stopped); see
`data/sweep_C5_T10_p17_only.txt` and `data/sweep_C6.txt`. Wave 33 had already seen twograph p = 17, C = 5 time
out at 400 s. Under the 45-min CPU budget, a 1-h-per-instance SAT sweep (≈ 180 instances) was impossible. I
replaced it with local search, which finds unrestricted cap-5 and cap-6 sets at p = 17 within 0.01 s. So the
comparison below is a **search-rate** comparison: 1 seed, 5 s per instance, "S t" = solved in t seconds,
"v k" = at best k violated lines remained. It is not a SAT/UNSAT verdict (label: DATA, heuristic for
UNSAT-ness).

### C = 6, p = 17 … 47 (`data/ls_sweep.txt`; entries are result / |M_f|)

| p | none | sq | inv | cube | D3 | D5 | pow_r | rand3 | rand3' | rand4 | rand≤5 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 17 | S0.0 | v2/137 | S3.8/129 | **S0.0**/97 | **S0.0**/97 | **S0.0**/97 | S0.0/109 (r=4) | v1/109 | v1/112 | v1/107 | v1/107 (= rand4) |
| 19 | S0.0 | v4/172 | v3/163 | v1/121 (a) | **S0.0**/121 | v2/123 | v1/121 (r=3) | v1/135 | S0.1/136 | v1/134 | v1/132 |
| 23 | S0.0 | v9 | v7 | v2/177 | v1/177 | v2/185 | – | v3/200 | v4 | v4 | v4 (= rand4) |
| 29 | S0.0 | v15 | v14 | v6/281 | v8 | v6 | v11 | v10/324 | v11 | v10 | v10 |
| 31 | S0.0 | v17 | v15 | v10/321 | v10 | v8 | v10 | v12/373 | v13 | v12 | v11 |
| 37 | S0.0 | v23 | v22 | v16/457 | v17 | v17 | v16 | v20/532 | v19 | v19 | v18 |
| 41 | S0.0 | v28 | v27 | v22/561 | v22 | v22 | v25 | v24/645 | v24 | v22 | v23 |
| 43 | S2.3 | v30 | v28 | v24/617 | v25 | v24 | v24 | v24/724 | v27 | v26 | v25 |
| 47 | v4 | v36 | v34 | v30/737 | v29 | v27 | – | v30/856 | v30 | v30 | v30 |

Footnotes (corrected after review): "rand5" is the identical function to rand4 at p = 17 and 23 (min-conflicts
stopped at cap 4), so the controls are fewer than the columns suggest. (a) The cube "v1" at p = 19 is a 1-seed
artefact: the review's independent local search solves cube at p = 19 in < 0.01 s.

### C = 5 (corrected after review: the full sweep p = 17…47 is in `data/ls_sweep.txt`)

| p | none | sq | inv | cube | D3 | D5 | rand3 | rand3' | rand4 |
|---|---|---|---|---|---|---|---|---|---|
| 17 | S (\|S\| = 44) | v6 | v5 | v1 | v1 | v1 | v3 | v3 | v3 |
| 19 | S | v9 | v7 | v4 | v4 | v5 | v5 | v6 | v5 |
| 23 | v1 | v14 | v12 | v10 | v9 | v10 | – | v11 | v11 |
| 29 | v14 | v21 | v20 | v18 | v19 | v21 | v19 | v18 | v18 |
| 37 | v25 | v31 | v31 | v29 | v28 | v32 | v28 | v28 | v28 |
| 47 | v36 | v42 | v41 | v41 | v41 | v52 | v40 | v40 | v42 |

At C = 5 the unrestricted baseline **also fails from p = 23** (v1, 14, 17, 25, 30, 32, 36 at p = 23…47), and cube is
no better than rand3 from p = 37. So at C = 5 the 5-s search does not tell the shapes apart, and the C = 5 data are
not evidence against the hybrid specifically.

### Prime powers q = 9 and 27, 4 s (`data/ls_q9_27.txt`)

| q | C | none | sq | cube | rand3 |
|---|---|---|---|---|---|
| 9 | 4 | v1 | v4 | **S, \|S\| = 13** | v2 |
| 9 | 5 | S | S | S | v1 |
| 27 | 4 | v23 | v23 | **v9** | v23 |
| 27 | 5 | v8 | v18 | v8 | v15 |

At q = 9, x³ is the Frobenius map. Its graph lies in a Baer subplane PG(2,3), and the search returns the
13-point Baer subplane, with g almost everywhere ⊥. At q = 27, x³ is additive: its graph meets every line in
0, 1 or 3 points (n_2 = 0 in `feasibility_C6.txt`). It is the only f whose cap-4 run gets near a solution
(9 violations against 23 for everything else). This is the characteristic-3 effect again; nothing like it
appears at primes.

### Unrestricted sizes and the window

Unrestricted cap-6 solutions have |S| = 42, 51, 66, 88, 97, 111, 127, 129 at p = 17 … 43, that is 2.5p–3.0p.
(The upper end is 3.1p: 97/31, 127/41.) The hybrid shape forces |S| ≤ 2p + C + 1. So it sits at the **lower
edge** of the size window, not at its centre, and it fails there. (HEURISTIC reading, consistent with W33 twograph:
two graphs is the wrong size class at primes.)

**Reviewer controls (corrected after review; the main evidence for the size-class reading; HEURISTIC: crude
size-cap move, 1 seed, 30 s, independent code not kept in the repo).**
* Unrestricted search capped at |S| ≤ 2p + 7, C = 6: p = 23 solved (53 points); p = 29 best 8; p = 31 best 14;
  with |S| ≤ 49 at p = 23, best 4.
* Free two-graph (at most 2 free points per column, f and g both free), C = 6: best 2 / 8 / 11 / 17 violated lines
  at p = 23 / 29 / 31 / 37.
* These sit at the level of the hybrid with cube/D3 (6–8 at p = 29, 8–10 at p = 31). Fixing f costs almost nothing;
  the failure belongs to the two-graph shape and the size class |S| ≈ 2p, not to the choice of f.

### Verdict against the stated criteria

* **SUCCESS** ("C = 5 or 6 solved at most p up to 47 with structured f, at a markedly higher rate"): not met.
  Structured f solve at C = 6 only for p ≤ 19.
* **KILL**: met in substance (search data, not SAT verdicts). C = 6 already fails for every f from p = 23. The
  minimum number of violated lines grows by roughly 1 per unit of p from p = 23 (cube: 2 → 30 from p = 23 to 47).
  The unrestricted baseline keeps solving through p = 43, but at |S| ≈ 2.5p–3.1p; capped at |S| ≤ 2p + 7 it fails
  at the same level as the hybrid (reviewer controls above). Within the hybrid family, structured cubic-type f
  (cube, D3, D5, pow3) are better than random f of the same cap only at small p: cube against rand3 has 43% fewer
  violations at p = 23 and 29, about 20% at 31 and 37, 8% at 41, 6% at 43 and 0% at 47, so the edge disappears by
  p ≈ 41–47 (corrected after review). At p = 19 a random control (rand3, fseed 2) also solved. §3 gives a heuristic
  reading of the small-p edge.

## 2. Proposition N (near-packing for the conic) — SOLID, field-agnostic

**Setting.** q is odd. f = x², or more generally any f whose graph G satisfies "G ∪ {(0:1:0)} = Q is a conic".
This holds for **every** cap-2 f and every odd q (corrected after review): graph(f) ∪ {(0:1:0)} is a (q+1)-arc,
since the vertical lines carry 2 points and ℓ∞ carries 1, so by Segre's theorem it is a conic, and ℓ∞ is tangent
to it. Prop. N therefore covers every cap-2 f.

**Facts** (checked by `conic_count.py` at q = 9, 11, 13, 27, 31):

* M_f consists of the q(q−1)/2 passants of Q, all affine and non-vertical, together with ℓ∞.
* An affine point off Q lies on (q+1)/2 passants if it is internal (it then lies on no tangent), and on
  (q−1)/2 passants if it is external (it then lies on 2 affine non-vertical tangents).
* (1:m:0) lies on (q−1)/2 passants; (0:1:0) lies on none.
* Vertical lines are secants of Q through (0:1:0), with a(L) = 1.

**Proposition N.** Let S = G ∪ T ∪ I have all loads in [1, C], with at most one point of T on each vertical
line. Then:

* (a) |I| ≤ C, |T| ≥ (q−1)(q−C)/(q+1), and the passant excess E := Σ_{passants}(|L ∩ S| − 1) satisfies
  E ≤ q + C(q−1)/2.
* (b) **C = 4 is impossible for every odd q ≥ 47** (any characteristic).
* (c) For C = 5, through each internal P ∈ T all but at most 7 + π(P) of the (q−1)/2 non-vertical secants
  carry exactly two further points of T; for external P the slack is about 11 + π(P) (two tangents of capacity
  C − 2 = 3; corrected after review). Here Σ_P π(P) ≤ 5E = O(q). So T must be an approximately exact
  "secant-triple system": roughly q²/6 secants of Q carry three points of T (an approximate count), and the
  passants are hit almost exactly once.

**Proof.**

*(a)* The line ℓ∞ contains no point of G, so |I| ≤ C. Double counting over the passants gives

  Σ_{passants} |L ∩ S| ≤ ((q+1)/2)·|T| + ((q−1)/2)·|I ∖ {(0:1:0)}|.

This sum must be at least the number of passants, q(q−1)/2. Using |T| ≤ q and |I| ≤ C gives both stated
bounds.

*(b) and (c)* Fix P ∈ T. Its other T-points ("partners") lie on non-vertical lines through P. Every vertical
line carries at most one T-point, so no partner lies on the vertical line through P. The non-vertical lines
through P have these capacities:

* a non-vertical secant has a = 2, so it holds at most C−3 partners;
* a tangent has a = 1, so it holds at most C−2 partners;
* the remaining partners lie on passants; call their number π(P).

Counting the lines through P gives

* for internal P: |T| − 1 ≤ ((q−1)/2)·(C−3) + π(P);
* for external P: |T| − 1 ≤ ((q−3)/2)·(C−3) + 2(C−2) + π(P).

Summing over P ∈ T:

  Σ_P π(P) ≤ Σ_{passants} n_L(n_L − 1) ≤ C·E, where n_L = |L ∩ S| ≤ C on passants.

For C = 4 the per-point bound gives π(P) ≥ |T| − 1 − (q+5)/2 ≈ (q−19)/2. Hence

  |T|·(q−19)/2 ≲ 4(3q − 2),

which fails for q ≥ 47. The exact inequality is evaluated in `conic_count.py`, which prints threshold 47.
For C = 5 the per-point bound has no slack, and that gives (c). ∎

**Primality test.** The argument never uses primality, so a prime-only conclusion cannot come from it. At
q = 9 the conic shape with C = 4 also fails in the local search, and at q = 27 it is not excluded by (b)
because 27 < 47. The exact-once limit of (c) ("T meets every passant exactly once") is the **dual, under the conic polarity,** of
Giulietti, *Line partitions of internal points to a conic in PG(2,q)* (arXiv math/0607118), which classifies line
sets partitioning the internal points (with Segre–Korchmáros / Aguglia–Korchmáros as predecessors; corrected after
review). Dualised, such a T is a chord minus Q (polar of an external point), a tangent minus its point, or, for
square q, a Baer subplane. (ℓ∞ minus (0:1:0) is itself such a set.) Lines have load q+1, so the near-packing is
forced towards linear sets, which are forbidden. A **stability version** of Giulietti's theorem would push
(b) to C = 5 and 6. That is plausible but unproved (OPEN), and it would again be characteristic-free.

**Analytic form of (c), for the record.** Put D(x) = 4(g(x) − x²). The point (x, g(x)) and the line of slope m
lie on a common passant iff (m−2x)² + D(x) is a nonsquare. Exact packing means: for every m, the map
s ↦ s² + D((m−s)/2) restricted to the preimage of the nonsquares is a bijection onto the nonsquares. In
particular Σ_s χ(s² + D((m−s)/2)) = O(1) for every m. If D has bounded degree, Weil's bound makes these sums
of size √q with typical values, but the joint bijectivity fails by a positive proportion (the AGY
containment). So bounded-degree g is excluded here, as expected (HEURISTIC, not written out).

## 3. Lemma M (heuristic reading of the small-p edge of cubics) — SOLID, elementary, folklore

**Lemma M** (elementary, folklore-level; no novelty claimed). For any f : F_q → F_q whose graph has cap a, |M_f| ≥ q(q−1)/a + 1. Equality holds iff every
non-vertical line meets graph(f) in 0, 1 or a points.

**Proof.** Every pair of graph points lies on exactly one non-vertical line, so
Σ_m Σ_b mult(mult−1) = q(q−1). For mult ≥ 1, mult(mult−1) ≤ a(mult−1), and for each slope m the sum
Σ_b (mult−1) over the values b that are hit equals the number z_m of missed b. ℓ∞ is always missed. ∎

**Data** (`feasibility_C6.txt`):

* x³ and D_3 are near-extremal at primes: |M_f| = 97 against the bound 91.7 at p = 17, and 561 against 547.7
  at p = 41 (corrected after review; the earlier figures omitted the "+1").
* At q = 9 and 27, x³ is exactly extremal (n_2 = 0).
* Random cap-3 f sit about 15% above the bound; conics sit at the cap-2 bound q²/2, the worst case.

The hybrid needs g ∪ I to cover M_f. The average number of M_f-lines through a point off the graph is about
|M_f|/q, so a g with q points covers about |M_f| lines on average: the covering is tight **for every f**. The
counting slack, cover − |M_f| = Σ_x max_y mdeg(x, y) + (C best points at infinity) − |M_f|, is only Θ(q):

* 70 / 79 / 95 for sq / cube / rand3 at p = 17;
* 166 / 263 / 302 at p = 41.

This slack is positive, so counting does not refute C = 6. But the covering is a Θ(q)-slack packing problem
for a function g, and local search fails at it from p = 23. Cubic f make |M_f| as small as possible (Lemma M).
That this explains their small-p edge is only HEURISTIC (corrected after review), and there is counter-evidence:
at p = 17, pow4 (|M_f| = 109) solves while rand3 (|M_f| = 109) fails; the slack ordering ranks rand3 (95, 302)
above cube (79, 263), yet rand3 does worse; and the edge vanishes at p ≥ 41.

## 4. Structure of the absorbers g found

Seven solutions are available: p = 17 for inv, cube, D3, D5, pow4 and p = 19 for D3, rand3; all have C = 6 and
|I| = 6. The tests in `analyze_g.py` compared each g with a random partial function on the same domain
(`data/analyze_g.txt`):

* **Degree.** The interpolation degree of g is 15–18, the generic value for a function of that length.
* **Affine fit.** The best agreement of g with νf(αx+β)+c is 5–8 points, against 5–8 for random g.
* **Cubic fit.** The best agreement of g with a cubic through 4 of its points is 6–8 points, the same as
  random.

So **g is not of bounded degree** at these p, and the AGY containment is not triggered. These p are too small
to tell, though: degree ≈ p is what any g looks like there.

**One exception:** f = inv at p = 17. There g(x) = c(xμ_4)/x with c ∈ {7, 5, 8, 8} on the four cosets of μ_4,
so S is a union of hyperbola pieces xy = c over μ_4-cosets. It is invariant under the torus
(x, y) ↦ (ζx, ζ^{-1}y), ζ ∈ μ_4. It has 39 points and loads {1:106, 2:100, 3:52, 4:20, 5:14, 6:15}. This is a
coset union on the pencil of hyperbolas xy = c. It is the same type as W31-elliptic-pencil and the W1-A16 /
W25 stabiliser searches, and it does not persist: inv fails at p = 19 and beyond.

## 5. What this says

* The planned YES route does not work. Fixing f and absorbing with a single g sets |S| ≤ 2p + C + 1, at the
  low end of the window. The covering of M_f is then an O(p)-slack near-packing (§3), and at primes it fails
  from p ≈ 23 for C = 6. Structured f help at most at small p (heuristically through Lemma M: fewer missed
  lines), the edge fades to 0% by p = 47, and the conic (x², x^{-1}) is the worst choice. The reviewer controls
  (capped unrestricted, free two-graph) fail at the same level, so the obstruction is the size class |S| ≈ 2p
  (heuristic), not f.
* NO side: Proposition N is a clean shape-specific impossibility for C = 4 (q ≥ 47). It uses no primality,
  and it does not act at the centre of the window, so by the criteria set in advance it is **not** a step
  towards the NO proof. The missing step "bounded loads ⇒ intermediate-scale structure" is untouched.
* Novelty: Proposition N was not found in the repo / literature read; it is a near-packing companion of the
  dual of Giulietti's theorem (and of Aguglia–Korchmáros). Lemma M is elementary folklore; no novelty claimed.

## 6. Limitations

* The verdicts at p ≥ 23 come from 5 s, 1-seed local search, not from SAT/UNSAT. The planned 1 h SAT per
  instance was infeasible under the budget; even the unrestricted p = 17 instances time out at 10 s in
  CaDiCaL.
* The C = 5 sweep (p = 17…47) does not discriminate: the unrestricted baseline also fails from p = 23.
* Proposition N(b) is proved only for C = 4.

## TRIED_LOG entry draft

### W34-c4_structured_f_sat_absorber — Hybrid two-graph: fixed structured f, absorber g by SAT / local search
- **Wave / dir:** wave 34, `2026-12-12_wave34_c4_structured_f_sat_absorber/`
- **Direction:** YES (construction) → kill + shape theorem
- **Method & exact parameters:**
  - Shape: S = graph(f) ∪ graph(g) ∪ I, g one point per column or ⊥, I ⊆ ℓ∞ (a sub-case of the W33 two-graph
    shape).
  - f ∈ {x², x³, x^{-1}, x^r (r | p−1, r ≤ 6), D_3, D_5}.
  - Controls: random f of the same cap (min-conflicts), and unrestricted search.
  - SAT (`fixedf.py`, mode `fixedf` in the copied `sat_shape.py`; CaDiCaL, 10 s): all p = 17 instances time
    out, including unrestricted.
  - Local search (`ls_fixedf.c`; 5 s, 1 seed): p = 17..47 at C = 5 and C = 6; q = 9, 27 at C = 4, 5.
  - Reviewer controls (independent LS, 30 s, 1 seed): unrestricted with |S| ≤ 2p + 7, and free two-graph, C = 6.
  - Counting feasibility for every f; structure tests on g (degree, νf∘affine, low-degree fit, μ_r-coset
    tests).
- **Outcome:**
  - DATA (kill; search data, not SAT verdicts): at C = 6 the structured f solve only at p ≤ 19 (cube, D3, D5,
    pow4, inv at 17; D3 at 19; cube at 19 with the review's code). From p = 23 every f fails, the minimum number of
    violated lines growing by about 1 per unit of p (cube: 2 → 30 from p = 23 to 47). The unrestricted search
    solves through p = 43, with |S| ≈ 2.5–3.1p while the shape forces |S| ≤ 2p + C + 1. Cubic-type f beat random f
    only at small p (43% fewer violations at p = 23, 29; 0% at 47); a random control also solved at p = 19.
    Conics (x², x^{-1}) are worst. At C = 5 the unrestricted baseline also fails from p = 23 (no discrimination).
  - DATA (reviewer controls): unrestricted |S| ≤ 2p + 7 solves at p = 23, fails at 29 (best 8) and 31 (best 14);
    free two-graph best 2/8/11/17 at p = 23/29/31/37. Same level as the hybrid, so the obstruction is the size
    class |S| ≈ 2p (heuristic), not f.
  - DATA (q = 9, 27): x³ (Frobenius or additive) is the only good f. At q = 9 it gives the Baer subplane, cap 4;
    at q = 27 it is closest to cap 4 (9 violations against 23).
  - SOLID (Prop. N, field-agnostic): for every cap-2 f and odd q (graph(f) ∪ {(0:1:0)} is a conic by Segre),
    the hybrid with C = 4 is impossible for q ≥ 47. For C = 5 it forces an approximate "secant-triple" packing, a
    near-version of the dual of Giulietti's exact-once classification (Aguglia–Korchmáros).
  - SOLID (Lemma M, folklore): |M_f| ≥ q(q−1)/cap + 1, with equality iff the loads are in {0, 1, cap}. x³ and D_3
    are near-extremal; that this explains their small-p edge is heuristic only. The covering slack is Θ(q) for
    every f.
  - DATA: the g found have generic degree and no affine relation to f; one μ_4-invariant hyperbola-coset
    union at p = 17 (inv) that does not persist.
- **Why it stops:** with a single absorber, the shape sits at the low end of the window, |S| ≈ 2p, where the
  covering is an O(p)-slack near-packing; capped unrestricted and free two-graph controls fail at the same level
  (size class, heuristic). Structured f only lower |M_f| (Lemma M). No primality is used anywhere.
- **Untried variants:**
  - a stability version of Giulietti's theorem (it would extend Prop. N to C = 5, 6; characteristic-free);
  - two absorbers g_1, g_2 (|S| ≈ 3p, centre of the window) with f cubic;
  - exact SAT/DRAT for the size-capped unrestricted instance |S| ≤ 2p + C + 1 at p = 29, C = 6 (the one experiment
    that would turn the size-class heuristic into data).
