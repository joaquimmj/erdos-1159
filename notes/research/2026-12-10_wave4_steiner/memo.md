# Memo: lead W4-steiner (Erdős #1159, wave 4)

## Résumé (français)

- **Piste : W4-steiner.** Elle aboutit à un théorème partiel, à des obstructions et à une conjecture.
- **Verdicts :**
  - logique = **holds** (deux défauts d'énoncé à corriger) ;
  - calcul = **flawed** (mauvaise plage déclarée pour la LP (O), et des valeurs citées qui n'apparaissent dans aucun fichier) ;
  - nouveauté = **known**.
- **Statut : NON SOLID.** Le critère exige logic=holds ET compute=holds.
- **Contenu mathématique :**
  - **T1.** Version « robuste » du théorème de divisibilité (n−m) | q de Tallini Scafati : les droites « mauvaises » recouvrent S ou son complémentaire. Correct, mais folklore.
  - **T2(a).** Un ensemble de type (1,4) force 3 | q. Classique.
  - **T2(b).** Aucun ensemble (0,1,4) avec au moins deux blocs en caractéristique 0. C'est l'inégalité de Hirzebruch, déjà connue.
  - **T2(c).** Pour v ≥ 13 fixé, seuls un nombre fini de p conviennent (spreading-out). Remarque routinière ; la condition v ≥ 13 manque dans l'énoncé.
  - **T2(d).** Le SAT donne UNSAT à p = 5 et 7, résultat reproduit indépendamment. p = 11 n'est pas conclu.
  - **(O).** Une LP de profils avec moments d'ordre 1 et 2 reste faisable avec D = t2 + t3 nettement sous le seuil 3q + 9/8 requis pour c ≥ 5.
    - C'est un **indice numérique**, pas un théorème d'obstruction. L'énoncé « aucun argument de comptage ne peut prouver c ≥ 5 » est surinterprété.
    - La plage « 1,2q à 1,8q » est fausse pour q = 5 (2,0q) et q = 7 (1,0q).
- **Avancée sur #1159 : aucune.** La piste montre que le comptage de type Steiner, ou par moments de profils, ne suffira pas à prouver c(PG(2,p)) ≥ 5.
- **Publiable ?** Non en l'état. Une note courte serait au mieux envisageable si la conjecture (0,1,4) pour pgcd(q,6) = 1 était démontrée.
- **Prochaine étape :** trancher (0,1,4) à p = 11 et 13 avec une meilleure brisure de symétrie. Puis certifier la LP en arithmétique rationnelle exacte. Enfin, chercher une information globale qui voit que p est premier (p-fermeture, Rédei).

---

## English details

### Lead W4-steiner

**Outcome kind:** partial-theorem, plus computational evidence and a conjecture. It does **not** prove c(PG(2,p)) ≥ 5.

**SOLID?** **No.** Logic = holds, compute = flawed. Novelty = known for every theorem-level part.

### Statement (corrected per the verifiers)

Notation: N = q²+q+1, s = |S|, l(L) = |L ∩ S|.

**T1 (any projective plane of order q).**
- Let m and d ≥ 2 be integers with d ∤ q. Call a line *bad* if l(L) ≢ m (mod d).
- If s + q − m(q+1) ≢ 0 (mod d), every point of S lies on a bad line.
- If s − m(q+1) ≢ 0 (mod d), every point off S lies on a bad line.
- The two residues differ by q, so at least one of the two cases applies.
- Cap-4 corollary (m = 1, d = 3, 3 ∤ q): #bad ≥ min(⌈s/3⌉, ⌈(N−s)/(q+1)⌉).
- This is weaker than the wave-1 bound A03-T1, D = t2 + t3 ≥ q − 1, for blocking cap-4 sets.

**T2. (0,1,4)-sets** (every line meets S in 0, 1 or 4 points).
- **(a)** A (1,4)-set, i.e. the blocking case, forces 3 | q. This is classical.
  - A square discriminant 24q+9 is a consequence of this, not an equivalent condition.
- **(b)** Over any field of characteristic 0, no (0,1,4)-set has ≥ 2 blocks.
  - Proof: Hirzebruch's inequality applied to the dual arrangement, which has only quadruple points.
- **(c) [corrected]** For each fixed v ≥ 13 (equivalently, ≥ 2 blocks), PG(2,p) contains a (0,1,4)-set of size v with ≥ 2 blocks for only finitely many primes p.
  - Proof: Nullstellensatz spreading-out.
  - The statement as originally written omitted "≥ 2 blocks". It is then false for v = 1 and v = 4 (a point; four collinear points).
  - The bound is not uniform in v and says nothing about the relevant regime v ~ 2p.
- **(d) Computation.**
  - p = 5 and p = 7: UNSAT for ≥ 2 blocks.
  - p = 11: inconclusive (runs timed out at 10 and 25 min).
- **Conjecture.** A (0,1,4)-set with ≥ 2 blocks exists in PG(2,q) only if gcd(q,6) > 1.
  - Known examples: AG(2,4) in PG(2,4) and PG(2,16); PG(2,3) in PG(2,3^k).
  - Status: open as far as the novelty search found.

**(O) LP evidence [downgraded from "obstruction" to "evidence"].**
- The LP is over point-profile frequencies. It includes all first-moment identities and the 10 exactly determined second-moment identities Σ_X n_i n_j = t_i t_j + δ_ij q t_i.
- It is feasible with D well below the c ≥ 5 threshold 3q + 9/8. D is determined by s: D = 2(s(q+1) − N) − s(s−1)/2, with maximum (24q+9)/8.
- Minimum D found by the re-run (verifier 2):

| q | min D | D / q |
|---|---|---|
| 5 | 10 | 2.0 |
| 7 | 7 (at s = 22) | 1.0 |
| 11 | 19 | 1.73 |
| 13 | 19 | 1.46 |
| 17 | 31 | 1.82 |
| 19 | 22 | 1.16 |
| 23 | 34 | 1.48 |
| 29 | 43 | 1.48 |
| 31 | 49 | 1.58 |
| 37 | 46 | 1.24 |

- LP residuals are ≤ 1e-11 (unscaled), so the feasibility is real. However, it is floating-point HiGHS output, not an exact rational certificate.
- SAT-found blocking cap-4 sets have D/q in 2.0–3.2 (p = 5) and 2.29–3.14 (p = 7).
- At q = 5, the LP minimum D = 10 is attained by actual SAT sets, at the level of D. So the claim that "LP-minimal profiles are not realised" is overstated.

### Proof status (summary)

- **T1.** The proof is a one-line incidence count: Σ_{L∋X} l(L) = s + q·1_S(X), then reduce mod d. Correct.
  - Tested on all 500 SAT sets by verifier 2.
- **T2(a).** Both cases of T1 have no bad lines, so both residues are ≡ 0 (mod 3), which forces 3 | q. Correct.
- **T2(b).**
  - v ≥ 13 because S is an S(2,4,v) with v > 4.
  - In the dual arrangement every intersection point has multiplicity exactly 4.
  - Hirzebruch's inequality applies because t_v = t_{v−1} = t_{v−2} = 0, and gives 0 ≥ v, a contradiction.
  - Lefschetz principle extends this to any field of characteristic 0. Correct.
- **T2(c).**
  - Encode the conditions: det = 0 on triples inside a block, det ≠ 0 on all other triples (Rabinowitsch variable for the inequations).
  - No solution over C, so by the Nullstellensatz some integer M_D lies in the ideal over Z.
  - Take the union over the finitely many designs D. Correct, given the v ≥ 13 hypothesis.
- **T2(d).**
  - Encoding (sat014b.py): frame placed in S, line z = 0 a block, branching on its two extra points.
  - Verifier 1 checked the symmetry breaking. It is valid: any embedded S(2,4,v) with v ≥ 13 contains a quadrangle, and for p prime PGL(3,p) is the full collineation group.
  - Verifier 2 reproduced UNSAT at p = 5 and 7 with an independent encoding (my014.py, Glucose4, totalizer, frame only).
  - Verifier 2 also reproduced the sanity checks: SAT for PG(2,3) at p = 3, and SAT for Hesse (0,1,3) at p = 7.
- **(O).**
  - The model is correct; both verifiers checked the moment identities, which hold exactly on all 500 sets.
  - The conclusion "no profile/second-moment argument can prove c ≥ 5" does **not** follow:
    - The LP is a real relaxation, so integrality and global congruences on the frequencies are not captured.
    - "Strongest LP" is unproved.
    - Only finitely many q were tested, and numerically.

### Verdicts

1. **Logic: holds.**
   - No false lemma, and no Desarguesian-only fact is used in general planes.
   - Required fixes:
     - add "≥ 2 blocks / v ≥ 13" to T2(c);
     - downgrade (O) from obstruction to evidence;
     - change "equivalently" to "consequently" in T2(a).
2. **Compute: flawed.**
   - All the mathematics and the SAT results reproduce.
   - The mismatches are:
     - the (O) range "1.2q–1.8q for every prime 5 ≤ q ≤ 37" is wrong at q = 5 (2.0q) and q = 7 (1.0q);
     - the stated gap "at least about 1.7" is about 1.61 at q = 5;
     - the q = 5..13 values (including the quoted q = 11, D = 19) are absent from the evidence files, since lp2_out.txt only covers q = 17..37;
     - "LP minima not realised" is false at q = 5;
     - T2(c) as worded is false.
   - These are reporting errors. They do not undercut the qualitative conclusion: the corrected numbers make the LP gap *larger* at q = 7.
3. **Novelty: known.**
   - T1 is folklore (Tallini Scafati style).
   - T2(a) is classical.
   - T2(b) is Hirzebruch 1983 read through duality: complex arrangements cannot have only quadruple points. It is restated in the recent literature, e.g. arXiv 2504.05872.
   - T2(c) is a routine corollary.
   - (O) and T2(d) are computations; no matching paper was found.
   - The conjecture (no (0,1,4)-set with ≥ 2 blocks when gcd(q,6) = 1) appears open. Related work that does not settle it: Korchmáros 1980; Bichara–Korchmáros 1980; "Sets of type (0,n) in Steiner systems…"; Beutelspacher–Metsch 1987.

### Honest assessment

- **Does it advance #1159?** No.
  - The exact Steiner form of the core question is either classical (blocking case: 3 | q) or open in the relevant range v ~ 2p (non-blocking (0,1,4) case).
  - Its main value is diagnostic. Steiner-design counting and point-profile moment counting, even the characteristic-0 Hirzebruch analogue (≈ 2q–2.67q), fall short of the 3q threshold needed for c ≥ 5.
  - This sharpens the wave-1 conclusion that "counting is exhausted", and now covers second moments.
  - A c ≥ 5 proof for primes needs global information sensitive to p being prime.
- **Publishable?** Not as is.
  - The theorems are known.
  - The LP evidence is not certified.
  - A proof of the (0,1,4) conjecture for gcd(q,6) = 1 would be a genuine small result, as a note on sets of type (0,1,n). It would not by itself settle #1159.
- **Next steps (in order).**
  1. Fix the write-up: add the T2(c) hypothesis, relabel (O) as evidence, correct the q = 5 and 7 numbers, and regenerate an lp2_out covering q = 5..37.
  2. Certify LP feasibility at a few q with exact rational arithmetic.
  3. Settle (0,1,4) at p = 11 and 13. Use stronger symmetry breaking: a fixed point O ∈ S plus a tangent, the column form, and branching on v ∈ {13, 16, 25, 28, 37}.
  4. Try to prove the conjecture with the polynomial F_m(T) = Π_c g_c(T + mc) = A_m B_m^4 and Ball–Blokhuis–Mazzocca-style formal roots.
  5. For c ≥ 5 itself, move to non-counting information:
     - in-S second moments bounded via Pasch/quadrilateral counts in the approximate S(2,4,2q);
     - the A03 p-closedness lead.

### Evidence files

Lead: ./W4-steiner/
- pg.py
- sat014.py, sat014b.py, sat014_out.txt, sat11.txt
- lp2.py, lp2_out.txt, lp1_out.txt
- cap4.py, cap4_p5_my.json, cap4_p7_my.json
- analyze.py, analyze_out.txt

Compute verifier: ./ref_W4-steiner_1/
- my014.py (independent SAT encoding)
- chk.py (checks on the 500 sets)
- resid.py (LP residuals)
- lp2.py

Compute budget: the lead used about 45 CPU-min against a ~30 CPU-min budget, mostly on the inconclusive p = 11 SAT run.
