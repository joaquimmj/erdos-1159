# Wave 32: two-pencil (Möbius) coordinates and growth in SL2(F_p) / PGL(2,p) (W32-mobius-helfgott)

Status: research memo, reviewed (review.md); no route: the cap hypothesis lives on the solvable Borel AGL(1,q) (sum-product territory) and its PGL(2,q) extension (conics) is unconstrained beyond third moments; required review edits applied.

Lens. Fix A, B ∉ S. A point P off AB becomes the pair (AP, BP) of lines through A and through B, so S becomes a 0/1 matrix M. Each line not through A or B becomes a Möbius map φ_L. Group-growth theorems (Helfgott, Bourgain–Gamburd, Breuillard–Green–Tao, Pyber–Szabó, Dickson) are then supposed to force a contradiction at primes.

**Verdict.** The route does not reach a proof. The dictionary is exact but smaller than the lens assumed: the maps φ_L fill exactly one **Borel subgroup** B ≅ AGL(1,q) of PGL(2,q). B is solvable, it has order q(q−1) and it is a proper subgroup. The picture is just AG(2,q) with A and B as two points at infinity (§1). The rest of PGL(2,q) corresponds to the nondegenerate conics through A and B (Steiner). On those conics the hypothesis says nothing (§2). For every q, the first three moments of the conic loads are fixed by the line data, by sharp 3-transitivity (§3). The growth theorems need a set of intermediate size that generates the group and has small tripling. The objects the lens supplies are either dense in the solvable group B, where tripling is trivial and growth is the affine-group / sum-product problem of wave 30, or they are "rich-conic" sets. On the witnesses, the rich-conic sets grow exactly like random subsets of PGL(2,q) of the same size (§4: |HH⁻¹| ≈ 0.93|H|², the same as random controls, at q = 7..47 and at q = 9, 27). The prime/composite distinction does show up, but as **additive** structure: at q = 9, with A and B on a Baer line, M is the graph of an F_3-linear map that is not F_9-linear (§5). It does not show up as a subfield subgroup PGL(2,3) of the Möbius family. That matches the W31 finding. We found no object of intermediate size.

Labels: **solid** (proved here, or standard with a reference), **heuristic**, **data**, **refuted**. Scripts are in `scripts/`. Their outputs are in `data/*.out`. The input point sets were copied unchanged from `2026-12-12_wave30_closure/data/` (same encodings; `pg.py` was copied from there too). Total compute was under 2 CPU-minutes, single core, nice 19.

---

## 1. The exact dictionary (solid; tested)

Fix A ≠ B, both outside S, and a reference line ℓ₀ through neither. Put O = AB ∩ ℓ₀. Identify each of the two pencils with the points of ℓ₀ (x ↦ line Ax, resp. Bx). Parametrise ℓ₀ ≅ P¹(F_q) as t ↦ U + tO (t ∈ F_q), with ∞ ↦ O. Then AB corresponds to ∞ in both pencils.

Define M(s,t) = 1 iff (A x_s) ∩ (B x_t) ∈ S, for (s,t) ≠ (∞,∞). If exactly one of s, t is ∞, the meet is B or A, which is not in S. So M is supported on F_q × F_q.

**Proposition 1 (solid).**
(a) A line L through neither A nor B gives the perspectivity φ_L : x ↦ B(Ax ∩ L) ∩ ℓ₀. This map is a projectivity of ℓ₀, i.e. an element of PGL(2,q). It fixes ∞, because Ax = AB gives the point L ∩ AB, which projects back to O.
(b) L ↦ φ_L is a bijection from the q² − q lines through neither A nor B onto Stab(∞) = B ≅ AGL(1,q) = {t ↦ mt + c : m ≠ 0}.
(c) |L ∩ S| = Σ_{t∈F_q} M(t, φ_L(t)) + [L ∩ AB ∈ S]. The row sums are |S ∩ Ax| ∈ [1,C] for Ax ≠ AB, and the column sums are the same for B.

*Proof.* (a) is the fundamental theorem of projective geometry: a perspectivity between pencils is a projectivity. (b): a map in B is determined by the images of two finite points. Given φ ∈ B, the points Ax_s ∩ Bx_{φ(s)} are collinear: in affine coordinates with A and B at infinity they lie on y = mx + c. The counts agree. (c) is immediate. ∎

