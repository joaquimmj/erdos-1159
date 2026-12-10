# Memo: wave W16 — near-cube extraction, Rédei-foliation ratio and p_g, cap-5 data
Erdős #1159. Asked: is c(PG(2,p)) bounded as p → ∞? Date: 2026-12-10.

## Résumé (français)

- **W16-nearcube** est une obstruction. Statut SOLIDE : logique valide, calcul valide, nouveauté partielle.
  - A03, c'est-à-dire c(PG(2,p)) ≥ 5 pour p grand, n'est PAS démontré.
  - Résultats prouvés :
    - un lemme d'extraction exacte des cubes (Lemme A), probablement folklore ;
    - un lemme de non-concurrence mod 3 (Lemme 0) et le Corollaire B : sur une tangente, au plus s−q−1 points propres ;
    - le comptage par discriminant est EXACT (Prop. C) ;
    - la méthode du wronskien redonne le carré du discriminant (Prop. D) ;
    - toute la famille des sous-résultants est vide de contenu pour p ≥ 67 dans la fenêtre cap-4 (Prop. E).
  - Conclusion : toute la difficulté est dans l'extraction « robuste » d'une structure de cube malgré Θ(p) directions défectueuses. Les comptages sur la courbe G=0 sont bloqués à la barrière 2/3–3/4.
  - Antériorité : l'inégalité de C figure déjà dans paper.tex (Lemme Δ, d'après Weiner et Szőnyi–Weiner). La famille d'inégalités de E est le lemme de Szőnyi–Weiner. Le Corollaire B, le Lemme 0, la Prop. D et le seuil de vacuité semblent nouveaux, sans vérification complète.
- **W16-ratio** est une obstruction. Statut SOLIDE : logique valide, calcul valide, nouveauté inconnue.
  - C1 et C2 sont FAUX pour les ensembles cap-4. Le contre-exemple est l'ensemble dual-Hesse S12 de PG(2,7) : rapport −1, et v^p = f·v avec deg f = 18. Ce contre-exemple était déjà dans W3 ; ici il est revérifié indépendamment.
  - Prop. U, prouvée : p_g ≤ N²/(2p) + O(N) avec N = (p−1)(d−1)−3.
  - Les pinceaux nodaux donnent p_g ≈ p·d²/8 (W3 Th. 4, conditionnel).
  - Conséquence : aucune borne sur p_g ne dépendant que de (p, d) ne peut atteindre le seuil cap-4 ≈ p³/36. Il manque un facteur ≥ 4,5.
  - Les modèles de Zariski naturels ne sont pas normaux, et la méthode p-fermée ne couvre pas s ≥ 2p+1, soit environ la moitié de la fenêtre.
  - Recommandation : abandonner la voie p_g / Ekedahl.
- **W16-cap5data** est un résultat calculatoire. Statut NON SOLIDE : logique valide, calcul DÉFECTUEUX, nouveauté du maths = folklore.
  - Données : 420 ensembles bloquants cap-5 pour p = 11..43, tous valides.
  - Identités (I1), (I2) et t1 ≥ (4q²−44q−9)/16 : correctes mais classiques (méthode de Béres–Illés / Boros ; Prop. quad de paper.tex).
  - Erreurs dans le résumé empirique :
    - incohérence dans le décompte des classes (419 contre 420) ;
    - N3 faux pour p ≥ 23 : la part des 5-sécantes monte jusqu'à 0,48 ;
    - N2 : la concurrence maximale est 16, pas 14.
  - Valeur principale : diagnostique. Elle réfute quelques invariants naïfs sur ces données, sans plus.

**Bilan global : aucun progrès sur #1159.** Deux obstructions solides, utiles pour élaguer le plan : arrêter les comptages résultant / wronskien / sous-résultant / inflexion sur G=0, et arrêter la voie p_g d'Ekedahl. Rien n'est publiable seul ; au mieux, ces éléments iraient dans une note « barrières ».

---

## Summary table

| Lead | Kind | Logic | Compute | Novelty | SOLID? |
|---|---|---|---|---|---|
| W16-nearcube | obstruction | holds | holds | holds (partial overlap; several parts known) | **YES** |
| W16-ratio | obstruction | holds | holds | holds (Prop U novelty unknown) | **YES** |
| W16-cap5data | computational-result | holds | **flawed** | holds (proved part is folklore) | **NO** |

SOLID means logic = holds and compute = holds. Novelty is reported separately.

---

## 1. W16-nearcube (A03 via near-cube Rédei specialisations G_m = U_m^3 V_m)

**Outcome kind:** obstruction. A03 (no cap-4 blocking set in PG(2,p) for large p) is **not proved**.

