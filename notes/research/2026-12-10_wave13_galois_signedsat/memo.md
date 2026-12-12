# Memo — wave 13: W13-galois and W13-signedsat (Erdős #1159)

Date: 2026-12-10. Status: internal research memo. Nothing here was committed, pushed or posted.

## Résumé (français)

**W13-galois** (obstruction ; méthode polynomiale p-adique / anneau de Galois Z/p²).

- Résultat : toute méthode p-adique *linéaire en le poids des points* est aveugle, quelle que soit la précision. Cela couvre les codes Z_p ou Z/p^m engendrés par les droites, les formes SNF/Wilson et les identités de sommes de puissances de type Rédei.
  - Raison : le poids (p+1)^{-1}·1 a toutes ses sommes de droites égales à 1, donc 1_K + (p+1)^{-1} imite un ensemble bloquant de cap C.
  - L'invariant qui sépare le vrai du faux est Σn mod (p+1). Il vit aux premiers r | p+1, pas en p.
- Reformulation exacte (Th. 2) : c(PG(2,p)) > C si et seulement si tout ensemble de type [1..C] mod p contient une droite.
- Le relèvement de Teichmüller du polynôme de Rédei n'ajoute que des « retenues de Witt » (Th. 3).
- Verdicts : logique = **flawed** ; calcul = **holds** ; nouveauté = **known**.
  - Le cœur (Th. 1, Th. 2) est correct.
  - Deux défauts. (i) Le lemme « |S| ≥ 2p » est faux : le témoin q11_cap4 a 21 < 22 points. (ii) Th. 3(iii) est étiqueté « prouvé » alors qu'il n'est vérifié que numériquement pour p ≤ 13. Le vérificateur 2 donne une preuve générale courte, à intégrer.
  - Th. 1(a),(c) sont la forme normale de Smith de PG(2,p) (Lander 1983, Black–List 1990, Chandler–Sin–Xiang 2006).
- **Pas SOLIDE.** N'avance pas #1159 et n'est pas publiable seul. C'est une impasse utile à documenter : abandonner la direction Galois-ring linéaire.

**W13-signedsat** (théorème partiel ; relaxation signée/entière de cap 4).

- Résultat 1. Dans tout plan projectif d'ordre q avec 3 ∤ q et q ≥ 5, une pondération entière m dont toutes les sommes de droites sont dans [1,4] vérifie E = Σm(m−1) ∈ {0,2,4}.
- Résultat 2. Par réduction, elle se ramène soit à un vrai ensemble bloquant de cap 4, soit à un objet terminal de l'un de deux types, dans des fenêtres de taille étroites :
  - type A : 1_T − δ_x (un « trou ») ;
  - type B : 1_T − δ_x − δ_x' (deux trous).
- Calcul (SAT) :
  - q = 5 : le type A existe (exemple vérifié).
  - q = 7 : types A, B, C UNSAT. CaDiCaL ×2 et Glucose ; pas de certificat DRAT.
  - q = 11, 13, 17 : indécis.
- Verdicts : logique = **holds** (petite coquille M−3 → M−4, sans effet) ; calcul = **holds** ; nouveauté = **holds** (non trouvé dans la littérature ; ingrédients classiques).
- **SOLIDE** au sens du protocole. C'est un lemme structurel élémentaire. Il n'avance pas #1159 et n'est pas publiable seul ; il pourrait l'être comme section d'un article sur c(PG(2,13)).
- Prochaine étape : certifier q = 7 en DRAT, puis attaquer le type A avec a = 4 via Rédei (q premier).

---

## Verdict table

| Lead | Kind | logic | compute | novelty | SOLID? |
|---|---|---|---|---|---|
| W13-galois | obstruction | flawed | holds | known | **No** |
| W13-signedsat | partial-theorem | holds (minor slip) | holds | holds (not found; elementary) | **Yes** (limited scope; q=7 SAT uncertified) |

The SOLID rule is logic = holds and compute = holds.

---

## 1. W13-galois — Z/p² (Galois-ring / p-adic) polynomial method

