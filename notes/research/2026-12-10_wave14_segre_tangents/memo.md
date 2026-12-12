# Memo W14 : W14-segre et W14-tangents (Erdős #1159)

## Résumé (français)

- **W14-segre (obstruction).**
  - L'identité de Menelaus–Wilson à poids (T1) est correcte. Le lemme des tangentes généralisé GLT_{n0} (T2), avec la correction latérale E/λ, l'est aussi. Deux vérifications indépendantes n'ont trouvé aucun échec, avec des représentants aléatoires.
  - Le diagnostic T3 dit que l'identité est linéaire en le poids, à valeurs dans F_q^*, donc mod q−1. Elle est donc aveugle aux relaxations entières et aux ensembles de type [1..C] mod p contenant une droite.
  - La barrière de degré T4(a,b) est démontrée : le degré de l'« enveloppe » est Θ(q).
  - Deux erreurs chiffrées ont été relevées. (i) Le minimum dans T4(b) vaut m·q·(q−m) − 1/4 avec m = n0−1, et non (n0−1)q(q−2n0+2) − 1/4. La valeur annoncée reste une borne inférieure valide, plus faible. (ii) L'affirmation « h_A ≥ 14 sur les témoins » est fausse pour q=7, où min h_A = 9.
  - Verdicts : logique = tient, calcul = défectueux (mineur), nouveauté = tient (partiellement connu).
  - **Non SOLIDE tel qu'énoncé.** Le résultat devient SOLIDE après les deux corrections, qui ne changent aucune conclusion.
  - Nouveauté : GLT pour n0 = 2 sur des ensembles arbitraires est essentiellement chez Ball–Csajbók (arXiv 1711.10876, Lemmes 2 et 4). Seuls la version n0 ≥ 3 et le diagnostic T3/T4 sont éventuellement nouveaux, et ils sont élémentaires.
  - Conclusion : la piste A14 est close. Elle n'avance pas #1159 et n'est pas publiable seule.

- **W14-tangents (théorème partiel).**
  - Ce qui tient :
    - l'identité tangentes–défaut (T) ;
    - le lemme mod 3 (M3), en particulier : aucun ensemble de type (1,2,4) dans un plan d'ordre q ≡ 2 (mod 3), et t3 ≥ 1 ;
    - (A17-p) : p ne divise pas |Stab(S)| pour p ≥ ((C−1)2^{C−2})².
  - Ce qui est **faux** : l'énoncé « T est un ensemble dual à deux caractères ssi S est de type (1,4), avec un écart de q/3 ». Il y a deux contre-exemples dans PG(2,4), le sous-plan de Baer et l'unital hermitien ; seule l'implication (1,4) ⇒ deux caractères est vraie. De plus, l'étape Jamison n'est valable qu'en plan desarguésien.
  - Verdicts : logique = défectueux, calcul = défectueux (même point), nouveauté = tient.
  - **Non SOLIDE.** Les parties (M3) et (A17-p) seraient SOLIDES après le retrait de la fausse équivalence. Elles sont presque certainement folkloriques : (M3) découle en deux lignes des équations standard, et (A17-p)(iii) est un cas particulier de Szőnyi 1992 et d'Asgarli–Ghioca–Yip.
  - Conclusion : l'optique « tangentes » n'apporte rien au-delà des droites de défaut. Elle n'avance pas #1159 et n'est pas publiable seule.

- **Bilan.** Ces deux pistes sont des obstructions ou des clarifications. Aucune ne borne c(PG(2,p)) et aucune ne change la réponse attendue.

---

## Lead 1: W14-segre (dossier A14)

**Outcome kind:** obstruction.

**Statement (summary).**
- T1, the weighted Menelaus–Wilson identity, is exact for any integer weight w on PG(2,q) with q odd.
- T2 is GLT_{n0}. For a triangle A, B, C in S whose sides are n0-lines:
  F_A(C)F_B(A)F_C(B) = (−1)^{s+1} F_A(B)F_B(C)F_C(A), where F_A(X) = D_A(X)/E_{AX,A}.
  - For n0 = 2 this reduces to the D-form with sign (−1)^{s−q−1}.
  - For arcs it is Segre's lemma with sign (−1)^{t+1}.
