# W39-hjelmslev — (1..C)-sets, projective Hjelmslev planes PH(2, W_2(F_q)), and the first-order lift obstruction

Wave 39, directory `notes/research/2026-12-12_wave39_hjelmslev/` (scripts in `scripts/`, outputs in `data/`).
Compute: one core, nice 19, about 40 CPU-minutes in total.

Status: research memo, reviewed (review.md); NO as a route: ob ≠ 0 is generic (random and char-3 YES sets) and ob = 0 for the p = 11 cap-4 witness, so the class separates neither primes from 3^r nor blocking from random sets; Theorem B is likely folklore (von Staudt / Brylawski) and partly repeats W20-bmy-liftA / W21-height.

*Review corrections applied (review.md §4, REQUIRED edits 1–10).*

## 0. Verdict

The lens asked three things. Short answers:

1. **Does F_3-linearity make the obstruction vanish for the 3^r cap-4 sets?** No, the reverse is true.
   Every char-3 cap-4 set I tested is obstructed: the Baer subplane in PG(2,9), and the additive two-graph
   (Bruen–Fisher type) sets A(3,r,1) at q = 9, 27, 81. For the Baer case there is a proof (Theorem B, a von
   Staudt p-cycle). The smallest obstructed sub-configuration is the Möbius–Kantor configuration 8_3. It
   is realisable only over rings containing a root of x² − x + 1, and 3 ramifies in Q(√−3). Char-p
   structure obstructs the lift to W_2. It does not help it. (solid / computed)
2. **Does every prime witness have nonzero obstruction?** No. Three verified witnesses have ob = 0:
   - results/q11_cap4.txt, the 21-point cap-4 set realising c(PG(2,11)) = 4, with the Klein profile;
   - a 21-point (1..5)-set at p = 13 whose profile matches the Hesse 21-configuration (projective equivalence not
     checked);
   - one further 21-point cap-5 set at p = 11.

   Heuristic: all three come from characteristic 0, or are small enough to look as if they do (one has
   unidentified origin). The other 70 witness files (69 distinct sets: results/q13_cap5_illes_pisinger24.txt
   duplicates W16 PG2_13_cap5_s24_1; the count includes the 3 mod-r B-sets) at 52 primes from 5 to 1229
   have ob ≠ 0. That includes all of p = 167..1229 (certified on random 650-point sub-configurations).
   Random sets of the same size and prime are obstructed in the same way: their minimal obstructed
   sub-configurations have the same sizes (12–29 points overall, 12–27 for the witnesses), with excess
   −1 to 1 (small sample, 2–3 seeds). (computed; repeats and extends W20-bmy-liftA, which stopped at p ≤ 17)
3. **Is there a mod-p² counting identity, built from PH-incidence counts of a lift, that forces ob ≠ 0?** No.
   Proposition N (solid, elementary): every PH-incidence
   count of a lift is the same function of the PG load vector in PH(2, W_2(F_q)) as in PH(2, F_q[ε]).
   In the dual-number plane every set lifts. So no identity built from incidence counts can detect the
   obstruction. Lemma T: the Teichmüller structure (Fermat quotients) changes the carry cocycle only by
   a coboundary, so it adds nothing either (special case of Prop. 3.1(a)). (solid)

By-product (Section 2). Data: c(PH(2,Z/4)) = 4 but c(PH(2,F_2[ε])) = 3. The Fano plane does not lift
to Z/4 (Theorem B rules out the Fano-section candidate; the C = 3 UNSAT itself is a solver verdict,
confirmed independently by the review). Also c(PH(2,Z/9)) = c(PH(2,F_3[ε])) = 4 (SAT verdicts, uncertified). Lemma 1 (solid): no
(1..C)-set of a level-2 Hjelmslev plane with C ≤ q is a section over PG(2,q). The Hjelmslev
(1..C)-problem projects only onto the trivial fractional relaxation, so it gives no reduction in
either direction.

**ROUTE TO PROOF: no.** ob ≠ 0 is the generic state: random sets and the YES-type char-3 sets have it.
ob = 0 marks (heuristically) configurations that come from characteristic 0, and the p = 11 cap-4 witness has ob = 0.
So the class separates neither primes from 3^r nor blocking sets from random sets. It also does not act
at the centre of the size window.

