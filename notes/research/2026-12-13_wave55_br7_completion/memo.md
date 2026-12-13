# Wave 55 — BR-7: completion functionals for Blokhuis, Szőnyi directions and Szőnyi–Weiner mod p

Status: research memo, reviewed (review.md); GO as a closure memo for BR-7 after edits 1–9, NO-GO as a route: Prop 0 is a trivial repeat, Prop D2 is the classical x³ Rédei example, Baer(9) −2 is Bruen's bound, Szőnyi–Weiner is not prime-specific (vacuous at primes by W42 Cor D1), and "NT minimal" is false.
Review edits 1–9 applied (2026-12-13). Labels: **[solid]** proved here (elementary); **[solid mod X]** proved from the
cited theorem X; **[data]** own computation (HiGHS MILP via scipy, time-limited, `[lo,hi]` = not closed);
**[heuristic]**; **[refuted]** / **[killed]**.
Scripts in `scripts/` (run from `scripts/`), outputs in `out/`. CPU: at most two processes, nice 19, about 60
core-minutes in total.

Brief: wave-51 gap audit §4 BR-7 (cell E7). Mandatory controls (lesson of the BR-1 refutation): the bare
near-triangle of full pencils (NT) in every plane, and random sets matched by pencil-degree profile (DM), next to
size-matched near-triangles (NTm) and uniform random sets (RW). Kill criterion (from the brief, fixed before the
runs): a gap between witnesses and controls, or between char 3 and primes, that NT or DM reproduces is killed.

---

## 0. Summary

* **Prop 0 [solid mod the theorems; trivial REPEAT of W55-D3 Prop 1 / W51 Prop B / W37 Result A / W31 Prop 2.1].**
  For the Blokhuis bound 3(p+1)/2 and Szőnyi's k ≤ 2N − 3 the completion slack σ is ≥ 0 at a prime for *every*
  object, not only for derived ones. So "σ(Y(S)) < 0 for every (1..C)-set S" has no true instance at primes where
  (1..C)-sets exist. As the W55-D3 review notes, this holds for the last step of every proof by contradiction, so it
  does not by itself show circularity. Szőnyi–Weiner is **not** prime-specific (arXiv 1901.09649 Thm 1.1 holds for
  all q = p^h > 17), and F3's δ_SW is a distance with no threshold f(p), so Prop 0 applies to F3 only through W42
  Cor D1 (for p ≥ 2C⁴ the number of non-k lines exceeds √(p/2)(p+1), so SW never applies). At primes, a measured
  σ ≥ 0 carries no information. Only two things could: witnesses being *systematically closer to tightness* than
  controls (then a stability theorem could take over), or a char-3 violation that NT and DM do *not* reproduce.
* **F1, Blokhuis (t = 1)**, two functionals on all load classes T_j, D, T_{≥2}, T_{≤2}, for the witnesses at
  q = 7, 11, 13, 17, 19, 23, 29 and S_A(9), Baer(9), unital(9), S_A(27): add-completion σ_add = |W| + β(W) − 3(q+1)/2 and
  inner optimum σ_in = μ(W) − 3(q+1)/2 (μ = smallest full-pencil-free covering subset of W).
  * σ_add is vacuous (|W| > 3(q+1)/2) except on small classes. On small classes the witness value equals the DM value
    within 0–3 (0–2 at q ≤ 13; Klein T₄ 3 vs 5 and Klein T₃ vs D differ by 3, with the DM histogram unmatched,
    L1 = 40 and 56); the earlier count "39 of 41 within 0–2" was not verified by the review and is withdrawn.
  * σ_in saturates on dense classes: 0 at p = 7 (projective triangle) and −2 at q = 9, which is Bruen's bound
    q + √q + 1 = 13 for square q (dual Baer subplane). RW and DM give the same values.
  * Two apparent witness-vs-DM gaps exist, and both are explained by elementary facts, not by characteristic:
    (i) σ_in(T₁) on the witnesses (20, [20,22], [33,34] at p = 19, 23, 29, vs DM [9,13], [3,15], [3,25]) is
    **Prop T**: μ(T₁(S)) ≥ |S| in every plane. Here the witness is *farther* from Blokhuis-tightness than DM, the wrong
    direction for a route, so it was never a candidate signal. (ii) The small T₃ completion of S_A(27) (12 vs RW
    27–31) is reproduced exactly by the two-pencil sub-near-triangle control: σ_add = 2(q−1) + 2 − 1.5(q+1) =
    q/2 − 1.5 = 12 in every plane (3 at q = 9). D(S_A(27)) = NT, with σ_add = 37 and σ_in = 12 for both. **Killed.**
