# Memo : leads A02, A05, A06, A15 (Erdős #1159), 2026-12-10

## Résumé (français)

Aucun des quatre leads ne tranche #1159. Aucun ne fait avancer la question centrale : borner c(PG(2,p)) quand p premier tend vers l'infini. Ils apportent tout de même des résultats propres et des obstructions précises.

- **A02 (Green 68, structure de courbe)** : SOLIDE (logique ok, calcul ok, nouveauté non trouvée). Le théorème T1, élémentaire et valable dans tout plan projectif, dit ceci. Dans un ensemble bloquant de cap 4, un arc a au plus 2n/3 + O(√n) points. En particulier il n'y a pas d'ovale ni de conique complète pour n ≥ 16. La réduction conditionnelle P3 (« ensembles bloquants relatifs » avec proportion η uniforme) est correcte mais suppose le cœur du problème. Le blocage de Rédei en s = 2p−1 est une observation honnête. Donnée nouvelle : l'ensemble Illés–Pisinger de 24 points à p = 13 est exactement E(F_13), une cubique lisse à 18 points, plus les 6 points hors courbe qui maximisent le nombre de droites E-extérieures, et ces 6 points partitionnent les 36 droites extérieures. Petites erreurs de rédaction : le sens de Σe ≥ −6D, et la constante 4D/(s+2) au lieu de 2D/(s+2). Elles ne changent rien aux conclusions. Le résultat est publiable comme lemme ou note, pas comme progrès sur #1159.
- **A05 (fenêtre de taille cap 4, stabilité)** : SOLIDE pour la partie logique et calculatoire, avec deux réserves de nouveauté. Le corollaire principal (fenêtre |s−(2q+5/2)| ≤ ½√(16q+17), et f ≥ q−1) **duplique A03 T1 du même projet**. L'exemple de 12 points à p = 7 est le blocking set sporadique de Blokhuis–Brouwer–Wilbrink 2003. Sont propres à A05 : la décomposition en cas (A), (B), (C) mod 3, les inégalités locales du cas (C) (f ≥ (4q−4)/3), le cas (A) avec f ≥ 3(p+1)/2 dans PG(2,p) (optimal à p = 7), la Proposition V (Szőnyi–Weiner est vide pour les ensembles de cap 4) et l'impossibilité de s = 22 dans PG(2,7) (argument de Fano). Le Théorème 3 reste conditionnel à une lecture non vérifiée de Szőnyi–Weiner 2012. Une petite lacune dans la preuve du corollaire (s ≤ 3q) est réparable par une vérification finie. L'écart restant est f ≳ 1,33 à 1,5 p contre ~3p requis. Rien ne touche les tailles proches de 2p.
- **A06 (conteneurs / supersaturation)** : obstruction, verdict **non SOLIDE** (logique « flawed », calcul « flawed », littérature « holds »). Le message qualitatif est raisonnable : les conteneurs et la supersaturation seuls ne peuvent dépasser c ≥ 4, car leurs entrées ne dépendent que de q et c(PG(2,3^r)) = 4. Mais ce « ne peut pas » est un méta-énoncé quasi tautologique, pas un théorème. P2 et la comparaison de conteneurs de P4 sont étiquetées « rigoureuses » alors qu'elles sont heuristiques. L'heuristique d'entropie H5 raffine une heuristique déjà présente dans le dossier (D19). Elle est présentée à tort comme reproduisant des valeurs « connues » qui sont en réalité ouvertes, et c_heur = 3 pour q ≤ 4. Recommandation : abandonner A06 comme route autonome.
- **A15 (polynôme de Rédei quasi-puissance, feuilletage)** : **non SOLIDE** selon la règle (logique ok, calcul « flawed » à cause de deux nombres faux, littérature « known » pour T1 et T3). T3 (τ_P ≥ 2p+1−n) est exactement Blokhuis–Brouwer 1986, déjà dans PRIOR_ART (P1). T1 se déduit de la liberté de Yoshinaga. T2, T4 et T5 (forme normale locale, comptage exact de Milnor, courbes monoïdes C_Y) semblent corrects et sont vérifiés numériquement, nouveauté inconnue. Le nombre de conditions lacunaires dans la fenêtre cap 4 est ≈ 2,45√p et non 1,22√p, et la tangence du triangle est (p+1)/2 et non (p−1)/2. La reformulation en feuilletage est intéressante mais ne fait pas progresser #1159.

