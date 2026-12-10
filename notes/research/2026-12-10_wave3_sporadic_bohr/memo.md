# Memo: W3-sporadic and W3-bohr (Erdos #1159)

Date: 2026-12-10. Sources: lead reports and the three verifier verdicts for each lead (logic, compute, novelty). Repo opened read-only; nothing was committed.

---

## Résumé (français)

**Aucune des deux pistes ne résout #1159.** Les deux donnent des **obstructions** rigoureuses et élémentaires, plus des sous-produits numériques vérifiés. Ni l'une ni l'autre n'est SOLID *telle qu'énoncée*, car pour chacune le vérificateur « compute » a rendu le verdict *flawed*. Une fois corrigées, les deux deviennent solides. Les corrections sont mineures pour W3-sporadic ; pour W3-bohr il faut retirer la conclusion principale.

**W3-sporadic** (théorème partiel ; verdicts logic=holds, compute=flawed, novelty=holds).
- Identification des ensembles bloquants sporadiques à petit cap avec des configurations de groupes exceptionnels :
  - le 31-ensemble de cap 6 dans PG(2,19) est la configuration icosaédrique I31, de stabilisateur A5 ;
  - les ensembles BBW de PG(2,7) (12 points) et de PG(2,13) (21 points) viennent de la configuration de Hesse (groupe G216) ;
  - les 21 centres de Klein dans PG(2,11) ont un stabilisateur d'ordre 168.
- « Principe des racines serrées » : un ensemble K de m points est bloquant ssi q² − (m−1)q + (E−m+1) = 0, où E ne dépend que de l'espace linéaire induit. Une configuration fixe bloque donc pour au plus deux ordres q.
- Comptage de paires : un « cœur » de type plan d'ordre n force un cap ≳ √p.
- Nouvelles bornes supérieures vérifiées indépendamment : c(PG(2,31)) ≤ 5, c(PG(2,37)) ≤ 5, c(PG(2,43)) ≤ 5.
- Erreurs relevées :
  - E(Klein-101) vaut 3391 à p=127 : c'est un premier mauvais, la valeur char-0 probable est 3727 (la conclusion reste vraie) ;
  - faute de frappe dans l'inégalité C2 (il manque un facteur |T|) ;
  - « 2–2,5p » est faux à p=19 ;
  - deux fichiers icosa31_p59/p61 sont obsolètes.
- Nouveauté :
  - V12 = Hesse dual est déjà connu (Blokhuis, ICM 2002) ;
  - H21 = 9 points d'inflexion + 12 sommets, avec stabilisateur 216, n'a été trouvé nulle part, mais BBW 2003 §5 n'a pas pu être lu ;
  - la quadratique est du folklore ;
  - les records sont nouveaux seulement par rapport au dossier : Illés–Pisinger n'ont pas été consultés.

**W3-bohr** (théorème partiel ; verdicts logic=flawed, compute=flawed, novelty=holds).
- Théorème B : un ensemble de Bohr de rang r, avec points à l'infini et réparations affines |E| ≤ εp, a un cap ≥ c·p^{2/(r+1)} pour r fixé.
- Pour des fréquences non parallèles et un rang quelconque, le cap est ≥ (2−o(1)) ln p / ln ln p. Il est ≥ c ln p seulement si δ = T/p reste minoré.
- **La conclusion « pas de régime sous-logarithmique » est fausse telle qu'énoncée**, car ln p / ln ln p est lui-même sous-logarithmique. Les deux premiers vérificateurs le relèvent tous les deux.
- La preuve de (f) a un trou, réparable par une disjonction de cas.
- Numériquement la classe est dominée par le glouton : 24 contre 11 à p=499.
- La nouveauté est probable mais les ingrédients sont élémentaires (Dirichlet + comptage de classes parallèles).

**Bilan.** Ces deux pistes vont dans la note des barrières (« barriers note ») comme obstructions, une fois les énoncés corrigés. Elles ne sont pas publiables seules ; elles pourraient l'être comme section d'un article « obstructions / constructions explicites ». Prochaine étape la plus utile : lire BBW 2003 §5 et Illés–Pisinger (accès réseau requis), et fermer la lacune « multi-directions » de W3-bohr.

---

## Verdict table

