# Memo: wave 18, leads W18-nonrational and W18-pseudoG (Erdős #1159)

Date: 2026-12-10. Status: internal working memo. The repo was not modified.

## Résumé (français)

- **W18-nonrational (obstruction) : NON SOLIDE** (logique = flawed, calcul = flawed, nouveauté = holds, probablement folklore).
  - L'identité centrale est correcte et a été vérifiée indépendamment : deg E = N − d(p+1−d) − Δ∞ − ε, avec Δ∞, ε ≥ 0.
  - Conséquence : la partie non rationnelle du discriminant de G n'apporte aucune information propre. La « marge » de la barrière 2/3 vaut exactement deg E + Δ∞ + ε.
  - Exemple de Klein (p = 11, pour les 84 tangentes) : Γ est lisse de degré 9 et de genre 28. La barrière y est atteinte exactement (deg E = 14 = 41 − 27).
  - Défauts relevés :
    - l'hypothèse « G sans facteur carré en T » (D ≢ 0) n'est pas énoncée ;
    - la caractérisation de la forme de tête est fausse pour d = p−1 : il faut le quotient par T^p, pas par T^p − T ;
    - le Théorème 3(d) suppose implicitement Γ lisse et absolument irréductible ;
    - l'affirmation calculatoire « ε = Δ∞ = 0 ⇒ E sans facteur carré pour p = 5, 7 » est fausse : contre-exemple à p = 5, avec E = (quadratique irréductible)² et Γ lisse ;
    - l'« Obstruction 4 » est une reformulation heuristique, pas une obstruction prouvée.
  - Ces défauts sont réparables. Le résultat n'avance pas #1159, mais il ferme proprement la piste « discriminant / Riemann–Hurwitz / Weil » ouverte par W17.
- **W18-pseudoG (théorème) : NON SOLIDE au sens strict** (logique = flawed, calcul = flawed, nouveauté = holds).
  - Les deux défauts portent uniquement sur l'énoncé B1. Le Théorème A (exactitude) est confirmé par les trois vérificateurs.
  - Contenu du Théorème A : un polynôme de type Rédei G qui vérifie le scindage fibre par fibre, la condition verticale (V) et l'équation de profil (ii) provient d'un unique ensemble S, reconstruit par w = (π − s)/p.
  - Conséquence : il n'existe pas de « barrière G seulement ». Prouver A03 avec G seul revient à prouver A03.
  - B1 est faux tel qu'énoncé : il manque la condition entière Σ_c e_{m,c} = d pour tout m. Contre-exemples explicites : la somme des indicatrices de x = 0 et y = 0, ou, à p = 5, une classe parallèle entière.
  - Le Théorème A est quasi tautologique (A·Aᵀ = pI + J est inversible sur Q). Les ingrédients sont classiques, la nouveauté est inconnue et probablement folklore.
- **Bilan :** aucun des deux résultats ne fait progresser #1159. c(PG(2,13)) ∈ {4,5} est inchangé, et l'intuition des experts (« non » pour les premiers) aussi. Les deux leads concluent qu'il faut abandonner les reformulations polynomiales (discriminant, pseudo-Rédei). Les seules cibles restantes sont :
  - la non-existence d'une courbe de Rédei lisse dont les fibres rationnelles sont des quasi-cubes ;
  - les pondérations signées « trous seulement » de W13 (types A/B) à p = 11, avec certificats DRAT.
- **Publiable ?** Pas en l'état. Au mieux, une remarque ou un lemme dans un article plus large, en citant Weiner 2004 (Lemma 3.4), Szőnyi–Weiner et Plücker / Riemann–Hurwitz.

---

## English details

Verdict order for each lead: V1 = logic (line-by-line proof check), V2 = compute (independent recomputation), V3 = novelty / literature.
SOLID requires logic = holds AND compute = holds.

### Lead 1: W18-nonrational

**Outcome kind:** obstruction (with an exact accounting identity).

**Statement (as submitted, condensed).**

Setting:
- p ≥ 5 prime; S is a blocking set of PG(2,p) with tangent ℓ∞ at P0.
- d = |S| − 1 − p, with 1 ≤ d ≤ p−1.
- The Rédei polynomial is R = (T^p − T)G + (M^p − M)H, with G monic of degree d.
- Γ is the curve G = 0, and N is the number of affine secants (lines not through P0 with x ≥ 2).
- D = Disc_T G = ∏_m (M−m)^{k_m} · E(M).

