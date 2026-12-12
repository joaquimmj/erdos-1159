# Memo: W2-pclosed-test and W2-pclosed-proof (Erdős #1159, p-closed Rédei foliations)

## Résumé (français)

**Le point essentiel : aucune des deux pistes ne fait avancer la borne c(PG(2,p)) ≥ 5.** Ni l'une ni l'autre ne prouve ou ne réfute Erdős #1159.

**W2-pclosed-test — stress-test de la conjecture « cap-4 ⇒ feuilletage p-fermé » (régime d = s−p−1 < p).**
- Verdicts : logique = *flawed*, calcul = *holds*, nouveauté = *holds*.
- **Pas SOLID tel quel.** La partie solide se limite à :
  - les lemmes P1–P3 ;
  - le tableau de données ;
  - le recalcul indépendant (103/103 verdicts reproduits).
- **L'affirmation à retirer.** Le texte dit que « pour q = p, seules les singularités non rationnelles obstruent ». C'est non prouvé, et contredit par les cartes affines : des ensembles non p-fermés n'ont que des singularités rationnelles, sans échec de rapport. Il faut la rétrograder.
- **Conjecture R' mal formulée.** Il faut ajouter « partie linéaire semi-simple » : un bloc de Jordan λI+N est non dégénéré mais interdit la p-fermeture. De plus, le test de R' exige plusieurs cartes.
- **Conclusions honnêtes :**
  - la conjecture n'est pas réfutée, mais elle repose sur 5 classes cap-4 seulement ;
  - la p-fermeture n'est pas propre au cap 4 : tous les ensembles de type Rédei sont p-fermés, ainsi que IP24.

**W2-pclosed-proof — identité de Noether sur le quotient d'Ekedahl.**
- Verdicts : logique = *holds*, calcul = *holds*, nouveauté = *holds*.
- **SOLID comme théorème partiel**, sous réserve des résultats standard cités (Hirokado, Ekedahl, Rudakov–Shafarevich). Contenu :
  - **(A)** pour un feuilletage p-fermé de degré d sur P² dont les singularités sont non dégénérées, Σ ε(q_x) = 3(p−1)d(p−d)/p + 12(χ(O_Y)−1) ;
  - **(B)** ε(q) ≥ (p−3)/2 pour q ≠ 1 ;
  - **(C)** sous les hypothèses H1–H3, un ensemble cap-4 avec s < 2p force χ(O_Y) ≳ p³/36.
- **Conjectures vérifiées numériquement** (C1 : v^p = v ; C2 : rapports ∈ {1,2} ; congruence t_{≥3} ≡ 7(s−1)²+s mod p) : 68/68 ensembles, recalculés indépendamment.
- **Coquille de signe** dans la formule d'Ekedahl, sans effet sur les calculs.
- **Limites :**
  - réfuter le cap 4 revient exactement à borner p_g(Y) ≤ (1/36−ε)p³, et aucune raison indépendante n'est connue ;
  - la méthode ne couvre pas s ≥ 2p, où la p-fermeture échoue ;
  - la barrière 2/3 réapparaît.
- **Nouveauté :** l'application aux ensembles bloquants semble nouvelle. La formule (A) en elle-même est probablement un calcul « de routine » pour un spécialiste ; non vérifié en texte intégral.

**Publiabilité.** Aucune des deux pistes n'est publiable seule pour #1159. Combinées (dictionnaire feuilletage/ensembles bloquants + A03-T3 + P1–P3 + (A)–(C) + données), elles pourraient former une note « structure » honnête, comme résultat partiel, après vérification de la nouveauté (Hirokado 1999, Mendson–Pereira).

**Prochaine étape prioritaire.** Prouver C2, la règle des rapports {1,2}, au moins aux points rationnels 2-sécants, via le fait (ii) : φ_P = H_P|ℓ mod (t^p − t).

---

## Context

Both leads build on A03-T3, the repo's own result (notes/research/2026-12-09_wave1_A03_A11_A13/memo.md). It attaches to a blocking set S of PG(2,p) of size s with d = s−p−1 < p a unique Rédei vector field v = (−K, G) of degree d, via H = ∏ℓ_P = G(T^p−T) + K(m^p−m) = W∧v. The question is whether cap-4 sets (every line meets S in 1..4 points) force a p-closed foliation (v^p ∧ v = 0), and whether p-closedness can be turned into a contradiction.

