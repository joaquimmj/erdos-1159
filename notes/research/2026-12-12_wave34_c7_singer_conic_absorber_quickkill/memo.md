# Wave 34 / c7: Singer one-orbit set + conic absorber (quick kill)

Status: research memo, reviewed (review.md); killed, no route to a proof — the premise is empty on 701..2003
(census reproduced independently: 24,004 orbits, min 10 missed orbits for K ≤ 7), conics see missed orbits like
random lines (φ_max ≈ 0.58), and the only rigorous piece (Prop. 3, corrected to d ≥ 5p + 7) excludes nothing for
d ≲ 2p (Conjecture J); the q = 81 Baer orbit shows a proof must use that q is not a square. Required review edits
R1–R5 applied (marked "corrected after review").

Date: 13 December 2026. One core, nice 19. Total compute about 20 minutes of wall time (census 1 min, z-summary
1 min, phi searches 11 min, structured family 2 x 0.6-3.6 min, Fourier constants 15 s, q = 9/27/81 control 1 s).
Scripts are in `scripts/` (build first: `gcc -O2 -o scripts/dset scripts/dset.c`, copied from wave 25b). Raw output is in `data/`. Nothing was committed.

## 0. The question

Direction YES, cheap kill expected. Take a one-orbit Singer set O (wave-25b family: a coset of the Singer subgroup
H of order d, or its Frobenius orbit, with |O| in [2.5p, 6p]) with max line load K in {6, 7} that misses only one or
two H-orbits of lines. Then try to block the missed lines with a set B on a conic Γ. Every line meets Γ in at most
2 points, so the final cap is at most K + 2 <= 9. That would beat the flat family minimum 10 on 701..2003 and the
repo's cap-9 range (p <= 1229).

A missed line can be blocked from Γ only if it is tangent or secant to Γ. So the step needs a conic with **no
external line among the missed lines**. Measure: φ(Γ, A) = fraction of the missed line set A that is non-external
to Γ. We need φ = 1.

## 1. Verdict in one paragraph

**Killed, at two levels.**

1. **(SOLID, exact for the family)** The premise is empty. For p in 701..2003 there is no one-orbit Singer set in
   the window with K <= 7 that misses fewer than 10 line orbits. The best case is p = 809, d = 2653, K = 7 with
   z = 10 missed orbits, i.e. 26,530 missed lines. If the line orbits must have size about 1.2p (d in [p, 1.5p]),
   the minima are z >= 30 at K <= 7, z >= 16 at K <= 8 and z >= 6 at K <= 9.
2. **(DATA, conic equidistribution)** Even the idealised case fails, where only ONE or TWO line orbits of size
   about 1.2p are missed. Over 10^6 random conics plus hill climbing, and over all 1.57 M conics in the
   normaliser-structured family, φ_max is 0.58–0.60. Random line sets of the same size give the same value
   (0.57–0.58). The excess over 1/2 shrinks as the set grows. More search does not move φ_max toward 1: it
   follows the binomial tail. φ = 1 has probability about 10^{-326} per conic, against about 10^{14.6} conics.

The barrier is real but conditional. A rigorous version (Prop. 3 below, using the Deligne bound) excludes φ = 1
only for d ≥ 5p + 7 (corrected after review). Any bound uniform in k ≠ 0 (the only kind Deligne gives) cannot go
below d ≈ 2p. The regime d ≈ 1.2p needs cancellation among the m ≈ 0.8p complete sums, which is Conjecture J
(W28-p5-torusK, Conj. J_j / Prop. S; W29-conjJ-lit is its negative literature check). Char-3 control: at q = 81
the Baer-subplane line orbit (d = 91 ≈ 1.12q) has φ = 1 exactly for a conic over F_9. So any proof of φ < 1 at
d ≈ 1.1–1.2q must use that q is not a square (the Baer obstruction); in particular primality suffices to exclude
this example (corrected after review).

## 2. Setup (as in W25b, recomputed)

GF(p^3) = F_p[x]/(x^3 − c x^2 − b x − a), with (a, b, c) taken from `compute/lsinv/groups.py singer_matrix`.
- Point i is x^i, and D = {i : [x^2] x^i = 0}.
- Line j is D + j, with coordinate vector r_j = e_2^T M^{−j}, where M is the companion matrix. This was checked
  against D + j at p = 101.
- H = subgroup of order d, and m = N/d. Point cosets and line orbits are the residues mod m.
- The Frobenius acts by i -> p i on points and by j -> p j + s0 on lines (pD = D + s0).

