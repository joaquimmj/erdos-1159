# Review of W40-topological (memo.md, scripts/, data/)

Reviewer: adversarial review, 2026-12-13. Compute: about 6 CPU-min, 1 core, nice 19. All checks use
independent code written for this review (own GF(q) arithmetic incl. GF(4), GF(9), GF(25), GF(27); full
2^n brute force instead of the memo's DFS; own cubical boundary matrices; own SAT encoding with
pysat + CaDiCaL instead of CP-SAT). Review scripts were kept in a scratch directory, not in the repo.

## Independent recomputation

| check | memo | review (independent) |
|---|---|---|
| \|F_C\|, χ(K_C), b₀: PG(2,2) C=3; PG(2,3) C=3,4; AG(2,3) C=3; AG(2,4) C=3; PG(2,4) C=3,4 | 64/1/1; 468/−234/1; 4330/1/1; 172/1/1; 120/120/120; 640/640/640; 370880/560/1 | identical, all cases |
| AG(2,5), C=4 | 2 522 200, χ = 6000, b₀ = 1 | identical (2^25 brute force + zeta transform) |
| Betti of K_3(PG(2,3)) | (1, 235, 0) | K is 1-dimensional (468 vertices, 702 edges); Betti (1, 235) over F_2, F_3, F_5. Correct ("b₂ = 0" is trivial: no 2-cells) |
| translation-fixed sets (every non-trivial translation) | 16, 0, 64, 32, 1, 8, 832 | identical; every non-trivial translation gives the same count |
| χ(K^g), PG(2,4) C=4 | −48 | −48 (832 fixed sets) |
| invariant sets q=4 (C=3), q=9 (Z_3 and (Z_3)²), q=5 | 7 pts {1,3}; 13 pts {1,4}; INFEASIBLE | identical (CaDiCaL) |
| q=27, C=4, (Z_3)² | INFEASIBLE (CP-SAT) | UNSAT with an independent CaDiCaL encoding (still a solver verdict, no DRAT certificate) |
| q=27, C=4, Z_3 | UNKNOWN after 600 s | also UNKNOWN: independent CaDiCaL run timed out at 540 s. Still open |

## Per-claim verdicts

- **Lemma 2.1 (convexity, K_C ≃ Δ(F) ≃ N_min ≃ N_max): CONFIRMED.** Re-derived. The fibre retraction and
  the Björner nerve argument are correct; every intersection of up-sets has the union of the minimal sets as
  its minimum.
- **Lemma 2.2 (T acts freely for C < p): CONFIRMED.** Elation orbits of size p on lines through the centre,
  and S ⊆ ℓ∞ forces S = ℓ∞. Freeness on cells and on |K_C| follows. It also holds on faces of N_min: an
  invariant face has an invariant union in F_C.
- **"C < p is sharp: for p ≤ C invariant sets exist" (§2), and the summary's "Freeness test: translations
  act freely iff C < p": REFUTED as an "iff".** At PG(2,3), C = 3 (p = C) all 8 non-trivial translations
  fix **0** (1..3)-sets. The memo's own table shows this, and the review recomputed it. So T acts freely
  although C ≥ p (and 9 | χ = −234 holds for that reason). At q = 27, C = 4 the group (Z_3)² has no invariant
  set either (solver verdict, confirmed independently). The correct statement is one direction only: C < p
  ⇒ free (Lemma 2.2). For p ≤ C freeness **can** fail (q = 2, 4, 8, 9, 16) but need not (q = 3, C = 3). The
  conclusion "nothing separates q = p from q = p^h" survives, because only the implication is used.
- **Corollary 2.3: CONFIRMED** (standard), with one gap. "ind_{Z_p}(K_C) ≤ dim N_min" needs a
  Z_p-equivariant map K_C → N_min. The nerve equivalence can be made equivariant, but the memo does not say
  so. ind ≤ dim K_C is immediate in any case.
