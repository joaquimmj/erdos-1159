# Memo: leads B02, B03, B20, E01 (Erdős #1159), 2026-12-10

## Résumé (français)

Aucun des quatre leads ne résout #1159, dans un sens comme dans l'autre. Aucune valeur connue de c(Π) n'a changé.

Une précision sur « SOLIDE » : ce statut exige logic = holds **et** compute = holds. Dans les quatre leads, les preuves mathématiques ont été jugées correctes par tous les vérificateurs. Les deux leads non SOLIDES le sont uniquement à cause d'affirmations numériques ou annexes fausses.

| Lead | Type | logic | compute | novelty | SOLIDE ? |
|---|---|---|---|---|---|
| B02 | théorème partiel (barrière des processus aléatoires) | holds | **flawed** | holds (non trouvé ; ingrédients probablement folklore) | **Non** (théorèmes OK, chiffres à corriger) |
| B03 | théorème partiel (réduction absorption ⇔ phase bulk) | holds | holds | holds (Thm 1 / Cor 2 / Prop 3 non trouvés ; Prop 4 = connu) | **Oui** |
| B20 | obstruction (ensembles H-invariants dans PG(2,q²)) | holds | holds | holds (Thm B probablement nouveau, Thm A peut-être folklore) | **Oui** (portée étroite) |
| E01 | théorème partiel (affine ↔ projectif, robustesse par suppression) | holds | **flawed** | holds (non trouvé) | **Non** tel qu'énoncé. Version corrigée (q ≥ 6 ; p impair) : oui |

**Ce qui compte le plus pour #1159**

1. **B03, Corollaire 2.** #1159 est vrai si et seulement s'il existe K et δ > 0 fixes tels que e_K(Π) ≤ q^{1−δ}. Autrement dit : la phase de « réparation » est gratuite, et toute la difficulté est dans la phase « bulk ».
   - Une réponse négative impose donc une **sursaturation** : e_K ≥ q^{1−o(1)} pour tout K fixe. C'est une cible quantitative nette pour la piste A.
   - Question ouverte isolée par B03 : e*(k) = Ω(q) pour un k fixe ? Un « non » donnerait une réponse négative à #1159.
2. **B02, Théorème D.** Toute construction positive (« oui ») doit tirer au moins la moitié de son budget logarithmique ln q de points qui sont au moins ln q/(2C) fois plus efficaces qu'un drapeau vide uniforme. C'est une contrainte de conception : il faut des configurations partielles très colinéaires.
   - Le Théorème A prouve la barrière O13 (coût Ω(log q)), mais **seulement** pour les processus « K-spread ».
3. **B20** ferme rigoureusement la route symétrique la plus naturelle en caractéristique croissante : les unions d'orbites du sous-groupe de Singer d'ordre q²−q+1 dans PG(2,q²) ont un cap Θ(log q).
4. **E01** : |c(AG(2,q)) − c(PG(2,q))| ≤ 2. Il donne aussi une réduction précise de la version « designs » (Er81) à #1159 pour les plans flag-transitifs.

**Publiable ?** Pas séparément en l'état. Ces résultats peuvent toutefois être regroupés dans une note sur les « réductions et obstructions » : B03 Cor 2 + Prop 3, B02 Thm A/D, B20 Thm A/B, E01 Thm A/B. Il faudrait d'abord une vérification de nouveauté par un spécialiste, notamment pour B20 Thm A (Kestenband / Ebert / Cossidente) et pour le folklore autour de B02 et B03 Thm 1.

**Prochaines étapes prioritaires**
- (a) Chercher des certificats e*(k) < ∞ à petit q : des familles de lignes qu'on ne peut pas bloquer avec un cap 3 ou 4, par MILP/SAT jusqu'à q ≤ 31.
- (b) Mesurer de façon fiable la croissance de e_4(p) et e_5(p).
- (c) Corriger les chiffres de B02 et E01.

---

## English details

Reminder of scope: nothing below decides #1159 or changes any known value of c(Π). For every lead, all three verifiers judged the mathematical proofs correct. The "flawed" compute verdicts concern supporting numbers and side claims only.

### B02: random greedy capped-blocking process; coupon-collector barrier O13

**Kind:** partial theorem.

