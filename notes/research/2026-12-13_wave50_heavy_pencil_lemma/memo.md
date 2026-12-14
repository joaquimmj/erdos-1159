# Wave 50 — heavy-pencil lemma, theory lens (W50-heavy-pencil-lemma)

Status: research memo, reviewed (review.md); GO as a theory/negative entry, NO-GO as a route: Theorems A, B correct but derived from Blokhuis–Brouwer and W14/W42 (near-repeat); Theorem C (char 3, C ≥ 8, c ≤ 1/5) is an instance of BARRIERS row 76 (wave 33); HPL_out false at p = 23, 41; essential-point HPL_in unrefuted (min 0.129p), reduces to the open W34-c3 near-U3 question. Review edits R1–R8 applied. Wave 50 was stopped during deepen (STATUS_STOPPED.md): `scripts/dp_core.py`, `dp_plane.py`, `dp_sat.py`, `dp_sym_driver.py`, `dp_witness_scan.py` and `out/dp_core.jsonl`, `out/dp_witness_scan.txt` are partial deepen files, UNREVIEWED; nothing in them is cited here.

Date 2026-12-13, branch dev. Read first: `BARRIERS_INDEX.md`, `TRIED_LOG.md` (W34-c1, W34-c3, W37-mine-blocking,
W38-pencil-uniform-c4, W42-loweredge-2p, W45, W47-light-pencil-C6), and the sibling census
`2026-12-13_wave50_heavy_pencil_census/memo.md` (data lens, same wave). This memo is the theory lens. It does not repeat
the census tables. It re-verifies the census refutations with its own checkers and adds three characteristic-free theorems
(A, B, C) and a precise location of the missing prime-only step.

## 0. Short answer

Notation. S is a (1..C)-set of PG(2,q), s = |S|, n_L = |L ∩ S|, and for a point V, h_t(V) = #{L ∋ V : n_L ≥ t}.
The target is the heavy-pencil lemma

  HPL(c): for every (1..C)-set S of PG(2,p), p prime, and every point V, h_4(V) ≥ c·p.

It splits into HPL_out (V ∉ S) and HPL_in (V ∈ S). Every (1..C)-set contains a minimal one, which is still a
(1..C)-set, so for a NO proof S may be assumed minimal: every point of S is essential (lies on a tangent).

1. **HPL_out is false at p = 23, 41**: verified (1..6)-sets with h_4(V) = 0 for some V ∉ S at p = 23 (|S| = 50, 52,
   72; the 72-point set is not minimal, 63 essential points) and p = 41 (|S| = 122). HPL_in is false only literally,
   at a non-essential point: W38 U3 at (11, 5) (O ∈ S with all lines of load 3, no tangent); removing O turns it into
   an HPL_out example. Essential-point HPL_in, the form relevant after the minimal reduction, has no known prime
   counterexample (min 0.129p at p ≥ 23; p ≤ 19 not checked). Only asymptotic forms of HPL_out survive. "h ≥ c log p" cannot be tested with
   data at p ≤ 211.
2. **Theorem A (characteristic-free; Blokhuis–Brouwer plus the pencil count).** For an essential point V ∈ S:
   (C−2)·h_3(V) ≥ max(q−1, s−q−1) and (C−3)·h_4(V) ≥ max(2q−1−s, s−2q−1).
   So HPL_in holds in every Desarguesian plane, with c = ε/(C−3), for all minimal sets with |s − 2q| ≥ εq. If
   h_4(V) ≤ h at an essential V, then |s − 2q| ≤ (C−3)h + 1: for fixed c the band is linear in q; it is s = 2q + o(q)
   only for failures with h_4 = o(q).
3. **Theorem B (characteristic-free).** At an essential V ∈ S, at most 2 + (C−2)·h_4(V) lines through V have load ≠ 3.
   So h_4(V) = O(1) means that V is a near-U3 centre: all but O(1) lines through V carry exactly two further points of S.
   That is the W38 pencil-uniform object, with O(1) defects.
4. **Which step fails at q = 9, 27 (and 81, 243).** The two-graph YES sets TG ⊂ PG(2,3^r) (s = 2q, C = 4) sit exactly in
   the band. Both the origin and the ideal point of TG are exact extremal cases of Theorems A and B: one tangent, one
   2-secant and q−1 3-secants, so h_4 = 0. The Blokhuis–Brouwer bound degenerates there to one tangent, and nothing else
   in the argument is used. At the point V∞ ∉ S, TG has all loads ≤ 2 (h_3 = 0); this is the HPL_out failure, a two-graph.
