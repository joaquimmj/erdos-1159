# Memo W12: W12-otherfamily, W12-kahn, W12-alon32 (Erdős #1159)

Date: 2026-12-10. Working rule: a result is SOLID only if logic = holds AND compute = holds. Novelty is tracked separately.

---

## Résumé (français)

**Pas de percée.** Aucune des trois pistes ne fait bouger c(PG(2,p)) dans un sens ou dans l'autre. Elles apportent trois **obstructions rigoureuses** qui disent où les méthodes échouent, et elles corrigent le cadrage du problème.

| Piste | Type | Logique | Calcul | Nouveauté (vérif.) | SOLIDE ? | Nouveauté (statut) |
|---|---|---|---|---|---|---|
| W12-otherfamily | théorème partiel (obstruction) | holds | holds | holds (en partie connu) | **OUI** | partielle : les comptes (0,1,2) sont connus (Davydov–Giulietti–Marcugini–Pambianco, Prop. 5.14). La Prop. L est standard. La description par coniques et la borne inférieure en log q ne figurent pas dans les sources consultées : nouveauté **inconnue** (Kestenband 1989, Bonisoli–Rinaldi, Baker–Wantz non lus). |
| W12-kahn | théorème partiel (barrière) | holds | holds | **known** | **OUI (mais dérivé)** | Le Théorème R reprend l'argument d'Alon pour #664 (remark191), avec la probabilité de conservation laissée libre jusqu'à ρ → 1. Ce n'est **pas nouveau** en substance. La Prop. U et le Lemme N sont élémentaires. |
| W12-alon32 | théorème partiel (obstruction + réduction) | **flawed** | holds | holds | **NON tel qu'énoncé** | La partie corrigée est récupérable. Th. A : nouveauté inconnue pour la formulation « obstruction ». Th. B : connu (arXiv 2502.00549). Lemme 1 : folklore. |

**Ce qu'on retient.**
1. **Recadrage (W12-otherfamily).** Toutes les familles infinies de plans connues pour avoir c borné ont une **caractéristique bornée**. Le cœur ouvert est donc la **grande caractéristique p**, pour tout exposant h, et pas seulement l'ordre premier. Les constructions à base de sous-structures (ensembles linéaires sur un sous-corps, sous-plans de Baer, unions d'arcs de Singer dans PG(2,q²)) ont toutes un cap qui tend vers l'infini. Les unions d'arcs de Kestenband ont un cap Θ(log q) (Théorème A, démontré via des sommes de Weil).
2. **Barrière de robustesse (W12-kahn).** Une preuve « c ≤ C » qui n'utilise pas la structure particulière du plan doit casser dès qu'on supprime une fraction aléatoire q^{−1/C} des drapeaux. Elle doit donc utiliser les axiomes du plan avec une précision polynomiale. C'est essentiellement l'argument d'Alon (#664), réglé dans le régime des quasi-plans. La recherche locale donne C_alg ≈ 2,1·ln p − 1,2 pour p ≤ 211, ce qui ne permet pas de trancher entre O(1) et Θ(log p).
3. **Conjecture 3.2 d'Alon (W12-alon32).** Le premier moment sur les ensembles bloquants minimaux échoue à toute densité ≥ q^{−2/3+ε}. La version « cap », la seule dont Er81 a besoin, se réduit exactement à une borne de rigidité/entropie sur M_C(Π,s). **Deux affirmations doivent être retirées.**
   - « L'échec vient uniquement des cœurs » est faux à l'échelle q·log q : des ensembles minimaux étalés de taille ≤ 3q ln q font déjà exploser le premier moment.
   - « Le Th. B est la meilleure borne connue » est faux pour q = p premier. La borne de Blokhuis, 3(p+1)/2, fait mieux.

**Publiable ?**
- Le Théorème A de W12-otherfamily, après une vérification bibliographique et une rédaction complète de l'identité discriminant/quartique, pourrait faire une note courte (obstruction pour une classe naturelle de constructions). C'est l'élément le plus original des trois.
- W12-kahn n'est pas publiable seul, car il dérive d'Alon. Au mieux une remarque.
- W12-alon32 n'est pas publiable en l'état. La Prop. C et la conjecture de rigidité sont la bonne cible, mais rien n'est encore démontré.

