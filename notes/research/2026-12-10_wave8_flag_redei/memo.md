# Memo — Wave 8 : W8-flag, W8-redei (Erdős #1159)

## Résumé (français)

**Aucun des deux leads n'est SOLIDE**, car chacun a un verdict « compute = flawed ». Les deux sont des **obstructions** (des résultats négatifs sur une méthode). Ni l'un ni l'autre ne fait avancer #1159 sur le fond : on n'obtient ni c(PG(2,p)) ≥ 5, ni une borne qui tend vers l'infini.

- **W8-flag (barrière du comptage au niveau des drapeaux).** Le système Phi + Q1 + Q2 (drapeaux, compositions de droites, paires S/S et hors-S/S) a des solutions entières explicites pour tout premier p ≥ 5. On a deux familles polynomiales en r (p ≡ 1 et p ≡ 2 mod 3) plus des cas isolés. Ce théorème restreint est vérifié symboliquement par un rapporteur.
  - En revanche, l'affirmation « toutes les identités d'incidence de paires » est **fausse**. Les identités de paires hors-S/hors-S par profil (Σ_L n_m(n_{m'} − δ) = Z_m(Z_{m'} − δ)) sont violées par les familles explicites, à r = 3, 5, 6, 7, 8 pour (a) et r = 11, 13, 15 pour (b). Je l'ai revérifié en relançant offpair.py.
  - Après re-choix des u, des solutions existent numériquement pour (a) r = 4..7 et (b) r = 11, 13. Il n'y a pas de preuve pour tout r.
  - L'exclusion s ≤ 22 à q = 13 n'est pas nouvelle (repo NOTE §4).
  - Nouveauté : inconnue ; probablement de routine. Non publiable seul.
- **W8-redei (barrières du polynôme de Rédei).**
  - T1 étend le Lemme Δ du repo à tout e ≥ 0.
  - T2 : Δ est vide pour p ≥ 59.
  - T3 : le lemme du résultant est vide pour s ≥ 2p+1.
  - T4 : l'information lacunaire disparaît dans la moitié haute de la fenêtre.
  - T5 : un pseudo-objet « cubique + droite » satisfait toutes les conditions par pente.
  - Les conclusions tiennent, mais il y a deux erreurs locales. (1) La décomposition R = (X^p−X)G + (Y^p−Y)H est fausse pour w ≥ 2 ; il faut remplacer Y^p−Y par ∏_{m∈M}(Y−m). Aucune conclusion n'est affectée. (2) Les tailles de T5 sont mal énoncées : c'est 2p+1−t−k avec k ∈ {0,1,2}, et l'exception p = 7 est fausse.
  - T4, et T3 dans l'esprit, sont déjà dans les mémos internes (wave 1 « O », wave 3 O4, paper.tex l. 475).
  - Nouveauté : T2, T1 et T5 sont nouveaux en interne ; dans la littérature, inconnu, probablement du folklore. Non publiable seul.

**Recommandation.** Arrêter l'investissement dans les relaxations de comptage, au niveau étoile et en dessous, et dans les raffinements discriminant/résultant pour p grand. Deux usages utiles restent :
1. Utiliser T1 (Δ pour e ≥ p−1) et les exclusions de type et de composition comme contraintes SAT certifiées pour les cas restants à q = 13, 17, 19.
2. Chercher un invariant non local : un couplage entre deux normalisations de Rédei, ou une couche « triangle » à tester d'abord sur le témoin q = 11, s = 19, connu impossible.

---

## Verdict key

The three verdicts are, in order: **logic** (proof correctness), **compute** (independent recomputation), and **novelty**. A lead is **SOLID** only if logic = holds and compute = holds.

| Lead | Kind | Logic | Compute | Novelty | SOLID? |
|---|---|---|---|---|---|
| W8-flag | obstruction | holds | **flawed** | holds (novelty unknown; probably routine) | **No** |
| W8-redei | obstruction | holds (one false intermediate step noted, repairable) | **flawed** | holds (partial internal duplicates) | **No** |

---

## Lead 1: W8-flag (flag-level counting barrier for cap-4 blocking sets)

### Outcome kind
Obstruction: a barrier to a method. It is not a result about c(Π).

### Statement (as submitted, condensed)

**The system Φ(q,s,t).** The variables are:
- x_a: S-points with point profile a;
- z_b: off-S points with profile b;
- w_{i,M}: i-lines with S-composition M;
- u_{i,M,b}: off-point/line flags.

The constraints are F1/F2, U1–U3, P2, SS, OS, Q1 (S/S pairs) and Q2 (off/S pairs).

