# Memo — Wave 2 : W2-eK-growth et W2-bulk (Erdős #1159)

Date : 2026-12-10. Sources : rapports des pistes et des trois vérifications par piste (logique / calcul / nouveauté). Fichiers de preuve sous ./W2-eK-growth/ et ./W2-bulk/.

## Résumé (français)

- **Aucune des deux pistes ne tranche #1159.** Aucune n'est SOLIDE au sens strict de la règle (SOLIDE = logique « holds » ET calcul « holds »). Dans les deux cas, le vérificateur « calcul » a rendu « flawed ». Le défaut est localisé (une évidence numérique, un facteur 2) et ne touche pas le cœur mathématique.
- **Résultat commun (les deux pistes le redémontrent).** Amplification par collinéation aléatoire dans un plan transitif sur les droites (donc tout PG(2,q)) :
  - e_{K1+K2} ≤ e_{K1}·e_{K2}/N ;
  - donc c ≤ K(⌊ln N / ln(N/e_K)⌋ + 1).
  - Conséquence pour PG(2,q) : #1159 (cas desarguésien) ⟺ il existe K fixe et a > 0 avec e_K ≤ q^{2−a}. Le seuil « bulk » de B03 Cor 2 (q^{1−δ}) remonte donc à q^{2−a}.
  - Une réponse « non » exige une supersaturation quasi quadratique : e_K(p) ≥ p^{2−o(1)} pour tout K fixe.
  - Preuve vérifiée trois fois. Elle est élémentaire et probablement folklore (Abbott–Liu, AGY, B03 Prop 4). Seule la reformulation est à retenir. Nouveauté : inconnue, probablement non publiable seule.
- **W2-eK-growth.**
  - (B) Encadrement e* : N/e_k ≤ e*(k) ≤ min(N − e_k + 1, (N/e_k) ln A_k + 1). Correct. Il montre que la question de B03 « e*(k) = Ω(q) ? » n'est pas décisive.
  - Sous-produit le plus concret, vérifié indépendamment en coordonnées par les trois vérificateurs : **c(PG(2,37)) ≤ 5, c(PG(2,53)) ≤ 6, c(PG(2,61)) ≤ 6**. Le dossier avait ≤ 6, ≤ 7, ≤ 6–8. Ce sont des faits calculatoires solides ; nouveauté externe inconnue, rien de tel n'a été trouvé en ligne.
  - Défaut : les pentes log-log en (D) ne se reproduisent pas (artefact du choix de série), et le fichier de témoin de e_5(31) ≤ 9 est périmé. La valeur 9 a toutefois été recalculée.
- **W2-bulk.**
  - Théorème 2 / Corollaire 3 (barrière pour placements PGL indépendants), via second moment et association négative : correct pour PG(2,q).
  - Toute union de pièces placées indépendamment demande un cap ≳ α(1+δ) ln q dans le régime bulk. La constante 2/ln 2 est atteinte pour les coniques (par unité de ln(N/M)).
  - Défauts :
    - (i) Erreur numérique : la borne pour les cubiques vaut ≈ 0,91 ln N = 1,82 ln q, et non 1,82 ln N.
    - (ii) Surinterprétation : « sinon une pièce a déjà un gain polynomial, ce qui est #1159 lui-même ». Ce n'est vrai qu'à cap borné ; une pièce de cap Θ(log q) échappe à la barrière.
    - (iii) Comparaison « 2/ln 2 = constante d'Abbott–Liu » : elle mélange deux normalisations. Abbott–Liu, placement corrélé, bat le placement indépendant, ce qui appuie au contraire la conclusion « il faut placer les pièces conjointement ».
  - Nouveauté : non trouvée dans la littérature consultée (AGY 2510.15332, 2211.08523). Outils standards ; avis de spécialiste requis.
- **Bilan honnête.** Ce sont des résultats de structuration (reformulation exacte du seuil, barrière pour une classe de constructions positives) plus trois nouvelles bornes numériques. Ils déplacent la cible : un « oui » demande un K fixe avec e_K ≤ q^{2−a} ; un « non » demande e_4(p) ≳ p^2. Ni l'un ni l'autre n'est atteint.
- **Publiable ?**
  - Seuls, non : (A) est folklore.
  - Th. 2 + Cor. 3 + reformulation q^{2−a} + nouvelles bornes c(37), c(53), c(61) pourraient former une note courte (type « obstructions aux unions aléatoires »), après corrections et une vérification de Gács–Szőnyi (DCC 2008).

---

## English details

