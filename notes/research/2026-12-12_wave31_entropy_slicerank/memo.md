# Wave 31 — Entropy and slice-rank / polynomial-rank methods for (1..C)-sets (W31-entropy-slicerank)

Status: research memo, reviewed (review.md); NO ROUTE — entropy/slice-rank arguments ignore either blocking or primality; prime witnesses at random level (one ~3σ pair-MI exception at p = 11); entropy form of Barrier F.

**Lens.** (a) Entropy: Shearer/Kahn counting, entropies of loads, of pencils and secants, and the additive
entropy inequalities that *are* prime-sensitive in F_p (Tao's entropic sumset theory, arXiv:0906.4387; the
F_p entropy power inequality of Gavalakis–Goh–Kontoyiannis, arXiv:2604.20233v3, Thm 1.1). (b) Slice rank,
Croot–Lev–Pach, partition rank, flattening ranks and Hilbert functions of collinearity tensors restricted to S,
over F_p, F_2, F_3 and Q.

**Short answer.** No route. The lens reduces to four statements, proved here (within the scope stated in each)
and tested numerically.

* **E1 (saturation).** Cap plus blocking forces the listed incidence-derived random variables built from S
  (pencils, secants, projections) to be either *full-scale* (entropy deficit at most log C + O(1) from the
  maximum) or *bounded-scale* (at most C atoms). This is solid for those variables only; as a statement about
  *every* incidence-derived variable it is heuristic (X uniform on S ∩ (union of t ≈ √q chosen lines through O)
  has intermediate scale). Prime-sensitive entropy inequalities act only at intermediate scales or on additively structured
  variables. Both kinds are lower bounds ("sums grow"), so they cannot contradict a random-like S.
* **E2 (Shearer/Kahn).** The line-cover Shearer bound is a product of local counts. Each local count is ≥ 1, so
  the bound is always ≥ 1 and can never prove that no set exists (solid for that bound; the class statement for
  every Shearer/Kahn/Galvin–Tetali-type bound is heuristic).
* **SR2 (hereditary barrier).** A Croot–Lev–Pach/Tao "diagonal restriction" argument only uses a hereditary
  property of S. *If diagonality on S is derived from the cap alone*, its bound therefore also applies to every
  (k,C)-arc, including the union of two conics with 2q+1 points (unconditionally solid only for
  incidence-pattern tensors, Remark 1 of §2.2; heuristic for general polynomial tensors). That union already lies inside the size window allowed by blocking, so the slice-rank step
  never uses the blocking condition.
* **SR4 (monotone separation).** For a fixed ambient tensor, every rank of the restriction to X is monotone in
  X. A rank NO-proof must therefore separate all (k,C)-arcs from all blocking sets, lines included. The
  natural tensors (collinearity T1 and T2) separate in the *wrong* direction: on every prime witness the
  restricted flattening ranks equal s > p+1.

Numerically, every prime witness (p = 11..37) is at the random-set level on the statistics tested: pencil and
secant entropies, entropic Ruzsa distance (all affine charts for the sets in `ruzsa_all.py`, 300 sampled charts
otherwise), Hilbert function, and flattening ranks of the collinearity tensors over F_2, F_3, F_p and Q. The one
exception is pair-load mutual information at p = 11, C = 4 with O ∈ S, about 3σ above random (§1.5). Rank or entropy deficits appear only
for the q = 9, 25, 27 sets that come from subfields or additive structure: Baer subplanes, the unital, and the
cap-4 sets of size 2q. The cap-4 set at q = 9 with 18 points and the cap-6 set at q = 27 with 77 points are
also unstructured by every one of these statistics. So no statistic here is *forced* by the (1..C)-property,
even in characteristic 3.