## 1. Overlap check (done first)

- **W13-galois** (Z/p² Galois-ring / p-adic polynomial method; Th. 3 is a Teichmüller lift of the
  Rédei polynomial mod p² with Witt carries). That work is weight-linear and acts on the Rédei
  polynomial. The obstruction here is nonlinear: it is a class in the cohomology of the incidence graph.
  W13's verdict "weight-linear p-adic tools provably useless" is not contradicted. Proposition N below
  is the analogous statement for counting identities.
- **W20-bmy-liftA**. This is the closest overlap. It ran a first-order W_2-liftability census on 721
  sets at p = 5..17. Findings there: the incidence Jacobian has rank 2n − 8; at p ≥ 11 the only
  liftable profile is Klein (0,28,21); "W_2-liftable ⇒ char 0" is empirical. The present memo
  re-derives that computation in cohomological form and extends it in four ways:
  - characteristic 3^r via GR(9,r), which W20 did not cover;
  - primes up to 1229;
  - minimal certificates and random controls;
  - the counting question.

  The p = 11 ob = 0 witness is exactly W20's Klein set.
- **W28-p3-char0** ("Teichmüller/Witt/Hensel lifts are uniform in q and blind to primality") and
  **W21-height** ("characteristic set {p} generic"). These agree with everything here and are substantive
  overlaps: the headline "ob ≠ 0 generic, ob = 0 for char-0 origin" is the first-order shadow of W21-height and
  W20-liftA, new in form, not in substance. Lemma T is a precise form of "Teichmüller is blind".
- **W20-gadgets-theory** and **BARRIERS_INDEX row 20** ("Local realisability / von Staudt gadgets: known";
  Brylawski 1982, Bell–Funk–Kim–Mayhew arXiv:1802.10262). Substantive overlap: Theorem B below is the ring version of
  the classical fact that PG(2,p) and the von Staudt chain realise only in characteristic p (Brylawski's
  characteristic gadgets). It is very likely folklore. (Added after review.)
- **W26-arith-frobcoset** (Frobenius-coset / exceptional covers, μ4 lottery). No lifting content; no
  overlap beyond the word "Frobenius".
- **W17** (abc / half window / affine values). No lifting content. The affine plane AG(2,q) appears
  here as the space of lifts of a line (Lemma 1). That is a formal coincidence with W17-affine, not a
  reduction.
- Literature, as recalled and not re-read in this session: Hjelmslev planes over chain rings
  (Kleinfeld; Drake; Honold–Landjev, *Linear codes over finite chain rings* and their work on arcs and
  blocking sets in PH(2, R)); von Staudt coordinatisation; realisation spaces of the Möbius–Kantor and
  Hesse configurations (classical). Review search: Honold–Landjev, Hall–Rao (arXiv:1302.4502) and Kreuzer's
  notes treat PH planes over chain rings. Not found in the repo or in the literature read: the cohomology
  class ob(S) for (1..C)-sets in this form, the 3^r computations in GR(9,r), Möbius–Kantor as the char-3
  minimal certificate, Corollary 1 and the PH-level values of c. Proposition N and Lemma T are elementary.
  Theorem B was not found stated for PH(2,Z/p²) but is very likely folklore (von Staudt / Brylawski).

## 2. Hjelmslev set-up

Let R be W_2(F_q) (= Z/p² for q = p, GR(9,r) for q = 3^r) or the dual numbers F_q[ε]. Write m = πR,
π = p or ε, m² = 0, R/m = F_q. PH(2,R) has points the unimodular vectors in R³ modulo R^*, and the same
for lines. Incidence is L·X = 0. Reduction π̄ : PH → PG(2,q) has fibres N_s (neighbour classes) of size
q². Every line has q(q+1) points.

**Lemma 1 (solid).** Fix a line ℓ of PG(2,q) and a lift ℓ̃.
- The lines of PH over ℓ are ℓ̃ + πα, with α ∈ F_q³/⟨ℓ⟩. This set A_ℓ is an affine plane AG(2,q).
- For a point X = s̃ + πξ over s ∈ ℓ, the lines over ℓ through X form an affine line
  λ_X = {α : α·s = −c − ℓ·ξ} of A_ℓ, where c = (ℓ̃·s̃)/π. Its direction depends only on s, and the
  q+1 points of ℓ give the q+1 parallel classes.