**Statement (condensed)**
- **Lemma 1** (exact identities, valid in every plane): Σe_P = (q+1)E, Σe_P² = E(E+q), and Σ_{P∈L} e_P = E+q. Also e_P = q+1−t+c_P.
- **Theorem A.** Take any sequential process that is K_t-spread (its law has density ≤ K_t relative to the uniform empty flag), or more generally satisfies hypothesis (H). Then P(τ < ∞ and Σ_{t≤τ} K_t ≤ (1−ε)(q+1) ln q) ≤ q^{−ε²/25}. For constant K this gives average load ≥ (1−ε) ln q / K.
- **Proposition B.** The bound is sharp at K = 1. The quantity (E_t+q)((q+1)/q)^t is a martingale, E[((q+1)/q)^τ] = (q+1)²/q, and τ = (1+o(1)) q ln q.
- **Corollary C.** The capped random process satisfies (H) with K_t = (q+1)h_t. Bounding h_t is still open.
- **Theorem D** (deterministic budget for any order of any blocking set). Σ D_t = ln((q+1)²/q). Points with efficiency greater than ln q/(2C) must account for at least (1/2 − o(1)) ln q of that budget.
- **Computations.** Smallest cap C* for capped random is 8–13 for p = 31…401, so C*/ln p ≈ 2.2–2.3. Greedy gives C*/ln p ≈ 1.75–2.04.

**Verdicts**
- **logic: holds.** Every step was checked: the u ≤ 3/5 bound, the log inequality, the stopping times, Freedman, optional stopping, and the telescoping. Nothing Desarguesian is used.
  - Caveats: "turns O13 into a theorem" overstates the scope. The result covers bounded-spread processes only. Max-e_P greedy is not covered, and capped-random B02 is covered only conditionally on h_t.
  - The claim "pseudorandom intermediate configurations have max e_P ≈ average" is a heuristic.
- **compute: flawed.**
  - "K_eff ≤ 1.006 at every checkpoint" is **false**. Rerunning proc.c with the sweep's own seeds gives max K_eff up to about 1.12 (p=31, C=7: 1.117; p=101, C=10: 1.116).
  - Greedy K_eff reaches 2.36–2.67, not "≈ 2.3".
  - sweep.sh reads the wrong awk fields. sweep0/1.txt print raw t and the max load in place of |S|/(p ln p) and K_eff, so the quoted statistics are not backed by the evidence files.
  - Confirmed on rerun: the C* values, |S|/(p ln p) (1.049, 1.008, 1.007 for random; 0.65–0.72 for greedy), the coordinatisation, and Lemma 1 / Theorem D on PG(2,5), PG(2,7) and PG(2,11).
- **novelty: holds.** No source states a K-spread lower bound or the budget identity. The ingredients (coupon collector, the double count, Freedman) are classical, so the result is likely partly folklore.

**SOLID:** NO under the rule, because compute is flawed. The theorems themselves (Lemma 1, A, B, C, D) are correct as stated. The numerical support for the conjecture "K_eff ≤ 1+o(1)" is overstated.

**Assessment**
- **Does it advance #1159?** Only as an obstruction to a class of constructions. Theorem D is the most useful piece: it is a necessary condition that any "yes" construction must meet.
- **Publishable?** Not alone, since it is likely folklore-adjacent. It could be a section of a combined note.
- **Next steps:**
  1. Fix the sweep.sh fields and restate the K_eff numbers, separating the run-average from the max and separating bulk from tail.
  2. Try to prove K_eff ≤ 1+o(1) over the bulk (E ≫ q·polylog q) for capped random.
  3. Measure the efficiency profile ρ_t of the known optimal cap-5 sets at p = 13–29, built in their best order, to see what Theorem D's "efficient points" look like in practice.

### B03: absorption for bounded-cap blocking

**Kind:** partial theorem (a reduction).

