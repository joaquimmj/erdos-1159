# Wave 32: data-driven classification of small minimal (1..C)-sets (W32-classify-small)

Status: research memo, reviewed (review.md); no route: the invariants that separate q = 9 from primes (Hilbert defect, stabiliser) do so only at C = 4, through subfield/unital structure; nothing separates at C = 5; Conjecture D restates the wave-30 barrier; required review edits applied.

Lens: compute minimal sets S of PG(2,q) with 1 ≤ |S ∩ L| ≤ C for every line L, at small q, record their
invariants, and look for a law that holds at every prime and fails at q = 9. A law of this kind would only be
useful if a general proof of it gave NO.

**Short answer.** No such law was found. The data split into two regimes:

- **Low end, |S| ≤ ~2p.** A few rigid sets with large stabilisers: the Hesse-group sets at p = 7 and p = 13,
  and Klein at p = 11. These are already in the repo (W8/W9 identifications) and covered by Blokhuis-type theory.
- **Window centre, |S| ≈ 2p..3p.** At primes, sets with trivial stabilisers (18 window-centre sets at p = 11, 13,
  17, checked by an independent stabiliser computation in review.md, all have trivial stabiliser). At q = 9, C = 4
  the window sets (18–22 points) have stabilisers 8–36 (subfield/unital origin); at C = 5 the q = 9 sets have
  trivial stabiliser and their measured invariants are the same, after normalising by q, as at primes.

The only invariants that separate q = 9 from primes are Hilbert-function defect (lying on unexpected low-degree
curves) and the stabiliser order, both only for **C = 4**. That separation comes from subfield/unital structure
(Baer, unital-type sets). It is
absent for C = 5 (1/18 sets at q = 9 against 5/208 at p = 13). A proof of "Hilbert genericity at primes" would
not exclude anything, because generic random sets are Hilbert-generic.

Completeness labels are given per item: **exhaustive** means the solver ended in UNSAT, without a DRAT
certificate; **sampled** means it did not.

## 1. Methods (scripts/)

- `geo.py`: GF(q) for prime q and for q = 9 (F₃[i], i² = −1); PG(2,q); ordered frames; the unique projectivity
  sending a frame to the standard frame.
  - Stabiliser: |Stab_{PΓL}(S)| = #(ordered frames of S, Frobenius twists included at q = 9) / #(distinct images
    containing the standard frame).
  - Check: the repo Klein set gives 168 (frames 96,768, images 576).
- `classify.py`: exhaustive isomorph-free enumeration of minimal (1..C)-sets with |S| ≤ K.
  - Encoding: CaDiCaL 1.9.5 via pysat; sequential-counter "≤ C per line"; a tangent-indicator encoding of
    minimality; |S| ≤ K by totaliser.
  - S is forced to contain the standard frame. Every set of size ≥ 5 with ≤ C per line and C < q contains a frame.
  - After each new class, all its frame-normalised images are blocked. A final UNSAT therefore certifies (solver
    verdict only) that the list is complete.
- `sample.py`: random-phase SAT sampling of minimal sets.
  - The minimality constraint is in the encoding, with an optional lower bound |S| ≥ k_min that steers away from
    the smallest sets.
  - Each model is then greedily minimalised.
- `analyse.py`: the main invariant pass.
  - Collects the samples plus repo sets: W16-cap5data local-search sets at p = 13 and 17, after a random greedy
    minimalisation; and `results/q11_cap4.txt` (Klein).
  - Computes the invariants with `invariants.py` and writes them to `out/all_invariants.jsonl`.
- `invariants.py`:
  - load spectrum (t₀..t_C);
  - tangents per point and the number of C-lines per point;
  - Hilbert function h_S(d) for d ≤ 6 (rank of the degree-d monomial evaluation on S) and the defect against
    min(|S|, (d+1)(d+2)/2);
  - maximum |S ∩ Q| over non-degenerate conics Q (all conics enumerated, q ≤ 13; only every 4th W16 set at p = 13).
- `summarise.py` gives the per-(q, C) tables; `stabs.py` gives the stabilisers of representatives (`out/stabs.txt`).
- `run_all.sh` and `run_samples.sh` list the exact runs.
- Compute: about 40 min CPU in total, one core, nice 19.

Not computed, for lack of time: additive energy and closure depth. Both were covered in wave 30
(W30-sumproduct, W30-closure: random-level energy, closure blind to the characteristic). Not analysed: the q = 27
cap-4 set, because GF(27) is not implemented here (the W19 54-point set remains the q = 27 comparison point).

## 2. Data