**Résultats SOLIDES de ce lot** : A02 T1 (nouveauté non trouvée) ; A05 Théorèmes 1(A), 1(C), 2, la Proposition V (sous réserve d'étiquetage) et s = 22 impossible dans PG(2,7) (nouveauté non trouvée ; le corollaire est un doublon interne).

---

## Verdict table

| Lead | Kind | Logic | Compute | Literature | SOLID? | Novelty |
|---|---|---|---|---|---|---|
| A02 | partial-theorem | holds | holds | holds (not found) | **Yes** (T1) | T1 not found in literature searched; P2 and the Rédei barrier are known or folklore |
| A05 | partial-theorem | holds | holds | holds, but corollary is an internal duplicate of A03 T1; sharpness example is BBW 2003 | **Yes** (Thm 1 cases A/C, Thm 2, Prop V, s=22 at q=7) | refinements not found; corollary not new within project |
| A06 | obstruction | flawed (overclaims) | flawed (small mismatches in H5) | holds (not found; near-folklore) | **No** | modest; H5 refines dossier D19 |
| A15 | partial-theorem | holds (minor fixable gaps) | flawed (two wrong numbers) | known (T1, T3) | **No** (by the rule) | T3 = Blokhuis–Brouwer 1986; T1 ⊂ Yoshinaga; T2/T4/T5 unknown |

Rule applied: SOLID requires logic = holds and compute = holds.

---

## A02: Green's Problem 68 for blocking sets of size ≤ 3p

**Outcome kind:** partial-theorem. The forward structural claim ("bounded cap ⇒ mostly on a bounded-degree curve") was **not** proved.

**Statement (as established).**
- **T1** (any projective plane of order n). Let S be a blocking set with all line loads in {1,…,4}, with s = |S| and D = t2 + t3 = −½(s² − (4n+5)s + 4(n²+n+1)) ≤ (24n+9)/8.
  - Every arc A ⊆ S satisfies 6|A|² − (2s+4)|A| − 8D ≤ 0, hence |A| ≤ 2n/3 + √(6n)/3 + O(1).
  - So for n ≥ 16 the set S contains no oval, hyperoval or full conic.
  - The 2/3 is the limit of this method.
- **P2** (known in substance). For q odd, |S \ conic| ≥ q−1. For a curve of degree ≤ d without line components, |S \ Y| ≥ 2^{−d−1}p − O(1) (AGY / Entin, citation not independently checked). So A02 read literally is equivalent to the goal. Caveat from the logic reviewer: this needs the curve degree to be bounded independently of δ.
- **P3** (conditional reduction). A relative-blocking-set premise RP(C) with proportion η uniform in the degree implies that no cap-C blocking set exists for large p. Uniformity is necessary for the iteration.
- **O** (Rédei barrier). The leading-form information is vacuous once s ≥ 2p−1, and the cap-4 window 2p ± O(√p) straddles that threshold.
- **Data.**
  - The Illés–Pisinger 24-point cap-5 set at p = 13 is E(F_13) ∪ R. Here E is a cubic with 18 rational points (smooth over the algebraic closure, per the compute reviewer's Gröbner check) and 9 rational flexes. R is exactly the 6 off-curve points with the maximal number (6) of E-external lines, and R partitions the 36 external lines.
  - SAT runs found no cap-4 "Weierstrass cubic + extras" set at p = 13 for 12 curve classes. These UNSAT results have no DRAT certificate; 6 were reproduced with an independent encoding.

**Verdicts.**
- *Logic: holds.* Everything was re-derived line by line. Two cosmetic slips:
  - the step needs Σe ≥ −6D, not Σe ≤ 6D (both hold since |e| ≤ 6);
  - the constant should be 4D/(s+2), not 2D/(s+2) (asymptotics unchanged).
  - In the Rédei section, z_P ≥ p−k+2 is asserted without proof and should be cited or marked unproven.
- *Compute: holds.*
  - The sympy identity and the floor table (5→7, 13→14, 16→16, 31→27, 37→32, 53→43, 79→61) were recomputed. The bound is < n+1 for every n from 16 to 2999.
  - T1 was tested on the q=7 and q=11 cap-4 sets.
  - All IP24 structure claims were reproduced, as were 6 of the 12 UNSAT verdicts.
- *Literature: holds (not found).* Searched PRIOR_ART, the dossier, Ball's survey, Bruen–Fisher, the semioval papers and Rédei-type bisecant results. None states T1. Google Scholar, MathSciNet and Springer full texts were not checked, so this is "not found", not "certainly new".

**Assessment.**
- **SOLID: T1.** Novelty is "not found in searches (2026-12-10)"; it may exist as an exercise, given its elementary nature.
- **Advances #1159?** Only marginally. T1 rules out conic- or arc-like concentration in cap-4 sets, consistent with "any structure must be cubic-like". The IP24 decomposition is a nice concrete small-p example of positive-proportion curve structure. Neither touches the forward structural theorem.
- **Publishable?** T1 could appear as a short note or a lemma in a larger paper on cap-4 sets / (k,4)-arcs. On its own it is thin.
- **Next steps.**
  1. Do a proper novelty check: "(k,4)-arc", "sets of type (1,4)", "blocking set containing an oval".
  2. Extend the two-identity elimination to subsets of type (0,1,2,3), aiming at |S ∩ E(F_p)| ≤ (1−c)p.
  3. Attack the elliptic near-STS sub-problem through the group law.
  4. DRAT-certify the cap-4 cubic UNSAT cases.
  5. Run a cap-5 search at p = 31 and 37, seeded with cubic + maximal-pencil points.

---

## A05: classifying cap-4 sets in the size window via stability

**Outcome kind:** partial-theorem.

**Statement.** Work in a plane of order q with 3 ∤ q. S is cap-4 with s = |S|, and f = t2 + t3 (the defect lines).
- **Lemma 0 (mod 3).** W(P) = a2 + 2a3 ≡ s−1 on S and ≡ s−1−q off S, and no point has residue s−1+q. This gives three cases:
  - (A) s ≡ 1−q: the defect lines cover every point;
  - (B) s ≡ 1: they cover every point off S;
  - (C) s ≡ q+1: they cover every point of S.
- **Theorem 1.**
  - (A): f ≥ min(2q−2, q+√q+1).
  - (B): f ≥ (N−s)/(q−1).
  - (C): f ≥ (4q−4)/3, with f ≥ 2q−1 if t3 = 0 and f ≥ 2q−3 if t2 = 0.
  - In all cases f ≥ q−1.
- **Corollary.** |s − (2q+5/2)| ≤ ½√(16q+17), against Boros's ½√(24q+9).
- **Theorem 2** (PG(2,p), p ≥ 7, case A). f ≥ 3(p+1)/2. This is sharp at p = 7: a 12-point set with t = (36,12,0,9).
- **Theorem 3** (case B, p ≥ 23). f > 3(p+1)/2 − O(√p). This is **conditional** on an unverified reading of Szőnyi–Weiner 2012.
- **Proposition V.** For q ≥ 20 the Szőnyi–Weiner hypothesis never holds for sets with ≤ 4 points per line, so the dossier's suggested route is vacuous. Its interpretation should also be labelled conditional on that same reading.
- **s = 22 is impossible in PG(2,7)** (Fano configuration argument).

**Verdicts.**
- *Logic: holds.*
  - All cases were re-derived: the case (C) local inequalities, the case (A) pencil argument, the Bruen/Blokhuis dualisation, the discriminants, the Fano argument and Proposition V (exact for q < 200).
  - Minor gap: the corollary's step "s ≤ 3q" in case (B) is justified only for q ≥ 11. Sizes above 3q at q = 2, 4, 5, 7, 8 were checked separately; q = 8, s = 25 needs rounding up (f ≥ 7).
  - The corollary is stated for all 3 ∤ q, but Theorem 1 assumes q ≥ 5. This is harmless.
- *Compute: holds.*
  - The repo sets (q7, q11, best_p11) pass every claimed property.
  - The PG(2,5) SAT enumeration confirms the surviving window is exactly 9..16 with no violations.
  - PG(2,7) sizes 12–20 are SAT with no violations, and the s = 12 sharpness example was reproduced.
  - Proposition V was checked for q < 400.
  - The "≈3.6√q surviving sizes" figure is heuristic and comes out nearer 3.5√q.
- *Literature: holds, with internal-duplicate flags.*
  - The corollary and f ≥ q−1 duplicate A03 T1 (wave-1 memo 2026-12-09). The coarse Lemma 0 is in dossier 14 §1.4.
  - The 12-point PG(2,7) example is the sporadic BBW 2003 blocking set (also arXiv 2507.07673, Prop. 6.5). It refutes the wave-1 conjecture "every cap-4 set of PG(2,p) has ≥ 2p−1 points".
  - The case refinements, Theorem 2, Proposition V and the s = 22 result were not found in the literature.

**Assessment.**
- **SOLID:** Theorem 1 cases (A) and (C), Theorem 2, the inequality inside Proposition V, and the s = 22 impossibility in PG(2,7).
  - Novelty: "not found"; Boros 1992 and Béres–Illés 1993 were not read in full.
  - The corollary is SOLID but **not new within the project** (A03 T1).
  - Theorem 3 is conditional.
- **Advances #1159?** Modestly. It clarifies the problem: c(PG(2,p)) ≥ 5 is equivalent to f > (24p+9)/8 for every cap-4 set. The proven lower bounds are about 1.33p in case C, about 1.5p in case A, and 1.5p − O(√p) (conditional) in case B. The bounds only trim the window ends and say nothing about sizes near 2p, where actual cap-4 sets live. The isolated obstruction is that there is no structure theory for dual blocking sets of PG(2,p) with size between 1.5p and 3p.
- **Publishable?** Possibly as part of a combined note with A03 T1, the mod-3 structure and Theorem 2. On its own it is incremental.
- **Next steps.**
  1. Second-order counting in case (C), using weight patterns at out-points.
  2. A second-level stability statement above 3(p+1)/2 combined with mod 3.
  3. Verify Szőnyi–Weiner 2012 from the original paper.
  4. Read Boros 1992 and Béres–Illés 1993.
  5. Compute the defect-line structure D for the known witnesses at q = 11 and 13.
  6. Merge with A03 T1 and fix the corollary's small-q remark.

---

## A06: hypergraph containers and supersaturation for (s,C)-arcs

**Outcome kind:** obstruction.

**Statement.**
- **L1.** Container inputs (degrees, codegrees, e(T)) are functions of (q,C) only.
- **P2.** The container reduction is "circular". Counting C-arcs (at least 2^{Ω(q)} of them) cannot see blocking, while an orbit gives only poly(q) copies.
- **T3.** "q-uniform" arguments cannot prove c ≥ 5, because c(PG(2,3^r)) = 4.
- **P4.** For any η, random sets with cap about e²·ln(4/η) have at most ηN external lines and at most ηN overloaded lines. So η-tolerant arguments can give at most c ≳ e²·ln(1/η).
- **H5** (heuristic). A max-entropy / KL count gives c_heur: 4 for q ≤ 11, 5 for 13–31, 6 for 37–71, growing roughly like 1.5·ln q. It is wildly wrong (by e^{40} to e^{1100}) in characteristics 2 and 3.

**Verdicts.**
- *Logic: flawed.*
  - L1 and the random part of P4 are correct.
  - T3 is true by definition; the bridge "A06 is q-uniform" is asserted, not proved. Supersaturation could be prime-specific, which next_step 1 concedes. So "A06 cannot prove c ≥ 5" is a meta-claim, not a theorem.
  - P2's "circular" is wrong: the reduction gives a sufficient condition that is too strong. Its orbit and conic-union arguments are Desarguesian-only.
  - P4's container-comparison step (ε ≳ 1/q) is an order-of-magnitude reading, mislabelled as rigorous.
- *Compute: flawed* (small mismatches; the core obstruction is unaffected).
  - "c_heur = 4 for q ≤ 11" is wrong: c_heur = 3 for q = 2, 3, 4, which matches the truth.
  - The claim to "reproduce known values 5 for q in 13..29" is wrong, since those values are open.
  - q = 61 was missing from the outputs; recomputed, it gives 6.
  - All stated H5 numbers reproduced to 0.1 (e.g. −2.86 at q=11, −5.66 at q=13, −40.7/−308.0/−1138.2 at 16/27/81).
- *Literature: holds (not found).*
  - T3 and P4 are near-folklore (dossier O2/O4/O6/O13). ESS 1983 is the random construction without its repair step.
  - LP/SDP is q-uniform only as a real relaxation; integrality (O14: 24q+9 a square) is arithmetic.
  - H5 refines the Plasma first-moment heuristic (PRIOR_ART ~l.204; dossier D19, with thresholds 23/70/168/360). It should be credited as such, contrary to its "no prior statement" claim.

**Assessment.**
- **Not SOLID.** The usable rigorous pieces are L1 and the random construction of P4; both are elementary or folklore.
- **Advances #1159?** No, though it is a useful negative signpost. A proof of c(PG(2,p)) ≥ 5 must be exact at the scale of the O(p) defect lines and use the arithmetic of p (mod-3 or Rédei-type input). That points to A03, A05 and A11.
- **Publishable?** No. At most a remark in a survey or discussion section.
- **Next steps.**
  1. Drop A06 as a standalone route.
  2. Correct the H5 labels: c_heur = 3 for q ≤ 4; say "consistent with known bounds" instead of "reproduces known values"; add q = 61; credit D19.
  3. Optionally use H5 to target cap-5 searches at p = 31 and 37.
  4. Optionally use the E02 remark (counting C-capped blocking sets inside a random subset) if the design version is pursued.

---

## A15: near-power Rédei polynomial for general cap C (foliation viewpoint)

**Outcome kind:** partial-theorem.

**Statement** (PG(2,p), S a minimal blocking set, n = |S| ≤ 2p, d = n−p−1).
- **T1.** There is a unique (as a foliation) degree-d derivation θ leaving all n dual lines invariant. Its tangency divisor along Y* is Σ(x_ℓ−1)ℓ*, which is the near-power polynomial G_Y.
- **T2.** Local normal form at a point of load x:
  - the polar curve agrees with F mod 𝔪^p;
  - tangency order is exactly x−1 on non-invariant lines;
  - the linear part is radial or zero when x ≥ 3;
  - a Milnor-number identity holds.
- **T3.** Every P ∈ S lies on at least 2p+1−n tangents.
- **T4.** In the saturated case all singularities lie on the arrangement, with exact accounting. Partial saturation result: no line components or conjugate components, and the Homma–Kim bound p ≤ h² + (C−2)h + 1.
- **T5.** Through each Y, the tangency points of the tangents lie on a monoid rational curve C_Y of degree ≤ 1 + Σ(x−2)^+.
- **Obstruction O.** Degree budgets are just the pencil identity. Lacunary conditions are empty for n ≥ 2p−1 and O(√p) in the window. θ is non-unique for n > 2p.
- **Reformulation.** Cap-C blocking sets with n ≤ 2p correspond to degree-(n−p−1) foliations with bounded tangency at rational points.

**Verdicts.**
- *Logic: holds.* The core identities were checked (unique decomposition, Step 1 and 2, the T2 Taylor identity, the T3 proof, T4 counting, T5). Minor fixable gaps:
  - Step 3's chart switch shows regularity of the saturation, not of θ_h. Fix: R_top = Π(T+Ma) at infinity.
  - "Unique θ" is only pointwise, i.e. uniqueness of the foliation. It can be recovered via the tangency-degree count.
  - T2 needs x < p.
  - T4's local lemma needs a generic transversal.
- *Compute: flawed.* T1–T5 hold on every tested example (Klein q=11, IP24, projective triangles at p = 5, 7, 11, 13, and 12 random minimal sets). Two stated numbers are wrong:
  - the lacunary conditions in the cap-4 window number up to about 2.45√p − 3.5, not 1.22√p − 1 (e.g. p=101: 21 vs 11.3);
  - the projective triangle's vertex tangency is (p+1)/2, not (p−1)/2.
  - The T4 partial saturation inequality N−n ≤ (p+1+h)h/2 is sketched, not derived.
- *Literature: known* (for T1 and T3).
  - T3 is exactly Blokhuis–Brouwer, Bull. LMS 18 (1986): ≥ s+1 tangents at each essential point when |B| = 2q−s. It is already PRIOR_ART (P1) and used in the repo's compute tools. The claim of "new information for n = 2p−1" is wrong.
  - T1's existence part is Yoshinaga's freeness (exponents (1, p, n−p−1)). Uniqueness for n ≤ 2p is immediate from that, and the dossier archive already contains the factorisation.
  - T2, T4, T5 and the reformulation: not found. The char-p foliation literature (Pereira and others), Kiss–Szőnyi and Ball's 1999 survey were not checked.

**Assessment.**
- **Not SOLID** under the rule, because of the compute mismatches; both are easy to fix and peripheral. T3 is known; T1 is essentially known. T2, T4 and T5 are plausibly correct, numerically confirmed, and of unknown novelty; T4's saturation part is only a sketch.
- **Advances #1159?** No direct progress. It gives a clean geometric reformulation of the lower half of the cap-C window (char-p foliations with many invariant F_p-lines and bounded tangency). It also explains precisely why pencil-wise Rédei or degree counting cannot close the window. The monoid curves C_Y are the closest thing yet to "curve extraction", but their degree is Θ(p), not O(1).
- **Publishable?** Not yet. It might become publishable if θ is shown always saturated for n ≤ 2p, or if a foliation-index obstruction (e.g. Camacho–Sad mod p at radial load-4 points) yields a genuine constraint.
- **Next steps.**
  1. Correct the two numbers and relabel T3 as Blokhuis–Brouwer 1986 and T1 as following from Yoshinaga.
  2. Prove saturation for n ≤ 2p.
  3. Try a Camacho–Sad / index obstruction combined with T4's exact accounting in the lower half of the cap-4 window.
  4. Search the literature on invariant lines of char-p foliations before claiming novelty for T2, T4 or T5.

---

## Overall

- **Solid gains:** A02 T1 (arc / no-oval bound in cap-4 sets, any plane), and the A05 mod-3 case analysis with Theorem 2 (f ≥ 3(p+1)/2 in case A, sharp at p = 7) and s = 22 impossible in PG(2,7).
- **Clarified obstructions:**
  - Rédei leading forms are vacuous at s ≥ 2p−1 (A02, A15);
  - Szőnyi–Weiner is vacuous on cap-4 subsets (A05, Proposition V);
  - q-uniform methods such as containers cannot beat c ≥ 4 (A06, informal);
  - the remaining gap for c(PG(2,p)) ≥ 5 is f from about 1.5p up to about 3p (A05).
- **Novelty housekeeping:**
  - A05's corollary duplicates A03 T1;
  - A05's p = 7 example is BBW 2003;
  - A15 T3 is Blokhuis–Brouwer 1986;
  - A06 H5 refines dossier D19.
- **Most promising continuation:** a combined A03/A05 note, plus second-order defect-line counting (case C) and second-level stability above 3(p+1)/2 (case A). These are the leads that use the arithmetic of p, which A06 shows is necessary.

### Evidence files
- A02: ./A02/code/ (arcbound.py, arcverify.py, ip24.py, satcurve.py, cap4_p13.log, …); reviewer checks in ./ref_A02_1/
- A05: ./A05/code/; reviewer checks in ./ref_A05_0/chk.py, ./ref_A05_1/, ./ref_A05_2/v12.py
- A06: ./A06/ (maxent.py, *.out); reviewer checks in ./ref_A06_1/
- A15: ./A15/ (fol.py, t4.py, monoid.py, verify.py, …); reviewer checks in ./ref_A15_1/
- Internal prior work: /home/user/erdos-1159/notes/research/2026-12-09_wave1_A03_A11_A13/memo.md; /home/user/erdos-1159/PRIOR_ART.md