**Statement (condensed)**
- **Theorem 1.** In every plane of order q ≥ 6 with k ≥ 5, any set of at most q^{1−1/k} lines can be blocked by a set T with |T| ≤ |E| and cap k. The proof is a deterministic derandomised greedy that forbids full lines, using a pessimistic estimator Φ_0 ≤ ⌊(q+1)/2⌋.
- **Corollary 2.** A cap-K set leaving ≤ q^{1−1/k} empty lines gives c ≤ K+k. Hence **#1159 ⇔ ∃ K, δ: e_K(Π) ≤ q^{1−δ}**. Contrapositive (supersaturation): if c(Π_n) → ∞, then e_K(Π_n) ≥ q_n^{1−o(1)} for every fixed K.
- **Proposition 3.** About √(2q) ≤ e*(2) ≤ 3q+1. The upper bound comes from the 3q+1 lines through three collinear points; the bound actually shown is ≤ 3q.
- **Proposition 4.** Iterating a cap-a piece that misses a fraction μ of lines, then applying Theorem 1, gives c ≤ (a/ln(1/μ))(1+1/k) ln q + k. Conics give a/ln(1/μ) ≈ 2.885 and cubics ≈ 2.731.
- **Computations.** The estimator thresholds are confirmed. The e_4(p) heuristic upper bounds rise from 5 to 127 for p = 13…31; they are unreliable. Additive completion costs +1 to +2 on the cap at linear leftovers.

**Verdicts**
- **logic: holds.** The proofs are complete and use only incidence axioms plus Bose and Qvist (which are combinatorial).
  - Overclaims: the title "iterating a fixed piece costs Θ(log q)" and "fixed-piece schemes only save μ_a per round" are **not proved**. The averaging argument gives only an upper bound for one particular scheme.
  - "Conflict-free hypergraph matching gives the same threshold" and "Poisson-maximum barrier at linear leftovers" are heuristics.
- **compute: holds.** All thresholds were recomputed exactly (q=31: 8/13/20/26/39; q=10007: 335/1800/5465). The pessimistic-estimator algorithm was rerun with assertions on adversarial E. The 3q+1 family was confirmed infeasible for cap 2 at q = 3, 5, 7, 11. The conic and cubic fractions were confirmed, all 19 saved sets were re-verified, and the leftover MILPs at p = 13, 17, 19 match.
- **novelty: holds, with a caveat.** Theorem 1, Corollary 2 in its q^{1−δ} form, and Proposition 3 were not found. The dossier has only the weaker "e_C = 0" equivalence (A13/E11). **Proposition 4 is known**:
  - the conic case is Abbott–Liu 1985;
  - the curve version is Asgarli–Ghioca–Yip, arXiv 2510.15332 (Thm 3.1 via Entin; Thm 1.4/5.1);
  - so it must not be claimed as new.
  - Side note: AGY quote ESS as giving constant 2e, and the "ESS constant e" comparison depends on an unreviewed "Heinz e" improvement.
  - Theorem 1 is a routine Raghavan / conditional-expectation argument and may well be folklore.

**SOLID: YES** for Theorem 1, Corollary 2 and Proposition 3, with novelty unconfirmed. Proposition 4 is correct but known.

**Assessment**
- **Does it advance #1159?** It is the cleanest structural statement in this batch. It shows the "repair" phase is free and moves the whole problem into the bulk.
  - A "no" answer must prove e_K ≥ q^{1−o(1)} (supersaturation).
  - A "yes" answer needs a non-local bulk construction.
  - It also isolates a sharper intermediate question, e*(k) = Ω(q). A family of O(q) lines that needs an unbounded cap would **prove the negative answer**.
- **Publishable?** Possibly, as part of a note on reductions. It needs a folklore check of Theorem 1, and the Proposition 4 overclaim must be removed.
- **Next steps:**
  - (a) Search for small-q certificates by SAT/MILP for q ≤ 31: minimal line sets that cannot be blocked with cap 3 or cap 4. Track how their size scales with q.
  - (b) Get reliable e_4(p) and e_5(p) by seeding with Singer-orbit and structured sets. Test whether log e_K / log p tends to 2 or stays ≤ 1.
  - (c) Restate Proposition 4 honestly, as an upper bound for one scheme.

### B20 (with B24/B10/B19): bounded c for almost all primes / growing characteristic

**Kind:** obstruction. No positive B20 statement was proved.

**Statement (condensed)**
- **Theorem A** (q odd). The orbits O_P of the Singer subgroup H of order q²−q+1 in PG(2,q²) are the Kestenband arcs. They are indexed by P ∈ PG(2,q) and satisfy |l ∩ O_P| = 1 + η(F_l(P)), where {F_l} is a Singer orbit of nondegenerate conics. The proof projects the elliptic quadric of 2×2 Hermitian matrices.
- **Theorem B** (q odd). An H-invariant blocking set needs k ≥ (1/2) log₂ q − log₂ log₂ q − O(1) orbits, which forces cap ≥ (1/2 − o(1)) log₂ q. Random choice gives cap ≤ 2k with k ≈ 2 log₂ q. So the optimal cap in this class is Θ(log q). The proof uses the Weil bound along a pencil.
- **Exact MILP:** optimal H-invariant caps are 4, 4, 6, 7, 8, 8, 8 for Q = 9, 16, 25, 49, 64, 81, 121.