Conventions: Π = PG(2,q), N = q²+q+1. e_K is the minimum number of external lines over sets with at most K points per line. c(Π) is the least K with e_K = 0. Verdict order: v1 = logic, v2 = compute, v3 = novelty. SOLID requires logic = holds and compute = holds.

---

### Lead 1: W2-eK-growth

**Outcome kind:** partial-theorem, plus new computational upper bounds.

**Statement (condensed).**

- **(A) Amplification theorem** (Π with a line-transitive collineation group, so every PG(2,q)).
  - (i) e_{K1+K2} ≤ ⌊e_{K1} e_{K2}/N⌋. Equivalently, f(K) = ln(N/e_K) is superadditive.
  - (ii) If mK < c(Π), then e_K ≥ N^{1−1/m}. Also c ≤ K(⌊ln N/ln(N/e_K)⌋ + 1).
  - (iii) For PG(2,q), #1159 holds iff there are fixed K and a > 0 with e_K(PG(2,q)) ≤ q^{2−a}. In that case c ≲ K(2/a + 1). Contrapositive: if c(q_n) → ∞, then e_K(q_n) ≥ q_n^{2−o(1)} for every fixed K.
- **(B) e* sandwich.** Here e*(k) is the fewest lines that no cap-k set meets all of.
  - N/e_k ≤ e*(k) ≤ min(N − e_k + 1, ⌊(N/e_k) ln A_k⌋ + 1), with A_k ≤ (eN/s_k)^{s_k} and s_k = (k−1)q + k.
  - In a "no" world, e*(k) = q^{1+o(1)}. So e* carries no more information than e_k.
- **(C) Computations.**
  - e_3(5) = 3 and e_3(7) = 7 (exact ILP).
  - Ranges: e_3(13) ∈ [29, 35], e_3(31) ∈ [209, 233], e_3(61) ∈ [869, 985].
  - e_4, e_5, e_6 upper bounds for p ≤ 61.
  - New witnesses:
    - c(PG(2,37)) ≤ 5 (77 points);
    - c(PG(2,53)) ≤ 6 (168 points);
    - c(PG(2,61)) ≤ 6 (195 points).
  - e*(2)(PG(2,3)) = 9 and e*(3)(PG(2,5)) = 29.
- **(D) Growth evidence.** The claimed log-log slopes are above 2 for K = 4, 5, 6 on 29 ≤ p ≤ 61. The bounds depend on the method, and symmetric SAT beats local search.

**Verdicts.**

| Refuter | Verdict | Key points |
|---|---|---|
| v1 logic | **holds** | (A)(i)–(iii) and (B) were checked line by line. The three witnesses were re-verified with an independent coordinate checker. e*(3)(PG(2,5)) = 29 was confirmed via the two PGL-orbits of line triples plus SAT. Minor points: "equivalent" in (A)(ii) really means "two consequences"; superadditivity needs the convention f = ∞ when e = 0. |
| v2 compute | **flawed** | Everything in (A), (B) and (C) was recomputed and matches: witnesses, e_3 exact and LP/cubic bounds, the e_4/e_5/e_6 tables, and e* values by brute force. Flaws: (1) the (D) slope claims do not reproduce. The e_5 "best" series contains zeros, so a log fit is undefined. Its nonzero part, p = 41..61, has slope 1.80 < 2. The value 3.1 matches no natural series, and 5.6 matches only the local-search series. (2) The evidence file sets/inv_p31_K5_d3_m1.txt is stale (21 external lines). Re-running inv_ek.py gives a 72-point set with 9 external lines, so the number holds but its provenance is broken. |
| v3 novelty | **holds** | No published source was found for the amplification inequality, the q^{2−a} criterion, the e* sandwich, or the new witnesses. AGY 2510.15332 uses the same method family (Stein covering lemma) without these statements. Gács–Szőnyi, DCC 47 (2008), sits behind a paywall and is the most likely prior source; it must be checked. Also: the "only if" half of (iii) is trivial, and "f(K)/K converges" is vacuous at fixed q. |

**SOLID?** **No, under the rule**, because compute = flawed. Taken separately:

- (A) and (B) are rigorous: all three refuters accept the logic and v2 reproduced the numerics.
- The three witnesses are rigorous computational facts: they were checked by four independent verifiers including the lead.
- e_3 exact values and e*(3)(PG(2,5)) = 29: rigorous.
- (D) is withdrawn as evidence.

**Novelty:** (A) is probably folklore in spirit, with B03 Prop 4 as a known instance. The reformulation and (B) were not found in print, so novelty is unknown pending Gács–Szőnyi 2008. The witnesses are new relative to the dossier, and no external source was found.

