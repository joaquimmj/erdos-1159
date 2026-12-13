# Wave 51: strategic gap audit of the attack map (W51-gap-audit)

Status: research memo, reviewed (review.md); audit filed as NO-GO, with the 12 review corrections applied: the BR-1 "characteristic detector" claim is REFUTED (D(S_A(q)) is a near-triangle of full pencils; same gap for bare near-triangles at p = 23, 29), BR-2 repeats W30-sumproduct deepen and W46, Prop Z wording corrected, Olson constant corrected.

Lens: strategic audit (theory first, light computation). Direction: map of
all NO attempts and of the YES side that constrains them; empty cells; research briefs.
Labels: **solid** = proof (or an exact identity checked numerically); **data** = solver or measurement output,
re-checked where stated; **heuristic**; **refuted**. Novelty phrase: "not found in the repo / literature read".
Compute: about 40–45 CPU-minutes (the two estimates made during the wave differ), one process at a time, nice 19 (the machine was shared; load average 5–7 on
4 cores). Scripts in `scripts/`, outputs in `out/`.

Inputs read: `BARRIERS_INDEX.md` (all ~150 rows), the TRIED_LOG table of contents plus the entries cited
below, `PRIOR_ART.md` (section heads and the passes since 2026-12-10), the abstract of `drafts/barriers_note`,
and the memos W33-synthesis (§2, logical-form table F1–F7), W40-defect-ilp, W42/W47 (Theorem C3), W50
heavy-pencil lemma. The parallel waves 49–53 were only skimmed, to avoid duplicating them.

---

## 0. Summary

1. **Map (§2).** The repository's ~250 attempts fall into 32 families. Each family is classified by
   (i) the property of the field that it uses, (ii) the scale of |S| at which it acts, (iii) the proof
   technique, and (iv) what killed it. 20 of the 32 families use a prime-order property somewhere; 12 have a
   prime-using step at the centre of the window.
   - Apart from the finite q = 13 computation (M28) and the lattice relaxation (M8, stalled on compute), each
     of them applies a prime-only theorem (Ball, Blokhuis, Rédei, Cauchy–Davenport, Chebotarev, Stevens–de
     Zeeuw, symmetry) to one of two kinds of object:
     - objects built from **bounded types**: Tarski kills these, since the 3^r family satisfies the row;
     - structures whose hypothesis is equivalent to NO, or holds only at the null level on the witnesses.
2. **Empty cells (§3).** The grid "field property × scale" has 7 cells that looked empty or nearly empty (E2 turned
   out to be a repeat). The
   recurring hole: **no attempt measured the t-fold completion number (an optimisation-valued functional) of
   load-defined derived sets of actual witnesses.** (W28/W34 padding and the Q13 certificates are
   optimisation-valued too, so this is narrower than "no non-local functional".) Such a functional is not a count of bounded types, so the Tarski barrier W19 does not
   apply automatically. The other holes: the exponent of (F_p, +) as a property (zero-sum theory);
   progression statistics of pencil load functions; nonlinear load codewords; the control "large
   characteristic, non-prime order" (q = p², p > C; not empty after all: W30-sumproduct deepen and W46 already
   ran it, see review); the integer lattice Λ at the smallest known NO instance.
3. **Three cells closed here by a proof plus a first test (§4: BR-3, BR-4, BR-5).**
   - Zero-sum theory collapses to single-pencil data (Prop Z, solid, identity checked exactly at p = 7, 11).
   - Mean-square progression statistics of pencil loads are fixed by the variance (Prop AP, solid; the
     maxima are at the shuffle-null level at p = 13..23).
   - The quadratic load vectors (x−1)(x−4) and C(x,2) are never in the pencil code: for the 3 prime cap-4 sets
     and for S_A(9), S_A(27) alike. No separation.
4. **Ball-augmentation slack (§4, BR-1; first test run).** For any line set W ⊆ PG(2,p), p prime, and
   2 ≤ t < p/2, Ball's t-fold bound gives σ_t(W) := |W| + τ_t(W) − (t + ½)(p + 1) ≥ 0. Here τ_t(W) is the least
   number of lines whose addition makes W t-fold. This is solid modulo Ball, and holds for every W.
   - **Char-3 data:** on the defect set D = {lines of load 2, 3} of the char-3 YES sets, σ is far below the
     random-W control: S_A(27): σ_2 = 11, σ_3 = 10 against controls 37–39; S_A(9): σ_4 = −2 against 0–1.
     σ_4(D(S_A(9))) = −2 < 0 is a formal violation of the prime-only formula at q = 9, and σ_4(U(S_A(9))) = −2 as
     well. **Review: this is not a characteristic effect.** D(S_A(q)) is a triangle of full pencils minus two sides (q = 9, 27). Its σ_t values are those of the bare
near-triangle in any plane (reviewer control, including the primes p = 23, 29). The q = 9 value σ₄ = −2 comes from
the triangle + 2(q−1) 4-fold sets of size 5q − 2, which beat (t+½)(q+1) only for q < 13. BR-1 shows no
characteristic effect on either side.
   - **Prime data:**
     - On D the prime witnesses sit at or **above** the random control: q7: 6, 2 vs 4–6, 2; Klein: 14, 7 vs
       6–8, 5; p = 13, 17, 23 (C = 5) at t = ⌊(p−1)/2⌋: 15, 28, ≤ 45 vs 15–16, 28–29, 41–43.
     - On U₃ (C = 5) they sit 20–35% below a random-W null, but only slightly below a random-point-set null.
     - The slack σ/(p+1) grows with p (≤ 0.36, 0.72, 1.08 at p = 13, 17, 23), the opposite of what a NO
       route needs.
     - D(S_A(9)) plus 18 lines is a 4-fold dual blocking set of size 43 < 45, made of a triangle of full pencils
       plus 16 lines; 43 = 3q + 2(q − 1) at q = 9. CP-SAT confirms the D value only; the U and U₃ values rest on
       HiGHS (reproduced by the reviewer with independent code).
   - The functional is not a bounded-type count, so Tarski does not apply to it automatically. But it separates
     pencil-concentrated line sets from random ones, not characteristic 3 from primes, and the prime witnesses are
     random-like for it. At primes σ ≥ 0 holds for every W by Ball, so "witness σ ≥ 0" carries no information;
     only the trend in p does.
   - KILL entirely (no characteristic signal on either side; refuted as a detector by the review).
5. **Open briefs:**
   - **BR-2: is primality needed, or only large characteristic?** First test: Frobenius-invariant (1..4)-sets
     in PG(2,25), with q = 9 and p = 11, 23 involution controls.
     - Controls SAT instantly: q = 9, |S| = 23; p = 11, |S| = 21 with the Klein profile.
     - q = 25 and p = 23 UNKNOWN after 150 s: inconclusive.
     - **Repeat (review):** the q = 25 Frobenius run repeats W30-sumproduct deepen (class "baer" = coordinate
       Frobenius, UNKNOWN at 150 s; 54 classes over q = 25, 49, 121), and W46-yes-outside-char3 addresses q = 25,
       49. Only the q = 23 homology run and the controls were not run in earlier waves.
   - **BR-6:** the lattice relaxation R1 at (p, C) = (13, 4). The moment identity forces at most 3 signed
     defects, so R1 is within 3 units of the 0/1 problem there (solid; this is W13's type analysis, restated as
     the cleanest finite test of Λ).
   - **BR-7: completion functionals for the other prime-only theorems** (Blokhuis for t = 1, Rédei/Szőnyi
     directions, Szőnyi–Weiner mod p). A ranked list with first tests at p ≤ 23.
