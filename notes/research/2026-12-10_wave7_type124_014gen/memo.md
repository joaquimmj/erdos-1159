# Memo W7: W7-type124 and W7-014gen (Erdős #1159)

## Résumé (français)

- **W7-type124 (ensembles de type (1,2,4) de taille 2q+3).** Résultat partiel. Les deux critères sont vérifiés : logique = holds, calcul = holds. C'est donc **SOLIDE**, mais seulement pour ce qui est réellement affirmé.
  - Lemmes élémentaires L1–L6 : q ≡ 1 (mod 3) est forcé, avec t4 = N/3 et t2 = 3q+1. On obtient aussi des congruences mod 3 sur les profils de points, l'existence d'un point P0 avec a4 = 2r+1, des bornes de moments, et le fait que le profil extrémal de L5 est exactement celui du Théorème B de W6.
  - Calcul : dans PG(2,7), la taille centrale s = 17 est impossible, avec certificat DRAT vérifié. Un ensemble de type (1,2,4) existe dans PG(2,7) pour s = 12, et pour aucune autre taille (ces autres UNSAT ne sont pas certifiés).
  - Corollaire remarqué par les vérificateurs : L5 interdit le cas q = 4 avec s = 11 (vérifié par force brute).
  - **Non décidé :** PG(2,13) avec s = 29 (57 items, aucun verdict) et PG(2,19).
  - **Aucune clôture pour #1159.** Même la non-existence ne donnerait pas c(PG(2,p)) ≥ 5, car des témoins de comptage avec t3 > 0 survivent à q = 13 (s = 28, 31, 34).
  - Nouveauté : inconnue, probablement routinière. Ce n'est pas publiable seul.
- **W7-014gen (conjecture : un ensemble (0,1,4) avec au moins 2 blocs existe dans PG(2,q) seulement si 2|q ou 3|q).** La conjecture n'est pas démontrée. Verdicts : logique = holds, calcul = **flawed**. Ce n'est donc **PAS SOLIDE** tel qu'énoncé.
  - Le noyau tient :
    - T1, identité exacte du second moment, vérifiée symboliquement ;
    - T2, recouvrement mod 3 (z_X ≡ q mod 3, d'où t0 > eps(q−3)) et inégalité duale ;
    - T3, exclusion en caractéristique 0 par Hirzebruch, et ensemble fini P_v de caractéristiques pour chaque v ;
    - T4, méta-obstruction : les plans de Figueroa d'ordre 125 contiennent PG(2,3), donc la conjecture est fausse pour les plans généraux (résultat cité d'après le résumé seulement).
  - Le **recensement des cas d'égalité de T2 est faux**. Il omet (q,v,t0) = (17,52,34), avec eps = 2, a_X ∈ {12,13} et des 0-droites formant un ensemble dual de type (0,2,5). Il y inclut à tort « v = 13 en général » et « v = 3q+1 », qui sont des cas « tight » au sens de tight.py, pas des cas d'égalité de T2. J'ai revérifié l'arithmétique à la main.
  - Pour #1159 : progrès indirect seulement. T2 explique précisément pourquoi les témoins SDP de la vague 5 (t0 = 0) ne sont pas réalisables. Mais une preuve de la conjecture ne donnerait pas c ≥ 5.
  - Nouveauté : T1 et T2 non trouvés dans la littérature, nouveauté inconnue. T3 est probablement du folklore. T4 est un corollaire immédiat d'un résultat publié.

Bilan : aucun des deux leads ne fait avancer #1159 de façon décisive. Ils apportent des contraintes locales exactes (L2/L4, et le mod 3 de T2) que la couche de comptage et de SDP doit intégrer. Le cas (17,52) est désormais la cible la plus rigide pour p = 17.

---

## English details

Throughout, a result counts as SOLID only if logic = holds **and** compute = holds. Novelty is marked separately.

### Lead 1: W7-type124

**Kind:** partial-theorem.

