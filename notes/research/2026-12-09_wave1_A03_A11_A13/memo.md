# Memo — leads A03, A11, A13 (Erdős #1159), 2026-12-09

## Résumé (français)

**Verdict global : aucune de ces trois pistes ne résout #1159, ni même A03 (c(PG(2,p)) ≥ 5 pour p premier grand).** Il n'y a pas de percée ici. Il y a en revanche des résultats propres et vérifiés, et surtout des obstructions qui disent clairement où une preuve *ne peut pas* passer.

- **A03 (partiel).** Il y a quatre résultats prouvés.
  - **T1** donne au moins q−1 lignes 2- ou 3-sécantes pour un ensemble cap-4, donc la fenêtre de taille passe de √(24q+9) à √(16q+17).
  - **T2** montre que le LP « profils locaux à un point » du dossier §1.4, présenté comme « le calcul le plus prometteur », est faisable pour tout q ≥ 11 : il ne peut pas prouver A03.
  - **T3** est un dictionnaire : un ensemble bloquant de PG(2,p) donne un feuilletage de degré s−p−1, dont les droites invariantes sont les duales des points de S et dont les 4-sécantes sont des singularités radiales.
  - **T4** est une borne de multiplicité p+2 pour le p-diviseur aux points radiaux.
  - Côté expérimental, tous les ensembles cap-4 testés donnent un feuilletage **p-fermé**, contre presque aucun ensemble bloquant aléatoire. C'est le seul signal structurel vraiment neuf, et il reste une conjecture.
  - Les vérificateurs confirment T1–T4. Il y a des erreurs secondaires : un comptage cap-5 (29/60 et non 30/60), un degré de Δ décalé de p, et une étape de Bézout qui est vide précisément dans le cas p-fermé.
  - Formellement l'ensemble n'est **pas SOLIDE** (compute = flawed), mais T1, T2 et T4 le sont individuellement.
- **A11 (obstruction).** Le « polynôme de recouvrement dual » n'est qu'une reformulation du problème : sa partie mod p est vide, sa partie entière est le problème lui-même. A11 doit être rétrogradé.
  - Le seul résultat neuf est (D) : t2+t3 ≥ p−2 par mod 3. C'est essentiellement T1 d'A03, en un peu plus faible.
  - Deux erreurs :
    - l'inégalité de Bézout 2t4+t3 ≤ k(k−1) est fausse telle qu'écrite (contre-exemple p=5, s=9) et ne vaut qu'en excluant les droites par le point de base ;
    - les tailles 11 et 12 à p=7 ne sont pas « ouvertes » : la taille 11 est exclue par Blokhuis, la taille 12 très probablement par la caractérisation du triangle projectif (à vérifier). Le minimum serait alors 13 = 2p−1.
- **A13 (partiel).**
  - Le **lemme de réparation** est correct dans tout plan projectif : peu de droites extérieures (≤ q^{1−ε}) se réparent avec O(1/ε) de cap en plus. Sa nouveauté est inconnue.
  - Mais le corollaire « pour chaque C fixé, e_C ≥ 1 ⇔ e_C ≥ p^{1−o(1)} » est **faux tel qu'énoncé** : c'est une erreur de quantificateurs, l'équivalence ne vaut que pour tous les C à la fois.
  - La conjecture « e_5(p) ≈ c·p² » est **réfutée** : un vérificateur a construit des ensembles cap-5 bloquants de PG(2,23) et PG(2,29), donc e_5 = 0 à ces deux ordres.
  - e_2 n'est exact que dans les plans qui ont un ovale.

**Ce qui fait réellement avancer :**
1. **La méthode de comptage est épuisée.** Le LP local (T2), le second moment (A13) et les relaxations algébriques (A11) n'ont aucune prise, et tous les comptages de degré/Bézout perdent le même facteur **2/3** (A03-O).
2. Une preuve de « cap 4 impossible pour p grand » devra donc utiliser **la primalité de p globalement**. Rappel : des ensembles cap-4 existent dans PG(2,8) et PG(2,16).
3. Le seul outil candidat identifié pour gagner ce facteur 3/2 est la **p-fermeture du feuilletage** (A03-E), combinée à une intégrale première rationnelle de degré contrôlé et aux bornes de Weil / Stöhr–Voloch. C'est spéculatif mais testable.

**Publiable ?** Pas en l'état. T1 + T2 + le lemme de réparation d'A13 pourraient faire une courte note, si la nouveauté résiste à une lecture de Béres–Illés 1993 et Boros, non encore faite. Le dictionnaire feuilletage (T3/T4) avec la conjecture de p-fermeture est plus intéressant, mais il faut d'abord un vrai théorème.

