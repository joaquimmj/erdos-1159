# Wave 30, lens "literature, deep" (W30-lit-typeset)

Date: 2026-12-12. Direction: literature (looking for any NO-side lever, i.e. a proof or a conditional proof that
c(PG(2,p)) → ∞ along primes). Scope: sets of type (m,n), blocking (k,n)-arcs, bounded-intersection transversals,
Erdős–Silverman–Stein and related erdosproblems.com problems, Alon's conjecture, the Kahn / Erdős–Lovász line,
t-fold blocking sets, incidence and Kakeya-type results over prime fields, and non-Desarguesian planes.

Status: research memo, reviewed (review.md); no route to a proof — no primality-using tool in the literature read acts at |S| ≈ 2p..Cp; Lemma U is true but non-discriminating; Nie leaves Alon's Conj. 4.7 (size form) open. Required review edits E1–E6 applied.

Labels: **solid** (proved here or quoted from a source whose text was read), **heuristic**, **refuted**, **data**.
Read status of each source: [full] = full text / TeX source read for the quoted part; [abs] = abstract only;
[page] = erdosproblems.com page read; [not reachable] = host blocked from this environment.

Reachable on 2026-12-12: arxiv.org, export.arxiv.org (API and e-print sources), erdosproblems.com. Not reachable:
ams.org (Kahn 1994), web.math.princeton.edu (Alon's notes), people.maths.ox.ac.uk (Green's list), and every
publisher host. Scripts: `scripts/`. Outputs: `out/`. Raw query results: local scratch (not committed).

Only additions to what the repo already records (PRIOR_ART.md passes 1–8, RESEARCH_BRIEF_2026-12-05, the dossier
reading list `docs/dossier/.../10_READING_LIST.md`, W10-status, W22D, W25-lit) are reported below.

## 0. Summary

* **No source read gives a lower bound c(PG(2,p)) → ∞ along primes, not even a conditional one.** The only proved
  "→ ∞" statements in the literature are (a) for other families: Alon (partial designs, #664) and Nie
  (arXiv:2609.07736, pairwise balanced designs, Er81), and (b) for restricted classes of sets in PG(2,p): unions of
  curves of bounded degree (Asgarli–Ghioca–Yip) and the classes the repo already treats. Green's Problem 68 and
  Alon's random-half conjecture are conjectures. (solid as a record of what was read; heuristic as a statement
  about the whole literature)
* **Additions found (not in the repo / literature read before this wave):**
  1. Nie's paper, full text: Theorem 1.2 (proof) is a statement about blocking k-arcs of the full plane PG(2,q)
     contained in a random half R. Its concluding section states that Alon's size conjecture (Alon, *Problems and
     results in Extremal Combinatorics V*, Conj. 4.7) is still open. One row of BARRIERS_INDEX.md and two lines of
     TRIED_LOG.md were worded too strongly (§2.2).
  2. Héger–Nagy (arXiv:2409.14213), §2, full text: "f-avoiding sets" exist for one forbidden value per line
     (Combinatorial Nullstellensatz plus the permanent of the incidence matrix), and their Problem on M(q) contains
     #1159 as one instance with q+1−C forbidden values per line. The degree count closes that route for #1159
     (solid, §2.3). It agrees with the W28 permanent-lemma barrier.
  3. Disjoint blocking sets and pencils: Asgarli–Ghioca–Yip arXiv:2301.06019 (full), Beutelspacher–Eugeni 1986,
     Csima–Füredi 1986, Barát–Marcugini–Pambianco–Szőnyi 2006, and Kriesell's conjecture. In PG(2,p) at most
     2(p²+p+1)/(3(p+1)) pairwise disjoint blocking sets exist (Blokhuis); in PG(2,q²) the Baer partition gives
     q²−q+1. The disjoint-blocking-set count differs between prime and square orders only through the minimum
     nontrivial blocking-set size (Blokhuis 3(p+1)/2 vs Bruen q+√q+1); with BMPS06 it lies in
     [(1/3−o(1))p, 2(p+1)/3) for primes; no cap information. It concerns the *partition* version, which is stronger
     than #1159's YES side, so it gives nothing on the NO side (§2.4).
  4. Lewko, arXiv:2609.27023 (abstract): over F_p, I(P,L) ≤ 3(mn)^{2/3} + m + n + mn/p. In the #1159 regime this
     bounds k-rich lines *from above* and is weaker than the exact second moment until k ≳ 30·|S|/p at p ≥ 10⁴; at
     p = 101 and 1009 the crossover is k = 309–9289 (computed, `out/lewko_vs_moment.txt`). Incidence, Kakeya and
     Furstenberg bounds act in the wrong direction (§2.5, solid); this conclusion is already BARRIERS_INDEX row 29
     (rich-line upper bounds), and the Lewko part is a quantitative addition only.
  5. Tao's uncertainty principle on Z/p (Chebotarev's theorem on DFT minors): a primality-using statement about the
     pencil projections of S (Lemma U, solid: a theorem). At primes it holds for every function, so only a joint
     version could act. Tested: it fails at q = 9 for the Baer subplane and the Hermitian unital, as it must. But it
     also fails for random blocking sets at q = 9 (5 of 7 random blocking 30-sets, review.md), it holds for the
     54-point two-graph (1..4)-set at q = 27, and the prime witnesses satisfy it (minimum margin 0 at p = 7, slack in
     the median). **True but not a lever** (§3.1, data + heuristic).
  6. The Erdős–Lovász / Kahn line (Barát 2011.04444, Bucić–Jain–Sivashankar 2503.14918, Sivashankar 2606.24878:
     sources grepped) contains no statement about transversals with bounded intersections. Kahn 1994 was not
     reachable (§2.6).
  7. Few-intersection-number and semiarc literature (Korchmáros–Nagy–Szőnyi 2302.10162, Aguglia–Csajbók–Giuzzi
     2305.17103, Csajbók 1310.7204, Crupi–Ficarra 2507.05037, Li–Pott 2003.06678 / Huczynska–Klawuhn–Paterson
     2510.04675): nothing prime-specific acts in the centre of the size window (§2.7).
  8. erdosproblems.com tag sweep (combinatorics, hypergraphs, intersecting family; 24 problem pages read): the only
     neighbours of #1159 are #664 and #21. Nothing new about #1159 (§2.1).
