# Memo: W19-charfilter and W19-proofmining (Erdos #1159)

Date: 2026-12-10. Status: internal working memo. No commit, push or public communication.

---

## Résumé (français)

**W19-charfilter** (théorème partiel + calculs). On démontre une **barrière de spécialisation** (Théorème 1, par Tarski-Seidenberg) : tout système LP/SDP/Positivstellensatz dont les coefficients sont des polynômes en q, et qui est satisfait par les comptages d'un vrai ensemble cap-4 dans PG(2,3^r) pour une infinité de r, est faisable pour **tout** q réel assez grand. Il ne peut donc pas réfuter cap 4 dans PG(2,p), p premier grand. La Proposition 2 (comptages de réalisations polynomiaux en q pour les matroïdes de rang ≤ 3 à ≤ 6 points) rend la barrière applicable aux relaxations agrégées par types (SA/Lasserre, algèbres de drapeaux) à ≤ 6 points.
Verdicts : logique = holds, calcul = holds, nouveauté = holds (aucune source trouvée pour la barrière).
**SOLIDE** (Théorème 1, Prop. 2, Cor. 1, dans leur portée exacte). Nouveauté : inconnue, probablement du folklore.
Correction importante : la « nouvelle » configuration à 9 points qui force la caractéristique 3 est la **géométrie de Reid ternaire R9** (Oxley, p. 516). Elle est connue et doit être retirée comme nouveauté. Les idéaux de réalisation (Fano, non-Fano, MacLane, Hesse) sont classiques.
Le filtre de caractéristique est négatif. Toutes les boîtes à outils lemmes tiennent à q = 27, sur un seul ensemble de taille 54 (mais Lemme T et Delta-char n'y ont pas été testés). À q = 9 elles n'échouent que sur les (1,4)-ensembles exacts (sous-plan de Baer, unitals).
Deux affirmations sont formulées trop fortement et doivent être corrigées : (i) « tout lemme tient à q = 27 », (ii) « la plupart des lemmes sont non applicables à q = 8, 16 ».
Apport à #1159 : une carte des méthodes vouées à l'échec, pas un progrès direct. Publiable seulement comme remarque dans un article plus large.

**W19-proofmining** (obstruction). Pas de lemme local « caractéristique-sensible » extrait des certificats DRAT.
Deux théorèmes élémentaires :
- **LE** : toute configuration de ≤ 6 littéraux (sans 5 points de A alignés) s'étend localement en un cap-4 partiel dans tout plan d'ordre q ≥ 11 (q ≥ 10 suffit).
- **G** : toute réfutation utilise la borne supérieure de chacune des q²+q+1 droites.

Verdicts : logique = **flawed** (la clause « avec |S| = s » de G utilise une conique, donc n'est prouvée que pour PG(2,q), pas pour « tout plan »), calcul = holds (tous les chiffres reproduits), nouveauté = holds (aucune source trouvée).
**Pas SOLIDE tel quel.** Après restriction de la clause de taille à PG(2,q) (ou aux plans possédant un ovale avec une droite extérieure), LE et G-principal sont solides. Ils sont triviaux ou presque, et probablement du folklore.
Apport : ferme rigoureusement la voie « fouille de preuves → lemme local de caractéristique » pour les requêtes locales bornées. Cela renforce la barrière « les réfutations sont globales ». Non publiable seul ; à inscrire dans 09_OBSTRUCTIONS.

**Conclusion commune.** Les deux pistes convergent : une preuve de A03 (pas de cap-4 dans PG(2,p), p grand) doit contenir un ingrédient **global et arithmétique**. Exemples : intégralité/congruences de q, produits de Rédei/Segre ou sommes de puissances sur des classes parallèles entières, ou rigidité quasi-(1,4) modulo 3. Elle ne peut pas reposer sur des comptages de petites configurations ni sur des lemmes locaux bornés.

---

## English details

Rule applied: a result is **SOLID** only if logic = holds AND compute = holds. Novelty is reported separately.

### Lead 1: W19-charfilter

**Outcome kind:** partial-theorem (rigorous barrier) + computations.

**Statement (as accepted after review).**
- **Theorem 1 (specialisation barrier).** Let Σ(q) be a finite system of polynomial (in)equalities and PSD constraints in a fixed number m of real unknowns, with coefficients polynomial (or real-algebraic) in q. Suppose that for infinitely many r the configuration-count vector of an actual cap-4 blocking set of PG(2,3^r) satisfies Σ(3^r). Then Σ(q) is feasible for all real q ≥ q1. Hence no certificate built only from Σ (LP/SDP/Positivstellensatz) refutes cap 4 in PG(2,p) for large primes p.
  Input: cap-4 sets exist in PG(2,3^r), r ≥ 2 (Bruen-Fisher 1974, Thm 12). They are re-confirmed here at q = 9 and q = 27; the size-54 Frobenius-invariant set at q = 27 was independently verified.
- **Proposition 2 (UPC).** For each simple rank ≤ 3 matroid on n ≤ 6 points, the number of realisations in PG(2,q) is a single integer polynomial in q, valid for all prime powers. The extension and local-line counts are polynomial too.
- **Corollary 1.** The barrier applies to type-aggregated SA/Lasserre/flag-algebra systems on labelled types of ≤ 6 points, and to real-type relaxations of profile LPs (W6, W8, A03-LP; finite-atom measures by Carathéodory). It does **not** apply to orbit-level (cross-ratio-dependent) systems or to integer-type profile LPs.
- **Computations (evidence, not theorems).**
  - (a) For 7-point types, the prime-interpolated polynomials match at q = 9, 25, 27. They fail only at q = 2, 4, 8, 16 (Fano family).
  - (b) MacLane (8 points) is the first type whose count is sensitive to characteristic 3.
  - (c) Realisation ideals: Fano (2), non-Fano 2t−1, MacLane/Hesse λ²−λ+1, Hesse plus a concurrent class (3), and the 9-point configuration (3, λ+1).
  - (d) No 8-point matroid is realisable only in characteristic 3 among the fields tested (q ≤ 27).
  - (e) Characteristic filter: every lemma holds at every prime. At q = 9, eight lemmas fail, all witnessed by exact (1,4)-sets (Baer subplane s = 13 fails all eight; the unitals s = 28 fail O14 and Lemma 0). At q = 27 the size-54 set satisfies every lemma that was applicable.

**Verdicts.**
| check | verdict | key points |
|---|---|---|
| logic | holds | Tarski-Seidenberg argument correct. UPC induction sound: ≤ 5 labels allow at most 2 disjoint flats, so there is no hidden triple concurrence and the extension counts are exact. Corollary valid within its stated scope. Discriminant 24q+9 and the "q ∈ {3,9}" claim are correct. |
| compute | holds | Sets re-verified from scratch at q = 8, 9, 16, 27. The q = 9 failure pattern was reproduced exactly. 6-point polynomiality and the 7-point mismatch pattern (q = 4, 8, 16 only) were reproduced independently. Singular ideals and the 8-point scan were rerun. Two wording overstatements found (below). |
| novelty | holds (for Thm 1 / Cor 1) | No prior statement of the barrier found (arXiv/web, PRIOR_ART.md, dossier). Probably folklore-level. **The 9-point configuration is KNOWN**: it is the ternary Reid geometry R9 (Oxley, *Matroid Theory*, 2nd ed., p. 516; GF(3) matrix in Pendavingh-van Zwam arXiv:1106.3088 eq. (38); isomorphism checked by computer). Gordon's theorem on Reid geometries R(p) covers the general phenomenon. The other ideals are classical. |

**SOLID?** Yes: Theorem 1, Proposition 2 and Corollary 1 (≤ 6-point types, real relaxations) are SOLID. Novelty: unknown, probably folklore. The "new 9-point configuration" claim is withdrawn (it is R9). The 7-point extension and the characteristic filter are evidence only.

**Required corrections to the write-up.**
1. Remove "new" for the 9-point configuration and cite Reid R9 / Oxley p. 516 / Gordon.
2. "At q = 27 every lemma tested holds … in both prime-literal and characteristic-p form" is too strong. Delta-char, Lemma T (T2), Szőnyi and W7-L1 were n/a at q = 27, so Lemma T and characteristic-p Delta were **not exercised** there.
3. "Most lemmas were not applicable at q = 8, 16" is wrong. About 5 of 17 were n/a at q = 8 and about 6 of 17 at q = 16. Blokhuis, P1, P2 and P3 were tested and hold on all 27 sets at q = 8.
4. Significance point 1 ("no argument using only counts of ≤ 6 points can prove A03") should read: "no real semialgebraic relaxation with q as a real parameter, built from ≤ 6-point type counts, can refute …". Arguments using integrality or congruences of q escape the barrier.

**Honest assessment.**
- *Does it advance #1159?* Indirectly. It explains rigorously why the W5/W6/W8/A03-LP "everything is feasible" experience was unavoidable. It forces any proof of A03 to use at least one of:
  - integrality or congruences of q;
  - field arithmetic tied to primality (P2/P3, Delta with e ≤ p−2, Lemma T, Blokhuis 3(p+1)/2);
  - types with ≥ 8 points (MacLane is the first characteristic-3-sensitive type).

  The characteristic filter is sobering. The current toolkit separates primes from 3^r only through exact (1,4) rigidity, which exists only at q ∈ {3, 9} among powers of 3. Asymptotically the toolkit looks characteristic-generic. Caveat: this rests on one set at q = 27, with Lemma T untested there.
- *Publishable?* Not on its own. Theorem 1 plus Proposition 2 would be a short remark or section in a broader paper on #1159 or on SDP methods for blocking sets. R9 is known.
- *Next step.*
  1. Obtain cap-4 sets at q = 27 and q = 81 across the size window, especially small s near 44, with Lemma T/Delta-char applicable. Rerun lemmas.py. A lemma that fails at 3^r with r ≥ 3 would be the first genuine characteristic-sensitive core.
  2. Prove 7-point polynomiality for odd q, extending the barrier to k = 7.
  3. Test whether a k = 8 flag-SDP restricted to the MacLane/AG(2,3) family can exploit the 2-versus-1 count at q = 7, 13. This is the first place a type-level certificate escapes the barrier.
  4. Formalise the arithmetic core: cap 4 implies many near-(1,4) pencils, which forces 3 | q.

Evidence: ./W19-charfilter/ (lemmas.py, lemma_out2.txt, sets_q*.json, count.c, realideal.py, enum8.py, …). Referee checks are in ./ref_W19-charfilter_0/chk.py, ./ref_W19-charfilter_1/ and scratch/ref_W19-charfilter_2/iso.py.

---

### Lead 2: W19-proofmining

**Outcome kind:** obstruction (failure case of the brief, recorded as a barrier).

**Statement.**
- **Theorem LE (local extension; any projective plane of order q).** Let A and B be disjoint point sets with m = |A ∪ B|, and suppose no line contains ≥ 5 points of A. Then there is a set S ⊇ A with S ∩ B = ∅ and 1 ≤ |l ∩ S| ≤ 4 on every line meeting A ∪ B, in two cases:
  - (a) no 4-A-line and m ≤ q;
  - (b) m + |W| ≤ q, with |W| ≤ |B|·t4(A)·t≥3(A). In particular this covers m ≤ 6 and q ≥ 11 (q ≥ 10 suffices).

  Consequence: the brief's local UNSAT query can never be UNSAT at p = 17 or 19, so no bounded local configuration lemma (≤ 6 literals) can be characteristic-specific.
- **Theorem G (any plane, any C ≥ 1).** Every unsatisfiable subfamily of the constraints "1 ≤ |l ∩ S| ≤ C" contains the upper-bound constraint of every line (witness S = a single line). The size-constrained variant (q odd, C ≥ 3, |S| = s ∈ [q+1, 2q+2]) is valid as proved **only in PG(2,q)** or in planes with an oval having an external line.
- **Computation (evidence).** Short DRAT-learned clauses were mined from:
  - PG(2,13) case 11-34: 103,151 clauses. Frame-aware types are spread out (top-10 share 3.7%). Frame-free top-10 types (52.8%) are coarse and characteristic-generic: realisable for q = 8 to 23, locally SAT, and present in the q = 8 and q = 9 controls.
  - PG(2,7), s = 17 (partial run): 60.6% concentration, all from single-line artefacts. The non-trivial clauses are spread over 1,657 orbits for 1,875 clauses.
  - PG(2,11): no verdict.
  - q = 16: no control set obtained.

  The only characteristic-sensitive signal seen comes from cross-ratio classes, which are symmetry-breaking artefacts.

**Verdicts.**
| check | verdict | key points |
|---|---|---|
| logic | **flawed** | LE(a), LE(b) and G-main are correct in any plane (all delicate steps of LE(b) were checked). **Gap:** the size clause of G is stated for "any plane" and the significance section stresses "Desarguesian or not", but the proof uses a conic with an external line. For general planes this would need an oval disjoint from a line; whether every finite plane has an oval is open. Fix: restrict the clause to PG(2,q). The restriction to odd q is unexplained but harmless. |
| compute | holds | localext.py rerun (0 failures, q = 7 to 23); adversarial test adv.py (0 failures in 3,000 trials at each of q = 11 and 13; max |W| = 1). All q = 13 and q = 7 statistics reproduced exactly. Clause counts and controls confirmed. |G| = 1764 checked. Not rerun: the cadical UNSAT runs and realrun.py. |
| novelty | holds | No statement of LE or G found (dossier, PRIOR_ART.md, web; only Lam-problem SAT work turned up). Both are elementary, and G is essentially trivial. Likely implicit folklore. It formalises the existing O13 / 14_DEEP_DIVES §3 non-locality heuristic. |

**SOLID?** **Not as stated**, because logic was judged flawed. After the stated repair (restrict G's size clause to PG(2,q), or to planes with an oval and an external line), LE (a, b) and G-main are SOLID in any plane, and G-size is SOLID in PG(2,q). Novelty: unknown, likely folklore. The mining statistics are evidence only: no drat-trim check, partial q = 7 run, no q = 11 verdict, no q = 16 control, about 50 CPU-min used against a 30 CPU-min budget.

**Scope caveats.**
- LE covers only bare configurations with ≤ 6 literals, or with m ≤ q and no 4-A-line. It says nothing about local queries that include frame units or symmetry-breaking clauses, or about larger configurations.
- So "closes the route" applies to the bounded local query the brief specified, not to all local lemmas.

**Honest assessment.**
- *Does it advance #1159?* Negatively but usefully. It gives a rigorous, minimal form of "refutations are global". It also shows that short-clause statistics from CDCL certificates cannot produce a characteristic filter. Together with W19-charfilter, it says an A03 proof needs a global arithmetic ingredient.
- *Publishable?* No, not alone (too elementary). Record it in 09_OBSTRUCTIONS as the "local-configuration barrier" and as a sharpening of the non-locality heuristic.
- *Next step.*
  1. Stop local-filter proof mining.
  2. If certificates are revisited, mine LRAT/UNSAT cores over line groups for **global** objects (which pencils or parallel classes are used, whether implicit power-sum identities appear).
  3. Pursue the untested p-uniform idea. For an LI-secant with |A| = p+9, the triple-direction identities f_k(m) = 3·p_k(r1, r2, r3), k ≤ p−2, might derive T3 (≤ 2 triple points) uniformly. Test this by elimination at p = 13, 17, 19.
  4. Build a q = 16 cap-4 control via a Singer-orbit ansatz before reusing control-based tests.

Evidence: ./W19-proofmining/ (localext.py, triv13.py, mine7b.py, *.short, controls.json, …). Referee checks are in ./ref_W19-proofmining_1/ (adv.py, localext.py, triv13.py, mine7b.py).

---

### Summary table

| lead | kind | logic | compute | novelty | SOLID | novelty status |
|---|---|---|---|---|---|---|
| W19-charfilter (Thm 1, Prop 2, Cor 1) | partial-theorem | holds | holds | holds | **yes** | unknown, likely folklore; 9-point config = Reid R9 (KNOWN) |
| W19-charfilter (char filter, 7/8-pt data) | evidence | n/a | holds (2 wording fixes) | n/a | evidence only | — |
| W19-proofmining (LE, G) | obstruction | flawed (G size clause scope) | holds | holds | **no as stated; yes after restricting G-size to PG(2,q)** | unknown, likely folklore |

**Joint takeaway.** Neither lead advances #1159 directly. Together they mark out where a proof must live. It must be global (it must use the constraints of lines missing any bounded configuration) and arithmetic (integrality, congruences or primality of q). It cannot rest on bounded-type counting relaxations or on bounded local lemmas.