**Prochaine étape recommandée (priorité 1) :** tester la conjecture de p-fermeture à p = 11 et 13 sur beaucoup plus d'ensembles cap-4, sur des quasi-cap-4 (une seule mauvaise droite, données des cas PG(2,13) du repo) et sur des cap-5. Si elle tient, chercher pourquoi : radialité forcée ⇒ p-courbure nulle ?

---

## Scoring rule

A result is **SOLID** only if logic = holds AND compute = holds. Verdict order below: [logic / compute / novelty].

| Lead | Kind | Logic | Compute | Novelty | SOLID? |
|---|---|---|---|---|---|
| A03 | partial-theorem | holds | flawed (secondary claims) | holds (parts not found in literature; unchecked vs Béres–Illés) | **No** as a package. T1, T2, T4 individually solid. |
| A11 | obstruction | flawed | flawed | holds | **No**. Part (D) and the obstruction conclusion are individually sound. |
| A13 | partial-theorem | flawed | flawed | holds (Thm 1 not found) | **No** as stated. Thm 1 and Thm 2 are individually sound; the corollary is not. |

---

## A03 — cap 4 impossible in PG(2,p), p large (stability of near-(1,4) sets)

**Outcome kind:** partial theorem plus obstruction. A03 itself is **not proved**.

### Statements
- **T1 (defect-line lemma, any plane of order q with 3 ∤ q).** Let S be a cap-4 blocking set and D = t2+t3.
  - If s ≡ q+1 (mod 3), then D ≥ q−1. Proof: an outside point on exactly one defect line would have a2+2a3 ∈ {1,2}, which is not 0 mod 3.
  - Otherwise every outside point lies on a defect line, which gives D ≥ q−1 for q ≥ 11.
  - With the exact identity 8D = 24q+9−(2s−4q−5)², this gives **|2s−4q−5| ≤ √(16q+17)**. The previous window was √(24q+9) (Boros / Béres–Illés).
- **T2 (obstruction).** The single-point local-profile LP of dossier 14_DEEP_DIVES §1.4 is feasible for every q ≥ 11.
  - The construction is explicit, near the centre of the window. It was checked numerically for 18 values of q from 5 to 97, with 8 to 38 feasible values of s each.
  - So the LP cannot prove c ≥ 5.
- **T3 (foliation dictionary, PG(2,q)).** In the dual plane, ∏_{P∈S} L_P = det(A, X, X^q) (Hilbert–Burch), with A of degree d = s−q−1. A is unique modulo X·F_q[X]_{d−1} when d < q.
  - Every L_P is invariant under A.
  - At the dual of a line with k = |l∩S|: the field is singular iff k ≥ 2, its linear part is radial if k ≥ 3, and its 2-jet is radial if k ≥ 4.
- **T4.** At a radial singularity with eigenvalue c ∈ F_p^*, the p-divisor Δ = v ∧ v^p vanishes to order ≥ p+2. The reason is that resonances occur only in degrees ≡ 1 (mod p).
- **Evidence / conjecture (E).**
  - The Rédei curve was always squarefree.
  - The foliation is **p-closed for every cap-4 set tested**: 19 sets at p=5, 81 at p=7, 2 at p=11, plus IP24 at p=13 (which is cap 5).
  - By contrast, about 93% of random minimal blocking sets at p=7 are not p-closed.
  - Conjecture: every cap-4 set with s < 2p gives a p-closed foliation.
- **Obstruction (O).** Every degree or Bézout count found gives about 2/3 of what is needed. Examples:
  - 2t4'+t3' ≤ d(d−1), about 2p²/3 against p²;
  - Δ restricted to L_P.
  
  These counts become a contradiction only for s < ~3p/2, which is Blokhuis's range.

### Verdicts
- **Logic: holds.** T1–T4 were checked line by line.
  - The T2 conclusion is overstated. Only the profile LP is dead, not "first-order counting". The LP is strictly weaker than T1: it accepts s = 183 and s = 225 at q = 101, and s = 26 at q = 16, all of which T1 excludes.
  - In (O), deg Δ is off by p. The projective degree is p(d−1)+d+2.
  - The Bézout step is vacuous when Δ ≡ 0, which is exactly the p-closed case.
