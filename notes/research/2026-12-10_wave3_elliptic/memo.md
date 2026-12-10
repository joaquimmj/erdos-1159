# Mémo W3-elliptic : ensembles bloquants à cap C de la forme E(F_p) ∪ R (Erdős #1159)

## Résumé (français)

- **Résultat : aucune résolution.** Le sous-problème elliptique reste ouvert dans les deux sens. Aucune famille infinie n'a été construite et aucune n'a été exclue. #1159 n'avance pas directement.
- **Verdicts :**
  - logique = *flawed* (défauts mineurs et réparables) ;
  - calcul = *flawed* (les témoins sont exacts, mais les résumés des logs sont mal comptés) ;
  - nouveauté = *holds*, avec une réserve : la formule de m3 dans T1 est déjà publiée (Padmanabhan–Shukla 2020).
- **Statut : NON SOLID.** La règle exige logique = holds et calcul = holds, ce qui n'est pas le cas.
- **Ce qui tient :**
  - **T1**, l'identité exacte Σ_{e=0} r = ρu + Σ_{e=2} r + 2Σ_{e=3} r, avec les comptages m_k. Elle est vérifiée par trois relecteurs. Elle est folklore ou en partie connue.
  - **T2**, l'identité de « budget ». Elle est correcte, sauf un corollaire (« ≤ N » doit devenir « N + O(p) »).
  - **T3**, la réduction structurelle pour C = 4. R est un quasi-système triple de Steiner d'environ p points, dont presque tous les blocs sont des droites 1-sécantes de E. Ce sont des blocs *parmi* ces droites, pas *toutes* ces droites.
- **Calculs confirmés :**
  - p = 11 : il existe un ensemble cap-4 de 21 points contenant E(F_11) en entier. C'est très probablement la configuration de Klein (21_4), qui est déjà connue ; l'isomorphisme n'a pas été vérifié.
  - p = 37 : il existe un témoin cap-5 de 93 points. Il n'est pas nouveau, puisque la vague 2 avait déjà c ≤ 5 avec 77 points.
  - Les résultats UNSAT et ILP ne sont pas certifiés.
- **Résultat conditionnel :** il dépend d'un énoncé à la Green–Tao sur corps fini, qui est ouvert. La preuve n'est qu'esquissée : la monodromie n'est pas prouvée et le cas d'une cubique Γ singulière n'est pas traité.
- **Intérêt :** il est surtout *diagnostique*. La piste C = 4 « courbe + extras » est exactement aussi difficile qu'une stabilité « peu de droites ordinaires ⇒ cubique » sur F_p. Ce n'est pas publiable seul ; cela pourrait devenir une section ou un lemme dans un article plus large.

---

## English details

### Lead
W3-elliptic studies cap-C blocking sets S = E(F_p) ∪ R in PG(2,p), where E is a smooth plane cubic with N rational points and F rational flexes. Write u = p+1−N, ρ = |R|, e(ℓ) = |ℓ∩E(F_p)| and r(ℓ) = |ℓ∩R|.

**Outcome kind:** partial-theorem, plus evidence and an obstruction. It does not settle #1159.

### Statements, with corrections from the verifiers

**T1 (exact identity). Proved and checked.**
- For R off E: Σ_{e=0} r = ρu + Σ_{e=2} r + 2Σ_{e=3} r.
- The line counts are:
  - m3 = (N²−3N+2F)/6
  - m2 = N−F
  - m1 = N(p+1) − N(N+1)/2 + F
  - m0 = p²+p+1 − N(p+1) + (N²−F)/3
- These satisfy m0 = 2m3 + pu + 1 − F.
- The proof uses the per-point relation e0(X) = u + e2(X) + 2e3(X), together with the fact that collinear triples correspond to P+Q+R = d in the group law.
- All three reviewers re-derived the result. idcheck.py checked 266 instances for p ∈ {11, …, 23}.
- **Novelty:** the m3 count is published in Padmanabhan–Shukla, arXiv:2003.07172 (FFA 2020), Lemma 2 and Corollaries 2–3, at least for the Weierstrass embedding. The rest is elementary double counting. Cite it as known or folklore.

**T2 (budget identity). The identity is proved; one corollary is not.**
- The identity is
  Σ_{e=0}(r−1) + Σ_{e=2}(C−2−r) + 2Σ_{e=3}(C−3−r) = ρu − m0 + (C−2)m2 + 2(C−3)m3.