So "two-pencil coordinates" are affine coordinates of AG(2,q) = PG(2,q) ∖ AB with A and B as two points at infinity. The "Möbius family" is the affine group of the line acting on F_q, and the family of graphs is not "coset-like" in PGL(2,q): it is exactly one Borel subgroup. (Changing the parametrisation of the two pencils replaces B by a double coset g₁Bg₂ of a Borel. Nothing changes.)

*Test* (`dictionary_test.py`, `data/dictionary_test.out`): q = 7, 11, 13, 17, 9 (the Baer subplane, plus an 18-point set) and 27 (the 54-point set). In every case each φ_L is Möbius and lies in B, the lines through neither A nor B correspond bijectively to B, and the load identity (c) holds on all lines (42/42, 110/110, 156/156, 272/272, 72/72, 72/72, 702/702).

## 2. Steiner extension to all of PGL(2,q) (solid, classical; tested)

**Proposition 2 (solid; Steiner).** Take g ∈ PGL(2,q) with g(∞) ≠ ∞. Then C_g = {Ax ∩ B g(x) : x ∈ P¹} is a nondegenerate conic through A (at x = g⁻¹(∞)) and B (at x = ∞). The map g ↦ C_g is a bijection from PGL(2,q) ∖ B onto the nondegenerate conics through A and B; there are q³ − q² of each. Put N(g) := Σ_{t: g(t)≠∞} M(t, g(t)). Then N(g) = |S ∩ C_g|, and for g ∈ B, N(g) is the graph load of Proposition 1(c).

*Test*: for 60 random g outside B per set, the q + 1 points of C_g have 6-monomial rank 5 (one conic), and N(g) = |S ∩ C_g| in 60/60 cases, for all seven sets.

Consequence: the hypothesis "cap C" constrains N only on the subgroup B. On the other q³ − q² elements, N is the count of S on a conic, and nothing bounds it. Data (§4): max N grows like it does for random point sets (q = 47: max 11–12 for the witness, 12 for a random set of the same size).

## 3. Moments of conic loads up to order 3 carry only line data (solid; tested)

Let F_k = Σ_{g∉B} N(g)(N(g)−1)⋯(N(g)−k+1). Let m = |M|, and let r_i, c_j be the row and column sums of M on F_q × F_q. Let P₂ be the number of ordered pairs of 1-entries in distinct rows and distinct columns, and T₃ the number of ordered triples with pairwise distinct rows and columns.

**Proposition 3 (solid, all q).**
F₁ = m(q−1)²,
F₂ = (q−2)·P₂ with P₂ = m² − Σr_i² − Σc_j² + m,
F₃ = T₃ − Σ_{φ∈B} n_φ(n_φ−1)(n_φ−2), where n_φ is the graph load.

*Proof.* PGL(2,q) is sharply 3-transitive on P¹. A 1-entry (s,t) lies on |G|/(q+1) = q(q−1) elements g with g(s) = t, and q − 1 of them are in B. Two entries in distinct rows and columns, together with (∞,∞), determine exactly one element of B, and q − 2 of the q − 1 elements through both entries lie outside B. Three entries in distinct rows and columns determine a unique g. That g lies in B iff the three points are collinear on a line through neither A nor B. ∎

So any functional of N of degree ≤ 3, which includes every second- and third-moment / energy argument on PGL(2,q), is a function of pencil data and line loads. That puts it inside the territory already exhausted by the moment, Tarski and characteristic-filter barriers (BARRIERS_INDEX rows wave 19). The first genuinely new statistic is F₄: the number of 4-tuples of S-points that lie on one conic through A and B, i.e. 6-point conics through A, B.

*Test* (`moments.py`, `data/moments.out`): all three closed forms hold exactly on all 18 (set, frame) pairs. The control for F₄/|G∖B| permutes rows and columns at random (40 shuffles), which preserves F₁ and F₂ exactly. Witness against shuffles, as z-scores:

| set | z (frame 0, frame 1) |
|---|---|
| p = 7 | −1.1, +0.5 |
| p = 11 | −0.5, −0.7 |
| p = 13 | −1.5, −0.7 |
| p = 17 | −0.0, +0.7 |
| p = 19 | +3.0, +0.5 |
| q = 9 Baer | −3.0, −2.5 |
| q = 9, 18-set | −0.9, −1.8 |
| q = 9 unital-type 28-set | +4.3, +1.5 |
| q = 27, 54-set | −1.7, −0.2 |

**Data**: no sign pattern separates primes from q = 9, 27. The classical (1,4)-sets at q = 9 deviate (Baer deficient, unital excess), as in W19/W30, but so does the prime p = 19 (frame 0, z = +3.0, the same magnitude as Baer's −3.0), so the deviations are not confined to the q = 9 (1,4)-sets.

## 4. Growth barrier (solid) and growth measurements (data)

**Theorem 4 (solid; assembled from standard results).**
(a) *Borel side.* Φ_j := {φ ∈ B : n_φ = j}, for j = 0..C, partition B. Hence some Φ_j has density ≥ 1/(C+1) in B. A subset X of density δ in a finite group H satisfies |X³| ≤ |H| ≤ |X|/δ. So it is trivially a set of small tripling, and the growth dichotomy "tiny or everything" returns "everything". This is no contradiction. B is solvable and proper, so every SL₂ product theorem (Helfgott 2008; Bourgain–Gamburd 2008; Breuillard–Green–Tao 2011; Pyber–Szabó 2016) is inapplicable: all of them need a set that is not contained in a proper subgroup, or not in few cosets of one. Growth inside the affine group is governed by sum-product-type estimates in F_p (Helfgott's affine-group case; Rudnev–Shkredov, "On growth rate in SL_2(F_p), the affine group and sum-product type implications", arXiv:1812.01671; arXiv ID and title verified in review). That is wave 30 (W30-sumproduct) territory.
(b) *PGL side.* G = PSL(2,p) is (p−1)/2-quasirandom (Frobenius; Gowers 2008). If X, Y, Z ⊂ G satisfy |X||Y||Z| > |G|³·2/(p−1), then XYZ = G (Gowers; Nikolov–Pyber). This is a statement about PSL(2,p), so it has to be applied coset by coset in PGL(2,p): if X ∩ gPSL has relative density ≥ (2/(p−1))^{1/3} ≈ p^{−1/3} in its coset gPSL, then (X ∩ gPSL)³ = g³PSL. So product-set theory says nothing about any threshold set {g : N(g) ≥ t} whose intersection with a coset of PSL has relative density ≥ p^{−1/3}. *Heuristic* (Poisson model of conic loads, not proved): sets of density < p^{−1/3} come only from thresholds t = t(p) → ∞, and their size is a tail of the conic-load distribution, which the hypothesis does not constrain (Proposition 2).
(c) *Dickson.* By Helfgott and Breuillard–Green–Tao / Pyber–Szabó, a K-approximate subgroup of PSL(2,p) is (i) of size ≤ K^{O(1)}, or (ii) covered by K^{O(1)} cosets of a solvable subgroup (Borel, torus or normaliser), or (iii) of size ≥ K^{−O(1)}|G|. Over F_{p^k} a fourth case appears: subfield subgroups PSL(2,p₀). So the prime-sensitive input Dickson offers is the absence of case (iv). But case (ii) already contains the lens's main object (B itself). A proof along this route would need an approximate subgroup of PGL(2,p), built from S, that is neither in case (ii) nor dense. The lens provides no candidate.

*Measurements* (`growth.py`, `data/growth.out`; two random frames per set; random-subset controls R ⊂ PGL(2,q) with |R| = |H|; random point sets of the same size as a second control):

- Borel classes are dense. The largest Φ_j has density 0.31–0.78 of B (for example p = 47: Φ₁ is 0.31). Products stay in B, as they must.
- Conic loads are Poisson-like with the mean of Proposition 3 (for example p = 47: mean 2.62–2.65 and variance 2.41–2.44, against 2.65 / 2.42 for a random set). Maximum N: p = 37 gives 9 (random 11); p = 47 gives 11–12 (random 12); q = 27 gives 8–9 (random 8).
- Rich sets H = {N ≥ t}, with t the largest threshold such that |H| ≥ q. Representative ratios:

  | q | |H| | |HH⁻¹|/|H|, witness | same, random R | |H³|/|H|, witness / random |
  |---|---|---|---|---|
  | 47 | 92 | 85.9 | 86.5 | 1127 / 1127 |
  | 37 | 126 | 102.9 | 106.1 | 402 / 402 |
  | 27 | 27 | 25.1 | 24.8 | 461 / 457 |
  | 19 | 33 | 28.3 | 29.2 | 206 / 206 |
  | 9 Baer | 69 | 10.4 | 10.4 | (|HH⁻¹| = |G|) |

  In every case ⟨HH⁻¹⟩ = PGL(2,q). Growth is near-maximal (|HH⁻¹| ≈ 0.93|H|²) and matches random sets. **Data**: no approximate group, and no subfield-subgroup coset at q = 9 or 27.

## 5. Where the subfield structure lives in this dictionary (solid + data)

**Proposition 5 (solid).** In PG(2,9) let π₀ = PG(2,3) be the Baer subplane, and let A, B ∉ π₀ lie on one extended Baer line ℓ = AB. Then the other 9 lines through A each meet π₀ in exactly one point, and the same holds for B. So M is a permutation matrix of a bijection σ of F_9 with σ(x+y) + σ(0) = σ(x) + σ(y) (F_3-affine), and σ is not F_9-affine. Each graph of φ ∈ B meets σ in 0, 1 or 3 points, the 3 being an F_3-subline.

*Proof sketch.* With π₀ standard and ℓ: z = 0, A = (1:ω:0) and B = (1:ω′:0) with ω, ω′ ∉ F_3, the lines through A are y − ωx = cz. On π₀ this gives c = y − ωx and c′ = y − ω′x. These are F_3-linear coordinates on F_3² ≅ F_9, so c′ = αc + βc³. Here β ≠ 0, otherwise A = B. Frame coordinates differ from c and c′ by affine maps. ∎

*Data* (`baer_frame.py`, `data/baer_frame.out`): 5 random choices. Each time M is a permutation matrix, σ is additive up to affine changes and not affine, and the graph loads over B are {0: 24, 1: 36, 3: 12}.

**Lemma 5′ (solid, trivial).** For p prime, a map σ: F_p → F_p with σ(x+y) + σ(0) = σ(x) + σ(y) is affine.

So in this dictionary, the composite-order construction appears as **additive** (unipotent) structure: a graph of a semilinear map. It does not appear as a PGL(2,p₀) subgroup of the Möbius family. At primes, "additive ⇒ affine" kills it only when M is a permutation matrix, i.e. |S| = p + |S ∩ AB|. That is the Rédei-type case, outside the centre window. It is classical (Lovász–Schrijver / Blokhuis: |S| ≥ 3(p+1)/2), so nothing new happens there. In the centre window, M has average row sum λ ≈ 2..C: a multi-valued function. Direction-type statements for multi-valued graphs are W31-directions territory. Not repeated here.

## 6. Other candidate objects (heuristic)

- *Pencil-only approximate stabiliser.* Let PGL(2,q) act on rows only, with E(g) = Σ_b |M_b ∩ g(M_b)|, where M_b is a column (a ≤ C-subset of P¹). By sharp 3-transitivity, the elements with E(g) ≥ 2, resp. ≥ 3, number about λ²C²q³/2, resp. λ³C³q³/6, up to constants. These are dense or empty-in-structure, and their thresholds are of the same Poisson type as in §4. Heuristic: we did not compute this beyond the counting.
- *Approximate stabiliser in PGL(3,q).* Already done (W31-ultra-approx, Lemma: ≤ |S|⁴/δ⁴ elements; witnesses have trivial stabilisers). Not repeated.
- *Three-centre compositions* φ_{CA}φ_{BC}φ_{AB}. These are elements of PGL(2,q) built from three bounded-load line families. Their load is not a function of S on one curve, and no constraint transfers. Heuristic; not pursued.

## 7. Assessment

The missing step is the same as in waves 30–31: nothing turns "bounded line loads" into an object of intermediate size. In the Möbius dictionary, the hypothesis lives on a solvable subgroup (B), where it is dense and growth reduces to sum-product. Its extension to the simple group PGL(2,p) is through conics, where the hypothesis imposes nothing beyond moments of order ≤ 3 (Proposition 3). The measured rich sets grow like random sets. Dickson's prime-sensitivity (no PGL(2,p₀)) is real, but the q = 9 construction does not use subfield subgroups of the Möbius family. It uses additive structure (Proposition 5), which is the W31 conclusion seen in other coordinates.

Novelty: Propositions 1–3 and 5 are classical geometry or elementary counting. Their use as a barrier for the growth lens was not found in the repo or in the literature read (no new arXiv search this wave; references cited from memory).

**ROUTE TO PROOF: no.** The lens's objects are either dense in the solvable Borel B (trivial tripling, sum-product territory) or rich-conic sets that the hypothesis does not constrain and that grow like random sets on every witness. The subfield obstruction appears as additive, not subgroup, structure.

---

## TRIED_LOG entry draft

### W32-mobius-helfgott — Two-pencil (Möbius) coordinates; growth in SL2(F_p)/PGL(2,p)
- **Wave / dir:** wave 32, 2026-12-12_wave32_mobius_helfgott
- **Direction:** NO (lens: product theorems / Dickson in PGL(2,p))
- **Method & exact parameters:** Exact dictionary S ↦ M on pencils(A) × pencils(B), lines through neither A nor B ↦ φ_L. Steiner extension to PGL(2,q) via conics through A, B. Factorial moments F₁..F₄ of conic loads N(g). Product-set growth of rich sets {N ≥ t} (|HH⁻¹|, |H³|, ⟨HH⁻¹⟩) against random subsets of PGL(2,q) and random point sets. Baer frame at q = 9. Witnesses: p = 7, 11 (cap 4), 13, 17, 19, 37 (cap 5), 47 (cap 6, 129 points), q = 9 (Baer, an 18-set, a 28-set), q = 27 (54-set, cap 4); 2 random frames each. Under 2 CPU-min.
- **Outcome:**
  - SOLID: the φ_L fill exactly one Borel B ≅ AGL(1,q) (solvable, order q(q−1)); the dictionary is AG(2,q) with A, B at infinity. Verified on all lines of all 7 test sets.
  - SOLID: PGL(2,q) ∖ B ↔ nondegenerate conics through A, B, with N(g) = |S ∩ C_g|. Cap C constrains N only on B.
  - SOLID: F₁ = m(q−1)², F₂ = (q−2)P₂, F₃ = T₃ − Σ_B n(n−1)(n−2) (sharp 3-transitivity). Moments ≤ 3 carry only line data, for all q. Checked exactly on 18 cases.
  - SOLID (a, c); (b) solid per coset, tail statement heuristic: growth barrier. Load classes Φ_j are dense in the solvable B: tripling is trivial (small tripling) and SL₂ product theorems do not apply. A threshold set whose intersection with a coset gPSL has relative density ≥ p^{−1/3} triples to the full coset g³PSL by quasirandomness; that lower-density sets arise only from t(p) → ∞ is heuristic (Poisson model). Dickson excludes only subfield subgroups, and those are not the q = 9 mechanism.
  - SOLID + DATA: at q = 9, with A, B on a Baer line, M is a permutation matrix of an F_3-additive, non-F_9-affine σ; graph loads are {0, 1, 3}. Subfield structure appears as additive structure, not as PGL(2,3).
  - DATA: rich sets have |HH⁻¹|/|H| equal to random within 4% (p = 47: 85.9 vs 86.5 at |H| = 92), ⟨HH⁻¹⟩ = PGL(2,q) always, and conic-load maxima are as for random sets. F₄ z-scores against row/column shuffles lie in [−3, +4.3] with no prime/composite pattern (the deviations are the Baer and unital-type sets at q = 9 and also the prime p = 19, frame 0, z = +3.0).
- **Why it stopped:** no object of intermediate size: the hypothesis lives on a solvable subgroup (dense there, sum-product territory), and its PGL(2,p) extension is unconstrained beyond third moments.
- **Untried variants:** F₄ (6-point conics through A, B) as a target statistic with a proof that cap C forces an excess or deficit (needs a 4th-moment input not given by lines); three-centre compositions φ_{CA}φ_{BC}φ_{AB}; row-only approximate stabilisers computed numerically; the multi-valued-σ (centre-window) version of Proposition 5 combined with W31-directions.