- **Theorem 2.4 (emptiness principle): CONFIRMED but trivial.** It is a tautology: Cor 2.3 plus
  contraposition. It is correct and the right observation, but "Theorem" overstates it. The meta-claim
  "invariants of K_C can certify only existence, never non-existence" is a framing statement, not a proved
  theorem, and should be labelled heuristic or meta (see edits).
- **AG(2,5) "χ = 6000 divisible by p³ matches W31 Theorem D (p³ | N(p,C))": WRONG CITATION.**
  1. W31 Theorem D is conditional on Fix(J3) = 0 and holds for C = 4 only for p ≥ p_J(4) = 7. At p = 5,
     W31 records that J3 fixes 10 sets and v₅(N(5,4)) = 2. The memo itself quotes N(5,4) = 5²·17·31·1109
     two lines later, which is not divisible by 5³. This is an internal contradiction.
  2. Theorem D counts sets in PG(2,p), not χ of the AG(2,5) complex.
  3. |F_4(AG(2,5))| = 2 522 200 ≡ 75 (mod 125). So the Sylow-5 subgroup of AGL(2,5) does **not** act
     freely on vertices, and 5³ | χ is not a freeness consequence either.

  The 5³ | χ is **unexplained data**. The same error appears in §6 item 4, in the TRIED_LOG draft and in the
  lead summary ("p³ | N … already in W31"). Those must say "for p ≥ p_J(C) (C = 4: p ≥ 7)".
- **Data table (§2): CONFIRMED** (all numbers reproduced). The Smith congruences are automatically true for
  any Z_p-action, so "all hold" is a consistency check only, not evidence. At p = 2 it is a parity check.
- **Lemma 3.1 (Hom(Γ, Π) discrete): CONFIRMED** for the encoding stated: one (n+1)-ary relation of
  *injective* enumerations of full lines. **Scope caveat.** With a ternary "collinear triple" relation the
  lemma is false: fixing 2 coordinates leaves q−1 choices, so multihomomorphisms are non-trivial. That
  encoding cannot express the load constraint directly, so it falls under untried variant (c),
  pp-constructions. Theorem 3.2 and the summary sentence "every equivariant obstruction is exactly a finite
  certificate" must be scoped to the full-line encoding.
- **Theorem 3.2: CONFIRMED** (re-derived). Note that the obstruction implies that Π_h is a certificate, and
  a certificate implies an obstruction (Γ = M, G = 1). Not every G_h-invariant hom Γ → T_C factors through h,
  and the memo correctly states only these two directions. The certificate can be the whole plane, so this
  is "topology adds nothing", not a reduction to small objects. The memo says this; keep it.
- **Lemma 3.3 (certificates need ≥ n+2 lines): CONFIRMED** (private-point argument re-derived).
- **Incidence-graph encoding (∨_{q³} S¹): CONFIRMED.** Rank H₁ = E − V + 1 = (q²+q+1)(q+1) − 2(q²+q+1) + 1
  = q³. The neighbourhood complex is two copies, one on each side of the bipartition.
- **§3 Z_q freeness on Hom(Γ, T_C) iff C < p: CONFIRMED.** This is a correct "iff", because it concerns
  the template, not the plane. Do not conflate it with the refuted plane-side "iff".
- **Prop 4.1: CONFIRMED** (orbit barycentre; the constant vector lies in Q_C). **Prop 4.2: CONFIRMED**
  (Dold to S(W_p), affine extension), and correctly marked irrelevant. The framing in the last paragraph of
  §4 is correctly marked heuristic and matches BARRIERS row 29 (moments give c ≥ 4 only).
- **§5 table: CONFIRMED** except as noted for q = 27. The rows q = 5, 7, 11, 25 are immediate from
  Lemma 2.2 (no search needed). Say so, so that they are not read as independent evidence.
- **"Centre of the size window" paragraph: CONFIRMED** (each size layer is a T-invariant subfamily, so
  Lemma 2.2 applies). Note that a size layer is not a subcomplex of K_C in the cubical sense; say
  "subfamily F_C ∩ {|S| = k}".