- **Compute: flawed (secondary claims only).** An independent recomputation confirms T1 on all data, including new PG(2,4) and PG(2,8) sets. It also confirms the T2 counts, T3 radiality, T4 multiplicities ≥ 9 at p=7, and p-closedness on all cap-4 sets. Mismatches:
  - The cap-5 figure is 29 of 60 p-closed, not 30. Also, 4 of those 60 "cap-5" sets are really cap-4; among genuine cap-5 sets the figure is 25 of 56.
  - deg Δ' = p(s−p−3)+1, so the threshold in (O) becomes s < (3p+8)/2. The 2/3 conclusion is unchanged.
  - L_P can occur in Δ with multiplicity up to 4, so the restriction to L_P can be identically zero.
  - The list of multiplicities is incomplete: 11 and 24 also occur, both at c = 0, which T4 does not cover.
- **Novelty: holds, provisionally.**
  - Already known: the mod-3 lemma (dossier / plasma), the window √(24q+9) (Béres–Illés Állítás 2.2), the ideal of PG(2,q) given by the minors of [X; X^q] (classical), and the Rédei decomposition.
  - **Not found** in the sources searched: the D ≥ q−1 refinement, T2, the foliation reading T3, T4, and p-closedness.
  - Béres–Illés itself could not be opened (host blocked).

### Honest assessment
- **Does it advance #1159?** Not directly.
  - Its main value is negative and precise. It kills the dossier's top-ranked §1.4 computation, and it isolates a uniform 2/3 barrier for single-curve degree counts.
  - T3/T4 bring a genuinely new toolbox (char-p foliations, p-curvature) to the problem.
  - The p-closedness signal is the most promising concrete lead produced in this batch. But the Δ-based counting route is empty exactly when p-closedness holds, so p-closedness must be exploited differently, for example through a rational first integral of bounded degree combined with Weil / Stöhr–Voloch bounds.