* **Non-Desarguesian planes:** nothing on arXiv about bounded-cap blocking sets in Hall, Hughes or other planes. In
  every known plane of prime order (all are PG(2,p)), "uses primality" and "uses no proper subplane" coincide
  (§2.8, solid as a remark).

ROUTE TO PROOF: no — the literature has no prime-specific tool acting at |S| ≈ 2p..Cp. Every primality-using
result found (Blokhuis, Szőnyi 1 mod p, Rédei/Gács directions, Ball's t-fold bound for t < p/2, Lewko's prime-field
incidence constant, Tao/Chebotarev uncertainty) either acts only below 3(p+1)/2, or bounds rich lines from above,
or is satisfied by generic sets. Lemma U was tested, and it does not even separate the q = 9 / q = 27 obstructions
from random sets.

## 1. Setting and the two facts used repeatedly

S ⊂ PG(2,q) is a **(1..C)-set** if 1 ≤ x_L := |S∩L| ≤ C for every line L; s = |S|. Standard equations:
Σ_L x_L = s(q+1), Σ_L x_L(x_L−1) = s(s−1). Any blocking set contains a minimal one, and the cap does not increase,
so we may assume S is minimal. Then every point of S is on a tangent, and s ≤ 1 + q(C−1).

**Fact W (size window; solid, classical).** For q = p prime, a (1..C)-set with C < p is a nontrivial blocking set,
so s ≥ 3(p+1)/2 (Blokhuis 1994). The size lower bounds the repo uses (s ≳ 2p at the window centre, see W28) come
from the moments, not from the literature.

**Fact Z (size-only arguments are capped; solid, trivial).** The projective triangle (3(p+1)/2 points) is a blocking
set of PG(2,p). So any theorem whose conclusion is "a set meeting every line has ≥ f(p)·p points" has
f(p) ≤ 3/2 + o(1). A NO proof therefore has to use the upper load bound x_L ≤ C. Kakeya-, Furstenberg- and
Dvir-type lower bounds on |S| cannot give it alone.

## 2. Additions, source by source

### 2.1 erdosproblems.com (read 2026-12-12) [page]
* #1159: unchanged ("last edited 10 April 2026"; 0 proof claims; 1 comment, by Zach Hunter, pointing to Green's
  Problem 68; posting suspended). Same as W25-lit.
* #664: the page states Alon's counterexample for partial designs (|A_i| ≥ (2/5)√n, every transversal has a
  block with ≫ log n points; random subsets of lines of PG(2,q)). It says the Er81 design version "remains open,
  although Alon conjectures the answer there to also be no". **That page is out of date:** Nie (2609.07736) settles
  Er81 negatively (the repo knows this). Forum: one comment (LouisD, 26 Jan 2026) about the cross-references.
* Tag sweep. Every problem tagged combinatorics, hypergraphs or intersecting family was listed, and these 24
  statements were read: 21, 607, 644, 665, 722–725, 732–734, 832–834, 836, 837, 901, 903, 1022–1024, 1157, 1158,
  1160.
  - Related to #1159: **#21** only (Erdős–Lovász, f(n) ≪ n; Kahn's n log n, then O(n); constructions from random
    lines of a projective plane). It is about cover numbers of *intersecting subfamilies of lines*, not about
    transversals with bounded intersection.
  - #901 and #1022 (property B) and #665, #734, #903 (pairwise balanced designs) are neighbours in spirit only.
  - **Consequence: none for #1159** (solid as a reading).