| Lead | Kind | Logic | Compute | Novelty | SOLID? |
|---|---|---|---|---|---|
| W3-sporadic | partial-theorem (identification + obstruction + records) | holds | **flawed** (one wrong number, one misstated inequality) | holds (partly known) | **No as stated.** After the listed corrections, (A), (B), (C1), (C2) and (D) all have logic and computation confirmed. (E) is uncertified SAT evidence. |
| W3-bohr | partial-theorem (obstruction for a construction class) | **flawed** (overclaimed headline; gap in (f)) | **flawed** (same overclaim; two inaccurate numbers) | holds (no prior statement found) | **No as stated.** Theorem B (a)-(e), (f) with its repair, and Corollaries 1-3 are SOLID in their restricted form. |

SOLID rule applied: SOLID requires logic=holds and compute=holds. Neither lead meets it as submitted, so the solid content is listed below in corrected form.

---

## 1. W3-sporadic

### Outcome kind
Partial theorem. It has three parts: an identification of the sporadic sets, an elementary obstruction to "fixed sub-configuration" constructions, and new verified computational upper bounds. It does not settle #1159.

### Statement (corrected form)

**(A) Identification.** Proved by explicit computation and checked by independent verifiers.
- A1. The 31-point minimal cap-6 blocking set of PG(2,19) found in W2 is projectively equivalent to I31 reduced mod 19. I31 is the set of 6+10+15 icosahedral rotation axes. The collineation g = [[2,3,7],[2,11,17],[12,18,7]] maps one onto the other; verifier 2 checked this. Its stabiliser has order 60 (A5); the 15 six-secants and 6 five-secants are polars of axes under x²+y²+z².
- A2. Hesse configuration:
  - The BBW 12-set in PG(2,7) is V12, the 12 vertices of the 4 singular triangles of the Hesse pencil (dual Hesse configuration 12_3 9_4). Its spectrum is {1:36, 2:12, 4:9}, E=39, and its stabiliser has order 216.
  - H21 (9 flexes + 12 vertices) in PG(2,13) has spectrum {1:126, 2:36, 4:9, 5:12} and stabiliser order 216. Both verifiers reproduced this.
  - BBW's uniqueness is confirmed through Blokhuis's ICM survey. So these are *the* sporadic examples at p=7 and p=13, up to equivalence.
  - H21 is a double blocking set of PG(2,7).
- A3. The repo's Klein 21-set in PG(2,11) has stabiliser of order 168.

**(B) Tight-root principle.** Rigorous. Let K be a set of m points in a projective plane of order q (any plane, not necessarily Desarguesian). Let E = Σ_ℓ (|K∩ℓ|−1)^+. Then K is blocking iff q² − (m−1)q + (E−m+1) = 0.
- E depends only on the abstract linear space induced on K.
- Hence a fixed abstract linear space blocks for at most two orders q, with q1+q2 = m−1 and q1·q2 = E−m+1.
- Verifier 1 notes that good reduction is not needed for this; "at most two primes" should read "at most two residue-field sizes".
- Root pairs (checked): V12 {4,7}; H21 {7,13}; K21 {9,11}; I31 {11,19}; Baer subplane PG(2,n) {n, n²}.

**(C) Obstructions.** Elementary.
- C1. A fixed configuration blocks PG(2,p) for only finitely many p. Novelty verifier: this is already trivial from Blokhuis's bound |B| ≥ 3(p+1)/2. B sharpens it to at most two orders.
- C2, corrected form. Suppose a set R of lines carries a fraction θ of the pairs of T ⊆ S, and S has cap C. Then **C(C−1) ≥ θ|T|(|T|−1)/|R|**. The statement had dropped the factor |T|; the proof had it right.
  - A core with |T| ≥ cp and |R| ≤ λ|T| therefore forces C ≳ √(θcp/λ).
  - A blocking set of PG(2,p) with cap C (and size s ≥ 3(p+1)/2) has at least s(s−1)/(C(C−1)) secant lines with 2 or more points.
  - The pair-weighted harmonic mean of the loads is exactly s(s−1)/E. For s = κp it tends to κ²/(κ−1) ≥ 4. This is only asymptotic: it drops below 4 near s ≈ 2p at finite p.
- C3. Exceptional primitive subgroups of PGL(3,p), p prime, have order ≤ 360. The claim is restricted to **primitive** groups: imprimitive, monomial and reducible groups, Singer normalisers and PGL(2,p) on a conic all have orders that grow with p.

**(D) Computation.** Verified by two independent brute-force verifiers.