* **F2, Szőnyi directions**: ν_N = largest non-collinear k-subset (k ≤ q) of S∖ℓ with all directions in some N-set;
  σ_dir = 2N − 3 − ν_N.
  * At primes (q = 7, 11, 13; partial 17) the witness values equal the RW and DM values at every N
    (p = 11: W 0/2/2, RW 0/2/2, DM 0/2/2; p = 13: W 0/1/2/4, RW 0/1/2/[3,4], DM 0/0/2/[2,4]). Small N is trivially
    tight for every set (3 points, 3 directions).
  * In char 3, σ_dir < 0 for S_A(9) (−4) and Baer(9) (−4), and **also** for NT (−2), RW (−1 or −3) and DM (−2). At q = 9
    the theorem fails for every set of this size, through AG(2,3)-type pieces, so q = 9 is uninformative. S_A(q) has
    σ_dir((q−1)/2) = −4 for all q = 3^h (Prop D2: the graph of x³, the classical Rédei-type x^p example). At q = 27 no
    controls were run: that cell is explained by construction (D2), not control-killed.
  * Caveats: collinear U are excluded only on lines with > 2N − 3 points of A, so the computed σ_dir can be below the
    true value for N ≤ (C+3)/2; only 4 lines ℓ are sampled. Partial repeat of W31 (ν ≤ 3 on about 3,300 prime flags).
* **F3, Szőnyi–Weiner mod p**: δ_SW = least number of point-weight changes giving a k-mod-r multiset (r = char).
  * NT has δ_SW ≤ 3 in every plane (distance to the sum of its three lines). It is the smallest value only among the
    prime-plane lower bounds; Baer, unital and DM-Baer have δ_SW = 0 < 3 at q = 9.
  * At primes p > C every (1..C)-set has δ_SW ≥ (N − max_j t_j)/(q+1) (Prop F3(b), a repeat of W47 Prop 3.1 / W42
    Prop D). Only histogram-determined counting bounds are compared at primes, so DM (same histogram) is equal by
    construction; no exact prime δ_SW is known (the q = 7 ILP gave [6, 57]). Baer/unital have δ = 0 mod 3 (4 ≡ 1
    mod 3); the Baer DM control is forced to be a Baer subplane, so it is not independent. This is the "char ≤ C vs
    char > C" phenomenon, not primality, and SW is vacuous at primes by W42 Cor D1. **Killed.**
* **ROUTE TO PROOF: no.** At primes the BR-7 lemmas have no true instance (Prop 0, a repeat). No prime witness is
  closer to completion-tightness than its control. The char-3 signals are Bruen's bound, the classical x³ Rédei
  example and the 4 ≡ 1 (mod 3) mechanism; the F3 prime comparison holds by construction and SW is vacuous at primes
  by W42 Cor D1. This matches the audit's ranking ("all three expected to die").

---

## 1. Setting

S ⊂ PG(2,q) with 1 ≤ n_L := |L ∩ S| ≤ C for every line L; t_j = #{L : n_L = j}; T_j = {L : n_L = j};
D = T_2 ∪ … ∪ T_{C−1}; N = q² + q + 1. A *dual blocking set* is a line set covering every point; it is *nontrivial*
if it contains no full pencil.

Sets (`scripts/common.py`): prime witnesses q7_cap4 (16 points), q11_cap4_Klein (21), q13_cap5 (29), q17_cap5 (44),
q19_cap5 (50), q23_cap5 (56), q29_cap5 (78, Singer orbit set); char 3: S_A(9) (18), Baer subplane PG(2,3) ⊂ PG(2,9)
(13), Hermitian unital (28), S_A(27) (54). All have C = 4, except the prime sets at q ≥ 13 (C = 5).