### 2.2 Nie, "Block designs with large transversal–block intersections", arXiv:2609.07736 [full]
* **Proves (Theorem 1.2).** Nie's convention: X is a k-arc if |X∩L| < k for every line (strict). For a uniformly
  random half R of the points of PG(2,q) and k = ⌈log q/(40 log log q)⌉ (which is ≥ log n/(100 log log n),
  n = |R|), with high probability no k-arc of R is a transversal of {R∩L}; equivalently, every transversal meets a
  block in ≥ log n/(100 log log n) points. (The "k ≥ log n/(100 log log n)" in Nie's proof is a remark about the size
  of this one k, not a quantifier: at k = q+2 the whole of R is a transversal k-arc.)
  - Since A ⊂ R gives A∩(R∩L) = A∩L, this says exactly: **R contains no blocking k-arc of the full plane PG(2,q)**.
  - Method: Balogh–Samotij containers for the (k+1)-collinear hypergraph. The number of containers is
    ≤ exp(10¹²k¹¹(log q)²q^{1−1/k}), and each container satisfies P(R∩container blocks) ≤ exp(−q/(50k)).
  - Nothing in the argument uses the field: it is plane-agnostic in substance, since it uses only the line
    structure and the container lemma.
* **Open, per Nie §4:**
  - his concluding conjecture (c·log n instead of log n/log log n);
  - **Alon's Conjecture 4.7** in *Problems and Results in Extremal Combinatorics V* (Summit280, Springer 2026):
    every transversal B of R has |B|/q ≥ f(q) → ∞, maybe f = Ω(log q). This is a *size* statement and is strictly
    stronger than the cap statement.
* **Bearing on #1159.** For the full plane (R = all points) the theorem says nothing: blocking k-arcs of PG(2,q)
  exist for k = O(log q) (ESS). It only shows that they are rare enough to be missed by a random half.
* **Bookkeeping fix (solid).** BARRIERS_INDEX.md, row "Random-deletion design version (Er81, Alon Conj. 3.2 at
  ρ = 1/2) | solved by Nie". Nie solves Er81 and the *cap* form. He states that Alon's size conjecture (PRC-V
  Conj. 4.7) is open.
  - The repo already answers what remark191's Conj. 3.2 says: the wave-1 E02 memo states it as the size form
    τ(R_{1/2})/q → ∞. Whether remark191 Conj. 3.2 and PRC-V Conj. 4.7 are literally the same text is unverified, but
    both are size statements, and Nie proves only the cap form. The row should read "Er81 and the cap form solved
    by Nie; Alon's size conjecture (Conj. 4.7) open".
  - Overstating locations (line numbers before the wave-30 update): BARRIERS_INDEX.md row "Random-deletion design version" (line 21) and TRIED_LOG.md lines
    106 ("conjecture later solved by Nie") and 1013 ("Later: solved by Nie"). W13-rigid and PRIOR_ART.md (line on
    Nie) already say "cap form". remark191 itself could not be re-read (host blocked).
  - These rows were corrected in the wave-30 bookkeeping update of BARRIERS_INDEX.md, TRIED_LOG.md and PRIOR_ART.md.

### 2.3 Héger–Nagy, "Avoiding secants of given size in finite projective planes", arXiv:2409.14213 (JCD 33, 2025) [full §1–2]
* **Proves (their main existence theorem, proved in §2).** For every plane Π_q and every f: lines → N there is a set S with |S∩ℓ| ≠ f(ℓ) for all ℓ.
  - Proof: Alon's Non-vanishing lemma applied to Q = ∏_ℓ (Σ_{P∈ℓ} x_P − f(ℓ)), which has degree N = q²+q+1, with
    A_i = {0,1}.
  - The coefficient of ∏x_P is the number of perfect matchings of the Levi graph, which is > 0 by Hall's theorem.
  - Modular version (§2): the same holds mod a prime p that does not divide that permanent.
* **Their two open problems in §2.** Give an f* with |f*(ℓ)| forbidden values per line, and ask for the largest M(q) such
  that |f*(ℓ)| ≤ M always admits an f*-avoiding set. Their construction with q²+q+2 forbidden values in total (a full
  pencil with {1..q}, one line with {0}, one with {q+1}) has no avoiding set.
* **#1159 is one instance:** f*(ℓ) = {0} ∪ {C+1, …, q+1}, so |f*(ℓ)| = q+1−C.
* **Degree count (solid).** The same polynomial has degree Σ_ℓ |f*(ℓ)| = N(q+1−C). With A_i = {0,1}, the
  Non-vanishing lemma needs a monomial with every exponent ≤ 1, so the degree must be ≤ N.
  - So the method reaches #1159 only if q+1−C ≤ 1, i.e. C ≥ q.
  - With larger A_i (multisets / weights) the loads are no longer 0/1 counts.
  - This is the same wall as the W28 "Alon permanent lemma" row, now with a citable source.