- **Novelty: acceptable wording** ("probably folklore in substance"). There is a partial **repeat**: W26-topo-homology
  already concluded that the equivariant version yields "(iii) only finite-q certificates". Theorem 3.2 is
  the precise form of that remark and must cite it. The citation KOWZ arXiv:2003.11351 (Krokhin–Opršal–
  Wrochna–Živný, *Topology and adjunction in promise constraint satisfaction*, SICOMP 2023) is correct.
  The wave-33 "additive structure forces ≥ p points" fact is BARRIERS row 77, and is cited correctly in
  substance.

## Hygiene

- "untried variant 8 of BARRIERS_INDEX" (§5) does not exist: BARRIERS_INDEX.md has no numbered untried list.
  The open status of c(PG(2,25)) ∈ {4,5} is TRIED_LOG W15-sq-cap4Q25 / W15-sq-witnesses.
- `scripts/invariant_sets.py` docstring cites "Lemma 5.1"; the memo's lemma is Lemma 2.2.
- `smith_check.py` uses one translation tr(1). That is fine (all are conjugate under AGL(2,q) ∩ Aut), but
  the table header "translation-fixed sets" should say "fixed by one non-trivial translation (all
  conjugate)".
- Compute budget and no-commit statements are consistent. Regeneration instructions are adequate.

## REQUIRED edits

1. Replace "translations act freely iff C < p" (summary, §2 after Lemma 2.2, §5 "dichotomy", §6 item 4,
   TRIED_LOG draft) with: "C < p ⇒ free (Lemma 2.2). For C ≥ p freeness can fail (q = 2, 4, 8, 9, 16) but
   need not: PG(2,3), C = 3 is free (0 fixed sets); q = 27, C = 4 has no (Z_3)²-invariant set (solver
   verdict)." Delete "sharp".
2. Remove "matches W31 Theorem D" for AG(2,5). State that Theorem D needs p ≥ p_J(C) (C = 4: p ≥ 7) and
   fails at p = 5 (v₅(N(5,4)) = 2), and that 5³ | χ(K_4(AG(2,5))) is unexplained data (vertex count
   ≡ 75 mod 125, so it is not Sylow-freeness). Everywhere "p³ | N" is listed as an output (§6.4, the
   summary, the TRIED_LOG draft), add "for p ≥ p_J(C)".
3. Scope Lemma 3.1 / Theorem 3.2 / "every equivariant obstruction" to the full-line (n+1)-ary injective
   encoding. Note that lower-arity collinearity encodings give non-discrete Hom complexes and belong to
   untried variant (c).
4. Downgrade Theorem 2.4 to "Observation (solid, tautological)". Mark "invariants certify only existence"
   as meta / heuristic framing.
5. Cite W26-topo-homology (iii) as the precursor of Theorem 3.2 (partial repeat) in the memo and in the
   TRIED_LOG draft.
6. Hygiene: fix the BARRIERS "untried variant 8" reference to TRIED_LOG W15-sq-cap4Q25. Fix "Lemma 5.1" in
   invariant_sets.py. Note that the rows q = 5, 7, 11, 25 of §5 follow from Lemma 2.2. Add the equivariance
   remark for ind ≤ dim N_min.

## Verdict

**GO** as a barrier/obstruction entry for TRIED_LOG and BARRIERS_INDEX, after the required edits. The
main obstruction holds: freeness-forced invariants are satisfied by ∅, the full-line Hom-scheme collapses
to SAT certificates, relaxations have a fixed point, and primality enters only via C < p. None of the
refuted or mis-cited items props up the negative conclusion. **NO-GO** as a route to proof.

SURVIVES AS ROUTE TO PROOF: no — equivariant topology here only restates non-existence (emptiness principle is a tautology), collapses to finite SAT certificates in the full-line encoding, and uses primality only through C < p, which q = p^h shares; the "iff C < p" freeness claim and the AG(2,5)/Theorem D attribution are wrong and must be corrected but do not rescue a route.
