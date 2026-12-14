# Wave 46: YES constructions outside characteristic 3 from O(1) curves (q = 25, 49)

Status: research memo, reviewed (review.md); GO as a barrier note, NO-GO as a route: Lemma 0 and Props A–C are correct (Prop B brute-force checked, 0 violations) but folklore-level and limited to additive (subgroup) structure. Corrected: Prop B equality holds only for the Baer subplane with r = 2 and for S_A with Q = p; the original three-graph table admitted coincident graphs, and with three distinct graphs the true minimum at q = 27 is 6, not 4, and q = 25 has cap 6 at 5 of 22 exponents; the q = 47 set (cap 6) only conforms to the known c(47) ≤ 6. Required edits 1–7 applied.

Lens. Can the char-3 mechanism (Θ(q) points of S on O(1) curves, the additive two-graph of x³) produce (1..C)-sets in PG(2,p^r) for p ≥ 5, in particular with C ≤ p, i.e. below the Boros value p+1? Test at q = 25 and 49 against the neighbouring primes (23, 29; 47, 53), with q = 9 and 27 as char-3 controls.

Short answer.
- Additive (F_p-subgroup) curves: solid negative results, Props A and B. A full additive curve fits in a (1..C)-set only if C ≥ p+1. A partial one has density at most C/p. So "θ|S| points on K additive curves" forces p ≤ KC/θ.
- Non-additive monomial-graph unions (two and three distinct graphs, searched exhaustively in the stated shapes): in these monomial shapes, q = 25 and 49 do no better than the neighbouring primes. Prime 47 does strictly better than 49 (cap 6, which only matches the known c(PG(2,47)) ≤ 6). Genuine three-graph unions do not reproduce cap 4 at q = 27 (minimum 6).
- No construction with cap < p+1 that depends on the characteristic was found. The char-3 YES family is the small-p corner of Prop A.

Labels: SOLID = proved here (elementary, or from a cited theorem). DATA = computation, solver verdicts as stated. HEURISTIC = interpretation.

Field convention (needed to reproduce coefficient labels such as {1, 6, 9} at q = 25): GF(p^r) is F_p[x]/(m(x)) with m the first monic polynomial, in lexicographic order of its tail coefficients (constant term first), for which x is primitive (`scripts/gf.py`). This gives m = x² + x + 2 (q = 9, 25), x³ + 2x² + 1 (q = 27), x² + x + 3 (q = 49). With another modulus the same labels can give a different cap (e.g. cap 7 instead of 6 for x³·{1, 6, 9} at q = 25).

## 0. Prior work checked (not repeated)

- W33-type1n-primepowers: S_A = graph(x^Q) ∪ graph(νx^Q) ∪ {(0:1:0)} gives c(PG(2,p^r)) ≤ p+1. Linear and additive two-graph sets have a load ≥ p+1 (W12 Prop. L). This memo generalises the second point from "linear blocking sets" to "any (1..C)-set containing an additive coset" (Prop B), and makes it quantitative for partial cosets (Prop A).
- W14-segre (glt, tangents): weight-linear identities. Nothing used here.
- W31-directions Prop 2.1 (prime p): transversals determine ≥ (p+3)/2 directions. Its untried variant "Ball's s-divisibility version for p^h" is executed in Prop C.
- W34-c3 (DLT): x⁵ at q = 25 has 19 bijective slopes. W34-c4: hybrid two-graph with structured f and a free absorber fails at primes from p ≈ 23. W30-sumproduct: cap-4 searches at q = 25, 49, 121 in 54 invariant classes found nothing. W15-sq-witnesses: c(PG(2,25)) ≤ 5, c(PG(2,49)) ≤ 6 (Singer orbits).
- W44-sg-core: (x, x^p) has loads 0, 1, p. Roulleau arXiv:2412.19334 treats the cuspidal cubic in char 3.
- AGY arXiv:2208.13299 (irreducible low-degree curves are not blocking) and arXiv:2510.15332 (unions of curves).

## 1. Statements