| p | best cap / size | how |
|---|---|---|
| 17 | 5 / 33 | annealing |
| 19 | 5 / 33 | order-36 Hesse subgroup |
| 19 | 6 / 31 | I31 |
| 23 | 5 / 57 | S4 |
| 23 | 6 / 48 | annealing |
| 29 | 6 / 51 | A5 |
| 31 | **5** / 77 | S4 |
| 37 | **5** / 93 | G216: 9 + 12 + 72 |
| 41 | 6 / 105 | A5 |
| 43 | **5** / 101 | PSL(2,7): 21 + 24 + 56 |

- So c(PG(2,31)) ≤ 5, c(PG(2,37)) ≤ 5 and c(PG(2,43)) ≤ 5, against the dossier's 6, 6 and no entry.
- Cap 5 is now attained for every prime 13 ≤ p ≤ 43 except possibly p=41.

**(E) SAT non-existence.** Uncertified evidence (no DRAT proofs):
- no A5-invariant set with cap ≤6 at p = 59, 61;
- no G216-invariant set with cap ≤8 at p = 43, nor with cap ≤6 at p = 61..79;
- no PSL(2,7)-invariant set with cap ≤6 at p = 71;
- no S4-invariant set with cap ≤5 at p = 29, 41, 47, 53 — monomial embedding only;
- no A4-invariant set with cap ≤4 at p = 41 — monomial embedding only.

### The three verdicts
1. **Logic: holds.**
   - B is correct and holds in every projective plane of order q. Its corollary is stronger than claimed, since no reduction hypothesis is needed.
   - Minor points:
     - "two primes" should read "two field sizes";
     - point-distinctness mod a prime needs 2×2 minors;
     - C2 has the typo noted above;
     - "≥ 4" holds only in the limit;
     - C3 must say "primitive".
   - Verifier 1's own brute-force check confirms all the sets and spectra listed.
2. **Compute: flawed.** Everything reproduces (sets, caps, orbits, g, stabilisers 60/216/168, E values for V12/H21/I31) except:
   - **(i)** "Klein 101: E = 3391 at p=127" is wrong as a char-0 value. E is 3391 at 127, 3559 at 211/337/547, and 3727 at 379..673. So 127 is a bad prime and the char-0 E is probably 3727. With E = 3727 the quadratic q² − 100q + 3627 still has negative discriminant, so the conclusion stands. The lead's stability check could not see the 56-orbit, which needs p ≡ 1 mod 3.
   - **(ii)** The C2 inequality is misstated.
   - Minor issues:
     - the 19-point case contradicts "2–2.5p" (33 points is 1.74p);
     - the files sets/icosa31_p59.json and sets/icosa31_p61.json are stale (E=299, not I31) and must not be cited;
     - helper hesse36() generates a group of order 18, although the stated set is still order-36-invariant;
     - "previously 37" at p=17 refers to W2; the dossier itself lists 44/46.
3. **Novelty: holds, with known parts.**
   - Already known:
     - V12 as a dual affine plane of order 3 (Blokhuis, ICM 2002, arXiv:math/0304463), along with the uniqueness of the 12- and 21-point sets;
     - the Klein 21 centres (Illés–Pisinger, PRIOR_ART);
     - I31 over C (classical; see arXiv:2209.01499).
   - B and C2 are folklore counting; the identities are already in dossier 14_DEEP_DIVES.md line 16.
   - Not found anywhere:
     - H21 = Hesse flexes + vertices with stabiliser 216 — but BBW 2003 §5 could not be read (emis host blocked);
     - I31 mod 19 as a cap-6 blocking set;
     - the paired-root framing;
     - the cap-5 records at 31, 37, 43 — but Illés–Pisinger's (2001) per-q annealing tables were not checked.

### Honest assessment
- **Does it advance #1159?** Only as an obstruction and as data. It explains the small-p sporadic sets (cap ~ √(1.5p) along p = 7, 13, 19) and shows they cannot extend to a bounded-cap family. It also shows that any bounded-cap family must avoid every rigid core. That leaves the original problem untouched.
  - The new records (cap 5 up to p = 43) are mildly consistent with slow growth of c(PG(2,p)). They say nothing asymptotic.
