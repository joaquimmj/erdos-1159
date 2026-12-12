# Memo, wave 9: W9-construct and W9-triangle (Erdős #1159)

## Résumé (français)

- **W9-construct** (direction OUI : construction uniforme par orbites de groupe) : **NON SOLIDE**.
  - Verdicts : logique = *flawed*, calcul = *flawed*, nouveauté = *holds* (avec réserves).
  - Ce qui tient :
    - les lemmes L1–L4, corrects mais routiniers ;
    - L5, correct mais déjà connu en substance (Szőnyi 1992, Ughi 1988, Asgarli–Ghioca–Yip 2025) ;
    - le lemme de hauteur ;
    - un nouveau témoin vérifié deux fois, c(PG(2,197)) ≤ 7 (787 points).
  - Ce qui ne tient pas :
    - la table « exacte » C2 des cosets de Singer est **fausse** à p = 37, 53 et 61. Les propres témoins du lead donnent des caps plus petits ; les « U » sont des timeouts CP-SAT, pas des preuves ;
    - la liste des « familles survivantes » n'est pas exhaustive : le C_p unipotent régulier est oublié ;
    - C3 n'est pas exact : seuls les r avec gcd ≤ 2 ont été testés.
  - La conjecture (cap → ∞ au rythme aléatoire) n'est qu'une **heuristique faible**.
  - Ce lead ne fait pas avancer #1159 de façon décisive. Il n'est pas publiable seul.
  - Avant de citer c(197) ≤ 7, 149 ≤ 7 ou 173 ≤ 7 comme nouveaux, il faut vérifier la table d'Illés–Pisinger.
- **W9-triangle** : **SOLIDE**.
  - Verdicts : logique = *holds*, calcul = *holds*, nouveauté = *holds*, au sens « non trouvé dans les sources consultées ».
  - Théorème A : les équations standard *par droite* (classiques, Hirschfeld) tuent le témoin drapeau q = 11, s = 19 par une obstruction de parité (2n = 17). La preuve vaut dans **tout** plan projectif d'ordre 11.
  - Proposition B : un espace linéaire typé réalise les données internes de S. Aucun invariant « triangle » interne à S ne peut donc exclure ce témoin.
  - Cela corrige le mémo de la vague 8 : la phrase « le comptage est strictement plus faible que la géométrie » était fausse pour ce témoin.
  - La portée reste limitée :
    - l'exclusion de tout s = 19 n'est garantie que par solveur (pas de certificat de Farkas) ;
    - pour PG(2,11) le résultat est subsumé par des bornes connues ;
    - aucun plan non desarguesien d'ordre 11 n'est connu ;
    - la couche ne ferme ni q = 11, s = 20, ni q = 13.
  - Ce n'est pas une route vers c(PG(2,p)) ≥ 5. Publiable au plus comme section ou remarque d'une note sur les barrières.

---

## Lead 1: W9-construct (wave 9, YES direction)

**Outcome kind:** partial-theorem, mostly negative evidence plus routine barrier lemmas.

**Statement.** The lead looked for a uniform bounded-cap family of blocking sets in PG(2,p) built from group orbits, and found none.
- **C1.** It analysed 15 witnesses of cap 5–6 for p ≤ 79. Each is one of two kinds:
  - a SAT-chosen union of orbits of a bounded group (order 7–168);
  - a single coset of an index-21 Singer subgroup, at p = 67 and 79.
- **C2.** The Singer-coset family, solved with CP-SAT, claimed exact over m ≤ 1500.
- **C3.** A new split-torus family K_r = {diag(a, a^r, 1)}. Its best caps climb from 6 to 7 to 8 over p ≤ 227. This gives a new witness, c(PG(2,197)) ≤ 7.
- **C4.** A random-histogram baseline that matches K_r.
- **Lemmas:**
  - L1: fixed line;
  - L2: split torus, cap ≥ |K_i| and b ≤ C, with the Jacobi-sum transform;
  - L3: (2,1)-torus, cap ≥ √d;
  - L4: elation, cap ≥ p;
  - L5: Weil, effective A01 for parabolas, cap ≥ (1/2 − o(1)) log₂ p;
  - a height lemma.
- **Obstruction (O).** Bounded caps would need phase information on Gauss or Jacobi sums of unbounded order. That information exists only in bounded-index cases.
- **Conjecture.** In these families the minimal cap tends to infinity, at roughly log p / log log p.

**Verdicts**

