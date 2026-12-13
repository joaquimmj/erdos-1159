# Wave 46: curve-incidence test of the T2 step ("bounded loads ⇒ Θ(p) points on an O(1)-degree curve")

Status: research memo, reviewed (review.md); NO-GO as a route. Data solid (exact conic tables, whole-curve decompositions at p = 19, 37, 73 and K_r), but the original claim "only whole invariant cubics" was FALSE: at p = 103 the witness covers 45/117 points of each of two Hesse cubics (a partial cover, outside AGY); the §4 certificates are a trivial corollary of a union lemma (+2 conic, +3 cubic), and H is vacuous asymptotically if the answer is NO. Partial repeat of W33-synthesis, W32-classify-small, W21-covers, W31-elliptic-pencil and W44 §6. Required edits R1–R7 applied.

Lens: the T2 gap of `2026-12-13_wave44_dual_gowers_nonclassical` §6, made concrete. A NO proof along the Gowers/Weil route would need some form of

> **H(C, D, δ).** For p prime and large, every (1..C)-set S ⊂ PG(2,p) meets some curve E of degree ≤ D without line components in ≥ δp points.

(Line components are useless here: a line carries ≤ C points.) This memo measures max_E |S ∩ E| for conics, cubics and quartics on every stored prime witness (p = 11..193). It compares the result with equal-size uniform random sets, random sets with the same cap, the first-moment prediction, and the characteristic-3 YES sets (q = 9, 27, 243).

**Verdict (corrected after review).** On the unstructured witnesses, curve richness sits at the random level (where the scans can see it). The curve-rich witnesses found are group-invariant sets whose orbits lie on invariant cubics. Mostly these are whole curves (4 cuspidal cubics in the K_r family; whole Hesse-pencil members at p = 19, 37, 73), but at p = 103 the set covers 45 of the 117 points of each of two smooth Hesse cubics (t = 84 and t = 72; 81 of the 315 points of S on the two). That is a partial cover, not containment, so it lies outside what AGY / W25 exclude. The cubic scan at p ≥ 59 cannot rule out cubics carrying fewer than about 0.6p points of S. There is no pre-asymptotic evidence that bounded loads force curve richness; but the hypothesis H below is implied vacuously by NO_C at large p, so finite-p data cannot test it. Forbidding curve richness cannot be a lemma separate from NO itself: for any (1..C)-set T, T ∪ (conic) is a (1..C+2)-set and T ∪ (cuspidal cubic) a (1..C+3)-set (§4). The T2-type route has no input.

ROUTE TO PROOF: no. Forbidding Θ(p) curve incidence under bounded loads is equivalent to NO up to C → C+3 (union lemma); H is vacuous asymptotically; and the p = 103 witness (45/117 points on each of two Hesse cubics, not contained) sits exactly in the containment-vs-proportion gap that AGY does not cover.

---

## 1. Method (solid, with the implementation caveats stated)

Notation: N_d = (d+1)(d+2)/2, k_d = N_d − 2 (4 for conics, 8 for cubics, 13 for quartics). Also m*(E) = #(S ∩ E) minus the points of S on line components of E; a line component is detected through pairs of S-points of E plus d − 1 further test points on the line.

**Pencil scan.** Fix k_d points of S. If they impose independent conditions on degree-d forms, the curves through them form a pencil {t f − g}. Every other point P of S lies on exactly one member, the one with parameter t = g(P)/f(P), or on all members (a base point). So one O(|S|) pass gives |S ∩ E| for all q + 1 members E. Implementation: `scripts/curvemax.c`, table arithmetic over any GF(q) given by add/mul tables.

**Lemma 1 (completeness / certification; solid).**
(a) Let E be an (absolutely) irreducible conic with |S ∩ E| ≥ 3g + 1, and split S into g parts. Then some part contains 4 points of E. No three of them are collinear, so they impose independent conditions on conics, and the pencil through them contains E. A scan of every 4-subset inside every part ("pig g" mode) therefore finds every irreducible conic with ≥ 3g + 1 points of S. Its maximum is exact whenever the maximum found is ≥ 3g + 1. Otherwise the scan certifies that no irreducible conic has ≥ 3g + 1 points of S.
(b) The same holds for absolutely irreducible cubics with 8g + 1 points: 8 points of an absolutely irreducible cubic impose independent conditions, since ≤ 3 lie on a line and ≤ 6 on a conic (read over F̄_p; an F_p-irreducible but geometrically reducible cubic has ≤ 1 rational point, so this is harmless). The cost is prohibitive, so (b) is used only through the exact all-8-subsets scan at s ≤ 30.
(c) The exhaustive mode (all k_d-subsets) is exact for every curve whose S-points contain k_d independent points. For conics this means every irreducible conic with ≥ 4 points of S. Caveat (Cayley–Bacharach): 13 points of an irreducible quartic need not impose independent conditions on quartics (12 of them can be a complete intersection with a cubic); such subsets are skipped, so the quartic `[det95]` thresholds are slightly optimistic.