**Statement.** S is a cap-4 blocking set, 3 ∤ q, and ℓ_∞ is tangent at P0. The Rédei polynomial is R = (T^q−T)G + (M^q−M)H, with d = s−1−q.

- **Lemma 0 (rigorous).**
  - Setting: any projective plane of order q with 3 ∤ q.
  - Claim: the defect lines (2- and 3-secants) of a cap-4 set are not all concurrent.
  - Two verifiers found a shorter proof. On a defect line L through Q there is a point of S other than Q, giving s − k_L ≡ 0 (mod 3). There is also a point off S other than Q, giving s − k_L ≡ q. Together these force 3 | q.
- **Lemma A (rigorous).**
  - Setting: G is Rédei-type of degree d, with 3 | d and char ≠ 3.
  - Claim: G(T,m) is a cube iff r_k(m) = 0 for all k. Hence more than d cube specialisations force G = U³.
- **Corollary B (rigorous).** For s ≤ 2q and any tangent ℓ at P0, at most s−q−1 points of ℓ∖{P0} are clean. No Weil bound is needed.
- **Prop C (rigorous, p ≥ 5).**
  - At a smooth point (λ ≠ 0), I_X(G, G_T) = k−2.
  - So ord_m Res_T(G, G_T) = t3(m) + 2·t4(m) exactly.
  - The method therefore excludes only s ≲ 1.69p. This is a ceiling on what the method can exclude, from t4 ≤ s(s−1)/12.
- **Prop D (rigorous).** Res(G, 3GG''−2G'²) = (−2)^d Res(G, G')². The Wronskian gives no new information.
- **Prop E (rigorous).**
  - The subresultant inequalities follow from g_m ≤ 2d/3 alone once d ≥ 3(q+1)²/(4q).
  - In the T1 cap-4 window this holds for every prime p ≥ 67, checked numerically up to 2000, with the threshold exact at 61/67.
- **Data (evidence).**
  - 501 cap-4 sets at p = 5, 7, 11 and 8414 (set, tangent) pairs.
  - Corollary B has 0 violations.
  - Defect mass is about 48% of p·d.
  - G is squarefree and usually irreducible.

**Verdicts.**
- **Logic: holds.** No real gap was found. Minor issues:
  - "vertical flex" is literally a flex only for k = 4;
  - the yield statement assumes Res_T(G, G_T) ≢ 0 (G squarefree), which is not proved; if it fails, the obstruction only gets stronger;
  - the 1.69p figure is a ceiling, not a theorem;
  - "O(1/p)" in (F) is ambiguous wording;
  - the subresultant weight bound is quoted as standard.
- **Compute: holds.** Independent reruns found no mismatch:
  - an3: 0/8414 violations;
  - Klein q = 11 set: d = 9, defect mass 48/99, discriminant identity 58 = t3' + 2t4' with 0 mismatches;
  - λ ≠ 0 at all 41 points at p = 11;
  - the flex residual degree is 2s−3p−3.
  - Wording nits: the s invariant lines are s−1 affine lines plus ℓ_∞; at p = 5 the residual sometimes splits further; data at p = 11 is thin (one set).
- **Novelty: holds, with partial overlap.**
  - Already known:
    - the inequality direction of Prop C is in paper.tex, Lemma Δ (Weiner Lemma 3.4; Szőnyi–Weiner Result 2.1);
    - the inequality family in Prop E is the Szőnyi–Weiner gcd lemma (quoted as Thm 3.2 in arXiv:1310.7207);
    - Lemma A is folklore in kind (the "many specialisations ⇒ global" arguments);
    - the near-cube form itself comes from the plasma-ai lead, recorded in PRIOR_ART.md.
  - Apparently new, not fully checked:
    - Corollary B (analogous in form to Blokhuis–Brouwer (P1));
    - Lemma 0 applied to concurrency;
    - Prop D;
    - the vacuity threshold in Prop E;
    - the exactness statement in Prop C.

**Honest assessment.**
- *Advances #1159?* No. It sharpens the map:
  - the endgame is trivial (Lemma 0 / Corollary B);
  - all difficulty is in robust extraction with Θ(p) defective directions;
  - discriminant, Wronskian, subresultant, Bézout and inflection-curve counts on G = 0 are provably stuck at the 2/3–3/4 barrier.
- *Publishable?* Not alone. Corollary B, Prop D and the vacuity of Prop E could go in a "barriers" note (cf. drafts/barriers_note), with proper credit to Szőnyi–Weiner and Weiner.
- *Next step.*
  1. Stability of "loads in {0,3} mod 3 except on ≤ 3p lines": a version of Ball–Blokhuis–Mazzocca, or of the Szőnyi–Weiner stability results (Adv. Math. 2014), with O(p) exceptional lines.
  2. Show that a global G = U³V with deg V = O(1) is impossible. This step is probably easy and is still missing.
  3. Stop all resultant-type counts on G = 0.