SOLID rule applied: logic = holds AND compute = holds.

---

## Lead 1: W2-pclosed-test

**Outcome kind:** partial-theorem (stress test plus three small lemmas plus a conjecture).

### Statement (condensed)

**Data (minimal blocking sets, d < p, classes = projective fingerprints, which give a lower bound on the number of classes):**

| Family | p-closed / tested |
|---|---|
| cap 4: p=5 (s=9,10), p=7 (s=12 dual-Hesse, s=13), p=11 (Klein, s=21) | 5/5 |
| cap 4 at p=13 | none known |
| Near-cap-4 / cap 5: p=7 | 2/4 |
| Near-cap-4 / cap 5: p=11, s=21 | 0/2 |
| Near-cap-4 / cap 5: p=11, s=22 | 0/11 |
| Near-cap-4 / cap 5: p=13, s=24 (IP24) | 1/1 |
| Near-cap-4 / cap 5: p=13, s=26 | 0/18 |
| cap ≥ 6, all groups | mostly not p-closed (about 2/180) |
| Rédei-type families (projective triangle, Megyesi), p ≤ 19, caps 5..17 | 14/14 |

Non-prime q:
- PG(2,9): the Baer subplane is p-closed, but the cap-4 set with s=18 is not.
- PG(2,8) and PG(2,16) are not testable, because there d ≥ q.

Correction to earlier evidence: the "81 cap-4 sets at p=7" are 2 minimal classes plus non-minimal supersets.

**Proved lemmas:**
- **P1 (local necessary condition).** If v^p = f·v, then at a singular point with invertible linear part A, A is semisimple and its eigenvalue ratio lies in F_p*. At F_p-rational singular points with q = p this holds automatically. For q = p^h with h ≥ 2, rational nodes with ratio in F_q \ F_p obstruct, which explains the PG(2,9) failure.
- **P2 (non-minimal reduction).** If S ⊇ S' with both blocking and d < q, the foliations coincide, so p-closedness depends only on the minimal core. Checked on 312/312 non-minimal sets.
- **P3.** An F_p-rational logarithmic first integral implies p-closed (Jacobson correspondence).

**Conjecture R'.** If the singular scheme is reduced and all eigenvalue ratios lie in F_p, then the foliation is p-closed.

### Verdicts

**Logic: FLAWED.**
- What holds: P1, P2 (given A03-T3) and P3 are correct. The ratio test is correct.
- Gap 1. The claim "for q = p the only obstructions to p-closedness sit at the non-rational singular points" is listed under PROVED but is not proved. P1 gives only a linear-level necessary condition. The lead's own ratio_all.txt has non-p-closed sets at p=7, s=13 with 22/22 affine singular points rational, 3 degenerate, and 0 ratio failures; p=13, s=26 behaves similarly. The correct statement is: "the only *P1-type* obstructions are at non-rational points".
- Gap 2. R' is mis-stated. A Jordan block λI+N with λ ≠ 0 is reduced and has ratio 1 ∈ F_p, yet P1 forbids it. "Semisimple" must be added to the hypothesis. The tr/det ratio test cannot detect Jordan blocks.

**Compute: HOLDS.**
- An independent re-implementation reproduced the 3 cap-4 sets and Klein: 42 non-rational singular points, all reduced, with ratios in F_11.
- It also reproduced 103/103 recorded verdicts, 11/11 Rédei-type families (p=19 not checked), P2 on supersets, and the PG(2,9) node explanation.
- Caveat: one p=7 cap-6 class *looks* like an R' counterexample in 1–2 of its 13 charts, but is non-reduced in the others. R' hypothesis checks must therefore use several charts.

**Novelty: HOLDS.**
- No prior link between blocking sets and char-p foliations was found.
- P1 is folklore ("p-reduced singularities", e.g. arXiv 2207.08957), and P3 is classical.
- The table and R' appear new. Novelty is unknown beyond a moderate search.