For random k_d-subsets (T samples), a curve with m points of S is missed with probability (1 − C(m,k)/C(s,k))^T. The column `[det95]` below gives the smallest m that is found with probability ≥ 95%. This is a proper detection threshold, not a bound.

**Lemma 2 (trivial floor; solid).** Every s-set contains a degree-d curve with ≥ k_d + ⌈(s − k_d)/(q + 1)⌉ of its points: pigeonhole on one pencil.

**First-moment prediction (heuristic).** For a uniform random s-set, with ρ = s/(q² + q + 1), the predicted richest degree-d curve has about m_fm points, where m_fm is the least m with q^{N_d − 1}·P(Bin(q + 1, ρ) ≥ m) < 1. At s ≍ Cq this gives m_fm ≍ (N_d − 1) log q / log log q, which is o(q). The data below calibrate it: uniform controls land within ±3 of m_fm for conics and below it for cubics at large q, because those runs are sampled.

**Sanity checks** (`scripts/sanity.py`, not logged to file; numbers from the run):
- A conic planted in a random 60-set at p = 31 is found exactly (32 = p + 1).
- A planted cuspidal cubic is found (32).
- The q = 27 two-graph cubic y z² = x³ is found (28 points).
- The q = 9 Hermitian quartic is found (28 points).

## 2. Data: prime witnesses vs controls (`out/summary.txt`, `out/main.jsonl`)

Columns:
- W: witness value of max m*.
- U: uniform random set of the same size. The value is the max over 2 controls for p ≤ 13 and over 1 control otherwise.
- K: random greedy set with the witness's cap C, same size. "–" means the greedy fill stopped below s.
- fm: the first-moment prediction.
- Conic entries are exact (Lemma 1), or "(<c)" when the scan certifies that no irreducible conic has ≥ c points.
- Cubic entries are exact for s ≤ 30. Elsewhere they are sampled, with the detection threshold in brackets. Quartic entries are sampled, p ≤ 23 only.