5. **Theorem C (insufficiency).** Even a proof of HPL would not by itself give NO. Lemma F (census) gives
   h_4 ≥ (s − 3(q+1))/(C−3) at every point in every plane. The explicit set T = TG ∪ (TG + (0,1)) ⊂ PG(2,3^r) is a
   (1..8)-set of size 4q−3 with h_4(V) ≥ (q−6)/5 at every V; the measured minimum is ≈ q/3 at q = 9, 27, 81, 243. So
   "heavy pencils everywhere" is compatible with bounded cap in characteristic 3 (at C ≥ 8, c ≤ 1/5 proved, ≈ 1/3
   measured). An instance of the char-3 counting barrier (BARRIERS row 76 (wave 33)). Any step "heavy pencils ⇒ contradiction"
   must use primality a second time.
6. **Where primality would have to enter** (for the chain considered here; the general statement repeats BARRIERS
   row 58 (wave 30) and the W42-loweredge-2p conclusion).
   - The only prime-only input that reaches the pencil at all is Blokhuis 1994, s ≥ 3(p+1)/2. It gives
     h_2(V) ≥ (p+1)/(2(C−1)) for V ∉ S (Prop P2). That concerns h_2, not h_4. The Rédei/Lovász–Schrijver lacunary step
     needs excess < (p+1)/2, i.e. s < 3(p+1)/2, so after Blokhuis it is vacuous (class H1 of W37; repeat).
   - What is missing is a prime-only "t-fold Rédei covering" statement for t = 2 (HPL_in band: a near-U3 centre is a
     two-graph through a point of S) and for t = 3 (HPL_out: a near-three-graph). For t = 2 this is the open W34-c3
     two-graph question. Its characteristic-3 analogue is false (TG).
7. **Data.** All of the following hold at every point of 183 prime witnesses (23 ≤ p ≤ 211) and of the char-3 sets, with
   two checkers sharing field tables (plus brute force at q ≤ 27; the review reproduced everything with fully
   independent code): Theorems A and B, the Blokhuis–Brouwer slack, and Prop P2.
   - No prime witness with p ≥ 23 has an essential point with h_4 ≤ 3 (minimum 0.13p, at the p = 31 Hesse set). The
     YES sets have h_4 = 0 at two points of S.
   - This V ∈ S separation is mildly above R1 (154/183 above the R1 median, median ratio 1.18, mean excess of the
     minimum +2.9); R1 is not comparable (non-blocking, all points vs essential points, 3 reps): inconclusive. The near-U3 defect counts u are also at
     R1 level (u ≥ 15..48 in the band against an R1 median of 11..41).

ROUTE TO PROOF: no. HPL reduces characteristic-free to excluding near-U3 centres (in S) and near-three-graph pencils
(outside S) at |S| ≈ 2p. These are the open two- and three-graph structure statements, consequences of NO; the
char-3 YES sets realise both shapes. HPL also would not imply NO without a second prime-only step (Theorem C).

## 1. Statements and elementary lemmas

* **Lemma Σ (pencil sum; census; paper `lem:std`).** Σ_{L∋V} n_L = s + q·[V∈S].
* **Lemma F (census, generalised to any threshold t).** (C−t+1)·h_t(V) ≥ s + q[V∈S] − (t−1)(q+1).
* **Lemma G (census).** For V ∉ S, h_t(V) ≤ k iff S minus k lines through V is covered by t−1 partial graphs over the
  pencil at V.
* **Blokhuis–Brouwer 1986** (Bull. LMS 18; repo PRIOR_ART P1, all q). In a blocking set B of PG(2,q), every essential
  point lies on at least 2q+1−|B| tangents. Checked here on every essential point of 183 prime witnesses and the
  char-3 sets: minimum slack 0, attained by the p = 31 Hesse set and by every TG.
* **Blokhuis 1994** (Combinatorica 14, prime only). A blocking set of PG(2,p) without a line has ≥ 3(p+1)/2 points.

**Prop P2 (prime-only, weak; solid).** For a (1..C)-set in PG(2,p) with C ≤ p and V ∉ S:
h_2(V) ≥ ⌈(s−p−1)/(C−1)⌉ ≥ ⌈(p+1)/(2(C−1))⌉.
*Proof.* Lemma F with t = 2, then Blokhuis. ∎
In PG(2,q²) the analogue holds only with Bruen's q+√q+1 and is sharp there for Baer subplanes (h_2 = 1, C = q+1). For
bounded C the characteristic-free moment window s ≥ σ_−(C)q already gives a linear floor; Blokhuis improves only the
constant. This is the only pencil floor in this memo that uses primality, and it concerns h_2.