6. **Strongest partial results (§5)** and the single lemma that would complete each:
   - (a) W40 Theorem A2* for C = 4. Missing: an *alignment lemma*, ≥ (5/9 + ε)p aligned defect directions on
     one line. The data are at the null level.
   - (b) W1-A05 + Ball on U + Lemma Q (561 of 6623 sizes removed, top of the window). Missing: the *3-fold
     defect lemma*, σ_3(D(S)) < 0 for some completion. BR-1 shows that this fails at the first test on the
     char-3 sets too, so it would have to be a genuinely prime-only structure statement.
   - (c) Theorem C3 (char 3, mod Szőnyi–Weiner 4.3), the only structure theorem at the centre. Missing for
     primes: a small-weight defect codeword. This is false at primes (W47 Prop 3.1), so C3 is a model of the
     obstruction, not a route.

**ROUTE TO PROOF: no.** The audit finds no empty cell whose first test shows a prime-only signal at the
centre. The one non-local inequality tested (Ball augmentation) separates near-triangles of full pencils from
random line sets, in prime and char-3 planes alike (review), so it carries no characteristic signal. On the
prime witnesses it sits at or above the random level; a NO route through it would again need the missing step
"bounded loads ⇒ intermediate-scale structure".

---

## 1. Conventions

S ⊆ PG(2,q) is a (1..C)-set (every line meets S in 1..C points), s = |S|, n_L = |L ∩ S|, t_j = #{L : n_L = j}.
For C = 4 and s = 2q + a, the moment identities give exactly f := t₂ + t₃ = 3q − (a−1)(a−4)/2
(checked on all five C = 4 sets in `out/renorm.txt`). D = {L : 2 ≤ n_L ≤ C−1} (the defect lines),
U = {L : n_L ≥ 2}, U₃ = {L : n_L ≥ 3}. For a line set W and a point X, w_W(X) = #{L ∈ W : X ∈ L}.
"Centre of the window" means s ≈ 2p..Cp. For C = 4 that is the whole window |2s − 4q − 5| ≤ √(16q+17), and
for C ≥ 5 it is where t₂ + … + t_{C−1} ≍ p.
S_A(q) = {(x, x³)} ∪ {(x, νx³)} ∪ {(0:0:1)} ⊂ PG(2,3^r) (ν a non-square-type constant; W33/W42), the
two-graph (1..4)-sets of characteristic 3 (verified loads in [1,4] for q = 9, 27).

---

## 2. The map

### 2.1 Codes

**Property used (P).**
- N: nothing beyond a projective plane.
- F: Desarguesian, field-agnostic (statements polynomial in q).
- K: characteristic only (p > d or p ≥ C; equally true for q = p^h).
- Pb: prime order through blocking/arc extremal theorems (Blokhuis 3(p+1)/2, Ball t-fold and (k,n)-arc
  bounds, Szőnyi–Weiner 1 mod p at primes).
- Pd: prime order through Rédei direction theory (Rédei, Lovász–Schrijver, Szőnyi, Gács, BBM).
- Pz: prime order through "Z_p has no subgroups" (Cauchy–Davenport/Vosper/Kneser, Chebotarev/Tao
  uncertainty, Stevens–de Zeeuw/Rudnev, Bourgain sum-product, Helfgott growth).
- Pg: prime order through element orders in PGL(3,p) (no unipotent of order ≤ C; tori of orders p−1, p+1,
  p²+p+1; Jacobi sums).
- Pl: prime order through the integer lattice Λ = A·Z^N (Smith form), Z/p² lifts.
- Ex: the exponent of (F_q, +) equals q (zero-sum theory).
- 3: characteristic 3 (the YES side).

**Scale (Z).** L bounded local; E lower edge s ≤ 2p + o(p); M centre; U upper half / top sizes; A only for
structured S (algebraic, symmetric, invariant families); G size-free or meta (equivalences, vacuity).

**Technique (T).** CNT counting/LP/SDP/flag; POL polynomial (Rédei, Ball, Stepanov, Nullstellensatz,
Bezout); COD codes; ADD additive combinatorics / Fourier; AG curves, BMY, Weil, Lang–Weil; GRP
symmetry/groups; SAT exact computation; TOP topology / operator algebras; PRB probabilistic / analytic.

**Killer (X).**
- T3: Tarski + the 3^r family (satisfies the row).
- RW: prime witnesses random-like for the statistic.
- EQ: the needed hypothesis is equivalent to NO (vacuity or circularity).
- VAC: void or Θ(p^k) slack at the centre.
- FALSE: the statement is refuted by data.
- BND: the conclusion holds only at bounded scale.
- FAM: covers only a family.
- CMP: compute.

### 2.2 Table (32 families; references are TRIED_LOG ids / BARRIERS rows)