| set | p | s | C | conic W | U | K | fm | cubic W | U | K | fm | quartic W | U | K |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| q11_cap4 | 11 | 21 | 4 | 8 ex | 9 | 8 | 10 | 12 ex | 13 | 13 | 12 | 16 [13] | 17 | 17 |
| q13_cap5 | 13 | 29 | 5 | 8 ex | 10 | 10 | 11 | 14 ex | 15 | 14 | 14 | 19 [16] | 19 | 19 |
| W16 p11 s21 | 11 | 21 | 5 | 6 ex | 9 | 8 | 10 | 12 ex | 12 | 13 | 12 | 16 | 16 | 16 |
| W16 p11 s33 | 11 | 33 | 5 | 9 ex | 10 | 10 | 11 | 15 [10] | 15 | 15 | 12 | 20 | 20 | 21 |
| W16 p13 s21 (Hesse class) | 13 | 21 | 5 | 6 ex | 8 | 8 | 10 | 12 ex | 13 | 12 | 13 | 16 | 17 | 17 |
| W16 p13 s30 | 13 | 30 | 5 | 9 ex | 10 | 9 | 11 | 14 ex | 15 | 15 | 14 | 20 | 19 | 20 |
| W16 p13 s45 | 13 | 45 | 5 | 12 ex | 11 | – | 12 | 17 [13] | 18 | – | 14 | 24 | 24 | – |
| W16 p17 s33/43/53 | 17 | | 5 | 10 / 10 / 12 ex | 10/11/12 | 10/11/– | 11–13 | 14/17/18 | 15/17/18 | 15/18/– | 15–17 | 22/22/25 | 20/22/24 | 20/22/– |
| W16 p19 s33 | 19 | 33 | 5 | 8 ex | 10 | 9 | 11 | **18** [10] | 14 | 15 | 15 | 23 | 20 | 19 |
| W16 p19 s45/56 | 19 | | 5 | 12/13 ex | 11/12 | 11/– | 12/14 | 18/20 | 17/18 | 17/– | 17/18 | 24/24 | 23/24 | 23/– |
| W16 p23 s53 | 23 | 53 | 5 | 12 ex | 12 | 12 | 13 | 19 [14] | 18 | 18 | 18 | **32** [27] | 23 | 24 |
| W16 p23 s61 | 23 | 61 | 5 | 16 ex | 13 | 13 | 14 | 19 | 19 | 19 | 18 | 26 [31] | 24 | 25 |
| W16 p23 s69 | 23 | 69 | 5 | 12 ex | 13 | – | 14 | 21 | 20 | – | 19 | 26 [34] | 25 | – |
| W16 p29 s78 | 29 | 78 | 5 | 13 ex | 13 | – | 15 | 19 [20] | 20 | – | 20 | | | |
| W16 p31 s75 / s77 | 31 | | 5 | 14 / 16 ex | 13/14 | 14/13 | 14 | 21/21 [20] | 20/20 | 20/22 | 20 | | | |
| W16 p37 s77 | 37 | 77 | 5 | 12 ex | 13 | 14 | 14 | 21 [20] | 20 | 19 | 20 | | | |
| W16 p37 s93 | 37 | 93 | 5 | 12 ex | 14 | – | 15 | **27** [24] | 20 | – | 21 | | | |
| W16 p43 s101 | 43 | 101 | 5 | 14 ex | 14 | – | 15 | 21 [26] | 21 | – | 21 | | | |
| p41 K5 (tetra) | 41 | 99 | 5 | 14 ex | 14 | – | 15 | 23 [25] | 20 | – | 21 | | | |
| p59 K7 (A5) | 59 | 195 | 7 | 20 ex | 18 | 17 | 19 | 25 [50] | 24 | 23 | 26 | | | |
| p71 K7 | 71 | 189 | 7 | 16 ex | 16 | 17 | 18 | 27 [49] | 24 | 22 | 25 | | | |
| p73 K7 | 73 | 252 | 7 | 20 ex | 19 | 19 | 20 | **90** [66] | 24 | 26 | 27 | | | |
| p83 K7 | 83 | 304 | 7 | 17 (<25) | 20 | – | 21 | 27 [81] | 24 | – | 29 | | | |
| p89 K7 | 89 | 285 | 7 | 24 ex | 19 | 18 | 20 | 24 [75] | 24 | 24 | 28 | | | |
| p97 K7 | 97 | 237 | 7 | 16 (<19) | 17 | 16 | 18 | 28 [62] | 22 | 23 | 26 | | | |
| p101 K7 | 101 | 327 | 7 | 24 (<28) | 19 | 19 | 20 | 25 [87] | 24 | 24 | 29 | | | |
| p103 K7 | 103 | 315 | 7 | 18 (<28) | 19 | 19 | 20 | **≥ 45** (Hesse t = 84, 72; sampled scan reported 24 [84]) | 24 | 24 | 28 | | | |
| p107 K7 | 107 | 381 | 7 | 17 (<34) | 20 | – | 21 | 24 [103] | 26 | – | 30 | | | |
| p109 K7 (Singer) | 109 | 399 | 7 | 17 (<37) | 21 | – | 22 | 26 [109] | 26 | – | 30 | | | |
| p113 K7 | 113 | 381 | 7 | 24 (<34) | 20 | – | 21 | 24 [103] | 25 | – | 30 | | | |
| p137 K7 | 137 | 438 | 7 | 18 (<43) | 19 | – | 21 | 24 [120] | 25 | – | 30 | | | |
| p139 K7 | 139 | 453 | 7 | 21 (<46) | 20 | – | 21 | ≥ 27 (Hesse t = 136; sampled scan reported 25 [125]) | 24 | – | 30 | | | |
| p151..193 K8 kr:3 | 151–193 | 4p−2 | 8 | 20–24 (<73..<103) | 22–23 | – | 24 | **= p** [171–224] | 26–27 | – | 33–34 | | | |

Sources: `results/q11_cap4.txt`, `results/q13_cap5.txt`, W16 local-search/symmetric-SAT cap-5 sets, sweep p41..139 group-invariant sets, wave-24 K_r census sets. Every witness was re-checked to have line loads in [1, C] (`minload`/`maxload` in `main.jsonl`).