**Prochaine étape prioritaire.**
- (a) Vérifier l'antériorité de Kestenband 1989, Bonisoli–Rinaldi et Baker–Wantz pour le Th. A(i).
- (b) Démontrer la rigidité des ensembles bloquants de cap 4 (M_4 ≤ |PΓL|·2^{o(q)}). Cela donnerait le premier cas rigoureux du phénomène d'Alon (c(Π|R) ≥ 5 avec forte probabilité).
- (c) Réécrire la section 01 §3 du dossier : « cœur ouvert = grande caractéristique ».

---

## English details

### Lead 1: W12-otherfamily (A24/B24/E04/E16)

**Outcome kind:** partial-theorem (obstruction for structured constructions, plus a reframing).

**Statement.**
- **(0) Framing (not a theorem).** Every infinite family of planes known to have bounded c has bounded characteristic:
  - Bruen–Fisher: c(PG(2,3^h)) = 4.
  - Illés–Szőnyi–Wettl: c(PG(2,2^h)) ≤ 6.
  - Boros: c(PG(2,p^h)) ≤ p+1.
  - Translation planes (claim by 1337isnot1337, review pending): the cap depends on p.

  No family of order p^h with p → ∞ is known to have bounded c. This covers PG(2,p²), Hall, André, semifield, Hughes and Figueroa planes. So the open core is **large characteristic**, not just prime order.
- **(1) Proposition L.** Suppose S ⊂ PG(2,p^h) contains an F_{p^e}-linear set with ≥ 2 points. Then some line meets S in ≥ p^e+1 points.
- **(2) Theorem A (q odd).** Setting: PG(2,q²), H is the Singer subgroup of order q²−q+1, and its orbits are the Kestenband arcs A_P, labelled by P ∈ PG(2,q) through N_{F_{q^6}/F_{q^3}}.
  - **(i)** For every line l there is a line V of PG(2,q) such that |l ∩ A_P| is:
    - 1 if P lies on the conic C_V = {u²};
    - 0 if P is external (P = uw);
    - 2 if P is internal.
  - **(ii)** Weil sums applied to a squarefree product of 4|J| linear forms give the following. If t ≤ (½)log₂ q − log₂log₂ q − O(1), any union of t arcs misses some line. Hence a blocking union of arcs has cap ≥ (½ − o(1))·log₂ q. Random unions give O(log q), so the class has cap Θ(log q).
- **(3) Exact minima** (min t, min cap): q=3: (3,4); q=4: (3,4); q=5: (4,6); q=7: (4,7); q=8: (4,8); q=9: (4,8); q=11: (4,8); q=13: (5,8). At q=101 the heuristic gives t ≤ 10, and the referee found 9.

**Verdicts.**
- **Logic: holds.** Every step was re-derived:
  - Prop. L: the distinct-points argument.
  - A(i): the 2-to-1 count via PGL(2,q)-transitivity.
  - A(ii): the discriminant Δ is a Heron-type product, the conjugate factors have no k-points, distinct z give non-proportional factors, and the character-sum and counting steps check out.

  Minor caveats:
  - (a) The extension of Prop. L to non-Desarguesian translation planes is not proved. The affine analogue gives p^e points, which is still unbounded.
  - (b) The random upper bound O(log q) was asserted. It is easy (a union bound over the q²+q+1 line patterns) and should be written out.
  - (c) Part (0) is a reading of the literature, not a theorem.
- **Compute: holds.** An independent rebuild of F_{q^6} confirmed A(i) for q = 3, 4, 5, 7, 8, 9, 11, 13; the pattern also holds for even q. The table was reproduced exactly with CP-SAT, all OPTIMAL. At q=13, an exhaustive search over 988,260 four-sets shows **t = 5 is optimal**, which is stronger than the lead claimed. The near-independence of the external sets was checked numerically.
  - Residual gap: the identity "z external ⇔ η(−F_z(ρ)) = 1" rests on a sketched Cauchy–Binet derivation plus brute-force checks at q = 7 and 11. It must be written out in full.
- **Novelty: holds (partially known).**
  - The (0,1,2) counts per line are in Davydov–Giulietti–Marcugini–Pambianco (arXiv:0909.5669, Prop. 5.14) and must be credited.
  - Prop. L is a standard fact about linear sets (Polverino; Lavrauw–Van de Voorde).
  - The conic/internal/external description and the log₂ q lower bound were not found in the sources searched. Kestenband 1989, Bonisoli–Rinaldi, Baker–Wantz, Storme–Van Maldeghem and Coykendall–Dover were unreachable or unread. **Novelty: unknown.**