| Axis | Verdict | Key reason |
|---|---|---|
| logic | **flawed** | L1–L5 and the height lemma check line by line. The overclaims are the problem: "only Singer and K_r subgroups survive" is false, because the regular-unipotent C_p (3×3 Jordan block) has no elation and escapes L1 and L4. Diagonal subgroups diag(a^s, a^t, 1) with both gcds > 1 are also omitted. C3 is called "exact over all K_r", but torus_scan.py skips every r with gcd(r, p−1) > 2 or gcd(r−1, p−1) > 2, while L2 only forces gcd ≤ 7. "A01 kills them" leans on a dossier idea, not a theorem. |
| compute | **flawed** | The witnesses, stabilisers, index arithmetic and the p = 197 witness were all independently confirmed (numpy line counts and src/verify.py). **But C2 is false as stated.** The lead's own p = 37 witness (cap 5, stabiliser C7⋊C3) is a union of index-201 Singer cosets. The referee built an explicit T ⊂ Z_201 with loads in [1, 5], yet the log marks m = 201 at C = 5 as "U" and reports a best cap of 6. The same holds at p = 53 (T ⊂ Z_409 gives cap 6, against 7 reported) and at p = 61 (cap 6 from the C13 witness, against 7). Reruns at 150 s still return UNKNOWN. The "U" entries are timeouts, so all "no cap ≤ 7" claims in C2 and C3 are unreliable. C4 rests on 8 draws against 7 classes, which is anecdotal. |
| novelty | **holds** (caveated) | The K_r family, L2, L3, the height lemma, (O) and c(197) ≤ 7 were not found in the sources searched. **L5 is known in substance**: Szőnyi, Combinatorica 12 (1992), needs c·log q conics of a pencil; Ughi, Geom. Dedicata 26 (1988); Asgarli–Ghioca–Yip, arXiv:2510.15332, Thm 1.2, uses the same Weil plus skew-line method. L5 should be cited, not claimed. L1 and L4 are folklore. The Singer reduction and the Gauss-sum idea are already in the dossier (A16, C06). c(PG(2,197)) ≤ 7 and ≤ 7 at p = 149, 173 are **unchecked** against Illés–Pisinger, J. Heuristics 7 (2001), whose table covers q ≤ 607 and could not be read. |

**SOLID?** **No**, because logic and compute are both flawed.

**Salvageable sub-results (individually verified):**
- **L1–L4** are correct, routine and folklore-level. Repairs: L2's b ≤ C for K_r does not even need 3C < p+1; and |J(ψ, ψ^{−r})| = √p fails when ψ^r or ψ^{r−1} is trivial.
- **L5** is correct, including the error-term arithmetic, but it is a known result with a sharpened constant at best.
- **Height lemma** is correct. Its Dirichlet bound ≤ √(p−1) holds up to rounding.
- **c(PG(2,197)) ≤ 7** is a valid, twice re-verified witness:
  - file: ./W9-construct/twit/torus_p197_r19_C7.txt;
  - 787 points, min 1, max 7;
  - novelty unknown.

**Honest assessment**
- **Does it advance #1159?** Only marginally. The lead is useful as a map of which natural group-orbit constructions fail, and why: bounded groups give no rule, bounded-index Singer cosets give cap ≥ (p+1)/m, and L3/L4 remove (2,1)-tori and elation groups. It proves nothing about c(PG(2,p)) → ∞ even for the K_r family. Its main numerical evidence for "caps creep upward" is contaminated by CP-SAT timeouts that were read as UNSAT. Specifically, C2's best-cap list is demonstrably too high at three primes. So the "climbs like random" story is weaker than presented, though not refuted.
- **Publishable?** No, not alone. After repair, L1–L4, the K_r load identity with the Jacobi-sum transform, the height lemma and (O) could go into a "barriers for group-orbit constructions" section, with L5 attributed to Szőnyi and AGY.
- **Next steps (priority order):**
  1. Fix C2. Seed CP-SAT with the known witnesses' T, mark every "U" as unknown, and rerun the Singer scan with hints and longer limits. Report only certified UNSAT, or none.
  2. Restate the survivor list as non-exhaustive. Ideally prove an L5-type log bound for the unipotent C_p, which should follow from additive characters plus Weil.
  3. Extend the K_r scan to gcd(r, p−1) and gcd(r−1, p−1) ≤ 7. Run a proper statistical comparison with the random model: many draws per p, and no reading of timeouts as failures.
  4. Check the Illés–Pisinger table for p = 149, 173, 197 before claiming anything about those values.
  5. Extract the witnesses from GH run 48454282389 when it finishes.

---

## Lead 2: W9-triangle

**Outcome kind:** partial-theorem. It contains one rigorous theorem (A), one certified negative proposition (B), and solver-only evidence (C).

**Statement.**
- **Per-line identity.** Every projective plane satisfies Σ_{X∈L} (b_j(X) − [|L∩S| = j]) = t_j − [|L∩S| = j] for each line L and each j.
- **Theorem A.** No projective plane of order 11, Desarguesian or not, contains a 19-set with 1 ≤ |ℓ∩S| ≤ 4 on every line that has the wave-8 flag-witness profile: A = (4,3,0,5)×6, B = (5,1,1,5)×12, C = (6,0,0,6)×1, t = (90,15,4,24).
  - The proof first shows that the off-point distribution is forced: z(5,7,0,0) = 3, z(8,2,1,1) = 24, z(9,0,2,1) = 6, z(9,1,0,2) = 81.
  - The per-line equations on tangents at A- and B-points then exclude profile-(5,7,0,0) points. The B-tangent case dies on parity, 2n = 17.
  - So a (5,7,0,0) point would need all 5 of its tangents to touch S at the single C-point, which is impossible.