- For C = 4 the right side is 2N − F − 1 − u(p−ρ).
- **Valid consequences:**
  - if u > 0, then ρ ≥ p − (2N−F−1)/u;
  - if u < 0, then ρ ≤ p + (2N−F−1)/|u|.
- **Correction 1.** "#{3-point lines of E with no point of R} ≤ N" is *not* proved. The identity only gives 2·# ≤ 2N−F−1−u(p−ρ), and this can exceed 2N when u(p−ρ) < 0. After T3's size window is applied, the correct bound is N + O(p).
- **Correction 2.** "#{r = 4 lines} = O(p)" needs T3's window ρ = p+O(√p). From T2 alone the bound is only O(p^{3/2}). This is an ordering issue, not an error.

**T3 (structural reduction for C = 4). Proved, after a wording fix.**
Suppose S is a cap-4 blocking set. Then:
- the known window |s−(2p+5/2)| ≤ ½√(24p+9) with D = t2+t3 ≤ (24p+9)/8, together with Hasse, gives ρ = p + O(√p);
- every line meeting R in ≥ 2 points has e ≤ 2;
- #{lines with r = 2} ≤ N + (24p+9)/8;
- all but O(p) of the pairs of R lie on lines with r = 3;
- all but at most D of the r = 3 lines have e = 1.

**Correction 3.** The blocks of this near-STS are a subset, of size about p²/6, of the m1 ≈ p²/2 one-point lines of E. They are not all of those lines. The phrases "blocks are exactly the 1-point lines" in the statement and in the significance section are false as equalities.

**(Cond) Conditional non-existence. Sketch only, not a theorem.**
- **Assumption:** a finite-field Green–Tao stability statement. It says that about p points with lines of size ≤ 4 and O(p) uncovered pairs agree with a cubic Γ up to o(p) points.
- **Conclusion:** then no cap-4 blocking set contains E(F_p) for p large.
- **Gaps:**
  - the S3×S3 line-section monodromy for the pair (E, Γ) is assumed, not proved;
  - the case where Γ is a singular irreducible cubic is not treated. This matters, because Roulleau (arXiv:2412.19334) builds STS-type arrangements from the cuspidal cubic, though over F_{2^n}.
- The assumed stability statement is itself open. No finite-field version was found; Green–Tao, arXiv:1208.4714, is a real-plane result.

### Computations
The independent recomputations are by reviewer 1 (verify_indep.py) and reviewer 2 (own code, ref_W3-elliptic_1/chk.py).

| Claim | Status |
|---|---|
| p=11, C=4: 21-point set ⊃ E(F_11) (y²=x³+x, N=12), loads 1:84, 3:28, 4:21 | **Confirmed** by both reviewers. It is a (21_4) configuration with 28 three-point lines, consistent with Klein. Isomorphism to Klein is not checked. c(PG(2,11)) = 4 is already known (Illés–Pisinger; PRIOR_ART.md). |
| p=11 log summary "N≥12 UNSAT except 3 d≠0 UNKNOWN" | **Wrong.** run11.log has 8 classes at N=12: 1 SAT (the witness), 3 UNSAT, 4 UNKNOWN with d≠0. |
| p=13, C=4, N≥16 UNSAT except (7,1,16) UNKNOWN | **Matches** the log (19 UNSAT, 1 UNKNOWN). Not certified (no DRAT). |
| p=13, C=4, N≤15 UNKNOWN count "22" | **Wrong.** The log has 30 UNKNOWN. |
| p=13, C=5 SAT for all 50 cubic classes, and all 32 Weierstrass classes with H-invariant R | **Confirmed.** All witness files verify. |
| p=19, C=5: 41/42 Weierstrass classes have H-invariant R | **Confirmed:** 41 witness files verify. |
| p=37, C=5: 93-point witness, y²=x³+9, N=27, \|H\|=54 | **Confirmed.** Loads (1:558, 2:252, 3:108, 4:297, 5:192); T1 checks (1080 = 726+54+300). **Not new:** wave 2 already had c(PG(2,37)) ≤ 5 with 77 points. |
| p=31, C=5, j=0 classes: no H-invariant R | Matches sym31_5.log, ss31a.log and ss31b.log. Not certified. |
| p=41, 43: classes with \|H\| ≥ 18 infeasible | Reported only; not re-run. Not certified. |
| lp4.py: global type-count LP feasible for all (N, F) with p ≤ 19 | Reported. It agrees with the earlier finding (A02) that global counting cannot exclude E(F_p) ⊂ S. |