**Claim.** For every prime p ≥ 5, Φ + Q1 + Q2 has an integer solution. The coverage is:
- **(a)** q = 3r+1 with r ≥ 3, s = 2q+3. This covers primes p ≡ 1 (mod 3), p ≥ 13.
- **(b)** Type (1,3,4) with q = 3r+2, r odd ≥ 11, s = 2q−1. This covers primes p ≡ 2 (mod 3), p ≥ 41.
- **(c)** p = 17, 23, 29 by explicit exact witnesses. For p = 5, 7, 11, genuine cap-4 sets exist.

**Claimed consequence.** "No argument using only these identities (… all pair-incidence identities) can prove c(PG(2,p)) ≥ 5."

**Side results:**
- **(i)** At q = 13, the system is feasible exactly for s ∈ [23, 34]. Infeasibility at s ≤ 22 is certified by Farkas vectors plus a hand argument; at s ≥ 35 it is a solver verdict only. This duplicates the repo's NOTE §4.
- **(ii)** The star layer is computationally feasible at q = 11, 13, 16, 17, 19, 22, 23, 29.
- **(iii)** At q = 11, s = 19, there is a unique counting witness. It survives the star layer, but it is killed by the repo's Lemma Δ and by a DRAT proof. This is a concrete case of "counting is strictly weaker than geometry".

### Verdicts
- **Logic: holds.** Every row is a valid double count in any projective plane of order q, so the barrier covers non-Desarguesian planes as well. The referee rebuilt families (a) and (b) symbolically in sympy (ref_W8-flag_0/symb.py, symbA.py). All identities vanish identically in each residue class, and nonnegativity and integrality hold on the claimed ranges. Prime coverage is complete; note that r = 11 in (b) gives q = 35, which is not prime. Minor issues:
  - U2 also has degree 4 (this does not matter).
  - Several "infeasible" and uniqueness claims are uncertified solver output, but this is disclosed.
- **Compute: flawed.** The scripts rerun with 0 violations, but the claimed consequence overreaches.
  - The model has no **off/off pair identities by profile**: Σ_L n_m(L)(n_{m'}(L) − δ) = Z_m(Z_{m'} − δ).
  - In both families each line class fixes o and σ. So all six such identities force one value Q = Σ_L n_2(L)².
  - That required Q is below the Cauchy–Schwarz minimum Σ_class u_2²/w_class at:
    - (a) r = 3, 5, 6, 7, 8 (q = 10, 16, 19, 22, 25);
    - (b) r = 11, 13, 15.
  - Example: (b) at r = 11 needs Q = 19716, but the minimum is 20988.
  - **I reran offpair.py and confirmed these numbers**; for instance r = 5 needs 1785 against a lower bound of 1811.
  - So the explicit all-r u-formulas are **not realisable** at the off/off level. With u re-chosen and histogram variables added, the referee found exact integer solutions for (a) r = 4, 5, 6, 7 and (b) r = 11, 13 only. The barrier probably survives, but this is computational evidence only.
- **Novelty: holds, but novelty is unknown and the result is probably routine.**
  - The equations are the classical "standard equations" (Hirschfeld, Ch. 12).
  - Flag + Q1 overlaps the repo's NOTE §6 "level 2".
  - The s ≤ 22 exclusion and the q = 13 window are the repo's own Theorem B.
  - Genuinely new in-house content: the off-point flag layer with Q2; the type-(1,3,4) family for p ≡ 2 (mod 3), which closes W6's open item 4; and star-layer feasibility.

### What is rigorously established (corrected statement)

**THEOREM (restricted).** For every prime p ≥ 5 there are s, t such that Φ(p,s,t) + Q1 + Q2 has a nonnegative integer solution. This holds by the families (a) and (b) plus the explicit witnesses. It is verified symbolically for all r in each class.

**Corollary.** No proof of c(PG(2,p)) ≥ 5 can use only F1/F2, U1–U3, P2, SS, OS, Q1 and Q2.

**Evidence, not a theorem:**
- The same barrier also holds when off/off profile-pair identities are added: shown only for q = 13, 16, 19, 22, 35, 41 (that is, (a) r = 4..7 and (b) r = 11, 13).
- The star layer is feasible at the listed q, again computationally only.