| # | Family | P | Z | T | Killed by | Refs |
|---|---|---|---|---|---|---|
| M1 | Moment / profile / flag LP, SDP, Lasserre, SA, NPA-1 | F (+Pb axioms in W33) | M | CNT | T3 (W19 Tarski; W33 prime axioms are satisfied by S_{3^r}) | W1-A03-T2, DS2, W5, W6, W8, W14-A22, W26-momentLP, W29, W33-sdp, W39-operator |
| M2 | Rédei polynomial: discriminant, subresultants, near-cubes, abc, Stöhr–Voloch, G-only | K, Pd | E/M | POL | VAC (2/3 barrier, void for p ≥ 67); exact identity attained by Klein (p = 11) | W8-redei, W16, W17, W18 |
| M3 | p-closed foliations, Ekedahl quotient, p_g | K | G | AG | FALSE (C1/C2 refuted at p = 7) | W2-pclosed, W3-ratio12, W16-ratio |
| M4 | Orbifold BMY / Hirzebruch, curve-augmented, covers | F (char-0 lift) | G | AG | r = 4 neutrality; rich curves not forced | W20, W21 |
| M5 | Char-0 transfer, Witt / Teichmüller lifts, Hjelmslev ob(S) | F | G | AG | blind to primality; ob ≠ 0 generic | W28-p3, W39-hjelmslev |
| M6 | Mod-p codes, Schur powers, p-rank, small-weight words | K | G/M | COD | weight-linear blindness (C_p^{*2} = F_p^N); full p-rank; weight Θ(p²) | W26-coding, W37 A4, W46-prank, W47 Prop 3.1 |
| M7 | Mod-r residues (r = 3, r ∣ p+1), stability, F₃ layer | F/Pz | M | CNT/COD | equals the moment identity; random-like residues; implied by the pencil profile | W28-p1, W28-p2, W45-f3 |
| M8 | Signed integer lattice R1, Λ, Galois ring Z/p² | Pl | M | SAT/POL | undecided for q ≥ 11 (CMP); no single-vector certificate; weight-linear p-adic blindness | W13-galois, W13-signedsat, W26-R1, W27 |
| M9 | Ball t-fold on U, D, M_e, core K; mixed chain to LS | Pb | E/M/U | POL+CNT | VAC at the centre (excess 3.3–4.7× Ball); \|U\| pinned by moments; T3 on the rows | W28-p6, W34-c2, W37, W39-mixed, W42-sw, W42-core |
| M10 | Mod-3 case analysis + Blokhuis (f ≥ 3(p+1)/2), upper half removals | Pb + F | M/U | CNT+POL | factor 2 short at the centre; removals only in the top 8 sizes | W1-A05, W38-m4, W38 upper-half row |
| M11 | Lemma T / T* / A2* (defect-tolerant Bezout), tangency, cofactor fibres | Pd + K | M | POL | needs > 5p/9 aligned directions, observed at the null level (RW); Theorem SA caps symmetric ones at (p−1)/2 | W32-target, W37-recombine A2, W40, W42-tangency, W42-cofactor, W43-SA |
| M12 | Direction theory on graph pieces / derived sets; DLT | Pd | M | POL | EQ (ν ≥ (p−1)/2 ⇔ NO); ν ≤ 3 observed | W31-directions, W38 dir-spectrum, W34-c3 |
| M13 | BBM n-th powers, pure directions | Pd | M | POL | needs ≥ 2p/3 pure directions, observed 0–1 (RW) | W31-bbm |
| M14 | Stepanov / upper Rédei / e* | K | U | POL | upper range empty in the window for p > p_C (VAC) | W30-stepanov |
| M15 | Nullstellensatz degree, cutting planes, VeriPB core mining | N/F | L→G | SAT/CNT | refutations global; closures PGL-invariant; moment rows unused | W35-proofcomp, W39-cp, W43-cp, W45-core |
| M16 | Local-to-global: gadgets, closure depth, proof mining | Pg (realisability) | L | GRP | Lemma LE (bounded configurations extend); D(p) = Θ(log log p) | W19-proofmining, W20-gadgets, W30-closure |
| M17 | Sum-product, Freiman, energy (Thm F, T), PFR/KM, Vosper/CD, Möbius–Helfgott | Pz | L/M | ADD/GRP | Barrier F-energy; Theorem T (sum-product holds in F_{3^r}); BND (expansion, not criticality) | W30-sumproduct, W32-vosper, W32-mobius, W35-pfr |
| M18 | Prime-field incidence (SdZ, Rudnev, Vinh) on derived configurations | Pz | M | ADD | Lemma G (S-anchored configurations never violate); dense ones field-agnostic | W30-incidence |
| M19 | Fourier support / Chebotarev / joint uncertainty / linear forms / Gowers U^d / N3 | Pz (F for T1) | M | ADD | Lemma U non-discriminating; dual load Fourier-uniform; ρ_d → 0 on 3^r too; N3 at null level (RW) | W30-lit Lemma U, W35-linearforms, W38-joint, W44, W46-u4u5, W49-T1 |
| M20 | S\*, Closure Lemma, Entin/AGY, Theorem K/K\*, Singer + Conjecture J | K, Pg | A | AG/GRP | EQ (S\* ⇔ NO); FAM; astronomical constants | W1-A01, W25-K, W28-p5, W29-conjJ, W33-synthesis, W38-cheb |
| M21 | Curve incidence, cubic proportion lemma, Hesse cosets | K | M/A | AG | RW (random-level richness); proportion lemma NO-equivalent (union averaging) | W46-curve, W49-proportion, W49-hesse, W49-cubic |
| M22 | Stabiliser bounds, mod-p counting of solutions, Z_p topology, symmetry-forced alignment | Pg | G | GRP/TOP | satisfied by N = 0 or by the empty complex (EQ); centre witnesses have stabiliser ≤ 2 | W14-A17p, W10-q17, W31-modcount, W40-topological, W43-SA |
| M23 | Spectral, discrepancy, LLL, entropy, containers (Nie), Loeb, cluster expansion, polychromatic | N | G | PRB | parameter-blind (O(log q) only); AAᵀ = qI + J | W24, W26-ergodic, W31-entropy, W32-poly, W33-nie, W35-statmech |
| M24 | Ultraproducts, approximate stabilisers, Lie models | F/Pg | G | GRP | no approximate-group input (overlaps random-like) (RW) | W31-ultra |
| M25 | Pencil-profile restrictions U2/U3/B0/V\*, light / heavy pencils, multi-centre relaxations | N (data at q = 7..11) | M (C = 4) | SAT/CNT | V\* does not track primality; certified cores global; lemmas FALSE at small q | W34-c1, W38-pu, W43-ladder, W45, W47-light, W48, W50, W51-sa2 |
| M26 | Lower-edge lemma (Blokhuis + SW + moment root) | Pb | E | POL/SAT | FALSE (witnesses at 2p−7 for p = 19, 29, 41) | W42-loweredge, W47-decay |
| M27 | Upper half via (k,4)-arc bounds | Pb | U | POL | m₄(p) ≥ 2p + 3 (two conics + centre) | W38-m4 |
| M28 | Exact computation: q = 13 pipeline, q = 17 cost | Pb (finite) | M | SAT | c(13) = 5 done; q = 17 ≥ 2·10⁵ core-hours (CMP); no transfer | Q13-*, W31-q17 |
| M29 | Characteristic-3 structure theorem C3, ternary code hull | 3 | M | COD | char 3 only; the prime transfer needs a small defect codeword (weight Θ(p²) at primes) | W42-sw, W47-C3 |
| M30 | Phase space / magic, SG core, bounded-rich Kelly | N/Pz | G | — | magic not bounded (FALSE); SG untestable at primes | W44-wigner, W44-sg |
| M31 | Fixed-characteristic YES families (two-graph, S_A, char-2 trace, Baer/unital) | 3, K | A | AG/COD | YES only for char ≤ C−1 (Lemma 2.1 of W33) | W33-type1n, W46-yes-outside |
| M32 | Prime-field YES families (tori, Singer, Paley/parabola pencils, curves, recursive) | Pg, Pz | A | AG/GRP | FAM: cap → ∞ (Theorem K, AGY, Weil); data cap ≈ 1.05 ln p | W9, W15, W22–W25, W30-yes, W35-pseudo |

### 2.3 Occupancy grid (property × scale; entries are family numbers; ∅ = empty)

| P \ Z | L | E | M (centre) | U | A | G |
|---|---|---|---|---|---|---|
| N | M15, M25 | ∅ | M25 | ∅ | – | M23, M30 |
| F | M16 | (M26 moment root) | M1, M19 (T1) | (M27 constructions) | M20 (union averaging) | M4, M5 |
| K | ∅ | M2 | M6, M11, M21 | M14 | M20, M21 | M3, M5 |
| Pb | ∅ | M26 | M9, M10, M28 **(bounded-type rows only)** | M9, M10, M27 | ∅ | ∅ |
| Pd | ∅ | M2 | M2, M11, M12, M13 **(EQ or RW)** | ∅ | ∅ | ∅ |
| Pz | M17 | ∅ | M7, M17, M18, M19 | ∅ | M32 | ∅ |
| Pg | M16 | ∅ | ∅ (M22 is coded Z = G; its W43-SA item is in the G cell) | ∅ | M20, M32 | M22, M24 |
| Pl | ∅ | ∅ | M8 **(undecided)** | ∅ | M8 (K_r) | M8 (Z/p²) |
| Ex | ∅ | ∅ | **∅** | ∅ | ∅ | ∅ |
| 3 | – | M29 (sizes 2q..2q+5) | M29 | – | M31 | – |

What the occupied centre cells have in common is the type of object to which the prime-only theorem is applied:

- **Pb:** load-defined dual sets (U, D, M_e, K) used *as they are*. The theorem then becomes one inequality
  between t_j's. That inequality is a bounded-type polynomial row, so Tarski kills it.
- **Pd:** pieces whose few-direction hypothesis is itself equivalent to NO, or holds at the null level.
- **Pz:** 1-D pencil functions (expansion at bounded scale, Fourier support).

No centre attempt measured the **t-fold completion number of load-defined derived sets of actual witnesses**
(an optimum over a combinatorial family, not a polynomial in the t_j's). Other optimisation-valued objects were
used: W28/W34 padded t-fold sets and the Q13 certificates (M28). (Grid corrected after review: M2 added to Pd×M,
M7 to Pz×M, M22 removed from Pg×M to match its Z = G code.)

---

## 3. Empty (or nearly empty) cells

The search behind these claims: grep of the TRIED_LOG, BARRIERS_INDEX and all memo.md files for the tool
names (zero-sum, Olson, Kemnitz, Reiher, Davenport constant, Pollard, Erdős–Heilbronn, rectification,
"augment", "set cover", "covering number", progression/AP, Frobenius-invariant at q = 25). Hits were only in
literature-crawl JSON files, except where cited.

| Cell | Coordinates | Status before this memo | Brief |
|---|---|---|---|
| E1 | Pb × M × completion number of derived sets (Ball t-fold with augmentation) | nobody measured the t-fold completion number of load-defined derived sets of actual witnesses; W28/W34 "padding" built synthetic t-fold sets, and Q13 certificates are optimisation-valued | BR-1 (run; killed) |
| E2 | K-but-not-prime (q = p², p > C) × M × SAT: "is primality needed, or only characteristic?" | not empty: W15-sq Q = 25 cap 4 under Singer subgroups (± multipliers); W30-sumproduct deepen ran the q = 25 "baer" (coordinate Frobenius) class and 54 classes over q = 25, 49, 121 and stated "char > C vs q prime" as undecided; W46-yes-outside-char3 addresses q = 25, 49 | BR-2 (run; repeat of W30 deepen) |
| E3 | Ex × M × zero-sum theory (Olson D(Z_p²) = 2p−1, η = 3p−2, Kemnitz–Reiher 4p−3: exactly the window scale) | empty | BR-3 (closed here) |
| E4 | Pz × M × progression (AP) statistics of pencil load functions (k-APs, k > 3, have no char-3 analogue) | empty: Pz used via CD/Fourier/energy, never via AP counts | BR-4 (closed here) |
| E5 | K × M × nonlinear load codewords ((x−1)(x−C), C(x,2) in the pencil code) | empty: M6 used linear functions of loads only | BR-5 (closed here) |
| E6 | Pl × M at the smallest known NO instance (p, C) = (13, 4) | nearly empty: W13/W26 UNKNOWN at q ≥ 11 | BR-6 |
| E7 | Pd/Pb × M × completion functionals for the other prime-only theorems (Blokhuis t = 1, Rédei/Szőnyi directions, Szőnyi–Weiner mod p) | empty | BR-7 |

---

## 4. Research briefs

Every brief has the same format:
- **Cell**;
- **Statement** (precise and falsifiable);
- **Why prime / why centre**;
- **Barrier check**: which known barrier it evades, and how;
- **First test** at p ≤ 23;
- **Char-3 control**;
- **Kill criterion**;
- **Outcome here**, if run.

### BR-1 (cell E1, run): Ball t-fold bound with augmentation (a non-local completion functional)

- **Cell.** Pb × M × non-local optimisation.
- **Definitions.** For a set W of lines and t ≥ 2, τ_t(W) is the least number of lines outside W whose
  addition makes every point lie on ≥ t lines of the union. Put σ_t(W) = |W| + τ_t(W) − (t + ½)(p + 1).
- **Prop B (solid mod Ball 1996, published Thm 1.2 = Thm 4.2 of the preprint, in the form of W37 Result A: t ≥ 2, t < p/2, no line-free
  hypothesis).** In PG(2,p), p prime, σ_t(W) ≥ 0 for every line set W.
  - *Proof.* W ∪ A is a t-fold dual blocking set. ∎
  - This is trivial as a statement. The point is the quantity: τ_t is the optimum of a set-multicover
    problem, not a polynomial in the t_j's. So the W19 Tarski argument does not apply to it automatically.
- **Statement to test (lemma D3_t / U3_t).** For load-defined W (D = loads 2..C−1, U = loads ≥ 2,
  U₃ = loads ≥ 3) and some t = t(p) < p/2, bounded loads force σ_t(W) < 0 at large p, which is a
  contradiction. Surrogate on data: σ_t(W)/p decreases with p on prime witnesses and is clearly below the
  random-W control of the same size. Character of a positive result: a char-3 YES set should *violate* the
  prime formula (as A2* is violated), and a prime witness should sit below the null.
- **First test.**
  - Scripts: `scripts/tfold_aug.py`, `scripts/tfold_c5.py`, `scripts/tfold_ptnull.py`,
    `scripts/check_q9_43.py`; outputs in `out/`.
  - Solver: HiGHS ILP, exact where marked, otherwise [lower bound from the dual bound, upper bound from the
    incumbent]. A random-W control is 3 random line sets of the same size.

| set | q | C | s | W | \|W\| | t | σ_t (witness) | σ_t (random W, same size) |
|---|---|---|---|---|---|---|---|---|
| S_A(9) (char 3) | 9 | 4 | 18 | D | 25 | 2 / 3 / **4** | 2 / 1 / **−2** (exact) | 5–7 / 3–4 / 0–1 |
| S_A(9) | 9 | 4 | 18 | U, U₃ | 41, 32 | 4 | **−2**, **−2** (exact) | – |
| S_A(27) (char 3) | 27 | 4 | 54 | D | 79 | 2 / 3 | **11 / 10** (exact) | 37–39 / 36–38 |
| S_A(27) | 27 | 4 | 54 | D | 79 | 4 / 7 / 13 | [7,23] / [1,36] / [−11,39] | – / – / 37 |
| q7_cap4 | 7 | 4 | 16 | D | 22 | 2 / 3 | 6 / 2 (exact) | 4–6 / 2 |
| Klein | 11 | 4 | 21 | D | 28 | 2 / 3 / 4 / 5 | 14 / 7 / 5 / [2,4] | 6–8 / 5 / – / 0–3 |
| q13_cap5 | 13 | 5 | 29 | D | 93 | 6 | 15 (exact) | 15–16 |
| q13_cap5 | 13 | 5 | 29 | U₃ | 58 | 4 / 6 | 7 / [0,5] (Ball gives ≥ 0) | – / 7–8 |
| q17_cap5 | 17 | 5 | 44 | D | 163 | 8 | 28 (exact) | 28–29 |
| q17_cap5 | 17 | 5 | 44 | U₃ | 131 | 7 / 8 | 14 / [6,13] | – / 19–20 |
| q23_cap5 | 23 | 5 | 56 | D | 266 | 11 | [41,45] | 41–43 |
| q23_cap5 | 23 | 5 | 56 | U₃ | 224 | 11 | [9,26] | 34–35 |

- **Readings.**
  - **Characteristic 3: no characteristic effect (corrected after review).**
    - D(S_A(27)) completes far more cheaply than a random line set of its size: σ₂ = 11 vs 37–39 and
      σ₃ = 10 vs 36–38, about 3.5× lower.
    - At q = 9 the prime formula is violated (σ₄ = −2).
    - CP-SAT (`out/check_q9_43.txt`) confirms the D value only: D(S_A(9)) plus 18 lines is a 4-fold dual blocking
      set of size 43 < 45, coverage histogram {4: 72, 7: 16, 10: 3}: three full pencils (a triangle) plus 16 lines.
      The U run returned FEASIBLE 49 in 60 s (not optimal) and U₃ was not run; the U and U₃ values rest on HiGHS,
      reproduced by the reviewer with independent code.
    - **Refuted reading.** D(S_A(q)) is a triangle of full pencils minus two sides (q = 9, 27). Its σ_t values are those of the bare
near-triangle in any plane (reviewer control, including the primes p = 23, 29). The q = 9 value σ₄ = −2 comes from
the triangle + 2(q−1) 4-fold sets of size 5q − 2, which beat (t+½)(q+1) only for q < 13. BR-1 shows no
characteristic effect on either side. 43 = 3q + 2(q − 1) = 5q − 2 at q = 9; the bare triangle of pencils in
      PG(2,9) already completes to 43 (reviewer, CP-SAT optimal). The Blokhuis–Storme–Szőnyi size tq + √(tq) + 1
      applies only for t < q^{1/4}/2, not at (4, 9), and nothing Baer- or subfield-like is involved. D(S_A(27)) is
      exactly the lines through three points minus two sides (D-degrees 27, 27, 26; 79 lines), and this core alone
      reproduces σ₂ = 11, σ₃ = 10. At the primes 23 and 29 a bare near-triangle gives σ₂ = 9 and 12 against random
      29–30 and 41–43, the same ≈ 3.5× gap (review.md, prime near-triangle control).
  - **Primes: no effect on D.** On D the witnesses sit at the random-W level (q7, q13, q17, q23) or above it
    (Klein: 14 vs 6–8).
  - **Primes: mild effect on U₃.** For U₃ at C = 5 the witnesses sit 20–35% below the random-W control
    (upper bounds 5, 13, 26 vs 7–8, 19–20, 34–35). Against the random-*point-set* null
    (`out/tfold_ptnull.txt`; 6 at q = 13, 15–18 at q = 17) the gap is small, and the two nulls disagree in
    |W|, so this is not a signal.
  - Most important: σ_{⌊(p−1)/2⌋}(U₃)/(p+1) on the witnesses is ≤ 0.36, ≤ 0.72, ≤ 1.08 at p = 13, 17, 23. It
    *grows* with p, the opposite of what a NO route needs.
- **Barrier check.** Tarski is evaded in form (non-local). The q = 9 violation is a PG(2,9) / near-triangle effect
  for q < 13, not a char-3 one. The prime-side inequality never comes close to 0. Making it close to 0 would need "bounded loads ⇒ the
  derived line sets are close to a small t-fold set", which is again the missing structure step (S\*-type).
- **Kill criterion and verdict.** Criterion (set in this memo): prime witnesses at the random level for all
  families → kill. Met for D, and essentially met for U₃.
  - **KILL entirely** (heuristic: data p ≤ 23, C ≤ 5). The "characteristic detector" reading is REFUTED by the
    review: the signal is a pencil-concentration signal, reproduced by bare near-triangles at primes.
- **Untried variants.**
  - Any future completion-functional test must include the bare near-triangle of full pencils, and random line
    sets matched by pencil-degree profile, as mandatory controls.
  - The primal version: add *points* to S to make it t-fold. The trivial bound already eats Ball's +½, see
    BR-7.
  - Completion to t-fold sets *not containing a full pencil*.

### BR-2 (cell E2, run, inconclusive): is primality needed, or only characteristic > C?

- **Cell.** K-but-not-prime (q = p^h, h ≥ 2, p > C) × M × SAT. This is a control on the property axis of the
  map.
  - W33 Lemma 2.1 shows that a NO argument must use char ≥ C.
  - Whether char ≥ C is *enough* was already asked and left undecided by W30-sumproduct deepen (q = 25 "baer"
    class, UNKNOWN 150 s) and W46-yes-outside-char3.
  - Every K-row of the map (Entin/AGY, codes, Stepanov, Rédei degree bounds) holds verbatim for q = p^h.
    Every Pb/Pd/Pz row is stated for primes only.
- **Statement (Q2).** For C = 4: is c(PG(2,p²)) ≥ 5 for all p ≥ 5? Weaker and testable: is there a
  (1..4)-set in PG(2,25) or PG(2,49)? Known: c(PG(2,25)) ∈ {4, 5} (W15-sq; cap 4 excluded only under Singer
  subgroups ± multipliers), c(PG(2,49)) ≤ 6.
- **Why it matters.**
  - **Outcome Y** (a cap-4 set at q = 25 or 49): a NO proof for C = 4 *must* use primality of the order
    (no subfield, no Baer subplane), not just characteristic. Then the K-only rows are provably insufficient
    on their own.
  - **Outcome N** (none, certified for natural classes): consistent with "char > C suffices". The tools to
    develop would then be char-p tools valid for q = p^h. In such planes the small blocking sets (Baer,
    linear sets) have lines of load ≥ p + 1 > C and are excluded by the cap. Ball/Rédei at primes would then
    be the wrong generality.
- **First test (run; `scripts/sat_frob.py`, `out/sat_frob.txt`, CP-SAT 1 worker, 150 s).** Model:
  involution-invariant (1..4)-sets, one Boolean per orbit.

| q | group (order 2) | orbits | result |
|---|---|---|---|
| 9 (char-3 control) | Frobenius x ↦ x³ | 52 | SAT, 0.0 s: \|S\| = 23, profile {1:31, 2:16, 3:9, 4:35} |
| 11 (prime control, c = 4 known) | homology diag(−1,1,1) | 73 | SAT, 0.7 s: \|S\| = 21, profile {1:84, 3:28, 4:21} (the Klein profile) |
| 23 (prime) | homology diag(−1,1,1) | 289 | UNKNOWN (150 s) |
| 25 (char 5, non-prime) | Frobenius x ↦ x⁵ | 341 | UNKNOWN (150 s) |

- **Verdict: inconclusive (data); repeat.** Both controls work as expected. The q = 25 run is a re-run of the
  W30-sumproduct deepen "baer" class with the same outcome (UNKNOWN at 150 s); only the q = 23 homology run and the
  controls were not run in earlier waves. The two decisive instances need a stronger engine.
- **Next steps, in order of cost.**
  1. Unrestricted hard-cap local search for cap 4 at q = 25 (W22 ls2 tool). A hit decides Y.
  2. CaDiCaL + LRAT on the 341-variable Frobenius model, symmetry-broken by the centraliser of the Frobenius,
     which contains PGL(3,5).
  3. The multiplier-125 class that W15 left UNKNOWN.
  4. q = 49 with the order-2 Frobenius.
- **Kill.** The brief dies only by being answered. Outcome N on the invariant classes is family-only
  evidence.

### BR-3 (cell E3, closed): zero-sum theory at the window scale

- **Cell.** Ex × M × zero-sum. The zero-sum constants of Z_p² sit exactly at the window scale: Davenport
  2p−1, η = 3p−2, Kemnitz–Reiher 4p−3. They are prime-specific in the sense that (F_q, +) has exponent q only
  when q is prime. For q = 3^r the analogous constants are O(r).
- **Statement tested.** Do zero-sum counts N_k(S′) = #{T ⊆ S′ : |T| = k, ΣT = 0 in F_p²} carry information
  beyond the pencil loads? (S′ is the affine part of S.)
- **Prop Z (solid).** For every S′ ⊆ F_p² and every k, N_k(S′) = (Σ_d Z_k(d) − C(s′,k))/p.
  - The sum runs over the p+1 parallel classes d.
  - Z_k(d) = #{k-subsets whose projections ⟨u_d, P⟩ sum to 0 in F_p} depends only on the pencil load function
    c ↦ n_c of class d (labelled by the F_p coordinate), not on the multiset of loads. Counterexample to the
    multiset reading (review): p = 5, k = 2, n = (2,1,0,0,0) gives Z₂ = 1, while n = (1,2,0,0,0) gives Z₂ = 0.
  - If every affine line of class d meets S′, then Π_c (1 + zω^{λc})^{n_c} = (1 + z^p)·Π_c (1 + zω^{λc})^{n_c−1}.
    Hence for k < p, Z_k(d) depends only on the excess function c ↦ n_c − 1. The blocking hypothesis is
    invisible below k = p and contributes only the trivial term at k ≥ p.
  - *Proof.* Orthogonality, then grouping the frequencies u ≠ 0 by direction (u = λu_d, λ ∈ F_p^*); and
    Π_{c ∈ F_p}(1 + zω^c) = 1 + z^p for odd p. ∎
  - Check (`scripts/zerosum.py`, `out/zerosum.txt`): exact agreement at p = 7 (k = 3, 6, 7) and p = 11
    (k = 3, 10, 11). The counts sit at the random level C(s′,k)/p² (e.g. p = 11, k = 11: 258 vs 263).
- **Inverse theorems.** The structural zero-sum results (Gao–Geroldinger "Property B", Reiher) describe
  sequences with an element of multiplicity ≈ p − 1. That is impossible for sets. For sets, the Olson constant
  is Ol(C_p ⊕ C_p) = p − 1 + Ol(C_p) ≈ p + √(2p) for large p (Gao–Ruzsa–Schmid; O(√p) is Ol(C_p), the cyclic case),
  so zero-sum subsets exist trivially at |S′| ≈ 2p.
- **Char-3 control.** In F_9², the zero-sum 3-subsets of S_A(9) number 24. Each is an F₃-affine line inside an
  F₉-line, i.e. a line-local statistic. This is tautological: in characteristic 3, a + b + c = 0 with distinct a, b, c holds
  iff {a, b, c} is an affine F₃-line, which always lies in an F_q-line, for **every** set. So it is not a control on
  S_A.
- **Verdict: CLOSED.** The cell reduces to single-pencil Fourier data (M19, W38-joint-uncertainty). Nothing in
  it acts on the joint structure of the pencils.

### BR-4 (cell E4, closed): progression statistics of pencil load functions

- **Cell.** Pz × M × arithmetic progressions. k-APs with k > char have no analogue in F_{3^r}, so this looks
  prime-specific.
- **Prop AP (solid).** For any g : F_p → R, put h = g − mean(g) and V = mean(h²). Then the mean over all
  (c, λ ≠ 0) of (Σ_{i<k} h(c + iλ))² equals kV − k(k−1)V/(p−1), exactly, for 2 ≤ k ≤ p.
  - *Proof.* For i ≠ j the map (c, λ) ↦ (c + iλ, c + jλ) is a bijection onto the ordered pairs x ≠ y, and
    Σ_{x≠y} h(x)h(y) = −Σ h². ∎
  - So second-moment AP statistics of a pencil load function are a function of the pencil variance. The
    moments pin that variance, field-agnostically.
- **First test** (`scripts/apstrip.py`, `out/apstrip.txt`). Cap-5 sets at p = 13, 17, 19, 23, k = 4 and
  k = (p−1)/2. The identity holds to 10⁻¹⁴. The maximal normalised AP-strip deviation lies inside the
  within-class shuffle null (5–95% band) in 8 of 8 cases (e.g. p = 23, k = 11: 3.19 vs band 3.10–3.80).
- **Char-3 control.** Not applicable as such: only 3-APs exist, and they are F₃-lines. This is the
  sense in which the cell looked prime-only.
- **Verdict: CLOSED.** The second moment is pinned (identity) and the extremes are at the null level.

### BR-5 (cell E5, closed): nonlinear load codewords

- **Cell.** K × M × codes, nonlinear in the loads. W26 proved that linear functionals of the loads mod p are
  blind. Nonlinear ones were never tested.
- **Statement tested.** Is u = (x−1)(x−4), or C(x,2), in the r-ary pencil code C_r (r = char)? If u ∈ C_p at a
  prime, it would be a codeword of weight f ≈ 3p, and small-weight code theory would apply.
- **First test** (`scripts/quadcode.py`, `out/quadcode.txt`):
  - q = 5, 7, 11 (prime cap-4 sets) and q = 9, 27 (S_A): u ∉ C_r and C(x,2) ∉ C_r in all five cases.
  - x − 1 ∈ C_r in all five, as it must be (x = A·1_S and 𝟙 ∈ C_r).
  - wt(u mod r) = f = t₂ + t₃ in every case: 10, 22, 28, 25, 79.
- **Verdict: CLOSED, no separation.** The quadratic word is outside the code in both characteristics.

### BR-6 (cell E6, open, expensive): the lattice relaxation at the smallest NO instance

- **Cell.** Pl × M × ILP. Primality enters weight-linear methods only through Λ (W26).
- **Prop N (solid; restates W13 Lemma 1 for all q).** Let m ∈ Z^N with y = Am ∈ [1,4]^N, σ₁ = Σm and
  κ = Σ m(m−1)/2 ≥ 0. Then Σy = (q+1)σ₁, Σy² = qΣm² + σ₁², and Σ(y−1)(y−4) ≤ 0 give
  2qκ ≤ −σ₁² + (4q+5)σ₁ − 4(q²+q+1) ≤ 6q + 9/4. Hence **κ ≤ 3 for every q**: R1(q, 4) consists exactly of
  (1..4)-"multisets" within 3 signed units of a 0/1 vector.
  - For general C the same computation gives 2qκ ≤ q²C(C−4)/4 + qC(C−1)/2 + (C−1)²/4.
  - So **only at C = 4** is R1 a near-0/1 relaxation. For C ≥ 5 it is loose, and the Λ channel is
    hopeless there.
- **Statement.** R1(13, 4) is infeasible, i.e. no integer m with all line sums in [1,4] in PG(2,13).
  κ = 0 is excluded by c(13) = 5, so the question is κ ∈ {1, 2, 3}: W13's terminal types A and B and the
  κ = 3 single-entry cases.
- **Why it matters.**
  - If R1(13, 4) is feasible, then the lattice Λ (with the moment norm) cannot even certify a known NO
    instance. That kills every Λ/p-adic route for C = 4 at once.
  - If it is infeasible (certified), it is the first Λ-certificate at a NO instance, and the place to look for
    a prime-only pattern.
- **First test (p ≤ 23).**
  - p = 11: does R1(11,4) have κ ≥ 1 solutions? This is cheap with W13's type encodings.
  - p = 13: W13's type A with a = 4 (the profile is forced, see W13 untried variants), cube-and-conquer on
    the pencil profile.
- **Char-3 control.** q = 9: types A/B/C exist? W13 settled q = 5 (type A exists) and q = 7 (A, B, C UNSAT).
- **Kill.** A feasible κ ≥ 1 solution at p = 13 kills the channel.
- **Cost.** W13 estimates type A at q = 13 as hard as the main campaign (CMP). Low priority.

### BR-7 (cell E7, open): completion functionals for the other prime-only theorems

The idea generalises BR-1. For each prime-only extremal theorem "every object of type 𝒯 in PG(2,p) has size
≥ f(p)" and each structure Y(S), the completion number δ_𝒯(Y) (least number of elements to add to Y to reach
type 𝒯) satisfies |Y| + δ_𝒯(Y) ≥ f(p). This is a non-local quantity, so it is not caught by Tarski
automatically.

