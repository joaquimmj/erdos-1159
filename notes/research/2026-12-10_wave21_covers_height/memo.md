# Memo W21 — leads W21-covers et W21-height (Erdős #1159)

## Résumé (français)

**Aucun des deux leads ne fait avancer #1159.** Aucun résultat n'est SOLID au sens strict (logique = tient ET calcul = tient). Les deux leads sont des obstructions ou des reformulations de barrière, pas des progrès vers une réponse.

- **W21-covers** (BMY orbifold avec des courbes auxiliaires, revêtements non abéliens). Verdicts : logique = flawed, calcul = flawed, nouveauté = holds (avec réserves).
  - Ce qui tient :
    - L'identité (I), qui donne G pour un bord formé de courbes lisses pondérées. Elle est vérifiée en arithmétique exacte sur 300 configurations aléatoires.
    - L'algèbre de ρ_j, de Q(c) et de (V).
    - Le fait que les revêtements non abéliens n'apportent rien (VI, standard).
  - Erreurs trouvées :
    - La forme close « Hesse » est fausse quand v = 0. La conclusion G ≥ 0 reste vraie.
    - La neutralité de Klein n'est que formelle : certaines coniques sont tangentes, donc D n'est pas SNC.
    - Le lemme de réduction (VII) est faux. Contre-exemple : x² − p·yz est lisse sur C mais se réduit en la droite double x² mod p.
    - (V) n'est pas « rigoureux » :
      - la nefité n'est pas vérifiée ;
      - les termes carrés aux points triples sont omis pour a < 2/3 ;
      - il faut m ≥ (1/3 + ε)n.
    - Défaut le plus grave : la « violation formelle » G = −29,5 sur q = 27 est un artefact du modèle. Les 26 coniques de poids 85 sont toutes tangentes à une droite de l'arrangement en leur point double commun p0, et deux à deux tangentes en p0. Le modèle générique compte donc un point d'intersection qui n'existe pas.
  - Message net : la barrière « neutralité r = 4 » de W20 se ramène à une question d'incidence, l'existence de courbes « riches » de bas degré dans un relèvement complexe. Rien ne force ces courbes à exister.
  - Pas publiable.
- **W21-height** (ensemble caractéristique et hauteur du matroïde M(S)). Verdicts : logique = holds, calcul = flawed, nouveauté = holds (folklore probable).
  - Les lemmes 1 et 2 et les corollaires 3 et 4 sont corrects et vérifiés deux fois. Ce sont des arguments de comptage élémentaires.
  - Le classement des données est faux. L'ensemble cap-4 bloquant de PG(2,5) (9 points) a N = 0, donc 0 ∈ χ, avec une réalisation entière explicite : c'est un 5ᵉ cas (b) passé sous silence. Je l'ai reconfirmé dans `drv_base.jsonl`. Le décompte est aussi faux : 158 ensembles, pas 157.
  - Conclusion inchangée : la route par la hauteur est vide (Brylawski), et χ = {p} est générique, donc non discriminant.
  - Ce qui reste utile :
    - le « lemme de transfert » (une configuration complexe donne des ensembles bloquants dans au plus deux ordres, n et s−1−n) ;
    - « pas de réalisation réelle pour n ≥ 10 ».
  - À consigner dans 09_OBSTRUCTIONS. Pas publiable seul.

**Bilan.** Ce sont deux résultats négatifs de type barrière. La seule question vivante qu'ils isolent est la même que la question Q de W20 : existe-t-il des familles infinies de configurations complexes non réelles, avec au plus 4 points par droite et t2 + t3 ≤ 1,5 s, portant des coniques riches ? Pour les premiers p, la branche « caractéristique p pure » reste intacte.

---

## English details

Classification rule used: **SOLID** = logic verdict "holds" AND compute verdict "holds". Novelty is reported separately.

### Lead 1: W21-covers