**What the richest curves are** (`out/inspect.txt`, `out/hesse_split.txt`; solid, by direct evaluation):
- **K_r (p = 151..193).** The richest cubic is a cuspidal cubic y z² = c x³ (one rational singular point) with |S ∩ E| = p = |E(F_p)| − 1. This is the construction: 4 orbits of K_3 = ⟨diag(g, g³, 1)⟩, each the set of smooth affine points of such a cubic, plus 2 vertices. It is the prime-field analogue of the char-3 two-graph y = ±x³, and it needs 4 cubics and cap 8 instead of 2 cubics and cap 4.
- **p = 73.** S contains every one of the 90 rational points of the smooth Hesse cubic x³ + y³ + z³ = 13xyz. Here |E(F_73)| = 90; 90 is the largest multiple of 9 that is ≤ 91 (the Hasse–Weil bound), so it is the maximum for a Hesse member with rational 3-torsion. 36% of S lies on one cubic.
- **p = 37, s = 93.** S contains the four whole Hesse members with t ∈ {0, 14, 29, 31} (27 points each, sharing the 9 flexes on xyz = 0): 81 of 93 points.
- **p = 19, s = 33.** S contains two whole Hesse members (18 points each).
- **p = 103 K7 (partial cover; found in review).** The smooth Hesse members t = 84 and t = 72 (|E(F_103)| = 117 each, t³ ≠ 27) each carry 45 points of S: 36 off the triangle xyz = 0 plus the 9 shared flexes. Their union holds 81 of the 315 points of S (26%). This is not a union of whole curves: Θ(p) points (0.44p) on O(1) invariant cubics without containment. `out/hesse_split.txt` already showed "(36, 84), (36, 72)"; its counts exclude points on the triangle xyz = 0.
- **p = 139 K7.** The Hesse member t = 136 carries 27 points of S (18 off the triangle plus 9), above the sampled cubic value 25.
- **p = 23, s = 53.** The 32-point quartic was not decomposed further. p = 23 is small: the quartic floor is 13 + 2 and controls give 23–24.
- **p = 89, 101, 113.** The 24-point conics are small group orbits on an invariant conic (W − controls ≤ 5, about 0.2–0.27p). The ratio falls with p.

**Unstructured witnesses** (all W16 sets except p19 s33 and p37 s93, plus p41, 59, 71, 83, 97, 107..137; p103 and p139 are treated above):
- Conics: W − max(U, K) ∈ [−3, +3], except +5 for the orbit conics at p = 89 and 101 noted above. W ≤ fm + 4 throughout. Max conic / p falls from about 0.7 at p ≤ 23 to 0.13–0.16 at p = 107..193.
- Cubics: W − U ∈ [−2, +6] where the scan is informative, i.e. W below the detection threshold. At p ≥ 59 the sampled cubic scan only detects cubics with ≳ 0.6–0.9p points (bracketed thresholds). It found the 90-point and the p-point cubics; it missed the 45-point Hesse cubics at p = 103 (below its threshold), so the sampled cubic values at p ≥ 59 are lower bounds only, and cubics with fewer than about 0.6p points of S are not ruled out.

## 3. Characteristic 3 calibration (`out/char3.jsonl`)

| set | q | s | loads | conic | cubic | quartic |
|---|---|---|---|---|---|---|
| Baer PG(2,3) | 9 | 13 | 1..4 | 4 | 9 | 13 points lie on 4 concurrent Baer lines (x³y − xy³), i.e. line components only |
| Hermitian unital | 9 | 28 | 1..4 | 7 | 12 | **28 = all** (x⁴ + y⁴ + z⁴) |
| uniform, s = 28 | 9 | 28 | 1..8 | 9 | 14 | 18 |
| two-graph | 27 | 54 | 1..4 | 12 (exact; fm 13) | **28** = q + 1 on y z² = x³ | 29 [28] |
| uniform | 27 | 54 | 0..8 | 11 | 18 | 22 |
| two-graph | 243 | 486 | 1..4 | 12 (<52; fm 19) | **244** = q + 1 on y z² = x³ | – |
| uniform | 243 | 486 | 0..10 | 17 (<52) | 21 | – |