Results claimed:
- **Theorem 1 (exact accounting):** deg E = N − d(p+1−d) − Δ∞ − ε, where:
  - Δ∞ = d(d−1) − deg D ≥ 0, with Δ∞ = 0 iff the top form G_d(T,1) is squarefree;
  - ε = Σ k_m − Σ_secants (x−2) ≥ 0, with ε = 0 iff Γ is smooth at all affine F_p-points, and ε ≥ #(singular rational points), via Newton polygons.
- **Corollary 2:** cap-4 closed forms.
  - 2(t2' + t3') = 2p + δ + V − δ²
  - 3·slack = p² + (4δ−1)p + 2δ² − 2δ + V − t3'
- **Theorem 3:**
  - the Γ·H / dual-lines identity is Bézout-tautological;
  - Frobenius gives no degree information;
  - Stöhr–Voloch, Homma–Kim and Weil are implied by Riemann–Hurwitz in the cap-4 window, with margin about 2p²/3.
- **Obstruction 4:** for smooth Γ with Δ∞ = 0, deg E equals the slack exactly. Beating the 2/3 barrier is therefore equivalent to excluding the smooth case, and Klein's 21-point cap-4 set at p = 11 realizes that case: Γ is smooth of degree 9, genus 28, and E is squarefree of degree 14.

**Verdicts.**
- **V1 logic: flawed.** The core identity, the isobaric argument, the Newton-polygon bound, Corollary 2, Theorem 3(a) and the Klein consistency are all correct. The gaps:
  1. D ≢ 0 (G squarefree in T over F_p(M)) is assumed but neither stated nor proved. A repeated linear factor can be excluded; higher-degree repeated factors cannot, so far.
  2. At d = p−1, "G_d(T,1) is the quotient of ∏(T+a)^{n_a} by T^p − T" is false; the true quotient is G_d + 1. The correct statement uses the quotient by T^p, which holds for all d < p.
  3. Theorem 3(d) silently assumes Γ is smooth and absolutely irreducible, yet is labelled rigorous in general.
  4. Obstruction 4 is a reformulation. "Cannot be reached by counting…" is a heuristic, not a proof.
  5. Minor: the Bézout bookkeeping needs deg H = d and no common component of G and H; the ≈ formula drops V and t3'.
- **V2 compute: flawed.**
  - Reproduced:
    - Klein, all 84 tangents: ε = Δ∞ = 0, deg E = 14 with factor degrees (2,4,4,4), singular ideal = (1), G absolutely irreducible, genus 28;
    - Theorem 1 on every case tested;
    - Corollary 2 on 8414 pairs;
    - the p = 7, s = 13 count of 24 of 32.
  - Mismatch 1: the claim "at p = 5, 7, every ε = Δ∞ = 0 case has E squarefree" is FALSE.
    - Counterexample: p = 5, S = {1,4,5,6,8,13,16,20,24,30}, tangents 0, 2, 10. Here E = (x²+4x+1)² and Γ is still smooth.
    - Six (set, tangent) pairs are affected.
    - So "E squarefree" is strictly stronger than "Γ smooth": E can be squared by repeated vertical tangency.
  - Mismatch 2: the top-form criterion fails numerically at d = p−1. At p = 5, d = 4 the quotient differs from the top form in 48 of 48 pairs, and in 3 of them it is not squarefree while G_d(T,1) is. Same at p = 7, d = 6.
- **V3 novelty: holds**, i.e. no prior statement found. The exact formula is not in PRIOR_ART.md, paper.tex, or the dossier reading list, and three web searches found nothing (Ball math/0304463, Csajbók 1504.06748, Szőnyi–Weiner, Asgarli et al. 2208.13299 / 2510.15332). It is an equality form of Weiner 2004 Lemma 3.4 / Szőnyi–Weiner plus Plücker / Riemann–Hurwitz bookkeeping, so the honest label is "folklore-level, exact form not found".

**Overall: NOT SOLID.** Both logic and compute are flawed. The core identity itself holds and survived independent checking.