Labels: **solid** = proved here, with every checkable step also tested numerically. **heuristic** = argued but not
proved. **refuted** = shown false (by proof or counterexample). Overlap with earlier waves is flagged where
it occurs: Hilbert functions and additive energy were already measured in W30-dichotomy and W30-sumproduct.
Compute: about 1 CPU-minute at nice 19 on 1 core (`scripts/run_all.sh`). Sets: `data/*.txt` are point indices in
the ordering of `scripts/plane.py`, which is copied unchanged from the wave-31 BBM memo. All 15 sets were
re-verified as (1..C)-sets (`data/sets_check.txt`).

---

## 0. Notation and data

Π is a projective plane of order n, and q = n when Π = PG(2,q). S is a (1..C)-set: every line ℓ has load
k_ℓ = |ℓ∩S| ∈ {1..C}, with C < n. We write s = |S| and N = n²+n+1. In an affine chart with line at infinity ℓ∞,
S_aff = S \ ℓ∞, and π_m is the projection along a direction m ∈ ℓ∞. Logs are natural.

Sets used (all verified):

| name | q | s | C | origin |
|---|---|---|---|---|
| cap_q11_C4, cap_q11_C5, cap_q13_C5, cap_q17_C5, cap_q19_C5, cap_q23_C6, cap_q29_C6, cap_q31_C6, cap_q37_C6 | prime | 21..110 | 4..6 | local search (wave-31 BBM, wave-31 directions) |
| baer_q9, baer_q25 | 9, 25 | 13, 31 | 4, 6 | Baer subplanes |
| q9_unital | 9 | 28 | 4 | Hermitian unital |
| cap_q9_C4 | 9 | 18 | 4 | local search |
| cap_q27_C4 | 27 | 54 | 4 | Bruen–Fisher type (lies on a sextic, W30-dichotomy) |
| cap_q27_C6 | 27 | 77 | 6 | subfield completion (wave-31 directions) |

The prime witnesses sit at the centre of the window: s/p ∈ [1.9, 3.0]. Exception: p = 11, C = 4 has s = 21 < 2p.

## 1. Entropy (a)

### 1.1 Saturation (solid)

**Proposition E1.** Let S be a (1..C)-set in a plane of order n, with s ≥ n+1.

1. For O ∉ S and X uniform on S, the line L = OX satisfies P(L = ℓ) = k_ℓ/s ∈ [1/s, C/s] for every one of the
   n+1 lines through O. Hence H(L) ≥ H_∞(L) ≥ log(s/C), and the deficit satisfies
   log(n+1) − H(L) ≤ log(C(n+1)/s) ≤ log C.
2. For O ∈ S and X uniform on S \ {O}: P(L = ℓ) = (k_ℓ−1)/(s−1) ≤ (C−1)/(s−1).
3. For (X,Y) a uniform ordered pair of distinct points of S, the line XY satisfies
   P = k(k−1)/(s(s−1)) ≤ C(C−1)/(s(s−1)). Hence 2 log n − H_∞(XY) ≤ log(C(C−1)) + O(1/n).