At q = 3^r the YES sets satisfy H(4, 3, 1/2) (two-graph) or H(4, 4, 1) (q = 9 unital). In char 3 the curve y = x³ is additive (Frobenius), and that additivity is what makes 2 cubics block with cap 4. The conic test does not separate anything: the two-graph is conic-random (12 against fm 13 and 19).

## 4. Side remark: whole conics / cubics in (1..C)-sets (trivial corollary of a union lemma)

**Union lemma (trivial).** A conic meets every line in ≤ 2 points and a cuspidal cubic in ≤ 3. So for any (1..C)-set T, T ∪ Q (Q a conic) is a (1..C+2)-set and T ∪ E (E a cuspidal cubic) is a (1..C+3)-set. The stored cap-5 witnesses at p ≤ 43 therefore already give conic-containing (1..7)-sets, and the K7/K8 sweep witnesses extend this to p ≤ 193 at cap 9/10 (checked in review). Consequently "bounded loads forbid Θ(p) points on a curve" is equivalent to NO up to C → C+3, and "not forbidden asymptotically" is equivalent to YES up to +3. The conic version is already stated in W44-dual-gowers-nonclassical §6. The CP-SAT runs below add only the cubic case at cap 7 rather than 8, and the C-values 5–6 at p ≤ 29.

`scripts/conic_sat.py` (CP-SAT, 1 worker, 10 s per model). This is a feasibility search for (1..C)-sets containing a whole irreducible conic yz = x², or a whole cuspidal cubic yz² = x³. Every SAT answer was re-verified by line loads.

- **Conic.** Found at p = 13 (C = 5, |S| = 36); p = 17, 19, 23 (C = 6; 51, 62, 77); p = 29, 31, 37 (C = 7; 98, 106, 137). UNKNOWN at C = 5 for p ≥ 17, at C = 6 for p ≥ 29, and at C ≤ 7 for p = 43.
- **Cuspidal cubic.** Found at p = 13 (C = 5); p = 17, 19, 23, 29 (C = 6); p = 31, 37, 43 (C = 7, |S| = 99, 120, 156). UNKNOWN otherwise. UNKNOWN is not evidence.

So, at every tested prime, a set with all p + 1 points on a conic or cubic, i.e. m/p = 1, satisfies a cap of at most 7; apart from the cubic C = 7 cases this follows from the union lemma. The asymptotic question (do such sets exist with C fixed as p → ∞?) is equivalent to #1159 itself up to +3; no claim is made about it.

## 5. Assessment

1. **H(C, D, δ): no pre-asymptotic evidence that bounded loads force it (heuristic, data-backed; vacuous asymptotically).** Caveat: at large p, H(C, D, δ) is implied vacuously by NO_C (no (1..C)-sets exist), exactly as S\* is in W33-synthesis, so finite-p data cannot falsify it. At p ≤ 193 every witness has conic max ≥ 0.11p, so the data are consistent with H for δ ≤ 0.1; the evidence against H is only the trend (witness ≈ random control, ratio decreasing).
   - Witnesses produced without a curve-preserving symmetry have curve maxima indistinguishable from uniform and capped random sets of the same size: conics exact for every witness with p ≤ 89 except p = 83, with certified bounds or exact values above that; cubics and quartics in the range where the scans can see them.
   - Their curve maxima follow the first-moment o(p) law. The conic max is 16–24 for p = 59..193 while p triples.
   - This is the same "witnesses look random" verdict as W31-ultra-approx, W32-classify-small (conic richness), W21-covers (rich conics) and W34-c7, now extended to cubics, quartics and p ≤ 193.
2. **Where H holds visibly, it holds by group invariance.** K_r, the char-3 two-graph and the Hesse-invariant sets at p = 19, 37, 73 are unions of boundedly many whole curves plus O(1) points; for prime fields that class is excluded for large p by AGY Thm 3.1 / W25 (K_r barrier) / W38-chebotarev-closure. But the p = 103 witness is a partial cover (45/117 points on each of two Hesse cubics), which AGY does not exclude: it shows that witnesses can put Θ(p) points on O(1) invariant cubics without being covered by them. This is the containment-vs-proportion gap identified in W44 §6.
3. **The logical position of T2 does not improve.** Combining §2 with §4:
   - There is no pre-asymptotic evidence that bounded loads force Θ(p) on a curve (random-level unstructured witnesses), and the forcing statement H is vacuous at large p if the answer is NO.
   - Forbidding it cannot be a separate lemma: by the union lemma (§4) it is equivalent to NO up to C → C+3.
   - A Weil-degeneracy argument therefore cannot rely on either "S ∩ E_ψ = o(p)" or "S ∩ E_ψ = Θ(p) ⇒ AGY". The first fails on the curve-rich sets. For the second, AGY needs S covered by curves, but the curve-rich witnesses (36% on one cubic at p = 73, 81/93 at p = 37, 81/315 on two partially covered cubics at p = 103) are only partly covered.
   - This is the missing step "bounded loads ⇒ intermediate-scale structure" once more (Barrier F-energy / LF, W30-dichotomy, W33 S\*).