**SOLID: YES**, with the caveats above. Novelty of Theorem A is unknown and partly anticipated.

**Assessment.**
- **Advances #1159?** Only negatively. It rules out the natural "square-order substructure" route to bounded c, and it corrects the framing: PG(2,p²), Hall(p²) and Hughes(p²) are as open as PG(2,p). It does not settle #1159.
- **Publishable?** Possibly as a short note on "blocking unions of Kestenband arcs have cap Θ(log q)", conditional on (1) a priority check and (2) a full write-up of the discriminant identity. It is the most original item in this batch.
- **Next step:**
  1. Check the literature priority for A(i).
  2. Write out the discriminant identity in full.
  3. Extend to q even (additive characters) and to orbits of proper subgroups H' < H.
  4. Compute c(PG(2,25)) and c(Hall(25)) exactly.
  5. Update dossier 01 §3.

Evidence:
- Lead scripts: ./W12-otherfamily/ (singer.py, arcs.py, arcunion.py, conicmodel.py, modelsolve.py, cyc.py, cover.py, quartic.py, checksign.py).
- First referee: ./ref_W12-otherfamily_1/ (direct.py, solve.py, t4b.py, indep.py, m101.py, gf.py).
- Second referee: ./ref_W12-otherfamily_2/check_i.py.
- Process note: a referee briefly wrote and then deleted a stray file /home/user/erdos-1159/solve.py in the repo. Nothing else in the repo was touched.

---

### Lead 2: W12-kahn (B09 Kahn template, B03 absorption, B05 log barrier)

**Outcome kind:** partial-theorem (barriers for plane-independent random methods). The lead itself states "No breakthrough".

**Statement.**
- **Theorem R (any plane).** Let H_δ be the plane with each flag deleted independently with probability δ, and ρ = 1−δ ≥ q^{−ε/3}. Then whp every transversal of H_δ has max load > (1−ε)²·ρ·ln q/ln(1/δ). Special cases:
  - fixed δ gives c ≥ c_δ·ln q (δ = 0.01 gives ≈ 0.21·ln q);
  - δ = 1/ln q gives c ≥ ln q/ln ln q;
  - δ = q^{−a} gives c > C whenever a < 1/C, even though H_δ is then a (1−o(1))-approximate plane.
- **Proposition U.** If Π has m disjoint (1,C₀)-sets, then c(H_δ) ≤ mC₀ with probability ≥ 1 − Nδ^m. So the 1/a threshold has the right order.
- **Lemma N.** After a uniform random point layer, the residual empty lines are seen uniformly by all points: e_P ~ Bin exactly, and the mean residual load of any adaptively chosen T is uniform. So nibbles started from a uniform layer stay in the "spread" regime and give Θ(log q).
- **Computation.** Weighted local search on PG(2,p) gives C_alg = 6, 7, 8, 9, 10 at p = 31, 61, 101, 151, 211, i.e. ≈ 2.1·ln p − 1.2. Thinned structures at ρ = 0.9 and ρ = 0.5 come out lower. The cap-5 penalty plateaus at ≈ 0.65p–0.98p. The naive annealed model is unreliable at these sizes.

**Verdicts.**
- **Logic: holds.**
  - Theorem R: the Jensen, counting, Chernoff and union-bound steps all check, and nothing Desarguesian is used.
  - Prop. U is correct and conditional on the disjoint sets existing.
  - Lemma N is true, but its constants are sloppy. With η = √(3 ln N/μ), the crude Chernoff bound plus a union bound gives failure probability ≈ 1. This is fixed by sharper tails or a larger constant in η, and it needs K ≳ 54. The lemma controls only **mean** residual loads, not maximum loads, so "adaptivity erased" overstates it.
  - The "meta-theorem" (a positive proof "must use the pencil identity") is interpretation, not a theorem.
- **Compute: holds.**
  - All 15 ρ=1 witnesses were independently verified as [1,C]-sets.
  - The sweeps and the fm2/fmV numbers were reproduced. The fit is 2.07·ln p − 1.31.
  - The referee ran its own 120-s cap-5 runs: 93 at p=101 and 205 at p=211, consistent with "no improvement".
  - Caveat: the search is non-monotone in the cap (at p=101, cap 6 reaches penalty 337 against 94 at cap 5). So the "glassy floor" is algorithmic, not structural.
