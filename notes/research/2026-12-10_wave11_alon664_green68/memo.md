# Memo W11: W11-alon664 and W11-green68 (Erdős #1159)

Date: 2026-12-10. Author: synthesis subagent. Repo is read-only; nothing was posted anywhere.

## Résumé (français)

- **Aucun des deux leads ne fait avancer directement #1159.** Ni l'un ni l'autre ne dit quoi que ce soit sur le cas λ = 1 avec p premier → ∞. Aucun résultat n'est SOLIDE au sens strict de la règle (logique = holds ET calcul = holds).
- **W11-alon664 (logique : flawed, réparable ; calcul : holds ; nouveauté : holds, rien trouvé).**
  - Le cœur, le lemme du pinceau (D) et le théorème (E), est correct. Le théorème (E) dit ceci : pour λ = ω(log q) plans d'ordre q reétiquetés au hasard sur un même ensemble de points (un 2-design avec ce λ), tout ensemble bloquant commun a une ligne contenant au moins ≈ min{ln(λ/ln q), ln q} de ses points. Le cap minimal vaut Θ(log q) pour λ = q^Θ(1).
  - Le vérificateur de logique a relevé trois défauts mineurs, chacun réparable en une ligne :
    - (A) : il faut ln(pq) au lieu de ln q, ou bien p = q^{-o(1)}.
    - (E) : il faut arrondir C à sa partie entière.
    - (E) : C doit être plafonné explicitement pour λ grand.
  - Une fois corrigé, le résultat serait SOLIDE. Il est sans doute de niveau folklore et non publiable seul.
  - Négatifs utiles :
    - La relaxation « sous-famille de droites » est triviale : C = 1.
    - Le mécanisme d'Alon (#664) ne se transfère pas aux plans. L'obstacle commun à toutes les variantes est une borne d'entropie sur N_C(Π,s).
  - La note remark191 d'Alon n'a pas été relue : (A) reste une reconstruction.
- **W11-green68 (logique : holds ; calcul : flawed ; nouveauté : holds, rien trouvé).**
  - Le théorème A (transfert grille → F_p^2 tant que (n−1)^2 < p) est correct et folklorique. Les constructions probabilistes récentes sans k+1 points alignés ne passent à F_p^2 qu'à la taille k√p, donc rien pour #1159.
  - Le théorème B (sous-ensembles de Bohr via la jacobienne sur une courbe lisse de degré D, densité δ < 1/D, au plus D−1 points par droite) est correct. Il est classique pour D = 3. Il est peut-être nouveau pour D ≥ 4, mais c'est mineur et ces ensembles ne sont jamais bloquants (AGY).
  - La partie numérique est fausse sur un point : la recherche tabou est sous la borne cubique pour C = 3 à TOUS les p testés, et sous deux coniques dès p = 29 pour C = 4. Le récit d'un croisement vers p ≈ 31 est donc un artefact. Les chiffres d'ajustement de courbes sur les témoins cap 5 ne sont pas reproductibles.
  - Le texte primaire de Green est resté inaccessible. Il y a une incohérence avec PRIOR_ART.md, qui le marque « [read] ».
- **Prochaines étapes.**
  - Relire remark191 et le texte de Green si l'accès réseau le permet.
  - Côté (F) : l'indépendance multi-pinceaux, avec r ≥ 3 classes parallèles dans AG(2,p).
  - Tester la conjecture C3, sans doute fausse, avant d'y investir.
  - Abandonner les pistes comptage/containers, Bonferroni et transfert de grille.

---

## Summary table

| Lead | Kind | Logic | Compute | Novelty | SOLID? |
|---|---|---|---|---|---|
| W11-alon664 | partial-theorem | flawed (3 one-line fixes) | holds | holds (no prior statement found; likely folklore) | **No** as written; the core (D)+(E) would be SOLID after the fixes |
| W11-green68 | partial-theorem | holds | flawed (numerics section) | holds (none found; A folklore, B new only for D ≥ 4 at best) | **No** under the rule. Theorems A and B are logically sound; the evidence section is wrong |

Neither lead touches λ = 1 / PG(2,p), p → ∞. Neither changes the status of #1159.

---

## 1. W11-alon664: Alon's #664 mechanism versus planes

### Outcome kind

Partial theorem plus negative results (obstructions).

### Statement (condensed)

Π is any projective plane of order q, and n = q^2+q+1.