Conic classification (`conic_lib.selftest`, brute force over all lines at p = 7, 11, 13, 29: 0 mismatches). Take
a nondegenerate dual conic S (S ∝ adj Q) normalised so that χ(−det S) = +1. Then the line a is
- tangent iff a^T S a = 0,
- secant iff χ(a^T S a) = +1,
- external iff χ(a^T S a) = −1.

## 3. Results

### 3.1 Census of the premise (SOLID; `census.py`, `zsummary.py`, `data/census_701_2003.jsonl`, `data/zsummary_701_2003.txt`)

The scan covers all primes 701..2003 and all d | p^2+p+1. It takes f = 0 cosets (u = 0 represents all of them)
and f = 1 Frobenius orbits with size in [2.5p, 6p]: 24,004 orbits in total, 11,006 of them with d in [p, 1.5p].

| bound on K | min z (any d) | instance | min z with d in [p, 1.5p] | instance |
|---|---|---|---|---|
| K <= 7 | 10 | p = 809, d = 2653 (= 3.28p), coset 0 (Frobenius-fixed) | 30 | p = 823, d = 903, orbit {37, 303, 411} |
| K <= 8 | 3 | p = 811, d = 3007 (= 3.71p), coset 0 | 16 | p = 823, d = 903, orbit {300, 572, 630} |
| K <= 9 | 3 | as above | 6 | p = 829, d = 1087, orbit {102, 162, 369} (K = 9) |

So for p in 701..2003 there is no K <= 7 one-orbit set that misses only 1 or 2 line orbits, and none with
z <= 9. (Reproduced exactly by the review with independent code, a different primitive cubic and the trace-zero
hyperplane; the only K ≤ 7 set with z ≤ 12 in the whole range is p = 809, d = 2653. Hygiene note, corrected after
review: `census.py` also writes f = 1 records with |T| = 1; these are Frobenius-fixed cosets that duplicate the f = 0
record, e.g. both p = 809 lines in `data/census_701_2003.jsonl`. `zsummary.py` requires |T| = 3 and is unaffected.) This repeats the wave-25b picture: K <= 7 forces the loads into a narrow band, and in this range that
comes only with many empty classes. The nearest real instances need a conic that is non-external to 9,021 lines
(811) or 26,530 lines (809).

### 3.2 φ_max by random search + coordinate ascent (DATA; `phi_search.py`, `run_phi.sh`, `data/phi_runs.jsonl`)

Method:
- Random normalised dual conics, scored in vectorised form (a^T S a = F·s mod p, then a Legendre table).
- Then coordinate ascent: for each of the 6 coefficients try all p values, until no improvement. It starts from
  the top 10 random conics plus 5–30 fresh starts.
- Control: the same procedure on n uniformly random lines.

| instance | n lines | conics | φ_max Singer (rand -> climb) | φ_max control | mean φ (exact) |
|---|---|---|---|---|---|
| p = 829, d = 1087, 1 orbit (class 13) | 1087 | 10^6 + 40 climbs | 0.567 (10^4), 0.567 (10^5), 0.581 (10^6) -> 0.581 | 0.575 | 0.5012 |
| p = 823, d = 903, 1 orbit (class 22) | 903 | 3·10^5 + 40 | 0.576 -> 0.576 | 0.577 | 0.5012 |
| p = 1543, d = 1651, 1 orbit (class 1) | 1651 | 3·10^5 + 30 | 0.554 -> 0.559 | 0.561 | 0.5006 |
| p = 829, 2 orbits (classes 13, 64) | 2174 | 3·10^5 + 30 | 0.547 -> 0.552 | 0.553 | 0.5012 |
| real p = 811, K = 8, z = 3 | 9021 | 3·10^4 + 20 | 0.521 -> 0.524 | 0.523 | 0.5012 |
| real p = 809, K = 7, z = 10 | 26530 | 10^4 + 15 | 0.513 -> 0.515 | 0.515 | 0.5012 |

The mean is exact: (p+1)(p+2) / (2(p^2+p+1)), because PGL(3, p) is transitive on (line, conic) flags of each
type. The binomial tail predicts the maxima well. At n = 1087, P(φ >= 0.5814) = 6.8·10^{-8} per conic, so about
0.07 hits are expected in 10^6 conics, and one hit is borderline but plausible given 40 extra climbs. The
corresponding log10 P(φ = 1) is −326. φ_max falls with n and is the same for Singer orbits and for random lines.
It does not increase toward 1 with more search: from 10^4 to 10^6 conics it rose by 0.014.

### 3.3 Normaliser-structured conics (DATA; `structured.py`, `data/structured_829.json`)