### 2.1 Exhaustive (solver verdict)

**q = 7, C = 4, |S| ≤ 13:** exactly 2 classes of minimal sets (`out/q7_C4_K13.jsonl`, COMPLETE in 150 s).

| size | spectrum (t₁,t₂,t₃,t₄) | tangents/point | stab | Hilbert defect d = 1..6 | max conic |
|---|---|---|---|---|---|
| 12 | 36, 12, 0, 9 | 3 for all (= (p−1)/2) | 216 (Hesse) | 0 | 5 |
| 13 | 32, 12, 4, 9 | 2 (×10), 4 (×3) | 24 | (0,0,0,1,0,0) | 6 |

### 2.2 Failed exhaustive runs (honest)

- **q = 9, C = 4, K = 13.** The run found only the Baer subplane (PΓL(3,9)-stabiliser of order 11,232 = |PGL(3,3)| · 2) and then did not reach a verdict before an external kill at 200 s. That the 13-point set is unique is the
  classical Bruen theorem anyway: a blocking set of size q + √q + 1 is a Baer subplane.
- **q = 11, C = 4, K = 21.** With the frame forced, CaDiCaL returned no model in about 5 min CPU, although Klein
  is a solution. The unconstrained sampler with minimality and k_min ∈ {21, 23, 25, 27, 30, 33} returned no model
  in 6 × 60 s. **The requested classification "all cap-4 sets of PG(2,11) up to collineation" was not obtained.**
  The only cap-4 set at p = 11 in this study is Klein: 21 points, stab 168, spectrum (84, 0, 28, 21), 4 tangents
  at every point, Hilbert-generic for d ≤ 6, at most 8 points on a non-degenerate conic. This is consistent with
  the repo finding that cap-4 sets at p = 11 are very rare: the minimum 21 took DRAT campaigns of thousands of
  CPU-seconds per case.

### 2.3 Sampled (not exhaustive)

The table counts minimal sets per (q, C). Fingerprint = (size, load spectrum, tangent histogram).

| q | C | sets | fingerprints | sizes (|S|/q) | mean tangents/pt | Hilbert-defective | max pts on nondeg. conic |
|---|---|---|---|---|---|---|---|
| 9 | 4 | 37 | 6 | 18–28 (2.0–3.1) | 1.72 | 17/37 | 7–10 |
| 9 | 5 | 18 | 16 | 21–23 (2.3–2.6) | 1.34 | 1/18 | 7–8 |
| 11 | 5 | 30 | 28 | 26–30 (2.4–2.7) | 1.46 | 0/30 | 8–9 |
| 13 | 5 | 236 | 200 | 21–38 (1.6–2.9) | 2.65 | 33/236 (28 = Hesse 21-set) | 6–12 |
| 17 | 5 | 114 | 114 | 33–49 (1.9–2.9) | 2.70 | 0/114 | not computed |

Classes with computed stabilisers (`out/stabs.txt`):

- **q = 9, C = 4:**
  - 18 points: two non-isomorphic classes with spectrum (50, 9, 16, 16). One tangent through 2 points and three
    through the other 16. Stabilisers 8 and 16. One class lies on an unexpected quintic (h(5) = 17 < 18); the other is
    Hilbert-generic for d ≤ 6.
  - 19 points: stab 36, spectrum (40, 27, 0, 24), Hilbert defect in degrees 4 and 5.
  - 20 points: stab 16.
  - 22 points: two classes. One with stab 2; a second one (found in the data by the review) with spectrum
    (30, 27, 0, 34), stab 12, h(5) = 20 < 21.
  - 28 points: unital-type profile (28, 0, 0, 63), so every line meets S in 1 or 4 points; 1 tangent per point;
    Hilbert defect 2 at d = 6; stab 216 (review.md). It has h(4) = 15, so it lies on no quartic: it is a
    non-classical (non-Hermitian) unital, not the Hermitian unital (whose points lie on the Hermitian quartic).
- **q = 9, C = 5:** two 21-point sets, both with trivial stabiliser.
- **p = 13, C = 5:** all 28 size-21 sets from W16 (the Blokhuis bound 3(p+1)/2 = 21) form one class. (The
  scripts here computed only 2 representatives; the isomorphism of all 28 was verified in review.md.)
  - Stab 216 (Hesse group G₂₁₆).
  - Spectrum (126, 36, 0, 9, 12); 6 = (p−1)/2 tangents through every point.
  - Lies on 3 extra quintics.
  - This is the "H21" of the wave-8 identifications. It is the p = 13 analogue of the p = 7 12-point class above.