* **Bearing.** None on either side; it records that the "forbidden value" literature stops at one value per line.

### 2.4 Disjoint blocking sets and pencils
Sources:
- Asgarli–Ghioca–Yip, *Proportion of blocking curves in a pencil*, arXiv:2301.06019 [full];
- Beutelspacher–Eugeni, *On n-fold blocking sets* (1986), and Csima–Füredi, *Colouring finite incidence structures*,
  Graphs Combin. 2 (1986) [both via AGY's bibliography, not read];
- Barát–Marcugini–Pambianco–Szőnyi, *Note on disjoint blocking sets in Galois planes*, J. Combin. Des. (2006)
  [via AGY, not read].

* **What AGY 2301.06019 proves.**
  - Proposition (combinatorial reduction): every partition of PG(2,q) into q+1 sets is induced by a pencil of curves (of large degree).
  - Theorem (low-degree pencils): for q = p prime, or degree d ≤ p, every pencil has ≥ (q+1)/3 nonblocking members.
    - Proof for q = p: a partition into ≥ 2 blocking sets has no part containing a line (that line would be missed
      by the other parts), so each part has ≥ 3(p+1)/2 points (Blokhuis). Hence at most 2(p²+p+1)/(3(p+1))
      < 2(p+1)/3 parts are blocking.
    - For d ≤ p: Szőnyi's 1 mod p plus Bézout.
  - Theorem (fixed degree): a pencil of degree d has ≥ (q+1)/(d+1) nonblocking members.
  - Theorem (counterexample): for q a square, the Baer partition gives a pencil with only √q nonblocking members.
* **What AGY report from BMPS06.**
  - (1/3 − o(1))q disjoint blocking sets exist in every PG(2,q).
  - Kriesell conjectures a partition into ⌊q/2⌋ blocking sets (checked by him for q ≤ 8).
* **Bearing on #1159 (solid, small).** Define the partition version: partition PG(2,q) into k blocking sets, all
  with cap ≤ C. It is stronger than #1159's YES side.
  - For q = Q², the Baer partition gives k = Q²−Q+1 classes, each of cap Q+1.
  - For q = p, Blokhuis caps k at < 2(p+1)/3.
  - So the partition number differs between prime and square orders, but only through the minimum nontrivial
    blocking-set size (Blokhuis 3(p+1)/2 vs Bruen q+√q+1), with no cap condition at all; with BMPS06, prime planes
    have between about (1/3−o(1))p and 2(p+1)/3 classes, against q−√q+1 for squares. A NO answer to the partition version would not
    give a NO answer to #1159, so this is not a NO lever. Recorded as context and as an untried variant
    (partition number with a cap constraint at small q).

### 2.5 Incidence bounds over prime fields; Kakeya / Furstenberg
Sources: Lewko, *A Szemerédi–Trotter theorem in arbitrary fields*, arXiv:2609.27023 [abs]. The repo has
Stevens–de Zeeuw [abs], and W30-sumproduct covers BKT / Rudnev / Stevens–de Zeeuw.

* **Statement (Lewko).** In k², char p: I(P,L) ≤ 3(mn)^{2/3} + m + n + 2mn/p. Over F_p the coefficient of mn/p is 1.
* **Use for #1159 (solid, computed).** Take A = S∖ℓ ⊂ AG(2,p) with |A| = m = Kp, and let n_k be the number of lines
  with ≥ k points of A. The bound gives n_k ≤ the largest n with k n ≤ 3(mn)^{2/3} + m + n(1 + m/p). It is finite
  only for k > 1 + K.
  - Compare with Chebyshev on the exact second moment, n_k ≤ V/(k−μ)², V = Σ(x−μ)² ≈ Kp(p−K).
  - `scripts/lewko_vs_moment.py` (`out/lewko_vs_moment.txt`): Lewko's bound is below Chebyshev's only for
    k ≥ 60, 116, 229 (K = 2, 4, 8) at p ≈ 10⁵ (≈ 30K, also at p = 10007). At p = 1009 the crossovers are 73, 4802,
    9289 and at p = 101 they are 309, 573, 1078, so "k ≳ 30|S|/p" holds only for p ≳ 10⁴.
  - At k = 9 it is 12–44 times weaker at K = 2, 4 and vacuous at K = 8.
* **Direction.** Incidence theorems are upper bounds on incidences. They bound rich lines from above. A NO proof
  needs the opposite: blocking plus x_L ≤ C ⇒ contradiction, i.e. a *forced* rich line.
  - Kakeya / Furstenberg / Dvir-type results give lower bounds on |S|, which Fact Z caps at 3/2·p.
  - Li–Pott (2003.06678) and Huczynska–Klawuhn–Paterson (2510.04675) on intersection distributions and Kakeya sets
    in affine planes concern (q+1)-sets (graphs of polynomials). Their non-hitting index counts 0-secants of a
    (q+1)-set, which is always positive for a non-line (q+1)-set. Not applicable [abs].
* **Verdict:** dead in this direction (solid). The wrong-direction conclusion is already BARRIERS_INDEX row 29
  (rich-line upper bounds, Szemerédi–Trotter over F_p); the Lewko comparison is a quantitative addition only.

### 2.6 The Erdős–Lovász / Kahn line (Problem #21)
Sources:
- Kahn 1992 (Combinatorica 12) and Kahn 1994 (JAMS 7) [not reachable];
- Barát arXiv:2011.04444 [abs];
- Bucić–Jain–Sivashankar arXiv:2503.14918 [source grepped];
- Sivashankar arXiv:2606.24878 [source grepped].

* **Content.** The minimum number of edges of an r-uniform intersecting hypergraph with τ = r is Θ(r) (Kahn 1994).
  - BJS settle the n-vertex version up to a log factor in the exponent, using a product of Kahn's hypergraph with
    K_{2r−1}^{(r)}.
  - Sivashankar proves g(r) ≥ 3.053r, using Kahn's small-codegree list-edge-colouring theorem.
  - Barát computes small cases inside projective planes.
* **Bearing on #1159:** none found. These works study the cover number of *subfamilies of lines*. The constructions
  need line families with no small blocking set, not point sets with bounded intersections. No source states, or
  needs, a (1..C)-set. Kahn 1994's internal construction could not be read (ams.org blocked). The template idea
  "structure then randomness" (brief L14) stays unverified.

### 2.7 Few intersection numbers, (k,n)-arcs, semiarcs
* **Korchmáros–Nagy–Szőnyi, arXiv:2302.10162 [abs].**
  - Ω(C) for the Hermitian curve of degree q+1 in PG(2,q^{2r}) (4 characters) and for the rational BKS curve of
    degree q+1 in PG(2,q^r) (7 characters), together with completeness results.
  - These are (k, q+1)-arcs. The cap stays bounded only when the subfield order q is fixed (q = 3 gives degree 4).
    In that case AGY 2208.13299 Thm 1.4 (no smooth blocking quartics for field order ≥ 19) excludes blocking for
    large extensions.
  - Consistent with "every bounded-cap family comes from a small subfield".
* **Aguglia–Csajbók–Giuzzi, arXiv:2305.17103 [abs].** Regular sets of affine type (unital-size sets in PG(2,q²)
  with 4 intersection numbers ≡ 1 mod √q). Subfield-based. No prime analogue.
* **Csajbók, arXiv:1310.7204 [abs].** A t-semiarc has ≤ q+1−t points on a line. A minimal (1..C)-set is not a
  semiarc in general (its points have varying numbers of tangents), so this does not apply.
* **Crupi–Ficarra, arXiv:2507.05037 [abs + intro].** Blocking sets with the r∞-property (one tangent at P, the
  other lines through P are ≥ 2-secants). Sizes 2q ≤ k ≤ 3q−5 (Innamorati–Maturo). No cap condition.
* **Bishnoi–Mattheus–Schillewaert, arXiv:1703.07843 [abs].** A minimal t-fold blocking set has
  ≤ ½n√(4tn − (3t+1)(t−1)) + ½(t−1)n + t points (expander mixing). For t = 1 this is Bruen–Thas. Field-agnostic,
  so it is covered by the repo's spectral barrier.
* **Sets of type (m,n)** (Tallini Scafati divisibility (n−m) | q) are already in the repo.
  - The consequence for prime planes: a 2-valued (1..C)-set has type (m, m+1), and the variance identity
    Σ(x−μ)² = s·q·(1 − s/N), which exceeds N/4 for s ≥ 3(p+1)/2, excludes it (N/4 is the maximum for a two-valued
    {m, m+1} distribution).
  - Folklore, already used in waves 4 and 13.
* **Bearing:** none prime-specific at the window centre (solid as a reading of the abstracts).

### 2.8 Non-Desarguesian planes (Hall, Hughes, …)
* arXiv queries "Hughes plane", "Hall plane" + blocking, "non-Desarguesian" + "blocking set", "translation plane" +
  "blocking set" found only:
  - 2511.21470, a PTR polynomial for Hughes planes [title];
  - De Boeck–Van de Voorde 1804.09511, affine blocking sets in arbitrary planes have ≥ q+⌊√q⌋+3 points [abs];
  - 2411.11855, a survey of scattered polynomials [title].
  None concern bounded caps.
* **Remark (solid).** Hall and Hughes planes have square order and contain Baer subplanes (Hughes: the kernel
  PG(2,q)). Those give caps √order + 1, bounded only at order 9. Every known plane of prime order is PG(2,p). So
  for prime order, "the proof must use primality" is the same as "must use that PG(2,p) has no proper subplane".
  The repo's GTF(27), GTF(243) data (c = 4) shows the subfield obstruction persists in non-Desarguesian planes of
  order 3^r.

### 2.9 The explicit check for "a lower bound c(PG(2,p)) → ∞, even conditional"
Searched:
- arXiv API, title/abstract queries listed in §5;
- erdosproblems.com, #1159, #664 and the tag sweep;
- the full texts of Nie, Héger–Nagy §2, AGY 2301.06019, BJS, Sivashankar.

Found only:
- conjectures: Green 68 (via erdosproblems; the PDF host is blocked), Alon PRC-V Conj. 4.7, Nie's concluding conjecture;
- class-restricted theorems: AGY 2510.15332 (unions of bounded-degree curves; already in the repo), Nie (random
  halves).
- **Nothing conditional** (e.g. "assuming X, c(PG(2,p)) → ∞") was found. Not evidence of absence: Springer,
  Elsevier, Wiley, MathSciNet and zbMATH were not searchable.

## 3. Tested statements

### 3.1 Lemma U (Tao/Chebotarev uncertainty on pencil projections)
**Lemma U (solid).** Let S ⊂ PG(2,p), p prime, and let (d, ℓ) be a flag. The p lines through d other than ℓ form
AG(1,p). Let g(t) = |S ∩ line_t| − [d∈S], and h = g − (modal value of g). If h ≠ 0, then
|supp h| + |supp ĥ| ≥ p+1, by Tao, *An uncertainty principle for cyclic groups of prime order* (math/0308286),
equivalently Chebotarev's theorem on DFT minors (Emmrich–Kunis 2506.02947 [abs] for real and finite-field
versions).
- In particular, for a (1..C)-set, ĝ has ≥ m_d nonzero values on the punctured frequency line, where m_d ≥ p/C is
  the modal multiplicity.