**Verdicts**
- **logic: holds.**
  - There is a cosmetic sign typo: the indicator should be Π(1−η_P)/2, not Π(1+η_P)/2. It does not affect the bound, because only |S_J| is used.
  - |X| should be counted over geometric points (Bézout over the algebraic closure).
  - The stabiliser step gcd(q²+q+1, q(q²−1)) | 3 and the "exactly-2 is impossible" non-integrality argument are correct.
- **compute: holds.** Independent field and Singer code confirms Theorem A's conic, internal and external weights for q = 3, 5, 7, 9, 11. For even q (which the theorem excludes) the weight-1 orbits are the points of a line. The optimal caps were confirmed exhaustively for Q = 9 and 16, and by MILP with witness checks for the rest. Q=16 sub-orbit unions reach cap 4, which equals c(PG(2,16)).
- **novelty: holds, with caveats.** Theorem A's conic description was not found in Kestenband, Storme–Van Maldeghem, arXiv 0909.5669 or 1705.10940. It may be folklore in the Ebert/Cossidente partition literature; Coykendall 2001 and Fisher–Hirschfeld–Thas were not read in full. Theorem B is probably new, but minor.

**SOLID: YES.** The scope is narrow: one symmetric class in Desarguesian PG(2,q²), q odd.

**Assessment**
- **Does it advance #1159?** Only as a rigorous instance of principle A01/O3 (symmetric or definable families give Θ(log q)), in the one setting where definability alone does not exclude bounded caps. It says nothing about c(PG(2,p)) or about "almost all primes". The B20 routes listed in the significance section (non-residue runs, the additive complement of the squares, small factors of p²+p+1) are heuristic dead ends, not theorems.
- **Publishable?** Theorem A, as a short note on Kestenband arcs, if a specialist confirms it is new. Theorem B is a corollary-level remark.
- **Next steps:**
  - Novelty check against Ebert 1985, Cossidente, Coykendall 2001 and Fisher–Hirschfeld–Thas.
  - Run the MILP over all Singer subgroups of PG(2,p), p ≤ 200, to get a table of the best symmetric caps.
  - Literature check of side remark 3. It is **unverified**: it says a "yes" answer (even the weak form) forces Ω(q)-size (k,C)-arcs in every plane, which may be a classical open problem.

### E01: design version near √v reduced to near-planes (affine and deletion transfers)

**Kind:** partial theorem.

**Statement (condensed)**
- **Theorem A.**
  - (i) c(Π) ≤ c(Π∖ℓ) + 1 in every plane.
  - (ii) c(PG(2,q)) − 1 ≤ c(AG(2,q)) ≤ c(PG(2,q)) + 2. The upper bound comes from replacing the tangent point by a conic tangent to ℓ∞.
- **Theorem B** (Π flag-transitive, C = c(Π), X any deleted set).
  - (B1) Σ(|X∩ℓ|/(q+1))^r < 1 implies c(Π;X) ≤ rC. So K ≤ q^{1−ε} gives cap ≤ (⌊2/ε⌋+1)C.
  - (B2) q+1 > K + (K²−2)(K²−3)/2 implies cap ≤ 2C+2.
  - (B3) |X|·s < N implies cap ≤ C.
- **Corollary C.** A PBD embedded in a flag-transitive plane, with blocks ≥ m+1−K, has cap ≤ 2c(Π)+2. Unconditional instances: ≤ 10 from PG(2,3^r), ≤ 14 from PG(2,2^r), ≤ 2p+4 from PG(2,p^r).
- **Computations.** By SAT: c(AG(2,2)) = 2, c(AG(2,3)) = 3, c(AG(2,5)) = 4, c(AG(2,7)) = 4, and c(AG(2,13)) ≤ 5. c(AG(2,11)) is undecided.

**Verdicts**
- **logic: holds.** All of A, B1–B3 and C are proved. B1 actually holds for all q, not just asymptotically.
  - Caveat: the instances in C need q ≥ K + (K²−2)(K²−3)/2, which is not stated.
  - Caveat: the "equivalence" in the significance section is trivial in one direction, and the h term is not shown to be bounded.
