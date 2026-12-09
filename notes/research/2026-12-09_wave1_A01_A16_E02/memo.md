# Memo — leads A01, A16, E02 (Erdős #1159), 2026-12-09

## Résumé (français)

**Verdict global : aucune de ces trois pistes ne résout #1159, ni ne fait bouger la question centrale (plans d'ordre premier p → ∞).** Elles apportent des obstructions rigoureuses et des réductions propres, mais pas de percée.

- **A01 — SOLIDE (logique = tient ×3, calcul = tient). Nouveauté : inconnue, risque « folklore » élevé.**
  Théorème : aucune formule du premier ordre (langage des anneaux, paramètres quelconques) ne définit un ensemble bloquant à cap borné dans PG(2,q) dès que la caractéristique est assez grande. Plus précisément, tout ensemble définissable à cap borné rate ≥ δq² droites. La preuve combine compacité (corps pseudofinis) et le théorème d'Entin utilisé par Asgarli–Ghioca–Yip (AGY). Cela explique formellement pourquoi toutes les constructions algébriques échouent. Une réponse positive pour les premiers devra utiliser l'ordre de Z/p (intervalles, ensembles de Bohr), une complexité non bornée, ou l'aléa. C'est publiable comme courte note, sous réserve de vérification auprès d'un théoricien des modèles ; c'est essentiellement « AGY + compacité ».
