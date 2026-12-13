# Wave 44: Sylvester–Gallai core and bounded-rich Kelly over F_p (W44-sg-core-bounded-kelly)

Status: research memo, reviewed (review.md); NO-GO as a route: (A) has no mechanism and cannot be tested at primes (it is implied vacuously by the NO answer there; the q = 9 data is not evidence either way); (B) contains Urzúa's open Question 3 (C = 3, = W4-fp-greentao Prop A) and the open complex bounded-rich SG finiteness problem, and already has a non-Hesse 19-point C = 3 sporadic at p = 11 (KSzT 2024, reproduced in review).

Review corrections applied (review.md edits 1–9): the consequence "(B) is false whenever C ≥ p" is withdrawn (the linearised families refute only the extension of (B) to F_{p^r} when char ≤ C; (B′) is a separate, stronger conjecture) (1); prior art Roulleau arXiv:2412.19334 and Kühne–Szemberg–Tutaj-Gasińska (KSzT) arXiv:2401.14766 cited, novelty of the linearised families and the cubic-subgroup characterisation withdrawn (only the odd-p, (p+1)-rich Φ was not found in the literature read) (2); repo repeats W4-fp-greentao Prop A, W28-p3-char0, W20-bmy-liftA, W21-height cited (3); f_11(3) ≥ 19 added, the Hirzebruch filter is one-sided (4); p = 113 core downgraded to ≥ 21 (5); only 6 of 20 large-set cores certified exact (6); (A) restated as unsupported, not refuted (7); p = 19 coverage stated (20 of 78 files) and the reviewer's full histograms added (8); spectrum identifications labelled heuristic, norms in T4(b), P3 restricted to subgroups and cosets (9).

**Original status line (superseded by the above):** route refuted as a route to #1159. Step (B) is reduced, by a solid Lefschetz-transfer argument, to an open char-0 problem (the folklore "Fermat is the only infinite SG family" conjecture) plus a control on non-liftable configurations.

Labels: **solid** (proof given or exact computation with OPTIMAL/INFEASIBLE status), **heuristic**, **refuted**.
Scripts: `scripts/`. Raw output: `out/`. All runs used CP-SAT (ortools 9.15) with 1 worker under `nice -n 19`, about 40 CPU-min in total. The code is self-contained: `scripts/pg2.py` has its own field tables (q prime, 8, 9, 25, 27) and does not import other repo code. It only reads repo witness files.

## 0. Definitions and targets

- A set T ⊂ PG(2,q) is **SG-free** if no line meets T in exactly 2 points. It is **C-rich** if every line meets T in at most C points.
- SGcore(S) = max |T| over SG-free T ⊆ S.
- (A) (field-agnostic forcing): every (1..C)-set S with |S| in the centre window (≈ 2q..Cq) and q ≥ q0(C) has SGcore(S) ≥ ε(C)·q.
- (B) (bounded-rich Kelly over F_p): for every prime p ≥ 5, every SG-free, C-rich, non-collinear T ⊂ PG(2,p) has |T| ≤ f(C).
- (B′) (a separate, stronger conjecture, not a correction of (B)): the same bound f(C) holds over every field F with char F = 0 or char F > C (Proposition 2 shows that char F ≤ C must be excluded from such an extension to prime-power fields).

The intended route was: (A) ∧ (B) ⇒ there is no (1..C)-set at the centre for large primes.

## 1. Solid results

**Lemma 1 (trivial bracket, solid).** maxload(S) ≤ SGcore(S) ≤ |S|. A collinear T is SG-free, so every SG-core has size at least the largest line load. When C = 3 and char ≠ 2, a non-collinear SG-free T has at least 9 points: it is an STS, so v ≡ 1, 3 mod 6 with v ≥ 7, and the Fano plane needs char 2.

**Proposition 2 (linearised SG families, solid).** Let q = p^r.
- (a) If p ≥ 3, then G_p = {(x, x^p) : x ∈ F_q} ⊂ AG(2,q) is SG-free with |G_p| = q. Every line meets it in 0, 1 or p points. (For r = 1, G_p is a line; non-collinear examples need r ≥ 2.)
- (b) If r ≥ 3, then Φ = {(x : x^p : x^{p²}) : x ∈ F_q^*} is SG-free with (q−1)/(p−1) points. Every line meets it in 0, 1 or p+1 points, and Φ is not contained in a line.