- Two points of N_s give the same λ iff their difference points in the direction of ℓ.

*Proof.* Expand (ℓ̃ + πα)·(s̃ + πξ) = π(c + α·s + ℓ·ξ). The functional α ↦ α·s is well defined on
F_q³/⟨ℓ⟩ because ℓ·s = 0, and it is nonzero; its kernel determines s up to scaling. Scaling by
1 + πβ changes α by βℓ only. ∎

**Corollary 1 (section lemma, solid).** Let T ⊂ PH meet every fibre N_s in at most one point, and let
C ≤ q. Then T is not a (1..C)-set of PH.

*Proof.* Over a line ℓ the points of T give k = |π̄(T) ∩ ℓ| lines of A_ℓ, all in distinct directions.
- If k ≤ q − 1, they cover at most kq < q² points of A_ℓ.
- If k = q, any two of them meet, so they cover fewer than q² points.
- If k = q + 1, covering all of A_ℓ needs Σ(cov − 1) = q and Σ C(cov,2) = C(q+1,2). Convexity forces
  one point of coverage q + 1 > C.

So some line misses T, or some line meets it in more than C points. ∎

Consequences:
- A (1..C)-set S of PG(2,q) never lifts to a (1..C)-set of PH as a section.
- The full preimage of S has loads q·|S∩ℓ|, not |S∩ℓ|.
- For T ⊂ PH a (1..C)-set, the weights w_s = |T ∩ N_s|/q satisfy Σ_{s∈ℓ} w_s ∈ [1, C] on every line.
  This is the fractional relaxation, which is trivially feasible (w ≡ 1/q works). It is the W35
  "fractional model is YES" remark.

So the Hjelmslev (1..C)-problem gives no reduction to or from #1159.

**PH-level data (UNSAT verdicts at C = 3 for Z/4 and Z/9 reproduced by the review with an independent
CaDiCaL encoding; F_3[ε] not rechecked) (scripts/ph.py with CP-SAT on 1 worker; scripts/ph_sat.py with CaDiCaL 1.5.3; data/ph_*.txt).**
UNSAT verdicts are solver verdicts without DRAT.

| plane | points | C = 2 | C = 3 | C = 4 | min \|T\| at the optimum |
|---|---|---|---|---|---|
| PH(2, Z/4) | 28 | UNSAT | UNSAT (CP-SAT and CaDiCaL) | SAT | 8 (C = 4) |
| PH(2, F_2[ε]) | 28 | UNSAT | SAT (constant Fano plane, loads {1,3}) | SAT | 7 |
| PH(2, Z/9) | 117 | UNSAT | UNSAT (CaDiCaL, 19 s) | SAT, \|T\| = 20, fibres {1,2,4} | — |
| PH(2, F_3[ε]) | 117 | UNSAT | UNSAT (CaDiCaL, 20 s) | SAT (constant PG(2,3), loads {1,4}) | — |

- In the dual-number plane the constant subplane ι(PG(2,q)) is a (1..q+1)-set, because q+1 concurrent
  lines cover A_ℓ.
- In Z/p² that subplane does not exist (Theorem B rules out the Fano-section candidate). Theorem B does not
  by itself exclude all (1..3)-sets of PH(2,Z/4) (Corollary 1 does not apply at C = 3 > q = 2); the C = 3
  UNSAT is a separate, reviewer-confirmed solver verdict. Data: c(PH(2,Z/4)) = 4 > 3 = c(PH(2,F_2[ε])). This
  is a small "Z/p² ≠ F_p[ε]" separation (solver-based). It is again a full-line (cap p+1) phenomenon.

## 3. The obstruction class

Fix S ⊂ PG(2,q). Let Λ be the set of *rich* lines (|S∩ℓ| ≥ 3) and I the set of incidences s ∈ ℓ with
ℓ ∈ Λ. Define a cellular sheaf 𝓕 on the incidence graph Γ = (S ⊔ Λ, I):
- stalks 𝓕(s) = F_q³/⟨s⟩ (the tangent space of N_s) and 𝓕(ℓ) = F_q³/⟨ℓ⟩ (the tangent space of A_ℓ);
- 𝓕(s ∈ ℓ) = F_q;
- restriction maps ξ ↦ ℓ·ξ and α ↦ α·s.