**Outcome kind:** partial-theorem, downgraded in practice to *identity + obstruction reformulation + formal (unreliable) computation*.

**Statement (as claimed, condensed).**
- **(I) Exact identity.** The setup is smooth plane curves C_α of degree d_α with weights w_α, ordinary singularities, and a blow-up Y at a set B containing every point of multiplicity ≥ 3. Then:

  G := 3e_orb − (K+D)² = 3Σw d(d−1) − (Σw d)² + 3Σ_{unblown nodes} w w′ + Σ_{p∈B}[(3/4)W_p² + (b_p + W_p/2 − 2)²].

- **(II) Richness criterion.** An auxiliary curve helps at first order iff ρ_j = 3d(d−1) + a(dn − (3/2)I_j) < 0. For conics this means passing through more than about n/3 + 1 quadruple points.
- **(III) Neutral extremal examples.** Klein (21 rich conics) and Hesse (pencil members) are claimed exactly neutral.
- **(IV) Formal violation at q = 27.** The 26 conics of weight 85 give a formal G = −29.5 < 0.
- **(V) Conditional inequality.** Given rich conic designs, the inequality has a positive t4 coefficient.
- **(VI) Non-abelian covers.** They reduce to the orbifold inequality on the base.
- **(VII) Reduction lemma.**

**Verdicts.**

| Verifier | Verdict | Key points |
|---|---|---|
| Logic | **flawed** | (I), ρ_j, Hesse (in its regime) and the algebra of (V) re-derived OK. Problems: (VII) unjustified, since a degenerate reduction can contain a reduced arrangement line. (V) uses BMY without verifying nef/lc, and needs m ≥ (1+ε)n/3. Klein "neutral" is only formal, because of tangent conic pairs (not SNC). The "iff" in (II) ignores the zeroth-order (1−a)² jump when C_j passes through a double vertex, and the q = 27 conics do. (VI) is fine as standard but only literal for weights 1 − 1/m. |
| Compute | **flawed** | Reproduced: ident.py; 14,348,178 rank-3 conics (mean 38.54, sd 9.39, max 85); 494 / 182 / 26 counts; profile (27,52,208); formal G = −29.544 (independent code); nef numbers; Klein counts (695,422 smooth conics, max I = 32, 21 rich, pair overlaps 84/84/42); kfull 126c(1−a). Errors: (i) Hesse closed form wrong when v = 0. The true value is G = 18u(1−a) − 9u²/4, e.g. 0.8775 vs the claimed 0.0225 at a = 1/2, c = 1/10; G ≥ 0 survives. (ii) Klein 126c(1−a) needs c ≤ (1−a)/2. (iii) (V) drops the 3-point squares (3a/2−1)² for a < 2/3, where K+D is also not nef. (iv) (VII) counterexample x² − p·yz. (v) **All 26 weight-85 conics are tangent to arrangement line L0 at the common double point p0, and pairwise tangent there.** The −29.5 is therefore a model artifact; modelling the tangency gives −60.7 but at non-nef weights. |
| Novelty | **holds** | No prior statement of (I)/(II) found. They are a direct specialisation of Langer (math/0012180) and should be cited as such. (VI) is standard (Kobayashi–Nakamura–Sakai, Langer). The Klein 21-conic family is distinct from the Gerbaldi, Roulleau and Grünbaum–Rigby families; it is possibly classical but not found. Hesse neutrality is likely implicit in Höfer / Barthel–Hirzebruch–Höfer, which could not be accessed. Literature on conic-line arrangements uses uniform weights, giving t4 coefficient 0. No inequality of type (V) found. |

**SOLID?** No: compute is flawed. Individually, only these sub-items are solid:
- **(I)**: proof checked by the logic verifier and exact-rational checks reproduced by the compute verifier.
- **(VI)**: standard and not new.
- The **Klein incidence data** (21 conics through 8 quadruple points), as pure computation.