*Proof.*
- (a) Vertical lines meet G_p in 1 point. The line y = mx + b meets it in the roots of x^p − mx − b. These roots are a coset of ker(x ↦ x^p − mx), which is an F_p-subspace of dimension ≤ 1. So the count is 0, 1 or p.
- (b) A line uX + vY + wZ = 0 meets Φ in the projectivised nonzero kernel of the F_p-linear map x ↦ ux + vx^p + wx^{p²}. That kernel has F_p-dimension ≤ 2, so the line contains 0, 1 or p+1 points. If Φ were contained in a line, a nonzero polynomial of degree p² < q would vanish on all of F_q, which is impossible.
- Distinct x give the same projective point only when they are F_p^*-multiples of each other, which gives the count. ∎

Check (`scripts/linearized.py`, `out/` in the console log):

| q | set | size | line spectrum |
|---|---|---|---|
| 9 | G_3 | 9 | {3:12} (AG(2,3)) |
| 27 | G_3 | 27 | {3:117} (AG(3,3)) |
| 25 | G_5 | 25 | {5:30} |
| 27 | Φ | 13 | {4:13} (PG(2,3)) |
| 8 | Φ | 7 | {3:7} (Fano) |

In each case the spectrum covers every line with at least 2 points of the set. G_2 at q = 8 has 2-secants, as expected.

*Consequence (solid, corrected in review).* Unbounded C-rich SG families exist over F_{p^r} whenever C ≥ p (p odd) or C ≥ p+1. So the extension of (B) to prime-power fields F_{p^r} fails when char ≤ C; over prime fields (B) is unaffected (G_p is a line and Φ does not exist for r = 1, and (B) is trivial for p ≤ C since the plane has at most C² + C + 1 points). (B′) is a separate, stronger conjecture. *Prior art:* these families are known. Roulleau (arXiv:2412.19334, Thm 1) shows that for every power q of 3 the q smooth points of the cuspidal cubic y²z = x³ over F_q have a dual arrangement with only triple points, which is G_3 / Proposition 3 in char 3; the same paper gives the char-2 cuspidal family C_{2^n−1}, whose sizes equal those of Φ at p = 2 and which is matroid-isomorphic to the char-2 series of Kühne–Szemberg–Tutaj-Gasińska (KSzT, arXiv:2401.14766). Only the odd-p, (p+1)-rich family Φ was not found in the repo / literature read. The char-3 YES mechanism is the case C = 3 = p of (a). Boros's bound c(PG(2,p^r)) ≤ p+1 has the same "p+1" as (b), but the link is not studied here.

**Proposition 3 (cubic-curve SG sets, solid; classical in spirit, char-3 case = Roulleau Thm 1).** Let X be an irreducible plane cubic over a field K. Use the chord–tangent group law on the smooth locus X_ns(K), with a flex as origin, so that P+Q+R = 0 exactly when P, Q, R are collinear. Then a finite subgroup T ≤ X_ns(K) with |T| ≥ 2 is SG-free iff 3T = 0.

*Proof.* Take P ≠ Q in T. The line PQ meets X in P, Q and R = −P−Q ∈ T, counted with multiplicity.
- If 3T = 0, then R = P would force Q = −2P = P, which is impossible, and likewise R ≠ Q. So the line contains 3 distinct points of T. It contains no further points, because X is irreducible.
- If 3P ≠ 0 for some P ∈ T, then Q := −2P ≠ P, and the line PQ is tangent at P. It meets X, and hence T, only in {P, Q}, so it is an ordinary line. ∎

The 3-torsion of the smooth locus is:
- for a smooth cubic, E[3] (9 points: the Hesse configuration, which needs μ_3 ⊂ K when char K ≠ 3);
- for a nodal cubic, μ_3 (at most 3 points, which are collinear);
- for a cuspidal cubic, G_a[3], which is 0 if char K ≠ 3 and the whole of G_a(K) if char K = 3.

For the cuspidal cubic y = x³ in char 3, the group is the whole of G_a(F_q). This is exactly G_3 of Proposition 2.