### Honest assessment

- **SOLID?** No, not as submitted, because logic is flawed. Once the claim "only non-rational points obstruct" is retracted and R' gets the semisimplicity hypothesis, the remainder (P1–P3 plus the data table) would be solid, but low-level.
- **Does it advance #1159?**
  - Only negatively and diagnostically. The cap-4 ⇒ p-closed conjecture is unrefuted but rests on 5 classes.
  - Crucially, p-closedness is *not* a cap-4 property: all Rédei-type sets and IP24 (cap 5) are p-closed. So p-closedness alone can never yield a contradiction, and any proof must combine it with the cap-4 incidence data.
  - The positive signal at p=11 is real: Klein is p-closed, while 0 of about 60 random sets of comparable size are.
- **Publishable?** Not alone. It could be a section of a combined note.
- **Next steps:**
  1. Fix R' (add semisimple; use multi-chart checks), and isolate the contribution of degenerate singular points.
  2. Generate new cap-4 classes: exhaustive p=7, s=14, and group-invariant SAT at p=11, s=22.
  3. Prove "Rédei-type ⇒ p-closed" as a theorem that delimits the method.

---

## Lead 2: W2-pclosed-proof

**Outcome kind:** partial-theorem (proved identity plus lemma plus conditional corollary; numerically supported conjectures; computed obstruction).

### Statement (condensed)

**(A) Theorem (modulo cited standard results).**
- Setting: F is a p-closed foliation of degree d on P² over F̄_p whose singular points are all nondegenerate with nonzero eigenvalues. Y = P²/F is the Ekedahl quotient.
- Then every ratio q_x lies in F_p*, and
  Σ_x ε(q_x) = 3(p−1)d(p−d)/p + 12(χ(O_Y) − 1),
  where ε(q) = c(q) − c(1) is computed from the Hirzebruch–Jung data of 1/p(1,q).

**(B) Lemma.** ε(1) = 0, and ε(q) ≥ (p−3)/2 + 4/p for q ≠ 1. Numerically the minimum is (p²−1)/(2p), attained only at q ∈ {2, 1/2} (all primes 5 ≤ p ≤ 400).

**(C) Corollary.**
- In general: 12(χ(O_Y)−1) ≥ (d²+d+1−N_1)(p−3)/2 − 3(p−1)d(p−d)/p, where N_1 is the number of radial points.
- For a cap-4 blocking set with s ≤ 2p−1 under H1 (p-closed), H2 (nondegenerate) and H3 (radial points = duals of ≥3-secants), together with A03-T1: χ(O_Y) ≥ p³/36 − O(p^{5/2}).

**(D) Conjectures (numerical, 68 sets).**
- C1: v^p = v in the normalised chart. Klein is the exception: p-closed with non-constant f.
- C2: every eigenvalue ratio lies in {1, 2}, with ratio 1 exactly at the duals of ≥3-secant lines.
- Under C2: t_{≥3} ≡ 7(s−1)² + s (mod p).
- p_g(Y), computed independently via Jacobi multipliers, matches (A) on 5 sets (values 0, 0, 3, 3, 15).

**(E) Obstruction.**
- At s = 2p+1, p = 5: all 6 minimal cap-4 sets are non-p-closed for every representative v + cW.
- Sets with s ≥ 2p are mostly non-p-closed.

### Verdicts