### Outcome kind
Obstruction. It also corrects the premise of the lead.

### Statement (as submitted, condensed)
Notation: Π has order q, A is the line×point incidence matrix, and n = A·1_S.

- **Th. 1 (p-adic shift obstruction).** Let q = p.
  - (a) A^{-1}n is p-integral if and only if A^T n is constant mod p. So the Z_p- and Z/p^m-spans of the lines are exactly the preimages of the F_p-code.
  - (b) w0 = (q+1)^{-1}·1 has every line sum equal to 1. Hence 1_K + w0, for K with all |K∩ℓ| ≤ C−1, is a p-adic two-valued weight whose line sums are all in [1,C].
  - (c) n ∈ A·Z^points if and only if A^T n is constant mod p and Σn ≡ 0 mod (p+1).
  - Consequence: no argument that is valid for every p-adic weight taking two values {α, α+1} can prove even c ≥ 2.
- **Th. 2 (primal mod-p exactness).** Let C ≤ p−1. S is cap-C blocking if and only if |S∩ℓ| mod p ∈ {1..C} for every line and S contains no full line. Hence c(PG(2,p)) > C if and only if every set of type [1..C] mod p contains a line.
- **Th. 3 (Galois-ring Rédei).** Let R~ be the Teichmüller lift of the Rédei polynomial. Mod p², R~ factors with Witt-carry corrections D_{y,c}.
  - The degree constraints are vacuous for j ≥ p−1.
  - For j < p, the identities are linear in the weight.
  - The mod-p part is "n mod p lies in the code".
  - The p² layer couples n only to carry sums, and these are not functions of n.
- **Corollary / correction.** The F_p Rédei form ∏(P·X) has multiplicity exactly n_L at each dual point, so F_p polynomial methods are not "blind". Only linearised methods are.

### Verdicts
- **Logic — flawed.**
  - Correct parts: Th. 1(a),(b),(c), Th. 2, the Th. 3 factorization (for odd p; it uses ω(−1) = −1), and the Corollary.
  - Defect 1, a false lemma. The significance section and the Corollary say Rédei methods fail because "|S| ≥ 2p, so the excess is ≥ p". This is false. results/q11_cap4.txt is a cap-4 blocking set of PG(2,11) with 21 < 22 points, and the verifier re-checked it. Only Blokhuis's ≈ 3(p+1)/2 lower bound is known. So the "degree barrier" explanation is unsupported as stated.
  - Defect 2. Th. 3(iii), the exactness "n-only part = code", is labelled proved but was only computed for p ≤ 13. Note: verifier 2 points out it follows in general because the forms (y − m x)^k over the p non-vertical slopes span all degree-k monomials for k ≤ p−1. That repairs the gap, but the repair has to be written into the proof.
  - Defect 3. Th. 3(ii) misattributes its reason. The Newton/power-sum identities with j < p hold for every weight tautologically. In the affine chart the pseudo-weight's line counts are not integers, so the "fake factorization" is not literally defined. Only the weaker claim "linear identities cannot exclude it" is supported.
  - Defect 4, scope. "Closes the Galois-ring direction" covers only weight-linear methods. Non-linear use of the 0/1 structure mod p² is not excluded, and Th. 2 shows that is exactly what separates real sets from pseudo-sets.
- **Compute — holds.**
  - Independent recomputation: Th. 1(a),(c) as two-sided iffs on 3000 vectors each for p = 3, 5, 7, with 0 mismatches.
  - The Teichmüller–Rédei mod-p² identity holds on q11_cap4 and q13_cap5 under two coordinate conventions and on random U. Carry counts 88/128 match.
  - rank_p A = (p²+p+2)/2 for p ≤ 11, and the affine rank is p(p+1)/2 for p ≤ 13.
  - Claim (iv) was brute-forced at p = 3: 20 of 490 n-vectors carry more than one D.
  - Process defect: the listed evidence script affrank.py exits silently, because it imports check.py, which calls SystemExit. The claimed affine-rank computation is therefore not reproducible from the evidence as filed, although the numbers are right.