*Consequence.* Over every field with char ≠ 3, group-closed SG sets on irreducible cubics have at most 9 points. The only cubic source of unbounded SG sets is the reducible triangle xyz = 0, which gives the Fermat configurations with 3n points and n-rich sides. Those need n ≤ C. This makes rigorous the statement that "x^p = x kills additive/strange constructions at primes", but only for subgroups and cosets of cubic groups (the reviewer checked that a coset x + H is SG-free iff 3x = 0 and 3H = 0, so the 9-point bound still holds). Arbitrary SG-free subsets of a cubic are not shown to be cosets.

**Theorem 4 (Lefschetz transfer for (B), solid).** Fix C and N. Let Σ_{N,C} be the existential sentence of ring theory saying: "there are N distinct points of P², every pair of them spans a line containing a third one of them, and no C+1 of them are collinear". This is a finite boolean combination of 3×3 determinants and cross-products being zero or nonzero. Then:
- (a) Σ_{N,C} holds in ℂ ⇔ it holds in \bar F_p for infinitely many p ⇔ it holds in \bar F_p for all large p. This is the Lefschetz principle, because ACF_0 is complete.
- (b) If Σ_{N,C} holds in ℂ, then it holds in the prime field F_p for a set of primes of positive Dirichlet density.
  *Proof.* The solution set is constructible and defined over ℚ, so it has a \bar ℚ-point, by model completeness of ACF. That point lies in some number field K. Let D be the product of the denominators and of the norms (to ℚ) of the finitely many nonzero determinants and cross-products. At every prime p ∤ D that splits completely in K, reduction modulo a degree-1 prime gives an F_p-configuration with the same collinear and non-collinear triples. Chebotarev gives positive density. ∎
- (c) Write M_C(F) for the supremum of the sizes of non-collinear C-rich SG-free sets in P²(F). Then:
  - (B) (or (B′)) for C ⇒ M_C(ℂ) ≤ f(C);
  - (B′) restricted to char 0 is exactly the statement M_C(ℂ) < ∞;
  - if M_C(ℂ) = M < ∞, then every size N > M occurs only for finitely many characteristics.

  So a counterexample to (B) would need non-liftable configurations whose sizes N_p tend to infinity along the primes. Each individual size can occur at only finitely many primes.

*Status of M_C(ℂ) < ∞.* As far as the literature read, this is open. A. Cohen (arXiv:2508.21241, 2025; abstract read) states that the Fermat configurations are the only known infinite family of complex SG configurations, and that "Fermat is the only infinite class" is a folklore conjecture, which he proves only in the 99%-on-a-curve case. The Fermat configuration with 3n points has n-rich lines, so it is not C-rich for n > C. Hence the folklore conjecture ⇒ M_C(ℂ) < ∞, but the converse direction and the uniform bound are open. Conclusion: **(B) is at least as hard as an open char-0 problem.** For C = 3, M_3(ℂ) < ∞ is the dual of Urzúa's Question 3 (complex arrangements with only triple points), so Theorem 4(c) at C = 3 *is* the obstruction already recorded as W4-fp-greentao Prop A (a repeat, not a parallel). The Lefschetz transfer and the char-0 question Q (≤ 4 per line) were already analysed in W28-p3-char0.

Known lower bounds: f(C) ≥ 3C (Fermat n = C, at p ≡ 1 mod C), and further f(4) ≥ 21 (Klein, needs √−7) and f(5) ≥ 45 (Wiman/Valentiner). If small primes are allowed, the sporadics below are larger again; in particular f(3) ≥ 19 at p = 11 (§2.4: a non-Hesse 19-point SG-free 3-rich set in PG(2,11), known from KSzT 2024).