- **Novelty: known.** Theorem R is Alon's counterexample argument for Erdős #664 (remark191, random line subsets of PG(2,q)), which is already in the dossier as O2/E02/B06. Only the explicit near-plane regimes (ρ → 1, δ = q^{−a}) and Prop. U are re-parametrisations not found stated. Lemma N is folklore-level.

**SOLID: YES** (logic and compute both hold), but **derivative**. Cite it as "Alon's #664 argument, extended to keep-probability ρ → 1".

**Assessment.**
- **Advances #1159?** No. It sharpens the known barrier, giving the precision principle q^{−1/C}: a positive proof must use the plane axioms, at polynomial precision. It also explains why nibble and Kahn-type methods stall at Θ(log q). The remaining loophole is a nibble or conflict-free-matching theorem whose hypotheses include "all but q^{−ε} of line pairs meet" plus the exact pencil identity.
- **Publishable?** Not on its own. At most a remark in a survey or paper section.
- **Next step:**
  - (i) Try to build (1−q^{−a})-approximate planes that keep **exact pencil identities** and have c ≥ f(a)·ln q. That would close the loophole.
  - (ii) Run longer local search at cap 5–6 for p ≤ 400, to see whether the violation floor stays ≤ αp with α < 1. By the W2 amplification this would suggest c ≤ 2K. It is only a signal, not a proof.

Evidence:
- Lead files: ./W12-kahn/ (ls2.c, sweep.sh, sw_a.txt, sw_b.txt, e5.txt, e6.txt, e5t.txt, l61.txt, l101.txt, fm2.py, fmV.py, fmV2.py, fmV2.txt, ver.py, sol_p211_C10_r1.00.txt, sol_p151_C9_r1.00.txt).
- Referee checker: ./ref_W12-kahn_1/chk.py.

---

### Lead 3: W12-alon32 (dossier E02, ranked-plan rank 3)

**Outcome kind:** partial-theorem (obstruction plus an exact reduction). The conjecture is not resolved.

**Statement.** Alon's paper was unreachable, so Conjecture 3.2 is reconstructed from the dossier and erdosproblems #664. It says: for a random half R of PG(2,q), whp τ(R)/q → ∞, so c(Π|R) → ∞ and the Er81 design version fails.
- **Lemma 1 (folklore).** Line traces concentrate, and B ⊂ R blocks Π|R iff B blocks Π. Averaging gives c ≥ τ/q.
- **Theorem A (any plane).** There are ≥ q^q − q·q! minimal blocking sets of the form (ℓ∖O) ∪ T of size 2q, and ≥ exp((2−o(1)) q ln q) of the form (ℓ∖{O1,O2}) ∪ T of size ≈ 3q − 2q/ln q. So the first moment over minimal blocking sets diverges for every ρ = q^{−α} with α < 2/3. Yet R contains none of them whp.
- **Theorem B (PG(2,q)).** P(R ⊇ a blocking set of size ≤ q+t) ≤ nρ^{q+1} + Σ_j (n/(q−j+1))^{2j}ρ^{q+j}. This gives τ ≥ q + (1−ε)q/(2 log₂ q) at ρ = ½, and τ ≥ (1−ε)·2q/(2−α) at ρ = q^{−α}.
- **Proposition C.** P(c(Π|R) ≤ C) ≤ o(1) + Σ_s M_C(Π,s)ρ^s. Er81 is false if this sum is < 1 for one q per C.
- **Rigidity conjecture (open).** M_C(PG(2,q)) ≤ |PΓL(3,q)|·2^{o(q)}.
- **Data.** Σ M̂_4/|PΓL| ≈ 5.8, 4.6, 0.6 at q = 7, 8, 9. This suggests a bounded number of orbits, but q is far below the predicted crossover q ≈ 20–45.