- **Novelty — known.**
  - Th. 1(a),(c) is a restatement of the Smith normal form of the PG(2,p) incidence matrix: invariants 1^{(p²+p+2)/2}, p^{(p²+p)/2 − 1}, p(p+1). Sources: Lander 1983; Black–List, Geom. Dedicata 1990; Chandler–Sin–Xiang, TAMS 2006 / arXiv math/0312506; Sin's survey arXiv 1401.8210.
  - The (q+1)^{-1} fractional weight is the standard LP observation.
  - The Corollary is textbook (Ball, arXiv math/0304463; the Szőnyi surveys).
  - Th. 2 is a one-line reformulation in the "type mod p" setting of Szőnyi–Weiner.
  - Th. 3 (Teichmüller–Rédei with a Witt carry) was not found in the literature, but it is elementary and yields no new constraint.

### Honest assessment
- **Does it advance #1159?** No. It is a negative result. Its real value:
  1. It documents why weight-linear p-adic tools, including SNF/Wilson diagonal forms and Galois-ring codes, cannot even prove c ≥ 2. Such tools should be discarded.
  2. It isolates the clean target "type [1..C] mod p ⇒ contains a line" (Th. 2).
  3. It corrects the wave-12 dossier claim that "every F_p polynomial method is blind". The correct statement is that only linearised methods are blind.
- **Publishable?** No. It is mostly folklore (SNF), and the new part (Th. 3) is elementary and empty of constraints.
- **Required corrections before this enters the dossier:**
  - drop the "|S| ≥ 2p / excess ≥ p" claim (q11_cap4 has 21 points);
  - replace the "degree barrier" explanation with "the excess |S| − p is large, at least ≈ p/2, beyond the range of lacunary/stability results";
  - insert the general-p proof of Th. 3(iii);
  - restate Th. 3(ii) as "linear identities cannot exclude pseudo-weights";
  - fix affrank.py.
- **Next step:**
  - Close W13-galois.
  - If a polynomial attack is still wanted, target Th. 2 directly: show that a type-[1..C]-mod-p set with no full line cannot exist. Test the Szőnyi–Weiner stability machinery for "1 mod p" sets extended to residues {1..C}, noting that sets can be as small as ≈ 1.9p.
  - Optional: look for a non-linear mod-r identity (r | p+1) that sees the shift Σn mod (p+1).
  - Spend no compute on a q = 13 type-[1..4]-mod-p SAT run: it is the original cap-4 problem.

### Evidence
- ./W13-galois/check.py
- ./W13-galois/affrank.py (broken: exits silently)
- ./ref_W13-galois_0/v.py
- ./ref_W13-galois_1/indep.py
- ./ref_W13-galois_1/aff.py
- ./ref_W13-galois_1/iv.py
- /home/user/erdos-1159/results/q11_cap4.txt
- /home/user/erdos-1159/results/q13_cap5.txt
- /home/user/erdos-1159/notes/research/2026-12-10_wave12_radon_flat/memo.md

---

## 2. W13-signedsat — signed/integer relaxation of cap 4

### Outcome kind
Partial theorem, plus computational evidence.

### Statement (condensed)
Setup: Π is any projective plane of order q, n = q²+q+1, and m: points → Z has every line sum L_ℓ ∈ [1,4]. Write M = Σm = 2q + a, E = Σm(m−1), and N23 = #{lines with L ∈ {2,3}}.

- **P4 (sharpened).**
  - N23 = [q(6−E) + (a−1)(4−a)]/2, so E ∈ {0,2,4,6}.
  - If E = 6, then a ∈ {1..4} and N23 ≤ 1.
- **Lemma 1.** If 3 ∤ q and q ≥ 5, then E = 6 is impossible. Consequences:
  - defects are at most two points, each of value −1 or 2;
  - no single −2 or 3 point occurs, and three defects never occur.