4. **q = 9, 27 sanity.** A NO argument must fail at 3^r. The curve test does separate there (cubic 28/54 and 244/486 against 18 and 21 random), so a "curve-rich ⇒ excluded" step would correctly be blocked at 3^r by the additive structure. But a working NO proof needs the converse at primes, "not curve-rich ⇒ excluded", and nothing here supplies it.

Caveats:
- Cubic scans at p ≥ 59 are blind below about 0.6p (they missed the 45-point Hesse cubics at p = 103 and the 27-point one at p = 139).
- Quartics were scanned only at p ≤ 23.
- The m* line-component test only catches lines with ≥ 2 S-points of the curve. Lines with ≤ 1 such point change m* by ≤ 1 each.
- "Hesse class" etc. are as computed. No PΓL-stabiliser was recomputed here.

Novelty: this partly repeats earlier entries: W33-synthesis (prime witnesses at random level for k ≤ 2, D ≤ 3 coverings; kr:3 cap-8 set = 4 cubics + 2 vertices), W32-classify-small (richest conic and cubic against controls), W21-covers (rich conics and cubics), W31-elliptic-pencil (Hesse members) and W44-dual-gowers-nonclassical §6 (the "not forbidden" point for conics). Not found in the repo / literature read: only the degree-4 scan at p ≤ 23, the exact conic table on all witnesses up to p = 89, and the Hesse decompositions at p = 19, 37, 73 and 103. The §4 certificates are a trivial corollary of the union lemma. Lemma 1 is an elementary pencil/pigeonhole argument and is probably standard. A web/arXiv search in review (AGY 2208.13299, 2211.08523; arXiv 2510.15332) found only containment-type results.

## 6. Files and cost

`scripts/` (build: `gcc -O2 -o scripts/curvemax scripts/curvemax.c`; run from `scripts/`):
- `curvemax.c`: pencil scan (exact / partition / random modes, m*).
- `common.py`: GF(q) tables, controls, wrappers, detection threshold, first moment.
- `run_main.py` → `out/main.jsonl`, `out/run_main.log`.
- `run_char3.py` → `out/char3.jsonl`.
- `summarise.py` → `out/summary.txt`.
- `inspect_rich.py` → `out/inspect.txt`.
- `hesse_split.py` → `out/hesse_split.txt`.
- `conic_sat.py` → `out/conic_sat.txt`.
- `sanity.py`.

Total compute about 26 CPU-min, 1 core, nice 19: main 3.4 + 11, char 3 0.7, inspection 1.5, CP-SAT 4, sanity and tuning about 5.

## 7. TRIED_LOG entry draft

### W46-curve-incidence-test — Curve-incidence test of the T2 step: richest conic/cubic/quartic on all stored prime witnesses vs controls and char 3
- **Wave / dir:** wave 46, `2026-12-13_wave46_curve_incidence_test/` (memo.md, review.md; scripts/curvemax.c, common.py, run_main.py, run_char3.py, summarise.py, inspect_rich.py, hesse_split.py, conic_sat.py, sanity.py; out/main.jsonl, char3.jsonl, summary.txt, inspect.txt, hesse_split.txt, conic_sat.txt)
- **Direction:** data (test of H(C, D, δ): "every (1..C)-set at a prime has ≥ δp points on a curve of degree ≤ D", the input the W44-dual-gowers T2 step needs)
- **Method & exact parameters:**
  - Pencil scan (k_d = N_d − 2 base points from S, one O(s) pass per pencil), in C.
  - Conics: all 4-subsets for C(s,4)·s ≤ 3·10⁸, else a g-part partition scan (Lemma 1: certifies no irreducible conic with ≥ 3g + 1 points).
  - Cubics: all 8-subsets for s ≤ 30, else 5·10⁷/s random pencils (95% detection threshold reported).
  - Quartics: 10⁷/s random pencils, p ≤ 23.
  - m* excludes points on line components.
  - 41 witnesses: q11_cap4, q13_cap5, 20 W16 cap-5 sets p = 11..43, sweep p41 K5 and p59..139 K7, wave-24 K8 kr:3 p = 151..193. Controls: uniform equal size (2 for p ≤ 13, else 1) and random greedy with the same cap (p < 150, when it reaches s). First-moment prediction m_fm.
  - Char 3: q = 9 Baer and Hermitian unital; q = 27, 243 two-graph; with controls.
  - CP-SAT (10 s, 1 worker) existence of (1..C)-sets containing a whole conic / cuspidal cubic, p = 13..43, C = 5..7.
  - About 26 CPU-min.