**Proposition 5 (Hirzebruch filter, solid given Hirzebruch's inequality; a one-sided test).** If a non-collinear SG-free set of n points with t_k k-rich lines lifts to ℂ and no line contains n−2 or more of its points, then (3/4)·t_3 ≥ n + Σ_{k≥5}(k−4)·t_k. This is Hirzebruch's inequality for line arrangements, dualised, with t_2 = 0.

Checked on the cores found in this wave:

| configuration | n | spectrum | Hirzebruch test | liftable? |
|---|---|---|---|---|
| Hesse | 9 | {3:12} | 9 ≥ 9 (equality) | passes |
| Fermat n = 4 | 12 | {3:16, 4:3} | 12 ≥ 12 (equality) | passes |
| Fermat n = 6 | 18 | {3:36, 6:3} | 27 ≥ 24 | passes |
| Klein | 21 | {3:28, 4:21} | 21 ≥ 21 (equality) | passes |
| Wiman | 45 | {3:120, 4:45, 5:36} | 90 ≥ 81 | passes |
| p = 5, C = 4 maximum | 16 | {3:16, 4:12} | 12 ≥ 16 fails | **non-liftable** |
| p = 7, C = 4 maximum | 22 | {3:21, 4:28} | 15.75 ≥ 22 fails | **non-liftable** |
| p = 7, C = 5 set found | 29 | {3:6, 4:18, 5:28} | 4.5 ≥ 57 fails | **non-liftable** |

So the non-liftable "small-characteristic sporadics" predicted by Theorem 4(c) really occur. They are exactly the configurations (B) has to control beyond char 0. The filter is one-sided: the 19-point F_11 set of §2.4 (non-liftable, rigid over F_11) passes it (3/4·57 = 42.75 ≥ 19). A Hirzebruch liftability census was already run in W20-bmy-liftA (721 sets, "every violator non-liftable").

## 2. Computations (solid unless flagged)

### 2.1 SGcore of YES sets and of small-prime witnesses (`scripts/run_yes_and_small.py`, `out/yes_and_small.*`)

All values are OPTIMAL. The random comparison uses two uniform sets of the same size with no load condition.

| set | \|S\| | loads | SGcore | spectrum of core | random |
|---|---|---|---|---|---|
| q9 Baer subplane | 13 | 1..4 | 13 | {4:13} | 4, 4 |
| q9 Hermitian unital | 28 | 1..4 | 28 | {4:63} | 7, 10 |
| q9 G_3 (not blocking) | 9 | 0..3 | 9 | {3:12} | 4, 4 |
| q27 two-graph + ideal point | 54 | 1..4 | 27 | {3:117} = G_3 = AG(3,3) | 7, 6 |
| p11 cap-4 witness | 21 | 1..4 | **21** | {3:28, 4:21}: **the whole witness is the Klein configuration** | 6, 6 |
| p13 cap-5 | 29 | 1..5 | 5 | one line | 7, 6 |
| p17 cap-5 | 44 | 1..5 | 5 | one line | 7, 9 |
| p19 cap-5 | 50 | 1..5 | 9 | Hesse | 8, 7 |

At p = 13 and p = 17 the (1..5)-witnesses have *smaller* SG-cores than random sets of the same size. (Identifications such as "Klein" in §2.1–2.3 rest on the line spectrum only, with no isomorphism test: heuristic. The field conditions are consistent: (−7/p) = 1 at 11, 37, 43, 71, 113; 19 ≡ 1 mod 3 and (5/19) = 1; 6 | 102.)

### 2.2 Cap-5 witnesses, p = 19..43 (`scripts/run_trend.py cap5`, `out/trend_cap5.*`; 63/63 OPTIMAL)

Coverage (corrected in review): at p = 19 the run took only the first 20 of the 78 W16 files, in alphabetical order; none of the 179 (p = 13), 119 (p = 17) or 2 (p = 11) W16 witnesses were run here. The reviewer ran all 78 p = 19 files and the 2 p = 11 files with independent code, all OPTIMAL: p = 19 gives 9 ×39, 5 ×38, 45 ×1 (only s45_1 is Wiman); p = 11 gives 5 ×2. The p = 13 and p = 17 W16 sets remain untested.

| p | sets | SGcore histogram | identification (by line spectrum only, heuristic: no isomorphism test) |
|---|---|---|---|
| 19 | 20 | 9 ×12, 5 ×7, **45 ×1** | the 45-point witness PG2_19_cap5_s45_1 is entirely SG-free with spectrum {3:120, 4:45, 5:36}, i.e. the Wiman/Valentiner configuration |
| 23 | 35 | 5 ×35 | one line |
| 29 | 1 | 5 | one line |
| 31 | 2 | 5, 9 | line, Hesse |
| 37 | 3 | 21, 21, 9 | Klein {3:28, 4:21} ×2, Hesse |
| 41 (G48) | 1 | 5 | one line |
| 43 | 1 | 21 | Klein {3:28, 4:21} |

### 2.3 Cap-6/7/8 witnesses, p = 47..193 (`scripts/run_big_exact.py 12`, `out/trend_big_exact.*`)

This uses a clause model with the decision "is there an SG-free T with |T| ≥ k?", raising k. "proven" means the next k was INFEASIBLE.

| p | \|S\| | C | best core found | proven? | spectrum |
|---|---|---|---|---|---|
| 47 | 129 | 6 | 6 | yes | line |
| 59 | 195 | 7 | 7 | yes | line |
| 71 | 189 | 7 | 21 | yes | Klein |
| 73 | 252 | 7 | 9 | no (k = 10 UNKNOWN at 60 s) | Hesse |
| 97 | 237 | 7 | 9 | yes | Hesse |
| 103 | 315 | 7 | 18 | no | {3:36, 6:3} = **Fermat n = 6** (6 \| 102) |
| 113 | 381 | 7 | ≥ 21 | no (the 60 s run claiming k = 22 INFEASIBLE was not logged; the reviewer's k = 22 was UNKNOWN at 150 s) | Klein (k = 21 FEASIBLE in review); the logged 12 s run only reached Fermat n = 4 {3:16, 4:3}, the indicator run 5 |
| 83, 89, 101, 107, 109, 137, 139 | 285..453 | 7 | 7 | no (k = 8 UNKNOWN at 12 s) | line |
| 151..193 (kr:3) | 602..770 | 8 | 8 | no | line |

An earlier run with a plain indicator model and 60 s per set (`run_trend.py big`, interrupted, `out/trend_big.txt`) gave the same or lower values. Its upper bounds were useless (≈ |S|/3).

**Reading (heuristic for the unproven rows).** At every p and C examined, the best SG-core found is either one line or, by line spectrum (heuristic identification), a known char-0 liftable configuration (Hesse, Fermat n ∈ {4, 6}, Klein, Wiman; Klein at p = 11 and Wiman at p = 19 are already in the repo, W21-height). Best cores found are ≤ 45; they are certified exact for only 6 of the 20 large sets (5 now that p = 113 is downgraded); the others are lower bounds, which can be far from the truth (p = 113: the 12 s run gave 12, the truth is ≥ 21). "No growth in p up to 193" is therefore not established.

### 2.4 Direct test of (B): maximum non-collinear C-rich SG-free sets in the whole plane (`scripts/maxsg.py`, `out/maxsg/`)

The normal form fixes (1:0:0), (0:1:0), (0:0:1), (1:1:0), (1:0:1). This is valid over any field: take a triangle in T, move it to the coordinate points, and use the diagonal torus to move the third T-points on two of its sides.

| q | C | result | status | spectrum / comment |
|---|---|---|---|---|
| 5 | 3 | none | INFEASIBLE | only collinear |
| 7 | 3 | 9 | OPTIMAL | Hesse (7 ≡ 1 mod 3) |
| 11 | 3 | ≥ 19 | found in review (39 s) | {3:57}: non-Hesse, non-collinear (KSzT 2024 rigid 19-line F_11 arrangement) |
| 13 | 3 | ≥ 9 | UNKNOWN at 30–40 s | 9 found |
| 5 | 4 | 16 | OPTIMAL | non-liftable |
| 7 | 4 | 22 | OPTIMAL | non-liftable |
| 5 | 5 | 25 | OPTIMAL | AG(2,5), C ≥ p |
| 7 | 5 | ≥ 29 | bound 33 | non-liftable |
| 8 | 3 | 7 | OPTIMAL | Fano / Φ |
| 8 | 4 | 28 | OPTIMAL | {4:63}, char 2 |
| 9 | 3 | 9 | OPTIMAL | AG(2,3) |
| 9 | 4 | ≥ 27 | bound 31 | unital 28 exists |

The 19-point SG-free set in PG(2,11) (C = 3; reviewer's CP-SAT in normal form; every line meets it in 0, 1 or 3 points): (1,0,0) (1,0,1) (1,1,0) (1,1,8) (1,2,1) (1,2,2) (1,3,9) (1,3,10) (1,4,6) (1,4,9) (1,6,4) (1,6,8) (1,8,2) (1,8,6) (1,9,4) (1,9,10) (0,1,0) (0,1,1) (0,0,1). So f_11(3) ≥ 19 > 9, and "Hesse only" for C = 3 already fails at p = 11.

Adding the redundant pair clauses made CP-SAT worse: no feasible point at p = 11, 13 within 40 s. A dedicated closure-DFS for C = 3 (an exact STS-embedding search) was designed but not run, because of the compute budget.

### 2.5 Is (A) even true where cap 4 exists? (`scripts/run_q9_family.py`, `out/q9_q27_family.*`)

CP-SAT with random objectives found (1..4)-sets of PG(2,9) of several sizes:

| size | core found (OPTIMAL) | sets |
|---|---|---|
| 18 | 9 | 1 |
| 20 | 10, 12, 12, 10 | 4 |
| **22** | **4** (one line) | **5 of 5** |
| 28 | 28 (unital) | 3 |

Not every YES set carries the char-3 SG piece; only the structured ones do. This is not evidence against (A) (corrected in review): (A) is asymptotic, and a single q = 9 with core 4 = maxload ≥ ε·9 for every ε ≤ 4/9 says nothing. Only 13 sets were found, at sizes 18–28 (weak sampling). No (1..4)-set of PG(2,27) was found in 15 s per size, so q = 27 could not be tested beyond the two-graph set.

## 3. Assessment

- **(A): unsupported, no mechanism (corrected in review).**
  - (i) At primes, the best cores found for the centre witnesses examined (p ≤ 193, C ≤ 8) are ≤ 45, built from lines and (by spectrum) liftable sporadics; only 6 of the 20 large-set cores are certified exact, the others are lower bounds. This data (cores 5–21, mostly lower bounds) is consistent with (A) for any ε ≲ 0.04, so it does not refute (A). At p = 13, 17 the witnesses have smaller cores than random sets.
  - (ii) The q = 9 data (core = maxload at size 22) is not evidence against an asymptotic εq statement (2.5), and gives (A) no support either.
  - (iii) Prime data cannot test (A): (A) at primes is implied (vacuously) by #1159-NO for fixed C. It can only be "tested" on the finitely many witnesses that exist, which is the witness trap again. Any proof of (A) would have to force an εq-size SG structure from bounded loads alone, which is the "bounded loads ⇒ intermediate-scale structure" barrier in a new form.
- **(B)/(B′): open.**
  - Solid: it contains the complex problem M_C(ℂ) < ∞ (Theorem 4); for C = 3 this is Urzúa's open Question 3, already recorded as W4-fp-greentao Prop A. That problem is implied by the open folklore "Fermat-only" conjecture.
  - Solid: its extension to prime-power fields is characteristic-sensitive (Proposition 2; the families are known, Roulleau 2412.19334, KSzT 2401.14766); over prime fields (B) is unaffected.
  - Solid: its only cubic-curve subgroup/coset sources are bounded off char 3 (Proposition 3).
  - Solid: non-liftable sporadics do occur at p = 5 and 7 (Proposition 5), and for C = 3 a non-Hesse 19-point sporadic occurs at p = 11 (KSzT 2024, reproduced in review); it passes the Hirzebruch filter.
  - Proving (B) would need, at least, the complex bounded-rich SG finiteness, which is a research problem in its own right. Even granting it, (B) does not touch #1159 without (A).
- **Two-step form.** (A) ∧ (B) ⇒ no centre (1..C)-sets at large primes, but all the difficulty sits in (A), which has no mechanism (a "bounded loads ⇒ structure" statement of the barrier type) and cannot be tested at primes. The route is closed.
- **Novelty (corrected in review).** The SGcore statistic and the (B′) formulation were not found in the repo / literature read; only the odd-p, (p+1)-rich family Φ was not found either. Known or repeated: the linearised families (Roulleau 2412.19334; KSzT 2401.14766), the cubic-subgroup facts (classical in spirit, Hesse = E[3]; char-3 case = Roulleau Thm 1), Theorem 4(c) at C = 3 (= W4-fp-greentao Prop A, Urzúa Q3), the Lefschetz transfer (W28-p3-char0), the Hirzebruch liftability filter (W20-bmy-liftA), Klein at p = 11 and Wiman at p = 19 (W21-height), the 19-point F_11 sporadic (KSzT 2024).

ROUTE TO PROOF: no — (A) has no mechanism, is implied vacuously by the NO answer at primes so prime data cannot test it, and the q = 9 data is not evidence either way; (B) contains the open Urzúa Q3 / complex bounded-rich SG finiteness problem, and already has a non-Hesse 19-point sporadic at p = 11 (KSzT 2024, reproduced in review). It adds no lever on #1159.

## 4. Reproduction

From `scripts/`:
```
python3 run_yes_and_small.py; python3 run_trend.py cap5; python3 run_big_exact.py 12
python3 maxsg.py 7 4 30   # etc. (q C seconds [r])
python3 linearized.py; python3 run_q9_family.py
```
For p = 113, `core2.exact` with tl = 60 on `p113_K7.txt` (in a Python REPL) was claimed to prove core = 21, but that run was not logged and the reviewer's k = 22 was UNKNOWN at 150 s; the recorded value is ≥ 21.

## 5. TRIED_LOG entry draft

### W44-sg-core-bounded-kelly — Sylvester–Gallai core: force a large SG piece (A), exclude it at primes (B)
- **Wave / dir:** wave 44, 2026-12-13_wave44_sg_core_bounded_kelly
- **Direction:** NO (two-step route) + side conjecture
- **Method & exact parameters:**
  - SGcore(S) = max SG-free T ⊆ S, computed with CP-SAT (1 worker; indicator model, plus a clause model with decision |T| ≥ k). Run on: the q = 9 Baer subplane and unital, the q = 27 two-graph, the p = 11..19 cap-4/5 results, 63 W16 cap-5 witnesses (p = 19..43; at p = 19 only the first 20 of 78 files alphabetically, all 78 in review), the p = 41 K5 witness, the p = 47 cap-6 witness, the K7 witnesses (p = 59..139) and the kr:3 K8 witnesses (p = 151..193).
  - Max C-rich SG-free sets in the whole plane, with a 5-point normal form (q ≤ 13).
  - (1..4)-sets of PG(2,9) found with random objectives.
  - Theory: linearised families G_p and Φ; cubic subgroups are SG-free iff 3T = 0; Lefschetz/Chebotarev transfer; Hirzebruch filter.
- **Outcome:**
  - Best cores found are one line or (by spectrum, heuristic) a liftable sporadic: Hesse 9, Fermat 12 and 18, Klein 21 (whole p = 11 witness; p = 37, 43, 71; p = 113 ≥ 21), Wiman 45 (whole p = 19 s45_1 witness). Best cores found ≤ 45; certified exact for only 6 of 20 large sets (5 with p = 113 downgraded to ≥ 21); the rest are lower bounds, which can be far off (p = 113: 12 s run gave 12, truth ≥ 21).
  - q = 9 has (1..4)-sets of size 22 with core 4 (5 of 5 found); this is not evidence against the asymptotic (A).
  - The linearised families refute only the extension of (B) to F_{p^r} when char ≤ C; over prime fields (B) is unaffected. (B′) (char 0 or char > C) is a separate, stronger conjecture. The families are known (Roulleau 2412.19334; KSzT 2401.14766); only the odd-p (p+1)-rich Φ was not found in the literature read.
  - (B) ⇒ M_C(ℂ) < ∞, which is open (folklore Fermat-only conjecture, Cohen 2025); for C = 3 this is Urzúa Q3 = W4-fp-greentao Prop A.
  - Non-liftable maxima exist at small p: p = 5, C = 4 gives 16; p = 7, C = 4 gives 22; both fail Hirzebruch.
  - (B) checks: p = 5, C = 3 none; p = 7, C = 3 gives 9; p = 11, C = 3 gives ≥ 19 (non-Hesse, KSzT 2024, found in review; passes Hirzebruch).
- **Why it stopped:** (A) has no mechanism and cannot be tested at primes (implied vacuously by NO). (B) contains an open char-0 problem and already has a non-Hesse sporadic at p = 11; it gives nothing for #1159 without (A).
- **Untried variants:**
  - an exact closure-DFS for C = 3 (STS embeddings) at p ≤ 31, to map the C = 3 sporadics beyond the 19-point F_11 set ("Hesse only" already fails at p = 11);
  - certified upper bounds for the 15 unproven witness cores (including p = 113), and the p = 13, 17 W16 witnesses (not run);
  - (1..4)-sets of PG(2,27) with small cores;
  - (B′) at q = p², p > C (subfield-free structures).