- **Lemma 2 (reduction).** Three moves are allowed:
  - remove a 1-point that lies on no sum-1 line;
  - lower a 2-point to 1 if no line through it has sum 1;
  - fill a hole (−1 → 0) if no line through it has sum 4.

  These moves keep all sums in [1,4] and terminate. For 3 ∤ q, q ≥ 5, a terminal weighting with E > 0 has one of two types:
  - **A:** 1_T − δ_x;
  - **B:** 1_T − δ_x − δ_x'.

  The mixed "hole + 2-point" type C always reduces to a genuine cap-4 set. In types A and B every hole lies on a sum-4 line, so a ≥ 4.
- **Windows.**
  - Type A: |T| = 2q+1+a with 4 ≤ a ≤ (5+√(9+16q))/2. That is [31,36] at q = 13 and [39,45] at q = 17.
  - Type B: |T| = 2q+2+a with 4 ≤ a ≤ (5+√(9+8q))/2. That is [32,35] at q = 13 and [40,44] at q = 17.
- **Corollary.** For 3 ∤ q, the lattice relaxation "L ∈ {1..4}^lines ∩ A·Z^points" is equivalent to cap 4, unless terminal type-A/B objects exist.
- **Computation** (CNF + CaDiCaL 1.9.5, with symmetry breaking):
  - PG(2,5): type A exists, with an explicit 15-point example. Types B and C are UNSAT.
  - PG(2,7): types A, B, C are all UNSAT.
  - q = 11, 13, 17: undecided within budget.
  - The known cap-5 sets of PG(2,13) and PG(2,17) cannot be turned into type A/B by adding one or two holes. The fewest violated lines are 14/21 at q = 13 and 52/53 at q = 17.

### Verdicts
- **Logic — holds** (all three verifiers).
  - The identities, P4, the defect list, Lemma 1, Lemma 2, the type-C elimination, a ≥ 4 and the windows were all re-derived.
  - The symmetry breaking (the PGL(2,q) action on the pencil through x; AGL(1,q) for types B and C) was checked as valid for PG(2,q).
  - Minor slip in Lemma 1: when N23 = 0, ℓ0 may be a sum-4 line, so the weight off ℓ0 is at least M − 4, not M − 3. There are still ≥ 2q − 9 > 0 one-points off ℓ0 for q ≥ 5, so the conclusion is unchanged. Fix the text.
  - Everything except the SAT symmetry breaking uses only the incidence axioms, so it also holds for non-Desarguesian planes with 3 ∤ q.
- **Compute — holds.**
  - The PG(2,5) type-A example was independently verified three times. Its line-sum profile is {1:10, 3:10, 4:11}, with E = 2, a = 4 and N23 = 10, matching the formula; it is terminal.
  - q = 5 types B and C: UNSAT reproduced. An independent CP-SAT model *without* symmetry breaking agrees (A feasible, B and C infeasible).
  - q = 7 types A and B: UNSAT re-solved with CaDiCaL (46 s, 39 s) and Glucose4 (44.5 s, 49.6 s).
  - q = 7 type C: UNSAT, confirmed by independent CP-SAT.
  - The hole checks reproduce (14/21 is the minimum over the two q = 13 sets; 52/53 at q = 17).
  - Caveats:
    - The q = 7 A/B UNSAT has no DRAT certificate and relies on the lead's symmetry-broken encoding. The independent runs without symmetry breaking timed out.
    - Lemma 1 could not be brute-force checked at q = 5, 7 (timeout). As a control, q = 3 does admit E = 6, consistent with the 3 ∤ q hypothesis.
    - The hole check is weak evidence: the known cap-5 sets (24 and 29 points) lie below the type-A window, so it could not have produced type A/B anyway.