**Honest assessment.**

- *Does it advance #1159?* Conceptually, a little. It pins down the exact form each answer must take.
  - "Yes" needs one fixed K with polynomially small external fraction e_K/N ≤ q^{−a}; the repair phase becomes unnecessary.
  - "No" needs e_K(p) ≥ p^{2−o(1)} for every fixed K, which is quadratic supersaturation. Even e_4(p) ≥ 1 for all large p is open.
  - This does not move the problem's status.
  - The numerical data are uninformative about asymptotics. My recomputation of ln(N/e_4)/ln p from the reported e_4 upper bounds gives 1.49, 0.98, 0.90, 0.75, 0.62, 0.62, 0.59, 0.50, 0.51, 0.50, 0.47, 0.41, 0.45 for p = 13..61. The exponent is decreasing, but these are heuristic upper bounds that degrade with p, and symmetric SAT repeatedly collapsed values to 0. Note: W2-bulk quotes 1.40 at p = 13, which is consistent with e_4(13) ≤ 5 rather than ≤ 4; this is a minor inconsistency between leads.
- *Publishable?* Not on its own. The new bounds c(37) ≤ 5, c(53) ≤ 6 and c(61) ≤ 6 belong in a table, together with W2-bulk, in a short note.
- *Next steps.*
  1. Fix the provenance of e_5(31) ≤ 9: save the 72-point set and update the evidence list.
  2. Delete or redo (D) with one clearly defined series.
  3. Add the three witnesses to data/known_values.csv. Read-only rule: propose the change, do not commit it.
  4. Run symmetric SAT for p = 31 with K = 5 (a zero would give c(31) ≤ 5), then p = 41, 59, 67, 73, 79. Test whether the smallest K with e_K = 0 tracks the small factors of p² + p + 1.
  5. Check Gács–Szőnyi 2008 before claiming any novelty for (A) or (B).
  6. Theory: attempt e_4(q) ≥ c·q² for some structured class. This is the only shape a negative answer can take.

---

### Lead 2: W2-bulk

**Outcome kind:** partial-theorem (an obstruction/barrier for a class of constructions).

**Statement (condensed).**

- **Prop 1** (amplification, folklore). This is the same as W2-eK-growth (A).
  - e_{a+b} ≤ e_a e_b/N, and c ≤ K(⌊ln N/ln(N/e_K)⌋ + 1).
  - For PG(2,q) the following are equivalent: c bounded; e_K ≤ q^{1−δ} for some K; e_K ≤ q^{2−γ} for some K.
- **Theorem 2** (independent-placement barrier, PG(2,q) with PGL(3,q)). Take S = ∪ g_i(A_i) with g_i iid uniform.
  - (i) E Z = N ∏η_i and Var Z ≤ E Z, where Z counts lines missing S.
  - (ii) E W_K ≥ N ∏ P(X_i ≥ k_i) whenever Σ k_i ≥ K+1, and Var W_K ≤ E W_K. The proof uses negative association of sampling without replacement (Joag-Dev–Proschan).
  - (iii) P(Over_K = 0) ≤ 4/E W_K + K(K+1)/(q+1).
- **Corollary 3.** P(cap(S) ≤ K and Z ≤ M/8) ≤ 16/(η_0 M) + K(K+1)/(q+1) for K ≤ α ln(N/M) − 1.
  - Bulk regime: independent unions need cap ≳ α(1+δ) ln q.
  - For conics, α → 2/ln 2, and the lead claims this is sharp.
- **Numerics.** Random PGL unions of conics and cubics for p = 31, 61, 101, 151 match the predictions. Greedy best-of-32 placement improves the cap by only 15–25%.

**Verdicts.**