- **Publishable?** T1 + T2 might make a short note, if novelty survives Béres–Illés and Boros. T3/T4 without a theorem built on them would not be publishable; with a proved p-closedness statement they might be.
- **Next step.**
  1. Run p-closedness tests at p = 11 and 13: cap-4 sets, near-cap-4 sets (one bad line, from the repo's PG(2,13) case data), and cap-5 sets with d < p.
  2. If p-closedness separates cap 4 from cap 5, try to prove it, either from radiality at all points with k ≥ 3, or from the conjugation structure of the p-th power.
  3. Then compute minimal-degree first integrals; the p=5, s=9 example has degree 11.
  4. Literature check: Pereira on invariant curves in positive characteristic, and "Rédei polynomial and foliation".

---

## A11 — dual covering polynomial and the vanishing ideal of PG(2,p)

**Outcome kind:** obstruction. A11 is a reformulation of the problem, not a new handle.

### Statements
- **(A)** Without the splitting condition there is nothing to say. There are polynomials of degree p+2, and of every degree ≥ p+5, that lie in the ideal I of PG(2,p) and have multiplicity exactly 1 at every rational point. This is the companion-matrix construction, and it is known in substance (Tallini; Homma–Kim; Homma 2019).
- **(B)** The splitting condition gives exactly the load vector mod p, which is a codeword.
  - The mod-p relaxation is empty.
  - The integer version, x = Aw, is equivalent to the problem with signed weights. In that version Σw(w−1) ≤ 6, so at most 3 points have weights outside {0,1}.
  - (B)(ii) follows from the known Smith normal form of the incidence matrix (Black–List, Lander).
- **(C)** The vector field V (degree k = s−p−1) is logarithmic for the line arrangement, and F = det(P, P^p, V). This is the same object as A03's T3; two agents reached it independently. The local and Chern counts give nothing beyond Blokhuis–Brouwer.
- **(D)** Mod-3 pencil identity:
  Σ_{l∈D, l∋Q}(x_l − 1) ≡ s−p−1 + p·1_S(Q) (mod 3).
  It gives t2+t3 ≥ p−2 and the window |s−(4p+5)/2| ≤ √(16p+25)/2.
- **(E)** Half-p barrier. In the cap-4 window, deg Q ≈ p is far above the (p+1)/2 range where lacunary-polynomial methods apply. At s = 2p−1 the lacunary identities are empty.

### Verdicts
- **Logic: flawed.** (A), (B) and (D) are correct, as is (C) up to the non-uniqueness of V when k ≥ p. The flaws:
  - The (E) Bézout inequality is stated without proof; it needs Q and ∂Q/∂T to share no component.
  - The p=7 sizes are mis-stated: 11 is excluded by Blokhuis, and 12 is likely excluded by the projective-triangle characterisation (recalled, not checked).
- **Compute: flawed.**
  - 2t4+t3 ≤ k(k−1) is **false** for the global counts. At p=5, s=9 we have 2·3+4 = 10 > 6. It holds once lines through the Rédei base point are excluded, which is A03's primed version, so A03 had it right.
  - (A), (B)(iii), (D), the SAT size data at p=5, and the irreducibility of Q were all confirmed. Caveat: Q was computed only on minimal subsets.
- **Novelty: holds for (D)**, which was not found in the literature. (A) is known, (B)(ii) is known in substance, and (C) is a reformulation.

### Honest assessment
- **Does it advance #1159?** No.
  - Its value is in demoting A11 from "promising" to "reformulation", which is well supported.
  - (D) is dominated by A03's T1. Both rest on the same mod-3 pencil identity, but T1 gets D ≥ q−1, giving √(16q+17), against p−2, giving √(16p+25).
  - The size data support a small conjecture: **every cap-4 blocking set of PG(2,p) has at least 2p−1 points.** This is exact at p=5 and p=11 (Klein, 21 points, smallest known), and at p=7 once size 12 is settled.
- **Publishable?** Not on its own. (D) should be merged into the T1 note.
- **Next step.**
  1. Drop A11 as a standalone route.
  2. Check the size-12 case at p=7: is a 3(p+1)/2-point blocking set necessarily a projective triangle for p prime? Use the literature, or a 12-point SAT search, which is cheap.
  3. Try the s ≥ 2p−1 conjecture for s ≤ 2p−2, where the lacunary identities σ_j = 0 are non-empty. This is a realistic, self-contained target.

### Data note
Dossier `data/known_values.csv` lists "best" sizes 10 for PG(2,5) and 16 for PG(2,7). Verified cap-4 sets of sizes 9 and 13 exist (A11/cap4_p5.txt, c4_p7_s13.txt). The c values are unaffected, but the column should be updated (repo is read-only here; flagging only).

---

## A13 — e_C(q), the minimum number of external lines at cap C

**Outcome kind:** partial theorem.

### Statements
- **Theorem 1 (repair lemma, any projective plane).**
  - (a) e_C ≤ C+2 ⇒ c ≤ C+1.
  - (b) (e_C−1)(e_C−2)/2 ≤ q ⇒ c ≤ C+2.
  - (c) N·binom(e_C, k) < (q+1)^k ⇒ c ≤ C+k−1. In particular, e_C ≤ q^{1−ε} ⇒ c ≤ C + ⌈2/ε⌉ − 1.
  - Contrapositive: c ≥ C+K ⇒ e_C > (K!)^{1/K}(q+1)^{1−2/K}.
- **Theorem 2 (classical counting).** C·t0 = s² − (Cq+C+1)s + CN + Σ_{i=2}^{C−1}(i−1)(C−i)t_i.
  - It gives e_3 ≥ (3q²−12q−4)/12.
  - It gives e_2 = q(q−1)/2.
  - It is vacuous for C ≥ 4 at the critical sizes.
- **Data.**
  - Curve-union upper bounds give e_4 ≲ p²/4, e_5 ≲ p²/6 and e_6 ≲ p²/9.
  - e_3: the best cubic gives an upper bound of about 0.21–0.24·p², against a proved lower bound of about 0.25p² − p.
  - e_3(5) = 3 exactly, by MILP.
- **Second-moment obstruction (evidence).** Second-order profile counting, even with the mod-3 refinement, is consistent at cap 4.

### Verdicts
- **Logic: flawed.**
  - Theorem 1 (a)–(c) and Theorem 2 are correct.
  - **The corollary has a quantifier error.** "For each fixed C, e_C(p) ≥ 1 eventually ⇔ e_C(p) ≥ p^{1−o(1)}" is not proved. The correct statement is uniform: "for all C, e_C(p) ≥ 1 eventually" ⇔ c(p) → ∞ ⇔ "for all C, e_C(p) ≥ p^{1−o(1)}". For a single C, e_C ≥ 1 only gives c ≥ C+1. Amplification works at a lower cap, not at the same cap.
  - The claim "lower bounds at fixed C ≥ 4 are exactly as hard as #1159" is unsupported.
  - "e_2 exact" needs an oval, which is open for general planes.
- **Compute: flawed.**
  - Recomputed and confirmed: the cubic values, the lower bounds, e_3(5) = 3, and the curve fractions.
  - **But e_5(23) = e_5(29) = 0.** A verifier built Singer-orbit cap-5 blocking sets: 56 points in PG(2,23), fully re-verified against all 553 lines; and 78 points in PG(2,29), where only the summary was re-checked. This contradicts the annealing values (3 and 20) and the suggestion that e_5 ≈ c·p².
  - The evidence file curves.py is missing.
  - The annealer is weak.
- **Novelty: holds.** Theorem 1 was not found in the literature, though it is an elementary alteration argument and folklore versions may exist. Theorem 2 is classical.

### Honest assessment
- **Does it advance #1159?** No.
  - Theorem 1 is a clean, correct reduction for the *positive* side: a bounded-cap construction only needs to reach p^{1−ε} uncovered lines. But the hard regime, Θ(p²) uncovered lines (cf. O13), is untouched.
  - The conjecture "e_C(p) ≥ c_C p²" must be withdrawn for C = 5, since e_5 = 0 at p = 23 and 29. It is unsupported for C = 4: the data are weak annealing, and the true e_4(p) may be 0.
  - The C = 3 gap between 1/4 and 1/3 is a nice side problem, but it is not #1159.
- **Publishable?** Theorem 1 alone is a lemma for a larger paper, not a paper.
- **Next step.**
  1. Restate the corollary correctly.
  2. Low priority for the user's goal: push Theorem 1(c) to Θ(q) external lines, using nibble or power-of-choices.
  3. More relevant: the Singer-orbit cap-5 witnesses at p = 23 and 29 should be recorded in the dossier, which currently has no witness file for them.

---

## Cross-lead synthesis (what to do next for the "breakthrough" goal)

1. **Converged facts.** Two independent agents (A03 T3, A11 C) derived the same vector-field / foliation object. Two (A03 T1, A11 D) derived the same mod-3 defect bound; A03's version is sharper. Three (A03 T2, A11 B, A13 second moment) show that counting and relaxation methods are consistent at cap 4. **Conclusion: counting is exhausted. The proof must use global algebra that sees p prime.**
2. **The 2/3 barrier** is the single sharpest diagnostic. Every Bézout or degree count gives about (2/3)p² against p². Any new idea should be judged first on whether it can provide a factor 3/2.
3. **Best concrete lead:** the p-closedness of cap-4 foliations (evidence only).
   - Plan: run tests at p = 11 and 13, including cap-5 and near-cap-4 controls. Then either prove p-closedness or find a counterexample. If it holds, bound the degree of a rational first integral and contradict Weil-type point counts.
   - This uses primality, through F_p-eigenvalues and E^p = E, which is exactly what the obstructions demand.
4. **Small provable target:** cap-4 ⇒ s ≥ 2p−1 in PG(2,p). It fits all the data and is in a range where lacunary identities are non-empty.
5. **Status: nothing here is a theorem about c(PG(2,p)) beyond what was known.** Novelty of T1, T2, T3, T4, A11-D and A13-Thm 1 is "not found in the sources searched". Béres–Illés 1993 and Boros were not read in full.

## Files
- A03 evidence: /tmp/claude-0/s/421344227245/scratchpad/atk/A03/ (lp.py, foliation.py, pcall2.py, pctest*.py, deltamult.py, firstint.py, cap4_p5.json, cap4_p7.json, klein11.json, ip24.json, …)
- A03 independent check: /tmp/claude-0/s/421344227245/scratchpad/atk/ref_A03_1/ (t1.py, fol.py, runfol.py, tab5.py, degD.py, rnd.py)
- A11 evidence: /tmp/claude-0/s/421344227245/scratchpad/atk/A11/ (thm1.py, redei.py, analyze.py, cap4_p5.txt, cap4_p7.txt, c4_p7_s13.txt, cap4_p11.txt)
- A11 independent check: /tmp/claude-0/s/421344227245/scratchpad/atk/ref_A11_1/ (chk.py, bez.py, sat.py, ideal.py)
- A13 evidence: /tmp/claude-0/s/421344227245/scratchpad/atk/A13/ (ec.c, cubic.py, milp.py, anneal_ec.txt; curves.py missing)
- A13 counter-data (cap-5 witnesses): /tmp/claude-0/s/421344227245/scratchpad/atk/ref_A13_1/s23_c5.txt, /tmp/claude-0/s/421344227245/scratchpad/atk/ref_A13_1/s29_c5.txt, verify.py, singer.py
- Dossier references: /home/user/erdos-1159/docs/dossier/erdos1159_dossier_2026-12-09/14_DEEP_DIVES.md (§1.4), data/known_values.csv