- **p = 11, C = 4:** Klein, stab 168.

## 3. Candidate laws and their status

**L1 (tangent law at the Blokhuis end).** Every minimal (1..C)-set with |S| = 3(p+1)/2 has exactly (p−1)/2
tangents through each point.
- Seen at p = 7 (12 points) and p = 13 (21 points). Expected from equality in Blokhuis-type counting for sets of
  that size, but no reference or derivation is given here. Status: **observed in two classes; attribution not
  checked**.
- It is irrelevant to the window centre: these sets have |S| < 2p and exist only for C ≥ (p+3)/2 (projective
  triangle) or sporadically (Hesse group, p ≡ 1 mod 3, small p).

**L2 (Hilbert genericity at primes).**
- Statement: for p prime and 2p ≤ |S|, every minimal (1..C)-set imposes independent conditions on curves of
  degree ≤ d₀.
- Data: true for 30/30 (p = 11, C = 5) and 114/114 (p = 17), with d₀ = 6. At p = 13 it fails on 5/208 non-Hesse
  sets: sizes 25, 25, 28, 28, 30, one extra sextic each. The two size-25 sets lie below 2p = 26, outside the
  statement's hypothesis, so the refutation rests on 3 sets (sizes 28, 28, 30).
- At q = 9 it fails often for C = 4 (17/37), but for C = 5 only once in 18.
- Status: **refuted as stated** (p = 13). The weak C = 4 separation is the subfield phenomenon already isolated in
  W19 and W30. Also, L2 cannot lead to NO even if true: a random capped set is Hilbert-generic with high
  probability, so genericity is satisfied by the hypothetical counterexamples. **Not a lever.**

**L3 (mod-p tangent or spectrum statistics).**
- T₁ mod p, t_i mod p, and the fraction of points with t(P) ≡ 0 mod p were tested.
- At primes the residues are spread over all classes (p = 13: all 13 residues of T₁ occur; p = 17: all 17), and
  t(P) < p makes "t(P) ≡ 0 mod p" void.
- Status: **refuted (no pattern)**. This agrees with W28's mod-r findings.

**L4 (stabiliser dichotomy).** At primes: 18 window-centre sets (p = 11: 8, sizes 26–30; p = 13: 8, sizes 28–35;
p = 17: 2, sizes 36 and 46), checked by an independent stabiliser computation in review.md, all have trivial
stabiliser (the scripts here computed no window-centre stabiliser at primes). Large stabilisers at primes occur only
at |S| ≤ ~2p (Hesse 12 and 21, Klein 21). At q = 9, C = 4, the window 2q..3q = 18..27 contains stabilisers 8, 16,
36, 16 and 12 (sizes 18, 18, 19, 20, 22), so L4 **separates q = 9 from primes for C = 4**, for the same
subfield/unital reason as L2. At C = 5 (q = 9 sets: stab 1) it does not separate. Status: **separates only where L2
does; not a lever (heuristic, from the data)**.

**L5 (conic richness).** The maximum number of points on a non-degenerate conic, normalised by q + 1, is 0.7–0.8 at
q = 9 (1.0 only for the unital-type set) and 0.6–0.9 at p = 11 and 13. Status: **no separation**.

## 4. Conjecture recorded and why it does not lead to NO

The data support the following dichotomy (heuristic, not proved):

> **Conjecture D.** For C fixed and p prime, every minimal (1..C)-set S of PG(2,p) is either
> (a) small, |S| ≤ (2 + o(1))p, with a stabiliser of order ≥ 3; or
> (b) "generic": trivial stabiliser, Hilbert-generic in bounded degree, tangent distribution like a random
> capped set.

At q = 9, C = 4 the analogue fails (Baer, unital-type and 18/19/20/22-point sets have stabiliser ≥ 8; several are Hilbert-defective).

Even a proof of D would not give NO:

- (a)-type sets cannot exist for large p (W25/W28 group barriers, AGY Thm 1.3/3.1), so only (b) remains.
- Excluding (b) is exactly the open problem, the barrier "bounded loads ⇒ intermediate-scale structure" from
  wave 30.
- Nothing in the (b)-type data (spectra, tangents, conics, Hilbert function) distinguishes p = 11, 13, 17 from
  q = 9 at C = 5.

So the data-driven route reproduces the known barrier and does not move it. Conjecture D repeats W30-dichotomy in
substance.