## 2. Theorem A (points of S)

**Theorem A.** Let S be a (1..C)-set in a Desarguesian plane PG(2,q), V ∈ S essential, 3 ≤ t ≤ C, and
τ = max(1, 2q+1−s). Then

  (C−t+1)·h_t(V) ≥ s − 1 − (t−2)(q+1−τ).

In particular:
* (C−2)·h_3(V) ≥ max(q−1, s−q−1), so h_3(V) ≥ ⌈(q−1)/(C−2)⌉ at every essential point, for every s.
* (C−3)·h_4(V) ≥ max(2q−1−s, s−2q−1).

*Proof.* Let a_1 be the number of tangents through V (a_1 ≥ τ by Blokhuis–Brouwer, and a_1 ≥ 1 by essentiality), and h the
number of lines of load ≥ t. Each of the other q+1−h−a_1 lines has load ≤ t−1, so it carries ≤ t−2 points of S besides V.
Each heavy line carries ≤ C−1. By Lemma Σ, s − 1 = Σ_{L∋V}(n_L − 1) ≤ (t−2)(q+1−h−a_1) + (C−1)h. Rearrange and use
a_1 ≥ τ. For t = 4 and s ≤ 2q+1: s − 1 − 2(s−q) = 2q−1−s. For s > 2q+1 (τ = 1): s − 2q − 1. ∎

**Corollary A1.** For a minimal (1..C)-set with |s − 2q| ≥ εq, every point V ∈ S has h_4(V) ≥ (εq−1)/(C−3), in every
characteristic. (Antecedents: W14-tangents-identity (T) with Blokhuis–Brouwer, as in W1-A15 T3; W42-loweredge-2p added
the BB tangent row to the moment LP. Theorem A is a near-repeat.) For C = 5 (moment window ≈ [1.38q, 3.62q]) and C = 6 (≈ [1.27q, 4.73q]), HPL_in can fail only for
s ∈ [2q − 1 − (C−3)h, 2q + 1 + (C−3)h], where h = h_4(V).

## 3. Theorem B (near-U3 centres)

**Theorem B.** Let V ∈ S be essential, h = h_4(V), and u(V) = #{L ∋ V : n_L ≠ 3}. Then u(V) ≤ 2 + (C−2)h if
s ≤ 2q+1, and u(V) ≤ 2q+2−s+(C−2)h otherwise.
*Proof.* Let a_i = #{L ∋ V : n_L = i}, for i = 1, 2, 3, and let H be the set of heavy lines (|H| = h). Then
Σ a_i + h = q+1 and a_2 + 2a_3 + Σ_H(n_L−1) = s−1. Twice the first minus the second gives
2a_1 + a_2 = 2q+3−s + Σ_H(n_L−1) − 2h ≤ 2q+3−s+(C−3)h. Hence u = a_1+a_2+h ≤ 2q+3−s+(C−2)h − a_1, and a_1 ≥ τ. ∎

So h_4(V) ≤ h at an essential point means that V is a centre with all but 2+(C−2)h lines of load exactly 3. Then
S∖{V}, seen from V, is a two-graph with ≤ 2+(C−2)h defective columns (Lemma G applied at V ∈ S). The exact case h = 0,
u = 0 is W38's U3; u ≤ 2 is W38's U3m1-type shape.

**Remark B1 (the local structure is characteristic-free; blocking is not).** In AG(2,q), q odd, let
A = {(x, x³)} ∪ {(x, νx³)} with ν a non-square. At the origin each line y = mx (m ≠ 0) meets A in 0 and in the two roots
of x² = m or x² = m/ν, exactly one of which is a nonzero square. So it has load 3; x = 0 is a tangent; y = 0 has load 1
plus the ideal point. This is exactly the extremal profile of Theorems A and B (a_1 = 1, a_2 = 1, a_3 = q−1, s = 2q), and
it exists for every odd q. In characteristic 3 the set is also blocking with cap 4 (TG); it is not, for the primes 5 ≤ p ≤ 43 checked (review);
no general proof. A NO proof of
HPL_in therefore has to use the global blocking condition, not the pencil at V.

## 4. Theorem C (heavy pencils do not contradict bounded cap)