### Honest assessment
- **Does it advance #1159?** Only negatively, at the level of method. It confirms dossier obstruction O6: line-local counting, whatever its refinement, cannot reach C ≥ 5 for primes. It also shows that the repo's SAT campaign at q = 13 is closing cases whose counting relaxation is feasible, so the geometry is doing real work there.
- **Publishable?** Not alone. At most it is a "local counting barrier" lemma or remark inside a paper on cap-4 blocking sets, and that requires either the corrected statement or an all-r family that satisfies off/off.
- **Next steps:**
  1. Either restrict the stated consequence to the identities actually modelled, or derive u-families (or line-histogram families) that satisfy off/off for all r.
  2. Stop at the star level. Any further counting layer (two lines through a common off point, "triangle" configurations) should first be tested on the q = 11, s = 19 witness, which is known to be impossible.
  3. Practical use: certify the flag-level forbidden compositions and allowed off-profiles, and feed them, together with Lemma Δ where s ≤ 28, as side constraints to the q = 13 SAT cases s ∈ 27..33.

### Evidence files
- `./W8-flag/` (flag.py, famcheck.py, famcheck134.py, small134.py, farkas2.py, verify_all.py, star*.py, logs, JSON witnesses)
- Referee scripts:
  - `./ref_W8-flag_0/symb.py`
  - `./ref_W8-flag_0/symbA.py`
  - `./ref_W8-flag_1/offpair.py`
  - `./ref_W8-flag_1/hist.py`
  - `./ref_W8-flag_2/chk.py`
- Repo:
  - `/home/user/erdos-1159/results/counting/NOTE.md` (§4, §6)
  - `/home/user/erdos-1159/results/counting/polynomial/NOTE.md`

---

## Lead 2: W8-redei (Rédei polynomial with multiplicities, cap-C sets in PG(2,p))

### Outcome kind
Obstruction. Outcome (c): no contradiction for C = 4, and no lower bound f(p) → ∞. The lead delivers barrier results plus one small technical extension.

### Statement (condensed)

**Setup.** S is a minimal cap-4 blocking set. l_∞ is a w-secant with w ≥ 1. A is the affine part, with |A| = p + e. R is the Rédei polynomial, and G is the quotient of R by X^p − X. M is the set of free slopes, with |M| = p + 1 − w. The cap-4 window is s = 2p + 2.5 ± √(6p + 2.25).

- **T1.** The repo's Lemma Δ holds for every e ≥ 0, not only e ≤ p−2, under s < 3p + 3 − 2w. Concretely:
  - G has total degree ≤ e;
  - G(X,m) = ∏(X−c)^{e_m(c)} for m ∈ M;
  - G is squarefree and separable;
  - deg Disc_X G ≤ e(e−1);
  - hence Σ_{R∈l_∞∖S} Σ_{l∋R, l≠l_∞} (|l∩S| − 2)_+ ≤ e(e−1).
- **T2.** For every prime p ≥ 59, (Δ) follows from the pencil identity alone, so it is vacuous throughout the cap-4 window. The last prime where it can bite is p = 53, at s = 91 and w ∈ {2,3,4}.
- **T3.** The Szőnyi–Weiner resultant inequality Σ_m deg gcd ≤ e·d cannot be violated once e ≥ |M|, that is for s ≥ 2p + 1. Using the full R instead of G, it can never be violated.
- **T4.** Once e ≥ p−1, the leading form R_top places no lacunary condition on the vertical-pencil multiplicities.
- **T5.** The pseudo-object S′ = E ∪ l_0 (a Weierstrass cubic plus the line x = 0) satisfies:
  - every line other than l_0 has load in [1, 4];
  - G′ = R_E, which is squarefree with multiplicities ≤ 3, and (Δ) holds;
  - its size lies inside the cap-4 window for large p.

  So every slope-wise Rédei condition is satisfied, and only the vertical pencil fails.

### Verdicts
- **Logic: holds.** All stated conclusions are correct. One intermediate claim is false. The T1 proof says the remainder of R mod (X^p − X) lies in (Y^p − Y); T4 uses R = (X^p − X)G + (Y^p − Y)H. Both fail when w ≥ 2: each slope whose point at infinity lies in S has a tangent line missing A, so R(X,m) is not divisible by X^p − X there.
  - Correct form: the remainder lies in ∏_{m∈M}(Y − m)·F_p[X,Y].
  - T1 needs only m ∈ M, so it is unaffected.
  - T4 becomes even more trivial: it is already unconstrained once e ≥ p − w.
- **Compute: flawed.** These are two local mismatches. Neither changes a conclusion.
  1. The same decomposition error, confirmed numerically (rem3.py: minimal cap-4 sets of PG(2,7) with w = 4, and the projective triangle).
  2. T5 sizes are misstated.
     - The correct size is |S′| = 2p + 1 − t − k with k ∈ {0,1,2}, which gives the range [2p − 1 − 2√p, 2p + 1 + 2√p].
     - "All sizes in the window except one below the minimum" is false at p = 7: the minimum size is 8, the window starts at 10, and size 9 does not occur.
     - The asymptotic claim holds for p ≳ 61.

  Confirmed independently: the window formula, T2 (exact scan up to p < 400 by one referee and p < 2000 by another; the last bite is at p = 53, s = 91), random tests of (Δ) for e ≥ p − 1 with no violation, and the T5 combinatorics.