Then H⁰ = ker J and H¹ = coker J, where J(ξ, α)_{(s,ℓ)} = α·s + ℓ·ξ.

**Definition.** Take base lifts s̃, ℓ̃ (Teichmüller, or any lifts). The Witt carry is
c(s,ℓ) = (ℓ̃·s̃)/p mod p ∈ F_q, a 1-cochain. Set ob(S) = [c] ∈ H¹(Γ, 𝓕).

**Proposition 3.1 (solid).**
- (a) [c] does not depend on the base lifts. Changing s̃ to s̃ + pη changes c by the coboundary
  ℓ·η; unit rescalings change nothing.
- (b) ob(S) = 0 iff there are lifts Ŝ ⊂ PH(2, W_2(F_q)) of the points and lifts of the rich lines that
  preserve every incidence in I. Lines with at most 2 points impose nothing, because two non-neighbour
  points have a unique join.
- (c) If dim H⁰ = 8 (the generic case), then J on (ξ, α), of dimension 2n + 2|Λ|, has rank 2n + 2|Λ| − 8;
  the α-eliminated, gauge-fixed system of hj.py (and the "rank J" column of the §4 table) has rank 2n − 8,
  as found by W20 and everywhere here. Then dim H¹ = Σ_{ℓ∈Λ}(|S∩ℓ| − 2) − 2n + 8.
- (d) Over F_q[ε] the carry is identically 0 for constant lifts, so the analogous class always
  vanishes. ob is a purely characteristic-p² quantity.

**Lemma T (solid; a special case of Prop. 3.1(a)).** For q = p, use the naive lifts (representatives in [0,p)) instead of the
Teichmüller lifts ω(a) = a^p mod p². Then
c_Teich − c_naive = Σ_i ℓ_i s_i (q(ℓ_i) + q(s_i)), where q(a) = (a^{p−1} − 1)/p is the Fermat quotient.
This equals α·s + ℓ·ξ with α_i = ℓ_i q(ℓ_i) and ξ_i = s_i q(s_i), which is a coboundary. So the
Fermat-quotient / Teichmüller structure is invisible in ob. ob is the class of the plain integer carry
⌊ℓ̃·s̃/p⌋. Check: scripts/lemmaT_check.py gives identical verdicts and ranks on 5 witnesses and
120/120 random sets.

Computation (scripts/hj.py):
- Eliminate α_ℓ line by line. Write s_j = a_j s_1 + b_j s_2. Then for j ≥ 3:
  ℓ·ξ_j − a_j ℓ·ξ_1 − b_j ℓ·ξ_2 = −c_j + a_j c_1 + b_j c_2.
- Fix the gauge ξ_s[pivot] = 0, which leaves 2n unknowns over F_q, expanded to F_p for q = 3^r.
- Decide solvability exactly: solve a random subsystem; an inconsistent subsystem certifies ob ≠ 0.
  Otherwise check the particular solution on all rows, add violated rows and repeat. A full solution
  certifies ob = 0.
- Restriction is functorial: ob(S′) ≠ 0 for S′ ⊂ S implies ob(S) ≠ 0. So obstructed random
  sub-configurations certify large witnesses.

Sanity checks (data/sanity.txt):
- the Hesse 9_4 12_3 at p = 7 lifts (ζ_3 ∈ Z_7), with dim H¹ = 2 and ob = 0;
- PG(2,p) itself for p = 3, 5, 7 is obstructed, with rank J = 2n − 8;
- the Baer subplanes in PG(2,9) and PG(2,25) are obstructed.

## 4. Characteristic-p structure obstructs (the 3^r sets)

**Theorem B (von Staudt p-cycle; solid; likely folklore: von Staudt chain, Brylawski characteristic gadgets; cf. BARRIERS row 20, W20-gadgets-theory).** Let R be a local ring with residue field F_q, q = p^r, and
with p·1 ≠ 0 in R (for example W_2(F_q)).

Let Z_p ⊂ PG(2,p) ⊂ PG(2,q) be the following 2p + 3 points:
- X = (1:0:0), Y = (0:1:0), A = (1:1:0);
- P_k = (k:0:1) and Q_k = (k:1:1) for k ∈ F_p.