- **Novelty — holds** (not found).
  - Searched: PRIOR_ART.md, the dossier (including O14 and §1.3 of 14_DEEP_DIVES), the W12-radon memo, and the web literature on weighted/multiset blocking sets and sets of type (k1,k2). Closest hits: IIG 2008 on weighted t-fold blocking sets mod p; arXiv 1703.07843; arXiv 2411.19201. All of these use nonnegative multiplicities.
  - Classical ingredients: the standard equations / variance identity, and the Tallini Scafati divisibility (n−m) | q for sets of type (m,n), which is behind Lemma 1. Béres–Illés (cap 3 impossible) is also classical.
  - New (not found): the terminal A/B classification, the type-C elimination and the a ≥ 4 windows. These are elementary.

### Honest assessment
- **SOLID** by protocol: logic holds and compute holds, with novelty not found. The scope is modest, and the q = 7 claim is computational evidence, not a proof, until DRAT-certified.
- **Does it advance #1159?** Not directly. It gives c(Π) no new value or bound for any Π.
  - What it does: it shows that the integer-lattice / signed relaxation of cap 4 is almost exact when 3 ∤ q. The only residual pseudo-objects are one or two holes in a 0/1 set, inside narrow size windows.
  - So a lattice or LP-integrality style proof of c ≥ 5 for prime p must, in addition, kill type-A/B objects.
  - Type A exists at q = 5. Hence no q-uniform elimination is possible, and any elimination must use q ≥ 7.
  - At q = 7 the relaxation is exact (UNSAT, uncertified).
  - At q = 13 deciding type A appears to be about as hard as the cap-4 campaign itself (|T| ∈ [31,36] versus s ∈ [24,34] open). So it is not a shortcut for c(PG(2,13)).
- **Publishable?** Not alone. It could be a lemma section in a paper on c(PG(2,13)) or on lattice relaxations of bounded-type blocking sets, once q = 7 is certified and ideally q = 11 settled.
- **Next steps** (in priority order):
  1. DRAT-certify q = 7 types A and B (CaDiCaL proof + drat-trim). This is cheap.
  2. Run q = 11 with cube-and-conquer on the pencil profile at x and on a. For q = 13 type A, a ∈ [4,9]; the a = 4 profile is forced to be (5,2,…,2).
  3. Analytic attempt on type A with a = 4, for q prime. Put the 5-line through x at infinity. Then T_aff is 2q points of AG(2,q) with exactly 2 on each vertical line; lines with a non-special slope meet it in 1–4 points, lines with a special slope in 0–3. Try the Rédei polynomial / direction method here.
  4. Add the implied constraints before any q = 13/17 run:
     - each T-point lies on ≥ a−1 sum-4 lines;
     - for a = 4, 3τ4 + τ3 = q² + 3q + 3.
  5. For 3 | q (e.g. order 9, including the non-Desarguesian planes), classify the E = 6 objects separately. They are essentially sets of type (1,4).

### Evidence
- ./W13-signedsat/cnfsig.py
- ./W13-signedsat/red.py
- ./W13-signedsat/model.py
- ./W13-signedsat/prof.py
- ./W13-signedsat/holecheck.py
- ./ref_W13-signedsat_0/v.py
- ./ref_W13-signedsat_0/a7.out
- ./ref_W13-signedsat_0/b7.out
- ./ref_W13-signedsat_1/ (chk5.py, rerun.out, indep.out, e6.py, nosb.py)
- ./ref_W13-signedsat_2/v.py
- /home/user/erdos-1159/results/q13_cap5.txt
- /home/user/erdos-1159/results/q13_cap5_illes_pisinger24.txt
- /home/user/erdos-1159/results/q17_cap5.txt
- /home/user/erdos-1159/results/q13_cap4_status.md

---

## Bottom line for #1159
- Neither lead changes the status of #1159, and neither changes c(PG(2,13)) ∈ {4,5}.
- W13-galois closes a direction. Its main lasting content is two dossier corrections:
  1. "Linearised methods are blind; exact F_p multiplicity methods are not."
  2. The false "|S| ≥ 2p" claim must not propagate.
- W13-signedsat is a small, correct structural lemma that makes the signed/lattice relaxation of cap 4 nearly exact for 3 ∤ q. Its useful follow-ups are a DRAT certificate at q = 7 and an analytic attack on type A with a = 4.