- T3: both sides are homomorphisms Z^{points} → F_q^*. The identity is therefore linear in the weight (exponents mod q−1), so it holds for every integer pseudo-weight and for genuine sets of type [1..C] mod p that contain a line.
- T4 is a degree barrier for cap-C sets with C ≤ q.
  - (a) For n0 = 2: Σ_A h_A = s(s−q−2) + 2N_1. The average h_A is ≥ (q−1)/2 for prime q (Blokhuis), and q − O(√q) for C = 4.
  - (b) For any n0 in [1,C], the average h_A is ≥ (q−2C)/C³.
  - (c) Interpolation at a vertex needs N2(A) ≥ h_A + 2. The n0 ≥ 3 version of this is explanation only, not proved.

**Verdicts.**

| Axis | Verdict | Key points |
|---|---|---|
| logic | holds | Line-by-line check. An independent random-representative test found 0 failures (q=5,7,11,13: 1152 / 694 / 294 / 122 triangles). Minor issues: Homma–Kim is misquoted (correct form N ≤ (d−1)q+1, and an upper bound cannot show a curve holds ~q² points); "m ≥ 2h ≥ q−1" uses an average at a specific vertex. Both sit in heuristic remarks. |
| compute | flawed (minor) | Every identity, triangle count and average h_A reproduced exactly, on the repo witnesses, on best_p11/17/19, and on line∪conic and conic∪tangent for p = 7, 11, 13. Two mismatches: (a) the T4(b) minimum is m·q·(q−m) − 1/4 with m = n0−1; the stated (n0−1)q(q−2n0+2) − 1/4 is weaker but still a valid lower bound. (b) "h_A ≥ 14 on witnesses" is false at q=7 (min 9). Neither changes a conclusion. |
| novelty | holds (scaled down) | T1 is the standard Segre/Menelaus computation. The n0 = 2 arbitrary-set form is in substance Ball–Csajbók, "On sets of points with few odd secants" (arXiv 1711.10876, CPC 2020), Lemmas 2 and 4; see also Blokhuis–Seress–Wilbrink and the Ball–Csajbók ENDM 2018 survey. Ball–Lavrauw (arXiv 1908.10772 §7) covers arcs only. Not found anywhere: the n0 ≥ 3 side-corrected form, T3, T4. These are elementary. |

**SOLID?** Not as stated, because compute ≠ holds. It becomes SOLID once the T4(b) minimum and the q=7 h_A evidence are corrected. The mathematics itself (T1, T2, T3, T4(a,b)) is sound.

**Honest assessment.**
- **Does it advance #1159?** Only negatively. It shows that Segre-type multiplicative identities belong to the same weight-linear class W13 already diagnosed. The only non-linear lever in Segre's method is interpolation, and for cap-C sets the relevant degree is Θ(q), so that lever is unavailable. This confirms the dossier's risk note that Segre's method is specific to C = 2.
- **Publishable?** No, not alone. It could be a remark or appendix in a larger paper on obstructions to #1159.
- **Next step.**
  - Record "A14 closed" in 09_OBSTRUCTIONS, with the corrected T4(b) constant, citing Ball–Csajbók 2020 for the n0 = 2 form.
  - Stop pursuing F_q^*-valued (mod p−1) identities.
  - If a Segre-type route is wanted at all, the only open item is a bound on N2(A) (2-secants through a point) for cap-C sets. Even that would only rule out an interpolation proof.
  - Effort is better spent on non-linear invariants at primes dividing p+1, as W13 suggested.

---

## Lead 2: W14-tangents (A22 / A17 / A08)

**Outcome kind:** partial-theorem (mostly reduction and obstruction).

**Statement (summary).**
- (R) Every cap-C blocking set contains a minimal one.
- (T) Tangent–defect identity: (C−1)·#tangents(X) = C(q+1) − s − q·1_S(X) − Σ_{j=2}^{C−1} (C−j) b_j(X). For C = 4: a1 = (3q+4−s−δ)/3 and b1 = (4q+4−s−δ)/3. The claimed consequences are: the dual tangent set T is dense (~2/3 when s ≈ 2q), and "T is two-character iff S has type (1,4), gap q/3".
- (M3), cap 4: t2 ≡ C(s,2) and t3 ≡ 2(s(q+1) − N − C(s,2)) (mod 3). Consequences: t3 ≥ 1 when q ≡ 2, and no set of type (1,2,4) in any plane of order q ≡ 2 (mod 3).
- (A22-counting) A moment relaxation is feasible for type (1,3,4) at all primes in [5,400], and for type (1,2,4) exactly when q ≡ 1 (mod 3).
- (A22-SAT) Small existence/UNSAT data for PG(2,5), PG(2,7) and PG(2,11). These are uncertified.
- (A17-p) For C < p, no elation stabilises S. No homology of order r > C stabilises S. No element of order p stabilises S once p ≥ ((C−1)2^{C−2})², which is p ≥ 149 for C = 4.