**Honest assessment.**
- *Does it advance #1159?* No. It is a negative, clarifying result. It closes the W17 route "control the non-rational part of Disc_T(G)" in the form posed: deg E is a disguised function of rational line counts, Δ∞ and ε. The tools proposed in the lead (dual-line identity, Frobenius, SV/HK/Weil) add nothing beyond Riemann–Hurwitz in the cap-4 window. Klein at p = 11 shows the barrier is attained by a genuinely smooth plane curve.
- *Publishable?* Not standalone. As a remark it needs the fixes below and citations to Weiner 2004, Szőnyi–Weiner (Adv. Math. 2014; arXiv 1901.09649), and Plücker / Riemann–Hurwitz.
- *Required repairs:*
  - add the hypothesis "G squarefree in T", or prove it;
  - restate the top-form claim as "quotient by T^p", or restrict it to d ≤ p−2;
  - add "Γ absolutely irreducible and smooth" to Theorem 3(d);
  - relabel Obstruction 4 as a heuristic reformulation;
  - delete or correct the "E squarefree" computational claim, citing the p = 5 counterexample.
- *Next step:* drop discriminant, resultant and point-count work on Γ. The only consistent polynomial target is non-existence of a smooth (or mildly singular) Rédei-type curve whose p rational vertical fibres are near-cubes G_m = U_m³V_m with Σ deg V_m = O(p). That is the A03 rigidity / existence question. A cheap check is how often Γ is smooth for random blocking sets of size about 2p at p = 13..31.

**Evidence.**
- Lead scripts: ./W18-nonrational/{base,an1,an2,an3,an4}.py
- Referee scripts: ./ref_W18-nonrational_1/{chk,klein,small,p5,c5}.py
- Klein set: /home/user/erdos-1159/notes/research/2026-12-09_wave1_A03_A11_A13/A11/cap4_p11.txt
- Lemma Δ: /home/user/erdos-1159/paper/paper.tex

---

### Lead 2: W18-pseudoG (the "G-only relaxation" of A03)

**Outcome kind:** theorem (exactness), plus a dictionary of weaker relaxations and explicit pseudo-objects.

**Statement (as submitted, condensed).** G ∈ F_p[T,M] is assumed to satisfy:
- (R) Rédei type: monic in T, deg r_k ≤ k;
- (S) every fibre G(T,m) splits over F_p with multiplicities ≤ C−1;
- (V) a vertical-direction condition with integer y_a ∈ [0, C−1], Σ y_a = p+d, and f − T^p g of degree ≤ d;
- (ii) the second standard equation Σ e(e+1) + Σ y(y+1) = s(s−1).

Results claimed:
- **Theorem A:** (R)+(S)+(V)+(ii) hold iff G comes from a (unique) point set S of size s = p+d+1 with all line loads in [1, C], tangent ℓ∞ at P0. S is reconstructed by w(P) = (π(P) − s)/p.
- **Theorem B:**
  - B1: (R)+(S) ⟺ e+1 is a codeword (mod p) of the non-vertical Radon image, a space of dimension p(p+1)/2;
  - B2: (R)+(S)+(V) ⟺ an integer signed weighting with excess E = Σ w(w−1), and E < 7 at C = 4.
- **Pseudo-objects:**
  - L0: G_p = ∏_{x≠0}(T + xM − x²) is an infinite family satisfying (R)+(S) with multiplicities ≤ 2 but failing integer (V);
  - L1: (R)+(S)+(V) without (ii) at p = 5 (a hole; a weight-2 point) and p = 7 (a weight-2 point).

**Verdicts.**
- **V1 logic: flawed (B1 only).**
  - Theorem A was verified step by step: Newton, the pencil congruence, Radon inversion, the second moment, reconstruction, and the converse including d < i ≤ p−1. B2 and the bound E ≤ (24p+9)/(4p) were also verified.
  - Gap: the "⟸" direction of B1 is false. The mod-p codeword condition cannot force the integer row sums Σ_c e_{m,c} to be the same d for every m.
  - Counterexample: w = 1_{x=0} + 1_{y=0}. The row sums are 0 at slope 0 and p elsewhere, so no G exists (checked for p = 5, 7, 11).
  - Fix: add "Σ_c e_{m,c} = d for all m".