---

## 2. W16-ratio (C2/C1 for cap-4 Rédei foliations, and the p_g bound on the Ekedahl quotient)

**Outcome kind:** obstruction. The planned route is closed.

**Statement.**
- **(0) C2 and C1 are false.**
  - Counterexample: the dual-Hesse set S12 of PG(2,7) (cap 4, s = 12, d = 4).
  - Its 10 affine 2-secant duals have ratio −1, not 2 or ½.
  - The foliation is p-closed with v^p = f·v, where deg f = 18 = (p−1)(d−1).
  - This duplicates W3 and is rechecked independently.
  - W3 Thm 1 survives: ratio = 1 − 1/ρ_P, never 1 at rational 2-secant duals. W2's (C) never used C2.
- **(1) Prop U (rigorous).**
  - Setting: a p-closed foliation of degree d on P² with an invariant line; N = (p−1)(d−1) − 3.
  - Claim: h⁰(K_Y) ≤ Σ_{j=0}^{N}(⌊j/p⌋ + 1) = N²/(2p) + O(N).
  - Proof idea: filter along the invariant line; the restrictions lie in one coset of k(t^p).
- **(2) Sandwich.**
  - Nodal pencils (W3 Thm 4, conditional on nodal pencils existing) reach p_g = (p−1)d(d−2)/8.
  - So any bound depending only on (p, d) is at least about p·d²/8, while the cap-4 threshold is about p³/36.
  - Pencils are a factor ≥ 4.5 above the threshold, and Prop U is a factor 18 above it.
- **(3) Zariski-surface models.** The natural models z^p = A^σ (B^σ)^{p−1} are non-normal, so the Blass, Lang and Ganong formulas do not apply.
- **(4) Coverage.** The p-closed method covers only s ≤ 2p. Slightly more than half of the cap-4 window lies at s ≥ 2p+1, where no canonical object exists.

**Verdicts.**
- **Logic: holds.**
  - Ekedahl sign checked at d = 0.
  - Pullback multiplicities, the coset argument and the counting step are all sound.
  - Nits:
    - χ(O_Y) ≤ 1 + h⁰(K_Y) is the correct form (Serre duality on a Cohen–Macaulay normal surface); with p_g(Ỹ) it is not automatic;
    - the extension to "any invariant curve" is only sketched;
    - "roughly half" of the window understates the share slightly.
- **Compute: holds.**
  - Independent sympy recomputation in three normalisations: loads {1:36, 2:12, 4:9}; 10 ratios equal −1; 6 radial points; p-closed; deg f = 18.
  - 10 + 6 + 5 = 21 = d² + d + 1 singular points, as expected.
  - Sanity check of Prop U on Hesse: bound 27, actual p_g = 6.
- **Novelty: holds, but Prop U's novelty is unknown.**
  - No prior statement was found (arXiv:2110.01753, 2207.08957, 2309.13978, 2507.07277; Blass 1985).
  - The Blass–Lang monograph (1987) and Ekedahl 1987 were not accessed. Prop U is elementary and may be folklore.

**Honest assessment.**
- *Advances #1159?* No. It closes a route:
  - p_g bounds that depend only on (p, d) cannot work;
  - any success would need Rédei-specific input (the s invariant F_p-lines and W = (T^p−T)∂_T + (m^p−m)∂_m) that cuts p_g by a factor ≥ 4.5 below pencils, and no mechanism for this is known;
  - the route also misses s ≥ 2p+1 structurally.
- *Publishable?* No, not on its own. Prop U plus the pencil sandwich would be a remark in a barriers note.
- *Next step.* Deprioritise. If anyone pursues it, compute χ(O_Y)/(p·d²) on Rédei-type families for p = 11..23, and drop the route unless the ratio falls well below 1/36.

---

## 3. W16-cap5data (A04: forced structure in cap-5 blocking sets of PG(2,p))

**Outcome kind:** computational result, plus elementary identities.

**Statement.**
- **Data.**
  - 420 cap-5 blocking sets for p = 11..43, all verified by src/verify.py.
  - At least 419 inequivalence classes by invariants; the count is inconsistent, see below.
  - Sources: repo witnesses, ls.c, and group-invariant SAT.
