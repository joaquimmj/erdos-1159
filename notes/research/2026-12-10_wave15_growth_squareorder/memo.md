# Memo: Erdős #1159, leads W15-growth and W15-squareorder

Date: 2026-12-10. Status: internal. Nothing here should be posted or committed.

## Résumé (français)

- **W15-growth : rien de SOLIDE.** Verdicts : logique = flawed, calcul = flawed, nouveauté = known.
  - Les cinq témoins sont valides. Les bornes c(PG(2,31)) ≤ 5 et c(PG(2,43)) ≤ 5 sont déjà connues. Le seul témoin nouveau est l'ensemble de 75 points sous singer:3:1 à p=31, et il redonne une borne connue.
  - Les recherches par groupes à p=47 (cap 5) et p=83 (cap 6) ne trouvent rien. Leurs verdicts UNSAT ne sont pas certifiés (aucun DRAT) et ont été mal comptabilisés dans le rapport :
    - p=47, ordre 23 : les 5 classes sont exclues, et non « 4 sur 6 ».
    - p=83, ordre 82 : presque tout est UNSAT, l'inverse de ce qui était écrit.
    - klein, hesse, icosa et hesse_sub ont planté (ERROR) au lieu d'être UNSAT. Ces groupes ne se plongent probablement pas sur F_47 ni F_83, mais ce n'est pas vérifié.
    - Aucune trace des ordres 4 à 12.
  - L'heuristique de premier moment conditionnée par les deux identités de moments est reproduite. C'est un recalibrage de l'heuristique plasma, donc pas une idée neuve.
  - L'argument « la symétrie ne peut pas combler e^175 » est contredit par les propres données de la piste : le témoin cap 7 à p=197 bat le modèle d'environ e^220.
  - La conclusion « c ~ Θ(log p) » n'est donc qu'une indication faible. Pas publiable.
- **W15-squareorder : SOLIDE (logique = holds, calcul = holds).** Nouveauté : inconnue pour les bornes, probablement folklore pour les lemmes.
  - Bornes calculées : c(PG(2,25)) ≤ 5 et c(PG(2,49)) ≤ 6, avec des témoins vérifiés indépendamment trois fois.
  - Lemme P : un groupe de perspectivités de même centre et même axe qui préserve S est d'ordre au plus C.
  - Théorème T : un sous-groupe H du tore non déployé d'ordre Q²−1 qui préserve S vérifie |H| ≤ C².
  - Ces résultats sont rigoureux mais élémentaires. Ils n'atteignent pas le cœur du problème (les sous-orbites propres de Singer, ordre premier).
  - L'ordre carré ne paraît ni plus facile ni plus difficile que l'ordre premier voisin.
  - c(PG(2,25)) = 4 reste ouvert ; seules certaines classes de symétrie sont exclues.
- **Aucune des deux pistes ne fait avancer #1159 de façon décisive.**
  - À faire : lire la table d'Illés–Pisinger (DIKU TR 97-13) avant de revendiquer les valeurs q=25, 49.
  - À faire : certifier les UNSAT (DRAT).
  - À faire : calibrer l'heuristique sur q ≤ 11.

---

## Classification rule

A result is SOLID only if both the logic verdict and the compute verdict are "holds". Novelty is reported separately.

| Lead | Kind | Logic | Compute | Novelty | SOLID? |
|---|---|---|---|---|---|
| W15-growth | computational result + heuristic | **flawed** | **flawed** | **known** | **No** |
| W15-squareorder | partial theorem + computation | holds | holds | holds (bounds: UNKNOWN vs Illés–Pisinger; lemmas: likely folklore) | **Yes**, at modest scope |

---

## 1. W15-growth

### Outcome kind
Computational result (negative search evidence plus re-derived witnesses), and a heuristic model. It contains no theorem.

### Statement (corrected after the reviews)

**(A) Witnesses.**
- Five witnesses are valid; each has maximum line intersection exactly 5. They were checked with src/verify.py and with two independent checkers.
  - p=31: octa (77 points) and singer:3:1 (75 points).
  - p=43: klein, octa and torus_2 (101 points each). The octa and torus_2 files are byte-identical.
- All of these bounds are already known.