Novelty: blocking sets of size 12 in PG(2,7) containing no line were classified by Cameron (the projective
triangle plus one sporadic non-Rédei set; cited e.g. in "Blocking Sets of Index Three", arXiv:1206.0317), and the
sporadic set is the dual-Hesse S12 already in the repo (W3-ratio12, wave 8 V12). Small-p blocking-set censuses
also exist and may cover size 13. At most the 13-point stabiliser-24 class under the cap-4 filter may be new; it
was not checked against small-p blocking-set censuses. The q = 9 stabiliser table and the identification of all
28 W16 size-21 p = 13 sets as one Hesse class are internal bookkeeping, not novelty. The Hesse/Klein
identifications themselves are in the repo (wave 8).

## 5. Limitations

- The SAT sampler is biased: CaDiCaL phases plus k_min steering. Fingerprint counts are not class counts. At
  p = 17 every fingerprint is distinct, so the number of classes is large and unexplored.
- The W16 sets are local-search outputs that were then minimalised, with the same bias.
- Exhaustive results are solver verdicts without DRAT.
- Requested items that were not done: the p = 11 cap-4 classification (infeasible in budget), cap-5 classification
  at p = 11 and 13 (sampled only), and p = 17 cap-5 sets (only the repo sets were used).

## TRIED_LOG entry draft

### W32-classify-small — Data-driven classification of small minimal (1..C)-sets, search for a prime-only law
- **Wave / dir:** wave 32, `2026-12-12_wave32_classify_small/` (geo.py, classify.py, sample.py, invariants.py,
  analyse.py, summarise.py, stabs.py; out/all_invariants.jsonl, out/stabs.txt)
- **Method & exact parameters:**
  - Frame-normalised isomorph rejection with CaDiCaL (pysat), minimality encoded through tangent indicators.
  - Random-phase SAT sampling with |S| ≥ k_min, plus greedy minimalisation of the W16 local-search cap-5 sets at
    p = 13 and 17.
  - Invariants: load spectrum, tangents per point, PΓL stabiliser via frames, Hilbert function d ≤ 6, max points
    on a non-degenerate conic (q ≤ 13).
  - About 40 CPU-min.
- **Outcome:**
  - Exhaustive (solver verdict, no DRAT): q = 7, C = 4, |S| ≤ 13 has exactly 2 classes, a 12-point Hesse set
    (stab 216) and a 13-point set (stab 24). The 12-point case is known (Cameron's classification; the dual-Hesse
    S12 of W3-ratio12 / wave 8 V12); at most the 13-point stab-24 class under the cap-4 filter may be new (not
    checked against small-p blocking-set censuses).
  - Sampled: 435 minimal sets (q = 9: C4 37, C5 18; p = 11: C5 30; p = 13: C5 236; p = 17: C5 114) plus Klein.
  - The 28 W16 21-point p = 13 sets are one Hesse class (stab 216, 6 tangents per point; all 28 verified in review).
  - q = 9 C4 classes: 18 (two, stab 8/16), 19 (stab 36), 20 (16), 22 (two: stab 2, and stab 12 with spectrum
    (30, 27, 0, 34)), 28 (non-classical unital, stab 216, on no quartic).
  - Window-centre stabilisers at primes: 18 sets at p = 11, 13, 17, all trivial (computed in review).
  - Laws tested:
    - tangent law at |S| = 3(p+1)/2: observed in two classes (expected from Blokhuis-type equality; attribution
      not checked);
    - Hilbert genericity: refuted at p = 13 (3 sets of size ≥ 2p: 28, 28, 30; plus two of size 25 below the
      hypothesis), separates q = 9 only for C = 4, and cannot give NO since random sets are generic;
    - mod-p tangent/spectrum residues: no pattern;
    - stabiliser dichotomy: separates only at C = 4 (subfield/unital), like Hilbert genericity; not a lever;
    - conic richness: no separation.
  - Conjecture D (small and symmetric, or generic) recorded; even proved, it reduces to the wave-30 barrier
    (repeats W30-dichotomy in substance).
  - Reviewed (review.md), required edits applied. ROUTE TO PROOF: no.
- **Failures:** the p = 11 cap-4 classification was not obtained (the frame-forced K = 21 run and the k_min
  sampler gave no model in about 5 + 6 CPU-min). q = 9, K = 13 was killed (Baer only; uniqueness is Bruen's theorem).
- **Untried variants:**
  - p = 11 cap-4 classification by cube-and-conquer on the (s, t₄) cases of ENCODING.md §11 with isomorph
    blocking.
  - Exhaustive p = 13 cap-5 for |S| ≤ 24.
  - q = 27 comparison (GF(27) not implemented).
  - Energy and closure depth per class (wave 30 says random-level).