Controls, for every derived object Y of every set:
* **NT**: lines: the pencils at V, H, O minus the sides VH, HO (3q − 2 lines; equal to D(S_A(q)) by W55-D3 Lemma 2a).
  Points: the dual, three non-concurrent lines minus two vertices (3q − 2 points).
* **NTm**: random subset or superset of NT of size |Y|.
* **RW**: uniform random set of size |Y|.
* **DM**: random set of size |Y| with the *same degree histogram*: for line sets the histogram of d_Y(P), for point
  sets the line-load histogram. It is produced by annealing on swaps and the residual L1 distance is reported. The
  match is exact (L1 = 0) in most line cases at q ≤ 19. It is poor at q = 27 and for point sets beyond q = 13, where
  matching the load histogram amounts to constructing another (1..C)-set. That is a limitation of this control.

## 2. Prop 0: BR-7 lemmas have no true instance at primes [solid mod theorems; trivial repeat]

Let 𝒯 be one of: nontrivial dual blocking sets (Blokhuis 1994: ≥ 3(p+1)/2 lines); non-collinear k-sets of AG(2,p),
k ≤ p, determining ≤ N directions (Szőnyi 1996: k ≤ 2N − 3); k-mod-p multisets far from sums of lines
(Szőnyi–Weiner 2018; not prime-specific, Thm 1.1 holds for all q > 17, and it has no threshold f(p) for δ_SW). For a
derived object Y, define σ(Y) = (size of the cheapest 𝒯-object built from Y) − f(p).

**Prop 0 (trivial; repeat of W55-D3 Prop 1 / W51 Prop B / W37 Result A / W31 Prop 2.1).** At every prime p (p ≥ 7
for Ball-type uses), for the Blokhuis and Szőnyi bounds, σ(Y) ≥ 0 for every Y of the right kind, so the following
are equivalent: (a) σ(Y(S)) < 0 for every (1..C)-set S of PG(2,p); (b) PG(2,p) has no (1..C)-set.

*Proof.* The cheapest completion is a 𝒯-object, so the theorem gives σ ≥ 0. Then (a) can hold only vacuously. ∎

So a BR-7 route needs a structure step "S is a (1..C)-set ⇒ Y(S) has a completion beating the theorem". Like the
last step of any proof by contradiction, that step has no true instance at primes; Prop 0 does not by itself show the
route is circular. For F3 the corresponding statement is W42 Cor D1. Data can only show (i) whether witnesses are closer to tightness than controls,
and (ii) whether char-3 YES sets violate in a way the controls do not.

## 3. F1: Blokhuis completion (`scripts/f1_blokhuis.py`, `out/f1_q7_q11_q9.txt`, `out/f1_q13_q29.txt`)

β(W) = least number of lines outside W making W ∪ A a nontrivial dual blocking set ("pencil" if W already holds a full
pencil). μ(W) = least size of a nontrivial dual blocking subset of W ("nocover" if W misses a point).
σ_add = |W| + β − 3(q+1)/2 and σ_in = μ − 3(q+1)/2 (MILP, 6–10 s per call).

**Prop T [solid, trivial, every plane].** If T₁(S) contains a dual blocking set B, then |B| ≥ |S|. Hence
σ_in(T₁) ≥ |S| − 3(q+1)/2.
*Proof.* Each tangent meets S in exactly one point, and every point of S must be covered. ∎
It is tight on every witness where T₁ covers (q7: 4 = 16 − 12; Klein: 3 = 21 − 18; p = 19: 20).

**Prop F1-vac [solid].** σ_add(W) ≥ |W| − 3(q+1)/2. For C ≥ 5 most load classes have Θ(q²) lines (data), and then
σ_add is just a size count.

Data (selection; W / NT / NTm / RW / DM):