**Verdicts.**
- **Logic: flawed** (one referee). The core mathematics checks out: Lemma 1, Theorem A(i) and (ii) (grid model, negative association), Theorem B (Jamison ⇒ |B1∪B2| ≥ 2q+1), the Prop. C identity, and countR.py's minimality encoding. Two claims are wrong:
  1. **"It fails only because of cores" is unproved and false at the q·log q scale.** A uniform random set of size 3q ln q is blocking whp with loads O(log q). Double counting then gives Σ_s M_spread(s)·2^{−s} → ∞ over *spread* minimal blocking sets of size ≤ 3q ln q. This must be downgraded to "the exhibited families are core-type". Whether the first moment fails at size O(q) is open. Also, invoking Janson is the wrong direction.
  2. **"Theorem B is the best unconditional size bound" is false for prime q.** Blokhuis (1994) gives that every nontrivial blocking set of PG(2,p) has ≥ 3(p+1)/2 points. Since R contains no full line whp, τ(R) ≥ 3(p+1)/2 deterministically. This beats Theorem B at ρ = ½ and for every α < 2/3.

  Minor issues:
  - Lemma 1's "conics / q^{O(1)} families" clause is imprecise.
  - Prop. C's range endpoint should be Cq+1.
  - The table's P column (runB) and the c-value table (runA) come from different samples.
  - About 20% of small-q halves miss a whole line ("MISSED"), and capR.py silently drops those empty blocks, so those R are outside the whp regime of Lemma 1.

  The other logic referee found no mismatch, but the defects above are substantive, so the overall verdict is flawed.
- **Compute: holds.**
  - The table was recomputed from runB: q=7: (602.35, 0.775, 5.836); q=8: (839.7, 0.75, 4.571); q=9: (54.25, 0.90, 0.587).
  - An independent backtracking enumerator reproduced the CP-SAT counts at q=7.
  - The q=9 size-13 class gives ≈ 7000, against an exact Baer-subplane count of 7560 (consistent).
  - Brute force for Theorem A(i) at q = 3, 4, 5 gives 18 ≥ 9, 192 ≥ 160, 2600 ≥ 2525.
- **Novelty: holds (weak).**
  - Theorem B is known in substance (arXiv:2502.00549, Thm 1.3 and Cor 5.6). That paper even observes that trivial blocking sets dominate a similar union bound.
  - Lemma 1 is folklore.
  - The constructions behind Theorem A are standard (cf. Szőnyi et al. 2005 on large minimal blocking sets). The "first moment fails at density ≥ q^{−2/3+ε}" phrasing was not found: unknown.
  - Prop. C and the rigidity conjecture were not found, but they are low depth.
  - erdosproblems.com/664 returned 403 for the novelty referee, so a recent update is not ruled out.

**SOLID: NO, as stated** (logic = flawed). After the two claims are withdrawn, the corrected core is solid: Theorem A as counting statements, Theorem B (known), Prop. C and the rigidity conjecture as target.

**Assessment.**
- **Advances #1159?** No. Nothing here concerns c(PG(2,p)). For Er81/#664, every unconditional bound on τ(R) is < 2q, so it gives cap ≥ 2 at most. It does clarify that the cap version of Alon's Conjecture 3.2 reduces exactly to an entropy or rigidity bound on M_C.
- **Publishable?** Not in its current state. The only valuable contribution would be a proof of rigidity for C = 4, which is not achieved.
- **Next step:**
  - (a) Correct the memo/dossier: withdraw "cores only", and replace "best bound" with Blokhuis 3(p+1)/2 for prime q.
  - (b) Attack the rigidity of cap-4 blocking sets. These are near-(1,4)-sets with only (6q+5δ−δ²−4)/2 lines of load 2 or 3, and a stability argument (Szőnyi–Weiner type, or Rédei with multiplicities) may apply. Success would give c(Π|R) ≥ 5 whp: the first rigorous instance of Alon's cap phenomenon.
  - (c) Run CP-SAT counts at q = 11, 13 with more CPU.
  - (d) Retrieve remark191 to confirm the exact statement of Conjecture 3.2.

Evidence:
- Lead files: ./W12-alon32/code/ (gf.py, capR.py, countR.py, obstr.py, runA.txt, runB.txt, runC11.txt) and ./W12-alon32/dl/p.txt.
- First referee: ./ref_W12-alon32_1/ (chk.py, a1.py).
- Second referee: ./ref_W12-alon32_2/dl/p.txt.

---

### Bottom line

- **SOLID:** W12-otherfamily (Theorem A, novelty unknown and partly anticipated) and W12-kahn (derivative of Alon #664).
- **Not SOLID:** W12-alon32 as stated. Two overclaims must be withdrawn.
- **No result changes the status of #1159.** The most useful outputs are:
  - (1) the corrected framing, "open core = large characteristic";
  - (2) the cap-Θ(log q) obstruction for Kestenband-arc unions;
  - (3) the precision principle q^{−1/C} for any positive proof;
  - (4) the reduction of Alon's cap conjecture to the rigidity of cap-C blocking sets.