- For q = p^r, r ≥ 2, the inequality can fail: additive subgroups of F_q exist.

**Test** (`scripts/uncert.py`, `out/uncert.txt`). All (q²+q+1)(q+1) flags; margin = |supp h| + |supp ĥ| − (q+1).

| q | set | |S| | loads | flags | margin min / median / max | violations |
|---|---|---|---|---|---|---|
| 7 | cap-4 witness | 16 | 1..4 | 456 | 0 / 3 / 4 | 0 |
| 11 | cap-4 witness | 21 | 1..4 | 1596 | 1 / 3 / 6 | 0 |
| 13 | cap-5 witness | 29 | 1..5 | 2562 | 1 / 6 / 9 | 0 |
| 17 | cap-5 witness | 44 | 1..5 | 5526 | 6 / 10 / 12 | 0 |
| 19 | cap-5 witness | 50 | 1..5 | 7620 | 7 / 11 / 13 | 0 |
| 9 | Baer subplane | 13 | 1..4 | 910 (78 constant) | −4 / 0 / 3 | 52 |
| 9 | Hermitian unital | 28 | 1..4 | 910 (28 constant) | −4 / 0 / 3 | 252 |
| 27 | two-graph (1..4)-set | 54 | 1..4 | 21196 | 0 / 9 / 11 | **0** |
| 9 | random blocking set | 30 | 1..8 | 910 | −2 / 4 / 6 | **2** (one sample; review.md: 5 of 7 random blocking 30-sets violate) |
| 27 | random blocking set | 110 | 1..11 | 21196 | 10 / 19 / 22 | 0 |
| 13 | random blocking set | 40 | 1..9 | 2562 | 4 / 7 / 10 | 0 |