- **A16 — théorème partiel ; parties (A)(B)(C) SOLIDES. La conjecture principale reste ouverte.**
  Les ensembles invariants sous un sous-groupe de Singer d'ordre h ≥ (C−1)p sont exclus, mais c'est le régime trivial. Le lemme « orbite-arc » (B) dit que toute droite coupe une orbite en ≤ √(4h/3) points. Il va dans le mauvais sens pour une obstruction, mais il est utile pour des constructions positives. Sa nouveauté est non établie (Szőnyi 1996 et Giulietti 2002 n'ont pas été lus). Le tableau MILP (cap minimal invariant entre 6 et 8 pour p ≤ 107) est recalculé et confirmé. Je recommande de déprioriser A16.
- **E02 (conjecture 3.2 d'Alon, plan aléatoire troué) — théorèmes logiquement corrects ×3, mais le volet calcul est « flawed » : NON SOLIDE en l'état.**
  - Les preuves de P1–P4, Thm A et Thm B ont été vérifiées par les trois relecteurs.
  - Deux affirmations numériques sont inexactes :
    - le ratio τ/(q ln q) varie en réalité de 0,45 à 0,72, pas de 0,666 à 0,693 ;
    - k* vaut ≈ 2log₂q + 4 à q = 47, pas + 2.
  - Une fois ces chiffres corrigés, l'ensemble deviendrait SOLIDE.
  - Contenu mathématique :
    - réduction exacte à un problème sur les ensembles bloquants de PG(2,q) ;
    - équivalence via Park–Pham, à un facteur log q près ;
    - borne supérieure O(q log q) ;
    - conjecture prouvée pour les unions de droites saturées, avec la constante exacte ;
    - obstruction : le « patch » linéaire, qui est exactement le cœur dur de #1159.
  - Démontrer E02 réfuterait la version « designs » (#664/Er81), pas #1159.

**Pour la percée voulue sur #1159 :** A01 dit où ne pas chercher (le définissable). E02 dit où est la difficulté : la structure des ensembles bloquants de taille Θ(p) dans les plans premiers. Le prochain pas le plus prometteur est un « lemme d'empreinte » pour les ensembles bloquants minimaux de taille ≤ Kp dans PG(2,p) (machinerie de Rédei / polynômes lacunaires). Côté positif, il faut viser les constructions non définissables (bandes, ensembles de Bohr, pistes C12/C13), éventuellement amorcées par des orbites de Singer de petit h.

---

## Details (English)

Classification rule: SOLID iff the logic verdict = holds AND the compute verdict = holds. Novelty is reported separately.

| Lead | Kind | Logic | Compute | Novelty/lit. | Status |
|---|---|---|---|---|---|
| A01 | theorem | holds | holds | holds (no prior statement found; folklore risk) | **SOLID**; novelty unknown, likely folklore-adjacent |
| A16 | partial theorem | holds | holds | holds (B not found in the literature; key papers unread) | **SOLID for (A)(B)(C) only**; main conjecture open |
| E02 | partial theorem | holds | **flawed** (numerical claims) | holds (Alon's note unread) | **NOT SOLID as packaged**; theorems sound, numerics must be corrected |

---

### A01 — no first-order definable bounded-cap blocking set in PG(2,q)

**Statement.** Let φ be a ring formula with parameters a, and let S_{q,a} ⊂ PG(2,q) be the set it defines projectively.

- **Thm A.** For each φ and C there are p0 and δ > 0 with the following property. If char F_q > p0 and every line meets S in ≤ C points, then ≥ δq² lines miss S.
- **Cor B (via the Chatzidakis–van den Dries–Macintyre dichotomy).** Either some line contains ≥ c·q points of S, or ≥ δq² lines are skew to S.
- **Lemma C (any characteristic).** If S^aff has ≤ C points on each vertical line, then S^aff lies in a curve V(f) with deg f ≤ D(φ,C). The proof uses compactness, ℵ1-saturation, and the fact that acl in a pseudofinite field is the relative algebraic closure.
- **Geometric step.** Split V(f) into rational lines, non-geometrically-irreducible components (≤ D² rational points by Bézout) and reflexive geometrically irreducible components. Then apply Entin's product-monodromy count (AGY Thm 3.2, eq. (3.1)): about Π(1/d_i)·q² lines are skew.

**Verdicts.**
- Logic: holds. The verifier fetched the AGY full text and confirmed that Thm 3.2 is stated exactly for reflexive unions with uniform error.
- Compute: holds.
  - Skew fractions for conic / cubic / conic ∪ cubic / conic ∪ 2 cubics at p = 31, 61, 101 tend to 1/2, 1/3, 1/6, 1/18.
  - The union fraction equals the product of the single-curve fractions to within 0.001.
  - The p = 11 degeneracy is explained: the chosen conic splits into two rational lines.
- Novelty: holds. Nothing in AGY or the literature mentions definable sets, and the dossier's PRIOR_ART entry L32 found nothing either.

**Caveats.**
- The char-0 alternative proof is only a sketch; it is optional.
- The reflexivity of the whole union is used implicitly (p > D plus biduality).
- The fixed-characteristic sharpness examples (Boros, Bruen–Fisher) were not checked, nor whether they are uniformly definable.

**Honest assessment.**
- *Does it advance #1159?* Not directly. It is a meta-obstruction: every bounded-complexity algebraic construction must have a line carrying ≥ c·q points. It neither proves "no" for primes nor gives a construction. It does say exactly where a positive construction must live: order-based or non-definable structure (intervals, Bohr sets), unbounded complexity (≈ log p curves), or randomness.
- *Publishable?* Plausibly, as a short note ("why algebraic constructions fail"). But the content is "AGY Thm 3.1 + standard compactness", and a model theorist may call Lemma C folklore. Novelty is unknown until an expert is consulted, which requires the user's go-ahead; no contact has been made.
- *Next steps.*
  1. Extend the theorem to (F_p, +, ·, <) or to a half-interval predicate. This is the real frontier, and Kowalski's non-definability of intervals suggests that interval/Bohr constructions genuinely escape.
  2. Make D(φ,C) and p0 effective via Galois stratification.
  3. Possibly extend to planes coordinatised by definable quasifields.

**Evidence.**
- /tmp/claude-0/s/421344227245/scratchpad/atk/A01/skew.py
- /tmp/claude-0/s/421344227245/scratchpad/atk/A01/skew_output.txt
- /tmp/claude-0/s/421344227245/scratchpad/atk/ref_A01_1/chk.py
- /tmp/claude-0/s/421344227245/scratchpad/atk/ref_A01_2/dl/agy.txt

---

### A16 — Singer-subgroup-invariant blocking sets

**Statement.** H is a Singer subgroup of order h, M = N/h, and μ counts Singer difference-set residues mod M.

- **(A) Spectral facts.** μ̂(χ) = G(χ)/q, |μ̂|² = q, Σμ = q+1, Σμ² = q+h, and the autocorrelation is h at every x ≠ 0. This is folklore (Gauss periods).
- **(B) Orbit-arc lemma.** Every line meets every H-orbit in ≤ ν(h) points, with √h ≤ ν(h) ≤ ⌊√(4h/3)⌋. The proof goes through the Moore determinant, the binomial curve x^a y^b = 1 with e = q+1 satisfying e² − e + 1 ≡ 0 mod h, Bézout, and Minkowski.
- **(C) Elementary exclusion.** If 2 ≤ C < p, then h ≤ (C−1)(p+1). A single blocking orbit must have h/p between the roots of x² − Cx + C, which is possible only for C ≥ 4.
- **(D) The window p^ε ≤ h ≤ Cp is OPEN.** The main A16 conjecture is not proved.
- **(E) MILP table.** Minimum invariant caps for p ≤ 107.

**Verdicts.**
- Logic: holds.
- Compute: holds.
  - (A), (B), (C) were checked independently for all divisors h with p ≤ 107.
  - All 25 claimed exact MILP entries were reproduced. The entry (67,31) is confirmed as cap 6, with caps ≤ 5 proven infeasible.
  - p = 283, h = 1101 gives cap 8 from a single orbit, as claimed.
  - Extra data point: PG(2,11) has a cap-4 blocking set invariant under the order-7 Singer subgroup.
- Novelty: holds. No equivalent statement was found. The closest work is Maruta 1995 and Szőnyi 1996 (Singer orbits are arcs when p ≫ M) and Giulietti 2002 (cyclic arcs of Singer type). Szőnyi 1996 is the most likely place for a binomial-curve argument, but it could not be read because the host is blocked.

**Corrections required before reuse.**
1. In (C), the equality case should read "μ ∈ {0, max μ}", not "{0, C}".
2. The claim "for h ≫ p the cap tracks 1 + (h−1)/(p+1)" is false on the table: for example (61,291) gives cap 11 against a bound of 5.7. The cap tracks max μ, not the averaging bound.
3. (B) is weak in some regimes. For Kestenband–Ebert orbits it gives ≈ q, while the truth is 2.
4. (B) was verified numerically only for prime q.

**Honest assessment.**
- *Does it advance #1159?* No. The only exclusion theorem is the trivial regime h > (C−1)p. Lemma (B) points the "wrong" way for A16: small orbits are √h-arcs, so they are good building blocks for positive constructions. Closing the window needs the phases of Gauss/Jacobi sums of order M ~ p^{1..2} over F_{p³}, which is beyond current technology. The heuristic difficulty equals that of the unrestricted problem.
- *Publishable?* Only as a section in a broader paper ("why symmetric constructions plateau at caps 6–8 for p ≤ 107"), together with (A), (B), (C) and the exact table. Present (B) as "likely folklore-adjacent; cf. Maruta 1995, Szőnyi 1996, Giulietti 2002" until those are read.
- *Next steps.*
  1. Read Szőnyi 1996 and Giulietti 2002 (needs network access to Springer and combinatorics.org).
  2. A theorem at h ≈ p would need lower bounds on trinomial roots in μ_h, i.e. a converse of the Kelley–Owen type.
  3. Use (B) positively: seed annealing (D03) with unions of small-h orbits at p = 23–67.
  4. Deprioritise A16 as a route to a negative answer.

**Evidence.**
- /tmp/claude-0/s/421344227245/scratchpad/atk/A16/singer.py
- /tmp/claude-0/s/421344227245/scratchpad/atk/A16/scan.py
- /tmp/claude-0/s/421344227245/scratchpad/atk/A16/scan_5_60.json
- /tmp/claude-0/s/421344227245/scratchpad/atk/A16/scan2.log
- /tmp/claude-0/s/421344227245/scratchpad/atk/ref_A16_0/chk.py
- /tmp/claude-0/s/421344227245/scratchpad/atk/ref_A16_1/ (v.py, checkA.py, milp.py, one.py)
- /tmp/claude-0/s/421344227245/scratchpad/atk/ref_A16_2/chk.py

---

### E02 — Alon's Conjecture 3.2 (random point-deleted PG(2,q))

**Statement.** R keeps each point with probability p. τ(R) is the least size of a B ⊂ R meeting every line that meets R. The conjecture says τ(R_{1/2})/q → ∞ whp.

- **(P1) Exact reduction.** Whp, τ(R) ≤ s iff R contains a blocking set of Π of size ≤ s. For a fixed B, the only randomness is p^{|B|}, so there is no Janson gain per candidate.
- **(P2) The naive first moment fails.** There are ≥ q^q minimal blocking sets of size ≤ 2q, so Σ2^{-|B|} ≥ (q/4)^q.
- **(P3) Park–Pham equivalence, up to a log q factor in density.** The conjecture amounts to a cheap fingerprint cover of the blocking sets. A (C log q)-spread family of O(q)-size blocking sets would refute it.
- **(P4) Monotonicity.** Truth at any fixed p implies truth at every smaller p. It would also disprove the Er81/#664 design version.
- **(Thm B) Upper bound.** Whp τ ≤ (p/ln(1/(1−p)) + o(1))·q ln q, i.e. ≈ 0.721·q ln q at p = 1/2. So f(q) = O(log q) is the most the conjecture can assert.
- **(Thm A) Saturated-line unions.** Unions of saturated lines need ≥ (1−o(1))·q log₂q points whp, and this is sharp. The Remark A′ extension to small patches is sketched only.
- **(O) Obstruction (heuristic about a method).** Union-bound arguments over patches cannot handle patches larger than ≈ q·ln(1/p)/ln q. The Thm B construction uses a linear-size patch.
- Conjecture 3.2 itself is **not settled**.

**Verdicts.**
- Logic: holds. All proofs were checked, including both Janson regimes and the union-bound exponents (16 vs 4.1·log₂q·ln q).
- Compute: **flawed**. The theorems are untouched; the problem is in the reported evidence:
  1. "τ_ub/(q ln q) ∈ [0.666, 0.693] for q = 11..29" is wrong.
     - q = 11 was never run.
     - A rerun gives proven optima 19 and 18 at q = 11 (ratios 0.72, 0.68), and 23–24 at q = 13 (0.69–0.72).
     - The dossier CSV has an exact 12 at q = 11 (ratio 0.455) and 21 at q = 13.
     - The true range is ≈ 0.45–0.72, and "τ/q from 1.6" is also inaccurate.
  2. "k* ≈ 2log₂q + 2 for q ≥ 47" is wrong. The rerun means are 15.3, 15.7, 17.3 at q = 47, 97, 197, i.e. ≈ 2log₂q + 4.2 at q = 47. The ratios k*/log₂q (2.75, 2.38, 2.27) do reproduce. Also, lineunion.py uses random lines, so k* is only an upper estimate of the Thm A threshold.
  3. The lineunion output was not saved to a file.
- Novelty: holds, but weakly. Nothing equivalent was found, but Alon's remark191 could not be fetched (host blocked). P1 is already in the dossier (14_DEEP_DIVES §4). P2 and Thm B are likely folklore, and Alon may well state the O(q log q) bound himself. Thm A is the most plausibly new item.

**Additional caveats.**
- The claim that "Thm B shows patches really are of linear size" is overstated. It shows that one construction uses a linear patch, not that optimal blocking sets need one.
- "General p is the same" in Thm A is asserted, not written out. It is routine: replace 2 by 1/(1−p).

**Honest assessment.**
- *Does it advance #1159?* Indirectly only. E02 is a variant: settling it would refute the design version #664/Er81, not #1159. Its main value is diagnostic. The obstruction isolates the same hard core as #1159, namely the absence of any structure or counting theory for blocking sets of size 2q–Kq in prime planes.
- *Publishable?* Thm A with the sharp constant, together with P3, is a reasonable short contribution only if Alon's note does not already contain it. First correct the numerics and fetch remark191.
- *Next steps.*
  1. Correct the two numerical claims and save the lineunion output. With that done, E02's partial theorems would be SOLID.
  2. The key target is a *fingerprint lemma*: every minimal blocking set of PG(2,p) of size ≤ Kp contains a W of size ≥ c_K·p drawn from a family of size ≤ (2−ε)^{|W|}, via Rédei/lacunary polynomials from a tangent line. Even K < 2 would give τ(R) ≥ (2−o(1))p, which is new. This is also the most #1159-relevant structural question raised by this batch.
  3. In parallel, search for spread families of O(q)-size blocking sets, which would refute the conjecture.
  4. Fetch Alon's remark191 (needs web.math.princeton.edu to be allowed).

**Evidence.**
- /tmp/claude-0/s/421344227245/scratchpad/atk/E02/code/exp.py
- /tmp/claude-0/s/421344227245/scratchpad/atk/E02/code/lineunion.py
- /tmp/claude-0/s/421344227245/scratchpad/atk/E02/code/run_a.txt
- /tmp/claude-0/s/421344227245/scratchpad/atk/E02/code/run_b.txt
- /tmp/claude-0/s/421344227245/scratchpad/atk/ref_E02_1/ (r11.txt, lu.txt, chk.py)
- /home/user/erdos-1159/docs/dossier/erdos1159_dossier_2026-12-09/data/alon_random_half_sim.csv

---

### Bottom line for the #1159 breakthrough goal

- **Nothing in this batch is a breakthrough.** The one SOLID full theorem (A01) is a rigorous no-go for every definable, i.e. bounded-complexity algebraic, construction in large characteristic. It is a useful map of where not to look, and it is likely folklore-adjacent.
- **Where the batch points:**
  - *Negative direction:* the bottleneck is structure for blocking sets of size Θ(p) in PG(2,p). The fingerprint lemma (E02 next step 2) is the sharpest concrete formulation found here.
  - *Positive direction:* only non-definable constructions remain, i.e. order/Bohr/strip sets (C12/C13), randomness, or unbounded-degree curve unions. Small-h Singer orbits (A16(B)) are certified √h-arcs and are natural building blocks.
- **Labels.** No conjecture here has been upgraded to a theorem beyond what is stated. A16(D) and Alon's Conj. 3.2 remain open. Novelty is unconfirmed for all three leads.