- **(A) Reconstruction of Alon's #664 mechanism.** Keep each incidence independently with probability p, and let m = 1−p. Then whp every transversal B of the thinned lines A_L has max_L |B∩A_L| ≥ (1−o(1)) p ln q / ln(1/m).
  - For p = 1/2 this gives (1/2 − o(1)) log2 q.
  - It requires q^{1−o(1)} deleted incidences per line.
  - This is a reconstruction: remark191.pdf could not be fetched.
- **(B) The "subfamily of lines" relaxation is trivial.** If F misses a line l0, then S = l0 meets every line of F exactly once, so c(F) = 1.
- **(C) Point deletion.** If R meets every line, then c(Π|R) ≥ c(Π), and c(Π|R) is the least cap of a blocking set of Π inside R. The first moment for a random half R needs Σ_s N_C(Π,s) 2^{−s}.
- **(D) Pencil lemma.** Let T be a uniform s-subset with q+1 ≤ s ≤ Cq and q ≥ 4C. Then P(T blocks Π) ≤ 2(q+1) exp(−(q+1)e^{−C'}), where C' = C(1+2C/q).
- **(E) Theorem.** Take λ independently relabelled planes of order q on one n-set; their union is a 2-(n,q+1,λ) design.
  - Under explicit hypotheses, whp no S blocks all of them while having cap ≤ C in Π_1.
  - If λ/ln q → ∞, the minimum cap is ≥ (1−o(1)) min{ln(λ/ln q), ln q}.
  - The minimum cap is always ≤ e^2 ln(4λn).
  - So it is Θ(log q) for λ = q^a.
- **(F) Conjecture, unproved.** P(a uniform Kq-set blocks PG(2,q)) ≤ q^{−c_K q}.
- **Numerics.** Exact CP-SAT runs on λ-fold copies of PG(2,5) and PG(2,7) suggest the cap grows slowly with λ. These are upper bounds only and weak evidence.

### Verdicts

- **Logic: flawed. The gaps are minor and the core is valid.**
  - (D) and (E) were checked line by line. They hold for every projective plane; no Desarguesian fact is used.
  - Gap 1, in (A): the union-bound condition actually yields t ≤ (1−o(1)) p ln(pq/(t ln q))/ln(1/m). The stated p ln q/ln(1/m) is therefore unproved for p = q^{−β}.
    - Fix: write ln(pq), or restrict to p = q^{−o(1)}. The case p = 1/2 is fine.
    - The #664 claim |A_L| ≥ 0.4√n also needs its own Chernoff bound over lines.
  - Gap 2, in (E): a cap ≤ C only gives |S| ≤ Cq + C/(q+1). Taking C real, as in C = L − 2 ln L, can leave the range of (D). Fix: use ⌊C⌋.
  - Gap 3, in (E): the choice C = L − 2 ln L satisfies hypothesis 1 only for λ up to about q ln^2 q / 2. For larger λ, C must be capped at about ln q − 2 ln ln q − O(1). The "min" in the statement is right, but the proof does not carry this out.
- **Compute: holds.**
  - bounds.py reproduces the q = 1009 certification thresholds λ = 106, 465, 2265 for caps ≥ 3, 4, 5. These are exact thresholds: the log-probability at λ−1 is positive.
  - CP-SAT reruns match the jsonl files and the summary table: p = 5 at λ = 1, 6, 8 and p = 7 at λ = 2. The table is consistent with c(PG(2,5)) = c(PG(2,7)) = 4 in known_values.csv.
- **Novelty: holds.** No prior statement of (D)+(E) or anything equivalent was found.
  - Sources checked: PRIOR_ART.md, dossier files 07, 09, 10 and 14, and web searches. Nearby work found: Asgarli–Ghioca–Yip 2510.15332, multiple blocking sets 1703.07843 and 2512.24689, 2410.07937, 2605.23644.
  - (C) is already in the dossier (14 §4), so it is not new.
  - (E) is a routine first-moment argument and plausibly folklore.

### Honest assessment

- **Does it advance #1159?** No. #1159 is the case λ = 1, and (E) needs λ = ω(log q). The gap is exactly the pencil loss: one pencil certifies only exp(−Θ(q)) improbability, against q^{Θ(q)} candidate sets. Even Conjecture F would only reach λ → ∞ slowly, never λ = 1.
- **What it usefully clarifies (obstruction level).**
  - Alon's #664 argument does not fail because of the property |A_L ∩ A_L'| ≤ 1; Alon's family has that property.
  - It fails because a single plane with full pair coverage gives no gain per candidate set. Every pair-covering randomisation, such as point deletion, shares its coins across lines.
  - All routes need an entropy bound on N_C(Π,s).
  - The relaxation to a subfamily of lines is dead (C = 1).
  - The completion of Alon's family to a pairwise balanced design (PBD), and the Fisher-type obstruction to it, remain a heuristic sketch.
- **Publishable?** Not alone. It might serve as a remark or section in a survey-style note on relaxations of #1159, after the three fixes and after reading remark191.
- **Status after fixes.** (D)+(E) would be SOLID, novelty unknown or likely folklore. (A) stays labelled as a reconstruction. (F) is a conjecture.
- **Next steps.**
  1. Fix gaps 1–3; each takes one line.
  2. Fetch remark191.pdf, which needs web.math.princeton.edu to be reachable, and align (A) with it. The dossier paraphrases Alon's parameters as "≥0.2n lines each avoiding B with prob ≥ n^{−0.4}", which differ from the p = 1/2 reconstruction.
  3. Prove multi-pencil independence for a uniform Kq-subset of AG(2,p) with r ≥ 3 parallel classes. The case r = 2 is rigorous; r ≥ 3 is a Latin-square-type dependence. This would give (E) for every λ → ∞.
  4. Do a targeted literature check on common blocking sets of several planes and on bounded-cap blocking sets of 2-designs with λ > 1.

Evidence files are in ./W11-alon664/code/: kfold.py, kfold_p5.jsonl, kfold_p7.jsonl, bounds.py. The verifier's check script is ./ref_W11-alon664_1/chk.py.

---

## 2. W11-green68: Green's Problem 68 commentary

### Outcome kind

Partial theorem (two elementary or standard theorems), evidence, and a barrier analysis.

### Statement (condensed)

- **(0) Source status.**
  - Green's text could not be read: people.maths.ox.ac.uk is blocked, and the list is "available on request" per KNS 2502.00176.
  - Second-hand content comes from the repo brief, the plasma archive and Grebennikov–Kwan 2510.17743. Problem 68 is the grid no-three-in-line problem. Its commentary conjectures that any A ⊂ F_p^2 with O(1) points per line has all but o(p) of its points on a curve of bounded degree, and suspects that c(PG(2,p)) → ∞.
  - **Inconsistency:** PRIOR_ART.md (lines 165 and 256) marks Green #68 as "[read]" with an Oxford URL. This must be reconciled before anyone quotes Green.
- **Theorem A (lattice transfer).** If (n−1)^2 < p, reduction mod p preserves collinearity exactly on the grid [0,n−1]^2. So grid sets with at most k points per line correspond to sets in AG(2,p) with at most k points per line.
  - Consequence: the 2025–26 probabilistic constructions with no k+1 points on a line (Grebennikov–Kwan; GGGKKP 2607.05255; KNS) transfer only at size k√p = o(p).
  - They are neither counterexamples to Green 68 nor tools for #1159.
- **Theorem B (Jacobian–Bohr).** Let X be a smooth plane curve of degree D ≥ 3 and fix δ < 1/D. Then there is A ⊂ X(F_p) with at most D−1 points on every line and |A| ≥ δ|X(F_p)| − O_D(√p log p).
  - The proof uses a character of maximal order on J(F_p), a phase window, and a Weil bound of (2g−2)√p.
- **Computation.** Tabu search for large cap-C sets in PG(2,p) with p = 23..61, plus RANSAC curve fitting on cap-5 blocking witnesses at p = 23 and 29.
- **Barrier analysis.**
  - Counting and containers only bound how many such sets exist.
  - The Bonferroni / pseudorandom dichotomy is empty: a bounded cap forces T_j = 0 for j > C.
  - Bohr subsets of curves cannot be blocking sets, by AGY.
  - Grid transfer stops at √p.

### Verdicts

- **Logic: holds.**
  - Theorem A: |Δ| ≤ (n−1)^2 < p, π is injective, and the line at infinity contains no grid points. Correct.
  - Theorem B, all five steps verified:
    - the exponent satisfies N ≥ √p − 1;
    - Bézout plus linear equivalence give Σι(P_i) = κ;
    - the phase window has length Dδ < 1 and avoids a;
    - the Lang-torsor sheaf gives the bound (2g−2)√p, and for g = 1 the sum is exactly 0;
    - Erdős–Turán finishes the count.
  - Minor issues:
    - The claim of "not uniformly definable" for D = 4 is unproved. A fix is to take δ irrational and use Chatzidakis–van den Dries–Macintyre; otherwise soften it to a remark.
    - The heuristic first-moment threshold p^{1−1/C} equals √p only when C = 2. The real reason the transfer stops at √p is the area bound in Theorem A.
    - Conjecture C3 may well be false: a full conic plus a suitable positive-density arc on a second conic could exceed (1+o(1))p. Test it before investing.
  - The implication "Green 68 ⇒ c(PG(2,p)) → ∞" is fine: the o(p) exceptional points block only o(p^2) lines, while AGY gives about 2^{−D}p^2 lines missing the curve.
- **Compute: flawed.**
  - The claim that "unstructured search falls below the algebraic baselines from p ≈ 31 on" is false. The verifier recomputed max #E(F_p) by brute force (ec.py):
    - **C = 3:** the search is below the elliptic-cubic baseline at every tested p, including p = 23 (32 vs 33). Other pairs: 29: 37/40; 31: 38/43; 37: 43/50; 41: 45/54; 43: 47/57; 47: 50/61; 53: 53/68; 59: 57/75; 61: 58/77.
    - **C = 4:** the search beats two conics (2p+2) only at p = 23 (50 vs 48). It is already below at p = 29 (58 vs 60).
    - So the "crossover" is an artefact of a weak search.
  - The curve-fit numbers for the cap-5 witnesses cannot be reproduced:
    - no witness sets or curvefit logs were supplied;
    - the dossier's best_p29.json is a cap-6 set of 91 points, not a cap-5 set of 78;
    - the dossier has no p = 23 set.
- **Novelty: holds (nothing prior found).**
  - Theorem A is almost certainly folklore (the standard small-determinant trick) and should not be presented as new.
  - Theorem B for D = 3 is the classical coset arcs on elliptic cubics (Zirilli/Voloch; dossier lead C10). It is possibly new for D ≥ 4. Searched: Korchmáros–Nagy–Szőnyi (JCTA 2023), math/0003180, math/0702770, 2306.01134 and 1908.10772. None states it.

### Honest assessment

- **Does it advance #1159?** No.
  - Green's commentary provides an expert conjecture, not a method, and the reduction from Green 68 to #1159 for primes was already in the repo.
  - Theorem A rules out one tempting source of counterexamples or tools: the recent grid constructions.
  - Theorem B calibrates what Green 68 must allow: arbitrary subsets of curves of degree ≥ C+1. These sets are never blocking sets.
- **Publishable?** Not by itself.
  - Theorem B for D ≥ 4 might merit a short note on arcs from curves after a proper literature check, but it is marginal and not about #1159.
  - Theorem A is folklore.
- **Required corrections.**
  - Restate the numerics as: "the search is below the cubic baseline at every tested p for C = 3, and below two conics from p = 29 for C = 4".
  - Drop the witness curve-fit numbers unless the witness sets and logs are supplied.
  - Mark "non-definable" as a remark, or add the irrational-δ argument.
  - Reconcile the PRIOR_ART "[read]" tag with the "unreachable" status.
- **Next steps.**
  1. Obtain Green's manuscript through a legitimate channel (network allowance or a user-supplied PDF) and quote Problem 68 verbatim into PRIOR_ART.md.
  2. Before any work on Conjecture C3, test it against the two-conic counter-idea and against the Ball/Daskalov m_3(2,p) tables (for example 23 at p = 13).
  3. Do not pursue: counting/containers, Bonferroni/pseudorandom dichotomies, or grid-transfer constructions.

Evidence files:
- ./W11-green68/work/karc2.c
- ./W11-green68/work/curvefit.py
- ./W11-green68/work/runA.txt
- ./W11-green68/work/runB.txt
- verifier: ./ref_W11-green68_1/ec.py

---

## Overall

- **Status of #1159:** unchanged.
- **New rigorous content:**
  - λ-fold pencil theorem (E) on 2-designs: valid after three trivial fixes; novelty unknown, likely folklore.
  - Lattice transfer (folklore).
  - Jacobian–Bohr arcs on degree-D curves: correct; novel at most for D ≥ 4.
- **New obstruction knowledge:**
  - Alon-type first-moment arguments fail for a single plane because pair coverage plus the lack of independent coins give no gain per candidate set.
  - All routes need an entropy bound on N_C(Π,s), the number of cap-C blocking sets of size s.
  - Grid-probabilistic constructions cap out at √p.
- **Most promising concrete follow-up:** multi-pencil independence in AG(2,p) with r ≥ 3 parallel classes. It extends (E) to every λ → ∞, but not to λ = 1.