**(A) Searches.** No cap-5 set was found at p=47 under the group catalogue, and no cap-6 set at p=83. Every exclusion is uncertified solver output (cadical or CP-SAT, no DRAT/LRAT). The corrected bookkeeping, from log47_5.txt, cp47.txt, log83_6.txt and cp83.txt (I re-checked the order-23 and ERROR lines myself):

- **p=47, order 23.** The log has 5 classes.
  - diag:23:0:1, 1:3 and 1:5 are UNSAT under cadical.
  - 1:2 and 1:4 timed out under cadical, then were INFEASIBLE under CP-SAT (13 s and 10 s).
  - So all 5 are excluded (uncertified). The lead's "4 of 6, 2 not retried" and its "two order-23 classes" are both wrong.
- **p=47, order ≥ 24.** These are not all excluded.
  - cnd:16 (order 32) and cnd:12 (order 24) are UNKNOWN.
  - hesse (216), klein (168), icosa (60) and hesse_sub (36) crashed with ERROR (AssertionError or TypeError) and were never run.
  - The likely reason is that these groups do not embed in PGL(3,47): 47 ≡ 2 mod 3, −7 is a non-residue mod 47, and 5 is a non-residue mod 47. This is plausible but the lead did not check it.
- **p=47, orders 4 to 12.** The lead claims these were tried, but log47_5.txt has no such entries (it stops at order 23). The claim is unsupported.
- **p=83.**
  - The same four groups crashed with ERROR (the lead mentions only hesse). The same non-embedding explanation is plausible: 83 ≡ 2 mod 3, 83 ≡ 6 mod 7, 83 ≡ 3 mod 5.
  - Order 82: diag:82:0:1 and diag:82:1:3 through 1:23 are UNSAT. diag:82:1:2 timed out under cadical and was INFEASIBLE under CP-SAT (one reviewer re-confirmed this in about 5 s; it is not in cp83.txt). csd:41 timed out.
  - All 7 classes of diag:41 are UNKNOWN.
  - singer:19:1 is INFEASIBLE.
- **Calibration.** The catalogue finds cap 5 at p=43 instantly. Local search fails even where cap 5 exists (p=23 and p=31), so timeouts carry no information.

**(B) Heuristic (moment-conditioned first moment, fm2.py).**
- Model thresholds p_C: 11, 31, 79, 181, 373, 727, 1361 for C = 4 to 10. These were reproduced exactly, and the sign of log E changes only once for primes up to 260.
- The sample values of log E reproduce.
- The fits:
  - The model-threshold fit C ≈ 1.07·ln p + 1.4 uses only C = 4 to 7. Using all seven thresholds gives C ≈ 1.24·ln p + 0.76.
  - The fit "best known cap ≈ 1.04·ln p + 1.5" could not be reproduced. The reviewer got slopes from 0.83 to 1.00, depending on which primes were included.
- The table row "p ≤ 11: 4 (exact)" is wrong for p = 2 and 3, where c = 3.

### Verdicts
- **Logic: flawed.** The heuristic is set up correctly: the KL dual is right, the factorial second moment is right, and the conditioning cost is plausibly polynomial. The interpretive argument is unsound, however.
  - The claim "a plateau needs structured sets to beat e^{N|rate|}, and symmetry reaches only about e^110" ignores the lead's own cap-7 witness at p=197, which beats the model by about e^220.
  - The amount by which structure beats the model grows with p (about e^33, then e^110, then e^220). That undercuts the claimed asymmetry.
  - The model's thresholds are exceeded by known witnesses at C=5 (43 > 31) and at C=7 (197 > 181). The model is uncalibrated in both directions.
- **Compute: flawed.** The numbers that were recomputed do reproduce. But the exclusion bookkeeping is wrong in both directions, the ERROR rows are reported as UNSAT, the orders 4 to 12 claim has no log, and one fit is selectively chosen.
- **Novelty: known.**
  - The witnesses re-derive known bounds (repo, W4, plasma).
  - The heuristic recalibrates plasma's first-moment heuristic (binomial base instead of Poisson, exact factorial moment, exact ln C(N,s)); plasma's thresholds were about 23, 70, 168, 360 for C = 5 to 8. See PRIOR_ART.md, archive/plasma_index.md and dossier lead D19.
  - Plasma already reported Singer-orbit searches finding no cap 5 at p=47.