### Verdicts
1. **Logic:** flawed. T1, the T2 identity and T3's asymptotics are sound. The flaws are the unproved "≤ N" corollary, the r=4 bound stated before ρ is controlled, the "exactly the 1-point lines" overstatement, and (Cond), which is only a sketch.
2. **Compute:** flawed. Every witness number recomputes exactly. The p=11 and p=13 UNKNOWN/UNSAT summaries are miscounted (3 vs 4, 22 vs 30), and no UNSAT or ILP result is certified.
3. **Novelty:** holds. No prior source states T2, T3 or (Cond). T1's m3 is known (Padmanabhan–Shukla). The p=11 and p=37 sets are not new bounds. Journal-only sources, Hirschfeld's book and Kiss–Szőnyi were not searched.

**SOLID?** No (logic ≠ holds, compute ≠ holds). After the corrections above, T1, T2 and T3 would plausibly be solid but low-depth. **Novelty:** unknown or probably new for T2 and T3; T1 is partly known.

### Honest assessment
- **Does it advance #1159?** Not directly. Its value is an obstruction or reformulation: the "elliptic curve + extras" route to cap 4 reduces exactly to a finite-field few-ordinary-lines ⇒ cubic stability problem, which is open.
  - Cap 5 looks generic for curve-plus-extras at small p (13, 19, 37).
  - Symmetric searches (|H| ≥ 18) fail at p = 31, 41, 43, so the tractable symmetric route shows no sign of an infinite structured family.
  - This is weak evidence, consistent with the experts' lean towards "no bounded C" for primes. It is not evidence for unboundedness.
- **Publishable?** Not on its own. With the corrections, T2 and T3 plus the computational table could go in a section or appendix of a broader computational paper on c(PG(2,p)). They could also go in a note framing the "two cubics mutually 1-blocking" problem.
- **First-order counting is dead** for this lead. Two-identity elimination cannot force |S∩E| ≤ (1−c)p.

### Next steps (prioritised)
1. **Fix the write-up.**
   - Replace "≤ N" with N + O(p), and move the r=4 bound after T3's window.
   - Reword the block statement as "a subset of the 1-point lines, up to O(p)".
   - Correct the p=11 and p=13 log counts (4 UNKNOWN; 30 UNKNOWN).
2. **Klein check (cheap).**
   - Test whether the p=11 set is isomorphic to data/best_sets/best_p11.json (Klein).
   - Test whether its 9 extra points lie on a second cubic. That would be a finite instance of the "two mutually 1-blocking cubics" structure.
3. **Certificates.** Produce DRAT certificates for the C=4 UNSAT results at p = 11 and 13, then finish the 30 UNKNOWN classes at p = 13.
4. **Possible new bound.** Run a longer orbit-SAT at p = 31, C = 5 on j = 1728 and on the d ≠ 0 embeddings with H = E[3]. A success would be a new bound only if c(PG(2,31)) ≤ 5 is not already known; check known_values.csv first. gha_elliptic_sweep.yml exists in scratch but was not run; keep it local.
5. **Theory.** Prove the special stability statement T3 needs, not general Green–Tao. Here R is a near-STS whose blocks are 1-point lines of a fixed cubic E, so the map {X, Y} ↦ (E-point on XY) is a near-quasigroup. Try to force an abelian group law via Pappus closure in PG(2,p). Handle singular cubics, cf. Roulleau's cuspidal constructions, explicitly.

### Key files
- Scripts:
  - ./W3-elliptic/ell.py
  - ./W3-elliptic/satR.py
  - ./W3-elliptic/sym.py
  - ./W3-elliptic/symtop.py
  - ./W3-elliptic/symsat.py
  - ./W3-elliptic/lp4.py
  - ./W3-elliptic/idcheck.py
  - ./W3-elliptic/verify_indep.py
- Witnesses:
  - ./W3-elliptic/w_p11_C4_1_0.json
  - ./W3-elliptic/symsol_p37_C5_0_9.json
- Logs:
  - ./W3-elliptic/run11.log
  - ./W3-elliptic/run13.log
  - ./W3-elliptic/sym31_5.log
  - ./W3-elliptic/sym37_5.log
  - ./W3-elliptic/ss31a.log
  - ./W3-elliptic/ss31b.log
- Reviewer check: ./ref_W3-elliptic_1/chk.py
- Literature:
  - Padmanabhan–Shukla, arXiv:2003.07172
  - Asgarli–Ghioca–Yip, arXiv:2208.13299
  - Roulleau, arXiv:2412.19334
  - Green–Tao, arXiv:1208.4714
  - Korchmáros–Nagy–Pace, arXiv:0911.4100