Instances, with first tests at p ≤ 23 and char-3 controls at q = 9, 27:

1. **Blokhuis (t = 1).**
   - Y = T_j = {lines of load j} for the smallest class j.
   - Inequality: |T_j| + β(T_j) ≥ 3(p+1)/2, where β is the least number of lines to add so that every point is
     covered and no full pencil occurs.
   - Expected VAC: the load classes have size Θ(p²), or ≈ 3p for D, except t₂ at C = 4, which can be 0
     (Klein). That is W28's screen with completion added.
2. **Szőnyi's direction theorem** (k ≤ p points, not collinear, determine ≥ (k+3)/2 directions).
   - Y = the affine part of S with respect to a heavy line.
   - δ = least number of points to add to a k-subset to make it determine fewer than (k+3)/2 directions.
   - Expected EQ: W31 showed ν ≤ 3 on the prime pieces.
3. **Szőnyi–Weiner mod p.**
   - δ = the least Hamming distance from the dual load vector to a vector that is ≡ k (mod p) on all lines.
   - Expected VAC: this is W47's Θ(p²) coset weight.

Ranking: all three are expected to die. They are listed so that a later wave does not reopen them without
reason. The only completion functional with a non-trivial first test is Ball's (BR-1).

---

## 5. The three strongest partial results, and the single lemma that would complete each