Its incidences:
- y = 0 contains X and all P_k;
- y = z contains X and all Q_k;
- x = kz contains Y, P_k, Q_k;
- x − y = (k−1)z contains A, Q_k, P_{k−1};
- z = 0 contains X, Y, A.

Then no lift of Z_p to PH(2,R) preserves these incidences. Consequently ob(S) ≠ 0 for every S whose
rich configuration contains a projective image of Z_p. This includes:
- every Baer subplane PG(2,√q);
- PG(2,p) itself;
- the Fano plane in PH(2,Z/4): Theorem B rules out the Fano-section candidate; the C = 3 UNSAT itself is a
  (reviewer-confirmed) solver verdict, consistent with but not explained by Theorem B.

*Proof.*
1. PGL(3,R) is transitive on 4-tuples whose reductions form a frame: invert the lifted matrix of three
   of them and rescale by the unit coordinates of the fourth. So we may take
   X̂ = (1:0:0), Ŷ = (0:1:0), P̂_0 = (0:0:1), Q̂_1 = (1:1:1).
2. In a Hjelmslev plane, two points with distinct reductions have a unique join, and dually two lines
   have a unique meet. So the lifts of the remaining points and lines are forced:
   - y = 0 lifts to y = 0, and y = z to y = z;
   - Â = (1:1:0), the meet of z = 0 and x = y;
   - P̂_1 = (1:0:1).
3. Induction step: from P̂_k = (κ:0:1) we get Q̂_k = (κ:1:1) and P̂_{k−1} = (κ − 1 : 0 : 1).
4. After p steps, starting at P̂_1, the lift of P_{1−p} = P_1 is (1 − p : 0 : 1). This equals
   (1:0:1) only if p = 0 in R. ∎

Remark. Z_p contains a line with p + 1 points. So Theorem B never applies to a cap-C set with C ≤ p.
This matches W33's "additive structure is invisible for C < p".

**Computations for q = 3^r.** The lift is to GR(9,r) = Z/9[x]/(f), with ω(a) = â^q. Sources:
data/char3_sets.txt and data/minimal.txt.

| set | q | n | rich profile (k: count) | rank J (F_q; α-eliminated system) | dim H¹ | ob |
|---|---|---|---|---|---|---|
| Baer PG(2,3) | 9 | 13 | 4: 13 | 18 | 8 | ≠ 0 (Thm B) |
| A(3,2,1) = {(x,x³)} ∪ {(x,νx³)} ∪ {(0:1:0)}, loads 1..4 | 9 | 18 | 3: 16, 4: 16 | 28 | 20 | ≠ 0 |
| A(3,3,1), loads 1..4 | 27 | 54 | 3: 52, 4: 208 | 100 | 368 | ≠ 0 |
| A(3,4,1), loads 1..4 | 81 | 162 | 3: 160, 4: 2080 | — | — | ≠ 0 |
| A(5,2,1), A(5,3,1), A(7,2,1) (caps 6, 6, 8) | 25, 125, 49 | 50, 250, 98 | | | | all ≠ 0 |

Point-deletion-minimal obstructed sub-configurations (3 seeds each):
- Baer: 8 points, 8 lines of 3, excess 0. That is the Möbius–Kantor configuration 8_3, i.e. AG(2,3)
  minus a point.
- A(3,3,1): also 8 points, 8 three-lines.
- A(3,2,1): 11 points.

Mechanism. After normalising a frame, 8_3 is realisable over a field iff it contains a root of x² − x + 1
(classical over fields; over GR(9,r) verified by computation for q = 3, 9, 27, not proved over rings). In characteristic 3 the root x = 2 is a double root. In any
GR(9,r) ⊃ Z/9, (2 + 3y)² − (2 + 3y) + 1 = 3 + 9(y + y²) ≡ 3 ≢ 0. So 8_3 never lifts to W_2(F_{3^r}).
This is the ramification of 3 in Q(√−3). The normal form "8_3 ⇔ root of x² − x + 1" is classical; I
used it without re-deriving it over rings, and the computer certificate covers the instances.

So F_3-linearity does not make the class vanish. The AG(2,3)-pieces created by F_3-linear graphs carry
exactly the ramified configuration 8_3. ob = 0 is impossible for them.

