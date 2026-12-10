# Memo — wave 6: W6-arith and W6-014 (Erdős #1159)

## Résumé (français)

- **W6-arith (obstruction, partiellement validée).** Pour q = 13, le système de comptage entier au niveau des profils de points (P) est réalisable exactement pour s ∈ [22, 34]. Les tailles s = 20, 21, 35, 36, 37 sont infaisables.
  - Le **Théorème (B)** est vérifié indépendamment par deux vérificateurs. C'est une famille explicite de solutions entières pour tout q ≡ 1 (mod 3), q ≥ 13, avec D = 3q+1. Elle montre que le comptage au niveau des profils de points, congruences mod 3 comprises, ne peut jamais prouver c(PG(2,p)) ≥ 5 pour ces p.
  - **Défauts :**
    1. La couche « lignes » L n'impose que des sommes agrégées. Le témoin q = 13, s = 29 contient des 4-droites de profil (4,22,0,26), impossibles vu ses propres profils de points (b2 ≤ 16). Les affirmations « PLTmB » et « aucun argument de comptage de degré ≤ 3 » ne sont donc **pas établies**.
    2. Erreur numérique : D(34) = 25 et non 19. J'ai vérifié les deux points.
  - **Verdict global : NON SOLIDE tel que soumis.** Le sous-résultat (Théorème B + fenêtre P-niveau [22,34] à q = 13) est solide s'il est reformulé. Nouveauté : non trouvée dans la littérature consultée, observation modeste.
- **W6-014 (théorème partiel, SOLIDE).** Les (0,1,4)-ensembles, c'est-à-dire les S(2,4,v) plongés dans un plan, sont étudiés sous trois angles :
  - **comptage avec intégralité (A)** : aucun tel ensemble dans un plan quelconque d'ordre 5, 7 ou 11 ;
  - **réalisabilité caractéristique (B)** : v = 13 force la caractéristique 3, v = 16 force la caractéristique 2 ;
  - **théorème de structure pour v = 3q+1 (C)**, avec dual des tangentes.

  Corollaire : aucun tel ensemble dans PG(2,p) pour p ∈ {5, 7, 11, 13, 19}. Les trois verdicts sont favorables : logique, calcul, et nouveauté non trouvée. B(a) est connu et B(b) l'est probablement (Korchmáros 1980) ; A, C et D sont de nouveauté inconnue.

  Impact sur #1159 : **indirect seulement**. Le résultat ferme, pour de petits p, la voie « objet exact rigide » vers c borné, mais il ne prouve rien sur c(PG(2,p)).
- **Aucun des deux ne fait avancer #1159 de façon décisive.** W6-014 est le plus publiable (note courte sur les (0,1,4)-ensembles), après vérification de Korchmáros 1980 et de l'école italienne.

---

## Verdict key

The three verdicts for each lead are, in order: **logic** (proof audit), **compute** (independent recomputation), **novelty** (literature check). A result is **SOLID** only if logic = holds and compute = holds.

---

## Lead 1: W6-arith

**Outcome kind:** obstruction (with one theorem, Theorem B).

**Statement (as submitted, condensed).**

- **(A) Computation at q = 13.** S is a cap-4 blocking set and D = t2 + t3. The model has several layers:
  - P: integer point profiles, all first and second moments, and the mod-3 pencil identities;
  - L: line profiles;
  - T: triangle counts;
  - m: minimality;
  - B: the Jamison / Blokhuis–Brouwer tangent bound.

  The full model has integer solutions for every s ∈ [22, 34]. Sizes s = 20, 21, 35, 36, 37 are already infeasible at the P level; HiGHS and CP-SAT agree on all 21 (s, t3) cases. The centre-window sizes s = 28 and 29 survive with D = 40, the maximum allowed by D ≤ 3q + 9/8.
- **(B) Theorem.** Let q = 3r + 1 with r ≥ 4, s = 2q + 3 and k = (3r² − 3r − 4)/2. Take line types t = (6r² − 3r − 2, 9r + 4, 0, 3r² + 3r + 1), so that D = 3q + 1.
  - Points of S:
    - 4r + 1 points with profile (r−2, 4, 0, 2r);
    - 2r + 4 points with profile (r, 1, 0, 2r+1).
  - Points off S:
    - r + 2 + k points with profile (2r−3, 6, 0, r−1);
    - r(6r + 5) points with profile (2r−1, 3, 0, r);
    - k points with profile (2r+1, 0, 0, r+1).

  This data satisfies every pencil, mod-3, first-moment and second-moment identity, and minimality. Hence the integer point-profile system can never prove c(PG(2,p)) ≥ 5 for a prime p ≡ 1 (mod 3) with p ≥ 13.
- **(C) Evidence.** Centre-window P-witnesses exist for all primes q ≤ 61 that were tested. Full-layer witnesses exist for q = 17 and 19.

**Verdicts.**

