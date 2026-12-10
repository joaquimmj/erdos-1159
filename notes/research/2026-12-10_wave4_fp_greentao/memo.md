# Memo W4-fp-greentao: a finite-field version of Green–Tao's few-ordinary-lines theorem (Erdős #1159)

## Résumé (français)

- **Piste.** On cherche un analogue sur F_p du théorème de Green–Tao sur les ensembles à peu de droites ordinaires. Les objets sont des « quasi-systèmes de Steiner triples colinéaires » R ⊂ PG(2,p) avec |R| ≍ p, chaque droite rencontrant R en au plus 4 points, et D(R) = t2 + 6·t4 ≤ K·|R|.
- **Type de résultat.** Théorème partiel. La cible (Conjecture T : R est proche d'une classe x+H d'une cubique irréductible) n'est ni démontrée ni réfutée.
- **Ce qui est obtenu.**
  - **Théorème 1, conditionnel à T** (forme « 97,5 % », régime m = p + O(√p)). Pour p grand, aucun ensemble bloquant de PG(2,p) de capacité 4 (chaque droite rencontre l'ensemble en au plus 4 points) ne contient E(F_p) pour une cubique lisse E. La monodromie S3×S3 est démontrée et le cas des cubiques singulières est traité. Cela comble les lacunes du (Cond) du mémo elliptique de la vague 3.
  - **Prop D.** Un quasi-STS presque entièrement porté par une cubique irréductible a t2 ≥ (1−o(1))m.
  - **Lemme R.** Les cubiques réductibles sont exclues.
  - **Prop A (obstruction).** Une version de T uniforme en la taille impliquerait un problème ouvert sur les arrangements complexes de droites à seuls points triples (Urzúa, Question 3). Toute preuve doit donc exploiter m ≍ p.
  - **Calcul.** PG(2,11) contient le STS colinéaire exact à 19 points de Kühne–Szemberg–Tutaj-Gasińska, dont au plus 11 points sont sur une même cubique. T n'est donc qu'asymptotique.
- **Verdicts.** Logique : tient (quelques détails à corriger). Calcul : **défectueux**. Une valeur numérique est fausse : à p = 31, le meilleur D trouvé est 109, pas 106. C'est une erreur de transcription dans des données qui ne servent que d'indice faible ; aucune preuve n'en dépend. Nouveauté : rien d'antérieur trouvé, mais l'apport est probablement modeste.
- **Statut.** **Pas SOLIDE**, au sens strict de la règle (calcul = défectueux). Après correction de la valeur à p = 31, l'ensemble deviendrait solide. Il ne fait pas avancer #1159 de façon décisive et n'est pas publiable seul. L'ingrédient manquant identifié est la « médialité » : fermeture des grilles 3×3 de triplets colinéaires.

---

## Lead W4-fp-greentao — English details

### Outcome kind

**Partial-theorem.** It contains:
- a precise conjecture, which stays open;
- a theorem conditional on that conjecture;
- three unconditional auxiliary results (Lemma R, Prop D, Prop A);
- numerics.

### Statements

**Setting.**
- R ⊂ PG(2,p), m = |R|, and every line meets R in at most 4 points.
- D(R) = t2 + 6·t4, the number of pairs of R not on a line that meets R in exactly 3 points.
- R is a near-STS when D ≤ K·m.

**Conjecture T (the target, open).** For all K, c, η > 0 and all p ≥ p0: if m ≥ cp and D ≤ Km, then there are an irreducible cubic Γ, a subgroup H ≤ Γ_ns(F_p) and a point x with 3x ∈ H such that |R Δ (x+H)| ≤ ηm.

**Theorem 1 (conditional).**
- Hypothesis: the 97.5%-structure consequence of T in the regime m = p + O(√p), K = O(1).
- Conclusion: for p ≥ p0, no cap-4 blocking set of PG(2,p) contains E(F_p) for a smooth cubic E.
- How the proof goes:
  - wave-3 memo T3 turns S \ E(F_p) into a near-STS;
  - the monodromy of the pair (E, Γ) is S3×S3, by discriminant independence plus Goursat;
  - Lang–Weil/Chebotarev then gives p²/36 lines that split for both cubics, against at most p²/40 exceptional lines;
  - a line with 3 points of E and 3 points of R carries 6 points of S, contradicting cap 4.
- It covers nodal and cuspidal Γ.

**Prop D (unconditional).**
- Hypotheses: R a near-STS with at least (1−η)m points on an irreducible cubic, and char > 3.
- Conclusion: t2 ≥ (1 − C(η + (K+1)/m)^c)m − 9. This is the corrected error term; see the logic verdict.
- Proof route: Green–Tao arXiv:1208.4714, Prop. A.6, then tangent lines and a polar-conic count.

**Lemma R (unconditional).** For η ≤ 1/10 and m ≥ m0(K), no reducible cubic contains (1−η)m points of a near-STS.

**Prop A (obstruction, unconditional).**
- A size-uniform version U_K of T transfers to C by specialisation mod p.
- U_0 together with Prop D would bound the size of complex line arrangements with only triple points.
- That bound is an open problem: Urzúa 2022, Question 3; Kühne–Szemberg–Tutaj-Gasińska 2024.
- Consequence: any proof of T must use m ≍ p essentially.

**Computational facts.**
1. **PG(2,11).** It contains the exact collinear STS(19) of Kühne–Szemberg–Tutaj-Gasińska: 19 points, line loads {3: 57}, D = 0. It is a Singer-subgroup orbit. An exhaustive check shows at most 11 of the 19 points lie on any cubic. Its mediality is 0.068.
2. **Singer orbits, 5 ≤ p < 110.**
   - The only D = 0 case in range is p = 11, d = 19.
   - Every in-range case with p ≥ 23 has D ≥ 4.5m (the reviewer's figure is ≥ 6m).
   - Caveat: the trivial Fano case p = 2 is excluded.
3. **Annealing, m ≈ p (weak evidence).** Best non-cubic D found:

   | p | m | best D | D/m |
   |---|---|---|---|
   | 19 | 20 | 31 | 1.6 |
   | 23 | | 54 | 2.25 |
   | 29 | | 93 | 3.1 |
   | 31 | 32 | **109** | **3.41** |

   - The original lead reported 106 at p = 31. That figure is wrong (see the compute verdict).
   - At p = 13 and 17, non-cubic sets reach D = m−1, which equals the cubic value.
   - Mediality is 1.000 on sets lying on a cubic and 0.04–0.23 on non-cubic sets.
4. **Chebotarev check (p = 31, 37, 43; reviewer rerun at p = 101).** Joint splitting frequencies match the product of the single frequencies, about 1/36 asymptotically. This is consistent with S3×S3.

### The three verdicts

| Check | Verdict | Key points |
|---|---|---|
| Logic | **holds** | No real gap; nits only, listed below. |
| Compute | **flawed** | One number misreported (p = 31); everything else reproduced. |
| Novelty | **holds** (no prior art found) | Probably modest. |

**Logic nits (none fatal).**
- (a) Prop D fixes a rational flex as origin, which may not exist over F_p. Use X+Y+W = P0 instead, which gives at most 9 solutions of 3X = P0.
- (b) Prop D's error term should be (K+1)/m, not K/m, because the tangent-pair term contributes O(1/m). As stated, the K = 0 bound t2 ≥ m−9 is not proved. The qualitative conclusion t2 > 0 for large n still holds.
- (c) Tangent pairs are counted as "bad" when they are not. This is a harmless overcount.
- (d) Lemma R omits trivial cases: non-reduced cubics, and cubics that split into conjugate lines over the algebraic closure.
- (e) In Prop A, "finitely many arrangements" should read "bounded size", i.e. finitely many combinatorial types.

**External dependency.** Theorem 1 relies on wave-3 memo T3 (ρ = p + O(√p), D = O(p)), which was previously marked "proved after wording fix".

**Compute detail.**
- I re-checked the p = 31 error here. runs_summary.txt has the four seeds at D = 115, 115, 112 and 109.
- The 112 run has loads {2:106, 3:128, 4:1}, so D = 106 + 6 = 112. The memo quoted its t2 (106) as D and dropped the 4-line.
- The correct best value is D = 109 = 3.41m.

**What reproduced independently.**
- The p = 11 STS(19): no 12-subset lies on a cubic (all C(19,12) subsets checked), so "at most 11 on a cubic" is exact.
- The other annealing figures and the mediality figures.
- The Singer bound D ≥ 4.5m.

**Novelty detail.**
- Sources searched:
  - Green–Tao 1208.4714 (real plane only; the paper notes the method fails over finite fields);
  - Padmanabhan–Shukla 2003.07172 (constructive orchards on E(F_q), no stability statement);
  - Elekes–Szabó 1302.5777;
  - 2411.13084;
  - Sarkar 2605.00918;
  - Roulleau 2412.19334;
  - Kühne–Szemberg–Tutaj-Gasińska 2401.14766;
  - Asgarli–Ghioca–Yip 2208.13299;
  - the repo's PRIOR_ART.md and the dossier.
- No F_p few-ordinary-lines structure theorem was found, and nothing like Theorem 1.
- Partial overlap: Roulleau already notes that the 19 F_11 points are not on a cubic. So "T fails at p = 11" is essentially known; only the sharp count (11) is new, and it is trivial.

### SOLID?

**No.** The rule requires logic = holds and compute = holds, and compute = flawed. The flaw is a one-number transcription error in weak-evidence numerics; no proof depends on it.

If the corrected value (D = 109 at p = 31) is substituted, together with the stated range caveat (p ≥ 5) for the Singer scan, the package would meet the SOLID bar:
- Theorem 1, conditional on T;
- Props D and A and Lemma R, unconditional, with nits (a)–(e) applied.

Novelty is **unknown / probably modest**. No prior statement was found, and the tools (Goursat with discriminants, Green–Tao Prop. A.6, specialisation mod p) are standard.

### Honest assessment

**Does it advance #1159?** Only marginally. Nothing about c(Π) is resolved.
- The concrete gain is that the elliptic route is now cleanly conditional. If the 97.5% form of an F_p few-ordinary-lines theorem holds near m ≈ p, then "a smooth cubic E(F_p) plus about p extra points" is never a cap-4 blocking set for large p. The "two mutually 1-blocking cubics" scenario is also excluded asymptotically.
- It says nothing about cap-4 blocking sets that avoid a full cubic.
- It does not help the supersat4 route. That route needs stability for approximate S(2,4) systems of size about 2p, which have no curve model.

**Why the target is hard.**
- Prop A shows a proof must use m ≍ p. Otherwise it would settle an open characteristic-0 problem.
- Low-moment counting is known to be blind at exactly that size (the supersat4 memo).
- The real-plane proof gets closed 3×3 grids ("mediality") from topology; over F_p nothing supplies them.
- The numerics show mediality cleanly separates cubic sets from non-cubic near-STS, so mediality is the precise missing input.

**Publishable?** Not on its own. Theorem 1 and Props A/D/R could form a section of a broader paper on finite-field Sylvester–Gallai stability or on blocking sets and cubics, once T or a mediality lemma is in hand.

**Next steps.**
1. **Fix the record.** Correct p = 31 to D = 109 (3.41m). State the Singer scan as 5 ≤ p < 110. Apply nits (a)–(e). Replace the elliptic memo's "(Cond) sketch" with Theorem 1.
2. **Mediality lemma.** Show that a positive fraction of quadruples in an F_p near-STS of size about p close their 3×3 grid. Possible tools: a Fourier or polynomial method over F_p² using ∏ℓ_X and Hasse derivatives, or algebraic regularity in the definable case. Then pass from partial associativity to an approximate group (Gowers–Long, or a commutative-Moufang-loop route), and finish with Green–Tao Prop. A.6 plus Cayley–Bacharach.
3. **Bounded-degree curve case.** For R ⊂ C(F_p) with deg C = d ≥ 4, bound the pairs on 3-rich lines by (1 − D_{d−2} + o(1))p², where D_k is the fraction of derangements in S_k, via S_{d−2} residual monodromy.
4. **Stronger numerics** (stay within the CPU budget).
   - SAT or ILP search for near-STS with D ≤ m and m ≥ 1.1p at p = 17–31, to test T's prediction m ≤ (1+o(1))p.
   - Look for exact collinear STS as orbits of other cyclic collineation groups (orders dividing p²−1) for p ≤ 50.

### Files

- Lead work: ./W4-fp-greentao/. Includes sts_anneal.c, analyze.py, exact_cubic.py, medial.py, singer.py, cheb.py, runs_summary.txt, runs/r31_32_s{1..4}.txt, ksttg_p11_19.txt, singer_out.txt, cheb_out.txt, medial_summary.txt.
- Logic review: ./ref_W4-fp-greentao_0/ (chk.py, dl/gt.txt).
- Compute review: ./ref_W4-fp-greentao_1/ (chk11.py, dcount.py, cheb2.py).
- Dependency: ./memo_W3-elliptic.md (T3).