### Honest assessment
- **Does it advance #1159?** No. It gives at most weak, uncertified evidence that cap 5 fails at p=47 under symmetric constructions. That was already suggested by plasma.
  - The heuristic agrees in shape with the Θ(log q) upper bound and with the experts' lean toward "no", but it proves nothing.
  - The claim that the evidence favours Θ(log p) is overstated.
- **Publishable?** No.
  - The searches are uncertified and their coverage is incomplete.
  - The heuristic is a small variant of an unpublished but recorded prior heuristic.
  - The best-known-caps table depends on unread literature (Illés–Pisinger, q ≤ 607).
- **Next steps (in order):**
  1. Correct the bookkeeping in the result record.
  2. Prove or check non-embedding for PSL(2,7), A5 and the Hesse group at p = 47 and 83, so the ERROR rows can be retired legitimately.
  3. Certify the order ≥ 23 exclusions at p=47 with a DRAT-producing solver plus drat-trim.
  4. Calibrate the heuristic against exact counts of cap-4 sets for q ≤ 11 before giving it any predictive weight.
  5. Read the Illés–Pisinger and Béres–Illés tables.
  
  The lead's proposed "commit, push and dispatch a GitHub Actions job" requires the user's explicit approval. The workflow rules forbid it, and it was not done.
- **Process note.** The lead used about 55 CPU-min, over the ~30 CPU-min rule. It disclosed this.

---

## 2. W15-squareorder

### Outcome kind
Partial theorem (two elementary symmetry-restriction results) plus computational upper bounds.

### Statement

**(A) Computation (rigorous upper bounds).**
- **Q=25.** c(PG(2,25)) ≤ 5, so c(PG(2,25)) ∈ {4,5}, using the counting lower bound of 4 for q ≥ 5.
  - Witness: 63 points, line spectrum {1:231, 2:126, 3:147, 4:21, 5:126}.
  - It is a union of 9 orbits of the order-7 subgroup of the Kestenband factor Z_21 of the Singer group (Z_651 = Z_31 × Z_21).
- **Q=49.** c(PG(2,49)) ≤ 6, so c(PG(2,49)) ∈ {4,5,6}.
  - Witness: 152 points, line spectrum {1:608, 2:475, 3:285, 4:456, 5:399, 6:228}.
  - It is a union of 8 orbits of the order-19 subgroup of the Baer factor Z_57 (Z_2451 = Z_57 × Z_43).
- **Cap 4 at Q=25 is open.** The following are excluded by CP-SAT, uncertified and only for the stated symmetry classes:
  - order-7 Singer subgroup: INFEASIBLE (about 100 s, reproduced);
  - Singer subgroups of order ≥ 21: INFEASIBLE;
  - orders 3 and 7 combined with multipliers 5 or 25: INFEASIBLE;
  - order 3 with multiplier 125: UNKNOWN.
  
  The random cyclic-subgroup sweep is much thinner than its "≈113 INFEASIBLE / 52 UNKNOWN" count suggests. The two seeds produced identical runs, so it covers only 41 distinct cycle-type signatures (28 INFEASIBLE, 13 UNKNOWN).
- The full Kestenband group Z_21 at Q=25 is infeasible at every cap ≤ 5. At Q=49 the full Z_57 and Z_43 are infeasible at cap ≤ 6.
- Values track nearby primes: (23, 25, 29) → (5, 5, 5) and (47, 49, 53) → (6, 6, 7) on this method's bounds.

**(B) Lemma P** (any projective plane of order n, any C ≤ n−1).
- Hypotheses: S meets every line in 1 to C points, and K is a group of perspectivities with common centre V and axis a that leaves S invariant.
- Conclusion: |K| ≤ C.
- The extension to C = n holds for homologies only. For an elation with |S∩a| = n and V ∉ S, the only point of a outside S is V. Theorem T uses only homologies, so it is unaffected.

**(C) Theorem T** (PG(2,Q), any prime power Q, C ≤ Q).
- Setup: identify AG(2,Q) with F_{Q²}, and let F_{Q²}^* act by multiplication (order Q²−1, fixing O and ℓ∞).
- Conclusion: if H ≤ F_{Q²}^* preserves S, then |H| ≤ C².
- Consequences: unions of norm circles would need Q+1 ≤ C², and no construction from subgroups of unbounded order of this torus can work.
- Notation fix: the lead's "F_{Q²}^*/{1}" means F_{Q²}^* itself.