- **Logic: flawed.**
  - Theorem B and the P-level window both hold.
  - Layer L ties the line-profile variables to the point profiles only through aggregate sums. It never imposes the local identity b_j(L) = Σ_{Y ∈ L∩S} (a_j(Y) − δ_ij).
  - The q = 13, s = 29 witness uses 4-lines with profile (4, 22, 0, 26). I confirmed that this tuple is in witness_q13_PLTmB.json. Its S-point profiles only allow b2 ∈ {4, …, 16} on a 4-line.
  - So the L and T claims, and the claim that "no counting argument of degree ≤ 3 proves c(PG(2,13)) ≥ 5", are unsupported.
  - Minor point: the mod-3 lemma excludes (1,4)-sets for every q with 3 ∤ q, so q ≡ 1 (mod 3) is only a sub-case of that regime.
- **Compute: flawed** (strict mismatch rule).
  - Everything was recomputed independently: the window, the P-scan ([22, 34] with the same t3 lists), the 21 infeasible endpoint cases, Theorem B (39 symbolic checks), and the Klein 21-point set at q = 11.
  - One mismatch: the claim "min D = 19 at s = 22 and s = 34" is wrong. D(s) = −(s² − 57s + 732)/2 gives D(34) = 25. I re-checked this: D(22) = 19 and D(34) = 25.
  - The verifier also found that the LP relaxation already gives [22, 34]. The trimming therefore comes from the profiles being integer vectors, not from integrality of the counts.
- **Novelty: holds.**
  - Theorem B was re-verified for r = 4..39.
  - No integer counting-witness family for cap-4 blocking sets was found in the dossier, in PRIOR_ART.md, or on the web.
  - The result sharpens dossier obstruction O6. It is a modest, elementary observation.
  - Not checked: MathSciNet and Hirschfeld.

**Status: NOT SOLID as submitted.** Logic and compute both flagged the submission as flawed.

**Salvageable SOLID sub-result.** This part was verified by all three reviewers and is not affected by either flaw:

> At q = 13, the integer point-profile system (pencil, mod-3, first and second moments) is feasible exactly for s ∈ [22, 34]. For every q = 3r+1 with r ≥ 4, the explicit family of Theorem B is an integer solution of that system with s = 2q+3 and D = 3q+1, satisfying minimality.

Novelty: not found in the sources searched.

**Honest assessment.**

- *Does it advance #1159?* Only negatively and modestly. It confirms that point-level counting, even with integrality and mod 3, cannot reach c ≥ 5 on primes p ≡ 1 (mod 3). The stronger claim that degree-3 counting fails is open until the L layer is made incidence-consistent.
- *Publishable?* Not on its own. It could be a remark or lemma in a paper about counting barriers for cap-4 blocking sets.
- *Next steps.*
  1. Make the L layer local: record, for each line type, the multiset of S-point profiles on the line. Then rerun L and T at q = 13 for s = 28 and 29. The verifier found a consistent composition at s = 29 by hand (m1 = 19, m2 = 9, m3 = 33), so the obstruction may well survive.
  2. Fix the D(34) statement.
  3. Give the SAT campaign the centre cases at q = 13, starting with type (1,2,4) sets of size 29.
  4. Find a family for q ≡ 2 (mod 3) with t3 = 1.
  5. Do not dispatch the GHA bundle until step 1 is done, because the current L and T layers would only reproduce the relaxation.

---

## Lead 2: W6-014

**Outcome kind:** partial theorem.

**Statement (condensed).**

S is a (0,1,4)-set with at least 2 blocks in a plane of order q. Equivalently, S is a line-embedded S(2,4,v).

- **Theorem A** (any plane of order q).
  - v ≡ 1, 4 (mod 12) and 13 ≤ v ≤ 3q + 4.
  - Φ(v) = v² − (4q+5)v + 4N = 4·t0 ≥ 0.
  - Every external point X satisfies z_X = q + 1 − v + 3a_X ≡ q (mod 3). So if 3 ∤ q, the complement of S is exactly the union of the 0-lines.
  - Box, mean and second-moment inequalities hold on the a_X.
  - Consequences:
    - no such set in any plane of order 5, 7 or 11;
    - order 13: only v ∈ {13, 40} survive;
    - order 17: v ∈ {13, 16, 52};
    - order 19: v ∈ {13, 16};
    - order 23: v ∈ {13, 16, 25, 28}.
- **Theorem B** (Desarguesian, any field K).
  - (a) v = 13 forces char K = 3. This is known; a short proof is included.
  - (b) v = 16 (AG(2,4)) forces char K = 2. This is certified by a Gröbner basis over ℤ: the realization ideal contains 2, and it is the unit ideal over ℚ.
- **Theorem C** (v = 3q + 1, q ≡ 1 (mod 4), q > 9, any plane). The second-moment inequality is tight at k = 3(q−1)/4. This forces:
  - an H/L split of the external points, with |H| = q(q−9)/4 = t0;
  - every block contains (q−9)/4 points of H, every 0-line (q+3)/4, every tangent none;
  - the tangent lines form a dual (0,1,4)-set of size 3q + 1;
  - the 0-lines form a dual set of type (0, (q−9)/4, (q+3)/4).

  At q = 13 the 0-lines form a dual (0,1,4)-set of size 13, which Theorem B(a) excludes.