No conic is H-invariant for |H| > 3 (Lemma 1). The natural structured family is therefore:
- the dual conics invariant up to scalar under the Frobenius collineation (eigenspaces for λ = 1, 125, 703, each
  of dimension 2, at p = 829 ≡ 1 mod 3);
- together with all their translates by the Singer cycle mod H.

That is 1,572,372 nondegenerate conics. On the p = 829 orbit (class 13): φ_max = 0.597, mean 0.50121, sd 0.01516
(the binomial value is 0.01517). This family is not uniform over conics, so the binomial-looking variance is DATA,
not an instance of Lemma 2 (corrected after review).

The three maxima come from translates that move class 13 onto the Frobenius-fixed classes {3, 214, 425}. On those
classes the lines come in Frobenius triples, so the variance is 3 times larger (sd ≈ 0.026). The roughly 7,500
such conics then have an expected maximum of about 0.60. So the outlier is explained by the triple clumping and
shows no structure that tends toward φ = 1.

### 3.4 Characteristic-3 control (SOLID; `gfq_demo.py`, `data/gfq_demo.txt`)

The conic x0 x2 = x1^2 is defined over F_3. Below, its classes are counted against the lines of a subgeometry,
by brute force over PG(2, q):

| q | subgeometry | lines | external | tangent | secant | φ |
|---|---|---|---|---|---|---|
| 9 | PG(2,3) (Baer) | 13 | 0 | 4 | 9 | 1 |
| 27 | PG(2,3) | 13 | 3 | 4 | 6 | 0.769 |
| 81 | PG(2,9) (Baer) | 91 | 0 | 10 | 81 | 1 |

Reason: for a line and a conic over F_{√q}, the discriminant lies in F_{√q}, and every element of F_{√q} is a
square in F_q. In odd degree (q = 27) the irreducible quadratics stay irreducible.

The lines of a Baer subplane form one orbit of the Singer subgroup of order q + √q + 1. This is the classical
fact that Baer subplanes are orbits of that subgroup; here it is cited, not recomputed. So at q = 81 a line orbit
of size 91 ≈ 1.12q, exactly the regime of this direction, has φ = 1. At q = 27 the plane has N = 757, which is
prime, so there are no proper Singer subgroups and the test is vacuous there. **Consequence (corrected after review):** a proof of
"φ < 1 for every H-orbit of size about 1.1–1.2q" must use that q is not a square (H of order q + √q + 1 exists only
for square q); primality suffices to exclude this example. The discriminant argument holds for every odd square q.
The example concerns only the conic step, not a blocking set.

## 4. Statements

**Lemma 1 (SOLID).** For a conic Γ in PG(2, p), the stabiliser in a Singer cycle has order at most 3.

*Proof.* Stab(Γ) ≅ PGL(2, p) has order p(p^2−1), while |Singer| = p^2+p+1. Now gcd(p, p^2+p+1) = 1. Also
p^2−1 = (p+2)(p−2) + 3, so gcd(p^2−1, p^2+p+1) = gcd(p^2−1, p+2) divides 3. ∎

So φ = 1 cannot be forced by symmetry. The conics Γ, hΓ, … for h ∈ H are at least d/3 distinct conics that all
have the same φ on the orbit.

**Lemma 2 (SOLID, elementary).** For any set A of n lines and Γ uniform over the conics of PG(2, p):
- the first two moments of #non-external(A) depend only on n;
- the third moment depends only on n and on the number of concurrent triples in A.

*Proof.* PGL(3, p) acts transitively on conics. It acts transitively on ordered pairs of distinct lines, on
triangles, and on concurrent triples (the point stabiliser induces PGL(2, p), which is 3-transitive on the
pencil). ∎

Hence moments 1–3 cannot tell Singer orbits from random line sets (the binomial-looking variance of 3.3 is data
for a non-uniform family, not an instance of this lemma). A proof of φ < 1 must use the joint statistics of at
least 4 lines (corrected after review): the 4th moment already depends on concurrent quadruples with
equianharmonic cross-ratio. Exhaustively at p = 13, for the concurrent lines (1,0,0), (0,1,0), (1,1,0), (λ,1,0),
the number of conics non-external to all four is 559,728 for every λ except the equianharmonic λ = 4, 10, where it
is 571,896. These statistics are cross-ratio-sensitive, and that is where Conjecture-J-type inputs enter.