**Theorem C.** Let q = 3^r and suppose TG = {(x,x³)} ∪ {(x,νx³)} ∪ {one ideal point} is a (1..4)-set of PG(2,q). This is
the repo's two-graph construction, found here for r = 2, 3, 4, 5; by W33-type1n (c(PG(2,p^r)) ≤ p + 1 via the two
graphs x^Q, νx^Q) it holds for every 3^r, r ≥ 2, so Theorem C is unconditional. Then T = TG ∪ (TG + (0,1)) is a (1..8)-set with
|T| = 4q−3 and h_4(V) ≥ (q−6)/5 for every point V.
*Proof.*
- Translations are collineations fixing ℓ∞ pointwise. So TG + (0,1) is a (1..4)-set with the same ideal point, and loads
  add, giving max load ≤ 8 and min load ≥ 1.
- Affine intersections: x³ = x³+1 and νx³ = νx³+1 have no solution. Each of x³ = νx³+1 and νx³ = x³+1 has exactly one,
  since x ↦ x³ is a bijection in characteristic 3 and ν ≠ 1. With the shared ideal point,
  |T| = 2·2q − 3 = 4q − 3.
- Lemma F (t = 4, C = 8) gives h_4(V) ≥ (4q−3−3(q+1))/5 = (q−6)/5 for V ∉ S, and more for V ∈ S. ∎

Computed (checker A' on all points; checker B on all points for q ≤ 81, and on 600 sampled points plus the argmin at
q = 243): C = 8, |T| = 33, 105, 321, 969, and min_V h_4 = 3, 8, 27, 80 (≈ 0.33q). Random collineation unions
TG ∪ g(TG) behave the same way (min h_4 = 2–3, 9–10, 28 at q = 9, 27, 81; `out/yes_sets.txt`).

Consequence: any route "HPL ⇒ NO" needs a second step, "linear heavy pencils at every point ⇒ unbounded cap". That step
is false in characteristic 3, so it would also have to be prime-only. Scope: this shows insufficiency only at C ≥ 8 and
for c ≤ 1/5 (proved; ≈ 1/3 measured); it says nothing about C = 5, 6, 7. Conceptually it is one instance of the W19/W33
barrier (BARRIERS row 76 (wave 33): char-3 two-graph sets satisfy every characteristic-free counting axiom).

## 5. Where primality enters, and why the YES sets get through

| step | statement | characteristic | status on HPL |
|---|---|---|---|
| moments over all points | Lemma Σ/F, window σ_±(C) | free | gives HPL only for s ≥ (3+ε)q (V ∉ S) or s ≥ (2+ε)q (V ∈ S) |
| blocking + Jamison / Blokhuis–Brouwer | tangents ≥ 2q+1−s at essential points | free | Theorem A: HPL_in except in the band s = 2q+o(q) |
| Blokhuis 1994 | s ≥ 3(p+1)/2 | prime | Prop P2 (h_2 only); excludes s < 1.5p, below the band |
| Rédei / Lovász–Schrijver / lacunary on directions of S minus a pencil | needs excess < (p+1)/2 | prime | vacuous: excess = s − p ≥ (p+3)/2 by Blokhuis (W37 class H1, repeat) |
| missing: 2-fold Rédei covering (near-U3 centre ⇒ contradiction) | a two-graph through O ∈ S covering all non-vertical lines with loads in [1, C] | would be prime-only (TG is a char-3 counterexample) | open = W34-c3 c_B(p) → ∞ with O(1) defective columns |
| missing: 3-fold covering (HPL_out) | a three-graph over the pencil at V ∉ S | would be prime-only | open; false at p = 23, 41 for C = 6 |

At q = 9, 27, 81, 243 the YES sets pass every characteristic-free step:
- at the band point, they attain Theorem A/B with equality (one tangent, B–B slack 0);
- at V∞ they realise the two-graph exactly.
In prime planes the first prime-only tool needs s < 1.5p, below the band.