- **Rigorous identities (any plane of order q).**
  - (I1) 4t5 − 2(t2+t3) = s² − (4q+5)s + 4N.
  - (I2) 4t1 − 2(t3+t4) = s² − (6q+7)s + 10N.
  - Hence t1 ≥ (4q²−44q−9)/16 > 0 for q ≥ 12, i.e. about q²/4 tangents. This is attained up to a factor 1.037 in the data.
  - Also t5 > 0 outside about 2q ± √(6q), and the excess E is fixed by s.
- **Mod-p criterion.** x_L ≡ s − Σ_{P∈S} (L·P)^{p−1} (mod p).
- **Empirical observations (on these data only).**
  - N1: no congruences on t_i mod 2..6.
  - N2: 5-secants are not concentrated.
  - N3: no near-4th-power Rédei factors.
  - C1: the feasible size window narrows (conjecture).
  - C2: "polarisation" of t/N (conjecture).

**Verdicts.**
- **Logic: holds.**
  - All identities were rederived; the mod-p criterion is correct.
  - "k ≤ 2" should read 1 ≤ k ≤ 2.
  - The claim that k ≥ 3 power sums give nothing is only a remark ("I tried").
- **Compute: FLAWED.** The mathematics is correct; the reported numbers do not match.
  1. **Class count is inconsistent.** The per-p counts sum to 420, but the text says "at least 419", and the CSV has 419 rows (77 at p = 19, not 78). An independent signature gives 420 distinct classes. The lower bound of 419 stays true.
  2. **N3 is wrong beyond p ≤ 19.** The 5-secant share of the pencil exponent mass is:

     | p | 11 | 13 | 17 | 19 | 23 | 29 | 31 | 37 | 43 |
     |---|---|---|---|---|---|---|---|---|---|
     | share | 0.25 | 0.36 | 0.37 | 0.38 | 0.42 | 0.48 | 0.47 | 0.44 | 0.43 |

     So "30–39%" only fits p = 13..19. The share *rises* with p, which weakens the "spread out" conclusion.
  3. **N2 concurrency is misreported.** The maximum is 16 (at p = 37 and 43), not 14. The per-set ratio ranges over 0.083–0.231; "0.17–0.18·s" is only the median.
  - Further issues:
    - the witness headers say "cap=6" although the true maximum load is 5;
    - CPU use was about 37 min, over the 30-min guide;
    - N1 tests across varying s; a congruence test at fixed s was not done.
- **Novelty: holds, but the proved part is folklore.**
  - (I1), (I2) and E use the standard-equation / quadratic method: Béres–Illés 1993 Állítás 2.2 (credited to Boros 1992), Bruen–Fisher 1974, and paper.tex Lemma lem:std and Prop. prop:quad.
  - The explicit cap-5 bound t1 ≥ (4q²−44q−9)/16 was not found stated anywhere, but it is a one-line corollary.
  - The mod-p criterion is the standard p-ary code identity.
  - The dataset and the negative tests appear new: no published collection of this kind was found.

**Honest assessment.**
- *Advances #1159?* No. There is no obstruction toward c(PG(2,p)) → ∞. Conjectures C1 and C2 are weak evidence for the "no" lean and are confounded by local search getting harder as p grows. Symmetric SAT still finds cap-5 sets at p = 23..43.
- *Publishable?* No. The dataset could be a supplementary artefact once the bookkeeping is fixed.
- *Next step.*
  1. Fix the CSV, class counts and headers, and restate N2 and N3 with the correct, rising figures.
  2. Study the 3rd and 4th moments (collinear triples and quadruples) as p grows, and set up an LP/SDP over point profiles that includes the per-pencil identities.
  3. Settle C1 by exact or SAT search at fixed sizes, e.g. p = 19, s = 37..41.
  4. Run (N1) congruence tests at fixed s.

---

## Overall

- **SOLID results:** W16-nearcube (obstruction) and W16-ratio (obstruction).
- **Not SOLID:** W16-cap5data, because its compute verdict is flawed (bookkeeping and empirical-summary errors; the rigorous part is correct but folklore).
- **Effect on the plan:** prune
  - every resultant / Wronskian / subresultant / inflection count on the Rédei curve G = 0;
  - the p_g / Ekedahl / Zariski route.

  The one live structural direction is *robust* near-cube extraction, i.e. a stability theorem for mod-3 loads with O(p) exceptional lines, together with the missing "bounded-degree V is impossible" endgame.
- **Status of #1159 and A03:** unchanged and open. c(PG(2,13)) ∈ {4, 5} is unchanged.

**Files.**
- ./W16-nearcube/
- ./ref_W16-nearcube_1/
- ./W16-ratio/
- ./ref_W16-ratio_1/chk.py
- ./W16-cap5data/
- ./ref_W16-cap5data_1/
- /home/user/erdos-1159/paper/paper.tex
- /home/user/erdos-1159/PRIOR_ART.md
