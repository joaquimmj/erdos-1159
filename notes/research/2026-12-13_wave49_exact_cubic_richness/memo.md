# Wave 49: exact and high-sensitivity cubic (and quartic) richness on the K7/K8 witnesses, p = 59..193

Status: research memo, reviewed (review.md); NO-GO as a route, GO as a data record (edits R1–R8 applied): among cubics with nontrivial stabiliser in Stab(S), richness matches random orbit unions; the 8/8 → 6/12 fall of the ≥ 0.3p fraction (n = 20) is a flat maximum against a growing threshold; Lemma OB is Corrádi's lemma (known); non-invariant cubics between ~0.2p and the OB bound are unexamined. Klein quartics whole at p = 37 (56/56) and p = 43 (80/80) and exact max 24 at p = 137 confirmed in review.

Data are solid where marked exact. The random-net parts come with stated 95% detection thresholds and are lower bounds only. Lens: the "exact cubic richness at p = 59..193" variant left open by W46-curve-incidence-test, plus quartics at p ≥ 29 and the 32-point quartic at p = 23. This does not duplicate the parallel p = 103 dissection (`2026-12-13_wave49_p103_partial_hesse`); its four G36 witnesses are only used here as extra data.

**Verdict.**
- **What was measured.** For every stored K7/K8 witness at p = 59..193 (26 sets) I computed, with Stab(S) recomputed, the maximum of m*(E) = |S ∩ E| minus the points on F_p-line components. The maximum is taken over every cubic E that is semi-invariant under some nontrivial element of Stab(S).
  - The scan is exact on every eigenspace family of dimension ≤ 4. Larger families use random nets, with 95% detection at 12–82 points (0.2–0.3p at p ≤ 139, about 0.4p for K_r).
  - Controls for each witness: RG (random unions of Stab(S)-orbits with the same orbit-size profile, 2 per witness; these are **not** (1..C)-sets, so they control for symmetry only, not for the load constraint), U (uniform), K (random greedy cap-C), all scanned on the same curve families (for U/K these are the witness's families, which do not stabilise U or K: arbitrary low-dimensional curve families, not a symmetry-matched control).
  - A general-cubic random 7-net scan was also run. It is blind below 0.5–1.5p.
- **Result.** Among cubics with nontrivial stabiliser in Stab(S), witness richness matches random orbit unions (RG); this part is partly tautological, since only such curves were scanned with useful sensitivity. Non-invariant cubics are bounded only by Lemma OB (Corrádi) at 0.46–0.80p (nothing for G216 at p = 97, 139 or torus_3 at p = 127) and are otherwise unexamined between ~0.2p and ~0.5p. The best invariant cubic on a witness equals the RG control maximum within noise (W − max RG ∈ [−27, +9]), with one exception: p = 73, where 90 points lie on a whole Hesse cubic against 30/27 for RG.
- **Trend (DATA + HEURISTIC).** Outside the K_r construction (whole cuspidal cubics by design), the best cubic carries an almost flat 27–45 points from p = 59 to 139. The fraction of witnesses with a cubic carrying ≥ 0.3p points decreases from 8/8 (p ≤ 100) to 6/12 (p = 101..140) across two bands (n = 20; no non-K_r witness above p = 139). This follows from flat absolute maxima (27–45) against a p-proportional threshold. The RG controls follow the same pattern (15/16 → 8/24).
  - The 0.3p threshold crosses the first-moment random level (fm = 26–31) near p ≈ 95, so the decrease is consistent with a flat absolute maximum at the first-moment/RG level.
  - It is not evidence for a structure theorem.
- **Quartics.** At p ≥ 29, two W16 cap-5 sets contain a whole Klein-type quartic: p = 37 (56/77 points) and p = 43 (80/101). In each case the quartic is the unique PSL(2,7)-invariant quartic of Stab(S) (|Stab| = 168). The 32-point quartic at p = 23 is the Stab(S)-invariant quartic (Stab ≅ D4, order 8): 4 of its 6 point orbits of size 8.

ROUTE TO PROOF: no. The 0.3p cubic fraction decreases (8/8 → 6/12 outside the K_r design, two bands, n = 20; flat maximum vs growing threshold) and tracks the random-orbit-union controls. Among curves with nontrivial stabiliser, rich curves come from the stabiliser (whole or partial invariant curves, matched by random orbit unions). A non-invariant cubic is bounded only by Lemma OB (Corrádi's lemma) at s/N + O(√s), and is otherwise unexamined below ~0.5p. Nothing supplies "bounded loads ⇒ curve structure", and forbidding curve structure is NO itself (W46 union lemma).

---

## 1. Statements and methods

Notation: S ⊂ PG(2,p), p prime, s = |S|, G = Stab(S) ≤ PGL(3,p) (= PΓL for p prime). A degree-d curve is a form F up to scalar. m*(E) is the number of points of S on E minus those on F_p-line components of E (a line is a component iff it carries ≥ d+1 zeros of F, by Bezout).

**Lemma 1 (invariant-family reduction; SOLID, elementary).** Suppose the curve E (as a divisor) is fixed by some h ∈ G, h ≠ 1. Then E is fixed by an element g of prime order in ⟨h⟩, and then F∘g = λF for some λ ∈ F_p^*. So the set of curves with nontrivial stabiliser in G is ∪_{g of prime order, up to G-conjugacy} ∪_{λ ∈ F_p^*} P(ker(T_g − λ)), where T_g is the action of g on degree-d forms; only F_p-rational eigenspaces occur. Moreover S ∩ E is a union of ⟨g⟩-orbits, since F(gx) = λF(x). So each eigenspace family V (dimension k) is scanned with one linear condition per ⟨g⟩-orbit of S, weighted by orbit size. Conjugate subgroups give translated families with the same counts, because S is G-invariant; `curves.subgroup_reps` keeps one cyclic subgroup of prime order per conjugacy class.

**Exact accumulation (SOLID).** For k ≤ 4, and for k = 5 when p⁴ ≤ 3·10⁷, every orbit-condition hyperplane is accumulated in an array over P^{k−1}(F_p) (`hyperacc.c`, mode 0). This gives the exact count for every member of the family.
- Brute-force check against all of P^{k−1} at p = 7, k = 3, 4: `sanity.py`.
- For the top cells, m* is computed in C (line components through two zeros in S) and recomputed in Python with the full Bezout test over all lines (`curves.Plane.describe`).
- A dynamic threshold (current best m* − 2) makes the maximum exact while skipping cells that cannot beat it.

**Random nets (sensitivity stated).** For k ≥ 5 (≥ 6 at small p), each trial fixes k − 3 random orbit conditions of full rank and accumulates the remaining conditions as lines in the net's P². This is exact inside the net. A curve whose conditions include K of the n orbits is found in one trial with probability about C(K, k−3)/C(n, k−3). The 95% threshold `k95` (in orbits, converted to points via the median orbit size) is reported, with up to 10⁴ trials per family. The general family (all cubics, k = 10) uses 7-point nets on single points.

**Lemma B (net skipping; SOLID).** If all members of a net share more than d² points of S, they share a component (Bezout), so every member is reducible. Such nets are skipped; no absolutely irreducible curve is lost.

**Lemma OB (orbit–Bezout bound; SOLID, CLASSICAL: Corrádi's lemma (K. Corrádi 1969; e.g. Jukna, *Extremal Combinatorics*, Lemma 2.1) applied to the N Stab(S)-translates of E, which are m-subsets of S with pairwise intersections ≤ d²).** Let E be absolutely irreducible of degree d, H = Stab_G(E), N = [G : H], and m = |S ∩ E|. Then
  m² ≤ s·m/N + d²·s·(N−1)/N, so m ≤ s/(2N) + √(s²/(4N²) + d² s (N−1)/N) ≤ s/N + d√s.
Proof: the N translates gE are distinct irreducible curves, so two of them meet in ≤ d² points. Let r(x) be the number of translates through x. Then Σ_x r = Nm and Σ_x r(r−1) ≤ N(N−1)d². Cauchy–Schwarz gives (Nm)² ≤ s Σ r² ≤ s(Nm + N(N−1)d²).
Consequences:
- A rich curve (m ≥ δp, s ≤ Cp) on a G-invariant set has index [G : Stab_G(E)] ≤ C/δ + o(1) as p → ∞. So asymptotically, rich curves on highly symmetric sets are nearly invariant.
- At p ≤ 193, d√s ≈ 0.5p, so the bound certifies only 0.46–0.8p (§4).

**Cost of exact general-cubic certification at 0.2p (estimate; why it was not done).** Certifying "no absolutely irreducible cubic has ≥ m points" by pigeonhole needs some part of a g-partition to contain 7 points of E. With m ≈ 0.2p and s ≈ 3p, this costs about g·C(s/g, 7)·s·p ≈ 10¹⁴–10¹⁵ operations at p ≈ 100 (C(150,7) ≈ 2·10¹⁰ nets of cost 3·10⁴). Random 7-nets with 10⁵–10⁶ trials only reach about 0.5p, because the detection probability is (m/s)⁷. So for cubics with trivial stabiliser only Lemma OB and the sampled lower bounds are available. Note that the random first-moment level for cubics is itself 0.17–0.44p in this range (fm = 26–34).

## 2. Cubic data (`out/summary.txt`, `out/main3.jsonl`)

Columns:
- W: the witness's best invariant cubic, as max m*. In brackets, the max over the exact families only.
- RG: two random Stab-orbit unions with the same orbit-size profile, same group.
- U, K: uniform and random-greedy cap-C sets of the same size, scanned on the witness's exact families only. "<" means nothing ≥ ⌈0.2p⌉.
- gen: random 7-net scan over all cubics (lower bound only; its 95% threshold is 0.5–1.5p).
- fm: the first-moment prediction for a uniform random s-set (heuristic).

| set | p | s | \|G\| | W inv | best W curve: m*/\|E(F_p)\|, family | RG (symmetry-only control, not (1..C)-sets) | U / K (witness's exact fam.; not symmetry-matched) | W / U / K gen | fm |
|---|---|---|---|---|---|---|---|---|---|
| p59 K7 (A5) | 59 | 195 | 60 | 27 (27) | 27/57 smooth, order-2 family dim 6 | 27/27 | 14 / 14 | 27/24/23 | 26 |
| p71 K7 (PSL(2,7)) | 71 | 189 | 168 | 27 (27) | 27/84 smooth | 25/23 | <15 / <15 | 27/22/23 | 25 |
| p71 C7 icosa (W47) | 71 | 147 | 60 | 27 (27) | 27/78 smooth | 27/27 | <15 / <15 | 23/20/21 | 23 |
| p73 K7 (G36) | 73 | 252 | 36 | **90** (90) | 90/90, whole Hesse cubic | 30/27 | 16 / 16 | 90/24/23 | 27 |
| p83 K7 | 83 | 304 | 57 | 27 (27) | 27/96, order-3 family dim 4 exact | 27/24 | <17 / – | 25/24/– | 29 |
| p89 K7 (A5) | 89 | 285 | 60 | 33 (33) | 33/102 | 27/36 | <18 / <18 | 25/25/23 | 28 |
| p97 K7 (G216) | 97 | 237 | 216 | 39 (39) | 39/93 | 39/39 | <20 / <20 | 39/22/22 | 26 |
| p97 K7 G36 (W49) | 97 | 303 | 36 | 45 (45) | 45/108 | 28/36 | <20 / <20 | 24/23/24 | 28 |
| p101 K7 (A5) | 101 | 327 | 60 | 33 (33) | 33/99 | 33/33 | <21 / <21 | 27/25/24 | 29 |
| p103 K7 (G36) | 103 | 315 | 36 | **45** (45) | 45/117 (Hesse t = 84, 72; partial) | 39/27 | <21 / <21 | 24/25/24 | 28 |
| p103 K7 G36 (W49) | 103 | 315 | 36 | 33 (33) | 33/108 | 33/33 | <21 / <21 | 25/26/23 | 28 |
| p107 K7 (Singer, 381) | 107 | 381 | 381 | 27 (27) | 27/123, all families exact | 27/30 | <22 / – | 25/25/– | 30 |
| p109 K7 | 109 | 399 | 63 | 30 (30) | 30/126, all families exact | 27/27 | <22 / – | 25/25/– | 30 |
| p113 K7 (PSL(2,7)) | 113 | 381 | 168 | 30 (30) | 30/126 | 33/33 | <23 / – | 26/24/– | 30 |
| p127 K7 torus_3 (W22) | 127 | 390 | 54 | 39 (39) | 39/129 | 36/45 | <26 / <26 | <26 | 29 |
| p127 K8 G36 (W49) | 127 | 465 | 36 | 39 (39) | 39/144 | 39/33 | <26 / <26 | <26 | 31 |
| p131 K7 torus_5 (W22) | 131 | 468 | 150 | 33 (33) | 33/138 | 39/33 | <27 / – | <27 | 31 |
| p137 K7 (order 219) | 137 | 438 | 219 | **24** (all families exact; recorded as "< 28" by the run's threshold, exact max 24 = 0.175p from the review) | 24/\|E\| = 132–156 (review) | <28/<28 | <28 / – | <28 | 30 |
| p139 K7 (G216) | 139 | 453 | 216 | 36 (36) | 36/156 | **63**/37 | <28 / – | <28 | 30 |
| p139 K8 G36 (W49) | 139 | 513 | 36 | 45 (45) | 45/144 | 36/36 | <28 / <28 | <28 | 32 |
| p151..193 K8 kr:3 (6 sets) | 151–193 | 4p−2 | p−1 | **p** | p/(p+1), cuspidal y z² = c x³ (1 singular point) | p or p+1 | <0.2p | p at 151, 167, 181, 193 | 33–34 |
| anneal p151 C9 (no symmetry) | 151 | 644 | 1 | – | – | – | – | <31 | 34 |

Remarks (SOLID, by evaluation):
- **p = 73 and p = 103** are reproduced exactly: 90/90 on the Hesse cubic t = 13 and 45/117 on t = 84, 72. The p = 103 value is now an exact maximum over all order-3-invariant cubics (dim-4 exact family), not a sampled value.
- **p = 137** is certified: every cubic with nontrivial stabiliser in Stab(S) (order 219, all eigenspace families of dimension ≤ 4) carries < 28 = 0.2p points of S; the review's independent exact scan gives the maximum **24 = 0.175p** (|E| = 132–156). The p137 row of `out/summary.txt` ("0 (0) … 0/0 on |E(F_p)|=0, ord 73, dim 1 single") is a threshold artefact (it shows the empty norm cubic of the order-73 family) and should be read as maximum 24. p = 107 (order 381) and p = 109 (order 63) are also fully exact: maxima 27 = 0.25p and 30 = 0.28p. p = 109 (30) and p = 137 (24) were reproduced in review; p = 107 (27) was not independently reproduced (the review's stabiliser search stopped for time).
- **K_r (kr:3).** Every generic orbit of K_3 = ⟨diag(g, g³, 1)⟩ is the set of smooth affine points of a cuspidal cubic y z² = c x³. So any K_3-invariant set, RG included, has p points on a cubic, and the RG match is automatic. The K_r design is "4 whole cubics by construction" (W33-synthesis, W46).
- **RG richness.** Random Stab-orbit unions (not (1..C)-sets; a symmetry-only control) are curve-rich at the same level as the witnesses. RG reached 63 at p = 139 (G216: 0.45p, from whole Hesse-member orbits), above the witness's 36.

## 3. Trend: fraction of witnesses with a cubic carrying ≥ 0.3p (≥ 0.2p)

Best of the invariant and general scans (`summarise.py`):

| class | p = 59–100 | p = 101–140 | p = 141–200 |
|---|---|---|---|
| witnesses W | 8/8 (8/8) | 6/12 (11/12) | 6/6 (6/6), all K_r by construction |
| RG controls (2 per witness) | 15/16 (16/16) | 8/24 (22/24) | 12/12 (K_r orbits) |
| U controls | 3/8 (8/8) | 0/12 (6/12) | 0/6 (0/6) |
| K controls | 3/7 (7/7) | 0/6 (3/6) | – |

Reading (HEURISTIC + DATA):
1. **Outside the K_r design the fraction at 0.3p decreases** from 8/8 to 6/12 across two bands (n = 20; no non-K_r witness above p = 139). The absolute maximum is flat: 27–45 points for p = 59..139, with median 33, except p = 73 (90). So m/p goes from about 0.46 to 0.26, and to 0.175 at p = 137 (exact max 24). The decrease is a flat-maximum-versus-growing-threshold effect.
2. **The decline tracks the controls, not structure.**
   - RG falls the same way (15/16 → 8/24).
   - U/K fall faster, because they lack the orbit chunking; their general-scan values stay at the random level 22–27. (The U/K rows of the fraction table mix the general scan with scans on the witness's families, which are not symmetry-matched for U/K.)
   - The threshold 0.3p meets the uniform first-moment level fm ≈ 28–30 near p ≈ 95, so a falling fraction is what pure randomness predicts.
3. **W − max(RG) per witness:** 0, +2, 0, **+60** (p = 73), 0, −3, 0, +9, 0, +6, 0, −3, +3, −3, −6, 0, −6, 0, −27, +9. The only outlier in favour of structure is the whole Hesse cubic at p = 73. The +6/+9 at p = 103 and the G36 sets are the 9-flex-plus-two-orbit pieces analysed in the parallel p = 103 memo (a birthday coincidence there, P ≈ 0.30).
4. **Verdict on the requested statistic.** It decreases from 8/8 to 6/12 across the two bands, consistent with a flat absolute maximum at the first-moment/RG level. That is compatible with randomness modulo the stabiliser (for curves with nontrivial stabiliser). It is not evidence for a structure theorem.

## 4. Certified upper bounds for all absolutely irreducible cubics (Lemmas 1 + OB (Corrádi); SOLID, weak)

Let R be the set of primes ℓ for which some ℓ-element eigenspace family was only randomly scanned. A curve that escapes the exact families has a stabiliser whose order involves only primes in R, so its orbit has N ≥ |G|/|G|_R members, and Lemma OB applies. The certified maximum m*/p over all absolutely irreducible cubics is:
- 0.46 at p = 137, 0.54 at p = 107, 0.57 at p = 109, 0.51 at p = 131;
- 0.58–0.80 for the other A5, PSL(2,7) and G36 sets;
- none for G216 at p = 97, 139 and for torus_3 at p = 127, where 2- and 3-families are both random.

Notes: in `out/summary.txt` the p73 value (90) and the K_r rows are attained exact values, not OB bounds. The p193 row's "max over exact families < 39" coexists with the 193-point cuspidal cubic, which was found in a random (not exact) family.

These are the first certified bounds of this kind at p ≥ 59 found in the repo (W46 had only sampled values, blind below about 0.6p). They are far from 0.2p: the d√s term of Lemma OB dominates at these sizes. Full table: `out/summary.txt`.

## 5. Quartics (`out/quart.jsonl`, `out/klein_check.txt`)

**W16 cap-5 sets, p = 29..43** (general quartics by random 12-point nets, 95% detection 35–48 points; invariant families; U and K controls):

| set | p | s | \|G\| | W best quartic (m*/\|E(F_p)\|) | U / K gen | U / K invariant families |
|---|---|---|---|---|---|---|
| PG2_29 s78 | 29 | 78 | 13 | 27 (gen) | 26 / – | – |
| PG2_31 s75 | 31 | 75 | 36 | 28/54 | 25 / 26 | 13 / 16 |
| PG2_31 s77 | 31 | 77 | 24 | 32/56 | 26 / 26 | 14 / 14 |
| PG2_37 s77 | 37 | 77 | 168 | **56/56: whole invariant (Klein-type) quartic** | 25 / 25 | 14 / 16 |
| PG2_37 s93 | 37 | 93 | 216 | 31/67 | 26 / – | 16 / – |
| p41 K5 | 41 | 99 | 48 | 32/56 | 25 / – | 15 / – |
| PG2_43 s101 (klein) | 43 | 101 | 168 | **80/80: whole Klein quartic** | 26–28 | 14 / 14 |

`klein_check.py` (SOLID):
- At p = 37 and p = 43, Stab(S) ≅ PSL(2,7) (orders 1, 2²¹, 3⁵⁶, 4⁴², 7⁴⁸) has exactly one semi-invariant quartic and no semi-invariant cubic.
- At p = 43 that quartic has 80 = |K(F_43)| points, where K is the standard x³y + y³z + z³x. All 80 points lie in S (80 of 101). The Hasse–Weil maximum for genus 3 is 83.
- At p = 37 the invariant quartic has 56 points, against 38 for the standard model, so it is a different F_37-form (twist). S contains all 56 (56 of 77). The 38 = p + 1 for the standard model is expected (37 ≡ 2 mod 7, so Frobenius permutes the three factors of Jac ~ E³), and the twist count 56 = 38 + 3·6 matches 4·37 = 6² + 7·4².
- Geometrically both are the Klein quartic, the unique PSL(2,7)-invariant plane quartic (classical, Klein 1878; not re-proved here).
- At p = 71 the PSL(2,7)-invariant quartic (24 points) misses S entirely. At p = 59 the A5-invariant quartic is the double invariant conic (60 singular points), also missing S.

So two cap-5 sets contain an entire smooth quartic: 73% and 79% of S on one curve. These are the quartic analogue of the p = 73 Hesse cubic. The union lemma of W46 already explains why this is compatible with bounded loads (a quartic adds ≤ 4 to every line).

**K7/K8 witnesses, invariant quartics** (exact for dims ≤ 4, else random nets with weak k95 up to about 0.8p; m* here includes reducible quartics such as cubic + line):
- The best values are 33–52 for p = 59..139, against RG 39–52 where run (p ≤ 103).
- The best is 89 at p = 73: the Hesse cubic plus a line.
- The best is p at K_r: the cuspidal cubic plus a line.
- For quartics the 0.3p threshold lies below the first-moment level (fm 33–45), so the quartic fraction (25/26 witnesses ≥ 0.3p) says nothing beyond "random level".

## 6. The 32-point quartic at p = 23 (W16 s53) (`quartic23.py`, `out/quartic23.txt`; SOLID)

- Found by 4·10⁵ random 12-point nets (k95 = 24); it is the unique curve with m* ≥ 26:
  F = x⁴ + 2x³y + 17x²y² + 16xy³ + 22y⁴ + z²(18x² + 18xy + 20y²) + z⁴.
  It has m* = 32, |E(F_23)| = 48, no F_23-singular point, and no line component.
- Stab(S) has order 8, with element orders 1, 2⁵, 4², i.e. D4. **F is semi-invariant under all 8 elements.** S ∩ E is exactly 4 Stab-orbits of size 8, out of the 6 orbits making up E(F_23). The Stab(S)-orbits on S have sizes 1, 2, 2, 4, 4, 8⁵.
- In these coordinates the central involution is z ↦ −z, so F = z⁴ + B(x,y)z² + A(x,y). The quotient by it is the genus-1 curve v² = D(x,y), with D = B² − 4A = 21x⁴ + 19x³y + 10x²y² + 12xy³ + 13y⁴. D has no root on P¹(F_23) and is not a square, and the quotient has 32 points.
  - The 48 points of E lie over 16 base points (x:y): 8 fibres of size 2 and 8 of size 4.
  - S ∩ E lies over 12 of them: 4 full fibres of size 4 (16 points), 4 full fibres of size 2 (8 points) and 2-point halves of 4 further size-4 fibres (8 points), 32 in all.
- **Irreducibility.** m* = 32 exceeds 2 × (exact conic max 12) and cubic max 19 + 0, so F is not a product of F_p-conics or cubic × line. A conjugate pair of F_{p²}-conics has ≤ 4 rational points. So F is absolutely irreducible. (Smoothness over F̄_p was not checked; the genus is ≤ 3.)

So the "32-point quartic" is again a group-invariant partial cover (2/3 of the invariant curve), exactly like the p = 103 Hesse pieces. It is not a new mechanism.

## 7. Characteristic-3 calibration, q = 9 and 27 (`gfq_calib.py`, own GF(3^r) code; `out/gfq_calib.log`)

The same invariant-family scan was run by brute force over F_q-eigenspaces of dimension q^{k−1} ≤ 2·10⁵, against uniform controls (3 each):
- **q = 27, two-graph (54 points, loads 1..4):** cubic 28/28 (whole y z² = x³) against 8–10; quartic 27 (cubic + line) against 4–6.
- **q = 9, Hermitian unital (28 points):** quartic 28/28 (whole Hermitian curve) against 9–12; cubic 12 against 8–9.
- **q = 9, Baer subplane (13 points):** cubic 9, quartic 10, against 6–8.

The scan detects the known YES structures in characteristic 3. At primes the same scan finds only stabiliser-driven richness that matches random orbit unions.

## 8. Assessment

1. **Lens result.** Exact maxima now exist for every cubic family invariant under a nontrivial element of Stab(S) on 20 non-K_r witnesses (random-net parts at about 0.2p sensitivity). Max cubic richness is 27–45 points (flat), except p = 73 (90). Among cubics with nontrivial stabiliser it equals the random-orbit-union control within noise. Non-invariant cubics between ~0.2p and the OB bound (0.46–0.80p; none for G216 p97/p139 and torus_3 p127) are not examined.
2. **Trend.** The ≥ 0.3p fraction decreases from 8/8 to 6/12 across two bands outside K_r (n = 20; no non-K_r witness above p = 139; 0/12 for U at p > 100). This follows from flat absolute maxima (27–45) against a p-proportional threshold, consistent with the first-moment/RG level. It gives no support to a structure theorem.
3. **Lemma OB** (Corrádi's lemma) turns "rich ⇒ nearly invariant" into a quantitative statement for symmetric sets. But NO-witnesses need not be symmetric (the anneal p = 151 C9 set and the window-centre sets of W32 have trivial stabiliser), and for trivial stabilisers Lemma OB is empty.
4. **Whole-curve events.** The Hesse cubic at p = 73, the Klein quartics at p = 37 and 43, and partial covers at p = 23 and 103 are sporadic coincidences of orbit unions. RG reproduces them at a comparable rate (63 points at p = 139). By AGY and the W46 union lemma they neither help nor obstruct a proof.
5. **No proof step.** A proof route would need either "bounded loads force a rich curve" (vacuous / NO-equivalent, W46) or "a rich curve forces a contradiction" (false: union lemma). Neither is advanced.

Not done: the 9-point Cayley–Bacharach "grid" voting (3×3 grids of collinear triples, about T²/p grids, each a pencil scan). A cost estimate (≈ 10¹⁰ operations at p ≈ 100) put it outside the budget; it would target non-invariant group-law-structured cubics, which Lemma OB bounds anyway for symmetric sets.

Novelty: partial repeat of W46-curve-incidence-test (Hesse decompositions, K_r cubics, sampled cubic/quartic scans), W33-synthesis, W21-covers and W31-elliptic-pencil. The following were not found in the repo / literature read:
- the exact invariant-family maxima and certified bounds at p ≥ 59;
- the RG control comparison;
- whole Klein quartics in the p = 37 and 43 cap-5 sets;
- the D4-invariant decomposition of the p = 23 quartic.
The Klein quartic itself and its uniqueness are classical. Lemma OB is Corrádi's lemma (1969), applied in the obvious way; it is not new. The Klein-quartic containment is a natural observation on sets built as Klein-group SAT solutions.

## 9. Files and cost

`scripts/` (run from the directory; the C helper is compiled on first use into `scripts/build/`, deleted after the runs):
- `hyperacc.c`: hyperplane accumulator (exact / random nets, m* filter, Bezout net skip).
- `pgcore.py`: PG(2,p), forms, eigenspaces, stabiliser (frame method, vectorised), wrapper.
- `curves.py`: family scan, m*, Lemma B.
- `witnesses.py`: registry of the witness files used (read-only).
- `run_main.py` → `out/main3.jsonl`, `out/run_main3_*.log` (cubics, controls).
- `run_quartic.py` → `out/quart.jsonl`, `out/run_quart.log`.
- `summarise.py` → `out/summary.txt` (tables, trend, Lemma OB certificates).
- `quartic23.py` → `out/quartic23.txt`, `out/quartic23_best.json`.
- `klein_check.py` → `out/klein_check.txt`.
- `gfq_calib.py` → `out/gfq_calib.log`, `out/gfq_calib.json`.
- `sanity.py` (brute-force check of the accumulator, planted cuspidal cubic at p = 31).

Compute: about 60 CPU-min, at most 2 processes, nice 19 (cubic run about 30, quartic run about 12, tests and debugging about 15, calibration about 2). Outputs total 300 kB.

## 10. TRIED_LOG entry draft

### W49-exact-cubic-richness — Exact / high-sensitivity invariant-cubic richness on the K7/K8 witnesses p = 59..193, quartics p ≥ 29, the p = 23 quartic
- **Wave / dir:** wave 49, `2026-12-13_wave49_exact_cubic_richness/` (memo.md; scripts/hyperacc.c, pgcore.py, curves.py, witnesses.py, run_main.py, run_quartic.py, summarise.py, quartic23.py, klein_check.py, gfq_calib.py, sanity.py; out/main3.jsonl, quart.jsonl, summary.txt, quartic23.txt, klein_check.txt, gfq_calib.log)
- **Direction:** data + lemma (W46 untried variants: exact cubic richness at p ≥ 59, quartics at p ≥ 29, decompose the p = 23 quartic)
- **Method & exact parameters:**
  - Stab(S) recomputed (frame method) for 26 K7/K8 witnesses (sweep p59..139, W22 torus p127/131, kr:3 p151..193, W49 G36 p97..139, W47 icosa p71) and the anneal p151 C9 set.
  - Lemma 1: curves with nontrivial stabiliser = F_p-eigenspaces of prime-order elements (one per conjugacy class of subgroups), scanned with one condition per ⟨g⟩-orbit.
  - Exact hyperplane accumulation over P^{k−1} for k ≤ 4 (k = 5 if p⁴ ≤ 3·10⁷); else random (k−3)-nets, ≤ 10⁴ trials, 95% thresholds reported.
  - m* in C (line components) and re-checked in Python (full Bezout test); nets with > d² common S-points skipped (Lemma B).
  - General cubics: random 7-nets, 5·10⁸ operations per set.
  - Controls: RG (2 random Stab-orbit unions, same orbit-size profile), U (uniform), K (greedy cap-C, p < 150), same families.
  - Quartics: W16 p29..43 (general 12-nets + invariant), invariant quartics on all K7/K8 witnesses (RG at p ≤ 103).
  - q = 9, 27 calibration with own GF(3^r) code.
  - About 60 CPU-min, ≤ 2 processes, nice 19.
- **Outcome:**
  - SOLID: Lemma 1 (exact reduction), Lemma B, Lemma OB = Corrádi's lemma (classical) applied to Stab(S)-translates (m² ≤ sm/N + d²s(N−1)/N for N = orbit size of E under Stab(S); rich curves on symmetric sets are nearly invariant; empty for trivial stabiliser).
  - DATA (exact where stated): best invariant cubic 27–45 points for p = 59..139 (median 33), 90 at p = 73 (whole Hesse), p at K_r (cuspidal, by construction). p = 103's 45/117 is now an exact maximum.
  - Fully exact sets: p = 137 (exact max 24 = 0.175p, reproduced in review), p = 109 (30, reproduced), p = 107 (27, not independently reproduced).
  - Certified bounds over all absolutely irreducible cubics: 0.46p (137) to 0.80p (59); none for G216 and torus_3.
  - W − max(RG) ∈ [−27, +9] except p = 73 (+60).
  - Fraction ≥ 0.3p: W 8/8 (p ≤ 100) → 6/12 (101..140) outside K_r (two bands, n = 20, no non-K_r witness above 139); RG 15/16 → 8/24 (RG are not (1..C)-sets: symmetry-only control); U 3/8 → 0/12. Flat absolute maxima (27–45) against a p-proportional threshold; the 0.3p threshold crosses the first-moment level (fm 26–31) near p ≈ 95.
  - Quartics: W16 p37 s77 and p43 s101 (Stab = PSL(2,7)) contain their unique invariant quartic entirely: 56/77 (twist of Klein, 56 points) and 80/101 (= |Klein(F_43)|). Others at random level (gen 27–32 vs U/K 25–28). K7/K8 invariant quartics 33–52 against RG 39–52.
  - p = 23 s53: the 32-point quartic F = z⁴ + B z² + A is the D4 = Stab(S)-invariant quartic: 4 of its 6 orbits of size 8 (|E(F_23)| = 48), absolutely irreducible, quotient by z ↦ −z the genus-1 curve v² = B² − 4A.
  - Char 3: two-graph 28/28 cubic (q = 27) and unital 28/28 quartic (q = 9) against 8–12 random.
  - HEURISTIC: among cubics with nontrivial stabiliser in Stab(S), richness = symmetry + random orbit choice; non-invariant cubics between ~0.2p and the OB bound (0.46–0.80p; none for G216 p97/p139, torus_3 p127) are not examined. ROUTE TO PROOF: no.
- **Why it stopped:** structural. Among curves with nontrivial stabiliser, rich curves are explained by the stabiliser (matched by random orbit unions), the 0.3p fraction decreases as a flat maximum meets a growing threshold, Lemma OB (Corrádi) is empty for asymmetric sets, and forbidding or forcing curve richness is NO-equivalent or vacuous (W46 union lemma). It is the "bounded loads ⇒ intermediate-scale structure" barrier again (W30-dichotomy, W33 S\*).
- **Untried variants:**
  - Exact dim-5/6 families at p ≥ 97 (needs an O(p⁴)-memory or a 2-condition-fixed exact scheme), which would complete the certificates for G216 and torus sets.
  - Cayley–Bacharach 3×3-grid pencils for non-invariant group-law cubics.
  - Random-like LS cap-7 sets at p ≥ 59 (none stored) to test asymmetric witnesses, where Lemma OB gives nothing.
  - Non-invariant cubics with 0.2p–0.5p points on the existing witnesses (exact certification estimated at 10¹⁴–10¹⁵ operations).
  - Degree 5–6 invariant curves.