- **compute: flawed.**
  1. The claim "the cap-3 counting discriminant is negative for q ≥ 5" is **false at q = 5**: −3q²+12q+16 = 1 there. So the counting argument gives c(AG(2,q)) ≥ 4 only for q ≥ 6. The case q = 5 rests on SAT, which was independently confirmed.
  2. "From PG(2,p^r): cap ≤ 2p+4" relies on Boros's bound c ≤ p+1, which holds for **p odd only**. For p = 2 the proved bound is 14.
  3. Minor: Bruen–Fisher is stated for r ≥ 2. This is harmless.
  - Everything else was reproduced: the Theorem A construction caps 6, 7, 7, 8, 8; the B1/B2 bad-line counts; the line-deletion caps 5, 5, 6, 6, 6, 7; and all the SAT values (an independent 33-point witness for AG(2,13) at cap 5).
- **novelty: holds.** No prior AG-versus-PG cap transfer or deletion-robustness statement was found. Dossier E03 lists the affine question as open. The arguments are elementary and may be folklore. Alon's remark191 and erdosproblems.com/664 could not be reached in this session.

**SOLID:** NO as stated, because compute is flawed. With the two corrections (counting bound for q ≥ 6; the 2p+4 instance for p odd), the theorems are sound.

**Assessment**
- **Does it advance #1159?** Indirectly.
  - It settles E03 up to ±2: the affine version is equivalent to the projective one for Desarguesian planes.
  - It shows that any Er81 / Alon-Conjecture-3.2 counterexample obtained by deleting points from PG(2,q) must delete q^{1−o(1)} points on some line, unless c(PG(2,q)) is itself unbounded. That locates E02 in the K ≈ δq regime.
  - It does not reach non-Desarguesian planes. Flag-transitive finite planes are Desarguesian, up to a hypothetical prime-order Frobenius case.
- **Publishable?** Only as part of a combined note.
- **Next steps:**
  - Make the two corrections.
  - Prove c(Π∖ℓ) ≤ f(c(Π)) without symmetry. This needs a bounded-load transversal of the tangents at a point, a weak form of oval existence.
  - Verify the exact Shrikhande–Singhi embedding statement.
  - Decide c(AG(2,11)) ∈ {4, 5}.

### Cross-lead synthesis

The four leads converge on one picture:
- **Local, random, symmetric or algebraic constructions cost Θ(log q).** B02 shows this for spread processes, B20 for H-invariant sets, B03 Prop 4 for iterated pieces (upper bound only), and E01 B1 for K ≈ δq.
- **The repair phase is free** (B03 Theorem 1).
- So #1159 is exactly a question about the bulk: is e_K ≤ q^{1−δ}?
  - "Yes" would need highly collinear, non-pseudorandom partial sets (B02 Theorem D).
  - "No" would need supersaturation, e_K ≥ q^{1−o(1)}.

The most concrete new target for a **negative** answer is B03's e*(k) = Ω(q) question: find families of about q lines that cannot be blocked with a bounded cap. This should be attacked computationally next.

### Evidence files
- **B02:** `/tmp/claude-0/s/421344227245/scratchpad/atk/B02/{proc.c, sweep.sh, sweep0.txt, sweep1.txt}`. Refutation scripts: `/tmp/claude-0/s/421344227245/scratchpad/atk/ref_B02_1/{chk.sh, lem.py, out0.txt}`.
- **B03:** `/tmp/claude-0/s/421344227245/scratchpad/atk/B03/{estimator.py, finish.py, eK.c, curves.py, results_B03.txt, resK4.txt, resK5.txt}`. Checks: `/tmp/claude-0/s/421344227245/scratchpad/atk/ref_B03_1/`.
- **B20:** `/tmp/claude-0/s/421344227245/scratchpad/atk/B20/{singer.py, orbits.py, arcorb.py, conic_check2.py, arc_8_13.txt}`. Checks: `/tmp/claude-0/s/421344227245/scratchpad/atk/ref_B20_1/`.
- **E01:** `/tmp/claude-0/s/421344227245/scratchpad/atk/E01/{verify_thms.py, affcheck.py, sat_cap.py, ag_only.py, geom.py}`. Checks: `/tmp/claude-0/s/421344227245/scratchpad/atk/ref_E01_1/{indep.py, sat2.py}`.