- **Novelty: holds in the literature, with novelty unknown and probably folklore.** Inside the repo there are duplicates:
  - T4 is already recorded as the wave-1 "O (Rédei barrier)" (A02/A15), as wave-3 O4, and in paper.tex line 475.
  - T3 is close in spirit to wave-1 A05 "Proposition V".
  - Lemma Δ is itself a variant of Weiner (FFA 2004, Lemma 3.4) and of Szőnyi–Weiner (Result 2.1).
  - New internally: T2 (vacuity for p ≥ 59), the extension T1 (e ≥ p − 1), and the explicit pseudo-object T5.

### What is rigorously established (with corrections)
- **T1 (proved, after the fix).** In the proof, read "vanishes at every m ∈ M". Lemma Δ then holds for all e ≥ 0 when s < 3p + 3 − 2w.
- **T2 (proved).** Lemma Δ is vacuous on the cap-4 window for every prime p ≥ 59. This is an analytic bound for p ≥ 400 together with an exact scan for p < 400.
- **T3 (proved, trivial).** For s ≥ 2p + 1, resultant-lemma arguments with G cannot give a contradiction. The O(d/√p) remark below 2p + 1 is a heuristic.
- **T4 (proved, already known internally).** With the corrected identity, the lacunary constraint on the leading form is empty once e ≥ p − w.
- **T5 (proved qualitatively; sizes corrected).** S′ satisfies every slope-wise Rédei condition and fails only on l_0. Its size lies in the cap-4 window for p ≳ 61.

### Honest assessment
- **Does it advance #1159?** Negatively and precisely. At cap 4 the reduced Rédei polynomial has degree e = p + O(√p), roughly the number of specialisations, so Bezout- and resultant-type counts balance at leading order. T5 shows that any successful argument must couple the vertical-pencil multiplicities n_a ≤ 3 with G in a way that is neither lacunary nor Bezout-type. No current tool does this. Nothing here bears on non-Desarguesian planes.
- **Publishable?** No, not alone. At most it is a remark or section on "limits of the polynomial method", combined with the repo's paper. T2 together with T5 is the most quotable part.
- **Next steps (ranked):**
  1. **Cheap and concrete.** Run T1 (Δ for e ≥ p − 1) through the exact-case pipelines at q = 13, 17, 19, on the upper-window cases that paper.tex's e ≤ p − 2 restriction skipped. T2 says Δ can still bite there (p ≤ 53).
  2. Fix the paper/memo wording: use ∏_{m∈M}(Y − m) in place of Y^p − Y, and correct the T5 size range.
  3. **Theory (speculative).** Look for a two-point Rédei normalisation at P, P′ ∈ S whose compatibility on the common pencil the pseudo-object E ∪ l_0 violates. Alternatively, look for a second-order (√p-precision) bound on t_2 + t_3 using G(X,m) = U_m³V_m. Treat both as long shots.
  4. Do not invest further in discriminant or resultant refinements for p ≥ 59.

### Evidence files
- `./W8-redei/` (geom.py, delta.py, alg.py, alg_p7.txt, vac.py, vac_out.txt, pseudo.py, pseudo_out.txt)
- Referee scripts:
  - `./ref_W8-redei_1/vac2.py`
  - `./ref_W8-redei_1/ps.py`
  - `./ref_W8-redei_1/rem3.py`
  - `./ref_W8-redei_1/t2c.py`
- Repo:
  - `/home/user/erdos-1159/paper/paper.tex` (Lemmas pencil/discriminant, lines 380–447; line 475)
  - `/home/user/erdos-1159/PRIOR_ART.md`
  - `/home/user/erdos-1159/notes/research/2026-12-10_wave1_A02_A05_A06_A15/memo.md`

---

## Overall
- **Wave-8 tally: 0 SOLID results; 2 obstructions, both with local defects.**
- Together they mark the boundary on two sides:
  - The local or combinatorial side (counting, up to the star layer) cannot give C ≥ 5 for primes.
  - The tangent-pencil Rédei machinery (Δ, resultant, lacunary) goes vacuous for p ≥ 59 on the cap-4 window.
- Any proof of c(PG(2,p)) ≥ 5 for large p needs a genuinely new, non-local coupling. The only short-term productive use of this wave is to supply certified side constraints to the small-q SAT pipeline at q = 13, 17, 19.