- **Corollary D.** PG(2,p) contains no (0,1,4)-set with at least 2 blocks for p ∈ {5, 7, 11, 13, 19}.
- **Cross-check.** CaDiCaL runs with LRAT certificates (15 verified) give UNSAT for p = 11 (v = 13, 16, 25) and p = 13 (v = 13, 16, and v = 40 using Theorem C's structure).
- **Open.** The conjecture itself. The smallest open Desarguesian cases are p = 17 (only v = 52) and p = 23 (v = 25, 28).

**Verdicts.**

- **Logic: holds.**
  - The proofs of A, B(a), B(b) and C were checked line by line.
  - window.py was re-run, and Singular was re-run (G = ⟨1⟩ over ℚ; G[1] = 2 over ℤ).
  - The normalization and the Rabinowitsch inequations are valid.
  - Theorem C's symbolic identities hold, and the reduction to B(a) at q = 13 is sound (PG(2,13) is self-dual).
- **Compute: holds.**
  - An independent window checker reproduces every survivor list.
  - It accepts all known (0,1,4)-sets: q = 3 (v = 13), q = 4 (v = 16), q = 9 (v = 13 and the Hermitian unital, v = 28), q = 16 (v = 16) and q = 27 (v = 13). So the counting does not wrongly exclude anything real.
  - Theorem C was re-verified in sympy. The Singular runs were reproduced, including GF(2) (proper ideal) and GF(3) (unit ideal).
  - The SAT certificates were not re-run; the Corollary does not depend on them.
- **Novelty: holds** (not found, not confirmed new).
  - B(a) is known (math/0308288).
  - B(b) very probably overlaps Korchmáros, "n²-sets of type (0,1,n)", J. Geom. 15 (1980). That paper was not accessible here.
  - Theorem A uses the classical standard-equations method (Hirschfeld, Ch. 12).
  - The endpoint v = 3q + 4 is a classical maximal arc.
  - The specific exclusions in A and D, the structure theorem C, and the z ≡ q (mod 3) covering remark were not found.
  - Not checked: zbMATH, MathSciNet, and the Italian-school literature (Tallini Scafati, Napolitano, Rajola).

**Status: SOLID** (logic = holds, compute = holds). Novelty by part:

| Part | Novelty |
|---|---|
| B(a) | known |
| B(b) | likely known (Korchmáros 1980) |
| A (specific exclusions), C, D | unknown — not found in the searches |

**Honest assessment.**

- *Does it advance #1159?* Not directly. Exact (0,1,4)-sets near the window edge with t0 = O(√p) were the most natural rigid "yes" route: they would give β4 ≤ p^{2−a} and hence a bounded c via the reported T5. Note that T5 was not verified in this wave. This result rules that route out for p ≤ 13 and p = 19. A "no" answer would need a *stability* version that also excludes sets with few 2-lines and 3-lines, and exact non-existence does not give that.

  The methodological value is real: it shows which non-counting inputs bite.
  - Integrality of a_X yields the mod-3 covering.
  - Tight moments force rigid structure.
  - Characteristic-specific realizability is exactly what W6-arith found missing from pure counting.
- *Publishable?* Plausibly, as a short note on (0,1,4)-sets / embedded S(2,4,v) in small planes, centred on Theorem C and Corollary D. First:
  1. read Korchmáros 1980 and Bichara–Korchmáros 1980;
  2. search the Italian two-character-set literature;
  3. ideally settle p = 17 (v = 52 = 3q + 1).
- *Next steps.*
  1. p = 17, v = 52: renormalize the structured SAT at an H-point, or classify 34-point sets of type (0,2,5) in PG(2,17).
  2. p = 23, v = 25: run Gröbner bases on the 18 S(2,4,25) designs; also handle v = 28.
  3. Try a Rédei-polynomial argument for v = 3q + 1. The polynomial is a perfect 4th power in the H-directions.
  4. Feed the near-tight a_X structure into the supersat4 stability framework, which is the only route by which this touches #1159.

---

## Bottom line

| Lead | Kind | Logic | Compute | Novelty | Status |
|---|---|---|---|---|---|
| W6-arith | obstruction | flawed (L-layer aggregate-only; overclaims) | flawed (D(34) = 25, not 19) | holds (not found; modest) | NOT SOLID; sub-result (Thm B + P-window [22,34] at q = 13) solid if restated |
| W6-014 | partial theorem | holds | holds | holds (B(a) known, B(b) likely known; A/C/D unknown) | SOLID |

Neither lead resolves #1159 or changes the expected answer ("no" on primes). W6-014 is a clean, probably publishable side result once the literature check is finished. W6-arith shows that the remaining work must use non-counting input: configurations, field arithmetic, or SAT.

Evidence directories:
- ./W6-arith/
- ./W6-014/
- ./ref_W6-arith_1/
- ./ref_W6-arith_2/
- ./ref_W6-014_0/
- ./ref_W6-014_1/