**Verdicts.**

| Axis | Verdict | Key points |
|---|---|---|
| logic | flawed | "T two-character iff type (1,4), gap q/3" is false. Counterexamples in PG(2,4), checked by hand: the Baer subplane (s=7) has a1 ≡ 2 and b1 ≡ 4; the Hermitian unital (s=9) has a1 ≡ 1 and b1 ≡ 3. Both have type (1,3) and gap 2. The cited justification ("(M3) or §1.3 forces t2 = t3 = 0") does not exist, since (M3) gives only congruences. The Jamison step, placed under "any plane of order q", holds only in PG(2,q). Everything else holds: (R), the (T) identity, (M3)(a)–(d), and (A17-p)(i)–(iii), including the Weil count and the threshold p ≥ 144, hence 149. |
| compute | flawed | Same two-character claim, refuted by brute force in PG(2,4) (ref t.py). The tangent–defect formula holds at every point. The (M3) residues are consistent with the Klein set (t3 = 28 ≡ 1) and with the unital. counting_scan.txt is consistent with (M3b). SAT and annealing runs were not re-run. |
| novelty | holds (mostly folklore) | The exact statements (M3a–d) were not found. Innamorati says no general divisibility is known for class [0,m,n]. (M3b) is a two-line consequence of the standard equations, at folklore level. (R) and (T) are routine double counting. (A17-p)(i)–(ii) are folklore, and (iii) is a special case of Szőnyi (Combinatorica 1992) and Asgarli–Ghioca–Yip (arXiv 2510.15332, Thm 1.2); only the effective constant is possibly new. |

**SOLID?** No, since logic and compute are both flawed. If the false equivalence is deleted, (R), (T), (M3) and (A17-p) are correct with complete proofs. The corrected form of the claim is: type (1,4) ⇒ T is two-character with gap q/3, and the converse is false. The surviving parts would then be SOLID, with novelty low (folklore-level).

**Honest assessment.**
- **Does it advance #1159?** Marginally.
  - The main finding is negative. Tangent data is an affine image of defect data (2- and 3-secants), so the "self-similar / induction on the tangent set" idea does not exist.
  - The genuine small gains are (M3b), which explains why the W8 family for p ≡ 2 needed type (1,3,4), and the effective p-part of the stabiliser (A17-p), which closes the W9 "regular unipotent" gap.
  - Nothing here proves c ≥ 5 anywhere, and nothing bounds c.
- **Publishable?** No, not alone. (M3b) and (A17-p) could appear as lemmas in a larger paper, citing Szőnyi and Asgarli–Ghioca–Yip.
- **Next step.**
  1. Remove the two-character "iff" and q/3 claims, and restrict the Blokhuis–Brouwer/Jamison translation to PG(2,q).
  2. Fold the tangent leads into the defect-configuration lead (A03).
  3. Certify the PG(2,7) UNSAT results with DRAT proofs: type (1,2,4) at s = 14 and 17, and type (1,3,4) at s = 18.
  4. If A22 continues, (1,3,4) sets are Sylvester–Gallai-free blocking sets. Look for a positive-characteristic Hirzebruch-type inequality.
  5. Combine A17-p with W10's small-stabiliser data, and attack split-torus elements of order ≤ C.

---

## Overall

| Lead | Kind | logic | compute | novelty | SOLID | Advances #1159? |
|---|---|---|---|---|---|---|
| W14-segre | obstruction | holds | flawed (minor numerics) | holds (n0 = 2 form known) | no as stated; yes after two corrections | negatively: closes A14 |
| W14-tangents | partial-theorem | flawed | flawed | holds (folklore-level) | no; (M3) and (A17-p) survive | marginally: (M3b) and the p-part of the stabiliser |

Neither lead bounds c(PG(2,p)) or changes the expected answer. Both should go into 09_OBSTRUCTIONS with the corrections above.

Evidence and reference files:
- ./W14-segre/glt.py
- ./W14-segre/gltn0.py
- ./ref_W14-segre_0/t.py
- ./ref_W14-segre_1/chk.py
- ./W14-tangents/ (gen.c, an.py, verify_lemmas.py, type1j4.py, scan.py, counting_scan.txt, sat1j4.py, sat_q5_q7.log)
- ./ref_W14-tangents_1/t.py