**Statement (condensed).** S is a type-(1,2,4) set in any projective plane of order q, with |S| = 2q+3. Write q = 3r+1.
- (L1) This forces q ≡ 1 (mod 3), t4 = (q²+q+1)/3, t2 = 3q+1 and t1 = (2q²−7q−1)/3.
- (L2) For P in S: a2 = 2q+2−3a4 ≡ 1 (mod 3) and a1 = 2a4−q−1. For X off S: b2 = q+2−3b4 ≡ 0 (mod 3) and b1 = 2b4−1 ≥ 1, which is odd.
  - The statement says "a1 even" without condition. That needs q odd; the proof says so, the statement does not.
- (L3) Some point P0 has a4 = 2r+1, a2 = 1 and a1 = r.
- (L4) With a2 = 1+3α and b2 = 3β:
  - Σα = 4r+1 and Σβ = r(9r+4);
  - Σβ(β−1) = 3r²+3r+1−Σα², so Σα² ≤ 3r²+3r+1;
  - on every 2-secant PQ, α_P+α_Q ≤ r+1.
- (L5) At most (3r²−3r−4)/2 off points lie on no 2-secant. Equality holds iff α ∈ {0,1} and β ∈ {0,1,2}, and that is exactly the W6 Theorem B profile.
  - Corollary noted by the verifiers but not by the lead: at r = 1 the bound is negative, so no such set exists for q = 4 (s = 11). Two independent brute-force/SAT checks confirm this.
- (L6) S with its 4-lines is a partial S(2,4,2q+3). Its leave graph is formed by the 2-secants, has 3q+1 edges, and every degree is ≡ 1 (mod 3).

**Computation.**
- PG(2,7): only s = 12 admits such a set, with spectrum {1:36, 2:12, 4:9}. The identification with the dual Hesse configuration is unchecked.
- PG(2,7), s = 17: UNSAT, drat-trim VERIFIED. An independent pysat/CaDiCaL re-run also gives UNSAT.
- The other PG(2,7) UNSAT verdicts have no proof check.
- PG(2,13), s = 29: reduced rigorously to 57 items. The normal form, 19 AGL(1,13) orbits × 3 anharmonic classes, was independently recounted. The case is **undecided**.
- PG(2,19): not attempted.

**Answer to "what does nonexistence buy" (part III).** No closure. At q = 13 the W6 point-profile system is feasible for every s in [22,34], including s = 28, 31 and 34. There the type-(1,2,4) equations have no integer solution (3t4 = 169, 214, 268), so those witnesses must have t3 > 0. Excluding type-(1,2,4) sets removes only one family of counting witnesses.

**Verdicts.**

| check | verdict | key points |
|---|---|---|
| logic | holds | Line-by-line check of L1–L6, the q = 13 normal form (57 items) and the PG(2,7) frame. Wording nit on "a1 even" (needs q odd). |
| compute | holds | Size lists for q = 7 and q = 13, line counts, the L5 ↔ Theorem B match for q ≡ 1 (mod 3) up to 79, an independent SAT run (s = 11 and 17 UNSAT, s = 12 SAT) and the orbit count 19 all reproduced. |
| novelty | holds (not found) | No classification of type-(1,2,4) sets found. Hirschfeld ch. 12 and the Italian-school papers were not checked. |

**Status: SOLID** for L1–L6, the PG(2,7) s = 17 refutation, and the non-closure statement (III). Novelty unknown; the lemmas are probably routine standard-equation manipulations.

**Honest assessment.**
- Advances #1159? Only negatively and modestly.
  - It identifies W6 Theorem B as the extremal type-(1,2,4) profile.
  - It supplies local constraints (L2, L4) that a sharper counting layer must include.
  - It shows that killing this family cannot by itself give c ≥ 5.
- Publishable? No, not on its own. It might be a lemma section in a larger paper, if q = 13 were settled.
- Next steps, by priority:
  1. **Most important for #1159:** add line-local identities (which point profiles lie on which line types) to the W6 counting layer, and test whether the t3 > 0 witnesses at s = 28 and 31 survive.
  2. Settle q = 13, s = 29. The 57-item bundle is ready in ./W7-type124/compute_t124_q13/. Dispatching it needs a commit to the repo and a CI run, which needs explicit user approval because this task is read-only. Cheaper alternative: cover only the non-minimal case (a point with a4 = 7) on top of the closed case 9-29. Coverage of the minimal case by 9-29 was not re-checked.
  3. Rédei-polynomial attack using a tangent at P0 as the line at infinity.