**Honest assessment.**
- **Does it advance #1159?** No.
  - The useful conceptual output is that the W20 "r=4 neutrality" barrier is not intrinsic to Chern-number calculus once independently weighted auxiliary curves are allowed. Escape requires *rich* low-degree curves, with I_j > (2/3)dn + 2d(d−1).
  - The only data point that seemed to escape, q = 27, is invalid because of the unmodelled tangency at p0. The tangency is also a sign that the char-3 structure is non-generic, so it is not evidence about complex lifts.
  - (VII) is false as stated, so mod-p data cannot certify the presence or absence of rich curves in lifts in either direction without extra work.
  - There is no mechanism forcing rich curves.
- **Publishable?** No. (I)/(II) are a Langer specialisation, and the rest is either negative or broken.
- **Next step, if any (low priority):**
  1. Fix the record in 09_OBSTRUCTIONS: "curve-augmented BMY: escape needs rich curves; Hesse provably neutral (G ≥ 0); Klein formally neutral (tangencies unmodelled)."
  2. Retract the q = 27 "formal violation" and (VII).
  3. Only resume if a combinatorial mechanism (Pascal / Cayley–Bacharach) can be shown to *force* rich smooth conics with transversal residual intersections in every lift of a near-(1,4) set. Without that, the lead is closed.

### Lead 2: W21-height

**Outcome kind:** partial-theorem (elementary lemmas) + data + obstruction + conjecture.

**Statement (condensed).**
- **Data.** For each available near-critical set S, the characteristic set χ(M(S)) and N_S (the generator of I ∩ Z) were computed. Claimed result: either χ = {char F_q} with N_S = p (rigid), or 0 ∈ χ, which is claimed to happen in exactly 4 sets, all classical complex configurations (Klein at 11, a real Q(√5) cap-5 set at 11, Hesse-type at 13, Wiman-type at 19).
- **Lemma 1 (transfer).** U_m = U_n + (m−n)(m+n+1−s). So a blocking set's matroid is blocking in order m iff m ∈ {n, s−1−n}.
- **Lemma 2.** A cap-4 set with U < (7n² − 70n + 47)/56 has no real realisation. In particular this holds for every cap-4 blocking set with n ≥ 10. The proof uses Melchior.
- **Corollary 3.** A parameter-free M(S) of a cap-4 blocking set in PG(2,p), p ≥ 11, has 0 ∉ χ.
- **Corollary 4.** Infinitely many cap-4 blocking sets imply either infinitely many finite-χ matroids, or an infinite family of non-real complex cap-4 configurations with t2 + t3 ≤ (3s−3)/2.
- **Obstruction.** Brylawski's χ = {p} configurations on ≤ 2log₂p + 6 points force any general height bound to be ≥ 2^{(s−6)/2}, so a height argument cannot contradict s ≥ 2p.
- **Conjecture R.** χ = {p} for every non-classical dense set. This is evidence only and explicitly non-separating.

**Verdicts.**

| Verifier | Verdict | Key points |
|---|---|---|
| Logic | **holds** | Lemma 1, Lemma 2 (root ≈ 9.28), Cor. 3 and Cor. 4 re-derived. The method's soundness (Gauss-lemma division, t ≠ 0, saturation, exclusion of 2 via PG(2,2)) was checked. Caveats: the significance section states Conjecture R as fact; N_S is chart-dependent, so only rad(I∩Z) is meaningful; the Wiman and Hesse field claims are computational up to 110; the obstruction only excludes height bounds valid for *all* non-C-realisable matroids. |
| Compute | **flawed** | All transfer numbers reproduced with independent code: Klein in PG(2,9/11/23/25/7); the real cap-5 set at Melchior equality, blocking in PG(2,9); Hesse-type in PG(2,7) with no tangent lines; Wiman in PG(2,19/25). Lemma 2 and the Cor. 4 identities rechecked. **Data classification false:** the p = 5 cap-4 blocking set PG2_5_cap4_9pts has N = 0, i.e. 0 ∈ χ, with an explicit integer realisation. It is a 5th case-(b) set that was silently dropped (I re-confirmed `"N": 0` in drv_base.jsonl). The set count is 158, not 157. Brylawski's bound and the nc4/rnd values N_S = p were not recomputed. |
| Novelty | **holds** | No source found for Lemma 1, Lemma 2, or the transfer examples (Klein to PG(2,9), Hesse to PG(2,7)). These are elementary counting arguments and very likely folklore. The height obstruction is a direct consequence of Brylawski 1982. Whether the explicit 21-point cap-4 blocking set in PG(2,9) has been published (e.g. in Illés–Pisinger files or the double-blocking-set literature) is unchecked. |

