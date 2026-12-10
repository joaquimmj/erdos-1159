# Memo, wave 10: W10-status, W10-polymult, W10-q17 (2026-12-10)

## Résumé (français)

- **Aucune des trois pistes ne fait avancer #1159.** Le problème reste ouvert. Les trois pistes donnent un audit, une obstruction de méthode et un point de donnée à q = 17/19.
- **W10-status (audit état/nouveauté).**
  - Vérifications : logique = *flawed* (erreur d'étiquette), calcul = holds, nouveauté = holds. Ce n'est pas SOLIDE tel quel, mais la correction est triviale.
  - #1159 est toujours ouvert. Il n'y a pas d'activité publique notable : un seul commentaire sur le forum, Hunter, 01/02/2026.
  - **Préemption découverte.** Le résultat interne « réponse à AGY Q5.4 (cas pgcd = 1), Θ_d(log q) » a déjà été publié le 2026-11-26. On le trouve dans 1337isnot1337/solved-conjectures (PR 833, preuve Lean, relecture passée), et son extension effective d'AGY Thm 1.3 dans REFLEXIVE.md. Heinz1729/monomial-blocking-curves contient le même résultat.
  - **Correction vérifiée.** Ce résultat est la piste **C01** du mémo wave 1, pas B05 (vérifié : memo.md, l. 94–123). B05 (Théorème A, nibble) n'est pas touché.
  - Les témoins de borne supérieure p = 23..197 sont tous revérifiés. Ceux pour 149 et 173 (cap 7) ont été régénérés.
  - La nouveauté des valeurs à p ≥ 31 reste inconnue tant que la table Illés–Pisinger 2001 n'a pas été lue.
- **W10-polymult (obstruction).**
  - Vérifications : logique = holds, calcul = holds, nouveauté = holds (inconnue, plutôt nouvelle). **SOLIDE** (en tant qu'obstruction).
  - Théorème A : la méthode des multiplicités par annulation sur les droites, avec des poids à deux valeurs S-mesurables, n'est autre que l'inégalité de Cantelli sur les équations standard, à une bande O(1) près.
  - Le côté mod p / p-adique est vide (Prop. D).
  - Conclusion : ce n'est pas un levier pour le « NON » aux premiers. Les variantes itérées, les poids non linéaires et les méthodes de Rédei ne sont pas couverts.
- **W10-q17 (théorème partiel, assisté par ordinateur).**
  - Vérifications : logique = holds, calcul = holds, nouveauté = holds. **SOLIDE** (A) ; (B) et (C) sont des évidences.
  - (A) Tout ensemble bloquant cap 4 de PG(2,17) ou PG(2,19) a un stabilisateur d'ordre ≤ 3. Les nouvelles instances, 6 + 18 S3 et 426 C3×C3, sont vérifiées par DRAT. Ce résultat est conditionnel aux exécutions DRAT antérieures du dépôt et à gsat.py.
  - (B) La couche de comptage avec réalisabilité par droite ne réduit pas les fenêtres [30,43] et [34,47].
  - (C) Une décision exhaustive de c(PG(2,17)) coûterait environ 1e10 CPU-h. C'est hors de portée.
- **Publiable ?** Rien seul. Le Théorème A de polymult pourrait faire une remarque « limites de la méthode ». (A) de q17 pourrait faire une ligne dans un article de données.
- **Actions.**
  - Corriger B05 → C01 et citer solved-conjectures/Heinz dans PRIOR_ART.
  - Obtenir Illés–Pisinger 2001 et Gács–Szőnyi 2008.
  - Fermer les 6 classes d'ordre 2 et 3 (job compute/sym1719, avec l'accord de l'utilisateur).
  - Ne pas lancer de recherche exhaustive à q = 17.

---

## Summary table

| Lead | Kind | Logic | Compute | Novelty | SOLID? | Novelty status |
|---|---|---|---|---|---|---|
| W10-status | computational-result / audit | **flawed** (mislabel B05 for C01; missing "q large" qualifier) | holds | holds | **No, as written** (fixable by relabelling) | n/a (audit). The C01 Q5.4 result is **pre-empted (known)**. Upper-bound values at p ≥ 31 are "not found in sources read". |
| W10-polymult | obstruction | holds | holds | holds | **Yes** (as an obstruction; scope limited) | Theorem A / Cantelli equivalence / Prop. C: unknown, possibly new. Prop. D(i): folklore. D(ii)/(iii): elementary, overlaps internal A11(B). |
| W10-q17 | partial-theorem (computer-assisted) | holds | holds | holds | **Yes for (A)**; (B) is evidence (solver-only infeasibility), (C) is an estimate | (A): new in-house, not found in literature. (B)/(C): in-house. |

Rule applied: SOLID iff logic = holds and compute = holds.

---

## 1. W10-status: same-day status and novelty audit

**Outcome kind.** Computational result / literature audit. Nothing was posted or committed.

**Statement (corrected).**
1. **Status of #1159.** As of 2026-12-10, #1159 is open in every source reached:
   - erdosproblems.com: "Proof claims (0)"; the forum has one comment (Z. Hunter, 01 Feb 2026, pointing to Green's problem 68);
   - teorth problems.yaml: open;
   - formal-conjectures: `sorry`.
   No 2024–2026 source gives a universal o(log q) upper bound, or an ω(1) lower bound for any infinite family.
2. **Pre-emption.** The repo's "answer to AGY Question 5.4 in the gcd(d, q−1) = 1 case, m(q,d) = Θ_d(log q)" was published on 2026-11-26, with Lean and an internal review:
   - 1337isnot1337/solved-conjectures, results/asgarli-ghioca-yip-blocking-pencil (PR 833, issue 826);
   - also Heinz1729/monomial-blocking-curves.
   Its planned extension, "effective AGY Thm 1.3 for unions of geometrically irreducible curves of degree in [2,d]", is pre-empted by REFLEXIVE.md in the same repository. That result needs q sufficiently large in terms of d and Entin-type hypotheses, e.g. char > d.
   - **Correction (logic verifier, confirmed here by grep).** In notes/research/2026-12-09_wave1_B01_B05_C01/memo.md this result is lead **C01** (lines 94–123), not B05. B05 is the nibble/Alon random-subfamily obstruction (Theorem A, "e is optimal for generic methods"), and nothing in this audit pre-empts it. Every "B05" in the W10-status write-up, including next_step 3, must read **C01**.
3. **Upper-bound witnesses.**
   - All witnesses for p ∈ {23, 29, 31, 37, 43, 47, 53, 61, 67, 79, 197} pass two independent all-lines checkers.
   - The p = 149 and p = 173 cap-7 witnesses, which existed only as log lines, were regenerated: 595 and 691 points. Each is a union of 4 orbits of a torus K_r plus the 3 triangle vertices.
   - Literature novelty for p ≥ 31 is unknown, because the Illés–Pisinger 2001 table (q up to about 600) could not be read.
4. **Side findings.**
   - AGY state the Abbott–Liu lower constant c > 2/log 2 for **all odd q**. The dossier says "q = p^k, k odd". This discrepancy needs checking against the primary source.
   - The Illés–Pisinger range in PRIOR_ART is probably q ≤ 599, not 607. This comes from the "360,000 variables" figure in their abstract and is unconfirmed.

**Verdicts.**
- *Logic: flawed.* The substance is correct, but the pre-empted item is mislabelled (B05 instead of C01), and the main action item would downgrade the wrong result. The REFLEXIVE.md summary also omits "q sufficiently large in d".
- *Compute: holds.* An independent checker built the line lists by brute force for p ≤ 80. All 14 table rows match, and so do the q = 11/13/17/19 sets. Arithmetic checks: 607²+607+1 = 369057 and 599²+599+1 = 359401.
- *Novelty: holds.* erdosproblems.com/1159 was re-fetched and is still open. The solved-conjectures README confirms the gcd = 1 pencil result. The labelling caveats are honest.

**Assessment.**
- *Does it advance #1159?* No. It is hygiene: it prevents a false novelty claim. The most important output is that the C01 "most publication-ready item" from wave 1 is **already public**. At most C01's explicit constants (lower bound about 0.157 ln q for d = 3; upper bound 2/ln(1/D_d)) could remain, and only after comparison with PROOF.md there.
- *Publishable?* No (audit).
- *Is it SOLID?* Not as written. Once relabelled B05 → C01, with the q-large qualifier added, the content is sound.
- *Next steps.*
  1. Relabel B05 → C01 throughout. Propose (not commit) PRIOR_ART.md additions: solved-conjectures PR 833 and REFLEXIVE.md, and Heinz1729/monomial-blocking-curves. Downgrade the novelty of C01 to "constants only, pending comparison".
  2. Ask the user for access to the following, or for PDFs:
     - Illés–Pisinger, J. Heuristics 7 (2001), doi 10.1023/A:1026517829321;
     - Gács–Szőnyi, DCC 47 (2008), possible prior art for the e_K/amplification items;
     - ESS 1983 (renyi.hu);
     - Abbott–Liu, to settle the odd-q question.
  3. Save the 149/173 witnesses into the repo (user approval needed).
  4. Check the B20 Theorem A orbit identification against Kestenband 1981, Ebert 1985 and Fisher–Hirschfeld–Thas 1986 before claiming anything.

---

## 2. W10-polymult: limits of the polynomial method with multiplicities

**Outcome kind.** Obstruction. No contradiction and no growing lower bound was found.

**Statement.**
- **Theorem A (proved).**
  - *Setup.* Take a projective plane of order q, with N = q²+q+1 and |S| = s. Let n_L = |L∩S| satisfy n_L ≤ C, and let C² ≤ s ≤ N − (q+2)²/2. Take two-valued weights μ = b + c·1_S, with integers b ≥ 0 and b + c ≥ 0. Line weights are V_L = b(q+1) + c·n_L, and 𝓛 = {L : V_L ≥ D}.
  - *The refutation scheme in PG(2,q).* Suppose D(D+1) > R = Σμ_P(μ_P+1) and |𝓛| ≥ D. Then a form of degree D−1 that vanishes to order μ must contain every line of 𝓛, so it is zero, and S is refuted.
  - *Conclusion.* The scheme succeeds only if 𝓛 is a threshold family {n_L ≥ k} (or {n_L ≤ k}) with r = |k − β'| > 0, and
    X − 1 − q(q+1)/(2X) < D ≤ |𝓛| ≤ X.
    Here X = Nσ²/(σ²+r²) is Cantelli's one-sided bound, β' = s(q+1)/N, and σ² = qs(N−s)/N².
  - *Hypothesis for the degenerate case r ≤ 0:* μ ≤ q pointwise.
  - *Meaning.* The bookkeeping is Cantelli's inequality up to an O(1) band. It can refute only near-two-valued secant distributions.
- **Corollary B (cap 4).**
  - No integer line-type profile that satisfies the standard equations and the defect lemma T1 (t₂+t₃ ≥ q−1) is refuted by any two-valued multiplicity argument.
  - Proved for 11 ≤ q < 400 with 3 ∤ q, using exhaustive smallq_exact.py for q ≤ 31 and corB.py for 25 ≤ q < 400.
  - Only sketched for q ≥ 400.
- **Proposition C (computational).** The DKSS top-degree/directions variant never uses the q − C bound: the multiplicity index J is 0 for every admissible (d, m).
- **Proposition D (proved).**
  - (i) The sets ℓ ∪ K (a line plus a (·, C−1)-arc, e.g. disjoint ellipses) are genuine. They meet every line L ≠ ℓ in 1..C points, and ℓ itself in p+1 ≡ 1 (mod p) points, with sizes covering p+1..(j+1)(p+1). Hence residue-only and size-only arguments cannot refute cap C.
  - (ii) The p-adic relaxation is solvable even at C = 1.
  - (iii) Integrality is the conjunction of two individually trivial local conditions.
- **Not covered.** Nonlinear dual weights and general (multi-class) μ: for these there is only a heuristic.

**Verdicts.**
- *Logic: holds.* The checker went through the proof line by line: σ², the completion of the square, ρ = X/(X+q), the quadratic g(E) and its discriminant (X−q−1)(X+q), the small-root exclusion, the b = 0 and c = 0 cases, and the degenerate-case identity. Points it noted:
  - Corollary B for 32 ≤ q < 400 formally omits the degenerate case with mean μ > q. The checker found this closable by a short case analysis, but it is not written out.
  - The small-q "refutations" note is loosely worded. The relevant hit is q = 7, s = 11, which is below Blokhuis's bound.
  - **Scope.** Theorem A covers single-shot bookkeeping. Iterated line-removal can be strictly stronger. So "the polynomial method with multiplicities is not a new lever" overstates the theorem; the theorem says "two-valued, single-shot, S-measurable multiplicity arguments are Cantelli + O(1)".
- *Compute: holds.*
  - sympy confirms the identities. The checker also found a positive factor q/(X+q) in front of g(E), which does not change the equivalence.
  - On 11 real witness sets the best margin is exactly 0.
  - smallq_exact.py output was reproduced, and corB.py was spot-checked at 10 values of q.
  - The Prop. D(i) constructions were built and verified at p = 7, 11, 13.
  - The standalone degenerate-case check (degen2.py) did not finish, so that sub-case is unverified numerically.
- *Novelty: holds.* No published statement of Theorem A, the Cantelli equivalence, or Prop. C was found. Searches covered PRIOR_ART, the dossier, Ball/Blokhuis notes, the DKSS/multiplicity literature, and arXiv 2409.14213 and 2610.41357. Residual risk: Ball's 2015 book and Kiss–Szőnyi 2019 were not read in full. Prop. D(i) is folklore.

**Assessment.**
- *Does it advance #1159?* Only negatively. It is a precise barrier for one family of polynomial-method attacks on the NO direction (primes). It confirms W8's conclusion that line-local and second-moment information is exhausted, and that a proof must couple positivity/0-1 structure with p-structure non-locally.
- *SOLID?* Yes, as an obstruction for the stated class: two-valued, single-shot, line-vanishing. The broader rhetorical claims are interpretation, not theorem.
- *Publishable?* Not alone. It could be a short "limits of the method" section in the repo paper, if novelty survives a check of Ball's book.
- *Next steps.*
  1. Write out the degenerate case for 32 ≤ q < 400 and Corollary B for q ≥ 400 with explicit constants, if it goes into the paper.
  2. Extend Theorem A to multi-class μ via the identity Σ_L V_L² = qΣμ² + M², turning the heuristic into a theorem.
  3. Test iterated line-removal and nonlinear dual weights against the W8-flag pseudo-profiles. These are the only untested refinements.
  4. Otherwise stop investing in degree/multiplicity bookkeeping and pure mod-p identities.

---

## 3. W10-q17: cap-4 at q = 17, 19 (symmetry, counting, cost)

**Outcome kind.** Partial theorem (computer-assisted), plus evidence.

**Statement.**
- **(A) Theorem (computer-assisted).**
  - *Claim.* For q ∈ {17, 19}, every cap-4 blocking set of PG(2,q) has stabiliser in PGL(3,q) = PΓL(3,q) of order 1, 2 or 3.
  - *Conditional on:*
    - the repo's earlier DRAT-verified runs (prime ≥ 5 classes, composite cyclic classes, C4 and V4 on Actions run 47364859531);
    - correctness of the gsat.py encoding, which was calibrated on Klein's q = 11 set.
  - *New instances:*
    - 6 S3 groups at q = 17;
    - 18 S3 and 426 C3×C3 groups at q = 19.
    All are UNSAT with drat-trim "s VERIFIED".
  - *Group theory:*
    - all V4 are diagonal-conjugate;
    - the 2-part has order ≤ 2;
    - the 3-part excludes C9 and C3×C3;
    - order 6 means C6 or S3.
- **(B) Counting barrier (exactly checked witnesses).** Add per-line realisability to the W8 flag model. The resulting system still has exactly checked integer solutions at:
  - q = 17: s = 30, 31 and 43;
  - q = 19: s = 34 and 47.
  It is LP-infeasible (solver only) at q = 17, s = 29 and 44, and at q = 19, s = 33 and 48. So it reproduces the certified windows [30,43] and [34,47] and cannot shrink them. The dominant case 8-33 has integer pseudo-solutions with t4 ∈ {65, 66}; t4 = 65 is type (1,3,4) with no 2-secants.
- **(C) Cost estimate (evidence).**
  - The repo's exhaustive q = 13 pipeline at q = 17 needs about 2.4·10⁸ items and about 10¹⁰ CPU-h. That is at least 4 orders of magnitude beyond free runners.
  - q = 19 needs about 1.6·10⁹ items.
  - Per-case figures are uncertain by about 10×.

**Verdicts.**
- *Logic: holds.*
  - |PGL(3,q)| prime sets confirmed.
  - The C4 class counts were re-derived.
  - The V4 lemma and the 3-part argument check, including that q = 17 has a cyclic Sylow 3-subgroup.
  - Deduplicating by orbit partition is sound.
  - The S3 non-existence for two of the q = 19 C3 classes was confirmed by an eigenvalue argument.
  - Nit: `indep_check.py wit_*.json` checks only the first file, but all five pass when run individually.
- *Compute: holds.*
  - An independent rational-canonical-form class enumeration matches classes17/19.
  - An independent nullspace recount matches the partner counts: 0/18 at q = 17; 1140 + 654 + 762 → 426 groups and 54 involutions at q = 19.
  - 9 instances were re-solved with matching CNF hashes and "s VERIFIED".
  - An independent pair-moment checker passes all witnesses, with positive controls on the real cap-4 sets.
  - itemcount.py and cost.py figures reproduce.
  - Caveat: the DRAT proofs for the 444 new instances are not archived (only hashes), and only 9 were re-verified.
- *Novelty: holds.* Nothing in the literature bounds the stabiliser of cap-4 blocking sets at q = 17 or 19. The closest work is on different objects with no all-lines-met condition:
  - Braun arXiv:2106.05908 (PG(2,11) and PG(2,13) arcs only);
  - Daskalov–Wassermann and Braun–Kohnert–Wassermann (arcs).
  Novelty is "new in-house; routine extension".

**Assessment.**
- *Does it advance #1159?* Marginally, as a data point. Any cap-4 set at q = 17/19 is nearly asymmetric, so the YES side for these planes cannot come from groups of order ≥ 4. (B) and (C) are practical negatives: c(PG(2,17)) cannot be decided with current tools. Exact data for #1159 stays at q ≤ 13, where c(PG(2,13)) ∈ {4,5}.
- *SOLID?* (A) yes, with the stated conditions. (B) is solid for the feasible endpoints, which are exactly checked; its infeasibility side is solver-only, but the windows themselves are certified elsewhere in the repo. (C) is an estimate.
- *Publishable?* Not alone. It could be a line or table row in a computational section.
- *Next steps.*
  1. Close the 6 remaining order-2 and order-3 classes, either through the prepared repo job compute/sym1719 or through a fixed-point split. The job is **not dispatched**; dispatching it needs the user's explicit approval. Closing them would yield "trivial stabiliser" at q = 17/19.
  2. Do not attempt an exhaustive q = 17 run.
  3. If q = 17 matters, first attempt a counting/hand or targeted-SAT kill of 8-33 (t4 = 65 and t4 = 66) and of 9-36. Then design a stronger normal form before re-estimating.
  4. Optionally run 10-31 or 11-34 (about 1e3–1e4 CPU-h) as a pipeline engineering test only.

---

## Overall bottom line

- Wave 10 produced no progress on the main question.
  - **Positive:** one SOLID new in-house computational theorem (q17 (A)).
  - **Negative:** one SOLID method barrier (polymult Theorem A).
  - **Hygiene:** one audit that catches a significant pre-emption, though it mislabels the lead.
- **The key takeaway:** the wave-1 C01 result (AGY Q5.4, gcd = 1) must not be claimed as novel. It was published on 2026-11-26.
- Open literature dependencies that could change novelty labels:
  - Illés–Pisinger 2001, for the upper-bound values at p ≥ 31;
  - Gács–Szőnyi 2008, for the e_K/amplification items;
  - Ball 2015 book and Kiss–Szőnyi 2019, for polymult Theorem A.

## Key file paths
- /home/user/erdos-1159/notes/research/2026-12-09_wave1_B01_B05_C01/memo.md (C01 at lines 94–123: the pre-empted item)
- ./W10-status/ver/verify.py
- ./W10-status/ver/torus_p149_r3_C7.txt
- ./W10-status/ver/torus_p173_r7_C7.txt
- ./W10-status/dl/sc/results/asgarli-ghioca-yip-blocking-pencil/REFLEXIVE.md
- ./W10-polymult/corB.py
- ./W10-polymult/smallq_exact.py
- ./ref_W10-polymult_1/sym.py
- ./W10-q17/s3c3.py
- ./W10-q17/grp17_res.jsonl
- ./W10-q17/grp19_res.jsonl
- ./W10-q17/indep_check.py
- ./W10-q17/cost.py
