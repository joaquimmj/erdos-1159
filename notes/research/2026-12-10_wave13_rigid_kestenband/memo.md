# Memo: W13-rigid and W13-kestenband (wave 13), Erdős #1159

## Résumé (français)

**W13-rigid.** Le résultat principal est une alerte d'antériorité. J. Nie, arXiv:2609.07736 (sept. 2026), Thm 1.2, prend une moitié aléatoire R de PG(2,q). Avec grande probabilité, tout transversal du design {ℓ∩R} rencontre un bloc en au moins log n/(100 log log n) points, et les blocs ont taille > 0,6√n. Cela réfute la version « designs » de Er81 (#664). Cela prouve aussi la version « cap » de la Conjecture 3.2 d'Alon (devenue Conj. 4.7 de « Problems and results V ») pour ρ = 1/2. La méthode est containers + Janson. Aucune rigidité n'est nécessaire, donc l'étape (b) du mémo W12 est caduque.

Le dossier et PRIOR_ART.md ne citent pas Nie et sont à corriger : 01 §1 dit « Er81 design version : open ».

Les ajouts propres de la piste sont des extensions de routine de la méthode de Nie :
- Thm A : containers pour C-arcs dans tout plan projectif, d'exposant q^{1−1/C}.
- Thm B : suppression aléatoire de points avec η ≥ q^{−a}, a < 1/C.
- Prop. R.
- Obstruction V.
- Comptages exacts de M_4 pour q = 5, 7, 8.

Verdicts : logique = flawed, calcul = flawed, nouveauté = known.
- Le seul défaut réel est la clause du Corollaire B' « chaque point sur exactement √n+O(1) blocs ». Elle est fausse : le bon terme est √n + Θ(n^{(1−a)/2}). La réparation est facile.
- Les Thms A et B tiennent ligne par ligne, et les calculs sont reproduits indépendamment au chiffre près.
- **Pas SOLIDE au sens strict tel qu'énoncé.** Après réparation, ce sont des corollaires de routine d'un résultat connu.
- Aucun progrès sur #1159 lui-même.