"Strongest" means closest *in logical form* to a proof at primes: a solid theorem whose remaining hypothesis
is one explicit statement.

### 5.1 W40 Theorem A2* (C = 4; Rédei + Bezout, prime p, centre-careful)

- **Solid.** For a line ℓ and a set M′ of directions on ℓ whose defects are aligned (defect power sums
  polynomial of degree ≤ j), |M′| ≤ h(p + e − h)/(e − ρ̄).
- At the C = 4 centre this means: more than 5p/9 + O(d₀) aligned directions on one line give a
  contradiction.
- It passes the Tarski filter. It is violated formally by the char-3 sets (W40 Prop C3: q = 27, 24 > 20.5),
  so it is genuinely characteristic-sensitive.
- **Completing lemma (AL).** For every (1..4)-set S ⊂ PG(2,p) with p ≥ p₀, there are a line ℓ and d₀ = O(1)
  such that at least (5/9 + ε)p directions on ℓ have aligned defects.
- **Distance.** Large. The measured maxima are 4–6 aligned directions at p = 17, 19 (null model ±1). Theorem SA
  caps symmetry-forced alignment at (p−1)/2 < 5p/9. In char 3 alignment is automatic because 3 ∣ C − 1.
- AL is the cleanest single missing lemma in the repo, but every piece of data is against it.