Notation: q = p^r. AG(2,q) = F_q² is the affine part, with ℓ∞ the line at infinity. An "additive coset" is P0 + A with A ≤ (F_q², +). For a direction d (a 1-dim F_q-subspace) put B_d = A ∩ d. "Loads" are |S ∩ L|.

**Lemma 0 (SOLID, elementary).** If A ≠ 0, then B_d ≠ 0 for some direction d, and then |B_d| ≥ p. Every line of direction d meets P0 + A in ∅ or in a coset of B_d. So P0 + A is partitioned into |A|/|B_d| collinear sets of size |B_d| ≥ p.
*Proof.* Take a ≠ 0 in A and d = F_q a. Then B_d is a nontrivial subgroup of (F_q, +), so its order is a power of p. A line Q + d meets P0 + A in P0 + ((Q − P0 + d) ∩ A), which is empty or a coset of B_d. ∎

**Prop A (SOLID; additive density bound).** Let S have all loads ≤ C.
- (i) |S ∩ (P0 + A)| ≤ C|A|/p for every additive coset with A ≠ 0.
- (ii) Suppose S is a (1..C)-set and S ∩ AG(2,q) ⊆ ⋃_{i≤K}(P_i + A_i) ∪ R. Then Σ_i |A_i| ≥ (p/C)(q − |R|). In particular, if each |A_i| ≤ q ("curve-sized"), then K ≥ (p/C)(1 − |R|/q).
- (iii) If a fraction θ of S lies on K curve-sized additive cosets, then p ≤ KC/θ.

*Proof.*
- (i) Each of the |A|/|B_d| collinear blocks from Lemma 0 holds ≤ C points of S, and |B_d| ≥ p.
- (ii) |S ∩ ℓ∞| ≤ C < q+1, so some X ∈ ℓ∞ is not in S. Each of the q affine lines through X contains an affine point of S, and these points are distinct. So q ≤ Σ_i |S ∩ (P_i + A_i)| + |R| ≤ (C/p)Σ_i|A_i| + |R|.
- (iii) θ|S| ≤ KCq/p and |S| ≥ q+1. ∎

At q = p every subgroup is a point, a line or everything, so Prop A has content only for r ≥ 2. It holds verbatim in every characteristic. For p = 3, C = 4, K = 2, θ ≈ 1 it allows p ≤ 8: the char-3 family sits inside the bound.

**Prop B (SOLID; threshold p+1 for full additive curves).** Let |A| = q, with A not an F_q-line (e.g. the graph of any F_p-linear map that is not x ↦ mx, or the affine part F_{√q}² of a Baer subplane, = F_p² for r = 2). Then:
- (a) Every affine point Q ∉ P0 + A lies on a line that meets P0 + A in ≥ p points.
- (b) No (1..p)-set contains P0 + A. More precisely, every (1..C)-set containing P0 + A has C ≥ p+1.

*Proof.*
- (a) The q points of P0 + A lie one each on the q+1 lines through Q. A line of a direction with B_d = 0 carries ≤ 1 of them. A line of a "rich" direction carries 0 or |B_d| ≥ p of them. Suppose every rich line through Q carries 0. Then q ≤ (q+1) − n_rich, where n_rich is the number of rich directions, so n_rich ≤ 1. If n_rich = 0, then A = 0. If n_rich = 1, every nonzero a ∈ A lies in the single rich direction d0, so A ⊆ d0 and |A| = q makes P0 + A a line. Both are excluded.
- (b) Let S ⊇ P0 + A have cap ≤ p. A rich line with |B_d| > p already violates the cap. Otherwise, by (a) every affine Q ∉ P0 + A lies on a rich line already holding p points, so Q ∉ S. Also, no rich direction point (d) ∈ ℓ∞ is in S. Take a rich direction d. Only q/|B_d| < q lines of direction d meet P0 + A. A remaining line of direction d has no affine point of S, and its point at infinity (d) is not in S, so it is not blocked. ∎

Tightness: C = p+1 is attained when r = 2 by the Baer subplane (whose affine part is such a coset; for r ≥ 4 the Baer subplane has cap p^{r/2}+1 > p+1). For all p odd, r ≥ 2 it is attained by S_A (W33) with Q = p, which contains the full additive graph(x^p) (S_A has cap Q+1, so Q = p^e > p gives only Q+1).