- **Proposition B.** A linear space on 19 typed points (43 blocks) realises exactly the witness's S-internal data. No necessary condition that depends only on how the lines restrict to S can exclude it, and that includes triangle counts. The same holds for family (a) at r = 4.
- **Computational C.** Two solvers, CP-SAT and HiGHS (the latter even on the LP relaxation), find flag + per-line infeasible at q = 11 for s = 18 and s = 19, for all t3. At s = 20 the values t3 ∈ {5, 14, 17, 20} survive. At q = 13 the layer is weak.

**Verdicts**

| Axis | Verdict | Key reason |
|---|---|---|
| logic | **holds** | Checked line by line. The z-system was rebuilt independently in sympy: rank 6, same general solution, unique nonnegative z. Both tangent cases and the final contradiction are valid. Minimality is not even needed once the profiles are given. ls_witness.json was verified: all 171 pairs covered exactly once, compositions and degrees correct. Result C is honestly labelled solver-only. |
| compute | **holds** | Every number was recomputed and matched. CP-SAT was rerun: INFEASIBLE at (19,4), (19,7) and (18,4), while (19,4) **without** the per-line rows is OPTIMAL. This confirms that summing the U2 rows was the leak. The Klein 21-set sanity check is feasible, so the model is not over-constrained. Minor wording issue: "any S-internal invariant takes the same value" is too strong. The correct claim is that no condition on linear spaces alone excludes these composition data. The q = 7, s = 20 and q = 13 runs were not rerun; they are labelled as evidence. |
| novelty | **holds** (as "not found in sources searched") | The per-line identity is classical: the dual of the standard equations (Hirschfeld; k-arc counting in PJM 1974). A plane-independent exclusion of this profile, or of cap-4 minimal 18- and 19-sets in order-11 planes, was not found. This search covered PRIOR_ART, the dossier, Cook DM 2013, Dover arXiv:2305.04907 and Ball's survey. For PG(2,11) itself the conclusion is subsumed: s ≥ 18 follows from Blokhuis's 3(p+1)/2 bound, and the repo already has minimum 21 via DRAT. No non-Desarguesian plane of order 11 is known. |

**SOLID?** **Yes, for Theorem A and Proposition B** (logic = holds, compute = holds). Result C is **not** solid: it is solver-only, and no exact Farkas certificate has been extracted.
- Novelty: unknown or unchecked in the strict sense; not found in the sources searched.
- Scope caveat: Theorem A excludes **only the given profile x**. Extending it to all of s = 19 rests on either the wave-8 solver claim that x is unique, or Result C. Both are uncertified.

**Honest assessment**
- **Does it advance #1159?** Methodologically yes, substantively little.
  - It corrects a wrong conclusion of wave 8: this q = 11 witness does not separate counting from geometry, because the full per-line standard equations already kill it.
  - It shows rigorously, via Proposition B, that S-internal triangle invariants are useless against such witnesses. Any useful non-local invariant must couple S with off-points and tangents.
  - It is not a route to c(PG(2,p)) ≥ 5 or to a no-answer for primes. The layer's power is small-q integrality: it leaves q = 11, s = 20 open, most q = 13 witnesses survive, and the infinite families (a) and (1,3,4) were already satisfiable by the histogram + pair model. The counting barrier from O6/W8-flag stands.
- **Publishable?** Not as a stand-alone paper. "Plane-independent nonexistence of minimal cap-4 blocking 18- and 19-sets in planes of order 11" would become a reasonable short note or lemma only if:
  - the Farkas certificate is extracted and checked;
  - the claim is combined with other plane-independent small-order results.
  Its interest is limited because no other plane of order 11 is known.
- **Next steps:**
  1. Extract the exact Farkas certificate of the LP relaxation at q = 11, s = 18 and s = 19. HiGHS already reports it LP-infeasible. Verify it with Fractions; this makes Result C a theorem.
  2. Add the per-line rows to the repo's level-2 verifier and to the q = 13/17/19 SAT side constraints. They are cheap, plane-independent and certified.
  3. Test S + tangent coupling layers, such as the partial-parallel-class model, on the surviving q = 11, s = 20, t3 = 5 solution: ./W9-triangle/sol_q11_s20_t5_p1.json.
  4. Fix the Proposition B wording.

---

## Bottom line for #1159
- Neither lead changes the status of #1159.
- **W9-triangle** is a small, rigorous, correctly scoped result that removes a false "counting barrier" claim from wave 8. It is SOLID; novelty is not found in the sources searched.
- **W9-construct** is not solid as written. Its computational backbone (C2) contains provably wrong "exact" values from CP-SAT timeouts read as failures, and its classification of the surviving families is incomplete.
- Its concrete gains are a verified c(PG(2,197)) ≤ 7, whose novelty must be checked against Illés–Pisinger, and a set of routine barrier lemmas. The strongest of those lemmas (L5) is already in the literature.
- The YES-direction remains without any uniform candidate. The NO-direction evidence from it is weaker than stated.