| Refuter | Verdict | Key points |
|---|---|---|
| v1 logic | **holds** | All proofs are correct: the 2-transitivity covariance bound, the NA identity Cov = −Cov_m/(N−1), the PGL(2,q) uniformity on a line, and the bundle and prefix arithmetic in Cor 3. Flags: (1) the overclaim "a piece with η ≤ q^{−Ω(1)} is a bounded-cap set, which is #1159 itself" holds only at fixed K, since a piece of cap Θ(log q) escapes; (2) the w.h.p. statement needs K² = o(q) and η_0 M → ∞; (3) the cubic lower bound should be 0.91 ln N = 1.82 ln q, not 1.82 ln N. |
| v2 compute | **flawed** | Independent simulation (PG(2,7), PG(2,11)) matches E Z and E W exactly, and every inequality in Thm 2 holds. The conic constants and the simulation medians reproduce. Mismatches: (1) the cubic bound is off by a factor 2, from confusing ln q with ln N; (2) the bulk dichotomy is overreached, as v1 notes. The correct form is "or some piece with cap K_0 has e_{K_0} ≤ q^{2−Ω(1)}", which gives c = O(K_0), not boundedness. The error term also needs η_0 ≫ q^{−(1−δ)}. |
| v3 novelty | **holds** | No source found for Thm 2 or Cor 3. AGY state that they do not treat random conic choices. Caveats: Prop 1 is known. AGY Thm 1.2 (fewer than c_0 log q conics never block, for any placement) already gives the conic barrier up to constants, for all placements. The claim that 2/ln 2 matches Abbott–Liu/B03 mixes normalisations: the barrier constant is per unit of ln(N/M), while Abbott–Liu's is per unit of ln q. Abbott–Liu's correlated placement beats independent placement. |

**SOLID?** **No, under the rule**, because compute = flawed.

- The formal content (Thm 2 (i)–(iii) and Cor 3, as literally stated with explicit error terms) is accepted by all three refuters and confirmed by simulation.
- It becomes SOLID after three text fixes:
  - (a) "1.82 ln N" → "≈ 0.91 ln N (= 1.82 ln q)";
  - (b) restate the dichotomy as "unless some piece of cap K_0 has e_{K_0} ≤ q^{2−Ω(1)} (giving c = O(K_0))", with an explicit condition on η_0;
  - (c) "2/ln 2 is sharp for independent placements per unit of ln(N/M)", not "B03's conic constant is sharp".

**Novelty:** Prop 1 is folklore. Thm 2 and Cor 3 were not found in print and use standard tools, so novelty is unknown and a specialist check is needed. For conics, the barrier is already implied up to constants, and for all placements, by AGY Thm 1.2. The added value is arbitrary pieces plus the sharp constant for independent placement.

**Honest assessment.**

- *Does it advance #1159?* It rules out one positive strategy, "random independent union of structured pieces", in a quantitative and sharp form. It makes rigorous a heuristic (O4/O13) that was earlier flagged as unproved. It does not touch correlated or Singer-only placements, or non-Desarguesian planes, which is exactly where a "yes" construction would have to live. It is an obstruction, not progress toward either answer.
- *Publishable?* As a stand-alone result it is marginal: probabilists may consider it routine, and AGY covers the conic case. As a section of a note together with W2-eK-growth's reformulation and new bounds, it is plausible after the fixes.
- *Next steps.*
  1. Apply fixes (a)–(c).
  2. Extend to Singer-cyclic and k-wise independent placements. That requires pair-correlation bounds without 2-transitivity, and it would locate where a construction must "cheat".
  3. Use Cramér-rate constants for non-top-heavy pieces such as cubics.
  4. Coordinate with W2-eK-growth on the e_4(p) exponent series; see the inconsistency at p = 13 noted above.

---

### Cross-lead synthesis

- Both leads independently derive the same amplification reformulation. Its logic is triple-verified, but it should be cited as folklore and not presented as new.
- Combined picture for PG(2,p):
  - "yes" ⟺ some fixed K has e_K ≤ p^{2−a};
  - "no" ⟺ every fixed K has e_K ≥ p^{2−o(1)};
  - every independent-placement construction is stuck at cap Θ(log p) unless a single piece already solves the problem at bounded cap.
- The open core is unchanged: prove or refute quadratic supersaturation for e_4, and do it for correlated or structured sets.
- Concrete, verified, new-to-dossier facts: **c(PG(2,37)) ≤ 5, c(PG(2,53)) ≤ 6, c(PG(2,61)) ≤ 6**. p = 31 is now the smallest prime without an established c ≤ 5; the current bound is e_5(31) ≤ 9.

**Key files:**
- Witnesses:
  - ./W2-eK-growth/cap5_PG2_37_coords.txt
  - ./W2-eK-growth/cap6_PG2_53_coords.txt
  - ./W2-eK-growth/cap6_PG2_61_coords.txt
- Independent checkers:
  - ./ref_W2-eK-growth_0/v.py
  - ./ref_W2-eK-growth_2/chk.py
- Recomputed e_5(31) set: ./ref_W2-eK-growth_1/inv_p31_K5_d3_m1.txt
- Bulk simulations:
  - ./W2-bulk/sim_results.txt
  - ./ref_W2-bulk_1/chk.py
  - ./ref_W2-bulk_1/cub.py
