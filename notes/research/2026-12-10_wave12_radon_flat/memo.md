# Memo: W12-radon and W12-flat (Erdos #1159)

## Résumé (français)

**Bilan : aucune percée.** Les deux pistes aboutissent à des **obstructions de méthode**. Elles ferment deux voies, mais aucune ne borne c(PG(2,p)), ni vers le haut ni vers le bas.

**Aucun résultat n'est SOLIDE.** Pour chaque piste, la vérification logique et la vérification numérique ont rendu le verdict « flawed ». Les erreurs sont ponctuelles et réparables, et elles n'inversent aucune conclusion. Mais tant que les énoncés ne sont pas corrigés, ils ne sont pas valides tels qu'écrits.

- **W12-radon (A07, Radon / p-adique / dual).**
  - La reformulation duale est littéralement le problème primal, puisque la matrice d'incidence A est inversible.
  - Le réseau Z^{droites}/A Z^{points} a pour exposant p(p+1). Toute l'information entière vit mod p(p+1).
  - Mod p, la contrainte est vide : les constantes et les pseudo-exemples droite∪conique la satisfont.
  - Le seul invariant entier supplémentaire est le « décalage » t mod (p+1).
  - Bonne partie, vérifiée par les deux vérifications : inégalité de variance pour les poids entiers signés (P4). Elle donne cap 3 impossible pour q ≥ 5, et, à C=4, au plus 3 défauts négatifs.
  - **Erreur :** l'affirmation « la bi-valuation mod p^2 équivaut au problème entier » est fausse telle qu'énoncée. Contre-exemples :
    - f = Aδ_x + 1 (décalage non nul) ;
    - à C = p, f = (p−1)Aδ_x + 1.
  - **Correction :** il faut exiger les deux valeurs, t ≡ 0 mod (p+1), et C ≤ p−1.
  - Nouveauté : non trouvée dans les sources consultées. Le contenu est élémentaire, et en partie connu (SNF : Black–List, Chandler–Sin–Xiang ; cap 3 : Béres–Illés 1993).