- **Outcome:**
  - SOLID: Lemma 1 (partition certification; absolutely irreducible curves; Cayley–Bacharach caveat for quartic thresholds), Lemma 2 (pencil floor).
  - TRIVIAL COROLLARY (union lemma: T ∪ conic is (1..C+2), T ∪ cubic is (1..C+3)): (1..C)-sets containing a whole irreducible conic exist at p = 13 (C = 5), 17–23 (C = 6), 29–37 (C = 7); containing a whole cuspidal cubic at p = 13 (5), 17–29 (6), 31–43 (7). Re-verified; only the cubic C = 7 cases are not immediate from stored witnesses.
  - SOLID (evaluation): curve-rich witnesses are group-invariant sets whose orbits lie on invariant cubics:
    - K_r p = 151..193: cuspidal y z² = c x³ with p points of S (prime analogue of the char-3 two-graph, 4 cubics, cap 8);
    - p = 73 K7: S ⊇ all 90 points of the Hesse cubic x³ + y³ + z³ = 13xyz (Hasse max 91);
    - p = 37 s93: S ⊇ 4 whole Hesse members (81/93);
    - p = 19 s33: 2 whole members;
    - p = 103 K7 (found in review): PARTIAL cover, 45 of 117 points on each of the Hesse cubics t = 84, 72 (81/315 on the two), not containment, so outside AGY; p = 139: ≥ 27 on t = 136.
  - DATA: all other witnesses are at random level where the scans can see (cubic scan at p ≥ 59 blind below about 0.6p). Conics: W − max(U, K) ∈ [−3, +5], W ≤ m_fm + 4; conic max 16–24 for p = 59..193 (0.13–0.34p, decreasing). Cubics: W − U ≤ +6 where visible. Quartics (p ≤ 23): W ≤ controls + 2, except one 32-point quartic at p = 23 s53 (not decomposed).
  - Char 3: two-graph cubic 28/54 (q = 27) and 244/486 (q = 243) against 18 and 21 random; unital on the Hermitian quartic (28/28); conics random-level.
  - HEURISTIC: no pre-asymptotic evidence that bounded loads force Θ(p) on a curve; H(C, D, δ) is implied vacuously by NO_C at large p, so finite data cannot test it. Forbidding curve richness is equivalent to NO up to C → C+3. ROUTE TO PROOF: no.
- **Why it stopped:** structural, not numerical: forbidding curve richness is NO itself (union lemma), and forcing it (H) is vacuous at large p. The p = 103 partial Hesse cover sits in the containment-vs-proportion gap AGY does not cover. It is the "bounded loads ⇒ intermediate-scale structure" barrier again (W30-dichotomy, W33 S\*). Partial repeat of W33-synthesis, W32-classify-small, W21-covers, W31-elliptic-pencil and W44 §6.
- **Untried variants:**
  - Exact cubic richness at p ≥ 59: needs a better than C(s,8)-type method, e.g. an information-set decoder on the [s, 10] evaluation code.
  - Quartics at p ≥ 29; curves of degree 5–6 (the two-graph pair y² z⁴ = x⁶ is a sextic).
  - Asymptotic CP-SAT question: smallest C(p) for a (1..C)-set containing a whole conic (is it bounded?), with longer limits and DRAT.
  - Decompose the 32-point quartic at p = 23 s53.
  - Dissect the p = 103 partial Hesse cover (full PΓL stabiliser, orbits on the two cubics, a family for p ≡ 1 mod 3).
  - Curve richness of "random-like" LS sets at p ≥ 59 (none stored; W38-thinning tl.c could generate them).