4. In an affine chart, for a direction m ∉ S: π_m(X), with X uniform on S_aff, has full support F_q (blocking)
   and point masses in [1/|S_aff|, C/|S_aff|]. The same holds for π_m(X+X') = π_m X + π_m X', since
   P(π_m(X+X') = c) = Σ_a k(a)k(c−a)/|S_aff|² ≤ C/|S_aff|.
5. Given the line L, X uniform on S∩L has H ≤ log C.

*Proof.* Each item is one line of counting using 1 ≤ k_ℓ ≤ C. ∎

Data (`data/entropy.txt`). The largest pencil deficit over all O ∉ S is 0.23–0.27 at every prime witness,
against the bound log(C(q+1)/s) = 0.69–0.83. The secant H_∞ deficit is 1.07–1.40. The data column prints
2 log C = 2.77–3.58 as reference, which is looser than the bound log(C(C−1)) + O(1/n) proved in E1.3
(2.48–3.40). Structured sets come closer to the bounds: the Baer subplane at q = 25 has secant deficit 3.00
against 2 log C = 3.58 (log 30 = 3.40), and pencil deficit 1.47 for O ∈ S. In other words, sublines make lines heavy.

**Consequence (solid for the variables listed, heuristic as a general principle).** Incidence-derived
variables come in two scales: full (deficit ≤ log C + O(1)) and bounded (≤ C atoms). Neither is the
intermediate regime p^ε ≤ e^H ≤ p^{1−ε} where sum-product and projection theorems in F_p act.

### 1.2 Prime-sensitive entropy inequalities point the wrong way (solid for the tools listed)

* **GGK Theorem 1.1 (F_p entropy power inequality; arXiv:2604.20233v3).** Under the hypotheses log p > k_ε + K_ε and
  k_ε < H(Y) < log p − K_ε,
  H(Y+Y') ≥ H(Y) + 1/2 − ε. (Theorem 1.2 of the paper is Tao's torsion-free inequality, not the F_p EPI.) It fails in F_{3^r} (Y uniform on a subgroup), so it is genuinely prime-sensitive.
  By E1.4, Y = π_m X has deficit ≤ log(C·p/|S_aff|). The theorem therefore applies only when C is large compared
  with e^{K_ε}. Even then it is a *lower* bound on H(π_m(X+X')). The (1..C)-property gives no upper bound on
  that entropy below log p − log C (E1.4), so nothing can be contradicted.
* **GGK Theorem 1.3 (entropy sum-product).** It is valid over every field and needs H_∞ ≤ (2/3) log p − K_1
  (logs base 2 in the paper). By E1,
  every full-scale variable has H_∞ ≥ log p − log C, so the theorem is inapplicable. It is also not
  prime-sensitive.
* **Tao's entropic Freiman theorem (0906.4387) and Ruzsa distance.** In F_p², d(X,X) = H(X−X') − H(X) small
  forces a coset-progression structure. Combined with "≤ C per line", this is exactly W30-sumproduct
  Barrier F in entropy form, and it gives a *lower* bound on d. A NO proof would need the reverse: (1..C)
  ⇒ d small. Data (`data/ruzsa_allcharts.txt`: every chart, for q = 9, 27 and p = 13, 29; `data/entropy.txt`: minimum
  over 300 sampled charts for the other sets, random baselines = 2 sets × 150 sampled charts, so not
  like-for-like with all-chart minima): the prime witnesses have min-over-charts d equal to the random level
  within 0.01–0.19. For example p = 29: 2.231 (all charts) against 2.228 for random; p = 37: 2.460 against
  2.454 (sampled charts). All-chart random minima (review recomputation): q = 27: 2.425–2.429; p = 29:
  2.221–2.226; p = 37: 2.449–2.451 (witness all-chart min 2.457). Structure shows up only at q = 3^r and q = 25:
    * the Baer subplanes reach d = 0 (in a Baer-line chart S_aff is an F_3- or F_5-subgroup);
    * the q = 27 cap-4 set reaches d = 1.914 in exactly one chart, against a random minimum of 2.427. This is
      the mixture of two additive graphs, for which d ≈ ½ log q + O(1) is predicted.
  Even at q = 9 and 27, cap_q9_C4 (1.401 against 1.309..1.447) and cap_q27_C6 (2.181 against 2.163) are at the
  random level. **Refuted** (data): "(1..C) ⇒ small entropic doubling in some chart", at both primes and q = 3^r.
  This duplicates the energy data of W30-sumproduct in entropy form. Not a new route.

**Summary of 1.2 (solid as a classification of the tools read).** Every prime-sensitive entropy statement
available says that sums or products *grow* (Cauchy–Davenport/Vosper type, the EPI, sum-product, entropic
Freiman). A contradiction needs the (1..C)-property to force *non-growth* of some arithmetic combination of
S. E1 shows that cap plus blocking yields no such upper bound, and the data show that witnesses at primes are
random-like on every combination tested.

### 1.3 Shearer/Kahn counting cannot prove nonexistence (solid)

**Proposition E2.** Let 𝒮 be the family of (1..C)-sets, and let S be uniform on 𝒮 (if 𝒮 ≠ ∅). Shearer's
lemma, with the cover of the points by the N lines (each point in n+1 lines), gives
log|𝒮| ≤ (1/(n+1)) Σ_ℓ H(S∩ℓ) ≤ (N/(n+1)) log Σ_{k=1}^{C} binom(n+1,k) ≈ nC log n. Every Shearer-, Kahn- or
Galvin–Tetali-type bound has the form Π (local count)^{weight}, and each local count is ≥ 1 because each
local constraint is satisfiable. So the bound is ≥ 1 and never shows 𝒮 = ∅. Combined with the symmetry lower
bound |𝒮| ≥ |PGL(3,p)|/|Stab(S)| ≈ p^8/|Stab|, a contradiction would need an upper bound below p^8, while
entropy counting gives exp(Θ(p log p)). Moreover, all such bounds use only incidences, so they are
field-agnostic (E3). ∎

Label: solid for the stated line-cover Shearer bound; the class statement ("every Shearer-, Kahn- or
Galvin–Tetali-type bound") is a meta-claim and is heuristic. Compare W11-alon664 ("every route needs an
entropy bound on N_C").

### 1.4 Incidence-only entropy is field-agnostic (solid but tautological; a restatement)

**Proposition E3.** Consider any inequality between entropies of random variables obtained from (Π, S) by
uniform sampling from incidence-defined sets and incidence-defined maps (points, lines, joins, meets,
equalities, loads), where the inequality is proved from the plane axioms and the (1..C)-property. Such an
inequality holds in PG(2,3^r) and in GTF(27), where (1..4)-sets exist. It therefore cannot prove c ≥ 5, let
alone c → ∞. This is a restatement, not a new result: a theorem proved from the axioms holds in every model. It is the
"field-agnostic" row and the Tarski–Seidenberg row (W19) of BARRIERS_INDEX (rows 15 and 29) in entropy
language. Entropies of the load law alone are additionally limited to the two moment identities (W24,
W30-dichotomy). ∎

### 1.5 Second-order line correlations (data; the untried variant of W30-dichotomy)

Mutual information I(k_ℓ; k_ℓ') between the loads of two distinct lines through a uniform point O
(`data/pairmi.txt`, plug-in estimate, ×q). At primes it is at the random level except cap_q11_C4 with O ∈ S:
0.094 against random 0.065 ± 0.010 (20 random controls, review recomputation; the single control in
`data/pairmi.txt` gives 0.055), about 3σ above and outside all 20 controls. Elsewhere, e.g. p = 37 gives
0.016/0.014 against 0.019/0.014 for O ∈ S / O ∉ S. A single random control per set, as in `data/pairmi.txt`,
has no error bar. It is strongly above random only for the q = 27 cap-4 set
with O ∈ S (0.703 against 0.024) and, weakly, for cap_q9_C4 (0.202 against 0.074). Pencil correlations detect
the additive structure at q = 27, but nothing like it is present at primes. **Data only.**

## 2. Slice rank and polynomial rank (b)

### 2.1 Monotonicity (solid)

**Lemma SR1.** Fix an ambient k-tensor T on P^k over a field F, and for X ⊂ P let ρ(X) be the slice rank (or
partition rank, or the P | (Q,R) flattening rank) of T|_{X^k}. Then X ⊂ Y ⇒ ρ(X) ≤ ρ(Y) (restrict a
decomposition), and ρ(X) ≤ |X|. ∎ (Monotonicity also holds for tensor rank, but ρ(X) ≤ |X| does not: a
k-tensor on X^k can have tensor rank up to |X|^{k−1}. Tensor rank is therefore excluded from SR1 and SR4.)

### 2.2 The diagonal (Croot–Lev–Pach/Tao) form is hereditary (solid)

**Proposition SR2 (solid as a conditional).** Suppose an argument shows |X| ≤ U for every X ⊂ P such that T|_{X^k} is diagonal with
nonzero diagonal (or has partition rank ≥ |X| by Naslund's lemma). Then the hypothesis on X is hereditary, so
the conclusion holds for the whole hereditary class it defines. If the (1..C)-property is used only through
the cap ("no C+1 distinct collinear points"), that class contains every (k,C)-arc, and U ≥ m_C(2,q). Now take
the two conics x² = yz and x² = yz + uz² (u ≠ 0). They meet only in (0:1:0), and every line meets each of them
in ≤ 2 points. Their union is a (2q+1, 4)-arc, and 2q+1 exceeds the lower end 2q + 2.5 − √(6q+2.25) of the
cap-4 moment window (from Σ_ℓ (k_ℓ−1)(C−k_ℓ) ≥ 0; for C ≥ 5 the window starts lower still). So a
diagonal-rank bound U can never be smaller than the sizes that blocking permits. The blocking condition never
enters the slice-rank step (provided diagonality on S is derived from the cap alone), and the whole burden
falls on a size lower bound for (1..C)-sets exceeding
m_C(2,q). Such a bound would be the problem itself as a size statement, and size statements are blocked
(density row of BARRIERS_INDEX). ∎ (The window comparison is trivially satisfied: 2q+1 exceeds the lower end
iff √(6q+2.25) > 1.5.) Without the hypothesis, a fixed-T diagonal class is hereditary but contains only
*subsets* of (1..C)-sets, not necessarily all large arcs; the unconditional form is solid only for
incidence-pattern tensors (first remark below) and heuristic for general polynomial tensors.

Check (`data/twoconics.txt`): the two-conic union has k = 2q+1 and max load ≤ 4 for q = 5..37 (including 9, 25,
27), against cap-4 window lower ends 6.8..61.5.

Two remarks:

* The cap condition is not equational. Collinearity has abundant degenerate solutions: (P,P,Q) is always
  collinear. So no CLP tensor is "diagonal on S *because* of the cap" without also being diagonal on every
  arc. **Solid** for incidence-pattern tensors: a non-diagonal S-tuple with ≤ C distinct points on a line occurs
  in every (1..C)-set with a line of load ≥ 2.
* Degree barrier. With block degree D the CLP bound is ≈ k·binom(D/k+2, 2). Incidence indicators have block
  degree ≥ q−1 (x ↦ [x ∈ ℓ] on AG(2,q)), so the bound is Θ(q²) ≫ Cq. The exact ambient flattening rank of
  T1(P,Q,R) = [P,Q,R collinear] is the rank of the line code: N over Q, (p²+p+2)/2 over F_p (**solid**: the
  columns are line vectors and the all-ones vector, which lies in the F_p-code because Σ_{ℓ∋O} 1_ℓ = 1 + p·e_O),
  and 6^r + 1 over F_3 for q = 3^r. This is prime-sensitive, but it is ≫ s in both cases. (Compare the mod-p code barrier, BARRIERS_INDEX row 35 /
  W26-crossdomain: 1 ∈ C_p.)

### 2.3 Restricted flattening ranks (data) and the tangent lemma (solid)

**Lemma SR3 (tangent lemma).** If every point of S lies on a tangent (a line of load 1), then the line-incidence
matrix A[lines, S] has rank s over every field. *Proof.* A tangent restricted to S is a unit vector. ∎

`data/flatten.txt`: ranks of A[·,S], T1 and T2 = [distinct and collinear], flattened P | (Q,R), over F_2, F_3,
F_char and F_1000003 (a proxy for Q).

* **8 of 9 prime witnesses and every random control: full rank s in all 4 fields, for all three matrices.**
  `flatten.py` skips s > 90, so cap_q37_C6 (s = 110) is not in `data/flatten.txt`; the review recomputed it:
  full rank 110 for T1 and T2 in all four fields (review-verified). This holds even for the witnesses with
  1–6 tangent-free points.
* Deficits occur only at q = 9, 25, 27:
    * T1 on the Baer subplanes has rank 7 over F_3 (q = 9) and 16 over F_5 (q = 25). These are exactly
      (r²+r+2)/2 for PG(2,r), r = √q: the subplane's own code. Consistency check passed.
    * The unital has T1 rank 21/28 over F_2.
    * T2 over F_2: baer_q9 12/13, baer_q25 30/31, unital 27/28.
    * Both cap-4 sets cap_q9_C4 and cap_q27_C4 have T1 rank s−1 over F_2, with a 1-dimensional kernel. The
      kernel is supported on S minus the two points A, B of one special 2-secant. Every 3-secant passes
      through A or B (52 = 2·26 at q = 27), and every other secant meets the support evenly (`data/f2kernel.txt`).
  These are features of the 3^r constructions. The p = 11 cap-4 set has full F_2 rank, so **refuted**:
  "(1..4) ⇒ F_2 deficit".

### 2.4 Monotone separation (solid reformulation; data against the natural tensors)

**Proposition SR4.** A NO proof of the form "blocking ⇒ ρ(S) ≥ t, and cap ⇒ ρ(S) < t", for a fixed ambient T,
is equivalent to: ρ(A) < t ≤ ρ(B) for every (k,C)-arc A and every blocking set B. Since lines are blocking,
this needs ρ(A) < min_ℓ ρ(ℓ) ≤ n+1 for every (k,C)-arc A, including arcs of size ≥ 2q+1 (SR2). ∎ (For
slice, partition and flattening rank; the bound ρ(ℓ) ≤ n+1 uses ρ ≤ |X|, which fails for tensor rank.)

For T1 and T2 the flattening ranks give the opposite inequality: ρ_flat(S) = s ≥ 1.9p > p+1 ≥ ρ_flat(ℓ) on every
prime witness (2.3). Slice rank itself was not computed; it is NP-hard in general, and flattening ranks only
bound it from above. Pencil tensors [P,Q,O collinear] have ρ = 1 on lines through O, so they fail trivially.
Tensors that depend on S (Rédei-type) fall outside SR4; their polynomial content is covered by the W30
Stepanov and Héger–Nagy rows (C ≥ q needed). **Heuristic:** no fixed ambient tensor of rank O(q) separates
(k,C)-arcs of size ≍ q from lines, because arcs of size ≥ 2q are not contained in curves of degree < √(2s)
(this is the data in 2.5).

### 2.5 Hilbert function (data; overlaps W30-dichotomy)

`data/hilbert.txt`: deficit min(s, binom(d+2,2)) − h_S(d) over F_q, for d up to saturation + 2.

* All prime witnesses: 0 at every d. Random sets: 0.
* Baer subplanes: deficit 1 at d = 4 (q = 9) and 3 at d = 6 (q = 25), from the F_r-rational-point
  curves x^r y − x y^r.
* Unital: 1, 3, 6, 3, 1 at d = 4..8 (Hermitian quartic).
* cap_q27_C4: 1, 3, 6, 9, 3, 1 at d = 6..11. It lies on a sextic, i.e. two cubic additive graphs y = x³ + ….
* cap_q9_C4 and cap_q27_C6: 0 everywhere.

So "(1..C) ⇒ special Hilbert function" is **refuted**, even at q = 9 (C = 4) and q = 27 (C = 6). The W30-dichotomy
memo had already found the sextic and the quartic; what is not found in the repo is the check on cap_q9_C4,
cap_q27_C6 and baer_q25, and the side-by-side comparison with flattening ranks.

## 3. What would be needed

A NO proof through this lens needs one of the following. Both are open, and no mechanism for either is known.

* **(N1)** A *non-growth* statement forced by (1..C) for some arithmetic combination of S-coordinates (entropy
  upper bound), to be played against a prime-field growth theorem (GGK Thm 1.1 EPI, Vosper, Tao entropic
  Freiman).
  Data refute it for every combination tested, at primes and at q = 9, 27.
* **(N2)** A tensor whose rank on every (k,C)-arc is below its rank on every line (SR4). For the natural
  collinearity tensors the inequality is reversed on all witnesses.

Both are inverse theorems of the "(1..C) ⇒ structure" type that W30-dichotomy also isolated. The new
information here is that even in characteristic 3, (1..C)-sets with C = 4 (q = 9, 18 points) and C = 6
(q = 27) exist with no structure detectable by entropy, Ruzsa distance, Hilbert function or flattening ranks.
A structure-forcing lemma must therefore be false in char 3 *as well as* proved at primes, or it must detect
something none of these statistics sees.

**ROUTE TO PROOF: no.** Entropy and slice-rank methods either never use blocking (they are hereditary or
counting arguments, E2/SR2) or never use primality (they are incidence-only, E3). The prime-sensitive ones
(F_p EPI, entropic Freiman, p-rank of the line code) point in the growth direction, which random-like witnesses
satisfy. All prime witnesses are at the random level on the statistics computed (one ~3σ pair-MI exception
at p = 11).

## 4. Scripts

| script | what |
|---|---|
| `plane.py` | PG(2,q), q ∈ {p, 9, 25, 27, 49}, copied from the wave-31 BBM memo |
| `sets.py` | loads and verifies the 15 sets |
| `entropy.py` | E1 deficits, Ruzsa distance over up to 300 charts per set, random controls |
| `ruzsa_all.py` | Ruzsa distance over all charts (q = 9, 27 and p = 13, 29) |
| `pairmi.py` | pair-load mutual information (1.5) |
| `hilbert.py` | Hilbert function over F_q (2.5) |
| `flatten.py`, `linalg.py` | flattening ranks of A[·,S], T1, T2 over F_2, F_3, F_char, F_1000003 (2.3) |
| `f2kernel.py` | F_2 kernel of T1 for the q = 9, 27 sets |
| `twoconics.py` | two-conic (2q+1, 4)-arcs against the moment window (SR2) |
| `run_all.sh` | reproduces all of `data/*.txt` outputs |

Literature read: Tao, arXiv:0906.4387 (abstract); Gavalakis–Goh–Kontoyiannis, arXiv:2604.20233v3 (theorem
statements from the source; the v3 revision of Lemmas 3.6 and 4.3 does not affect this memo); De Boeck–Van de Voorde, arXiv:2203.16129 (abstract, dual-code minimum weight for
q = p²; not used beyond context). arXiv searches for "slice rank" with "projective plane" or "blocking", and for
"entropy" with "blocking set", found nothing relevant. The barriers E2, SR2 and SR4 are elementary; not
found in the repo / literature read, and probably folklore in substance. E3 is a restatement of BARRIERS rows
15/29; E2 overlaps W11-alon664; the ambient p-rank remark overlaps the W26-crossdomain mod-p code row (35).

---

## TRIED_LOG entry draft

### W31-entropy-slicerank — Entropy (Shearer/Kahn, saturation, F_p EPI, entropic Ruzsa) and slice-rank / polynomial-rank methods
- **Wave / dir:** wave 31, 2026-12-12_wave31_entropy_slicerank
- **Direction:** NO (barrier analysis + data)
- **Method & exact parameters:**
  - Prop E1 (saturation): pencil, secant and projection variables of a (1..C)-set have deficit ≤ log C + O(1) or ≤ C atoms (solid for items 1–5; the "every incidence-derived variable" dichotomy is heuristic).
  - Prop E2: the line-cover Shearer bound is a product of local counts ≥ 1 (class statement heuristic; cf. W11-alon664).
  - Prop E3: incidence-only entropy inequalities are field-agnostic (restatement of BARRIERS rows 15/29).
  - Tools checked for applicability and direction: GGK arXiv:2604.20233v3 Thm 1.1 (F_p EPI) and Thm 1.3 (sum-product, needs H_∞ ≤ (2/3)log p − K_1); Tao 0906.4387.
  - Lemma SR1: restricted ranks are monotone; ρ(X) ≤ |X| for slice, partition and flattening rank (not tensor rank).
  - Prop SR2: the diagonal/CLP form is hereditary; if diagonality on S comes from the cap alone, the bound covers two-conic (2q+1, 4)-arcs, which lie inside the blocking size window (unconditional only for incidence-pattern tensors).
  - Lemma SR3 (tangent lemma).
  - Prop SR4 (monotone separation).
  - Data on 9 prime witnesses (p = 11..37, C = 4..6), Baer q = 9, 25, unital q = 9, cap-4 sets q = 9 (18 points) and q = 27 (54), cap-6 set q = 27 (77), plus random controls:
    - entropy deficits;
    - Ruzsa distance (all charts for q = 9, 27, p = 13, 29; 300 sampled charts otherwise);
    - pair-load mutual information;
    - Hilbert function to saturation + 2;
    - flattening ranks of A[·,S], T1 = [collinear], T2 = [distinct collinear] over F_2, F_3, F_char, F_1000003;
    - F_2 kernel structure.
  - About 1 CPU-minute in total.
- **Outcome:**
  - SOLID: E1 items 1–5, E2 for the line-cover Shearer bound, E3 (tautological), SR1 (without tensor rank), SR2 as a conditional, SR3, SR4. The ambient T1 flattening rank is N over Q, (p²+p+2)/2 over F_p, 6^r+1 over F_3 at q = 3^r (Θ(q²) or q^{1.63}, ≫ Cq).
  - SOLID: the union of x² = yz and x² = yz + uz² is a (2q+1, 4)-arc, above the cap-4 window lower end 2q + 2.5 − √(6q+2.25). Checked q = 5..37.
  - DATA: every prime witness is at the random level:
    - pencil deficit 0.23–0.27 (bound 0.69–0.83);
    - min-chart Ruzsa d within 0.2 of random;
    - pair MI at the random level except cap_q11_C4, O ∈ S: 0.094 vs random 0.065 ± 0.010 (20 controls), ~3σ above;
    - Hilbert deficits 0;
    - all flattening ranks full (= s) over all 4 fields (p = 37 recomputed in review: full rank 110).
  - DATA: deficits occur only for subfield/additive sets:
    - Baer T1 ranks 7 (F_3) and 16 (F_5) = the subplane's own code rank;
    - unital F_2 rank 21/28; T2 over F_2: baer_q9 12/13, baer_q25 30/31, unital 27/28;
    - cap-4 q = 9, 27 sets have F_2 rank s−1, kernel = S minus a 2-secant pair, all 3-secants through those two points;
    - q = 27 cap-4: d = 1.914 in one chart (random min 2.427), pair MI 0.70 (random 0.02), on a sextic.
  - REFUTED (data): "(1..C) ⇒ small entropic doubling", "(1..C) ⇒ special Hilbert function" and "(1..4) ⇒ F_2 deficit". cap_q9_C4, cap_q27_C6 and p = 11 are counterexamples, so even in char 3 (1..C)-sets can be unstructured.
  - Overlap: the Hilbert-function and energy data duplicate W30-dichotomy and W30-sumproduct in substance.
  - Novelty: not found in the repo / literature read; elementary. E3 restates BARRIERS rows 15/29; E2 overlaps W11-alon664; ambient p-rank overlaps the W26-crossdomain mod-p code row.
- **Why it stopped:** barrier. Entropy and rank arguments either ignore blocking (hereditary or counting) or ignore primality (incidence-only). The prime-sensitive tools (GGK Thm 1.1 F_p EPI, entropic Freiman, p-rank) give growth lower bounds, which random-like witnesses satisfy. ROUTE TO PROOF: no.
- **Untried variants:**
  - Actual slice-rank lower bounds (not flattenings) for T2 on witnesses against lines, via Tao–Sawin LP bounds for free supports.
  - S-dependent tensors (Rédei-type) with partition rank.
  - The F_2-kernel structure of the 3^r cap-4 sets as a characterisation question ("special 2-secant through which all 3-secants pass").
  - Pair MI on symmetry-free witnesses at p ≥ 100.
