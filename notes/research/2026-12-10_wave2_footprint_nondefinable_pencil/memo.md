# Memo: W2-footprint, W2-nondefinable, W2-pencil (Erdős #1159)

Date: 2026-12-10. Status: internal research memo. No repo changes; nothing posted.

Rule used here: a result is **SOLID** only if logic = holds and compute = holds. The three verdicts are read as (logic audit, computational re-check, novelty search).

---

## Résumé (français)

**Aucune des trois pistes ne fait avancer la question #1159 elle-même.** Aucune ne borne c(PG(2,p)) et aucune ne prouve que c(PG(2,p)) → ∞. Ce sont trois résultats de type **barrière ou obstruction**, d'intérêt inégal.

**W2-footprint** (Rédei, polynômes lacunaires et « empreinte ») : **non SOLIDE**.
- Verdicts : logique = flawed, calcul = flawed, nouveauté = known.
- Le lemme d'empreinte visé n'est **pas** démontré.
- T1 et T2(a) (courbe d'excès, composantes linéaires ↔ points non essentiels) sont **connus** : c'est la courbe de Szőnyi (FFA 1997).
- T2(b)/(c) (toute composante a un degré > 0,618√p) est un corollaire de routine de Weil et Bézout ; il est correct mais probablement folklorique.
- T3 (reformulation « feuilletage ») est nouvelle en apparence. Elle demande une correction : supposer que B ne contient aucune droite, et prouver la non-nullité de la forme de tangence.
- O1 est une remarque méthodologique, pas un théorème. Le chiffre « C=6, p=5 » est faux (on trouve d=0 car C−1 ≥ p), et le polynôme extrémal n'est pas une fibre réelle d'un ensemble bloquant.
- Retombée utile : de nouveaux ensembles numériques vérifiés indépendamment, à savoir un ensemble cap-5 de 37 points pour p=17 (meilleur que 44 et 46) et un ensemble minimal cap-6 de 31 points pour p=19.
- Pas publiable tel quel.

**W2-nondefinable** (constructions « d'ordre », o-minimales) : **non SOLIDE au sens strict.**
- Verdicts : logique = flawed, calcul = holds, nouveauté = non trouvée.
- Le **cœur, Théorème A et lemme des bandes, est jugé correct** par les trois vérificateurs, à des constantes près. La faille vient d'une affirmation annexe **fausse** : « les ensembles de Bohr de rang ≥ 3 échouent trivialement ».
- Contre-exemple vérifié : p=101, |Γ|=3, plus 3 points à l'infini, donne un ensemble bloquant de cap 30.
- Une fois cette affirmation retirée et les corollaires (iii)/(iv) reformulés, le Théorème A devient candidat SOLIDE, avec une nouveauté non confirmée.
- Il complète A01 : les constructions de complexité réelle bornée ont un cap ≥ c·p^{1/6}.
- Publiable éventuellement comme section d'un article d'obstructions, pas seul.

**W2-pencil** (mesures fortement Rayleigh) : **SOLIDE.**
- Verdicts : logique = holds, calcul = holds, nouveauté = non trouvée.
- Théorème 1 : identité exacte de variance, valable dans tout plan.
- Théorème 2 : barrière 2e·ln q pour l'échantillonnage SR à moyennes de droites uniformes ; la constante est optimale.
- Théorème 3 : barrière e·ln q avec un correctif sous-linéaire. La partie impossibilité est prouvée ; l'optimalité n'est qu'esquissée et repose sur Heinz.
- Une lacune mineure, réparable par Jensen : la borne EZ.
- C'est le meilleur résultat des trois. Il est publiable comme note courte ou section « barrières », avec B05 et A01 et la version corrigée de W2-nondefinable.

**Prochaine étape recommandée :**
1. Rédiger proprement W2-pencil, avec le correctif EZ.
2. Corriger W2-nondefinable : retirer l'affirmation sur Bohr et traiter Bohr de rang ≥ 3 comme **ouvert**.
3. Archiver W2-footprint comme « mur précisé » et consigner les nouveaux ensembles p=17 et p=19 dans le dossier.

---

## Summary table

| Lead | Kind | Logic | Compute | Novelty | SOLID? | Advances #1159? |
|---|---|---|---|---|---|---|
| W2-footprint | partial-theorem (target lemma NOT proved) | flawed (minor, fixable) | flawed (one false number) | **known** (T1, T2(a) = Szőnyi 1997) | **No** | No |
| W2-nondefinable | theorem (Theorem A) plus corollaries | flawed (false Bohr-set side claim) | holds | not found (unconfirmed) | **No (strict)**; the core is a SOLID candidate after correction | No; it is a barrier |
| W2-pencil | partial-theorem (barrier theorems) | holds (fixable EZ slip) | holds | not found (unconfirmed) | **Yes** | No; it is a barrier |

---

## 1. W2-footprint

**Outcome kind:** partial-theorem. The intended footprint lemma (a C-capped set of size ≤ Kp with K > 3/2 is close to a union of few lines or conics) is **not proved**.

### Statement (as proved)

**T0.**
- A C-capped blocking set with C ≤ p contains no line, so |B| ≥ 3(p+1)/2 (Blokhuis).
- Counting gives the following. A set of size s with every load ≤ C misses at least N + (s² − s − Cs(p+1))/C lines. That is ≥ c·p² lines when s = κp with κ < (C − √(C²−4C))/2.

**T1 (excess curve).**
- Let B be blocking with |B| = p+1+d and d ≤ p−2, and fix a tangent line at P∞.
- Then there is a unique G ∈ F_p[X,Y], monic of degree d in X and of total degree d, with G(X,y) = ∏_c (X−c)^{x_{y,c}−1}.

**T2 (component dichotomy).** Every F_p-irreducible factor has total degree equal to its X-degree n, and one of three cases holds:
- (a) n = 1, which happens exactly when there is a non-essential point;
- (b) the factor is absolutely irreducible and n > 0.618√p;
- (c) the factor is not absolutely irreducible and n > √p.

**T3 (foliation reformulation).**
- Write R = ∏(b·X) = A·F1 + B'·F2 + C'·F3, which defines V = (B', C', A).
- V is unique modulo h·(X,Y,Z).
- The tangency order at each F_p-line ℓ is |B∩ℓ|.
- Dual lines of points of B are invariant.
- For A ∉ B, the tangencies on the dual line of A are the lines through A of load ≥ 2, each with multiplicity load − 1.

**O1.** f = X(X^m−1)³ with m = (p−1)/2 meets Blokhuis's lacunary divisibility with equality of degrees. Therefore single-pencil bounded-multiplicity arguments cannot beat 3(p+1)/2.

**Conjecture.** Every line-free blocking set of size ≤ (3/2+ε)p has a line with ≥ η√p points. This is labelled correctly as a conjecture.

### Verdicts

**Logic: flawed (minor).**
- T0, T1 and T2 hold, checked line by line.
- T3(ii) is **false as stated** when B contains a line. Example: |B| = p+2, d = 1, so x = p+1. The tangency form has degree ≤ p−1, so it cannot vanish to order p+1 unless it is identically zero.
- Fix for T3(ii): assume B is line-free. Then every x ≤ d+1 < p.
- T3(iii)/(iv) lacked a proof that the tangency form is nonzero on the dual line of A ∉ B. The verifier gives a repair: on a rational line, R|_L = (s^p t − s t^p)·(b·V(P)).
- O1's algebra is correct. Its conclusion is a heuristic about the method, not a theorem, because f is not an actual fibre R(X,y).

**Compute: flawed.**
- All of the following were re-verified with independent code: T1 and T2 on the Klein 21-set (p=11), the IP 24-set (p=13), the new p=19 31-set and about 30 Rédei-type sets; T3 exactly at p = 11 and 13, including the factorisation multiplicities in (iv).
- One stated number is false. lac.c at (p, C) = (5, 6) gives least d = **0**, not 2, because (X−1)^5 = X^5 − 1 is allowed when C−1 ≥ p. The claim needs C−1 < p.
- lac.c forces at least one multiplicity to be 0, so O1 concerns the abstract lacunary lemma, not true blocking-set fibres.
- "Dossier's best was 46" should read 44, per known_values.csv. Both are beaten by 37.

**Novelty: known.**
- T1 and T2(a) are Szőnyi's curve from Finite Fields Appl. 3 (1997). The verifier saw them restated in arXiv:1201.3291 §2, Theorems 1–2, and did not read the original.
- T0 is Blokhuis (1994).
- T2(b)/(c) is a routine Weil/Aubry–Perret/Bézout corollary, probably folklore.
- No hit was found for T3 as a foliation, or for O1. Both are minor.

### Honest assessment

- **Does it advance #1159? No.** It locates the wall more precisely and gives an explicit "degree barrier". The excess curve has degree d ≈ p, while Weil and Bézout only control components of degree < √p.
- **Publishable? Not as is.** The headline parts are known.
- T3, once corrected, is a curiosity. It could justify a remark if the characteristic-p index theorems (Camacho–Sad, Baum–Bott) turn out to carry integer content, which is not shown.
- **Useful by-products: new computational records,** independently verified as minimal blocking sets with the stated caps:
  - **cap-5, 37 points, p = 17**, which improves the dossier's 44/46;
  - **minimal cap-6, 31 = 3(p+1)/2 + 1 points, p = 19**, with a PG(2,5)-like rich-line structure;
  - cap-6, 34 points, p = 17.
  These should be recorded in the dossier data. Their novelty relative to the literature is unchecked.
- **Next step (low priority):**
  - test numerically the conjecture that a line-free set of size ≤ (3/2+ε)p has a line with ≥ η√p points, using annealing for p ≤ 37;
  - check whether the PG(2,n)-like sporadic family continues (read BBW 2003);
  - drop the foliation route unless a genuine integral index theorem is found.

---

## 2. W2-nondefinable

**Outcome kind:** theorem (Theorem A and the band lemma), with corollaries.

### Statement

**Theorem A.**
- Fix an o-minimal family (Y_t) in R². Let S_aff = Y_t ∩ Z² ∩ [0,p)², reduced mod p, together with any set S_inf of points at infinity.
- If S is a cap-C blocking set of PG(2,p), then C ≥ min(W, (W/(576M²))^{1/3}) with W = ⌊√(p/(16M))⌋. So C ≥ c_family·p^{1/6}.
- The same holds after any collineation.

**Band lemma (no o-minimality needed).** If S_aff is *exactly* a union of M bands whose boundary derivatives have variation ≤ V, then M⁵V ≳ p/C⁶.

**Corollaries.**
- (i) The following all fail: thick curves, floor-graphs, strips, continued-fraction strips (C13), polygons and rounded shapes.
- (ii) Fixed o-minimal conditions on two linear forms mod p fail, which covers rank-2 Bohr sets (C12).
- (iii) An affine Bohr set with δ < 1/2 misses a line.
- (iv) {F(z) mod p ∈ I} with |I| bounded is a union of curves, so AGY applies.

**Numerics.**
- No order-based seed beats greedy (cap 8 at p = 53, cap 9 at p = 101). Random seeding with λ = 1 is one better.
- Floor-parabola bands have a max load that grows like √p.

### Verdicts

**Logic: flawed.**
- The main proof checks out up to constants: setup, cell decomposition, steep cells, windows, Dirichlet, parameters and D ≤ 6√(WC).
- The steep-cell boundary can have two kinks, not one. This only changes constants.
- **The real error.** The significance section says "Bohr sets of higher rank fail trivially by not blocking", and next step 3 wants this recorded in 09_OBSTRUCTIONS. That is **false** under the theorem's own definition, which allows S_inf.
- The line missed in (iii) can be blocked by adding the |Γ| points at infinity. Bohr sets of rank ≥ 3 are not of bounded o-minimal complexity either.
- Counterexample, verified: p = 101, Γ = {(63,98), (57,61), (83,49)}, δ = 0.26. The resulting 1473 points plus 3 points at infinity form a genuine blocking set with cap 30.
- Also, the second half of (iv) ("unbounded |I| forces average load ~|I|") is not rigorous.

**Compute: holds.**
- All numbers were reproduced: the lemma_check bounds and lines (3, 5, 7, 18 against 0.86, 1.12, 0.79, 2.31), the growth loads (8, 12, 26, 24, 36), the seed caps and the rounded-lattice comparisons.
- Imprecisions noted:
  - the band lemma needs "S_aff equals the union of the bands", not "is covered by" (a counterexample to the "covered" reading exists);
  - there is a Y_t versus p·Y_t scaling inconsistency;
  - the bound is vacuous for p ≲ 1000.

**Novelty: no prior statement found.**
- Sources searched: the repo, the dossier, and web searches (AGY 2510.15332, 2208.13299, 2211.08523, Kowalski).
- Green's problem 68 text was not retrieved.
- The ingredients are elementary (Dirichlet plus pigeonhole), so the result may be folklore-adjacent. **Novelty is unconfirmed.**

### Honest assessment

- **SOLID? Not strictly**, because logic is flawed.
- The flaw is confined to a side claim. Theorem A and the band lemma were judged correct by all three verifiers, so the **core is a SOLID candidate** once:
  1. the Bohr rank ≥ 3 claim is deleted and that class is marked **OPEN** (do **not** write it into 09_OBSTRUCTIONS);
  2. (iii) is restated as purely affine, or with S_inf = ∅;
  3. the heuristic half of (iv) is dropped;
  4. "covered by" is replaced by "equals the union of" in the band lemma;
  5. the scaling is made consistent.
- **Does it advance #1159? No.** It complements A01:
  - A01 kills ring-definable constructions;
  - Theorem A kills order-definable constructions of bounded real complexity, which must have cap ≥ p^{1/6}.
  - Mixed ring-plus-order constructions (e.g. x² mod p compared with y), and Bohr sets of rank ≥ 3 with points at infinity, remain untouched.
- **Publishable?** Not on its own. It fits as a section of a "barriers to constructions" note together with A01 and W2-pencil.
- **Next step:**
  - apply the corrections above;
  - optionally improve the exponent to 1/2 for convex or curved bands (the Pick plus lattice-width argument for unions of K convex sets is already sketched);
  - examine Bohr sets of rank ≥ 3 with points at infinity as a genuinely open construction class. The cap-30 example at p = 101 is poor, but that alone does not rule the class out.

---

## 3. W2-pencil

**Outcome kind:** partial-theorem (rigorous barrier theorems in **every** projective plane).

### Statement

**Theorem 1 (exact identity; any plane, any random set).**

  Σ_ℓ (E x_ℓ − Var x_ℓ) = Es − Var s + q(Es)²/N + Σ_ℓ (m_ℓ − m̄)².

- Uniform line means imply uniform point marginals π = m̄/(q+1).
- They also imply the average of σ_ℓ = m_ℓ − Var x_ℓ is at most (m̄ + m̄²)/(q+1).

**Theorem 2.** Consider strongly Rayleigh measures with uniform line means.
- Then P(R is a ⌊(2e−δ) ln q⌋-capped blocking set) = O(q^{−γ} + ln²q/q).
- **2e is sharp**: product measures reach it.

**Theorem 3.** Same class, with an arbitrary patch: delete D with |D| ≤ q/(600√ln q) and add T with |T| ≤ q/12.
- With probability 1 − o(1), no such patch gives cap ⌊(e−δ) ln q⌋.
- The impossibility is proved. Sharpness of e is via the standard alteration (Heinz/B05), only **sketched**.

**Robust remark** (small dispersion of line means): a **sketch**, labelled as such.

### Verdicts

**Logic: holds.**
- Everything was checked line by line; only plane axioms are used (no Desargues).
- Fixable slip: EZ ≥ e^{−m̄}N(1−β) does not follow from (a), which only gives e^{−m̄−σ_ℓ}. Taken literally, it leaves a non-vanishing e^{0.08} − 1 term. Fix by Jensen or Σ_G e^{−σ} ≥ |G| − Σσ, after which the error terms are as claimed.
- The sharpness half of Theorem 3 ("delete one point per line") is literally insufficient, since some lines need about ln q deletions. The total deletion count is still q^{1−ε'}, so the claim survives, but it is unproved here.
- Wording: the average Var x_ℓ is ≥ m̄ − o(1), not ≈ m̄.

**Compute: holds.**
- Theorem 1 was re-verified independently to machine precision: in PG(2,p) for p = 5, 7, 11, 13 and in two order-9 nearfield-coordinatized planes; it was checked that these are projective planes, but not that either is non-Desarguesian.
- The DPP Σλ² prediction was reproduced: 0.63454 at q = 13 and 0.46769 at q = 31.
- The dossier's best sets for p ≤ 53 satisfy the identity. Random collineation images of these sets are not SR (pair probabilities ≈ 2(s/N)²), so they give no counterexample.
- The same EZ gap was found here; the q = 13 DPP shows P₀ < e^{−m}.

**Novelty: no prior statement found.**
- Sources searched: the repo, the dossier (O13 is heuristic only), the Heinz README (upper bound only) and web searches on SR, DPP and negative association with blocking sets.
- The Cichoń et al. note could not be fetched because its host is blocked.
- The ingredients (BBL, NA Chernoff, second moment) are standard. Sharpness of 2e for product measures is near-folklore.

### Honest assessment

- **SOLID** (logic holds, compute holds), subject to writing in the EZ/Jensen fix. Novelty is unconfirmed but plausible.
- **Does it advance #1159? No, and it says so.** It does not touch c(PG(2,p)). Its value:
  - it turns the coupon-collector heuristic (O13) and B05's meta-corollary into theorems valid in *every* plane;
  - it identifies the pair-covering identity as the *source* of the e-barrier for negatively dependent constructions.
  - Consequence: any construction beating e·ln q must use positively correlated or structured pieces (non-SR), or a structured modification of size Ω(q/√log q).
- **Publishable?** Yes, modestly: as a short note or a "barriers" section, best combined with B05, A01 and the corrected Theorem A of W2-nondefinable.
- **Next step:**
  1. Write it out cleanly with the EZ fix, and either prove the Theorem 3 sharpness (the alteration with the full deletion count) or cite Heinz explicitly.
  2. Remove the exact line-mean uniformity hypothesis, aiming for dispersion o(1) and max π_P = o(1).
  3. Extend to unions of k i.i.d. random collineation images of a fixed curve. That class is not SR, and it is where B05's constants (2/ln 2 for conics, about 2.41 for cubics) could become rigorous lower bounds.
  4. Run a literature search on negative dependence and discrepancy (Pemantle–Peres; SR rounding), and retrieve Alon's remark191.

---

## Overall conclusion

- **SOLID:** W2-pencil only (novelty unconfirmed).
- **SOLID candidate after correction:** the core of W2-nondefinable (Theorem A and the band lemma). The Bohr rank ≥ 3 claim is false and must not enter 09_OBSTRUCTIONS.
- **Not SOLID, known:** W2-footprint. Its main value is new small-cap sets for p = 17 and p = 19, plus a precise description of the √p-versus-p degree barrier for curve methods.
- **None advances #1159 directly.** The three results together sharpen the "no easy construction" picture:
  - ring-definable constructions fail (A01);
  - order-definable constructions fail (Theorem A);
  - negatively dependent random constructions are stuck at e·ln q (W2-pencil);
  - lacunary and curve methods hit a degree barrier (W2-footprint).
- This is consistent with, but no proof of, the expected answer "no" for primes.

### Key files
- /tmp/claude-0/s/421344227245/scratchpad/atk/W2-footprint/code/ (excess.py, foliation.py, lac.c, sa.c, found_p17_C5_s37.json, found_p19_C6_s34_min.json)
- /tmp/claude-0/s/421344227245/scratchpad/atk/ref_W2-footprint_1/ (independent recomputation)
- /tmp/claude-0/s/421344227245/scratchpad/atk/ref_W2-footprint_2/dl/a.txt (arXiv:1201.3291, Szőnyi curve restatement)
- /tmp/claude-0/s/421344227245/scratchpad/atk/W2-nondefinable/ (lemma_check.py, growth.py, run_seeds.py, run_rl.py)
- /tmp/claude-0/s/421344227245/scratchpad/atk/ref_W2-nondefinable_0/bohr.py (Bohr rank-3 counterexample, p = 101, cap 30)
- /tmp/claude-0/s/421344227245/scratchpad/atk/W2-pencil/v2/ (ident.py, dpp_check.py, singer.py)
- /tmp/claude-0/s/421344227245/scratchpad/atk/ref_W2-pencil_1/ (t.py, t2.py, t5.py)