## 5. Prime witnesses

Sources: data/primes_small.txt, data/primes_small_extra.txt, data/primes_big.txt.

| range | files / primes | result |
|---|---|---|
| p = 5..199 (repo witness files; caps 4–8) | 56 files, 44 primes (plus 3 mod-r B-sets) | ob ≠ 0 for all |
| p = 11, 13 extra files (q11_cap4, q13_cap5, IP24, W16 cap-5 sets) | 9 files | ob ≠ 0 for 6; ob = 0 for 3 (below) |
| p = 211, 307, 401, 461, 499, 631, 797, 1229 | 8 files, n = 777..4915 | ob ≠ 0, certified on a random 650-point sub-configuration |

Total obstructed: 56 + 6 + 8 = 70 files (69 distinct sets; results/q13_cap5_illes_pisinger24.txt duplicates W16
PG2_13_cap5_s24_1). Subsampling to 650 points starts at p = 167 (primes_small.txt has sub=650 for p = 167..199).

The three ob = 0 witnesses, all with 21 points:
- results/q11_cap4.txt: cap 4 at p = 11 with the Klein profile (28 three-lines, 21 four-lines),
  dim H¹ = 36. This is W20's Klein set, realisable over Q(√−7), and (−7/11) = 1.
- W16 PG2_13_cap5_s21_1: a 21-point set whose profile (9 four-lines, 12 five-lines) and dim H¹ = 20 match
  the Hesse 21-point configuration (equivalence not checked) (9 flexes and 12 inflection-triangle vertices), over Q(ζ_3).
  scripts/hesse21.py constructs it: it is a (1..5)-set at p = 7 and 13, not blocking for p ≥ 19, and
  ob = 0 at every p ≡ 1 mod 3 tested. I did not check projective equivalence with the file.
- W16 PG2_11_cap5_s21_1: profile (10, 15, 6), dim H¹ = 24, origin not identified.

Every obstructed witness is already obstructed on the first random subsystem of 2n + 40 equations
(data: rows_used = unknowns + 40). The obstruction is massive, not marginal.

**Witnesses against random sets (data/minimal.txt).** The minimal obstructed sub-configurations of the
witnesses have the same sizes as those of random sets with the same p and n:

| p | witness | random sets |
|---|---|---|
| 11 | 12 | 13, 13 |
| 13 | 13 | 14, 14 |
| 17 | 16 | 14, 17 |
| 23 | 16 | 19, 16 |
| 31 | 18 | 20, 18 |
| 41 | 22 | 23, 23 |
| 61 | 27 | 22, 24 |

In every case the excess (equations − (2|M| − 8)) is between −1 and 1 (data/minimal.txt; small sample, 2–3 seeds), and the sub-configuration consists
mostly of 3-lines. Random sets in PG(2,9) and PG(2,27) behave the same way (12–13 and 18–19 points).
The only char-3 difference is the much smaller Möbius–Kantor certificate (8 points) in the
F_3-structured sets.

## 6. Counting identities and the probability model

**Proposition N (solid, elementary; scope: identities built from PH-incidence counts of a lift).** Let S ⊂ PG(2,q), and let Ŝ be a section lift preserving the rich
incidences, in either PH(2, W_2(F_q)) or PH(2, F_q[ε]). By Lemma 1, the configuration inside each A_ℓ
is |S∩ℓ| lines in distinct directions:
- concurrent if |S∩ℓ| ≥ 3 (they pass through the lifted line);
- two lines meeting once, or one line, otherwise.

So the load of every PH line, and every neighbour or non-neighbour pair count, is the same function of
the PG load vector of S in both planes. The constant lift realises these data in F_q[ε] for every S.

Therefore no identity or inequality in these counts, including any mod-p² refinement of
Σn_ℓ = s(q+1) and Σn_ℓ² = s(q+s), can imply that no W_2-lift exists. This does not exclude mod-p²
identities built from other data (coordinates, the carry itself). Any argument for ob ≠ 0 must use
the carry cochain itself, and by Lemma T only its class modulo coboundaries. Moreover, the witness
q11_cap4 has ob = 0. So no statement of the form "cap-4 blocking ⇒ ob ≠ 0" holds at all primes.