### Proofs (summary, checked by all three reviewers)
- **Lemma P.**
  1. Some P ∈ S lies off a ∪ {V}. Otherwise take R ∈ a∖S; every line through R other than a and RV misses S. This covers the elation case.
  2. A nontrivial perspectivity fixes only the points of a and V, so K acts semiregularly off a ∪ {V} and |KP| = |K|.
  3. KP ⊆ VP ∩ S, so |K| ≤ C.
  
  This uses only the definition of a perspectivity, so it holds in non-Desarguesian planes too.
- **Theorem T.**
  1. The image H̄ in F_{Q²}^*/F_Q^* (cyclic of order Q+1) acts regularly on ℓ∞, and S∩ℓ∞ is non-empty and H-invariant, so |H̄| ≤ C.
  2. The kernel H ∩ F_Q^* consists of homologies with centre O and axis ℓ∞, so Lemma P bounds it by C.
  3. Hence |H| ≤ C².
- **Computation.**
  - D25 and D49 are planar difference sets. One reviewer showed they equal the trace-zero Singer difference sets built from scratch, so they are Desarguesian.
  - The lead's verify.py independently builds coordinate PG(2,Q) and maps each witness across by an explicit affinity.

### Verdicts
- **Logic: holds.** Lemma P and Theorem T are complete and correct. The only minor issues are notation and the elation remark about C = n.
- **Compute: holds.** Witnesses, spectra, orbit structure and the key CP-SAT runs were reproduced. The random sweep is over-counted (see above), but it is labelled as evidence.
- **Novelty: holds, with caveats.**
  - The bounds c(PG(2,25)) ≤ 5 and c(PG(2,49)) ≤ 6 are UNKNOWN against the Illés–Pisinger annealing table (J. Heuristics 7 (2001); DIKU TR 97-13, q ≤ 607), which is paywalled and unread.
  - Lemma P and Theorem T are very likely folklore. No explicit statement was found, but the search was not exhaustive.

### Honest assessment
- **Does it advance #1159?** Only marginally.
  - It adds two (possibly new) upper-bound data points for square orders and shows that square order behaves like nearby primes.
  - The theorems rule out natural symmetry classes: large perspectivity groups and subgroups of unbounded order of the non-split torus.
  - They do not touch proper Singer sub-orbits, which is where every working construction lives, and they say nothing about the prime-order core.
- **Publishable?** Not alone.
  - The bounds could be a line in a computational table if Illés–Pisinger does not already list them.
  - Lemma P and Theorem T could serve as a remark in a paper on symmetry obstructions, for example alongside the dossier's Prop L and Theorem A.
- **Next steps:**
  1. Read the Illés–Pisinger table for q = 25 and 49 before claiming novelty.
  2. Attack cap 4 in PG(2,25) with non-cyclic groups that contain no perspectivity subgroup of order > 4 (Frobenius-twisted elements, PGL(2,25) acting on a conic), or with an exhaustive cube split as was done for q=13.
  3. Try a Weil-sum log lower bound for unions of t orbits of split-torus subgroups {diag(a, a^k, 1)} with fixed k. This would extend Asgarli–Ghioca–Yip (arXiv 2510.15332) beyond bounded degree, and it is the most mathematically interesting item.
  4. Compute c(Hall(25)) for a non-Desarguesian comparison.

---

## 3. Bottom line
- **SOLID:** W15-squareorder only. It has two elementary rigorous restriction results and two verified upper bounds of unknown novelty.
- **Not SOLID:** W15-growth. Its witnesses are valid but known, its search bookkeeping is wrong, and its heuristic is a known variant whose interpretation contradicts its own data.
- Neither lead changes the status of #1159.
- The "no" answer (unbounded, roughly log p) remains the expected one, but nothing here proves it.

### Key files
- ./W15-growth/log47_5.txt, cp47.txt, log83_6.txt, cp83.txt, fm2.py, wit/
- ./W15-squareorder/wit_Q25_C5_k7_m1.txt, wit_Q49_C6_k19_m1.txt, verify.py, orbsat.py, run1.out, run2.out
- Reviewer checkers:
  - ./ref_W15-growth_1/
  - ./ref_W15-growth_2/chk.py
  - ./ref_W15-squareorder_0/chk.py
  - ./ref_W15-squareorder_1/chk.py
