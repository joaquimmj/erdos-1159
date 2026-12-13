# Wave 59, track S2-data: which structure do bounded-load blocking sets actually carry?

Status: research memo, reviewed (review.md; required edits in the errata section below); a finite-parameter data note (q ≤ 27, p ≤ 83) with correct elementary lemmas and no asymptotic content; the S2-AI′ "contradiction" is a heuristic comparison. Not a route to proof. Cites AGY (arXiv:2510.15332, DCC 94 (2026) 217).

## Errata after review.md (authoritative where they differ from the text below)

1. **S2-AI′ (summary, §0 row V, §4.4, TRIED_LOG draft).** Replace "relaxed S2-AI′ contradicted / false at p = 23..83" by:
   the finite-p η lower bounds exceed the LP illustration of the chain tolerance. This is not a refutation: no tolerance
   is defined below p1(C, ε) (the Lemma R2 hypotheses fail at every p ≤ 83, cf. Remark W), and R2 does not cover t < j0.
2. **Lemma P application (§1 eq. (1), §3.2 table, Result D).** Restrict to the attainable periods P = e·gcd(d, (q−1)/e),
   e ≤ 2, d ≤ C; P ≤ 2C is a loose superset. The p = 23 entries read about 0.016–0.021; the values 0.0035 / 0.0055 and
   the "factor 1.6" are artifacts of the non-attainable period P = 11.
3. **Scope (summary, Result Σ).** All data are at q ≤ 27 (Lemma S) or p ≤ 83 with e ≤ 2 (Lemma P). Singer subgroups were
   tested only through the generic Lemma S at q ≤ 19. Nothing here concerns subgroups of unbounded order or index, or
   q → ∞; the phrase "includes torus and Singer subgroups of every order and index" is withdrawn.
4. **Provenance of `out/aut_orders.txt` (q = 9).** The stabiliser order of the 18-point q = 9 set is given by
   `review_scripts/stab.py` (C₈); `out/aut_orders.txt` was not regenerated for that set.
5. **q = 27 stabiliser.** Read: C₂ × C₂₆ inside the diagonal torus (one of its three order-26 cyclic subgroups is
   H_{1,3}), rather than "H_{1,3} extended by an involution".
6. **AGY coverage (§3.6).** The AGY coverage of the H_{1,3}/H_{1,7}-invariant witnesses uses the positive-proportion
   form from the *proof* of Thm 3.1, plus ≤ C points per side line; the statement of Thm 3.1 alone does not suffice.

Date: 13 December 2026. TRIED_LOG id: **W59-S2-data**. Scripts in `scripts/` (C programs + Python drivers), raw
output in `out/` (`results.jsonl`, `summary.md`, `sym_vs_size.jsonl`, `witness_groups.txt`, `ls_log.txt`), generated
sets in `data/ls/`, `data/ls_extra/`, controls in `data/ctrl/`, GF(q) tables `data/T*.in` (regenerate with
`scripts/tables.py`). Build: `gcc -O2 -o X X.c` for X in sigma, sigma2, pencil, conic, subplane, ls (in `scripts/`);
run `python3 scripts/run_all.py`, then `scripts/sym_vs_size.py`, `scripts/catalogue.py`, `scripts/summarise.py`
from this directory. Compute: about 45 CPU-minutes, one core, nice 19.
Labels: **solid** = proof given here; **computed** = exact exhaustive computation, no certificate; **data** = measured
on a finite corpus, with controls; **heuristic**; **refuted** (a stated conjecture shape contradicted by data at the
finite parameters where it makes a claim).

**Prior work that this note respects.** Asgarli–Ghioca–Yip, *Blocking sets from a union of plane curves*,
arXiv:2510.15332 v2 (30 Sep 2026), Des. Codes Cryptogr. 94 (2026), no. 10, Paper 217 ("AGY"). Re-read for this note
on 2026-12-13 (v2 HTML fetched again; abstract page lists v1, v2):
- Thm 1.2: q odd; no blocking set of PG(2,q) is a union of fewer than c₀ log q geometrically irreducible conics.
- Thm 1.3: for d ≥ 3, the least number ℓ(q) of curves of degrees in {2..d} whose F_q-points block tends to ∞ over
  q with char p > d.