**Prop. 3 (conditional on the Deligne bound; constant checked numerically).** Let u_j = χ(r_j S r_j^T) for
j ∈ Z_N, and let U(k) be its Fourier transform on Z_N. Then:
- U(0) = p exactly (#secant − #external over all lines).
- Σ_{k≠0} |U(k)|^2 = N(N − p − 1) − p^2 (Parseval), so the rms of U(k) for k ≠ 0 is about p.
- Assume |U(k)| <= c0·p for every k ≠ 0. Here k ≠ 0 is a nontrivial character of the anisotropic torus. Over
  F̄_p the complement of the conic and the conjugate triangle has Euler characteristic 4, which gives c0 = 4 for
  conics in general position; degenerate positions were not checked.

Under this assumption, every conic has an external line in every H-orbit of lines once
d > ((1 + c0)p + 1)·N/(N − p), i.e. **d ≥ 5p + 7** for c0 = 4, valid for all p (corrected after review: the
earlier "d > 5p + 2" assumed p/m ≤ 1, but at d ≈ 5p, p/m = pd/N ≈ 5).

*Proof.* φ = 1 means Σ_{j∈A} u_j = d − t, where t <= p + 1 is the number of tangent lines in A. Also
Σ_{j ≡ c (m)} u_j = (1/m) Σ_{r<m} U(rd) e(rc/m), whose absolute value is at most p/m + c0·p, with p/m = pd/N.
So φ = 1 needs d − p − 1 ≤ pd/N + c0·p, i.e. d ≤ ((1 + c0)p + 1)·N/(N − p). ∎

Numerically, max_{k≠0} |U(k)|/p over 40 random conics was 3.16 at p = 31, 3.23 at p = 101 and 3.64 at p = 829.
The rms is exactly 1 (`fourier_const.py`, `data/fourier_const.txt`). The review computed max_{k≠0} |U(k)|/p
exhaustively over all nondegenerate conics, including every degenerate position relative to the conjugate
triangle: 2.34 (p = 5, 12,400 conics), 2.70 (p = 7), 2.92 (p = 11), 3.02 (p = 13, 4,453,488 conics); consistent with
c0 ≤ 4.

Scope (from the review): Prop. 3 covers none of the instances this lead needed. Real near-instances have
d ≈ 3.3–3.7p and the idealised ones d ≈ 1.2p; its only reach inside the window is f = 0 cosets with
d ∈ [5p + 7, 6p].

This proposition uses nothing about primality and is consistent with q = 81 (there d = 91 < 5q). Because
max |U| >= rms ≈ p, any bound uniform in k ≠ 0 stops at d ≈ 2p (Parseval fixes the rms over the whole spectrum,
not over the subgroup frequencies {rd}). At d ≈ 1.2p the coset sum must show cancellation among the m ≈ 0.8p
coefficients U(rd). The data show that cancellation (the coset sums are about √d), but proving it is exactly the
Conjecture J regime (W28-p5-torusK; literature check W29-conjJ-lit), with no theorem in the literature read.

## 5. Labels

- SOLID: the census of 3.1 (exact for the family); Lemma 1; Lemma 2; the q = 9/27/81 control table; the exact
  mean of φ; the classification convention (brute-force checked).
- CONDITIONAL / SKETCH: Prop. 3 (d ≥ 5p + 7), which rests on the Deligne bound with c0 <= 4 (numerically
  c0 <= 3.65 at p <= 829 by sampling; exhaustively ≤ 3.02 at p ≤ 13 over all conics, degenerate positions included,
  per the review; a proof for degenerate positions is missing).
- DATA / HEURISTIC: φ_max ≈ 0.55–0.60, the same as for random line sets; the binomial-tail extrapolation
  P(φ = 1) ≈ 2^{−n}.
- REFUTED: the premise "K in {6, 7} with 1–2 missed orbits of size about 1.2p exists for p in 701..2003"; and the
  conic-absorber completion for the existing near-instances (809, 811).

Novelty: Prop. 3, Lemma 1 as applied here, and the q = 81 Baer counterexample in this role were not found in the
repo / literature read. All three are routine. Nearest earlier ideas (corrected after review): the W1-B01 untried
variant "structured skeleton … predicted to fail unless the skeleton is near-blocking" (this lead realises it, and
the census shows the skeleton is not near-blocking); W22A-curvefam (curve unions); W13-kestenband (robustness to
patching); W25b (the same census, extended here to record z).

## 6. Barrier row (for BARRIERS_INDEX)

| Orbit + conic absorber (wave 34 c7): one-orbit Singer set with few missed line orbits, missed lines blocked
from a conic | dead (solid + data): no K <= 7 one-orbit set with z <= 9 missed orbits at p in 701..2003 (best
z = 10 at 809; z >= 30 for line orbits of size about 1.2p); missed orbits are conic-equidistributed: φ_max =
0.55–0.60, equal to random line sets of the same size, so P(φ = 1) ≈ 2^{−d}; the Deligne bound excludes φ = 1 only
for d ≥ 5p + 7, bounds uniform in k ≠ 0 stop at 2p, and below that the argument is Conjecture J (W28-p5-torusK);
at q = 81 the Baer line orbit (d = 91) has φ = 1, so a proof must use that q is not a square | 2026-12-12_wave34_c7_singer_conic_absorber_quickkill |

## 7. TRIED_LOG entry draft

### W34-c7_singer_conic_absorber_quickkill — One-orbit Singer set + conic absorber for the missed line orbits
- **Wave / dir:** wave 34 (c7), 2026-12-12_wave34_c7_singer_conic_absorber_quickkill (memo.md, review.md,
  scripts/, data/)
- **Direction:** YES (construction), quick kill
- **Method & exact parameters:**
  - W25b model recomputed (`census.py`, `zsummary.py`): all primes 701..2003 and all d | p^2+p+1; f = 0 cosets
    and f = 1 orbits with size in [2.5p, 6p] (24,004 orbits); recorded K and z = number of missed line classes.
  - φ = fraction of non-external lines, maximised over conics (`phi_search.py`): 10^4–10^6 random normalised
    dual conics plus coordinate ascent (all p values per coefficient), with random-line controls of the same
    size. Instances: one orbit at p = 829 (d = 1087), 823 (903), 1543 (1651); two orbits at 829; the real
    near-instances 811 (K = 8, z = 3) and 809 (K = 7, z = 10).
  - Frobenius-invariant conics and all their Singer translates mod H (1.57 M conics, `structured.py`).
  - Fourier constants of u_j = χ(Q*(r_j)) at p = 31, 101, 829 (`fourier_const.py`).
  - Char-3 control at q = 9, 27, 81 (`gfq_demo.py`).
  - About 20 minutes on one core.
- **Outcome:**
  - SOLID: the premise is empty. No K <= 7 set has z <= 9; the best is z = 10 at p = 809, d = 2653 (26,530
    missed lines). With d in [p, 1.5p], min z is 30 / 16 / 6 at K <= 7 / 8 / 9. Census reproduced independently
    (different Singer polynomial and trace hyperplane, identical output).
  - DATA: φ_max is 0.581 (1 orbit, 829, 10^6 conics), 0.576 (823), 0.559 (1543), 0.552 (2 orbits), 0.524 (811)
    and 0.515 (809). This equals the random-line controls (0.575, 0.577, 0.561, 0.553, 0.523, 0.515). The
    structured family reaches 0.597, explained by Frobenius-triple clumping on fixed classes. The mean is exactly
    (p+1)(p+2)/(2(p^2+p+1)) and the sd is binomial. φ_max does not move toward 1 with more search.
  - SOLID: no conic is invariant under a Singer subgroup of order > 3. Moments 1–3 over conics depend only on n
    and the concurrent triples; the 4th moment already sees equianharmonic concurrent quadruples (p = 13,
    exhaustive), so a proof needs joint statistics of ≥ 4 lines.
  - CONDITIONAL (Deligne, c0 <= 4; numerically c0 <= 3.65 sampled; c0 exhaustive over all conics ≤ 3.02 at
    p ≤ 13): φ = 1 is impossible for d ≥ 5p + 7 (corrected from d > 5p + 2), which covers none of the needed
    instances; no bound uniform in k ≠ 0 goes below d ≈ 2p; below that it is Conjecture J (W28-p5-torusK).
  - Control: at q = 81 the Baer line orbit (d = 91 ≈ 1.12q) has φ = 1 for a conic over F_9 (every odd square q
    behaves so), while at q = 27 the test is vacuous (N = 757 is prime). A proof must use that q is not a square.
  - Nearest earlier ideas: W1-B01 untried "structured skeleton" variant (realised here; the skeleton is not
    near-blocking), W22A-curvefam, W25b census.
- **Why it stopped:** killed. The required instances do not exist in 701..2003. Even for idealised one- or
  two-orbit misses the conic step needs an event of probability about 2^{−d}. The repo's cap-9 range (<= 1229) is
  not extended.
- **Untried variants:**
  - absorbers of higher degree (a cubic gives +3, so K <= 6 would be needed, and the census has no K <= 6 hit
    here);
  - absorber B not confined to one curve (two conics: final cap K + 4);
  - the census window outside [2.5p, 6p], and p > 2003;
  - proving Prop. 3 with a rigorous c0 in the degenerate positions (a conic tangent to the conjugate triangle or
    through its vertices).