**Logic: HOLDS.**
- Checked line by line: facts (i) and (ii), the eigenvalue argument (t^p − f t is separable, so there is no Jordan loophole), Noether on the minimal resolution, the K_loc² formula, the sympy identity, the telescoping Σ(b_i−2)q_i = p−q−1, the counting in (C), and the mod-p reduction.
- One sign typo: K_X ~ π*K_Y + (p−1)K_F should be −(p−1)K_F (Ekedahl's convention). The value actually used is correct, as the d = 0 check against P(1,1,p) confirms.
- Cited but not re-proved: Hirokado's linearisation to 1/p(1,q), and the normality and canonical class of the quotient. The p_g criterion is only sketched, and q(Y) = 0 is assumed. (A)–(C) do not depend on either.

**Compute: HOLDS.**
- Independent pure-Python reimplementation reproduced C1 (3/3, 34/34, 30/30, and Klein with non-constant f) and C2 at affine rational points.
- It also reproduced the congruence on 68/68 sets, the p_g matches (which are sensitive to the degree bound, so they discriminate), the (E) failures (GCD = 1 for all 6 sets at p=5, s=11), and (B) for p ≤ 400.
- Not independently checked: H3, and C2 at infinity or at non-rational points.
- Minor: the d = p "sanity check" is not independent.

**Novelty: HOLDS (moderate confidence).**
- No source applies Ekedahl quotients or Noether to Rédei / blocking-set foliations.
- No source states C2, the congruence, or the 2p threshold.
- Caveat: (A) is a direct combination of standard tools, so a specialist may see it as routine. Hirokado 1999 and Mendson–Pereira were not read in full text. (B) is probably folklore.

### Honest assessment

- **SOLID?** Yes, as a partial theorem: logic holds and compute holds. Novelty is plausible for the application; for (A) as a general formula it is unknown.
- **Does it advance #1159?**
  - It gives a sharp *reformulation*, not progress on the bound. Inside the p-closed class (H1–H3, s < 2p), excluding cap 4 is *equivalent* to proving p_g(Y) ≤ (1/36−ε)p³, i.e. bounding Jacobi multipliers of degree ≤ (p−1)(d−1)−3.
  - No independent reason for such a bound is known, and the examples sit exactly on the identity.
  - The familiar 2/3 barrier reappears (about 2p²/3 non-radial points, each costing about p/2).
  - The route also cannot cover s ∈ [2p, 2p+2.5+2√p], where p-closedness fails.
  - So even a full proof of cap-4 ⇒ p-closed would not settle A03.
- **Publishable?** The most publishable piece of this wave, as part of a structure note: Rédei foliations, P1–P3, (A)–(C), C1/C2 with the data. It must be framed as partial, and novelty must be checked against Hirokado, Ekedahl and Mendson–Pereira first. It is not a #1159 result.
- **Next steps:**
  1. Prove C2 (ratios {1,2}) at rational 2-secant points using φ_P = H_P|ℓ mod (t^p−t). This yields the congruence on t_{≥3}, which can then be tested on any new p = 11 or 13 cap-4 data.
  2. Look for an upper bound on p_g(Y) via the μ_p weight decomposition, and in the literature on Zariski surfaces and quotients of P².
  3. For s ≥ 2p, find a substitute object: the 1-D restrictions φ_P were multiplicative on every line for all p=5 cap-4 sets with s = 11, 12.
  4. Cheaply characterise which sets satisfy "v^p = v with ratios {1,2}". The projective triangle does, so it is not a cap-4 signature.

---

## Joint conclusion

| Lead | Logic | Compute | Novelty | SOLID |
|---|---|---|---|---|
| W2-pclosed-test | flawed | holds | holds (table and R' new; P1 folklore, P3 classical) | No (solid after downgrading the overclaim and fixing R') |
| W2-pclosed-proof | holds | holds | holds (application new; (A) possibly routine) | Yes (partial theorem, conditional on cited standard results) |

**Consistency between the leads.**
- The two leads agree: P1 is the same eigenvalue argument as the first step of (A).
- The "non-rational points carry everything" heuristic in Lead 1 is overstated. Lead 2's C2 says the non-rational points have ratio 2 in the good cases, so the obstruction is not located only there.

**Net effect on #1159.**
- Neither lead changes the state of the art: c(PG(2,p)) ≥ 5 remains open.
- The p-closed route is now well delimited:
  - it applies only for s < 2p;
  - it is not specific to cap 4;
  - inside it, a contradiction is equivalent to a p_g bound of order p³/36 that nobody knows how to prove.
- Recommendation: one focused attempt at C2, then deprioritise this route unless a p_g bound appears.

**Evidence files:**
- ./W2-pclosed-test/
- ./W2-pclosed-proof/
- referee checks in ./ref_W2-pclosed-test_1/, ./ref_W2-pclosed-proof_0/chk.py and ./ref_W2-pclosed-proof_1/