### 5.2 W1-A05 + Ball on U + Lemma Q (C = 4; Blokhuis/Ball, prime p)

- **Solid.**
  - In case A, f = t₂ + t₃ ≥ 3(p+1)/2.
  - With W37 Result A (Ball's t-fold bound on U over the whole window) and W38's Lemma Q, 561 of 6623 sizes
    are removed for minimal sets with 7 ≤ p ≤ 1000. All of them are among the top 8 sizes of the window.
- **The identity that frames the gap.** f = 3p − (a−1)(a−4)/2 ≤ 3p + 1 (s = 2p + a).
- **Completing lemma (D3).** For every (1..4)-set at prime p ≥ 7, the defect dual set D can be completed to
  a 3-fold dual blocking set by fewer than (p+1)/2 + (3p + 1 − |D|) + 2 extra lines, i.e. τ₃(D) < 3.5(p+1) − |D|.
  Then Ball (t = 3) gives a contradiction. (An earlier draft had "+ 1", which is sufficient but stronger than
  needed; corrected after review.)
- Informally: the points on ≤ 2 defect lines, i.e. the near-(1,4) pencils (all but ≤ 2 lines of load 1
  or 4), are coverable cheaply.
- **Distance.** BR-1 measured τ₃(D) directly. Every prime witness has slack σ₃ ≥ 2 (q = 7: 2; Klein: 7), at
  or above the random-W control. The char-3 YES set S_A(27) also has σ₃ = 10 > 0.
- So D3 fails on both sides at the first test. Its t = 4 version is violated only by S_A(9), whose defect
  set completes to a 4-fold set of size 43 = 3q + 2(q − 1) (triangle of pencils plus 2(q − 1) lines, a PG(2,9)
  effect for q < 13). D3 would have to be a structure statement with no support in the data.

### 5.3 Theorem C3 (characteristic 3, conditional on Szőnyi–Weiner Thm 4.3; W42/W47)

- **Solid mod SW 4.3.** For q = 3^h with h ≥ 4, every (1..4)-set has the three-pencil structure and
  2q ≤ s ≤ 2q + 5.
- This is the only structure theorem in the repo that acts at the centre of the window. For q = 9 the full
  (1..4)-spectrum is known: {13, 18..23, 28}.
- **Completing lemma for primes (H_χ).** The load codeword A·1_S − j𝟙 has weight o(p²) mod p.
- **Distance.** Infinite. H_χ is false at every prime p ≥ max(C, p₀) (W47 Prop 3.1: weight ≥ N/(C−1)²).
  The char-3 mechanism is 4 ≡ 1 (mod 3), and it has no prime analogue.
- C3 is therefore a *model of the obstruction*: it shows exactly what a YES set must look like when
  C ≡ 1 (mod char). It is not a route.

**Honourable mentions.**
- c(PG(2,13)) = 5: finite and complete, with no transfer (F7).
- W50 Theorem A: HPL_in holds off the band s = 2q + o(q). Its own Theorem C shows that HPL is insufficient.
- Entin/AGY + Closure Lemma + Theorem K: NO for every S close to boundedly many bounded-degree curves or
  bounded-index tori. The completing lemma is S\*, which is equivalent to NO.

---

## 6. Recommendations (ruthless)

1. **Stop opening cells whose object is a bounded-type count.** Apart from M8 (compute) and M28 (finite), all 12
   prime-using centre families died this way, by EQ, or by RW. A future NO lever must name a quantity that is not a polynomial in the t_j's: a
   non-local optimum (BR-1 type), a size-p sub-configuration (H1 of W33), or a certificate (Q13 type). Note that
   no attempt so far measured the t-fold completion number of load-defined derived sets of actual witnesses;
   other optimisation-valued objects (W28/W34 padding, Q13 certificates) were used.
2. **BR-1 is killed.** The completion functional is not characteristic-sensitive: its values on D(S_A(q)) are
   those of a bare near-triangle of full pencils in any plane, prime or not (review). The prime witnesses are
   random-like for it. Spend no further compute on BR-1. Any later completion-functional test (BR-7) must use the
   bare near-triangle and degree-matched random line sets as controls.
3. **BR-2 is a repeat.** The question (does a NO proof need primality, or only characteristic > C?) was already
   asked by W30-sumproduct deepen and W46; the q = 25 "baer" run here repeats W30's with the same outcome. A
   decision at q = 25 or 49 needs a stronger engine (W30's untried variant "longer runs on q = 25 baer").
4. **Do not reopen E3–E5.** They are closed here by identities plus first tests.
5. **BR-6 only if a certified engine for q = 13 is already running** (Q13 infrastructure). It is the
   unique place where the Λ channel can be killed or validated with a finite computation.


---

## 7. Reproducibility

All scripts are in `scripts/`; outputs are in `out/`. Every run used one core at nice 19. Total compute
was about 40–45 CPU-minutes.

| Script | What it does | Output |
|---|---|---|
| `plane.py` | Toolkit: GF(q) for q ≤ 27 (including 25 = F_5[x]/(x²+3)), PG(2,q) incidence, loads, witness reader, S_A(q) | – |
| `renorm.py` | D = weight formula and the Case A check (q5, q7, Klein, S_A(9), S_A(27)) | `out/renorm.txt` |
| `quadcode.py` | BR-5: membership of (x−1)(x−4) and C(x,2) in C_r | `out/quadcode.txt` |
| `apstrip.py` | BR-4: AP-strip statistic against a null band, p = 13..23 | `out/apstrip.txt` |
| `zerosum.py` | BR-3: Prop Z identity, p = 7, 11, with the q = 9 control | `out/zerosum.txt` |
| `tfold_aug.py` | BR-1: exact Ball t-fold augmentation τ_t(W) (MILP, HiGHS) for D/U/U₃ with 3 random-W controls | `out/tfold_aug.txt` |
| `tfold_c5.py` | BR-1 at C = 5, p = 13, 17, 23 | `out/tfold_c5.txt` |
| `tfold_ptnull.py` | BR-1 random-point-set null | `out/tfold_ptnull.txt` |
| `check_q9_43.py` | Independent CP-SAT check of the q = 9, t = 4 violation (confirms D only; U FEASIBLE 49, not optimal; U₃ not run) | `out/check_q9_43.txt` |
| `sat_frob.py` | BR-2: involution-invariant (1..4)-sets via CP-SAT, 150 s per case | `out/sat_frob*.txt` |

**Caveat.** Several BR-1 values at q ≥ 13 are MILP bounds [lb, ub], not optima. Only exact values are used
for verdicts, and every bound is marked as one in §4.1.

---

## 8. TRIED_LOG entry draft

```
### W51-gap-audit — strategic gap audit (property × scale × technique)
- Wave/dir: 51, notes/research/2026-12-13_wave51_gap_audit/
- Direction: map every attempted family by (prime property used, |S| scale, technique, killer); find the
  empty cells at the centre of the window; test each with a first falsifiable experiment at p ≤ 23 plus a
  char-3 control.
- Method & exact parameters:
  - Map: 32 families (M1–M32) from BARRIERS_INDEX, TRIED_LOG, PRIOR_ART and barriers_note.
    20/32 use a prime property; 12 at the centre.
  - Empty cells E1–E7 with briefs BR-1..BR-7.
  - BR-1 (Ball t-fold completion slack σ_t(W) = |W| + τ_t(W) − (t+½)(p+1), exact MILP):
    - Witnesses: q7, Klein (C = 4); cap-5 sets at p = 13, 17, 23.
    - Families D = loads 2..C−1, U ≥ 2, U₃ ≥ 3; 3 random-W controls.
    - Char-3 controls: S_A(9), S_A(27).
  - BR-2: CP-SAT (1 worker, 150 s) for involution-invariant (1..4)-sets at q = 25 (Frobenius), with controls
    q = 9 (Frobenius) and p = 11, 23 (homology).
  - BR-3: zero-sum identity Prop Z at p = 7, 11.
  - BR-4: AP-strip statistic at p = 13..23.
  - BR-5: quadratic codeword in C_r at q = 5, 7, 9, 11, 27.
- Outcome:
  - BR-1 (data, HiGHS exact; CP-SAT confirms the q = 9 value on D only):
    - S_A(9): D + 18 lines is a 4-fold dual blocking set of size 43 = 3q + 2(q − 1) < 45, so σ_4 = −2 on D
      (and on U, U₃ by HiGHS).
    - S_A(27) D: σ_2, σ_3 = 11, 10 against random 37–39, 36–38.
    - Prime witnesses on D sit at or above random: q7 6/2 vs 4–6/2; Klein 14/7 vs 6–8/5; p = 13, 17, 23 at
      t = ⌊(p−1)/2⌋: 15, 28, ≤ 45 vs 15–16, 28–29, 41–43.
    - Prime U₃ (C = 5): σ ≤ 5, ≤ 13, ≤ 26 vs 7–8, 19–20, 34–35. This is mild, and σ/(p+1) grows with p.
    - Verdict: KILL entirely. Reviewed (adversarial): BR-1 detector claim refuted (near-triangle control):
      D(S_A(q)) is a near-triangle of full pencils; its σ_t values are those of the bare near-triangle in any
      plane; the same ≈ 3.5× gap appears at the primes 23 and 29; σ₄ = −2 at q = 9 is a PG(2,9) effect for q < 13.
  - BR-2 (inconclusive; repeat): controls SAT (q = 9, |S| = 23; p = 11, |S| = 21, Klein profile); q = 23 and
    q = 25 UNKNOWN at 150 s. Reviewed: BR-2 q = 25 repeats W30-sumproduct deepen ("baer" class, UNKNOWN 150 s)
    and overlaps W46-yes-outside-char3.
  - BR-3, BR-4, BR-5 closed (solid):
    - BR-3: Prop Z holds exactly (p = 7, N = 8/31/35; p = 11, N = 8/375/258); Z_k(d) depends on the labelled
      pencil load function, not the multiset. Olson constant of C_p ⊕ C_p ≈ p + √(2p). The q = 9 line-locality
      of zero-sum triples holds for every set in characteristic 3 (tautological control).
    - BR-4: the AP-strip maximum is inside the null band in 8/8 cases.
    - BR-5: (x−1)(x−4) ∉ C_r and C(x,2) ∉ C_r in 5/5 fields; x−1 ∈ C_r.
  - Strongest partial results and completing lemmas: A2*/alignment (needs > 5p/9 aligned directions);
    W1-A05 + Ball + Lemma Q (a factor 2 short at the centre); C3/H_χ (needs a small-defect codeword at
    primes).
- Why it stopped: no empty cell gives a prime-side signal at the centre. The only non-local inequality
  tested (BR-1) separates near-triangles of full pencils from random line sets in any characteristic, and prime
  witnesses are random-like for it.
- Untried variants:
  - BR-2 at q = 25 and 49 with unrestricted local search before certified SAT (W30 deepen's untried
    "longer runs on q = 25 baer").
  - BR-6: the R1 lattice at (13, 4) with Prop N (κ ≤ 3), once a certified q = 13 engine exists.
  - BR-7: completion functionals for Blokhuis t = 1, Rédei/Szőnyi directions, and Szőnyi–Weiner mod p.
  - BR-7 with the bare near-triangle and degree-matched random line sets as mandatory controls.
```