- Thm 3.1: a curve of total degree d̃ whose geometrically irreducible components have degree ≥ 2 and are reflexive
  has non-blocking F_q-points for q large in terms of d̃ (Entin's Chebotarev theorem).
- Text search of the v2 text: "Singer", "torus", "cyclic", "subgroup", "invariant" do not occur; "orbit" occurs only
  for Frobenius orbits of L ∩ C; "multiplicative" only in "constant multiplicative factor".

Unions of boundedly many bounded-degree curves are therefore **already treated** (AGY), and nothing below re-proves
them. **How this note goes beyond AGY:** it is a data note. It measures, on actual (1..C)-sets, the distance to
sets invariant under *arbitrary* subgroups of PGL(3,q) (all orders and indices, torus and Singer included; AGY's
bounded-degree, bounded-index torus case is one special case), and the correlation with conics and subfield
subplanes. The only statements proved here are two elementary lemmas (S and P, §1), which turn the measurements
into rigorous lower bounds for the almost-invariance defect η_H(S) of the S2 conjecture, and one arithmetic remark
(Remark W) about the quantitative window of Conjecture S2-AI. AGY contains no statement of this kind.

## 0. Results

| # | statement | label |
|---|---|---|
| W | **Remark W.** The window K_win(C) of Conjecture S2-AI (W59-S2-conjecture §5.3: j0(C) ≤ t ≤ C, t^j e^{j−1} ≤ p^{1/2−ε}) is **empty** for every prime p < 2^16 = 65536 when C ≤ 7, and for every p < 6^12 ≈ 2.18·10⁹ when 8 ≤ C ≤ 11. S2-AI as stated cannot be tested on any data; only relaxed forms can | solid (arithmetic) |
| S | **Lemma S.** If no g ≠ 1 in PGL(3,q) has \|S ∩ gS\| > θ\|S\|, then η_H(S) ≥ (1 − 1/\|H\|)(1 − θ) for every subgroup H ≤ PGL(3,q) (torus, Singer, or any) | solid |
| P | **Lemma P.** If η_H(S) ≤ η for H = H_{s,t}^{(e)} (any frame) and S has loads ≤ C, then at each vertex V of the frame the pencil load function of S is within L¹-distance (C+1)²η\|S\|/C of a function of period P = e·gcd(t−s, (q−1)/e) ≤ eC in the log-cross-ratio coordinate (similarly with t, s at the other vertices) | solid |
| Σ | **No approximate symmetry at window sizes at primes.** Over all of PGL(3,p) (Lemma S; list complete above overlap ≈ 0.76): every local-search (1..C)-set at p = 11..19 more than 9 points above the minimum size has trivial stabiliser and no g ≠ 1 with overlap above 0.72 (found: 0.52–0.72; uniform controls of the same size: < 0.5–0.70). Hence η_H ≥ 0.15–0.17 for **every** subgroup H of order ≥ 3, Singer and torus included | computed (exhaustive above the certified level; probabilistic below) |
| T | **Rigidity at the lower edge, primes and q = 9 alike** (135 sets). At C = c(q) (q = 9, 11, 13; for p = 17, 19, C = 5 ∈ {c, c+1}) every minimum-size set returned by unbiased local search has the same nontrivial stabiliser: q = 9, n = 18: cyclic C₈ of order q − 1 (whether split torus or not was not determined); p = 11, n = 21: PSL(2,7) (Klein, every run); p = 13, n = 21: order 216 (Hesse); p = 17, n = 33: S₃; p = 19, n = 33: order 36. Symmetry decays within 3–9 points above the minimum (first "symmetric set + 1 point", then random level). The groups are small finite groups, not torus or Singer subgroups of unbounded order and index | computed (stabilisers exact) / data (which sets the search returns) |
| D | **Pencil-periodicity defect (torus test) at p = 23..83.** The exact minimum over all vertices, side pairs and periods P ≤ 2C of the defect D*/\|S\| is 0.03–0.26 on 36 local-search and asymmetric sets, at or slightly above uniform random sets of the same size (0.04–0.22). By Lemma P every split-torus subgroup with e(t−s) ≤ 2C (e.g. e ≤ 2, t ≤ C) has η ≥ 0.0035 (p = 23), ≥ 0.012 (p ≥ 29), ≥ 0.017 (p ≥ 47), while the chain needs η below ξ*/(C(C+1)) ≈ 0.0022 (C = 6), 6·10⁻⁴ (C = 7): violated by a factor 1.6 to 45 | computed (exact minimum) / data (comparison) |
| K | **Stored structured prime witnesses** (84 files with a group label, p = 41..2593): Singer subgroups (28); finite non-torus groups or sweep sets (25: Hesse G36, A5, PSL(2,7), octahedral, gl2/mm/dg); small torus-type groups, order ≤ 7 (6); K_r = H_{1,r} with e = 1 and t = r ≤ C (19: r = 3 in 18 files, AGY's class t < j0; r = 7 with μ₄ at p = 461, C = 9, bounded degree and index, so again AGY Thm 3.1); wide K_r, r > C (6). **None lies in K_win(C); none is a torus or Singer subgroup of unbounded order and unbounded index with t ≤ C.** | data (labels from file names; groups as recorded by the searches) |
| C2 | **Conics.** Richest nondegenerate conic (exhaustive over all ≈ q⁵ conics, q ≤ 31): witnesses and local-search sets at the level of uniform controls of the same size (see §3.3); the char-3 and q = 25 YES sets are not conic-rich either | computed / data |
| B | **Subfield subplanes (prime powers only).** Only the q = 25 cap-5 set is subplane-rich (15 of 31 points of a PG(2,5); control 11). q = 9, 16, 27 sets at control level. At primes there are no proper sublines or subplanes at all | computed / data |
| L | **Plain-search reach** (my ls.c, ≤ 2·10⁶ steps): C = 5 up to p = 19 (W16; my runs fail at 23..43), C = 6 up to p = 41 (fails 43, 47, 53), C = 7 up to 73 (fails 79), C = 8 at 79, 83, 89 in < 200 steps. Group-invariant searches reach about 1.9–2.7 times further in p (C = 5: 43; C = 6: 79; C = 7: 197) | data |
| V | **Verdict on conjecture shapes** (§4): exact symmetry "every (1..C)-set has a nontrivial automorphism" refuted at all tested (p, C) at window sizes; fixed-η almost invariance (V2/V3) and correlation/increment (V1) have no support at the finite parameters (random level); S2-AI untestable (Remark W), its relaxed form (drop the p^{1/2} condition, e ≤ 2) is contradicted at p = 23..83 by Lemma P (η ≥ 0.0035–0.027); the existential symmetrisation V5 is the only shape the data do not contradict, and is weakly supported by L | data / heuristic |

**ROUTE TO PROOF: no** — the data show no intermediate-scale structure (torus, Singer, conic) in (1..C)-sets at window
sizes at primes, at the level the S2 conjecture needs; the only structure present is exact symmetry under small
groups of bounded order at the smallest sizes, which is AGY-type (bounded degree) or finite-group structure and is
not in the class K. The decision for S2: aim the conjecture at the **existential** form V5 (symmetric sets are within a bounded
cap loss of the best sets) rather than at a per-set structure statement; per-set statements are contradicted by
asymmetric sets at every tested (p, C).

## 1. Definitions and the two lemmas

p prime, q prime power, N = q² + q + 1. For a group H of collineations, η_H(S) = 1 − (|H||S|)^{−1} Σ_{h∈H} |S ∩ hS|
(as in W59-S2-conjecture). ov(g) = |S ∩ g^{−1}S|. j0(C) as in S1-torus: j0 = 4 (C ≤ 7), 6 (8 ≤ C ≤ 11).

**Remark W (solid).** S2-AI(C) asks for H conjugate to H_{s,t}^{(e)} with j0(C) ≤ t ≤ C and t^j e^{j−1} ≤ p^{1/2−ε},
j = j0(C). Since t ≥ j0 and e ≥ 1, the condition needs p^{1/2} > j0^{j0}, i.e. p > 4^8 = 65536 for C ≤ 7 and
p > 6^{12} ≈ 2.18·10⁹ for 8 ≤ C ≤ 11. All repo witnesses have p ≤ 2593. So S2-AI makes no claim at any
computed prime, and everything below tests the **relaxed** shape S2-AI′: "η_H(S) small for some
H = H_{s,t}^{(e)}, t ≤ C, e small (|H| ≥ p^{5/6})". At p ≤ 101 the order condition |H| ≥ p^{5/6} forces e ≤ 2.

**Lemma S (solid).** Let θ ∈ [0,1] and suppose ov(g) ≤ θ|S| for every g ≠ 1 in PGL(3,q). Then for every subgroup
H ≤ PGL(3,q): η_H(S) ≥ (1 − 1/|H|)(1 − θ).
*Proof.* Σ_{h∈H} |S ∩ hS| ≤ |S| + (|H| − 1)θ|S| (the identity term is |S|; ov(h^{-1}) = |S ∩ hS|). Divide by |H||S|. ∎

**Lemma P (solid).** Let S have all loads ≤ C and η = η_H(S) for H = H_{s,t}^{(e)} in a frame with vertex Z
(H acts on the lines through Z by λ ↦ a^{t−s}λ, a ∈ (F_q^*)^e, λ the coordinate of the line on F_q^* given by the
two sides). Write f(λ) = |S ∩ ℓ_λ| − [Z ∈ S] for the q − 1 non-side lines. Then there is g: F_q^* → Z_{≥0},
invariant under multiplication by the subgroup B = {a^{t−s}} of index P = e·gcd(t − s, (q−1)/e), with
Σ_λ |f(λ) − g(λ)| ≤ (C+1)²η|S|/C. In the log coordinate k = log λ ∈ Z/(q−1), g has period P.
*Proof.* Lemma R of W59-S2-conjecture gives an H-invariant A with |S \ A| ≤ (C+1)η|S| and |A \ S| ≤ (C+1)η|S|/C.
Put g(λ) = |A ∩ ℓ_λ| − [Z ∈ A]. A is H-invariant, H fixes Z and the sides and maps ℓ_λ to ℓ_{a^{t−s}λ}, so g is
B-invariant. Each point other than Z lies on exactly one line through Z, so Σ_λ |f − g| ≤ |S Δ A|. The index of B in
F_q^* is |F_q^*|/|B| = e·gcd(t−s, (q−1)/e) ≤ e(t − s) ≤ eC. ∎

The same holds at the other two vertices with exponents t and s. For the test we use the defect
dist_P(f) = Σ_{classes mod P} Σ |f − median of class| (the least L¹-distance to a period-P function) and
D*_P(S) = min over all N vertices V and all (q+1)q/2 side pairs through V. Then S2-AI′ with e·t ≤ P_max implies
D*_{P}(S) ≤ (C+1)²η|S|/C for some divisor P ≤ P_max of q − 1, i.e.

  η ≥ C·min_{P ≤ P_max} D*_P(S) / ((C+1)²|S|)  for every H_{s,t}^{(e)} with e(t − s) ≤ P_max.   (1)

Lemma P is a necessary condition only (one vertex, one line pencil). At small q it is vacuous: with (q−1)/P ≤ 3
points per class, D* = 0 for every set (observed at q ≤ 19). It becomes informative from about p ≥ 29.

Collineations here are elements of PGL(3,q); at q = 9, 16, 25, 27 field automorphisms (PΓL) are not included, so
the stabiliser orders there are those of Stab_PGL.

## 2. Programs and corpus

- `geom.py` — GF(q) tables (prime-power convention of the wave-25 plane builder, so stored PG<q> index files decode),
  loaders for every witness format in the repo, load check. Every set used was re-checked: loads in [1, C].
- `sigma.c` — approximate automorphisms over **all** of PGL(3,q). For a base 4-tuple B ⊂ S in general position,
  every g with B ⊂ S ∩ g^{−1}S is found by enumerating all ordered general-position 4-tuples T ⊂ S (g(B) = T).
  S is split greedily into b disjoint general-position 4-tuples; every g ≠ 1 with |S \ g^{−1}S| < b is found
  (deterministic; b/|S| ≈ 0.24, so the list is complete for overlaps > ≈ 0.76). Four extra random bases detect
  smaller overlaps with high probability (not certified). Automorphisms (ov = |S|) are found by every base, so
  |Stab_PGL(S)| is exact. `sigma2.c` adds the element orders of the stabiliser. Check: Klein set q11_cap4 gives
  |Stab| = 168 (known).
- `pencil.c` — Lemma P statistic, exact minimum over all vertices and side pairs, for each divisor P ≤ 2C of q − 1.
- `conic.c` — richest nondegenerate conic, exhaustive over all coefficient vectors (nondegenerate = exactly q + 1
  points, not collinear).
- `subplane.c` — richest subfield subplane PG(2,q₀) through a quadrangle of S, exhaustive over 4-subsets.
- `ls.c` — plain weighted local search (no group), random start.
- `catalogue.py` — group labels of all stored prime witness files against the S2-AI window.
- `run_all.py`, `sym_vs_size.py`, `summarise.py` — drivers; `verify.py` — independent load check.

Corpus (`out/results.jsonl`):
- own_ls: 40 sets of ls.c, each re-checked by `verify.py`: q = 9 (C = 4, 8 sets), p = 11 (C = 4: 1; C = 5: 2),
  p = 23, 29, 31, 37, 41 (C = 6, 10), p = 41..73 (C = 7, 16), p = 79, 83, 89 (C = 8, 3). Failures are listed in
  `out/ls_log.txt` (C = 5 at p = 23..43, C = 6 at 43, 47, 53, C = 7 at 79; not evidence of non-existence).
- w16_ls: 17 local-search cap-5 sets of W16 at p = 13, 17, 19 (sizes 21–48).
- named: results/q7_cap4, q11_cap4 (Klein), q13_cap5, q17_cap5, q19_cap5.
- pp_stored: PG9_c4 (22 points), PG16_c4 (39), PG25_c5 (45), PG27_c4 (54) of wave 25.
- sym: group-invariant witnesses p = 23..83 (W16 rawg, sweep, wave 47, the p = 23 Singer-orbit set).
- asym_w52: the f = 1 (unseeded) trivial-stabiliser sets of W52 at p = 59, 71, 73.
- ctrl_unif: for each of the above, a uniform random set of the same size (seeded).
- `sym_vs_size.jsonl`: 30 + 12 extra ls.c runs at q = 9, 11 and all W16 sets of size ≤ 30 at p = 13 and ≤ 36 at
  p = 17, 19 (stabiliser vs size at the threshold C = c(q)).

## 3. Measurements

(Tables abbreviated; full tables in `out/summary.md`.)

### 3.1 Approximate automorphisms (Lemma S)

Columns: |Stab| = |Stab_PGL(3,q)(S)| (exact); ov* = best overlap |S ∩ gS|/|S| found over g ≠ 1 that are not
automorphisms (complete above the certified level, ≈ 0.75–0.78; "< 0.5" = none found ≥ |S|/2); ctrl = the same for a
uniform random set of the same size; η-bound = Lemma S with θ = max(ov*, certified level), |H| ≥ 3.

| q | sets (cat) | sizes | \|Stab\| | ov* (sets) | ov* (ctrl) | η_H ≥ (every H, \|H\| ≥ 3) |
|---|---|---|---|---|---|---|
| 7 | q7_cap4 | 16 | 1 | 0.88 | 0.81 | 0.08 |
| 9 | own ls.c, C = 4 | 18, 20 | 8 (cyclic C₈) | 0.67–0.70 | 0.78–0.85 | 0 (symmetric) |
| 9 | own ls.c, C = 4 | 23 | 1 | 0.96 (= symmetric 22-set + 1 point) / 0.78 | 0.74 | 0.03 / 0.15 |
| 9 | PG9_c4 | 22 | 6 | 0.68 | 0.73 | 0 |
| 11 | Klein; own ls.c C = 4 (returns Klein) | 21 | 168 | 0.52 | 0.71 | 0 |
| 11 | own ls.c, C = 5 | 25, 30 | 1 | 0.72, 0.63 | 0.68, 0.67 | 0.16 |
| 13 | W16 ls, C = 5 | 21 / 24 / 27–45 | 216 / 2 / 1 | 0.62 / 0.75 / 0.61–0.67 | 0.57–0.70 | 0 / 0 / 0.15–0.17 |
| 13 | q13_cap5 | 29 | 1 | 0.66 | 0.62 | 0.16 |
| 16 | PG16_c4 | 39 | 117 | 0.51 | 0.56 | 0 |
| 17 | W16 ls, C = 5; q17_cap5 | 33 / 36–48 | 6 / 1 | 0.58 / 0.52–0.60 | 0.52–0.55 | 0 / 0.15–0.17 |
| 19 | W16 ls, C = 5; q19_cap5 | 33 / 45, 50 | 36 / 1 | – / < 0.5 | < 0.5–0.52 | 0 / 0.16 |
| 25 | PG25_c5 | 45 | 720 | < 0.5 | < 0.5 | 0 |
| 27 | PG27_c4 | 54 | 52 (orders 2, 13, 26: H_{1,3} × 2) | 0.52 (all 2704 others exactly 28/54) | < 0.5 | 0 |

Element orders of the stabilisers (`out/aut_orders.txt`): q = 9, n = 18: C₈ (orders 2, 4, 8); p = 11: PSL(2,7)
(2, 3, 4, 7); p = 13, n = 21: order 216 (2, 3, 4, 6; Hesse); p = 13, n = 22: C₄; p = 17, n = 33: S₃;
p = 19, n = 33: order 36 (2, 3, 4); q = 16: order 117 containing a cyclic group of order 39 = 273/7 (Singer
subgroup, 13 | q² + q + 1); q = 25: order 720 (2, 3, 4, 5, 8); q = 27: orders 2, 13, 26 (the torus group H_{1,3} of
order 26, extended by an involution).

Reading: at window sizes at primes (every asymmetric set above), no collineation g ≠ 1 maps more than 72% of S into
S, the same as uniform random sets of the same size; Lemma S then gives η_H(S) ≥ 0.15–0.17 for **every** subgroup H
of order ≥ 3, torus and Singer alike. At q = 9 the overlap statistic is weak (the controls reach 0.74–0.85 because
|S|/N ≈ 0.2), but the exact stabilisers are informative (§3.5).

### 3.2 Pencil periodicity (Lemma P, split-torus test, P ≤ 2C)

D*/|S| = min over all vertices V, all side pairs and all divisors P ≤ 2C of q − 1 (P* = the minimising period);
ctrl = same for the uniform control; η-bound = (1) of §1, valid for every H_{s,t}^{(e)} with e(t − s) ≤ 2C at the
vertex (in particular e ≤ 2, t ≤ C).

| p | C | sets | D*/\|S\| (sets) | D*/\|S\| (ctrl) | η ≥ |
|---|---|---|---|---|---|
| 23 | 6 | own ls.c (2) | 0.029, 0.045 | 0.043, 0.060 | 0.0035, 0.0055 |
| 29–37 | 6 | own ls.c (6) | 0.096–0.114 | 0.087–0.125 | 0.012–0.014 |
| 41 | 6, 7 | own ls.c (4) | 0.134–0.158 | 0.127–0.150 | 0.015–0.019 |
| 47–73 | 7 | own ls.c (14) | 0.159–0.247 | 0.130–0.213 | 0.017–0.027 |
| 59, 71, 73 | 7 | W52 asymmetric f = 1 (8) | 0.193–0.240 | 0.156–0.215 | 0.021–0.026 |
| 79, 83 | 8 | own ls.c (2) | 0.201, 0.263 | 0.194, 0.215 | 0.020, 0.026 |
| 23–83 | 5–7 | group-invariant witnesses (21) | 0 for p41_K5, p53_K6_mm_4, p71_K7; 0.15–0.30 for the others | – | – |
| 25 | 5 | PG25_c5 | 0 (P = 3) | 0.111 | 0 |
| 27 | 4 | PG27_c4 | **0 at P = 1** (constant pencil at a vertex) | 0.204 | 0 |
| 11–19 | 4, 5 | all sets and controls | 0 or ≤ 0.05 (classes of ≤ 3 lines: vacuous) | same | – |

The chain needs η below ξ*/(C(C+1)) ≈ 0.0022 (C = 6), 6·10⁻⁴ (C = 7), 1.2·10⁻³ (C = 8) (W59-S2-conjecture §5.2).
Every local-search and asymmetric set violates this by a factor 1.6 (p = 23) to 45 (C = 7, p ≥ 47), and sits at or
slightly above the uniform-control level (local-search sets are, if anything, *less* periodic than random sets).
The three D* = 0 witnesses are invariant under torus-type elements of small order (|B| = (p−1)/P* = 4, 4, 7), i.e.
bounded order, not the class K. Trend at fixed C = 7 (p = 41 → 73): D*/|S| = 0.13–0.15, 0.23, 0.16, 0.25, 0.18,
0.20, 0.20, 0.21; it follows the divisor structure of p − 1 (P* = 2 when p − 1 has no other small divisor) and the
controls, not p.

### 3.3 Conics

Richest nondegenerate conic, exhaustive over all ≈ q⁵ conics; expected count |S|(q+1)/N ≈ 2–3.

| q | sets | best conic (sets) | best conic (ctrl) |
|---|---|---|---|
| 9 | own ls.c (8), PG9_c4 | 7–8 | 8–9 |
| 16 | PG16_c4 | 8 | 10 |
| 17, 19 | q17_cap5, q19_cap5 | 11, 11 | 11, 12 |
| 23 | own ls.c (2) | 13, 13 | 13, 13 |
| 23 | group-invariant (5) | 11–16 | – (own ls.c ctrl: 13) |
| 25 | PG25_c5 | 12 | 11 |
| 27 | PG27_c4 | 12 | 12 |
| 29, 31 | own ls.c (4) | 14–16 | 14–15 |

No set is conic-rich beyond the extreme value of uniform sets of the same size, including the YES sets at
q = 16, 25, 27 (their structure is not conic structure). Consistent with W46 (conics, cubics, quartics on 41 stored
witnesses) and W52 (asymmetric sets). AGY's Thm 1.2 class (unions of conics) is therefore not where the witnesses
live either.

### 3.4 Subfield subplanes (q = 9, 16, 25, 27)

Richest subfield subplane PG(2,q₀) through a quadrangle of S (exhaustive). At prime q there is no proper subfield,
so this class is empty.

| q | q₀ | set | best \|π ∩ S\| of q₀² + q₀ + 1 | ctrl |
|---|---|---|---|---|
| 9 | 3 | own ls.c (8), PG9_c4 | 8–9 of 13 | 8–10 |
| 16 | 4 / 2 | PG16_c4 | 10 of 21 / 6 of 7 | 11 / 7 |
| 25 | 5 | PG25_c5 | **15 of 31** | 11 |
| 27 | 3 | PG27_c4 | 9 of 13 | 9 |

Only the q = 25 set shows subplane structure above the control. The q = 27 set's structure is the torus group
H_{1,3} (§3.1), not a subplane; the q = 16 set's is a Singer subgroup of order 39.

### 3.5 Stabiliser against size at the threshold C = c(q)

`out/sym_vs_size.jsonl`, 135 sets: ls.c runs at q = 9 (C = 4) and p = 11 (C = 4), all W16 sets with size ≤ 30
(p = 13) or ≤ 36 (p = 17, 19), C = 5. Stabilisers exact; "near" = trivial stabiliser but some g with overlap ≥ 0.9.

| q, C | size: stabiliser orders found (number of sets) |
|---|---|
| 9, 4 | 18: 8 (7) · 20: 8 (5) · 22: 6 (1), 3 (4), 1 (3) · 23: 1 (6, of which 4 near: a symmetric 22-set + 1 point) |
| 11, 4 | 21: 168 (7) — every run returns the Klein set |
| 13, 5 | 21: 216 (8) · 22: 4 (8) · 23: 2 (2), 1 (6) · 24: 2 (5), 1 (3) · 25: 2 (3), 1 (5) · 26: 2 (2), 1 (6) · 27–30: 1 (32), best non-automorphism overlap 0.67–0.85 |
| 17, 5 | 33: 6 (4) · 34: 2 (1) · 35: 1 (1, near) · 36: 1 (5), 2 (1) |
| 19, 5 | 33: 36 (4) · 34: 2 (3), 1 (1, near) · 35, 36: 1 (near) |

So at the threshold C = c(q) the unbiased search is **rigid at the lower edge** — every minimum-size set found has
the same nontrivial stabiliser — and symmetry decays within 3–9 points above the minimum, first to "symmetric set
plus a point" and then to the random level. This happens at q = 9 and at the primes 11, 13, 17, 19 alike: it is not
prime-specific, and the groups are small finite groups (orders 4–216), not torus or Singer subgroups of unbounded
order and index. Near the window centre (|S| ≈ 2p..3p) nothing is left.

### 3.6 Structured stored witnesses (catalogue)

From `out/witness_groups.txt` (84 files with a group label in the name, p = 41..2593):

| class | files | relation to K_win / AGY |
|---|---|---|
| Singer subgroup (d/p from 0.13 to 4.5) | 28 | K_Sing; S2-AI leaves it out (W59-S2-conjecture V6, Conjecture J) |
| finite non-torus groups (Hesse G36, A5, PSL(2,7), octahedral, gl2/mm/dg mixed) and sweep sets | 25 | not in K at all (bounded order) |
| K_r = H_{1,3}, e = 1 (p = 151..397, C = 8; one with μ₄ at p = 401, C = 9) | 18 | t = 3 < j0 = 6: bounded degree, bounded index = AGY Thm 3.1 class (W25 Theorem K) |
| K_r = H_{1,7} with μ₄, e = 1 (p = 461, C = 9) | 1 | t = 7 ∈ [j0, C] (relaxed window) but strict window empty (Remark W); bounded degree and index, so AGY Thm 3.1 applies for p large |
| small torus-type groups (labels torus_k, toruscyc_k, k = 3..7) | 6 | order bounded: not in K |
| wide K_r: H_{1,22} at p = 313; H_{1,r} with μ₄, r = 9..93 > C | 6 | t > C: Prop M(i) side (Lemma Z) |

No labelled witness lies in K_win(C), and none is invariant under a torus subgroup of unbounded order and unbounded
index with t ≤ C, which is the class the wave-59 plan targets.

## 4. Which conjecture shapes the data refute or support

Shapes (for every (1..C)-set S at a prime p, p large): see W59-S2-conjecture §4 for V1–V6.

1. **Exact symmetry** ("S has a nontrivial collineation"): **refuted at every tested (p, C) at window sizes**
   (§3.1: p = 11, 13, 17, 19; W52: p = 59..139; this note's own sets are asymmetric wherever σ was computed at size
   ≥ 27). Symmetry appears only at the smallest sizes at the threshold (§3.5).
2. **V2/V3 (fixed-η almost invariance under some H ∈ K):** at p ≤ 19 Lemma S gives η_H ≥ 0.16 for every H of order
   ≥ 3 on every asymmetric set; at p = 23..83 Lemma P gives η ≥ 0.0035–0.027 for split-torus groups with e ≤ 2,
   t ≤ C, equal to uniform random sets. No support. (Not a refutation of an asymptotic statement.)
3. **V1 (density increment / correlation on a member of K):** killed in theory by Prop U (W59-S2-conjecture §3.1).
   The data agree: the largest correlations (richest conic, best subgroup overlap) are at the extreme-value level of
   uniform sets of the same size, never above it.
4. **S2-AI:** untestable (Remark W). The relaxed S2-AI′ (e ≤ 2, t ≤ C) is contradicted on every unbiased set at
   p = 23..83 in the sense that η exceeds what the chain can absorb: data η ≥ 0.0035–0.027 against the admissible
   ≈ ξ*/(C(C+1)) = 0.0022 (C = 6), 6·10⁻⁴ (C = 7), 1.2·10⁻³ (C = 8).
   Strictly, S2-AI′ is asymptotic too, but there is no trend toward smaller η as p grows at fixed C
   (C = 7, p = 41..73: D*/|S| between 0.13 and 0.25, following the divisors of p − 1 and the controls, §3.2) — the sets just stop being findable.
5. **Curve-concentration S\*** (W33: almost all of S on boundedly many bounded-degree curves): conics at random
   level (§3.3), consistent with W46/W49/W52 for cubics and quartics.
6. **V5 (existential symmetrisation):** not contradicted. Weak support: symmetric searches reach 2–2.7 times
   further in p than plain search at the same C (Result L), and at the threshold C = c(q) for q ≤ 13 the extreme
   sets are symmetric (Result T). This is also explained by search bias (smaller search space), so it is heuristic.

**What structure is actually present.** (i) None at window sizes at primes: approximate symmetry, torus pencil
periodicity and conic richness are at the uniform-control level. (ii) At the smallest sizes at the threshold, exact
symmetry under small finite groups (Hesse 216 at p = 13, PSL(2,7) at p = 11, C₈ at q = 9, Stab 36 / 6 at p = 19 /
17 for 33-point sets). (iii) At prime powers additionally subfield/additive structure: the q = 27 set is
H_{1,3}-invariant (|Stab_PGL| = 52 = 2·26, pencil constant at a vertex, D*_1 = 0, overlap spectrum {54, 28} only),
the q = 25 cap-5 set has |Stab_PGL| = 720 and meets a PG(2,5) in 15 of 31 points, the q = 16 set has |Stab| = 117.

**Strength as a function of p and C.** Lemma S bound at p ≤ 19: η ≥ 0.15–0.17 (flat in p). Lemma P at
p = 23..83: D*/|S| rises from 0.03 (p = 23) to 0.2–0.26 (p ≥ 59) at e ≤ 2, the same curve as the controls; this
rise is the class size (q−1)/P growing, not structure decaying. Symmetry (exact) is present only within ≈ 9
points of the minimum size at C = c(q); its strength does not depend on whether q is prime.

## 5. How this plugs into the chain, and the step that fails at q = 27

- Chain (W59-S2-conjecture Thm CH): S2-AI(C) + Lemma R + S1-torus Lemma R2 ⇒ NO_C. This note supplies the data
  side: S2-AI cannot be checked below p = 65536 (C ≤ 7); its relaxed form fails on every unbiased computed set by
  a factor 1.6–45 in η. The data therefore do not support a per-set conjecture; Strategy 2 should be stated in the
  existential form V5 (comparison of covering numbers), whose chain is the trivial one (S1-torus Cor. C). The data
  also bound the per-set route from below: by Lemma S and Remark W, any per-set statement has to be about p beyond
  65536 and about sets that the searches cannot produce.
- **q = 27:** the 54-point (1..4)-set is exactly invariant under H_{1,3} (computed: |Stab_PGL| = 52, D*_1 = 0).
  S2-AI(4) fails there because t = 3 = char is below j0(4) = 4 and wild (W59-S2-conjecture §7(a)); the relaxed form
  with t ≤ C holds with η = 0. So the step that fails at q = 27 is the **Strategy-1 step** for the relaxed class
  (t = 3 wild, non-reflexive cubic y = x³; AGY's p > d), not the data side: in characteristic 3 the structure is
  really there, at primes it is not.

## 6. Limits

- Lemma S is exhaustive only above overlap ≈ 0.76; below, detection is probabilistic (four random bases). The η
  bounds quoted use the certified level, so they are rigorous for the sets listed.
- Lemma P is one necessary condition; D* uses a single vertex. A set could fail it only through its pencils while
  being far from invariant; the bound is one-sided as stated.
- Data at p ≤ 89 and C ≤ 8 are far from the asymptotic regime; near-threshold sets at larger p exist only from
  symmetric searches, which biases any structure statistic toward structure.
- Group labels in §3.6 come from file names (searches' own records), not recomputed stabilisers (W25 recomputed
  600 of them: no hidden symmetry).

Novelty: Lemmas S, P and Remark W are elementary; the measurements (exhaustive approximate-automorphism spectra over
PGL(3,q), the pencil-periodicity test, the threshold stabiliser census) are not found in the repo / literature read.
W46/W49/W52 (curve richness), W25 (stabilisers) and W59-S2-bridge §7 (overlaps over Singer/torus/random PGL elements
at p = 31..151) are the closest; this note adds exhaustiveness over PGL at small q, the torus test with a proved
η-bound, and the prime-power comparison. AGY (arXiv:2510.15332, DCC 94 (2026) 217) treat unions of bounded-degree
curves only.

## 7. TRIED_LOG entry (draft)

### W59-S2-data — Empirical test of Strategy-2 structure conjectures on all witness classes

- **Wave / dir:** wave 59, notes/research/2026-12-13_wave59_s2_conjecture_data
- **Direction:** NO (Strategy 2: which structure conjecture is consistent with the data)
- **Method & exact parameters:** sigma.c (approximate automorphisms over all PGL(3,q), deterministic above overlap
  ≈ 0.76, 4 random bases below) on 40 sets + 135 threshold sets, q ≤ 27; pencil.c (Lemma P, split-torus necessary
  condition, exact min over vertices and side pairs, P ≤ 2C) on 60 sets p = 11..83; conic.c (all conics, q ≤ 31); subplane.c (q = 9, 16,
  25, 27); ls.c plain local search C = 4..8, p ≤ 89; uniform same-size controls for every set; group-label catalogue
  of 84 stored witness files; AGY v2 re-read.
- **Outcome:** Remark W (S2-AI window empty below p = 65536 for C ≤ 7, below 2.18·10⁹ for C = 8..11; solid);
  Lemmas S, P (solid, elementary). Data: no approximate symmetry, torus periodicity or conic richness above uniform
  controls at window sizes at primes (η_H ≥ 0.15 for every H of order ≥ 3 at p ≤ 19; η ≥ 0.0035–0.027 for
  split-torus e ≤ 2, t ≤ C at p = 23..83, above the chain's admissible 6·10⁻⁴–0.0022); exact symmetry only within
  ≈ 9 points of the minimum size at C = c(q), at q = 9 and at p = 11..19 alike (C₈, Klein 168, Hesse 216, S₃, 36);
  q = 27 set H_{1,3}-invariant (Stab 52, constant pencil); q = 25 set subplane-rich (15/31); no stored witness in
  K_win or in the torus/Singer class of unbounded order and index; plain-search reach C = 6: p ≤ 41, C = 7: p ≤ 73.
- **Why it stopped:** data decide: per-set conjectures (exact symmetry, V1–V3, relaxed S2-AI) have no support or are
  refuted at the tested parameters; only the existential V5 survives. ROUTE TO PROOF: no.
- **Verdict:** data / NO-GO for per-set S2 conjectures; recommend V5 as the S2 target.
- **Do not repeat:** testing S2-AI numerically (window empty, Remark W); structure statistics on unbiased sets at
  window sizes (random level everywhere: W46, W49, W52, this note).
- **Untried variants:** Singer-specific almost-invariance test at p ≥ 23 (no fixed points, no pencil reduction);
  Lemma P with all three vertices jointly; stabiliser census at the threshold for p = 23..43 (C = 5) using group-free
  exact search.