"Flags" counts all flags, including the constant ones (h ≡ 0): 78 for Baer and 28 for Hermitian at q = 9.

**Verdict: Lemma U is solid (a theorem); as a lever it is not useful (data + heuristic).**
- At primes Lemma U holds for every function, so it can only act jointly with other constraints. A NO proof
  cannot come from per-pencil uncertainty. A joint (multi-pencil) version would need the 0/1 constraint on S,
  which is exactly what is missing.
- Lemma U uses primality, and it is violated by the subfield sets at q = 9.
- But it is also violated by a random set at q = 9, so it does not detect *bounded-cap* structure.
- It is satisfied by the q = 27 obstruction, so it does not detect the additive (two-graph) structure either.
- At primes, all witnesses satisfy it; the median slack grows like p/2, typical of generic sets, but the minimum
  margin is 0 at p = 7 (the bound is attained on some flags).

### 3.2 Lewko versus the exact second moment
See §2.5 and `out/lewko_vs_moment.txt` (pure arithmetic, solid).

### 3.3 Degree count for the Nullstellensatz route
See §2.3 (solid, one line).

## 4. What the literature implies for the NO direction (heuristic synthesis)
* Prime-specific tools in finite geometry act in two places:
  - below 3(p+1)/2 (Blokhuis; Szőnyi 1 mod p; BBW);
  - on sets with a long secant or few directions (Rédei, Lovász–Schrijver, Gács 2(p−1)/3+1, Ball–Blokhuis–
    Brouwer–Storme–Szőnyi).