Exactly one step of the chain considered here uses q = p prime (Blokhuis, through Rédei's lacunary theorem with the (p+1)/2 gap). It acts
at the lower edge, |S| ≈ 1.5p. It does not act at |S| ≈ 2p, where Theorems A and B localise every possible failure of
HPL_in.

## 6. Data (two checkers sharing the GF tables of `hpl.py`, plus brute force at q ≤ 27; one core, nice 19, about 8 CPU-minutes in total; the review reproduced all numbers with fully independent code)

* `scripts/hpl.py`: GF(q) by tables (prime and 3^r, irreducible polynomial found by search) and PG(2,q).
  - Checker A: loads of all lines by table dot products.
  - Checker B: projection from V, with cross products normalised last-nonzero = 1 (A uses first-nonzero = 1),
    multiplicities by sorting.
  - `scripts/hcount.py` (checker A'): h_t by enumerating the points of every line of load ≥ 2.
  - `scripts/test_small.py`: A = B = brute force on random sets at q = 4, 5, 7, 8, 9, 27, plus field-axiom spot checks.
* `scripts/analyse_primes.py` → `out/primes_all.tsv`: 183 prime witnesses (the p ≤ 211 subset of the census's 214, C = 5..8,
  copied to `out/manifest_from_census.json`). Columns give the B–B slack, the Theorem A floors against actual minima, the
  V ∉ S minima of h_2, h_3, h_4 against Lemma F and Prop P2 floors, and checker agreement. B ran on all points for
  p ≤ 101 and on 600 sampled points plus every argmin above.
  **0 violations; A' = B everywhere checked.**
* `scripts/check_thmB.py` → `out/thmB_primes.txt`: Theorem A (sharp form), Theorem B (sharp form) and the band at every
  essential point of the 183 sets. The pencil profile is re-derived by projection at every essential point with h_4 ≤ 3
  and at 200 random essential points per set. **0 failures; 0 essential points with h_4 ≤ 3.**
* `scripts/inS_stats.py` → `out/inS_stats.tsv`: min over essential V of h_4 and u, against R1 (3 uniform random sets of
  the same size, minimum over their points). Band rows (|s−2p| ≤ 8):

| p | C | s | s−2p | min h_4 (ess.) | R1 median | min u | R1 median u |
|---|---|---|---|---|---|---|---|
| 23 | 6 | 48 | 2 | 6 | 4 | 15 | 11 |
| 29 | 6 | 51 | −7 | 10 | 4 | 24 | 18 |
| 31 | 8 | 57 | −5 | 4 | 6 | 20 | 17 |
| 37 | 5 | 77 | 3 | 13 | 8 | 30 | 20 |
| 41 | 7 | 75 | −7 | 10 | 7 | 32 | 24 |
| 43 | 8 | 81 | −5 | 8 | 8 | 26 | 26 |
| 53 | 8 | 105 | −1 | 14 | 12 | 42 | 31 |
| 71 | 7 | 147 | 5 | 16 | 18 | 48 | 41 |

* `scripts/yes_sets.py` → `out/yes_sets.txt` and `scripts/translate_family.py` → `out/translate_family.txt`: the TG sets
  at q = 9, 27, 81, 243. Each has s = 2q, C = 4, B–B slack 0, h_4 = 0 at exactly two essential points (origin and ideal
  point, profile a_1 = a_2 = 1, a_3 = q−1, u = 2) and at V∞ ∉ S. Also the Theorem C family and random-collineation unions.

## 7. Labels

* SOLID: Theorems A, B, C and Prop P2. A, B, C are characteristic-free and elementary given Blokhuis–Brouwer; C also uses
  the existence of TG at q = 3^r (W33-type1n). The refutations of HPL_out at p = 23, 41 (re-verified; a repeat of the
  census and W47). The reduction, as two implications: h_4(V) ≤ h at essential V ⇒ u(V) ≤ 2 + (C−2)h and
  |s − 2q| ≤ (C−3)h + 1; conversely h_4 ≤ u trivially.
* HEURISTIC: the V ∈ S data are mildly above R1 (154/183 above the median, ratio 1.18); R1 is not a blocking null,
  compares all points with essential points, 3 reps: inconclusive.
* REFUTED: HPL_out(c) for all p at any fixed c > 0 (p = 23, 41), and "heavy pencils ⇒ contradiction" as a
  characteristic-free step at C ≥ 8 (Theorem C). Not refuted: essential-point HPL_in (U3 at (11, 5) is at a
  non-essential point).
* NOT TESTED: asymptotic HPL; h ≥ c log p (no data can test it); U3 at (11, 5) (cited from W38, not re-verified).
* Novelty: Theorem A is a near-repeat (W14-tangents-identity (T) + Blokhuis–Brouwer, W1-A15 T3, W42-loweredge-2p BB
  row). Theorem B's near-U3 form and the explicit Theorem C family were not found in the repo / literature read; each is
  a short consequence of known results, and Theorem C is an instance of BARRIERS row 76 (wave 33). §5 / item 6 repeat BARRIERS
  row 58 (wave 30) and the W42 conclusion.

## 8. Reproduction

From `scripts/` (one core, nice 19):
- `python3 test_small.py`
- `python3 analyse_primes.py ../out/manifest_from_census.json ../out/primes_all.tsv 211 101`
- `python3 check_thmB.py ../out/manifest_from_census.json 211`
- `python3 inS_stats.py ../out/manifest_from_census.json 211 3`
- `python3 yes_sets.py 81 9 27 81`
- `python3 translate_family.py 9 27 81 243`

Outputs are small (< 100 kB in total).

## 9. TRIED_LOG entry draft

### W50-heavy-pencil-lemma — Heavy-pencil lemma h_4(V) ≥ cp, theory lens: Blokhuis–Brouwer at essential points, near-U3 reduction, insufficiency family
- **Wave / dir:** wave 50, `2026-12-13_wave50_heavy_pencil_lemma/` (memo.md; scripts/hpl.py, hcount.py, test_small.py, analyse_primes.py, check_thmB.py, inS_stats.py, yes_sets.py, translate_family.py; out/)
- **Direction:** NO (structure lemma at one pencil); theory companion of W50-heavy-pencil-census.
- **Method & exact parameters:**
  - Split HPL into V ∈ S (essential, WLOG minimal) and V ∉ S.
  - Combined the pencil count with Blokhuis–Brouwer (tangents ≥ 2q+1−s at essential points) and with Blokhuis 1994.
  - Audited the Rédei / lacunary step on the light-pencil normal form.
  - Built an insufficiency family in PG(2,3^r).
  - Two checkers sharing field tables (dot-product enumeration and projection, different normalisations) on the 183
    census prime witnesses with p ≤ 211
    (23 ≤ p ≤ 211) and on TG / unions at q = 9, 27, 81, 243; R1 controls. About 8 CPU-min.
- **Outcome:**
  - SOLID: Theorem A, (C−2)h_3 ≥ max(q−1, s−q−1) and (C−3)h_4 ≥ max(2q−1−s, s−2q−1) at essential V ∈ S, in every
    Desarguesian plane (near-repeat: W14 (T) + Blokhuis–Brouwer, W1-A15 T3, W42). So HPL_in(c) can fail only if
    |s − 2q| ≤ (C−3)cq + 1.
  - SOLID: Theorem B, u(V) = #(lines of load ≠ 3) ≤ 2 + (C−2)h_4(V). So a small h_4 at V ∈ S means a near-U3 centre
    (W38 shape with O(1) defects).
  - SOLID: Theorem C, T = TG ∪ (TG + (0,1)) ⊂ PG(2,3^r) is a (1..8)-set of size 4q−3 with h_4 ≥ (q−6)/5 at every
    point (measured ≈ q/3 up to q = 243; TG for all 3^r by W33-type1n). At C ≥ 8, c ≤ 1/5, heavy pencils everywhere are
    compatible with bounded cap; an instance of BARRIERS row 76 (wave 33).
  - SOLID: Prop P2 (prime, via Blokhuis), h_2(V) ≥ (p+1)/(2(C−1)) for V ∉ S; this is the only pencil floor that uses
    primality.
  - Re-verified: HPL_out false at p = 23, 41 (C = 6, h_4 = 0). HPL_in is false only at the non-essential U3 point
    (W38, (11, 5)); essential-point HPL_in has no known prime counterexample (min 0.129p, p ≤ 19 unchecked).
  - TG attains A and B with equality (one tangent, B–B slack 0, h_4 = 0 at origin and ideal point; the local profile
    exists in every odd q, Remark B1).
  - DATA: no essential point with h_4 ≤ 3 in 183 prime witnesses (min 0.129p), mildly above R1 (154/183, ratio 1.18),
    inconclusive (R1 not comparable).
  - The Rédei/LS step is vacuous after Blokhuis (W37 H1, repeat).
- **Why it stopped:** HPL reduces characteristic-free to "no near-U3 centre in S / no near-three-graph pencil off S at
  |S| ≈ 2p". These are the open two- and three-graph statements (W34-c3, W47), and TG realises both in char 3. HPL is
  also insufficient for NO (Theorem C).
- **Untried variants:**
  - A prime-only "2-fold Rédei covering" lemma for two-graphs through a point of S with o(p) defective columns (this is
    exactly what HPL_in needs).
  - Certified SAT for near-U3 centres with u ≤ 2 at p = 13..19, C = 5, 6 (extends W38 U3 / U3m1).
  - An analogue of Blokhuis–Brouwer for points outside S (tangent count through V ∉ S), which would play Theorem A's role
    for HPL_out.
