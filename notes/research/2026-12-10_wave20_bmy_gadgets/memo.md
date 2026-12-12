# Memo W20: W20-bmy et W20-gadgets (Erdős #1159)

Date: 2026-12-10. Statut : synthèse des résultats et des trois verdicts (logique / calcul / nouveauté) pour chaque piste. Le dépôt n'a pas été modifié.

## Résumé (français)

**Bilan général : deux résultats négatifs, ou résultats-barrières.** Aucune des deux pistes ne fait avancer #1159 dans le sens d'une réponse (borne uniforme, ou c(Π) → ∞ sur les premiers). Chacune ferme proprement une voie d'attaque.

**W20-bmy (BMY / Hirzebruch) : SOLIDE (logique = holds, calcul = holds, nouveauté = holds, c'est-à-dire non trouvée publiée, mais en partie classique).**
- **B1** est une identité exacte pour toute quantité orbifold-BMY pondérée sur un éclaté de P². Les points quadruples n'y entrent que par des carrés (« neutralité r=4 »). Pour des poids uniformes, l'optimum est l'inégalité de Bojanowski–Langer, t2 + (3/4)t3 ≥ n + Σ(k²/4 − k)t_k, où le coefficient de t4 est nul. Ce cas est **connu** et doit être attribué.
- **B2** est une barrière pour des poids non uniformes. Toute inégalité de la famille découle de D_H ≥ |w|²/(n − 4Δ2 − 4).
- **Exemple :** l'ensemble cap-4 de PG(2,27) (n=54, D_H=12 > 6,03) satisfait toutes ces inégalités.
- **Théorème A** transporte Hirzebruch en caractéristique p ≥ 5 pour les arrangements relevables à W_2 (via Langer, Thm 6.2). Il est essentiellement rigoureux, mais une étape (lissité W_2 du revêtement de Kummer modéré) n'est qu'esquissée. Il est doublement vide pour A03 :
  - il ne donne qu'une fenêtre s ∈ 2p + 1,5 ± √(2p), jamais de contradiction ;
  - empiriquement, seuls les ensembles venant de la caractéristique 0 se relèvent (Klein à p=11).
- **Conclusion :** on ferme la voie BMY et on l'enregistre dans 09_OBSTRUCTIONS comme « barrière de neutralité r=4 ». Non publiable seul.

**W20-gadgets (configurations réalisables en car. p mais pas sur C) : NON SOLIDE.** Verdicts : logique = holds, calcul = **flawed**, nouveauté = **known**.
- La partie rigoureuse (A) est déjà publiée : Bell–Funk–Kim–Mayhew, arXiv:1802.10262, Thm 2.2, même preuve (Nullstellensatz arithmétique de Krick–Pardo–Sombra).
- La borne supérieure k(p) ≤ 2 log₂ p + 6 est due à Brylawski (1982).
- (B) et (C) en sont des corollaires faciles. (C) dit que la « généricité locale » G2 est vraie pour tout ensemble de points, donc ne distingue rien. C'est une barrière utile pour le projet, mais folklorique.
- Le récit du recensement (« m(S) croît lentement avec p ») est **contredit par les propres données** : il existe des gadgets à 11 points à p = 7, 13 et 19. Les valeurs données sont des bornes supérieures gloutonnes et ne montrent aucune croissance nette.
- S'y ajoutent des erreurs mineures : un facteur (a−1) parasite, la plage de premiers 11..107 et non 11..137, et deux ensembles déclarés « C-réalisables » sans vérification de Gröbner.
- **Conclusion :** on enregistre (C) comme barrière « réalisabilité / gadgets » en citant Bell et al. et Brylawski, et on abandonne les arguments de type G2.

**Prochaines étapes globales.**
1. Seule sortie possible de la neutralité BMY : des revêtements ramifiés aussi le long de courbes auxiliaires (coniques ou cubiques par de nombreux 4-points), ou des revêtements non abéliens. Avant d'investir, tester sur les données Klein / Hesse / q=27 si un coefficient de t4 positif apparaît.
2. Côté gadgets, seuls des invariants **globaux** pourraient encore servir, par exemple l'ensemble caractéristique de la configuration entière d'un ensemble cap-4, ou la hauteur de N_S.

---

## English details

Rule applied: a result is **SOLID** only if logic = holds and compute = holds. Novelty is reported separately.

### Lead W20-bmy

**Outcome kind:** partial-theorem. It is in substance an obstruction (barrier) result.

**Statement (condensed).** Setting: arrangements of n lines with at most 4 lines through any point (dual of a set S with at most 4 points per line). Notation: D_H := t2 + (3/4)t3 − n.

- **B1 (exact identity).** On the blow-up Y of P² at all points of multiplicity ≥ 3 (and optionally at some double points), take any real weights a_i on lines and b_p on exceptional curves. Then G := 3e_orb(Y,D) − (K_Y+D)² equals:
  - −Σ a_i², plus Σ_{unblown double points} a_i a_j;
  - plus, for each blown-up point p of multiplicity k: (1/4)Σ_{i<j}(a_i − a_j)² + ((4−k)/4)Σ a_i² + (b_p + A_p/2 − 2)².

  With uniform weights this gives G = a²D_H + (squares)·t3 + (squares)·t4. So 4-points enter only through squares ("r=4 neutrality"), and the best inequality in the family is Hirzebruch's t2 + (3/4)t3 ≥ n.
- **B2 (non-uniform barrier).** Suppose n > 4Δ2 + 4. Then for all weights, G ≥ ā²[D_H − |w|²/(n − 4Δ2 − 4)]. So D_H ≥ |w|²/(n − 4Δ2 − 4) implies every inequality in the family. This family covers:
  - Hirzebruch's Kummer covers;
  - Langer's local orbifold Euler numbers;
  - Bojanowski–Pokora;
  - Pokora's curve inequality, which reduces exactly to D_H ≥ 0;
  - log-Bogomolov under semistability.

  Concrete case: the PG(2,27) cap-4 set has n=54 and (t2,t3,t4) = (27,52,208), so D_H = 12 > error 6.03. It passes every inequality in the family although it lives in characteristic 3.
- **Theorem A (transfer to characteristic p).** Let p ≥ 5, |S| ≥ 10 and S cap-4. If the dual arrangement A_S lifts to W_2(F̄_p) with all incidences preserved, then t2 + (3/4)t3 ≥ n, or t2 + (3/4)t3 ≥ n + t5 when 5-points are allowed.
  - For a cap-4 blocking set of size s = 2p + x this only confines s to 2p + 1.5 ± √(2p − 1.75). It gives no contradiction.
- **Computation (evidence).**
  - First-order liftability was tested on 721 sets in total: 501 stored cap-4 sets and 220 annealed sets, for p = 5 to 17.
  - Every Hirzebruch violator is non-liftable.
  - At p ≥ 11 the only liftable set has the Klein profile (0,28,21).
  - The incidence Jacobian always has full rank 2n − 8, and the cokernel is large.
  - Every W_2-lift found extends to Z/p⁷.

**Verdicts.**
| check | verdict | key points |
|---|---|---|
| logic | holds | B1 was re-derived by hand, and every inequality in B2 was checked. Langer's Thm 6.2 hypotheses (arXiv:2210.08767; Remark 1.6 gives W_2-liftable log smooth ⇒ locally F-liftable) were checked against the text. The Riemann–Hurwitz coefficients (2/3 on lines and on E over 4-points, 1 on E over 3-points) check. The only unproven step is the W_2-smoothness of the tame Kummer cover; it is standard and labelled as a sketch. Two side claims are asserted but not load-bearing: log-Bogomolov t2+t3 ≥ 1.5(n−1), and "Langer's local numbers = optimal b". |
| compute | holds | B1 was checked independently from intersection data (agreement ~1e-13). The q=27 data were recomputed: n=54, D_H=12, Δ2=1, \|w\|²=277.33, error 6.029; the exact non-uniform minimum is 8.40 > 0. The PG(2,9) sets and the unital (D_H = −28) check. The lifting computations were redone with independent code: Klein lifts; the p=7 violators are obstructed; the cokernel means are 38.2, 59.7 and 195.5; the lifts reach Z/p⁷. |
| novelty | holds (not found as stated; parts known) | Known: the uniform-weight optimum with vanishing t4 coefficient (Bojanowski thesis 2003; Langer math/0012180 §11.3; Pokora 1612.05141, 1808.09167) and the vanishing local Euler number at a quadruple point. Not found: the exact B1 identity with arbitrary non-uniform weights, the B2 variance barrier, Theorem A for arrangements, and the q=27 instance. |

**Caveats raised by the verifiers. They must go into the record.**
1. Klein (0,28,21) violates the log-Bogomolov form t2+t3 ≥ 1.5(n−1), since 28 < 30. This is consistent only because that form needs Ω(log A) to be semistable, and for the free Klein arrangement it presumably is not. Say so explicitly.
2. The claim "a cap-4 profile with t3 < 4p has D_H of order p" is loose. When t3 is close to 4p, D_H = O(1 + x²).
3. "W_2-liftable ⇒ comes from characteristic 0" is empirical only. The Hensel lifting followed one path.
4. Attribute the uniform case and the t4 coefficient (k²/4 − k = 0 at k=4) to Hirzebruch, Bojanowski and Langer.

**Assessment.**
- **Status: SOLID** (logic holds, compute holds).
- **Does it advance #1159?** No, not toward a resolution. It is a clean negative result: every weighted orbifold-BMY or Chern-number inequality on blow-ups of P² is blind to quadruple points. These inequalities therefore cannot forbid cap-4 profiles with t4 ≈ n²/12 and t2 + t3 = O(n). Nor can they separate primes from 3^r, since the q=27 set passes them all; this is consistent with the W19 specialisation barrier. Theorem A is vacuous for A03 on two counts: it gives a window, not a contradiction, and in practice only characteristic-0 reductions satisfy its hypothesis.
- **Novelty.** B1 for non-uniform weights and B2 are unknown and likely folklore-level. Theorem A is unknown: a routine combination of Langer (Duke 2015 / Crelle 2024) with Hirzebruch's Kummer construction. The uniform case is known.
- **Publishable?** Not alone. At most it is a remark or lemma in a larger paper, for example a short note on "Hirzebruch-type inequalities for W_2-liftable arrangements in characteristic p", with proper attribution.
- **Open side question (Q).** Is there no complex arrangement with n → ∞, multiplicity ≤ 4 and t2 + t3 = O(n)? No Chern-number inequality touches this. Over R, Melchior rules it out. No literature was found on it; status open/unknown.
- **Next step.**
  1. Record B1/B2 and the q=27 instance as the "BMY r=4 neutrality barrier" in 09_OBSTRUCTIONS, with the attributions above.
  2. The only escape inside Chern-number methods is to push the effective multiplicity at 4-points above the lc threshold 1/2. That means auxiliary branch curves (conics or cubics through many 4-points, Pokora-style) or non-abelian covers. Before investing, test cheaply on the Klein, Hesse and q=27 data whether any such inequality has a positive t4 coefficient.
  3. Optional rigour: write out the W_2-smoothness of tame Kummer covers. Prove "infinitesimally rigid + lifts to all Z/p^k ⇒ Q_p-realizable".

Evidence: `./W20-bmy/` (orb.py, orb2.py, verify_identity.py, barrier.py, hensel.py, run1.out, out_ann_*.json.txt, dl/l22.txt). Verifier scripts are in `./ref_W20-bmy_1/` (v27.py, vid.py, vlift.py). Literature copies are in `./ref_W20-bmy_2/dl/`.

---

### Lead W20-gadgets

**Outcome kind:** partial-theorem plus computational census. In substance a (known) barrier.

**Statement (condensed).** k(p) is the least number of points of a configuration realizable over F̄_p but not over C.
- **(A)** If such a configuration has k points, then p divides a nonzero integer N_K with log|N_K| ≤ exp(Ck log k). Hence k(p) ≥ c·loglog p / logloglog p.
- **(B)** #{p : k(p) ≤ k} ≤ exp(C′k² log k). So k(p) ≥ c·√(log X / loglog X) for all primes p ≤ X except at most X^{1/2} of them.
- **(C)** Every sub-configuration of any S ⊂ PG(2,p) with fewer than k(p) points is C-realizable. So local genericity (G2) holds trivially and carries no information about cap-4 or blocking sets.
- **(D)** Decoding of the 11-point char-7 gadget inside the 16-point cap-4 set of PG(2,7):
  - a² − a + 1 = 0 and 2a² − 4a + 1 = 0;
  - together these force a = −1/2;
  - Res = 7, a norm from Z[ω].
- **(E)** Census of minimal non-C-realizable sub-configurations m(S) for cap-4, cap-5, near-cap-4, random and q=27 sets. The values are about 10–16 for p from 5 to 43. The census concludes that m(S) "tracks the ambient k(p), not criticality".

**Verdicts.**
| check | verdict | key points |
|---|---|---|
| logic | holds | The polynomial system and the Rabinowitsch trick were checked: noncollinearity forces points to be distinct and nonzero. The KPS height bound gives d^n = exp(O(k log k)). The counting in (B) is correct, and (C) is a tautology. (D) was re-derived independently (chk.py). Nit: the roots of a² − a + 1 are primitive **6th** roots of unity (−ω), not cube roots; the norm statement is unaffected. Overstatement: minima were "confirmed exactly" only in the sense of non-C-realizability, not minimality. |
| compute | **flawed** | All rigorous parts and all table entries match the output files. The 10/11-point gadgets at p=5, 13 and 19 were independently Gröbner-confirmed. The mismatches are: (1) a spurious (a−1) factor in the (D) elimination (harmless); (2) the stated prime range 11..137 is really 11..107; (3) the p=11 s21 and p=13 s21 cap-5 sets are called "C-realizable" on the strength of greedy failure alone, with no Gröbner check of the whole configuration; (4) the census narrative is contradicted by its own data. amb_19.txt holds an 11-point gadget at p=19 with lines of ≤ 4 points, which the table omits. The p=13 s22 gadget gives ≤ 11, not 12. There is no amb_7 run. So 11-point gadgets exist at p = 7, 13 and 19, and the claimed "slow growth 10→16" is an artifact of comparing greedy upper bounds. |
| novelty | **known** | (A) is Bell–Funk–Kim–Mayhew, "Effective versions of two theorems of Rado", arXiv:1802.10262, Thm 2.2: the same determinantal system, the same KPS Nullstellensatz, and "char K divides a". The rank-3 sharpening exp(Ck log k) is routine. The upper bound comes from Brylawski, LAA 46 (1982), Cor. 3.3: for every prime p there is a planar configuration on ≤ 2⌊log₂ p⌋ + 6 points with characteristic set {p}. Kahn (1982) is background. (B) and (C) are easy corollaries. |

**Assessment.**
- **Status: NOT SOLID** (compute = flawed). The theorem-level content (A)–(C) is correct but **known**. (D) is correct up to a harmless slip. (E) must be downgraded to "greedy upper bounds, no clear growth in p".
- **Does it advance #1159?** No. Its only value to the project is (C): any argument of type "local genericity plus near-(1,4) pencil structure ⇒ contradiction" cannot work. Below scale k(p) ≤ 2 log₂ p + 6, local C-realizability holds for every point set, critical or random. Above that scale the configurations are not locally C-generic at all. The second half of G2 had no mechanism in the first place. This matches the Wave-19 conclusion that any A03 proof must be global and arithmetic.
- **Correction to the lead's G1 discussion.** Brylawski's upper bound k(p) = O(log p) is compatible with G1 (k(p) ≥ c log p / loglog p for all p) but does not prove it. G1 stays unproven, and the gap between (A) (loglog p scale) and Brylawski (log p scale) is open. The lead's guess that special primes admit O(loglog p) gadgets is plausible but unproven. The only genuinely open variant is the restriction to lines with at most 4 points, and the data there are tiny (k ≤ 10–12 for p ≤ 19).
- **Publishable?** No.
- **Next step.**
  1. Record (C) in 09_OBSTRUCTIONS as the "realisability/gadget barrier", citing Bell–Funk–Kim–Mayhew and Brylawski for (A) and the upper bound. Add them to 10_READING_LIST and PRIOR_ART.
  2. Drop G2-type local arguments.
  3. If the gadget language is kept, measure only global invariants: the characteristic set of a cap-4 set's whole configuration, or the height of N_S as a function of |S|.
  4. Fix the census text: include amb_19, correct p=13 to ≤ 11, the prime range and the (a−1) factor, and relabel the s21 sets as "no gadget found".
  5. Optional: check whether the q=27 cap-4 set contains the 9-point Reid configuration.

Evidence: `./W20-gadgets/` (gsearch.py, fq.py, real.py, realabs.py, zint.py, decode.py, exh7.py, g27.py, amb_19.txt, out_PG2_13_cap5_s22_1.txt, batch1.sh, batch*.log, g27.txt). Verifier material is in `./ref_W20-gadgets_0/chk.py`, `./ref_W20-gadgets_1/` (d1.py, d2.py, chk.py, exh7.out) and arXiv:1802.10262 (Bell et al.; text not kept in the repo).

---

### Summary table

| lead | kind | logic | compute | novelty | SOLID? | advances #1159? | publishable? |
|---|---|---|---|---|---|---|---|
| W20-bmy | partial-theorem (barrier) | holds | holds | holds (B1 uniform case known; B1 non-uniform, B2 and Thm A not found) | **yes** | no (closes the BMY route) | not alone |
| W20-gadgets | partial-theorem (barrier) + census | holds | flawed | known ((A) = Bell–Funk–Kim–Mayhew; upper bound = Brylawski) | **no** | no (confirms local arguments are blind) | no |
