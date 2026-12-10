# Memo: wave 5, leads W5-sdp and W5-medial (Erdős #1159)

Date: 2026-12-10. Verdict order for each lead: [logic, compute, novelty]. A result is SOLID only if logic=holds AND compute=holds.

---

## Résumé (français)

**W5-sdp : obstruction (résultat négatif). Verdicts : logique = flawed, calcul = flawed, nouveauté = holds (rien trouvé). Statut : NON SOLIDE au sens strict. Le cœur certifié est correct.**
- Aucune relaxation SDP construite (Lasserre niveau 2, plus localisateurs d'ordre 1) ne prouve c(PG(2,13)) ≥ 5 : toutes sont réalisables à q = 13.
- Le témoin est explicite : un « pseudo-(1,4)-ensemble », c'est-à-dire les moments d'un système de Steiner S(2,4,s) hypothétique dont les blocs sont sur des droites, avec s racine (irrationnelle) de s² − (4q+5)s + 4(q²+q+1) = 0.
- Certifié en arithmétique exacte dans Q(√(24q+9)) pour q ∈ {7, 11, 13, 17, 19}. Deux relecteurs ont reproduit indépendamment la positivité de la matrice des moments (q = 7, 11 ; q = 13 partiellement).
- Le « théorème pour tout q ≥ 7 » n'est **pas** démontré. λ1 et les blocs χ sont dérivés à la main, et la borne de degré du test de rang 1 est estimée, non calculée. Il faut le rétrograder en conjecture avec certificats.
- Erreur de formule : le dénominateur de λ1 est q³(q²−1), non q⁴(q²−1). Sans effet sur le signe.
- La phrase « à tout niveau abordable » est une surinterprétation : seul le niveau 2 est montré.
- Portée : la piste SDP (D08) est fermée pour q = 13. Toute preuve de c(PG(2,p)) ≥ 5 devra exploiter l'intégralité ou l'arithmétique de p.
- Publiable comme note courte ou section, une fois les trous comblés ou le résultat restreint aux q certifiés.

**W5-medial : théorème partiel / réduction conditionnelle. Verdicts : logique = flawed, calcul = flawed, nouveauté = holds. Statut : NON SOLIDE.**
- Le lemme de médialité « en avant » n'est **pas** démontré : c'est le cœur dur.
- Ce qui est prouvé :
  - le Lemme 1 (médialité ⇒ associativité, Thomsen) ;
  - la Prop C (modèle de groupe à 99 % ⇒ cubique irréductible sur F_p, pour p > 6859, via Chasles/Green–Tao et la classification des 3-réseaux de Korchmáros–Nagy–Pace) ;
  - donc T ⇔ M99, **conditionnellement** au théorème 99 % non publié de Levi [L].
- Le Lemme 2 est **faux tel qu'énoncé**. Contre-exemple exact sur E/F_101 : une classe non triviale x+2E, de taille m = 46, ne contient aucune 3-droite. Correction : ajouter l'hypothèse 3x ∈ κ+H (ou D ≤ Km), déjà présente dans la Conjecture T. Après correction, l'équivalence modulo [L] tient.
- Numérique : les quasi-STS non cubiques ferment les grilles 3×3 au taux aléatoire ≈ 1/m. Il n'y a aucune médialité partielle sur laquelle s'appuyer.
- Portée : diagnostic et réduction, aucun progrès sur #1159 lui-même. Publiable seulement comme section d'un article plus large (stabilité Sylvester–Gallai sur F_p).

**Bilan : aucun résultat SOLIDE dans ce lot.** Deux résultats sont utilisables après corrections :
- l'obstruction SDP certifiée aux q ∈ {7, 11, 13, 17, 19} ;
- la réduction T ⇔ M99 (mod [L]), une fois le Lemme 2 corrigé.

---

## Lead 1: W5-sdp

**Outcome kind:** obstruction (negative answer to "can a symmetry-reduced SDP prove c(PG(2,13)) ≥ 5?").

**Statement (as corrected by review).**
- Let R2 be the level-2 Lasserre relaxation for "S blocks every line, no line has ≥ 5 points of S". It consists of:
  - a PSD moment matrix indexed by sets of size ≤ 2;
  - line-local exactness;
  - y_T = 0 on 5 collinear points;
  - all Sherali–Adams inequalities for |B| ≤ 4.
- R2 is feasible for PG(2,q). The witness is the pseudo-(1,4)-set, i.e. the subset counts of a hypothetical line-embedded S(2,4,s), at s = s±, where s± = (4q+5 ± √(24q+9))/2.
- This is certified exactly, in Q(√(24q+9)) with pivoted LDL on the regular *-representation of the centralizer algebra, for q ∈ {7, 11, 13, 17, 19}.
- The witness also satisfies the stronger R2+ (pair localizers, point-plus-line constraints) at those q. At q = 5 only s+ passes.
- For all q ≥ 7: a conjecture with strong evidence. The isotypic-block argument is sound, but parts of it are unverified (see below).
- Corrected formula: λ1 = K(q−3)[(3q+2)(q+2) − s(q+1)] / (q³(q²−1)).

**Uncertified numerics (Clarabel):**
- With all order-1 localizers on 5-point types, the s-range is still [s−, s+] at q = 11 and 13.
- The relaxation coupled with integer point-profile LPs gives:
  - q = 13: s ∈ [22, 35], min D = 19, against the 40.1 needed;
  - q = 11: s ∈ [19, 31], although the true minimum is 21.
- Cap 3 is SDP-infeasible at q = 7, 11, 13, which only recovers c ≥ 4.

**Verdicts.**

| Axis | Verdict | Key reason |
|---|---|---|
| Logic | flawed | The all-q "THEOREM" has admitted gaps. λ1 and the χ-block K_ij are hand-derived and only checked numerically. The rank-one property of the χ block rests on q = 5..74 plus an *estimated* degree bound. The significance section overreaches ("any level we can afford"; only level 2 is shown). The core q = 13 claim was reproduced. |
| Compute | flawed | One closed form is wrong: the λ1 denominator should be q³(q²−1), not q⁴(q²−1) (1/147 vs the true 1/21 at q = 7). Everything else was reproduced from scratch: moment consistency, line-local and SA constraints, full eigvalsh PSD at q = 7, 11 (min eig ~ −1e−14, 5 distinct eigenvalues), λ2, and the q = 5 behaviour. |
| Novelty | holds | No Lasserre/SOS/Sherali–Adams treatment of blocking or (1,C)-sets in projective planes was found, and no pseudo-design moment witness. The method is standard (Grigoriev; Kurpisz–Leppänen–Mastrolilli symmetric SOS lower bounds); only the application is new. Novelty "not found", not proven absent. |

**SOLID?** No, under the strict rule. The sub-statement "R2 (and R2+) is feasible at q = 13 (and 7, 11, 17, 19), hence cannot certify c(PG(2,13)) ≥ 5" is exactly certified and was independently reproduced. It is the reliable takeaway.

**Honest assessment.**
- *Does it advance #1159?* Only negatively, but usefully.
  - It closes dossier lead D08 (SDP/SOS) for q = 13.
  - It explains *why*: low-degree moment methods accept pseudo-Steiner systems with irrational s. They cannot see the mod-3 point count that kills (1,4)-sets when 3 ∤ q, nor integrality in general.
  - It confirms that the SDP adds essentially nothing over the wave-4 profile LP.
  - Any route to c(PG(2,p)) ≥ 5 must use arithmetic: Rédei/polynomial methods, p-closure, or SOS degree of order q.
- *Publishable?* As a short note or a section ("the level-2 Lasserre relaxation cannot refute (1,4)-type pseudo-sets"). This requires either (a) restricting the theorem to the certified q, or (b) finishing the symbolic proof. Credit Grigoriev and Kurpisz et al. for the mechanism.
- *Next steps.*
  1. Fix the λ1 typo.
  2. Formalize the λ1 and χ-block computations as symbolic plane-counting identities, and compute (rather than estimate) the degree bound for the rank-one minors.
  3. Optionally test level 3 at q = 7 to see whether pseudo-(1,4) survives. This is a cheap way to decide whether "degree ~ q needed" is real.
  4. Otherwise stop SDP work and redirect effort to arithmetic methods.

Evidence: ./W5-sdp/ (exact14.py, exact_5_7_11_13.txt, exact17.txt, exact19.txt, signs.py, signs_out.txt, chiblock.py, eigcheck.py, eigcheck_out.txt, sdp3.py, coupling.py, scan13.txt). Reviewer checkers: ./ref_W5-sdp_0/chk.py and ./ref_W5-sdp_1/check.py.

---

## Lead 2: W5-medial

**Outcome kind:** partial-theorem (a conditional reduction plus a negative numerical diagnosis). The target forward mediality lemma was NOT proved.

**Statement (as corrected by review).**
- **Setting.** R ⊂ PG(2,p) has cap 4 and D = t2 + 6t4. x*y denotes the third R-point on a 3-line. M99(δ) means: all but δm⁴ quadruples (X,Y,Z,W) have the 3×3 grid closed, i.e. (X*Y)*(Z*W) = (X*Z)*(Y*W), all defined.
- **Lemma 1 (unconditional).** Mediality at two quadruples gives the associativity of x⊕y := e*(x*y). The quantitative bound needs an extra m²-per-bad-partner term, which is in the proof but missing from the statement. The Thomsen closure also follows from two good quadruples.
- **Lemma 2 (corrected).** Assume R is η-close to a coset x+H of a subgroup of Γ_ns(F_p), Γ an irreducible cubic, **with 3x ∈ κ+H** (or D ≤ Km). Then at most C(η + 1/m)m⁴ quadruples are non-good. The hypothesis is necessary: without it the lemma is false. Counterexample: E: y² = x³+2x+1 over F_101, R = the non-trivial coset of 2E, m = 46. It has 0 good quadruples and no 3-lines.
- **Prop C (unconditional, p > 6859).** Suppose a 99% group model of the 3-line structure exists, with |G| = N, N large and ε < 19⁻⁶/2. Then ψ(A) lies, up to (252ε + 756/N)N points, on one irreducible cubic. The proof has two cases:
  - Case 1, an element of order ≥ 21: a Green–Tao triangular grid, Chasles over F̄_p, Bezout gluing.
  - Case 2, bounded exponent: a (Z/ℓ)³ dual 3-net, excluded by Korchmáros–Nagy–Pace Thm 1.1.
  
  GT Prop A.5 then gives a coset x+H with 3x ∈ κ'+H.
- **Theorem (conditional on Levi's unpublished 99% Gowers–Long result [L]).** For p > 6859, M99 + D ≤ Km ⇒ Conjecture T. Conversely T ⇒ M99, via the corrected Lemma 2. So T ⇔ M99 mod [L].
- **Numerics** (97 stored annealed near-STS, p = 11..31). The grid-closure fraction is:
  - 1 on cubic sets;
  - 0.42–0.74 for cubic-plus-one-point sets;
  - ≈ 1/m (the random rate) for every other non-cubic set: m·fraction ∈ [0, 3.5], with means 1.08–1.36 for p ≥ 17.

**Verdicts.**

| Axis | Verdict | Key reason |
|---|---|---|
| Logic | flawed | Lemma 2 is false as stated: it lacks 3x ∈ κ+H. Lemma 1's counting statement omits the outer-e* term. Everything else checked line by line: Lemma 1 identities, Thomsen, the κ derivation from [L], Prop C Cases 1–2 (point and pair counts, GT Def 4.2 conditions, Lemma 4.4 parameter ranges, irreducibility count 48 < 132, Bezout gluing, KNP applicability), and the Corollary. |
| Compute | flawed | An explicit exact counterexample to Lemma 2 (lemma2_cex.py, F_101, 0 of 46⁴ quadruples good). Minor numeric mismatches: 97 rows rather than 96; the p = 29 mean is 1.08, slightly outside the claimed 1.1–1.4. med_exact reruns (0.422, 0.143) reproduce exactly, and check_lemma1 passes. |
| Novelty | holds | No finite-field 99% "medial near-STS ⇒ near coset on a cubic" statement was found, and no reduction to Levi's theorem. Lemma 1 and Thomsen are classical in spirit (Bruck, Manin, 3-webs). Prop C is the natural F_p/99% version of Green–Tao §4 and App. A. The KNP trick for bounded exponent appears new. |

**SOLID?** No. After the one-hypothesis fix to Lemma 2, both reviewers agree the reduction T ⇔ M99 (mod [L]) survives. Prop C is the most robust unconditional piece.

**Honest assessment.**
- *Does it advance #1159?* Marginally, and only structurally.
  - It isolates the exact missing ingredient for the elliptic/fp-Green–Tao route: a 99% mediality statement for near-STS with m ≍ p.
  - It proves that "mediality ⇒ cubic" is not the bottleneck, modulo [L].
  - The numerics are discouraging. Non-cubic near-STS show zero partial mediality at p ≤ 31, so there is nothing to bootstrap from.
  - Mediality inherits the same size-uniformity obstruction as T, so it must use m ≍ p essentially.
  - The hard core of #1159 (prime planes, C = 4 or 5) is untouched.
- *Publishable?* Not standalone. Prop C plus the corrected Lemma 2 could be a section of a broader paper on finite-field Sylvester–Gallai / few-ordinary-lines stability. Its dependence on the unpublished [L] is a further obstacle.
- *Next steps.*
  1. Fix Lemma 2 (add 3x ∈ κ+H) and the Lemma 1 bound.
  2. Reconcile the mediality numbers with the wave-4 fp-greentao memo (0.04–0.23 vs ≈ 1/m), which probably use different definitions.
  3. Remove the dependence on [L]: obtain Levi's thesis, or prove the commutative-loop 99% statement directly (Thomsen relation as a 99% equivalence).
  4. Forward direction: only in the elliptic setting, using the E(F_p) structure.
  5. Cheap numerics: anneal with objective D − λ·(#closed grids) at p = 19–31, to see whether non-cubic, highly medial sets with D = O(m) exist. If none exist, deprioritize this route.

Evidence: ./W5-medial/ (med_exact.py, med_all.txt, check_lemma1.py, dl/gt.txt, dl/knp.txt, dl/gl.txt). Counterexample: ./ref_W5-medial_1/lemma2_cex.py. Context: /home/user/erdos-1159/notes/research/2026-12-10_wave4_fp_greentao/memo.md (Conjecture T, line 35, includes 3x ∈ H).

---

## Overall

| Lead | Kind | Logic | Compute | Novelty | SOLID | Usable after fix |
|---|---|---|---|---|---|---|
| W5-sdp | obstruction | flawed (rigour/labelling) | flawed (λ1 typo) | holds (not found) | no | yes: exact obstruction for q ∈ {7,11,13,17,19} |
| W5-medial | partial-theorem (conditional) | flawed (Lemma 2 hypothesis) | flawed (Lemma 2 cex) | holds (not found) | no | yes: T ⇔ M99 mod [L], Prop C |

Neither lead changes the status of #1159 or of c(PG(2,13)) ∈ {4,5}. W5-sdp's main value is a clean, certified reason to stop pursuing SDP. W5-medial's main value is a precise statement of what the elliptic route still needs, together with evidence that it is not available at small p.
