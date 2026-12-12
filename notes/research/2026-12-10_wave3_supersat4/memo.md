# Memo W3-supersat4: supersaturation for cap 4 in PG(2,p)

## Résumé (français)

**Piste : W3-supersat4. Type : théorème partiel (réduction exacte, plus une liste d'obstructions). Verdicts : logique = flawed, calcul = holds, nouveauté = holds. Statut : PAS SOLIDE au sens strict, puisque la vérification logique est « flawed ».**

Les défauts relevés sont des énoncés trop larges, faciles à corriger. Aucun ne touche le noyau T1, T3 ou T5.

**Ce qui est démontré** (dans tout plan projectif d'ordre q, avec Phi(s) = s² - (4q+5)s + 4N) :
- **Identité exacte :** 6 t0 = Phi(s) + 2·bad.
- **Encadrement :** beta_4 - 3q - 9/8 <= 3 e_4 <= 3 beta_4.
- **Structure des ensembles quasi-extrémaux (T3) :** ce sont des S(2,4,~2q) approchés, à blocs colinéaires.
- **Criticité de K = 4 :** le minimum de Phi_K vaut environ -K(K-4)q²/4.
- **Lien avec #1159 via l'amplification (T5) :** si c(PG(2,p)) tend vers l'infini, alors beta_4(p) >= p^{2-o(1)}. Réciproquement, beta_4 <= q^{2-a} implique c <= 4(floor((2+ln2/ln q)/a)+1).

**Ce qui n'est pas démontré :**
- e_4(p) >= 1 pour p grand, ni a fortiori e_4 >= eps p².
- Aucune borne inférieure non triviale de e_4 n'est connue pour un premier.

**Corrections à apporter :**
1. **T2.** L'équivalence « ssi » doit porter sur une fenêtre |s-2q| <= delta(eps)·q, et non O(sqrt q).
2. **O3.** L'inversion de Radon sur F_3 est fausse pour p ≡ 2 (mod 3). J'ai vérifié que la matrice d'incidence est singulière mod 3 : rang 30/31 pour p = 5 et 132/133 pour p = 11, rang plein pour p = 7 et 13.
3. **O2.** « Tout borne spectrale découle de l'identité des paires » est une heuristique.
4. **T4.** Le terme d'erreur est O(K² q).

**Nouveauté :** les identités sont classiques (Boros 1992, Béres–Illés 1993, équations standard de Tallini Scafati). Les éléments suivants n'ont pas été trouvés dans la littérature consultée, mais leur nouveauté reste **inconnue / probablement mineure** :
- l'encadrement e_4 ≈ beta_4 ;
- la condition nécessaire T5 ;
- le cadrage « cap critique » ;
- la coïncidence des moments de Poisson.

**Bilan :**
- Cela ne fait pas avancer #1159 au sens d'un résultat.
- La piste reformule proprement le côté « non » pour les premiers : il faut un théorème de stabilité des ensembles quasi-(1,4).
- Pas publiable seul. Peut servir de section préliminaire ou de lemme d'un article plus large.

**Prochaine étape :** un théorème de déficit de triplets colinéaires (D3 >= eps p²), en passant par des comptages d'ordre 4 propres à F_p.

---

## English details

### Lead W3-supersat4: cap-4 supersaturation (the "no" side for primes)

**Outcome kind:** partial-theorem. It is an exact reduction plus obstructions. No supersaturation is proved.

**Verdicts:**
| Check | Verdict | Summary |
|---|---|---|
| Logic | **flawed** | The core is correct. There is a quantifier error in the T2 "iff", O3 is false for p ≡ 2 mod 3, the O2 spectral remark is overstated, and the T4 error term is off. |
| Compute | **holds** | All witnesses were recomputed and the table matches. Small planes (p = 5, 7, 11) and the PG(2,9) Baer subplane and unital were checked. |
| Novelty | **holds** | The identities are classical and folklore-level. The sandwich and the T5 necessary condition were not found in the sources checked. |

**SOLID?** No. The rule requires logic = holds and compute = holds, and logic = flawed. After the corrections listed below, the corrected statements T1, T3, T4 and T5, plus T2 with the enlarged window, would be SOLID but modest.

### Statement (corrected form)

**Setting.** Pi is any projective plane of order q, with N = q²+q+1. S has every line load at most 4, and t_i is the number of lines of load i. Write Phi(s) = s² - (4q+5)s + 4N, and bad = t0 + t2 + t3.

**T1 (holds).**
- 4t0 = Phi + 2(t2+t3), and 6t0 = Phi + 2·bad.
- min_s Phi = -(24q+9)/4.
- Hence beta_4 - 3q - 9/8 <= 3e_4 <= 3beta_4. In particular c(Pi) <= 4 implies beta_4 <= 3q + 9/8.
- If |s - (4q+5)/2| >= x, then t0 >= (x² - (24q+9)/4)/4. For t0 >= 1 this gives a window of width O(sqrt q). For t0 >= eps q² the relevant window has width about 2 sqrt(eps)·q.

**T2 (needs correction).**
- The identity holds: D3 := s(s-1)/3 - T3(S) = (2/3)t2 + t3, and t0 = Phi/4 + (t2+t3)/2.
- The "e_4 >= eps q² iff D3 >= eps' q² in the window" claim is false with an O(sqrt q) window. A set at |s-2q| ~ q^0.9 with t2 = t3 = 0 has t0 ~ q^1.8. The equivalence is only valid with a window |s - 2q| <= delta(eps)·q, which T3 already gives.

**T3 (holds).** If t0 <= eta q², then:
- |s-2q| <= 2 sqrt(eta) q + O(sqrt q);
- t2 + t3 <= 2 eta q² + O(q);
- the number of pairs of S not on a 4-line is at most 6 eta q² + O(q);
- t4 ≈ s(s-1)/12.

So S is an approximate collinear S(2,4,~2q).

**T4 (holds, with a minor fix).**
- K t0 = Phi_K(s) + sum_{1<i<K} (i-1)(K-i) t_i, with min Phi_K = KN - (K(q+1)+1)²/4.
- This gives e_3 >= (3q²-12q-4)/12 and min Phi_4 = -(24q+9)/4.
- For K >= 5 the minimum is -K(K-4)q²/4 + O(K² q). The source wrote O(Kq).
- K = 4 is the unique critical cap for this identity. "Counting gives nothing" applies only to this identity.

**T5 (holds, PG(2,q) only).** This uses the amplification lemma e_{K1+K2} <= e_{K1} e_{K2} / N, which follows from PGL(3,q) being line-transitive.
- If beta_4 <= q^{2-a}, then c <= 4(floor((2+ln2/ln q)/a)+1).
- If c >= 4m+1, then e_4 >= N^{1-1/m}.
- Consequently, a "no" answer for primes requires beta_4(p) >= p^{2-o(1)}.

**Obstructions:**
- **O1 (holds).** Exact (1,4)-sets exist at q = 9 (the Baer subplane and the unital). c = 4 for every PG(2,3^r), and also at q = 8 and 16. So a stability proof must use primality or large characteristic, not just 3 ∤ q.
- **O2.** The factorial moments of the {1 w.p. 2/3, 4 w.p. 1/3} law are 2, 4, 8, 8. Those of Poisson(2) are 2, 4, 8, 16, and every moment from the 4th on differs. This is rigorous. The claim that "any spectral/incidence bound follows from the pair identity" is a **heuristic**: Vinh-type bounds apply to sub-families of lines.
- **O3 (partly false).** The pencil congruence itself holds. The F_3 Radon inversion claim fails when p ≡ 2 (mod 3), because AA^T = qI + J has eigenvalue (q+1)², which is 0 mod 3. I confirmed this by direct computation of the rank over F_3:

  | p | rank | N | full rank? |
  |---|---|---|---|
  | 5 | 30 | 31 | no |
  | 7 | 57 | 57 | yes |
  | 11 | 132 | 133 | no |
  | 13 | 183 | 183 | yes |

  The qualitative conclusion, that linear mod-3 information gives only Theta(q) defects, is unproved for p ≡ 2 mod 3 and should be labelled a heuristic.
- **O4.** Rédei/lacunary methods are vacuous at s >= 2p-1. This is cited from earlier leads A02 and A11.

**Numerics.** These are upper bounds only. The minimum e_4/N found for p = 13..61 rises from 0.022 to about 0.15–0.19. The best sets are far from near-(1,4): bad/p² ≈ 0.31–0.58. The identity is verified exactly on all witnesses. e_4 = 0 at p = 5, 7, 11. No lower bound on e_4 is known for any prime. The wave-2 memo quotes upper bounds at p = 17, 23, 29 (19, 52, 107) that have no files behind them; the table uses 20, 56, 108.

### Honest assessment

**Does it advance #1159?** Not as a result. It is a clean, correct reformulation that pins down what a "no" answer for primes must prove:
- polynomial-scale stability of the non-existence of (1,4)-sets in PG(2,p), equivalently
- a negative-deviation (triple-deficiency) theorem for cap-4 sets of size about 2p.

The obstructions explain why the standard tools fail:
- pseudorandomness up to third order;
- mod-3 algebra;
- Rédei methods;
- characteristic-3 examples.

**Publishable?** Not on its own. The identities are folklore (Boros 1992, Béres–Illés 1993, standard equations for sets of type (m,n)). The sandwich, the T5 necessary condition and the critical-cap/Poisson framing could go into a "remarks and reductions" section of a larger paper. Novelty is unknown and probably minor.

**Next steps:**
1. Fix T2, O2, O3 and T4 as described above.
2. Attack D3 >= eps p² with fourth-order configuration counts specific to F_p, for example quadrangles or harmonic quadruples on 4-rich lines.
3. Try the two-good-point grid reduction with character-sum or Weil bounds.
4. Extend numerics to p = 67..127, under the CPU limits, to see whether e_4/N stabilises.
5. Do a literature check of T1 and T2 against Boros 1992 and Béres–Illés 1993.

### Files
- Lead evidence:
  - ./W3-supersat4/analyze.py
  - ./W3-supersat4/table.py
  - ./W3-supersat4/table_out.txt
  - ./W3-supersat4/all_witness_stats.txt
  - ./W3-supersat4/supersat4_sweep.yml
- Verifier scripts:
  - ./ref_W3-supersat4_1/chk.py
  - ./ref_W3-supersat4_1/chk2.py
  - ./ref_W3-supersat4_1/small.py
- F_3 rank check (this memo): scratch/rk3.py