- **Publishable?** Not alone. The H21/I31 identifications plus the tight-root framing would be a reasonable short note or section ("sporadic blocking sets of PG(2,p) are tight reductions of exceptional configurations"), but only if BBW 2003 does not already say this. The records would be a table entry, but only after comparing with Illés–Pisinger.
- **What is SOLID after correction:** A1-A3, B, C1, C2 (corrected), and the D upper bounds c(PG(2,31)), c(PG(2,37)), c(PG(2,43)) ≤ 5. Their novelty is unknown until BBW §5 and Illés–Pisinger are checked.
- **Next steps:**
  1. Fix the statement: the E value, C2, "primitive", "2–2.5p", "two field sizes"; drop the stale p59/p61 files.
  2. Read BBW 2003 §5 and Illés–Pisinger J. Heuristics 2001. This needs network access to emis/Springer.
  3. Search for cap 5 at p = 41, 47, 53 with small groups. The prepared GHA sweep is not run; it would need user approval.
  4. The char-0 question in next_step 4 (Hirzebruch-type bounds versus pair-harmonic-mean ≥ 4 with bounded line size) is the only lead here that could become a real theorem about "tight good-reduction families". It is still only a conjecture direction.

---

## 2. W3-bohr

### Outcome kind
Partial theorem: an obstruction for a construction class, namely Bohr sets of rank r with points at infinity and small affine repairs. Numerics show the class is dominated by greedy constructions. It does not settle #1159.

### Statement (corrected form)
Setup:
- p is prime.
- B = {x ∈ F_p² : |γ_i·x|_p ≤ T for all i}, with 0 ≤ T ≤ (p−3)/2.
- S = B ∪ E ∪ I is blocking with cap C, where E is affine and I is a set of points at infinity.
- m is the number of distinct directions among the γ_i.

**Theorem B.**
- (a) Forcing: if c ∈ Z^r has |c|_1 = n, u_c = Σ c_i γ_i ≠ 0, and 2nT+1+|E| < p, then π(u_c) ∈ I.
- (b) C ≥ |I|.
- (c) C ≥ |B|/(2T+1), and |B| ≥ p²/⌈p/(T+1)⌉^r.
- (d) If 2T+1+|E| < p, then C ≥ m. If m = 1, then C ≥ p.
- (e) If γ_1 and γ_2 are independent, K² < p and 2KT+1+|E| < p, then |I| ≥ 2 + 2Σ_{n=2}^K φ(n) ≥ 0.54⌊K/2⌋².
- (f) If m = 2, then C ≥ √(p−|E|). The statement is unchanged; only its proof needs the case split given under the logic verdict below.

**Corollaries** (|E| ≤ εp, ε < 1):
1. Fixed r: C ≥ (1−ε)² p^{2/(r+1)}/2140 for p ≥ p0. This is √p for r=3. The constant can be improved, e.g. /267 in the intermediate step, per verifier 2.
2. Non-parallel frequencies (m = r), any r: C ≥ (2−o(1)) ln p / ln ln p.
3. Same as 2, with additionally δ = T/p ≥ δ0: C ≥ (1−o(1)) ln p / ln(1.5/δ0).

**Correct headline.** The non-parallel Bohr class cannot give bounded cap. Its cap is at least about ln p / ln ln p in general, and at least c·ln p when δ is bounded below. The claim "no sub-logarithmic regime exists" is **withdrawn**: for small δ and large rank, caps of order ln p/ln ln p are not excluded. That would beat random constructions by an unbounded factor, so this is exactly the open regime, not a settled one.

**Computation** (verified by verifier 2 on 35 (p, r, Γ) entries):

| p | best pure-Bohr cap | greedy |
|---|---|---|
| 31 | 9 | |
| 53 | 12 | 7 |
| 101 | 15 | 8 |
| 151 | 17 | |
| 199 | 19 | 9 |
| 307 | 22 | 10 |
| 499 | 24 | 11 |

- e·ln p is 16.9 at p=499.
- The p=101 table entry "r 5-16" should read "r 5-16 except r=12, which gives 16".
- Seeding greedy with Bohr sets reaches the greedy value but does not beat it. At p=199, the r=3 seed gave 10, and the like-for-like baseline in seedrep199.txt was 10.
- Fixed-r growth is about p^{0.5} for r = 3, 4.