**Heuristic model (heuristic, data/accident.txt).** For an "accidental" F_p-configuration (one not
forced in characteristic 0), the carry behaves like a uniform element of H¹, so
P(ob = 0 | dim H¹ = h) ≈ p^{−h}.

Test: random sets at p = 11..23 with n ≈ 4.4√p, 500 each, restricted to dim H⁰ = 8:

| h | observed ob = 0 | model |
|---|---|---|
| 1 | 46/446 = 0.10 | mean 1/p ≈ 0.07 |
| 2 | 5/450 = 0.011 | ≈ 0.005 |
| 3 | 0/344 | ≈ 0 |

The excess at h = 1 is plausibly Pappus/Desargues-type "theorem" configurations, which always lift.
Witnesses have dim H¹ from 20 (p = 13) up to about 1200 (p = 41) and beyond. So for any configuration
that does not come from characteristic 0, ob ≠ 0 is overwhelmingly likely. For a configuration that
does come from characteristic 0 and has good reduction, ob = 0 is certain. Neither outcome refers to
blocking or to the cap.

## 7. Why this is not a route (labels)

- ob(S) ≠ 0 is the generic state (random sets, char-3 YES sets, prime witnesses), so it has no
  consequence that could contradict the existence of a set. [computed + heuristic]
- ob(S) = 0 is not forced: q11_cap4 has ob = 0 and the other witnesses have ob ≠ 0. And when ob = 0,
  the only known consequence for a W_2-liftable arrangement (W20 Theorem A, Langer) gives a size
  window, not a contradiction. [computed; W20]
- No counting identity can see the class (Prop. N). The Teichmüller refinement is a coboundary
  (Lemma T). [solid]
- The only rigorous char-p effects (Theorem B, Möbius–Kantor at p = 3) need a line with p+1 points
  or the specific small prime 3. They live at the small-prime / long-line end, not at the window centre
  |S| ≈ 2p..Cp. [solid]
- The Hjelmslev (1..C)-problem itself projects to the trivial fractional relaxation. Sections are
  impossible (Lemma 1), so there is no transfer between c(PH) and c(PG). [solid; small-q data]

Untried variants:
- higher-order lifts (W_k, k ≥ 3) and the obstruction tower for the three ob = 0 witnesses (does
  Klein at p = 11 lift to Z_11? W20 reached Z/p⁷ along one path);
- the Hjelmslev values c(PH(2,Z/25)) and c(PH(2,F_5[ε])), and DRAT certificates for the C = 3 UNSATs
  at q = 2, 3;
- whether c(PH(2,R)) ≤ 2c(PG(2,q)) via "oval" fibres T_s (projections ≤ 2 in every direction);
  Rédei's direction theorem enters there for prime q;