- **V2 compute: flawed (B1 only).**
  - Theorem A reproduced with independent code, 0 failures:
    - q7_cap4: 23 tangents;
    - q11_cap4: 84;
    - q13_cap5: 71;
    - two q7 test sets: 23 and 14;
    - random sets: 1033 cases, with 11 "failures", all from one set with C > p, which is outside the hypothesis.
  - L0 (p = 5..31), L1 (excess = pE) and the B1 dimensions (p = 5, 7, 11, 13) all reproduced. Note that the L1 JSON filenames are swapped relative to their descriptions.
  - B1 counterexample at p = 5: e_{2,c} = 1 for all c, row sums (0,0,5,0,0).
- **V3 novelty: holds**, i.e. no prior statement found. Searched PRIOR_ART.md, the reading list, and the web; closest are the power-sum-polynomial paper on multisets (Geom. Dedicata, DOI 10.1007/s00022-022-00662-2) and arXiv 2411.19201. Neither states the equivalence.
  - Caveat: the result is close to a tautology. A·Aᵀ = pI + J is invertible over Q, so the line data determine a unique rational weighting; Step 2 only proves integrality, and the second moment then gives 0/1.
  - A minor wording issue: "parabola ∪ axis" is loose for L0.

**Overall: NOT SOLID by the strict rule.** Logic and compute are both flawed, but the defect is confined to B1 and fixable by one hypothesis. If the result is restricted to **Theorem A + B2 + L0/L1**, all three verifiers would have returned holds. After the B1 fix that core counts as SOLID in substance. Novelty is unknown and probably folklore.

**Honest assessment.**
- *Does it advance #1159?* No, but it settles W18 negatively and cleanly. There is no information loss in passing from S to G, so a "G-only barrier" does not exist and a G-only proof of A03 is just a proof of A03. The 2/3 barrier of W16/W17 is a limitation of the local fibre tools (discriminants, Riemann–Hurwitz, abc), not of G.
- What the relaxations show:
  - Mod-p conditions alone admit infinite pseudo-families (L0), so any argument must use integer data: Σy = p+d, or the second moment.
  - Arguments that use only (R), (S), (V) plus upper bounds on t2 + t3 also apply to the W12/W13 signed weightings, which have at most 3 defects.
- *Publishable?* Not standalone. It is a folklore-level reformulation and should be cited as an internal lemma at most.
- *Next step:*
  - stop pseudo-Rédei / G-only relaxations;
  - if a barrier statement is still wanted, use the "multiplicity patterns only" relaxation (fibre multiplicity multisets without root positions) and test L0 / random codewords against the W16/W17 inequalities;
  - otherwise decide the W13 holes-only weightings (types A/B) at p = 11, s = 2p+1+a with a ≥ 4, by cube-and-conquer with DRAT certificates. The p = 7 holes-only CP-SAT run is still UNKNOWN after 120 s.

**Evidence.**
- Lead: ./W18-pseudoG/{core,pipeline,level0,level1_sat,verify_level1,codedim}.py and level1_p5.json, level1_p5_hi1.json, level1_p7_hi2.json
- Referees: ./ref_W18-pseudoG_0/b1cex.py and ./ref_W18-pseudoG_1/{chk,run1,run2,run4,run5,run6,run7}.py
- Background: /home/user/erdos-1159/notes/research/2026-12-10_wave12_radon_flat/memo.md and /home/user/erdos-1159/notes/research/2026-12-10_wave13_galois_signedsat/memo.md

---

## Summary table

| Lead | Kind | Logic | Compute | Novelty | SOLID? | Advances #1159? |
|---|---|---|---|---|---|---|
| W18-nonrational | obstruction | flawed (hidden D≢0; d = p−1 top form; 3(d) needs smooth irreducible Γ; Obs. 4 heuristic) | flawed (false "E squarefree" claim at p = 5; top-form mismatch at d = p−1) | holds (not found; likely folklore) | No | No: it closes the discriminant route |
| W18-pseudoG | theorem | flawed (B1 needs integer row sums; Thm A OK) | flawed (B1 counterexample; Thm A reproduced) | holds (not found; folklore-level) | No (strict); Thm A + B2 sound | No: it shows there is no G-only barrier |

Unchanged: c(PG(2,13)) ∈ {4,5}; #1159 is open; experts lean towards "no" for prime p.