Evidence: ./W7-type124/ (gen124.py, items.py, dcnf2.py, verify.py, vaff.py, items_13_9.txt, cnf/q7_s17.cnf, q7_s17.drat); ./ref_W7-type124_0/q4.py; ./ref_W7-type124_1/ (sizes.py, s17.py, sat7.py, q4.py, orb.py).

---

### Lead 2: W7-014gen

**Kind:** partial-theorem. The conjecture itself is still open.

**Conjecture.** A (0,1,4)-set with at least 2 blocks (equivalently an S(2,4,v) embedded so that every line meets it in 0, 1 or 4 points) exists in PG(2,q) only if 2|q or 3|q.

**Statement (condensed).**
- **(T1) Exact moment identity, valid in any plane.** Σ_X (a_X − m)² = v(v−1)(3q+4−v)·t0/(36u). So the real variance condition is exactly t0 ≥ 0, and the only extra power of counting is integrality and the box condition.
  - v = 13 always passes, because D = 0 forces a_X ∈ {0,1}. So the listed counting tests can never prove the conjecture.
  - The claim that counting excludes only an O(√q) window around 2q+5/2 is numerical evidence (q < 1500), not a proof.
- **(T2) Mod-3 covering and dual inequality, for 3 ∤ q.** Write eps = q mod 3.
  - z_X = q+1−v+3a_X ≡ q (mod 3), so z_X ≥ eps and t0 > eps(q−3).
  - Σ(z−eps)(z−eps−3) = t0² + (q−(2eps+3)(q+1))·t0 + eps(eps+3)·u ≥ 0. For eps = 1 this reads Φ(t0) ≥ 4v.
  - At equality the 0-lines form a dual set of type (0, eps, eps+3).
  - For eps = 1 the branches are v = t0 (discriminant 56q+65) or v + t0 = 4q+1 (discriminant 56q+1).
  - At q = 13 equality is forced for (v,t0) = (13,40) and (40,13). Each case would put a PG(2,3) inside PG(2,13) or its dual, which is impossible. This is a symmetric re-proof of the W6 q = 13 exclusion.
- **(T3) Characteristic 0, and finitely many characteristics per v.**
  - Over ℂ the dual arrangement would have only quadruple points, which Hirzebruch's inequality forbids.
  - By the Nullstellensatz over ℤ, each v has a finite set P_v of primes, with P_13 = {3} and P_16 = {2}.
  - So for each fixed v the conjecture holds for p > max P_v, but non-effectively for general v. Only sizes v that grow with p remain open.
- **(T4) Meta-obstruction.** By Caliskan–Petrak (FFA 2013, cited from the abstract only), Figueroa planes of odd order contain subplanes of order 3, i.e. (0,1,4)-sets with v = 13.
  - The Figueroa plane of order 125 is coprime to 6, so the conjecture is false for general planes.
  - Any proof must therefore use the field structure of PG(2,q).
  - The novelty verifier adds that Caliskan–Moorhouse report PG(2,3) subplanes in Hughes planes of order 25. Also cited, not verified.
- **(C) Exhaustive DFS.** Positive controls passed: PG(2,3), AG(2,4), the 108 normalised unitals and the Baer subplane in PG(2,9).
  - No sets in PG(2,5) or PG(2,7).
  - None in PG(2,11) with v ≤ 25.
  - None in PG(2,13) with v ∈ {16, 25}.
  - p = 17 (v = 52) and p = 23 (v = 25, 28) were **not settled**.
  - All of this is evidence only; there are no certificates.

**Verdicts.**

| check | verdict | key points |
|---|---|---|
| logic | holds | T1–T4 verified, with minor imprecisions. "v ≤ 3q+1 also by counting" is not quite right: counting alone gives 3q+4, and v = 3q+4 is excluded only because a maximal arc needs 4\|q. Even so, the bound only weakens to t0 ≥ eps(q−3). The large-q window claims are numerical. |
| compute | **flawed** | The identities, discriminants, self-dual list and the (23,28) case are correct, but the **T2 equality census is wrong**. (a) It omits (q,v,t0) = (17,52,34) with eps = 2: the sum is 34² + (17−126)·34 + 10·255 = 0. (b) "v = 13" is an equality case only at q = 13; at q = 17 the sum is 3276. (c) "v = 3q+1" is not an equality case except at q = 13; at q = 25, Φ(100) = 2104 ≠ 304. The census mixed up tight.py's "two consecutive a-values" notion with T2 equality. I re-did (a) and (b) by hand and they hold. |
| novelty | holds (not found) | Neither the conjecture, nor T1, nor T2's dual inequality was found. T3 is folklore-level; T4 is an immediate corollary of a published result. Korchmáros 1980 and Hirschfeld were not read. |