| set | family | \|W\| | σ_add | σ_in |
|---|---|---|---|---|
| q7 | T₂ | 9 | 1 / 7 / 1 / 2 / 1 | nocover / 2 / nc / nc / nc |
| q7 | D | 22 | 10 / 7 / 10 / 11 / 10 | 2 / 2 / 1 / nc / 2 |
| q7 | T≤2 | 32 | 20 / 7 / 20 / pencil / 20 | 0 / 2 / 0 / 0 / 0 |
| Klein 11 | T₄ | 21 | 3 / 13 / 6 / 9 / 5 | 3 / 4 / nc / nc / nc |
| q13 | T₄ | 15 | 5 / 16 / 5 / [4,5] / 5 | nc |
| q19 | T₄ | 50 | 26 / 25 / 23 / 27 / 26 | nc |
| q23 | T₃ | 77 | 47 / 31 / 41 / 45 / 46 | nc / 10 / 9 / nc / nc |
| q19 | T₁ | 123 | 93 / 25 / 93 / 93 / 93 | **20** / 8 / [−2,6] / [1,10] / [9,13] |
| q23 | T₁ | 210 | 174 / … / 174 | **[20,22]** / 10 / [−11,9] / [−3,14] / [3,15] |
| q29 | T₁ | 273 | 228 / … / 228 | **[33,34]** / 13 / [−14,12] / [0,25] / [3,25] |
| S_A(9) | D | 25 | 10 / 10 / 10 / 13 / 11 | 3 / 3 / 3 / nc / nc |
| S_A(9) | T≤2 | 59 | pencil | −2 / 3 / −2 / −2 / −2 |
| Baer(9) | T₄ | 13 | −2 / 10 / 4 / 3 / **−2** | −2 / 3 / nc / nc / **−2** |
| S_A(27) | D | 79 | **37 / 37** / 37 / 46 / 47 | **12 / 12** / 12 / nc / nc |
| S_A(27) | T₃ | 52 | 12 / 37 / 19 / [27,31] / [26,30] | nc |