* Prime-specific tools in additive combinatorics and harmonic analysis act on structured sets or on support sizes
  (sum-product; Tao/Chebotarev; Lewko's constant).
* A (1..C)-set at s ≈ 2p..Cp has no long secant, determines every direction in every chart, and, by data and by
  W30-sumproduct Theorem F, is additively unstructured. So none of these tools gets a foothold.
* The missing ingredient is an "inverse" step: bounded loads ⇒ some structure (a rich curve, a small-doubling
  piece, a few-direction subset). No source proposes one. This matches the BARRIERS_INDEX joint conclusion.

## 5. Searches run (2026-12-12)
* **arXiv API** (export.arxiv.org, `scripts/arxq.py`, 60 results per query, by relevance):
  - "blocking arc"; "sets of type" + "projective plane"; "blocking set" + arc; "intersection numbers" + blocking;
  - "multiple blocking" + upper; Erdos + "blocking set"; blocking + "projective plane" + line + "at most";
  - ti:"blocking sets" + prime; "(1,n)"; ti:"type (m,n)"; "sets of type (m,n)"; "two intersection" + plane;
  - "t-fold blocking"; "double blocking"; Kakeya + "projective plane" + blocking;
  - math.CO with: {blocking, plane, intersects, line, points, bounded}; {polychromatic, projective};
    {disjoint, blocking, sets, plane}; {transversal, "projective plane", lines}; {arc, "no external"};
    {"external lines", arcs, plane}; {Erdos/Erdős, "projective plane"}; {"few intersection numbers"};
    {"intersection numbers", "projective plane"}; {"k-arc", blocking}; {Kakeya, projective};
    {"blocking set", lines, bounded};
  - semioval(s); ti:"blocking semioval"; untouchable; "disjoint blocking sets"; ti:"disjoint blocking";
    "cover-decomposition" + projective; polychromatic + lines; Kriesell + blocking; "upper chromatic number" + plane;
  - "Hughes plane"; "Hall plane" + blocking; "non-Desarguesian" + "blocking set"; "translation plane" + "blocking
    set"; Figueroa + plane;
  - au:Alon + ti:"Problems and results in Extremal Combinatorics" (only PRC-IV, 2009.12692; grepped, no
    projective-plane content); Alon + blocking + "projective plane"; Erdos + Silverman; Silverman + Stein +
    blocking; "Erdos-Silverman-Stein";
  - "uncertainty principle" with {"prime order", directions}, {blocking}, {"finite plane"}; Chebotarev + Fourier +
    directions; uncertainty + Redei;
  - 1159 + Erdos; "Problem 1159"; "Erdos problem" + "projective plane"; "blocking set" + Rédei + prime.
* **arxiv.org phrase search** (`scripts/arxs.py`): "blocking set" "every line" "at most"; "sets of type";
  "blocking sets" "few points"; "projective plane" "property B"; "blocking set" Erdős; "(k,n)-arc" blocking;
  "multiple blocking set" "projective plane"; "intersection numbers" "projective plane" set; "property B(s)"; and
  four more phrase pairs (no hits; the phrase search treats several phrases badly).
* **Full sources read (TeX):** 2609.07736, 2409.14213 (§1–2), 2301.06019, 2503.14918 and 2606.24878 (grepped for
  Kahn / projective plane / blocking), 2009.12692 (grepped), 2507.05037 (introduction).
* **erdosproblems.com:** 1159, forum 1159, 664, forum 664, tags page, three tag pages, 24 problem statements (§2.1).
* **Not reachable:** ams.org (Kahn 1994), princeton (Alon remark191, sum280), ox.ac.uk (Green), Springer / Wiley /
  Elsevier (BMPS06, Csima–Füredi, Beutelspacher–Eugeni, Illés–Szőnyi–Wettl).

## 6. Files
* `scripts/arxq.py`: arXiv API query helper. `scripts/arxs.py`: arxiv.org phrase search helper.
* `scripts/uncert.py`: Lemma U test (GF(p), GF(9), GF(27)). It takes the repo root as its argument (default `.`)
  and reads `results/q{7,11,13,17,19}_cap*.txt` relative to it, so run it from the repo root. A few CPU-minutes at
  nice 19.
* `scripts/lewko_vs_moment.py`: the comparison of §2.5.
* `out/uncert.txt`, `out/lewko_vs_moment.txt`.

## 7. TRIED_LOG entry draft

```
### W30-lit-typeset — Deep literature lens: bounded-intersection transversals, prime-field tools, Lemma U
- **Wave / dir:** wave 30, 2026-12-12_wave30_lit_typeset
- **Direction:** literature (NO side) / data
- **Method & exact parameters:** arXiv API and arxiv.org searches (about 60 queries, listed in memo §5); full TeX of Nie 2609.07736, Héger–Nagy 2409.14213 §1–2, Asgarli–Ghioca–Yip 2301.06019, and grep of Bucić–Jain–Sivashankar 2503.14918, Sivashankar 2606.24878, Alon PRC-IV 2009.12692, Crupi–Ficarra 2507.05037; abstracts of Lewko 2609.27023, Korchmáros–Nagy–Szőnyi 2302.10162, Aguglia–Csajbók–Giuzzi 2305.17103, Csajbók 1310.7204, Bishnoi–Mattheus–Schillewaert 1703.07843, Li–Pott 2003.06678, Huczynska–Klawuhn–Paterson 2510.04675, Emmrich–Kunis 2506.02947, Kovács 2605.23437, De Boeck–Van de Voorde 1804.09511; erdosproblems.com #1159, #664 (+ forums) and a 24-problem tag sweep. Computation: Lemma U (Tao/Chebotarev uncertainty on pencil projections) over all flags for witnesses at p = 7, 11, 13, 17, 19, the Baer subplane and the Hermitian unital at q = 9, the 54-point two-graph set at q = 27, and random blocking sets at q = 9, 13, 27 (uncert.py, a few CPU-min); Lewko's prime-field incidence bound against the exact second moment (lewko_vs_moment.py).
- **Outcome:** No proof, and no conditional proof, of c(PG(2,p)) → ∞ in any source read. Additions:
  (1) Nie Thm 1.2 (proof), with Nie's strict k-arc convention (< k per line): for k = ⌈log q/(40 log log q)⌉ (≥ log n/(100 log log n)), whp no k-arc of a random half R is a transversal, i.e. R contains no blocking k-arc of PG(2,q); equivalently every transversal meets a block in ≥ log n/(100 log log n) points. Alon's size conjecture (PRC-V Conj. 4.7) is open per Nie; the wave-1 E02 memo states remark191 Conj. 3.2 as the size form τ(R_{1/2})/q → ∞. So BARRIERS_INDEX line 21 ("Alon Conj. 3.2 … solved by Nie") and TRIED_LOG lines 106 and 1013 overstate (Nie proves Er81 and the cap form only).
  (2) Héger–Nagy f*-avoiding sets: #1159 is the instance |f*(ℓ)| = q+1−C; the Nullstellensatz degree count needs total degree ≤ N, so it covers only C ≥ q (same wall as the W28 permanent row).
  (3) Disjoint blocking sets (AGY 2301.06019, Beutelspacher–Eugeni, Csima–Füredi, BMPS06, Kriesell's ⌊q/2⌋ conjecture): in PG(2,p) at most 2(p²+p+1)/(3(p+1)) disjoint blocking sets (Blokhuis), against Q²−Q+1 Baer classes in PG(2,Q²). The count differs between prime and square orders only through the minimum nontrivial blocking-set size (Blokhuis 3(p+1)/2 vs Bruen q+√q+1); with BMPS06 it lies in [(1/3−o(1))p, 2(p+1)/3) for primes; no cap information. It concerns the partition version, which is stronger than #1159's YES side, so it is not a NO lever.
  (4) Lewko's F_p incidence bound bounds rich lines from above and is weaker than the exact second moment until k ≳ 30|S|/p at p ≥ 10⁴ (at p = 101 and 1009 the crossover is k = 309–9289); the wrong-direction conclusion is already BARRIERS_INDEX row 29, so this is a quantitative addition only; Kakeya/Furstenberg-type size bounds are capped at 3p/2 by the projective triangle (Fact Z).
  (5) Lemma U: solid (theorem; at primes it holds for every function, so only a joint version could act); as a lever: not useful (data + heuristic). It fails for Baer/Hermitian at q = 9 (52 / 252 flags; 78 / 28 constant flags), but also for random blocking sets at q = 9 (5 of 7 random 30-sets in the review), holds for the q = 27 two-graph set, and the prime witnesses satisfy it (median margin 3–11, p = 7..19; minimum margin 0 at p = 7).
  (6) Erdős–Lovász/Kahn line, few-intersection-number and semiarc papers: no bearing. Non-Desarguesian planes: no arXiv result on bounded caps.
- **Why it stopped:** finished; journal hosts (Kahn 1994, Alon remark191/sum280, Green's list, BMPS06, Csima–Füredi, ISW91) not reachable.
- **Untried variants:** read Kahn 1994 and BMPS06 (cap of their disjoint blocking sets) through a library copy; the partition number with a cap constraint, k_C(q) = max number of disjoint (1..C)-sets, at q = 7, 8, 9, 11, 13 (prime vs square); a multi-pencil (joint) uncertainty statement that uses that g_d come from one 0/1 set; check remark191 Conj. 3.2 wording against PRC-V Conj. 4.7; ask the Budapest group whether a conditional NO is known (external contact, needs the owner's OK).
```