- **W12-flat (B07, analogie Littlewood/BBMST, cosets de Singer).**
  - Énoncés exacts : identité L2 (T1), cécité aux phases (T2), inversion (T3), mélange spectral (T4).
  - Le bilan quantifié de l'étape de Spencer montre qu'on retombe sur la barrière Θ(log q).
  - La marche numérique donne des caps 6, 8, 9 pour p = 31, 61, 127. C'est du niveau du glouton, et ce sont des témoins, pas des bornes.
  - **Erreurs :**
    - la reformulation « équivalente » de T3 oublie la normalisation (contre-exemple : le faisceau d'un point) ;
    - la borne sur K est fausse d'un facteur 2 ;
    - T4 est heuristique, pas une obstruction ;
    - la constante « 16 ln q » devrait être 64 ln q ;
    - « exactement » et « presque indépendant de p » sont contredits par les données de la piste elle-même ;
    - les valeurs gloutonnes du dossier sont mal citées.
  - Nouveauté : **connu**. T1, T3 et T4 sont classiques (Hughes–Piper, Vinh 2011, Haemers) ; T2 relève du folklore.

**Publiable ?** Non en l'état. Au mieux, une remarque ou un lemme dans une note de synthèse : P4 côté radon, la décomposition d'O-Spencer côté flat.

**Suite proposée :**
1. Ne plus investir dans les raffinements mod p, réseau ou Fourier de A07 et B07.
2. Seules pistes restantes :
   - (a) une méthode polynomiale véritablement sur Z/p^2 (Rédei sur l'anneau de Galois, divisibilité de type Ax–Katz/Ward). Il faut d'abord tester qu'elle voit le décalage t.
   - (b) des constructions à « déficit concentré sur peu de faisceaux », ou exploitant les phases de Gauss (T2/T4 comme principes de conception).
   - (c) option bon marché : tester par SAT à p=13 les cap-4 signés avec au plus 3 défauts.

---

## English details

Criterion: a result is **SOLID** only if logic = holds **and** compute = holds. Verdict order below is logic, compute, novelty.

### Lead 1: W12-radon (A07: Radon transform / Fourier rigidity, dual line-weighting)

**Outcome kind:** obstruction (closes a lead).

**Statement (summary).**
- **P1.** A is invertible, with A^{-1} = ((q+1)A^T − J)/(q(q+1)).
  - Suppose A^T f takes values in {c, c+q}, with the high value on T. Then f = A1_T + λ·1, where λ = (c−|T|)/(q+1) is an integer.
  - So the "rigidity theorem" for two-valued Radon transforms is tautological: such f are exactly the shifted load vectors.
- **P2.** Moment identities: Σf = s(q+1) and Σf² = s(s+q).
- **P3.** For q = p prime:
  - Z^{lines}/A Z^{points} ≅ (Z/p)^{(p²+p)/2 − 1} ⊕ Z/(p(p+1)). SNF checked for p ≤ 13.
  - Every integer f with f mod p in C_p decomposes as f = Am + t·j. The class t mod (p+1) = Σf mod (p+1) is an invariant (the "shift").
  - Mod p the constraint is vacuous: constant f satisfy it, and so do the line∪conic pseudo-examples (t = 1).
  - The claim that mod-p² two-valuedness is the whole problem is the **flawed** part; see below.
- **P4.** Variance rigidity for signed integer weightings m with all line sums in [1, C]. Put M = Σm and E = Σm(m−1). Then
  qE + M² − ((C+1)(q+1) − q)M + Cn ≤ 0.
  - Cap 3 is impossible for q ≥ 5, even with signed weights.
  - At C = 4, E ≤ 6 + 9/(4q), so there are at most 3 defects.
- **P5.** The Ball–Blokhuis–Mazzocca Frobenius step needs all intersection numbers in one residue class mod p^e. That is impossible for loads {1..C} at prime p.
  - The carry is 1_S = binom(A^T f, p) + const (mod p), which lives over Z/p².
  - The Fourier-slice / Parseval computation gives back only the variance inequality.

**Verdicts.**

| Check | Verdict | Key point |
|---|---|---|
| Logic | **flawed** | P1, P2, P4, P5 and the P3 lattice part are correct; the P3 mod-p² claim is false (three issues below). |
| Compute | **flawed** | SNF (p = 2..7), verify_props.py (p = 7..17) and the P4 algebra reproduce. The mod-p² equivalence fails at C = p, checked for p = 5, 7, 11, 13 (ref_W12-radon_1/t.py). |
| Novelty | **holds** (not found in sources searched) | The combination is not found anywhere. Its parts are known: SNF (Lander, Black–List, Chandler–Sin–Xiang), Hamada rank, type-(m,n) divisibility (Tallini Scafati), cap 3 impossible (Béres–Illés 1993), variance/Bruen identities. |

The three problems with the mod-p² claim, from the logic check:
- (a) It must require that both values occur. A constant f is trivially "two-valued".
- (b) It must require the shift to vanish: λ = 0, i.e. t ≡ 0 mod (p+1). Counterexample: f = Aδ_x + 1 has values in {1, 2} and A^T f is exactly two-valued with gap p, yet no 2-cap blocking set exists.
- (c) The hypothesis must be C ≤ p−1. Counterexample at C = p: f = (p−1)Aδ_x + 1.

Further notes from the logic check:
- "Strictly weaker for C ≥ 5" is heuristic, not proved.
- "Not an F_p-polynomial in the residues" is unproved.
- P5 applies to Desarguesian planes only.
- Positive remark: rank_p A = (p²+p+2)/2 follows for **every** plane of prime order, not only PG(2,p), from det A and the exponent. Hamada is not needed.

**SOLID?** No: logic and compute are both flawed. The pieces that would be SOLID after restatement are P1, P2, P4 and the P3 lattice/shift structure. These were verified by both checks. P4 is the most useful of them: it shows the signed relaxation at C = 4 is the original problem up to at most 3 defects.

**Corrected statement of the mod-p² item.** Take integer f with values in [1, C], C ≤ p−1. Suppose A^T f takes exactly two values mod p², differing by p, and Σf ≡ |T| (mod p+1). Then f = A1_T, where T is the high set and is a blocking set with cap C. The proof given goes through under these hypotheses.

**Honest assessment.**
- Advances #1159? No. It shows that A07 (dual, lattice, mod p, Fourier-slice) carries no information beyond line-local counting, so it closes the lead.
- Publishable? Not by itself. P4 (signed variance rigidity with C = 4 defect bound) plus the "mod p vacuous / shift invariant" remark could be a lemma in a survey-style note. Novelty is unverified and the result is probably folklore in spirit.
- Next step:
  - (i) Only a genuine Z/p² method remains: a Galois-ring Rédei polynomial, or Ax–Katz/Ward divisibility applied to binom(A^T f, p). First check that it can distinguish t = 1 (line∪conic) from t = 0.
  - (ii) Cheap: a SAT test at p = 13 for signed cap-4 weightings with at most 3 negative defects, using the existing pipeline.

Evidence: ./W12-radon/{plane.py, snf.py, verify_props.py, relax.py, r2sat.py}, ./ref_W12-radon_1/t.py

---

### Lead 2: W12-flat (B07 flat convolutions / Littlewood–BBMST analogy; C06/D12 Singer pieces)

**Outcome kind:** obstruction (for a method), plus numerical evidence.

**Statement (summary).** Setting: cyclic PG(2,q), D a Singer set, L_S(t) = |S ∩ (D+t)|.
- **T1.** ‖Lf − mean‖₂² = q‖f − mean f‖₂². L2-flatness is automatic, so the problem is purely L∞. This holds in every projective plane.
- **T2.** Any argument that uses only |Ŝ| and |D̂| = √q cannot certify a cap below about √q. The bound is attained by changing the phases. So flatness has to come from the Gauss-sum phases.
- **T3.** S ↦ L_S is injective. L is a load vector iff its pencil sums are {s, s+q} with s = ΣL/(q+1).
- **T4.** Expander-mixing bound |E| ≤ q|T|/(1−δ)², together with |T| ≥ |E|/Δ_E. The claimed "no localization" conclusion is drawn from this.
- **O-Spencer.** With K binary pieces and mean load μ, the ratio of constraints to variables is about q/μ. The Lovett–Meka step then needs λ ≈ 4√(ln q), which leads back to cap Θ(log q). Singer-subgroup cosets reduce to the same cyclic problem.
- **O-generic.** Conditional on the exact form of Alon's #664 family: no variance-sensitive sparse Spencer theorem with absolute constants exists.
- **Computation.** Variance-aware edge walk followed by a CP-SAT finish gives caps 6, 8, 9 at p = 31, 61, 127. These are witnesses only.

**Verdicts.**

| Check | Verdict | Key point |
|---|---|---|
| Logic | **flawed** | T1, T2, T3 iff and the T4 inequalities are correct; three errors listed below. |
| Compute | **flawed** | T1–T4, the Singer-quotient identity and the caps 6/8/9 are reproduced (direct counting; at p = 61 the size was 242 vs the 241 reported). Five mismatches listed below. |
| Novelty | **known** | T1 and T3 are standard (Hughes–Piper). T4 is Vinh 2011 / Haemers spectral incidence. T2 is folklore (dossier O7/O8). O-Spencer sharpens O7, O13 and Spencer 1985. O-generic is O2. |

Logic errors:
1. The "equivalently" in T3 drops the normalisation. Counterexample: the pencil of a point has pencil sums {1, q+1}.
2. The O-Spencer statement says K ≤ μN/(q+1); the proof gives 2μN/(q+1).
3. T4 is heuristic: it relies on an unproved "spread" assumption, and even then the conclusion is only that the correction has load O(1).

Compute mismatches:
1. The factor 2 in the K bound.
2. "16 ln q" should be "64 ln q".
3. "Stalls exactly" is only approximate. Examples: p=61, c=8 has 13 alive vs 6 tight; p=127, c=8 has 55 vs 30.
4. τ(c) is not "nearly independent of p": at c = 4 it falls by a factor of about 2.7 from p = 31 to p = 211.
5. The dossier greedy values are misquoted: there are no greedy runs at p = 31 or 61.

Further caveats:
- The CPU budget (~40 min) exceeded the 30-minute limit.
- "Generic discrepancy cannot work" leans on O-generic, which is conditional.
- The novelty check adds that O-Spencer assumes a uniform λ. Non-uniform λ_j are not ruled out.

**SOLID?** No. The correct rigorous items (T1, T2, T3 iff, T4 inequality) are **known/folklore**. They would pass both checks after the fixes, but they add no new mathematics.

**Honest assessment.**
- Advances #1159? No. It is a careful, quantified account of why BBMST-style "structure plus Spencer correction" rounding gets stuck at Θ(log q) in the plane. That is consistent with the dossier obstructions O2, O7 and O13, and the numerical caps track greedy and log p.
- What survives is design guidance: a YES construction must create deficits concentrated on few pencils, or exploit Gauss-sum phases.
- Publishable? No. At most a paragraph in an obstructions section.
- Next step:
  - (a) Measure pencil concentration Δ_E/(q+1) vs |E|/N of the external-line sets for natural bounded-cap bases (conic unions, Singer-quotient sets), p ≤ 211.
  - (b) Compute the phase correlation Σ_ξ Ŝ(ξ)·conj(D̂(ξ))·e(tξ/N) for the known cap-5 and cap-6 witnesses (p = 23, 29, 31, 67).
  - (c) Obtain Alon's remark191 text so O-generic can be stated unconditionally. This needs the web.math.princeton.edu host, which is unreachable from this session.

Evidence: ./W12-flat/{singer.py, identities.py, walk.py, sweep.py, capexp.py, sweep_out.jsonl, cap31.jsonl, cap61.jsonl, cap127.jsonl}, ./ref_W12-flat_1/{ident.py, known.py, rerun.py, r127.txt}

---

### Overall

| Lead | Kind | Logic | Compute | Novelty | SOLID | Advances #1159 |
|---|---|---|---|---|---|---|
| W12-radon | obstruction | flawed (mod-p² claim) | flawed (C = p counterexample) | not found in sources searched (elementary) | no | no (closes A07) |
| W12-flat | obstruction + evidence | flawed (T3 normalisation, K factor 2, T4 heuristic) | flawed (constants, "exactly", τ, misquoted greedy) | known | no | no (closes B07) |

The status of #1159 is unchanged by this wave: there is no bound on c(PG(2,p)) as p → ∞ in either direction. The two leads now closed are A07 and B07, including the C06/D12 Singer cosets used as pieces.