### The three verdicts
1. **Logic: flawed.**
   - (a)-(e), Lemmas 1-2 and Corollaries 1-3 hold as written; the constants were checked.
   - **(i)** The headline "no sub-logarithmic regime / settles the non-parallel class / matches random up to constants" does not follow, because Corollary 2 gives only ln p / ln ln p.
   - **(ii)** The proof of (f) has a gap: "some third class must be blocked by affine points" fails if I contains all directions but those of w_1 or w_2. The repair:
     - if I is the whole line at infinity, then C ≥ p+1;
     - if the unblocked class is that of w_1, then |A_1| ≥ p−|E| and the line t=0 gives C ≥ p−|E|;
     - otherwise the original argument works.
2. **Compute: flawed.**
   - The table reproduces (caps, optimal T, |I|, |B|) and the greedy baselines match.
   - A test of 1200 instances found 0 violations of Theorem B.
   - Flaws:
     - the same overclaim as in logic;
     - "15 (r 5-16)" at p=101 is inaccurate (r=12 gives 16);
     - "seeds give exactly greedy (8 and 9)" is inaccurate at p=199.
   - Verifier 2 judged the (f) wording garbled but fixable.
3. **Novelty: holds.**
   - Nothing equivalent was found in PRIOR_ART, the dossier (Bohr sets appear only as open lead C12/C13 in 05_LEADS_C_ALGEBRAIC.md), arXiv 2510.15332, arXiv 2610.41357, or general searches.
   - The ingredients are elementary (Dirichlet pigeonhole and parallel-class counting, close to standard direction-problem arguments), so a folklore remark may exist.
   - The novelty verifier also flagged the (f) gap and gave the same fix.

### Honest assessment
- **Does it advance #1159?** Only as a negative result for one construction class. It extends Theorem A (o-minimal, p^{1/6}) to Bohr sets of any fixed rank with arbitrary frequencies, points at infinity and εp repairs: the bound is p^{2/(r+1)}. It also rules out bounded cap for non-parallel Bohr sets of any rank.
  - It does **not** show that Bohr constructions are worse than random in the small-δ, high-rank regime. That remains open, between ln p/ln ln p and the observed values.
  - Numerically, Bohr sets lose badly to greedy, so as a construction source the class is unpromising.
  - None of this bears on whether c(PG(2,p)) is bounded.
- **Publishable?** Not on its own. It belongs in the barriers note, or as a lemma in a paper on "structured constructions fail".
- **What is SOLID after correction:** Theorem B (a)-(e), (f) with the case-split repair, and Corollaries 1-3 exactly as stated (the bounds C ≥ ~p^{2/(r+1)}, C ≥ (2−o(1)) ln p/ln ln p, and C ≥ c ln p for δ ≥ δ0). The numerics are evidence only. Novelty is unknown; probably new but folklore-level.
- **Next steps:**
  1. Rewrite the headline and patch (f) before adding Theorem B to the barriers note next to A01, Theorem A and W2-pencil.
  2. Sharpen Corollary 2 to c·ln p for all δ. The suggested route is |c|_1 = 2 forcing combined with a direction-set lower bound. This is the natural way to close the overclaim honestly.
  3. Open subclass: the parallel-frequency case, i.e. m-direction sets {x : w_j·x ∈ A_j} with m ≥ 3. Only m = 1 (C ≥ p) and m = 2 (C ≥ √p) are proved. The proposed Fourier / counting-lemma route is unverified.
  4. The GHA sweep is low priority.

---

## Combined conclusion
- Both leads add **obstructions**, not progress toward bounded cap:
  - rigid or tight configurations fail beyond two field sizes;
  - Bohr-type sets have cap → ∞.
- The only new positive data are the verified upper bounds c(PG(2,p)) ≤ 5 for p = 31, 37, 43.
- Nothing here changes the expert lean toward "no" on primes, nor the status of #1159.
- Required corrections before anything is recorded:
  - W3-sporadic: fix the E value for Klein-101, the C2 inequality, add "primitive" in C3, replace "2–2.5p", and remove the stale p59/p61 files;
  - W3-bohr: withdraw "no sub-logarithmic regime", patch the (f) proof, and fix the p=101 and p=199 numeric claims.

Key files:
- W3-sporadic: ./W3-sporadic/coords/ (verified sets); verifiers ./ref_W3-sporadic_0/v.py and ./ref_W3-sporadic_1/ (v.py, stab.py, g.py, run/kl2.py).
- W3-bohr: ./W3-bohr/pure.c and sweep*.txt; verifiers ./ref_W3-bohr/ver.py and thm.py.