Reading:
* **Small classes at primes.** The witness σ_add equals DM within 0–3 (q7 T₂–T₄: 1, 3, 2 vs DM 1, 3, 2, confirmed by
  the review's own MILP; q13 T₃–T₅: 11, 5, 6 vs 10, 5, 6; q17/19/23 T₂–T₅ within 0–3). It is never below DM by more
  than 2, except Klein T₄ (3 vs 5; there the DM histogram is not matched, L1 = 40); Klein T₃ and D differ by 3 (19 vs
  16, DM unmatched, L1 = 56). The completion number is a set-cover number of the uncovered
  points, and the degree histogram essentially fixes it.
* **σ_in on dense classes** is 0 at p = 7 for W, NTm, RW and DM alike (each contains a dual projective triangle). At
  q = 9 it is −2 (a dual Baer subplane, 13 lines) for W, NTm, RW and DM alike: Bruen's bound q + √q + 1 for square
  q, a classical fact.
* **The two gaps, both killed.**
  (i) The large witness σ_in(T₁) at p = 19, 23, 29 is Prop T (|S| − 1.5(q+1) = 20, 20, 33, met almost exactly). It
  holds in every plane (S_A(27): [12,23] with |S| − 42 = 12), so it is a size identity, not a prime effect, and the
  witness is farther from tightness than DM (the wrong direction for a route).
  (ii) S_A(27): D is exactly NT, and σ_add and σ_in coincide with NT's (37 and 12). The small σ_add(T₃) = 12 comes from
  T₃ being two almost-full pencils (vertical lines x = c, c ≠ 0, and the lines y = mx, m ≠ 0, by W55-D3 Lemma 2a), a
  sub-near-triangle. The exact control is the two-pencil configuration: σ_add = 2(q−1) + 2 − 1.5(q+1) = q/2 − 1.5 = 12
  in every plane (T₃ ∪ {x = 0, y = 1} is a nontrivial dual blocking set of 54 lines). This is the BR-1
  pencil-concentration mechanism. Baer T₄ is the dual Baer subplane itself, σ = −2 is Bruen's bound, and the exact DM
  control (L1 = 0) is forced to be a dual Baer subplane (a 13-line set with all point degrees in {1, 4} is one), so
  it is the witness up to collineation, not an independent control.
* Covering top classes (Klein T₄, q29 T₄: σ_in = 3, 35, with the controls not covering) come from the large
  stabilisers (PSL(2,7) and Singer). They are not prime-only (W46/W49 symmetry-matched controls).

## 4. F2: Szőnyi direction completion (`scripts/f2_directions.py`, `out/f2_q7_q13.txt`, `out/f2_q17_q27.txt`)

For a line ℓ, A = X ∖ ℓ, ν_N = max |U| (U ⊆ A, |U| ≤ q, U not inside a line), with all directions of U inside some
N-subset of ℓ. σ_dir(N) = 2N − 3 − ν_N, minimised over ℓ ∈ {a max-load line, a min-load line, a random line, the
line (1:0:0)}. N ∈ {⌊(C+4)/2⌋, ⌊(C+6)/2⌋, (q−1)/2, (q+1)/2}, MILP with 6–10 s per call. The collinear exclusion is
imposed only on lines that could carry a violating collinear set (> 2N − 3 points of A). Collinear U of size ≤ 2N − 3
are therefore allowed, so the computed σ_dir can be below the true value (pulled toward 0) whenever N ≤ (C+3)/2;
this compresses differences in the nonnegative range at N = 4, 5. Szőnyi: σ_dir ≥ 0 at primes.

**Prop D1 [solid].** σ_dir(3) = 0 for every set with three non-collinear points off ℓ (a triangle determines 3
directions). Small N is tight for everything, so only N ≈ q/2 is informative.

**Prop D2 [solid, classical]** (the Rédei-type x^p example with (q−1)/(p−1) directions, Blokhuis–Ball–Brouwer–
Storme–Szőnyi 1999, Ball 2003; in the repo in W31 (BARRIERS row "x³-completion q = 27: ν = 14") and W35). For q = 3^h, let G = {(x, x³)} ⊂ S_A(q) and ℓ = ℓ∞. G determines exactly the directions
{(a−b)² : a ≠ b} (the nonzero squares), so (q−1)/2 directions with k = q. Hence
σ_dir((q−1)/2) ≤ q − 4 − q = −4. Since |U| ≤ q (the cap in the definition), it is exactly −4 at N = (q−1)/2. At q = 9 the MILP returns −4; at
q = 27 the solver interval [−4, 14] was left open and Prop D2 closes it at −4.

Data (σ_dir at the listed N; W / NT / NTm / RW / DM):

| set | N | W | NT | NTm | RW | DM |
|---|---|---|---|---|---|---|
| q7 | 3, 4 | 0, 0 | 0, 0 | 0, 0 | 0, 0 | 0, 0 |
| Klein 11 | 4, 5, 6 | 0, 2, 2 | 0, [−3,2], [−1,2] | 0, 0, 1 | 0, 2, 2 | 0, 2, 2 |
| q13 | 4, 5, 6, 7 | 0, 1, 2, 4 | open | [−5,0], [−3,0], 0, 0 | 0, 1, 2, [3,4] | 0, 0, 2, [2,4] |
| q17 | 4, 5, 8, 9 | all open (6 s limit), intervals identical across W/RW/DM | | | | |
| S_A(9) | 4, 5 | **−4, −2** | −2, 0 | −2, 0 | −1, 1 | −2, 0 |
| Baer(9) | 4, 5 | **−4, −2** | −2, 0 | −1, 1 | −1, 1 | 0, 2 |
| unital(9) | 4, 5 | −1, 1 | −2, 0 | −3, −1 | −3, −1 | −2, 0 |
| S_A(27) | 13 | −4 (Prop D2) | — | — | — | — |

Reading:
* **Primes.** The witness equals RW and DM (Klein: identical; q13: W ≥ DM at every N), on 4 sampled lines and with
  the collinear-relaxation caveat above. Partial repeat of W31 (ν ≤ 3 on about 3,300 prime flags). No witness is
  closer to Szőnyi-tightness than a random set of its size. A stability route (near-tight ⇒ projective-triangle-like ⇒ a line
  with ≫ C points) therefore has no input.
* **q = 9.** The bound fails for *every* family, controls included (an AG(2,3) piece gives 9 points with 4
  directions). S_A(9) and Baer are 2–3 units deeper than NT/DM, but the sign of the violation is reproduced by NT,
  NTm, RW and DM, so q = 9 cannot discriminate (uninformative). The extra depth is the q-point subfield/additive graph
  that defines the construction (Prop D2): the "additive structure" fact of wave 33, already in the repo. At q = 27
  no controls were run; that cell is explained by construction (D2), not killed by the NT/DM criterion.

## 5. F3: Szőnyi–Weiner mod p (`scripts/f3_bounds.py`, `out/f3_bounds.txt`; ILP attempt `out/f3_ilp_attempt_q7.txt`)

r = char F_q. δ_k(X) = least number of points whose (integer, mod r) weight must change so that every line has weight
≡ k (mod r); δ_SW = min_k δ_k.

**Prop F3 [solid; (b) repeats W47 Prop 3.1 / W42 Prop D].** (a) δ_k(X) ≥ #{L : n_L ≢ k (mod r)}/(q+1), since each changed point is on q+1 lines.
(b) If r = p > C, the residues 1..C are distinct, so for a (1..C)-set δ_SW ≥ (N − max_j t_j)/(q+1) = Θ(q) whenever
max_j t_j ≤ (1 − c)N.
(c) δ_SW(NT) ≤ 3 in every plane: give the three vertices weight 2, and the result is the multiset sum of three lines,
≡ 3 mod r on every line.
(d) If all loads are ≡ 1 mod r (Baer and unital at q = 9: loads 1, 4), then δ_SW = 0.

Data (lower..upper bound; W / NT / RW / DM): q7 5..16 / 3 / 6..14 / 5..16; Klein 5..21 / 3 / 8..21 / 6..21;
q13 8 / 3 / 9 / 8; q17 12 / 3 / 13 / 13; q19 13 / 3 / 15 / 14; q23 15 / 3 / 18 / 16; q29 20 / 3 / 23 / 22 (lower bounds);
S_A(9) 3..18 / 3 / 6..16 / 4..18; Baer 0 / 3 / 6..13 / **0** (DM exact); unital 0 / 3 / 5..22 / 3..26; S_A(27) 3..54 / 3 / 18..54 / 12..54.
The exact syndrome-decoding ILP did not close at q = 7 (20 s per residue MILP, 3 residues per set, about 180 s per
witness row; interval [6,57], lower bound 6 > counting bound 5); the run then crashed on a set where every residue
timed out without an incumbent (traceback at the end of `out/f3_ilp_attempt_q7.txt`; the script now skips that
case). So only bounds are used.

Reading: at primes only histogram-determined counting bounds are compared; DM matches the load histogram, so its
bound equals the witness bound by construction, and no exact prime δ_SW is known. The lower bounds 20, 15 at
p = 29, 23 are below q + 1 − C = 25, 19, so they do not even place the witnesses "far". NT = 3 is the smallest value
only among prime-plane lower bounds; "NT smallest of any set tested" is false (Baer, unital and DM-Baer have 0 < 3 at
q = 9; S_A(9), S_A(27) have lower bound 3). The char-3 zeros are the 4 ≡ 1 (mod 3) mechanism (Theorem C3 / W47
Prop 3.1); the Baer DM control is forced to be a Baer subplane. SW is not prime-specific (Thm 1.1 for all q > 17) and
is vacuous at primes by W42 Cor D1. The functional separates char ≤ C from char > C, not primes (cf. W52: a proof may
still assume char > C). **Killed.**

## 6. Verdict

| functional | prime witnesses vs DM | char-3 signal | reproduced by | status |
|---|---|---|---|---|
| Blokhuis σ_add | equal (0–3) | none beyond NT (S_A(27) D = NT exactly; T₃ = two-pencil value q/2 − 1.5) | NT, two-pencil control | killed |
| Blokhuis σ_in | equal or above; T₁ gap = Prop T (witness farther from tightness) | −2 at q = 9 (Bruen) | RW, DM (DM-Baer forced) | killed |
| Szőnyi σ_dir | equal (4 lines, relaxed collinearity) | −4 (S_A, Baer) | NT/RW/DM violate too at q = 9 (−1..−3); q = 27 by construction (D2) | killed |
| SW δ_SW | bounds equal by construction (histogram), Θ(q) (Prop F3b = W47 Prop 3.1); no exact prime value | 0 (Baer, unital) | DM-Baer (forced); SW vacuous at primes (W42 Cor D1) | killed |

All three BR-7 instances die as the audit expected. Novelty (corrected, review edit 1): Prop 0 is a repeat of W55-D3
Prop 1 / W51 Prop B / W37 Result A / W31 Prop 2.1 (with the "overstated interpretation" caveat of the W55-D3
review); Prop D2 is the classical x^p Rédei example (BBBSS 1999), already in W31 and W35; Prop F3(b) is W47 Prop 3.1 /
W42 Prop D, and W42 Cor D1 is the actual SW-side kill. Only Prop T, F3(c) and the exact two-pencil value
σ_add = q/2 − 1.5 were not found in the repo / literature read, and they are trivial. Every char-3 deviation is a known
construction mechanism (subfield or additive graph, Bruen's bound, 4 ≡ 1 mod 3, pencil concentration).

**ROUTE TO PROOF: no.** At primes the BR-7 lemmas have no true instance (Prop 0, a repeat of W31/W51/W55-D3). No prime
witness is closer to completion-tightness than its control. The char-3 signals are Bruen's bound, the classical x³
Rédei example and the 4 ≡ 1 (mod 3) mechanism; the F3 prime comparison holds by construction and SW is vacuous at
primes by W42 Cor D1.

Limitations: the MILPs are time-limited at q ≥ 13 (σ_in on dense classes and σ_dir at q ≥ 17 are intervals). DM is
only approximately matched at q = 27 and for point sets at q ≥ 17. F3 rests on bounds, not exact values. F2 was not
run on the prime sets beyond q = 17 (budget).

## 7. Reproducibility

From `scripts/`: `python3 f1_blokhuis.py 11 10` (q ≤ 11 and q = 9 sets), `python3 f1_blokhuis.py 29 6 13`;
`python3 f2_directions.py 13 6`, `python3 f2_directions.py 27 6 17 q17_cap5,S_A(27)` (stopped by hand during S_A(27));
`python3 f3_bounds.py`; `python3 f3_szonyi_weiner.py 11 20` (exact ILP, 20 s per residue MILP, about 180 s per
witness row; did not close at q = 7, and the original run crashed afterwards, see §5). Random seeds are fixed
in each script. `plane.py` is copied from W55-D3 (itself from the wave-51 audit).

---

## TRIED_LOG entry and BARRIERS row (as recorded, review corrections applied)

### W55-BR7-completion — Completion functionals for Blokhuis (t = 1), Szőnyi directions, Szőnyi–Weiner mod p, with NT and degree-matched controls
- **Wave / dir:** wave 55, `2026-12-13_wave55_br7_completion/` (memo.md, review.md; scripts/common.py, plane.py, f1_blokhuis.py, f2_directions.py, f3_bounds.py, f3_szonyi_weiner.py; out/f1_*.txt, f2_*.txt, f3_*.txt)
- **Direction:** NO (wave-51 brief BR-7, cell E7)
- **Method & exact parameters:**
  - F1: σ_add = |W| + β − 1.5(q+1) (β = cheapest addition to a nontrivial dual blocking set) and σ_in = μ − 1.5(q+1) (μ = smallest nontrivial dual blocking subset of W), for W ∈ {T_j, D, T≥2, T≤2}.
  - F2: σ_dir(N) = 2N − 3 − ν_N, ν_N = largest non-collinear k ≤ q subset of S∖ℓ with directions in an N-set; 4 sampled lines ℓ, N ≈ (C+4)/2 … (q+1)/2; collinear U excluded only on lines with > 2N − 3 points.
  - F3: δ_SW = point-weight distance to a k-mod-r multiset (counting lower bound, explicit upper bounds; exact ILP attempted at q = 7, 180 s, [6, 57]).
  - Sets: witnesses q = 7, 11 (Klein), 13, 17, 19, 23, 29 (Singer); S_A(9), Baer(9), unital(9), S_A(27). Controls: NT (near-triangle of pencils and its point dual), NTm, RW, DM (degree-histogram annealed). HiGHS MILP, 6–10 s per call, about 60 core-min; review about 5 core-min with independent code.
- **Outcome:** CLOSED (BR-7). Review verdict GO as a closure memo after edits 1–9, NO-GO as a route.
  - REPEAT, trivial (Prop 0): slack ≥ 0 at primes for every object, so a BR-7 lemma has no true instance at primes (W55-D3 Prop 1 / W51 Prop B / W37 Result A / W31 Prop 2.1); not by itself a proof of circularity.
  - CLASSICAL (Prop D2): the graph of x³ in S_A(3^h) determines exactly the nonzero squares, σ_dir((q−1)/2) = −4: the Rédei-type x^p example (Blokhuis–Ball–Brouwer–Storme–Szőnyi 1999), already in W31 and W35.
  - SOLID, trivial, not found in the repo / literature read: Prop T (μ(T₁(S)) ≥ |S|; the T₁ gap has the witness farther from tightness than DM, never a signal), F3(c) δ_SW(NT) ≤ 3, and the exact two-pencil control σ_add = q/2 − 1.5 (= 12 for S_A(27) T₃). F3(b) repeats W47 Prop 3.1 / W42 Prop D.
  - DATA: at primes the witnesses equal DM within 0–3 on σ_add (Klein T₄ 3 vs 5 with DM unmatched) and equal RW/DM on σ_dir. Char 3: D(S_A(27)) = NT; Baer(9) −2 is Bruen's bound, and its L1 = 0 DM control is forced to be a Baer subplane (not independent). F2 at q = 9 is uninformative (every set violates); the S_A(27) −4 is explained by construction (D2), not control-killed; computed σ_dir may be below the true value for N ≤ (C+3)/2.
  - F3: Szőnyi–Weiner is NOT prime-specific (arXiv 1901.09649 Thm 1.1, all q > 17) and vacuous at primes by W42 Cor D1. The F3 prime comparison is between histogram-determined counting bounds (DM equal by construction); no exact prime δ_SW is known. "NT minimal" FALSE: Baer, unital and DM-Baer give δ_SW = 0 < 3.
  - ROUTE TO PROOF: no.
- **Why it stopped:** pre-registered kill: every gap is reproduced by NT or DM, is a size identity, or is a classical char-3 mechanism (Bruen, x³ Rédei example, 4 ≡ 1 mod 3); no prime witness is closer to completion-tightness than its control, so no stability theorem gets an input. All completion functionals tried separate char ≤ C from char > C, never primes from prime powers.
- **Untried variants:** exact F2 at p = 17..29 with longer runs and a full collinear exclusion; completion to nontrivial blocking sets with a bounded-multiplicity restriction (the cap C imposed on the completion); non-Desarguesian planes of order 9, 16, 25, 27 as a prime / prime-power detector for these functionals.

BARRIERS_INDEX row:

| Route | Result | Memo |
|---|---|---|
| BR-7 completion functionals on load classes of witnesses vs near-triangle (NT) and degree-matched random (DM) controls: Blokhuis t = 1 (σ_add, σ_in), Szőnyi directions σ_dir, Szőnyi–Weiner mod-p defect δ_SW (wave 55) | CLOSED, NO-GO. Prop 0 (slack ≥ 0 at primes for every object) is a trivial repeat (W31, W37, W51, W55-D3). The prime witnesses sit at DM level on σ_add and σ_dir; the T₁ gap is the size identity Prop T, with the witness farther from tightness than DM. Char-3 signals are known: Bruen's bound (Baer(9) −2, its DM control forced to be a Baer subplane), the classical x³ Rédei example (Prop D2, σ_dir = −4; BBBSS 1999, W31, W35), the two-pencil value q/2 − 1.5 = 12 for S_A(27) T₃, and 4 ≡ 1 mod 3. F2 at q = 9 is uninformative (every set violates) and the q = 27 value is explained by construction, not by controls. Szőnyi–Weiner is not prime-specific (Thm 1.1 for all q > 17) and is vacuous at primes by W42 Cor D1; the F3 prime comparison is between histogram-determined bounds (DM equal by construction), no exact prime δ_SW is known, and "NT minimal" is false (Baer, unital and DM-Baer give δ_SW = 0 < 3). | 2026-12-13_wave55_br7_completion |