Brute-force check (review): Prop B(a) holds over all F_p-subspaces of order q of F_q² that are not lines, at q = 4, 8, 9, 25, 27, 49 (0 violations).

Computer check (DATA): the anchored instances "S ⊇ graph(x^p)" are UNSAT at (q, C) = (25, 5) and (49, 7). They are also UNSAT at (25, 5) for the shifted graph x^5 + 3x + 7. They are SAT at (25, 6) and (49, 8): the solver returned 31- and 57-point sets, the Baer subplanes. File: out/sat_anchor.txt; these instantaneous runs used CaDiCaL. Prop B proves all four UNSAT verdicts, so no certificate is needed.

In char 3 (HEURISTIC interpretation): Prop B says that sets containing a full additive coset need C ≥ 4, which matches c(PG(2,3^r)) = 4. Prop B covers only sets containing a full additive coset; c ≥ 4 for all sets is a separate, independently known lower bound (PRIOR_ART L26 / Boros). Read this way, the x³ two-graph is the extremal case C = p+1 of Prop B, and its char-p analogue is S_A (Q = p) at cap p+1. Below p+1, full additive curves are impossible in every characteristic (this last sentence is SOLID, Prop B).

**Prop C (SOLID modulo Blokhuis–Ball–Brouwer–Storme–Szőnyi 1999 / Ball 2003; prime-power form of W31 Prop. 2.1).** Let S have all loads ≤ C with C < p, and let U ⊆ S be a transversal of q points (an affine graph of f: F_q → F_q after a choice of ℓ∞). Then U determines N ≥ (q+3)/2 directions.

*Proof.* Use the Blokhuis–Ball–Brouwer–Storme–Szőnyi theorem (JCTA 86 (1999)), completed by S. Ball (JCTA 104 (2003) 341–350); recalled from the literature, not re-read here. Let s = p^e be maximal such that every line in a determined direction meets graph(f) in a multiple of s points. Then:
- s = 1 and N ≥ (q+3)/2; or
- s ≥ p and q/s + 1 ≤ N ≤ (q−1)/(s−1); or
- s = q and N = 1.