**W13-kestenband.** Dans PG(2,q²), la norme N : Π → PG(2,q) a pour fibres les arcs de Kestenband (orbites de H, d'ordre q²−q+1). Les résultats :
- **Thm 1.** Pour toute droite l, les arcs tangents à l forment une conique C_l (q impair). Les arcs sécants sont ses points intérieurs, les arcs extérieurs à l ses points extérieurs. Pour q pair, on obtient une droite plus une hyperovale duale. La preuve passe par une quadrique elliptique des formes hermitiennes 2×2.
- **Thm 2 (q impair).** Aucune union de t arcs avec t·2^t ≤ √q n'est bloquante. La preuve utilise Hasse–Weil sur des courbes hyperelliptiques. Le cap minimal des unions d'arcs de Kestenband est Θ(log q).
- **Thm 3.** Le résultat est robuste à l'ajout de moins de (q²−q+1)/2 points, et s'étend aux sous-groupes de Singer d'indice borné dans H.

Verdicts : logique = holds, calcul = holds, nouveauté = holds (non trouvé). Nouveauté réelle INCONNUE : Storme–Van Maldeghem 1994 et Kestenband 1988/89 sont illisibles depuis le bac à sable.
- **SOLIDE.**
- Résultat négatif structurel : la voie « unions d'orbites de Kestenband/Singer » vers un cap borné dans PG(2,q²) est rigoureusement morte.
- Ne touche pas PG(2,p), p premier, le cœur dur du problème.
- Probablement publiable comme note courte (Thm 2/3), sous réserve de la vérification bibliographique du Thm 1.

---

## Lead 1: W13-rigid

**Outcome kind:** partial-theorem, plus a prior-art correction.

### Statement (condensed)

0. **Prior-art alert.** Nie, *Block Designs with Large Transversal–Block Intersections*, arXiv:2609.07736 (7 Sep 2026).
   - **Thm 1.2:** take R to be a random half of PG(2,q). Whp the block design {ℓ∩R} has blocks larger than 0.6√n, and every transversal meets some block in at least log n/(100 log log n) points.
   - This answers Er81 (the design version of #664) negatively.
   - It also proves the cap form of Alon's Conj. 3.2 (now Conj. 4.7 of Alon, "Problems and results in extremal combinatorics V") at ρ = 1/2, with C → ∞.
   - **Method:** k-arc containers (Lemma 3.2), then a per-container Janson bound (Lemma 3.3).
   - **Still open:** Alon's size conjecture (|B|/q → ∞ for every transversal B) and Nie's Conj. 4.1 (a bound of order c·log n).

1. **Thm A (C-arc containers, any projective plane).** Fix C ≥ 2 and ε > 0; take q ≥ q0. Then there is a container family 𝒞 with these properties:
   - every set with at most C points on each line lies in some X ∈ 𝒞;
   - every X has |X| ≤ C(1+ε)²q;
   - |𝒞| ≤ exp(A q^{1−1/C} log² q).

2. **Thm B (point deletion, any plane).** Take 0 < a < 1/C and q^{−a} ≤ η ≤ 1 − 3 ln q/q, and keep each point with probability 1−η.
   - Whp every line meets R, and R contains no cap-C blocking set.
   - So Π|R has c > C.

3. **Cor. B'.** The PBDs from Thm B have blocks of size ≥ √n − n^β for every β > (C−1)/(2C), and c > C.

4. **Prop. R.** If log M_C^{min} ≤ q^{1−a'}, then deletion with η ≥ q^{−a}, a < a', already forces c > C. Polynomial rigidity would push the threshold down to q^{−1+o(1)}.

5. **Computation.** Exact M_4 counts for q = 5, 7, 8 (q = 9 did not finish).
   - Expected number of minimal cap-4 blocking sets in a random half: 70.6 (q=5), 1010 (q=7), 598 (q=8).
   - These replace W12's Monte-Carlo estimates of 602 and 840.

6. **Obstruction V.** Counting subsets inside containers, with M_C ≤ |𝒞|·binom(Kq, s), cannot reach ρ = 1/2 at C = 4. It gives only ρ < 1/4 with K = 4, and ρ < 0.385 even with optimal K = 3.

### Verdicts

| Check | Verdict | Key point |
|---|---|---|
| logic | **flawed** | Thms A and B, Prop. R and Obstruction V check line by line. Cor. B' says "every point on exactly √n+O(1) blocks", which is false: each point is on q+1 blocks with n ≈ (1−η)q², so q+1−√n ≈ ηq/2 = Θ(q^{1−a}) → ∞. The repair is "√n + Θ(n^{(1−a)/2})". The block-size claim is unaffected. |
| compute | **flawed** (same clause only) | An independent from-scratch enumerator (ref_W13-rigid_1/my*.c) reproduces m5, m7 and m8 to every digit. The frame-weighting identity is confirmed against the unrestricted count at q = 5. The restricted enumerator reproduces W12's CP-SAT counts (15, 837, 5941). Prior art confirmed. The "flawed" label refers only to the Cor. B' clause. |
| novelty | **known** | The headline (Er81 refuted, cap-Alon at ρ = 1/2, no rigidity needed) is Nie 2026. The extensions are parameter variations of Nie's argument, folklore-level. |

**Disagreement among verifiers (resolved here).** The novelty verifier said Thm A's exponent gain over Nie is "just indexing". I checked nie.txt, line 134: Nie defines a k-arc as |X∩L| < k. A cap-C set is therefore Nie's (C+1)-arc, and Nie's exponent is q^{1−1/(C+1)}. The lead's q^{1−1/C} is a genuine, small sharpening. Verifiers 1 and 2 have it right. It comes from the binding codegree condition at ℓ = C+1, which gives b ~ m·q^{−1/C}. It does not change the qualitative conclusion.

### SOLID?

**No, as stated.** Logic is not "holds", because of the Cor. B' clause. After the one-line repair, Thms A and B would pass both logic and compute. Even then they are routine extensions of a known result. Novelty is unknown, likely folklore.

### Honest assessment

- **Does it advance #1159?** No. Everything here concerns random subsets of planes, where c(Π|R) ≥ c(Π) holds trivially.
- **The real value is the prior-art correction.** Dossier 01 §1 ("Er81 design version: open"), E01/E02, the W12 memo framing ("first rigorous instance requires rigidity") and PRIOR_ART.md are all out of date.
- **Publishable?** Not on its own. These are at most remarks in a note: any plane, the η-range, block-size constant → 1, and the exponent q^{1−1/C}. The exact M_4 data are new and verified, but have no asymptotic weight.
- **Next steps:**
  1. Add Nie to PRIOR_ART.md and correct the dossier. This is a repo edit, so it is for the maintainer: this memo does not modify the repo.
  2. Repair Cor. B', and drop or recast the loose "√n − O(1) embedding" comparison.
  3. If the line is pursued at all, target Nie's Conj. 4.1 (Θ(log n)). The union bound has to move from "R∩X is a transversal" to "R∩X contains a blocking k-arc", for example with containers that also encode tangent and pencil information.
  4. The q = 9 enumeration is optional and low priority.

---

## Lead 2: W13-kestenband

**Outcome kind:** partial-theorem (negative, structural).

### Statement (condensed)

Setting: Π = PG(2,q²) = F_{q^6}^*/F_{q^2}^*. H is the Singer subgroup of order q²−q+1. The norm is N(x) = x^{q³+1}, mapping Π → PG(2,q), and its fibres A_P are the Kestenband arcs (the H-orbits).

- **Thm 1 (any q).** For every line l of Π:
  - **q odd:** there is a nondegenerate conic C_l in PG(2,q) with |l∩A_P| = 1 if P is on C_l, 2 if P is internal, and 0 if P is external.
  - **q even:** the fibre-1 set is a line V_l. Together with V_l, a dual hyperoval O_l describes the 0/2 pattern.
  - **Equivariance:** C_{gl} = N(g)·C_l. Each H-orbit of lines is a dual arc.
  - **Proof:** the arcs are base loci of a net of Hermitian curves. Restricted to l, the net becomes a plane section of the elliptic quadric of 2×2 Hermitian forms, and polarity gives the rest.
- **Thm 2 (q odd).**
  - Lemma W uses Hasse–Weil for genus-(k−1) hyperelliptic curves on one well-chosen line.
  - If t·2^t ≤ √q, no union of t arcs is blocking: it misses a whole H-orbit of q²−q+1 lines.
  - Hence t_min ≥ ½log₂q − log₂log₂q, and cap ≥ t.
  - Random unions with t = ⌈log₂(q²+q+1)⌉ do block, with cap ≤ 2t.
  - So the minimum cap over Kestenband unions is Θ(log q).
- **Thm 3 (q odd).**
  - (a) Adding fewer than (q²−q+1)/2 arbitrary points does not rescue a union with t·2^t ≤ √q.
  - (b) For a K-invariant blocking set, with K ≤ Singer and r = [H : K∩H], cap ≥ T(q)(q²+1)/(r(q²+q+1)). This grows like log q when r = O(1).
- **Computation.**
  - Thm 1 verified for all q ≤ 32.
  - Lemma W tested on 760 random instances, never violated.
  - t_min table: 3, 3, 4, 4, 4, 4, 4, 5, … for q = 3 … 31.
  - Minimum caps: 4 (q=3), 6 (q=5), 7 (q=7), 8 (q=9), proven optimal.
- **Obstruction (remark, not a theorem).** For general Singer subgroups, only Fourier-flatness of the line–orbit histogram is universally available. That gives only the second-moment bound. No K-uniform log bound is possible without information on 3-point and higher correlations.

### Verdicts

| Check | Verdict | Key point |
|---|---|---|
| logic | **holds** | Every step re-derived: Hermitian net, elliptic quadric, secant↔passant bijection, external-point criterion, Lemma W algebra (Σ C(s,k)(2k−2) = (s−2)2^s+2), the Thm 2 chain 2^sB_s ≥ 1+(2^{s+1}−3)√q, Thm 3. Caveats: the "exactly q²+q+1 conics" claim is only stated (it is true; a proof sketch was given, and only "≤" is used). The obstruction paragraph is heuristic. Thms 2 and 3 cover q odd only. |
| compute | **holds** | Independent field and difference-set model (ref_W13-kestenband_1). Thm 1 verified for q = 2, 3, 4, 5, 7, 8, 9, with a stronger dual-hyperoval check for even q. t_min matches for q ≤ 11. Cap optima match via CP-SAT at C and C−1. Lemma W tested on every good line, with slack ≥ 0 and equality at s = 1. |
| novelty | **holds** (not found) | The (0,1,2) counts (DGMP Prop. 5.14) and the Hermitian-pencil description are classical. No source found for the conic/internal/external picture, the even-q dual hyperoval, or any blocking-union log q bound. Storme–Van Maldeghem 1994, Kestenband 1988/1989, Fisher–Hirschfeld–Thas and Boros–Szőnyi were unreadable (paywall or blocked network). Real novelty: **UNKNOWN**. Thm 1 may be folklore; Thms 2 and 3 look more likely new. |

### SOLID?

**Yes.** Logic holds and compute holds. The scope is Thm 1 for all q, and Thms 2 and 3 for q odd, in Desarguesian square-order planes. Novelty is unknown.

### Honest assessment

- **Does it advance #1159?** Only negatively, and only off the hard core. It rigorously kills one natural construction class in PG(2,q²), q odd: unions of Kestenband/Singer orbits, also after o(q²) patching and under bounded-index Singer subgroups. Kestenband arcs do not exist in prime-order planes, so PG(2,p) is untouched. The lead itself acknowledges that a uniform "no Singer-orbit construction works" theorem is impossible, because K = {1} is the whole problem.
- **Publishable?** Plausibly, as a short note in finite geometry: "Kestenband arcs, conics, and blocking sets", with Thm 1 as a structural lemma and Thms 2 and 3 as the main results. First check Storme–Van Maldeghem and Kestenband 1988/89 for Thm 1. Prove the q-even case of Thm 2 to make the result complete.
- **Next steps:**
  1. Obtain Storme–Van Maldeghem (JACo 3, 1994), Kestenband 1988/1989 and Donati–Durante 2008, and check whether Thm 1 is there.
  2. Do the q-even case of Thm 2 with additive (Artin–Schreier) characters on Tr(a0a2/a1²).
  3. Try to improve the constant ½ toward 1 (Deligne-type surface bound, or a second-moment count over γ). The data suggest the true t_min is around log₂q.
  4. For PG(2,p): look for a cyclic group (for example the tori of order p²−1 or (p+1)²) whose "line misses orbit" event is a bounded-complexity algebraic condition. That is the prerequisite for this method to say anything in prime order.

---

## Cross-lead bottom line

Neither lead moves the prime-order core of #1159.
- **W13-rigid:** its main contribution is to show that the Er81 / Alon-cap side question is already settled by Nie 2026. The dossier must be corrected. Its own theorems are routine extensions, and they need a one-line repair to Cor. B'.
- **W13-kestenband:** the one SOLID result in this pair. It is a clean, verified negative theorem on a construction class in square-order planes, novelty unknown, likely worth a short note after a bibliography check.

## Evidence

- W13-rigid:
  - ./W13-rigid/dl/nie.txt (line 134: Nie's k-arc means fewer than k points on each line)
  - ./W13-rigid/code/{enum.c,enumR.c,m5.txt,m7.txt,m8.txt}
  - ./ref_W13-rigid_1/{my.c,my3.c,myR.c,o7.txt,o8.txt}
- W13-kestenband:
  - ./W13-kestenband/{kmodel.py,check_i.py,check_i.out,cover.py,cover_cap.out,exh4.out,lemmaW.out}
  - ./ref_W13-kestenband_0/ind.py
  - ./ref_W13-kestenband_1/{fld.py,t1.py..t4.py}
  - ./ref_W13-kestenband_2/dgmp.txt