- a proof that every ob = 0 configuration with dim H¹ ≥ C(p) comes from characteristic 0 (this would
  make the class a "char-0 detector"; still useless for #1159 by §7).

## 8. Files

- scripts/hj.py: fields F_q and GR(p², r) Teichmüller tables; rich lines; system (E); exact mod-p
  solver.
- scripts/sanity.py: Hesse at p = 7, PG(2,p), Baer subplanes.
- scripts/char3_sets.py: A(p,r,1) sets.
- scripts/run_primes.py: repo witnesses; lists are in data/list_*.txt.
- scripts/minimal.py: deletion-minimal certificates and random controls.
- scripts/lemmaT_check.py: Teichmüller against naive lifts.
- scripts/accident.py: the p^{−h} model.
- scripts/hesse21.py: the Hesse 21-point configuration.
- scripts/ph.py, scripts/ph_sat.py: c(PH(2,R)).
- Outputs are in data/.

## 9. TRIED_LOG entry (draft)

### W39-hjelmslev — First-order lift obstruction to PH(2, W_2(F_q)) (Z/p², GR(9,r)); Hjelmslev (1..C)-sets
- **Wave / dir:** wave 39, 2026-12-12_wave39_hjelmslev (memo.md; scripts/hj.py, char3_sets.py, run_primes.py, minimal.py, lemmaT_check.py, accident.py, hesse21.py, ph.py, ph_sat.py; data/)
- **Direction:** NO (attempted invariant separating primes from 3^r) / barrier. Reviewed (adversarial, review.md).
- **Method & exact parameters:**
  - ob(S) := [Witt carry (ℓ̃·s̃)/p] ∈ H¹ of the cellular sheaf on the incidence graph (points, lines with ≥ 3 points); stalks are the neighbour-class tangent spaces F_q³/⟨s⟩ and F_q³/⟨ℓ⟩.
  - Decided exactly over F_p (F_q expanded) by growing random subsystems; sub-configurations certify large sets.
  - Sets tested:
    - Baer PG(2,9), PG(2,25); two-graph sets A(3,r,1) at q = 9, 27, 81, and A(5,2,1), A(5,3,1), A(7,2,1);
    - 70 obstructed witness files (69 distinct; q13_cap5_illes_pisinger24 duplicates W16 PG2_13_cap5_s24_1; includes 3 mod-r B-sets) plus 3 unobstructed, p = 5..1229 (650-point subsamples for p = 167..1229);
    - deletion-minimal certificates against random controls at p = 11..61 and q = 9, 27;
    - 2500 random sets for P(ob=0 | h¹).
  - Hjelmslev c(PH(2,R)) by CP-SAT / CaDiCaL at q = 2, 3. About 40 CPU-min.
- **Outcome:**
  - Premise reversed: every char-3 cap-4 set tested is obstructed. Theorem B (von Staudt p-cycle; solid; likely folklore, cf. BARRIERS row 20 / W20-gadgets-theory, Brylawski) covers Baer subplanes. The minimal certificate is Möbius–Kantor 8_3, which needs a root of x² − x + 1 (≡ 3 mod 9 at the double root: ramified; classical over fields, over GR(9,r) computed only).
  - Prime witnesses: ob ≠ 0 at all 52 primes 5..1229, except three 21-point witnesses with ob = 0: q11_cap4 (Klein, the c(PG(2,11)) = 4 witness), a 21-point (1..5)-set at p = 13 whose profile matches the Hesse 21-configuration (equivalence not checked), and one unidentified cap-5 set at p = 11. "All three come from characteristic 0" is heuristic.
  - Minimal certificates of witnesses (12–27 points; 12–29 overall; excess −1 to 1) match random sets (small sample).
  - Prop. N (solid, elementary): every PH incidence count of a lift is the same function of the PG loads in W_2 and in F_q[ε] (where everything lifts), so no identity built from PH-incidence counts of a lift, mod p² or otherwise, forces ob ≠ 0.
  - Lemma T (solid; special case of Prop. 3.1(a)): Teichmüller vs naive carries differ by a Fermat-quotient coboundary.
  - Heuristic P(ob=0 | h¹ = h) ≈ p^{−h} (observed 0.10, 0.011, 0 for h = 1, 2, 3).
  - Lemma 1 (solid): no (1..C)-set of a level-2 Hjelmslev plane with C ≤ q is a section; PH-sets project to the trivial fractional relaxation.
  - c(PH(2,Z/4)) = 4 > c(PH(2,F_2[ε])) = 3; c(PH(2,Z/9)) = c(PH(2,F_3[ε])) = 4 (UNSAT verdicts uncertified; Z/4 and Z/9 at C = 3 reproduced by the review). Theorem B rules out the Fano-section candidate only; it does not explain the C = 3 UNSAT.
  - Overlap: partly repeats and extends W20-bmy-liftA (census p ≤ 17, Klein liftable); substantive overlap with W21-height, W20-gadgets-theory, BARRIERS row 20 and W28-p3-char0; no overlap with W26-arith-frobcoset or W17.
- **Why it stopped:** ob ≠ 0 is generic (random and char-3 YES sets have it); ob = 0 heuristically flags characteristic-0 origin and occurs for the p = 11 cap-4 witness; counting cannot see it; rigorous char-p effects need (p+1)-lines or p = 3. The window centre is never touched.
- **Untried variants:**
  - obstruction tower W_k for the three ob = 0 witnesses;
  - c(PH(2,Z/25)) vs c(PH(2,F_5[ε])), and DRAT for the q = 2, 3 UNSATs;
  - c(PH) ≤ 2c(PG) via oval fibres (Rédei directions enter at prime q);
  - "ob = 0 with large h¹ ⇒ char-0 origin" as a theorem (would not help #1159).