In a determined direction some line meets U in ≥ 1 points, hence in ≥ s points. So s ≥ p > C is impossible. ∎ (The case C = p is not covered. Prop C is vacuous at p = 2. It is an immediate corollary of the cited theorem, so W31's untried variant is executed here but adds little.)

So at C < p every Θ(q)-point graph inside S looks like a graph over a prime field, at the level of directions.

**Corollary D (SOLID; the sharpened dichotomy).** The mechanism "a constant fraction of S on O(1) additive curves" is available only when p ≤ KC/θ (Prop A), and for full curves only when C ≥ p+1 (Prop B). For C < p every graph component is direction-generic (Prop C).

What stays open: Corollary D says nothing about non-additive curves (Hermitian-type, low-degree, monomial). For those, the question is whether q = p^r behaves differently from primes at all. Section 2 measures this.

## 2. Computations (DATA)

### 2.1 Two-graph shape, exhaustive over monomial pairs (scripts/twograph.c)

Shape: S = graph(x^k) ∪ graph(a x^l + b x + c) ∪ I, with I ⊆ ℓ∞ chosen optimally:
- slope (m) ∈ I iff some line of slope m misses both graphs;
- if I = ∅, one point of ℓ∞ is added, chosen to minimise the cap.

f = x^k is no loss of generality, using affine scalings and shears. The search is exhaustive over all exponents 2 ≤ k, l ≤ q−2 and all a ≠ 0, b, c. The output is the exact minimal cap ≤ the prune value (6 for q ≤ 29, 7 for q ≥ 47).

| q | min cap (two graphs) | which pairs |
|---|---|---|
| 9 | 4 | (3,3), (6,6) |
| 23 | > 6 | – |
| 25 | **6** = p+1 | only (5,5) (additive, = S_A) and (20,20) (20 ≡ 1−5: a coordinate permutation of the additive curve) |
| 27 | 4 | 16 pairs, incl. non-additive exponents 5, 6, 8, 11, 16, 19, 21, 22 with g = −x^k |

(Reproduced independently in review at q = 9, 23, 25, 27, 29; the q = 47, 49, 53 two-graph runs were not independently confirmed.)
| 29 | > 6 | – |
| 47 | > 7 | – |
| 49 | > 7 | (the additive k = 7 gives 8 = p+1, above the prune) |
| 53 | > 7 | – |

At q = 27 the non-additive cap-4 two-graphs have the same load histogram (1:470, 2:27, 3:52, 4:208) and the same point-profile invariant as the additive one (scripts/twograph_check.py). So they are presumably the same set under a collineation (HEURISTIC; no explicit collineation was computed).

### 2.2 Three-graph shape (scripts/threegraph.c)

Shape: S = graph(x^k) ∪ graph(a2 x^k + c2) ∪ graph(a3 x^k + c3) ∪ I, with three **distinct** graphs. This is the char-2 S_B shape and its analogues. The search is exhaustive over a2, a3, c2, c3.

Correction (review): `threegraph.c` as run never excludes (a2, c2) = (1, 0) or (a3, c3) = (1, 0), so graph 2 or 3 could coincide with graph 1 and the original run searched "at most three graphs". At q = 25 (k = 5, 20) and at every cap-4 exponent at q = 27 its best examples were two-graph sets with a duplicated graph. The table below gives the values with three distinct graphs, from the reviewer's independent search where they differ (q = 25, 27); the rows q = 23, 29, 47, 49 agree exactly with the original run, and q = 53 cannot be affected (coincident configurations reduce to two-graphs, which have cap > 7 there). Genuine three-graph unions do not reproduce cap 4 at q = 27; all cap-4 hits in the old run were the two-graph sets with a duplicated graph. Exponents searched:
- all exponents for q ≤ 29;
- 17–18 exponents for q = 47, 49, 53: {2..10, 12, 14, (q±1)/2, q−2, q−3, q−4, q−8, 42}.

| q | min cap (three graphs) | exponents attaining it |
|---|---|---|
| 23 | 6 | 16 of 20 |
| 25 | 6 | 5 of 22 (2, 3, 11, 14, 22) (distinct graphs; the old run's 5 and 20 were duplicated two-graphs) |
| 27 | **6** (not 4) | 16 of 24 (4, 5, 6, 7, 8, 10, 11, 12, 15, 16, 17, 19, 20, 21, 22, 23); x³ itself: 7 |
| 29 | 6 | 14 of 26 |
| 47 | **6** | 5 of 18 (3, 5, 10, 42, 44) |
| 49 | 7 | 6 of 18 (3, 5, 6, 10, 14, 46) |
| 53 | 7 | 11 of 18 |

Independent rebuild with the full incidence matrix (scripts/check_union.py):
- q = 25, x⁵ ∪ (x⁵ + 5x): cap 6, 50 points.
- q = 25, x³·{1, 6, 9}: cap 6, 74 points.
- q = 47, x³·{1, 4, 43}: cap 6, 140 points, 1 ≤ load ≤ 6.
- q = 49, x³·{1, 2, 4} (the cube roots of unity, i.e. y³ = x⁹): cap 7, 146 points.

All four agree with the C program (and were rebuilt independently in review). Note that the q = 25 x⁵ ∪ (x⁵ + 5x) set is a two-graph set. The q = 47 set is a (1..6)-set on three cubic graphs at a prime. It conforms to the known c(PG(2,47)) ≤ 6 and adds nothing beyond that bound. On the same exponent subset the square order 49 does worse than the primes 47 and 53 do in this shape, not better.

### 2.3 Thinned supports (scripts/run_support.py, sat_support.py; Glucose 4, about 10 s limits)

Question: is there a (1..5)-subset of K graphs y = a_i x^k (k = 2, 3, random a_i) together with ℓ∞? Controls are random supports of equal size. q = 23, 25, 29, three trials each.
- K = 4: all 27 instances UNSAT within 3 s, controls included.
- K = 6, 8: all UNKNOWN (one UNSAT at q = 23 for each K).

This is inconclusive and separates nothing. An unconstrained (1..5)-set at q = 25 exists (W15). The plain-SAT question "largest |S ∩ graph(x⁵)| in a (1..5)-set at q = 25" was UNKNOWN at t = 12 in 30 s (out/sat_partial_anchor_q25.txt; its line "feasible t=0" is the assumed starting value of the bisection, not a computed result). Not pursued further.

## 3. Assessment

- SOLID: Lemma 0, Props A and B (elementary), Prop C (from BBBSS 1999 / Ball 2003), Corollary D. They are elementary and folklore-level; Prop B substantially overlaps W12 Prop. L and the W33 outcome, and is the classical Rédei / linear-set fact in mild generality. Only the general (1..C)-set formulation of Props A–B was not found in the repo / literature read.
- DATA: in the monomial two- and three-graph shapes searched, unions show no advantage at q = 25 or 49 over the neighbouring primes. The only q = p²-specific curves that do well are the additive ones, at cap p+1, which is known (Boros / S_A with Q = p / Baer for r = 2). With three distinct graphs, q = 27 gives cap 6, not 4.
- HEURISTIC: the "Θ(q) points on O(1) curves" mechanism produces YES sets below p+1 only through non-additive curves, and in the shapes searched those look the same at p^r as at primes. So the witness trap is not escaped by moving to p^r with p ≥ 5 (in these shapes). Reading the char-3 family as the extremal case of Prop B (C = p+1) is an interpretation; c ≥ 4 is an independent known bound.
- Why it stops: Props A–C bite only on additive (subgroup) structure. A NO proof needs the missing step "bounded loads ⇒ intermediate-scale structure" for arbitrary (non-additive) S at prime p. Prop A shows additive structure is never the intermediate-scale structure once p > KC/θ. The barrier is unchanged.

Compute: about 45 CPU-min, 1 core, nice 19 (two-graph scans ≈ 8 min, three-graph ≈ 7 min, SAT ≈ 15 min, plus wasted interrupts).

## 4. Reproduction (run from this directory)

```
mkdir -p tables; for q in 9 23 25 27 29 47 49 53; do python3 scripts/gf.py $q tables/gf$q.bin; done
gcc -O2 -o scripts/twograph scripts/twograph.c; gcc -O2 -o scripts/threegraph scripts/threegraph.c
scripts/twograph tables/gf25.bin 2,3,...,23 6        # out/twograph_q*.txt
scripts/threegraph tables/gf25.bin 2,3,...,23 6      # out/threegraph_q*_aff.txt; scripts/run_three_big.sh for 47/49/53
cd scripts; python3 sat_support.py 25 5 60 all --anchor g:5:1:0:0   # Prop B check (out/sat_anchor.txt)
python3 check_union.py 47 3:1:0:0 3:4:0:0 3:43:0:0                   # independent rebuild
python3 run_support.py 5 4 3 12 23,25,29                             # thinning test
```

## 5. TRIED_LOG entry draft

### W46-yes-outside-char3 — O(1)-curve YES constructions at q = p^r, p ≥ 5 (q = 25, 49): additive threshold and monomial-union scans
- **Wave / dir:** wave 46, `2026-12-13_wave46_yes_outside_char3/` (memo.md, review.md; scripts/gf.py, plane.py, twograph.c, threegraph.c, twograph_check.py, check_union.py, sat_support.py, sat_partial_anchor.py, run_support.py, run_three_big.sh; out/)
- **Direction:** YES (constructions in fixed char p ≥ 5) + structural lemma for the witness-trap dichotomy
- **Method & exact parameters:**
  - Lemma 0 / Prop A (additive density bound), Prop B (full additive coset ⇒ cap ≥ p+1), Prop C (Ball 2003 at p^r: transversals determine ≥ (q+3)/2 directions when C < p).
  - Exhaustive two-graph search x^k ∪ (a x^l + b x + c) ∪ optimal ℓ∞ part, all exponents, q = 9, 23, 25, 27, 29 (prune cap 6) and 47, 49, 53 (prune 7).
  - Exhaustive three-graph search x^k ∪ (a2 x^k + c2) ∪ (a3 x^k + c3): all exponents for q ≤ 29; 17–18 exponents for q = 47, 49, 53 (the run admitted coincident graphs; distinct-graph values for q = 25, 27 from the review's independent search).
  - Field convention: first monic polynomial (lexicographic tail) with x primitive (x² + x + 2 at q = 25, x² + x + 3 at q = 49).
  - Independent Python rebuild of 4 sets and of 5 q = 27 sets.
  - Anchored SAT "S ⊇ graph(x^p)" at (25, 5/6) and (49, 7/8).
  - Thinned-support SAT, C = 5, K = 4, 6, 8 graphs, q = 23, 25, 29, random controls, Glucose 4, about 10 s per instance.
- **Outcome:**
  - SOLID: |S ∩ (P0 + A)| ≤ C|A|/p for any additive coset. Hence θ|S| points on K curve-sized additive cosets ⇒ p ≤ KC/θ.
  - SOLID: no (1..p)-set contains an additive coset of order q that is not a line (every off-coset affine point lies on a ≥ p-rich line; brute-force checked in review, 0 violations). Tight at C = p+1 (Baer for r = 2; S_A with Q = p). In char 3 this matches c = 4 (HEURISTIC reading; c ≥ 4 is an independent known bound).
  - SOLID modulo BBBSS 1999 / Ball 2003: at C < p every q-point graph inside S determines ≥ (q+3)/2 directions (C = p not covered).
  - Props A–C are folklore-level and limited to additive (subgroup) structure.
  - DATA: two-graph minimum cap: 4 at q = 9, 27; 6 (= p+1, additive only) at q = 25; > 6 at 23, 29; > 7 at 47, 49, 53.
  - DATA (three distinct graphs; corrected): minimum cap 6 at 23, 25 (5 of 22 exponents: 2, 3, 11, 14, 22), 27 (not 4; x³ itself 7), 29 and 47; 7 at 49, 53. The original run admitted coincident graphs, so its q = 27 cap-4 and q = 25 k = 5, 20 hits were two-graph sets. The prime 47 beats 49: a cubic-graph triple x³·{1, 4, 43} gives a 140-point (1..6)-set at p = 47, which conforms to the known c(47) ≤ 6 (adds nothing beyond the known bound).
  - DATA: q = 27 non-additive exponents give cap-4 two-graphs with invariants identical to the additive one (presumably equivalent; heuristic).
  - DATA: anchored SAT UNSAT at (25, 5), (49, 7), SAT at (25, 6), (49, 8) (Baer subplanes), as Prop B predicts.
  - DATA: thinned-support SAT: K = 4 UNSAT everywhere (controls too); K = 6, 8 UNKNOWN. Inconclusive.
  - ROUTE TO PROOF: no.
- **Why it stopped:** the only characteristic-specific curves (additive cosets) are excluded below p+1 by Props A and B in every characteristic. Non-additive monomial unions, in the shapes searched, show no p^r advantage over neighbouring primes. So moving from char 3 to p ≥ 5 gives no new YES mechanism below p+1, and the witness-trap barrier ("bounded loads ⇒ intermediate-scale structure") is untouched for non-additive S at prime p.
- **Untried variants:**
  - Non-monomial non-additive curves at q = p² (Hermitian-graph y = x^{p+1}, trace/norm mixtures, unions of conics with Frobenius-conjugate coefficients) in the two- and three-graph shapes.
  - Three-graph search with independent exponents k1, k2, k3 and linear terms (the "lin" mode of threegraph.c, not run), with coincident graphs excluded in the code.
  - An explicit collineation between the q = 27 non-additive and additive cap-4 two-graphs.
  - Largest |S ∩ graph(x^p)| in a (1..p)-set at q = 25 (needs a symmetric encoding; plain SAT UNKNOWN in 30 s).
  - Cap ≤ p at q = 125 (= 5³) from O(1) non-additive curves (C program feasible; not run).