**Status: NOT SOLID as stated**, because compute = flawed.
- The sub-results T1, T2 (inequality and branch analysis), T3 and T4 (conditional on the citation) individually passed both logic and the algebraic recomputation.
- After the census is corrected as below, they would qualify as SOLID partial results.
- Novelty: unknown for T1 and T2, folklore for T3, known-corollary for T4.

**Corrected T2 equality census** (prime powers q < 1500 coprime to 6, from cen.py by verifier 2):
- (13,13) and (13,40);
- (17,52), eps = 2, a_X ∈ {12,13}, 0-lines a dual (0,2,5)-set of size 34;
- (23,28), eps = 2, a_X ∈ {2,3}, 0-lines a dual (0,2,5)-set of size 70;
- self-dual v = t0 at q ∈ {49, 61, 79, 181, 211, 439, 571, 919, 1291, 1369, 1429}.

**Honest assessment.**
- Advances #1159? Indirectly only.
  - A proof of the conjecture would not give c(PG(2,p)) ≥ 5, because a witness for c ≤ 4 may have 2- and 3-lines. It would only kill the "design skeleton + patch" construction class.
  - The real value is diagnostic. T2 shows that exact (0,1,4)-sets have t0 > eps(q−3), so they sit far from the level-2 SDP's pseudo-(1,4) witnesses (t0 = 0).
  - So the missing ingredient in the relaxations is precisely the mod-3 / field-arithmetic structure. Any certificate for c ≥ 5 must encode it.
  - T4 closes the "valid in every plane" route.
- Publishable? Not yet. T1 and T2 with the corrected census, T3 and T4 could make a short note on (0,1,4)-sets in PG(2,q). That needs the literature check first (Korchmáros 1980, Bichara–Korchmáros, Hirschfeld ch. 12, the type (m,n) literature) and ideally one settled open case.
- Next steps, by priority:
  1. **Fix the census** in tight.py and the write-up.
  2. Attack p = 17, v = 52 using the newly identified equality structure: a_X ∈ {12,13}, and the 0-lines form a dual (0,2,5)-set of size 34. These are strong SAT/DFS constraints and plausibly within budget.
  3. p = 23, v = 28: a_X ∈ {2,3}. This needs incremental counters in the DFS.
  4. Rédei / lacunary "almost 4th power" lemma for the tight families: the self-dual family, (17,52), (23,28).
  5. Make P_v effective, e.g. P_25 from the 18 S(2,4,25) designs.
  6. Read Korchmáros 1980 and Caliskan–Petrak / Caliskan–Moorhouse in full. Several hosts were blocked by the proxy.

Evidence: ./W7-014gen/ (sym.py, sym_out.txt, sym2.py, surv.py, tight.py, tight_out.txt, dfs014.py, dfsg.c, dfsa.c, dfsq.c, t25.log); ./ref_W7-014gen_1/cen.py (corrected census).

---

### Overall

| lead | logic | compute | novelty | SOLID? | advances #1159? |
|---|---|---|---|---|---|
| W7-type124 | holds | holds | unknown (likely routine) | **yes** (L1–L6, q = 7 s = 17 DRAT, non-closure III) | no: negative or structural only |
| W7-014gen | holds | flawed (equality census) | unknown (T1/T2), folklore (T3), corollary (T4) | **no as stated**; core OK after the census fix | indirectly: explains why the SDP witnesses fail (mod 3) |

The expected answer to #1159 on prime planes ("no") is unchanged. The concrete takeaway for the main program: the exact local identities (L2/L4 for type-(1,2,4) sets; z_X ≡ q mod 3 for (0,1,4)-sets) are what the counting and SDP relaxations are missing. The next round should add line-local and mod-3 constraints to the W6 counting layer, then re-test the t3 > 0 witnesses at q = 13.