**SOLID?** The lead as a whole is not SOLID, because compute is flawed on the data section. The following sub-results are **solid**, with logic holding and compute reproduced:
- **Lemma 1** (transfer identity): novelty unknown, probably folklore.
- **Lemma 2** (no real realisation of a cap-4 blocking set for n ≥ 10): novelty unknown, probably folklore. The p = 5 real example is consistent with it, since n = 5 < 10.
- **Corollary 4** (as an implication): it depends on Lemmas 1 and 2 plus standard χ facts.
- **Transfer examples** (computed objects): novelty unknown.

Corollary 3 is logically fine. It applies only to parameter-free matroids, which is a hypothesis not verified for general cap-4 sets.

**Honest assessment.**
- **Does it advance #1159?** Only marginally, as a negative result.
  - Arithmetic invariants of M(S), the characteristic set and the height of N_S, do not separate blocking sets from random dense sets, and height arguments are provably vacuous in general.
  - The positive structural content is Lemma 1 + Lemma 2, which cleanly split the problem:
    - (a) the pure char-p branch, χ finite, where matroid arithmetic gives nothing;
    - (b) the char-0 branch, which needs infinitely many non-real complex cap-4 configurations with t2 + t3 ≤ 1.5s.
    Branch (b) is W20's question Q, and the W21-covers analysis shows that curve-augmented BMY does not settle it.
  - The data error (missing p = 5 case) does not affect the lemmas, but the "exactly 4 classical sets" claim must be corrected to 5. One of them is a small rational configuration, not a classical complex one.
- **Publishable?** No, not alone. The lemmas could be a remark in a larger paper. The 21-point cap-4 blocking set in PG(2,9) is a possible small data contribution, if unpublished.
- **Next step:**
  1. Record a "characteristic-set / height barrier" entry in 09_OBSTRUCTIONS, together with Lemmas 1 and 2, with the corrected data summary: 5 sets with 0 ∈ χ, including the rational 9-point p = 5 set, and 158 sets in total.
  2. Add the Klein 21-point cap-4 blocking set to the q = 9 data, after a literature check.
  3. Drop matroid-arithmetic invariants as a route to A03.

### Overall
- Neither lead advances #1159 toward a proof or disproof.
- Both are cleanly negative, barrier-type results with correctable errors.
- What remains open is unchanged:
  - the char-0 branch (non-real complex cap-4 families / rich curves);
  - the pure char-p branch, for which no tool in either lead has any purchase.

### Files
- W21-covers evidence: ./W21-covers/ (ident.py, conicq.c, formalG.py, nefcheck.py, kfull.py, klein_conics.json, q27_rich.txt, ...)
- W21-covers verifier: ./ref_W21-covers_1/ (indep.py, tang.py, honest.py, honest2.py, hesse.py, q27_out.txt)
- W21-height evidence: ./W21-height/ (drv_base.jsonl, drv_cap5.jsonl, transfer.py, modcheck.py, gensat.py, allq.log, ...)
- W21-height verifier: ./ref_W21-height_1/ (ff.py, run1.py, q9.py)
- Missed case: /home/user/erdos-1159/drafts/barriers_note/witnesses/PG2_5_cap4_9pts.txt
