# Wave 47 — deepening the characteristic-3 structure theorem C3 (lens `c3-deepen`)

Status: research memo, reviewed (review.md; deepening deepen.md, reviewed in review_deepen.md); no route — Prop 3.1 true but elementary (partial repeat of W42 Prop 1 / BARRIERS rows 35, 121), "only χ1–χ3" FALSE (χ4 added), q = 9 sizes 16/17/24/25 excluded in deepen.md by exhaustive computation (not certified).

Review edits E1–E7 are applied in place below (marked "review E…").

Date 2026-12-13, branch dev. Inputs read: wave-42 `2026-12-13_wave42_szonyi_weiner_defect/` (memo.md, deepen.md,
review.md, review_deepen.md; nothing there was modified), BARRIERS_INDEX, TRIED_LOG (W1-A05, W28-p1, W37-recombine,
W39-mixed-order, W42-szonyi-weiner-defect), Szőnyi–Weiner arXiv:1901.09649 (as quoted and checked in the wave-42
reviews), abstract of arXiv:2309.00490 (small-weight codewords, needs q ≥ 32).

Labels: **SOLID** (proved here or a cited theorem applied inside its hypotheses), **SOLID mod SW** (uses SW Thm 4.2/4.3
as stated), **DATA** (computation; certified only where said), **HEURISTIC**, **REFUTED**.

Compute: about 43 CPU-minutes, one core, nice 19 (CaDiCaL ≈ 14.5 min, CP-SAT ≈ 9 min, collineation counts and the
rest ≈ 3 min, building the solvers ≈ 3 min; the machine was shared, wall time larger).

## 0. Summary

1. **(a) q = 9 sizes 16, 17, 21, 24, 25 — only partly decided, no DRAT certificate obtained.**
   - 21: exists (SOLID: explicit witness of type cAAB from wave 42, loads re-verified here, `data/stab9.txt`).
   - 16: CP-SAT returns INFEASIBLE in 22 s on a model with proved symmetry breaking and proved implied moment
     constraints (DATA, **not certified**). CaDiCaL with DRAT logging on the same constraints (two encodings, plus a
     7-cube split on t3) did not finish: 300 s + 240 s + 7 × 25 s, all UNKNOWN. No proof file exists.
   - 17, 24, 25: CP-SAT UNKNOWN at 90 s each. Undecided here.
   - **Update (deepen.md):** all four sizes 16, 17, 24, 25 are excluded via the small-weight words of the ternary code
     of PG(2,9) (exhaustive computation with two methods, reproduced by the reviewer; no formal certificate). The
     (1..4)-spectrum of PG(2,9) is {13, 18, 19, 20, 21, 22, 23, 28}.
   - The CNFs are deterministic; their SHA-256 hashes and the regeneration script are recorded
     (`data/sat9_runs.txt`, `scripts/sat9.py`). Proof files of unfinished runs were discarded (there is nothing to
     certify).
   - New encoding facts (SOLID): the moments fix F = t2 + t3 and K = t3 + 3t4 for every s (Lemma 1.1). Every
     s ∈ {16, …, 25} admits a point of S on **three** 4-secants, which gives a stronger normal form (Lemma 1.2). These
     global constraints are what lets CP-SAT close s = 16. Without them, CP-SAT and CaDiCaL fail (wave 42).
2. **(b) q = 27 — almost no new data.**
   - S_A(27) (54) and S_A(27) ∪ {B-centre} (55) were classified exactly by brute-force pencil decomposition with
     independent code: types tAAB and tAAA (DATA, `data/sa_check.txt`).
   - New ansatz: the tBBB witness at q = 9 has a cyclic symmetry permuting the three centres. With that symmetry
     imposed, CP-SAT finds a tBBB set at q = 9 instantly but returns UNKNOWN at q = 27 (180 s).
   - Local-search sampling of q = 27 (1..4)-sets was **not done** (budget). So the statement "every (1..4)-set found
     at q = 27 is one of the 8 types" rests only on the S_A family (2 sets).
3. **(c) Algebraic constructions for h ≥ 4 — not achieved.**
   - Constructed for every h (SOLID, wave 42 + review proof): tAAB (S_A) and tAAA.
   - Remark 3.2 (SOLID, weak): an unshifted two-additive-graph union cannot be a collinear type (|T| ≤ 2q − 1).
     A shifted union is reduced to an explicit linear-algebra condition on the pair (f, g), which was not searched.
   - The size spectrum for h ≥ 4 therefore stays conditional:
     {2q, 2q+1} ⊆ spectrum ⊆ {2q, …, 2q+5}, with 2q+2 in the spectrum ⟺ 2q+3 is.
4. **What in C3 uses characteristic 3 (SOLID, Section 3), and the explicit prime hypothesis.**
   - The proof of C3 has three main characteristic-dependent inputs plus F_3-coefficient arithmetic (χ4; review E1):
     - (χ1) 4 ≡ 1 (mod 3). This makes the defect codeword v = (1 − x_L) mod p supported only on the lines with
       x_L ∈ {2, 3}, of weight F ≤ 3q + 1, a number fixed by the moments.
     - (χ2) p | q. This puts v in the p-ary line code: A·1_S is a sum of pencils, and 𝟙 is in the code because
       q + 1 ≡ 1.
     - (χ3) SW Thm 4.3 applied to that codeword, which needs q = p^h with h ≥ 3 **and** q > 27 (so h ≥ 4 at p = 3).
     - (χ4) F_3-coefficient arithmetic: residue decoding of the loads (v = 1 ⟺ x = 3, v = 2 ⟺ x = 2), |F_3^*| = 2 in the
       triangle-support count, the cancellations λ1 + λ2 ≡ 0 and Σλ ≡ 0, and the A/B split of the centres (λ = 1 vs 2).
     - Only the pencil-counting identities and the moment formulas for F and K are characteristic-free. (An earlier
       draft said "support sizes, the type table and the size arithmetic hold in any characteristic"; that is FALSE and
       withdrawn, review row 12.)
   - **Proposition 3.1 (SOLID, all primes):** if p ≥ C and S is a (1..C)-set of PG(2,p), then for every residue j the
     codeword A·1_S − j𝟙 (mod p) has weight ≥ N·Var/(C−1)². Here Var = (sq/N)(1 − s/N) ≥ 1, so the weight is ≥ N/(C−1)²,
     i.e. Θ(p²). Every Szőnyi–Weiner / Ball stability range is O(p^{3/2}). This is an elementary second-moment bound on
     N − max_j t_j, the quantitative form of wave-42 Prop 1 and BARRIERS rows 35 and 121 (a partial repeat, not a new
     obstruction; review E5).
   - So the prime analogue of step χ1 is not merely unproven: for the codewords A·1_S − j𝟙 it is false for every
     (1..C)-set at every prime p ≥ max(C, p0(C, c)) (p0(4) = 11 against the SW 4.2 constant; see the table). The explicit
     hypothesis a prime proof would need, H_χ(p) "some nonconstant load function g with g ≡ affine mod p is nonzero on
     ≤ c·p^{3/2} lines", fails for p ≥ max(C, p0(C, c)) by Prop 3.1. This is one-directional: nothing shows that
     C ≥ p + 1 implies H_χ (review E2; an earlier draft said "equivalent").

**ROUTE TO PROOF: no** — the characteristic-3 theorem rests on 4 ≡ 1 (mod 3), which makes the defect codeword
small. At primes p ≥ C the corresponding codeword has weight ≥ N/(C−1)² = Θ(p²) by the second moment alone (Prop 3.1),
so no small-weight-codeword theorem applies to that codeword once p ≥ max(C, p0(C, c)). The q = 9 exact decisions were
incomplete here (s = 16 only by an uncertified solver); deepen.md closes them by exhaustive computation.

## 1. q = 9: exact decision attempts (part a)

**Lemma 1.1 (SOLID, moments).** Let S be a (1..4)-set of a projective plane of order q, with s = |S| and
N = q² + q + 1. Then
- F := t2 + t3 = (−s(s−1) + 4s(q+1) − 4N)/2,
- K := t3 + 3t4 = (s(s−1) − 2s(q+1) + 2N)/2,
- and for every point X, Σ_{L∋X}(x_L − 1) = s − 1 if X ∈ S and s − q − 1 otherwise.

*Proof.* Σ_L x_L = s(q+1) and Σ_L x_L(x_L−1) = s(s−1). Apply them to (x−1)(4−x)/2 (equal to 1 at x = 2, 3 and 0 at
x = 1, 4) and to (x−1)(x−2)/2 (equal to 0, 0, 1, 3 at x = 1..4). The pencil identity is Σ_{L∋X} x_L = s + q[X∈S]. ∎

At q = 9: (F, K) = (18, 51), (22, 57), (28, 91), (22, 127), (18, 141) for s = 16, 17, 21, 24, 25 (`sat9.moments`).

**Lemma 1.2 (SOLID, normal form).** For 16 ≤ s ≤ 25 at q = 9, some P ∈ S lies on three 4-secants. Hence one may
assume P = (0,0,1), that x = 0, y = 0 and x = y are 4-secants, and that (1,0,1), (1,0,0), (0,1,0) ∈ S.

*Proof.*
- K ≥ 51 and t3 ≤ F ≤ 28 give t4 ≥ (K − F)/3 ≥ 11.
- Σ_{P∈S} n4(P) = 4t4 ≥ 44 > 2s for s ≤ 21. For s ≥ 22, K − F ≥ 75, so t4 ≥ 25 and 4t4 ≥ 100 > 2s.
- So some P ∈ S lies on three 4-secants. PGL(2,9) is 3-transitive on the pencil of P, so these three lines can be
  taken to be x = 0, y = 0, x = y.
- The stabiliser of P and of these three lines contains (x,y,z) ↦ (ax, ay, cx + dy + z). On y = 0 it acts as
  t ↦ at/(ct+1), which is sharply 2-transitive on the line minus P. That fixes two of the three further points as
  (1,0,1) and (1,0,0).
- With a = 1 and c = 0, the parameter d acts on x = 0 as a translation of 1/y, which is transitive on the line minus
  P. That fixes (0,1,0). ∎

**Runs** (`scripts/sat9.py`, `scripts/cpsat9.py`; log `data/sat9_runs.txt`, `data/cpsat9_precheck.txt`):

| s | F | CP-SAT (1 worker) | CaDiCaL + DRAT |
|---|---|---|---|
| 16 | 18 | **INFEASIBLE, 22 s** (uncertified) | UNKNOWN: 300 s (encoding 1), 240 s (+ per-point identities), 7 t3-cubes × 25 s |
| 17 | 22 | UNKNOWN 90 s | not run |
| 21 | 28 | SAT (wave-42 witness cAAB, re-verified) | control: UNKNOWN 60 s |
| 24 | 22 | UNKNOWN 90 s | not run |
| 25 | 18 | UNKNOWN 90 s | not run |
| 18 (control) | 25 | OPTIMAL 7 s | UNKNOWN 60 s |

Reading:
- CaDiCaL cannot even find the known s = 18 and s = 21 sets in 60 s on this encoding. The CNF is the weak point:
  the global counting (F, K) is what CP-SAT exploits, and the totaliser encodings do not propagate it.
- A certified s = 16 will need either a pseudo-Boolean proof system (VeriPB-style cutting planes) or a much finer,
  symmetry-reduced cube split. Neither fits this budget.

**Codeword reformulation (SOLID, a reduction, not a decision).**
- By wave-42 Lemma 3.1, v = (1 − x_L) mod 3 is a codeword of C_1(2,9) (dual plane) of weight F.
- If every weight-18 codeword of C_1(2,9) were a two-line difference, then s ∈ {16, 25} would be excluded. Proof:
  v = P1* − P2* gives s = 2q + x_m − qε_2 and s = 3q + x_m − qε_1, which forces s = 18 + x_m ∈ {19, 22} (cf. the
  corrected Theorem-27 case 1).
- Literature on whether the weight-2q codewords of C_1(2,9) are exactly two-line differences:
  - The gap ]q+1, 2q[ at q = p² (so at q = 9) is Lavrauw–Storme–Van de Voorde, arXiv:1201.3290, Theorem 4 / Remark 1
    (review E3; an earlier draft attributed it to Chouinard's thesis, which treats q = p prime). It says nothing about
    weight exactly 2q. Chouinard's weight-2p classification and LSV Remark 2 (weight-2q words of C ∩ C⊥) are for q
    prime only.
  - arXiv:2309.00490 needs q ≥ 32. SW 4.2 needs q > 17.
  - Sharpening (review row 6): Σ_{L∋X} v_L ≡ 1 − s (mod 3), so for s ≡ 1 (mod 3), which covers s = 16 and 25, v lies
    in the hull C ∩ C⊥ of the dual plane. LSV Thm 5 gives minimum weight 2q for C ∩ C⊥ and LSV Lemma 4 gives
    C ∩ C⊥ = ⟨ℓ1 − ℓ2⟩. So s = 16, 25 correspond to minimum-weight words of the hull, and the open question became
    "classify the minimum-weight words of C ∩ C⊥ for ternary PG(2,9)".
  - That question is answered in deepen.md: by exhaustive computation (two methods, reproduced by the reviewer, not
    certified) every weight-18 word is ±(ℓ1 − ℓ2), and C has no words of weight 11–17 or 20–22. This excludes 16, 17,
    24 and 25.

## 2. q = 27 and the types (parts b, c)

**2.1 Data.**
- `sa_check.py`: S_A(q) = graph(x³) ∪ graph(x³/ν) ∪ {(0,1,0)}. Over q = 9, 27, 81: loads {1,2,3,4}, sizes 2q and
  2q+1 (with (1,0,0)).
- Exact classification at q = 9, 27: the centres are (0,0,1)A, (0,1,0)A, (1,0,0)B (tAAB), and after adding (1,0,0)
  all three are A (tAAA).
- No other q = 27 (1..4)-set is known. Sampling by local search was not done, so (b) is **not** answered beyond S_A.

**2.2 Cyclic ansatz for tBBB.**
- In the q = 9 tBBB witness the side points are the same 3-set {1, 1+ω, −(1+ω)} on all three sides (ω² = ω + 1).
- With invariance under (x:y:z) ↦ (y:z:x) imposed, `types27.py` finds a tBBB set at q = 9 in < 0.1 s. Its centres,
  verified by pencil decomposition, are all B (`data/types_tBBB_cyclic.jsonl`).
- At q = 27 it returns UNKNOWN in 180 s.
- Lemma (SOLID): any order-3 monomial collineation cyclically permuting the centres is conjugate, by the diagonal
  torus, to the pure cycle times a scalar. So within this symmetry class the ansatz loses no generality up to
  torus conjugation.

**2.3 Automorphisms of the q = 9 witnesses (DATA, `stab9.py`, lower bounds for |Aut ∩ PΓL(3,9)|).** tAAB 8,
tAAA 16, tABB 1, tBBB 3, cAAA 18, cAAB 6, cABB 6, cBBB1 18, cBBB4 6. The tABB/tBBB class is the least symmetric.
This is consistent with it being a small-q accident, but that is only HEURISTIC.

**Remark 3.2 (SOLID, but weak): two-graph ansätze for the collinear types.** Let q = 3^h, let f, g be additive
(F_3-linear) maps, and let T = graph f ∪ (graph g + (a, b)) be a disjoint union with |T| = 2q.
- Without a shift, the two graphs share the origin, so |T| ≤ 2q − 1. The collinear types need |T| = 2q exactly
  (deepen §3), so this case is impossible.
- With a shift, a non-vertical direction m behaves as follows:
  - both f − m and g − m bijective: every line gets 2 (a centre direction);
  - exactly one kernel of order 3: counts {1, 4};
  - both kernels of order 3, with Im(f − m) = Im(g − m) = H and the shift coset outside H: affine counts 3, 3, 0 on
    the three cosets (a σ direction). This class is admissible only when the direction point at infinity is in S,
    which turns the counts into 4, 4, 1 (review E6);
  - any other kernel pattern gives a count of 6 or ≥ 9, which is excluded.
- So a shifted two-graph collinear set exists iff f, g admit exactly two common "bijective" slopes plus the vertical,
  |σ| ∈ {1, 4} slopes of the third kind, and the second kind for all remaining slopes.
- This is a finite linear-algebra condition on (f, g). It was **not** searched here.
- (A first draft of this memo claimed a nonexistence lemma for this ansatz; it overlooked the shift and is withdrawn.)

**Size spectrum for h ≥ 4 (SOLID mod SW 4.3; unchanged from wave 42 + the review's general proof for S_A):**
2q, 2q+1 ∈ spectrum ⊆ {2q, …, 2q+5}; 2q+2 ∈ ⟺ 2q+3 ∈; 2q+5 ∈ ⟺ tBBB exists. Not decided here.

## 3. What Theorem C3 uses from characteristic 3 (part d of the goal)

Walk through the proof of C3 (wave 42 memo §3, deepen §1):

| step | statement | characteristic used? |
|---|---|---|
| χ1 | the load function g(x) = 1 − x mod p vanishes on the dominant loads 1 and 4 | **yes: 4 ≡ 1 (mod p) ⟺ p = 3** |
| χ2 | v = 𝟙 − Σ_{P∈S} P* lies in the p-ary code of the dual lines | **yes: needs p \| q** (𝟙 = Σ_{X∈ℓ0} X* needs q+1 ≡ 1) |
| χ3 | weight F < (⌊√q⌋+1)(q+1−⌊√q⌋) ⇒ v is a combination of ⌈F/(q+1)⌉ pencils | **yes: SW Thm 4.3 needs q = p^h, h ≥ 3, q > 27** (for q prime, Thm 4.8 has the Ex. 4.7 exceptions) |
| – | F = (6q + 5u − 4 − u²)/2 | no (moments) |
| χ4 | support sizes of ≤ 3 pencils (triangle support 3q − 3 + #{sides with λi = λj}, cancellations λ1 + λ2 ≡ 0, Σλ ≡ 0), u ∈ [0, 5] | **yes: F_3-coefficient arithmetic** (\|F_3^*\| = 2; review E1) |
| χ4 | A/B centres (λ = 1 vs 2), residue decoding of loads, the 9-row type table | **yes: F_3-coefficient arithmetic** (review E1) |
| – | pencil-counting identities | no |

So the main characteristic-3 phenomenon is χ1: modulo 3, a (1..4)-set "looks like" a set of type 1 mod 3 except on
O(q) lines. The decoding of the codeword back into a type table (χ4) also uses F_3 arithmetic throughout.

**Proposition 3.1 (SOLID).** Let S be a (1..C)-set of PG(2,q), q = p^h, with p ≥ C (so the loads 1..C are pairwise
incongruent mod p), and s = |S| ≥ 3(q+1)/2. Then for every j ∈ F_p the vector w_j = A·1_S − j𝟙 (mod p) is a codeword
of the p-ary dual-line code (by χ2 when p | q; at q = p trivially), and

  wt(w_j) = #{L : x_L ≠ j} ≥ N·Var/(C−1)²,  where Var = (sq/N)(1 − s/N) ≥ 1 for p ≥ 5,

so wt(w_j) ≥ N/(C−1)².

*Proof.*
- Since loads lie in [1, C], (x_L − j)² ≤ (C−1)² whenever x_L ≠ j. Hence
  #{x_L ≠ j} ≥ Σ_L (x_L − j)²/(C−1)² ≥ N·Var(x)/(C−1)².
- With μ = s(q+1)/N, Var = μ − μ² + s(s−1)/N. Using (q+1)² − N = q, this simplifies to Var = (sq/N)(1 − s/N).
- For 3(q+1)/2 ≤ s ≤ N/2 this is ≥ 1 once q ≥ 5 (at s = 3(q+1)/2: (3q(q+1)/2N)(1 − 3(q+1)/2N) ≥ 1.28 at q = 11).
- Sizes s > N/2 (review E4): Var is symmetric under s ↔ N − s. For C ≤ q the complement of S is also a blocking set
  containing no line, so Blokhuis gives N − s ≥ 3(p+1)/2. Hence Var ≥ 1 on the whole feasible range.
- The hypothesis s ≥ 3(q+1)/2 is Blokhuis' bound for blocking sets containing no line, valid at primes. A (1..C)-set
  with C < q + 1 contains no line. For general q replace it by the Bruen bound q + √q + 1 and adjust the constant.
- Wave-42 Prop 4 (distance ≳ q/2 lines) is a special case for p ∤ 3q in a different metric. ∎

Numbers (`scripts/variance_bound.py`, `data/variance_bound.txt`, exact minimum over s and j): for C = 4 the weight is
≥ 0.19N, i.e. 25 at p = 11, 730 at p = 61 and 18360 at p = 307. Against SW 4.2's (√p/2)(p+1) the ratios are 1.2, 3.0
and 6.8. It grows like 0.37√p. For C = 8 the ratio exceeds 1 from p ≈ 300. Caveat (review E4): `variance_bound.py`
scans s up to Cq + 1, which includes infeasible sizes; the rows p = 5, C = 5, s = 26 and p = 7, C = 6, s = 43 violate
s(q+1) ≤ CN and are artefacts. The C = 4 headline is unaffected.

**Explicit prime hypothesis (the missing analogue of χ1).**
- H_χ(p, C): for some (1..C)-set S of PG(2,p) and some load function g: {1..C} → F_p that is the restriction of a
  nonconstant affine map, #{L : g(x_L) ≠ 0} ≤ c·p^{3/2}.
- By Prop 3.1, H_χ fails for every S once p ≥ max(C, p0(C, c)) (p0(4) = 11 against the SW 4.2 constant; p0(8) ≈ 300).
- Non-affine g (e.g. [x = 1] + 4[x = 3]) do not give codewords (wave-42 Prop 1: only constant + γ1 n1 + γ3 n3 mod p
  are controlled), and the n1 (mod p) version is H_p, refuted on data in wave 42.
- So a NO proof cannot follow C3's mechanism "A·1_S − j𝟙 small" at primes. Scope (review row 15): Prop 3.1 does not
  cover other codewords, e.g. A·(c ∘ 1_S) with non-constant weights or A·1_S − A·1_T for an auxiliary T. The mechanism
  as used needs two of the occurring loads to be congruent mod the characteristic, i.e. C ≥ p + 1, which is
  incompatible with an absolute C as p → ∞. (HEURISTIC
  extension: the natural characteristic-p analogue of C3 is a theorem about (1..p+1)-sets of PG(2,p^h), h ≥ 3, where
  χ1–χ3 all hold; for p ≥ 5 its weight is not fixed by the moments.)

Novelty (review E5): Prop 3.1 is an elementary second-moment bound on N − max_j t_j, the quantitative form of wave-42
Prop 1 / BARRIERS rows 35 and 121; the prime-side part is a partial repeat, not a new obstruction. Lemma 1.2 and Remark
3.2 were not found in the repo or the literature read.

## 4. Files

- `scripts/plane.py`: own GF(3^h) (Conway polynomials) and PG(2,q).
- `scripts/sat9.py`: CNF (totalisers, Lemma 1.1 global/local constraints, Lemma 1.2 normal form, optional t3 cube),
  CaDiCaL with DRAT, drat-trim, SHA-256 of CNF and proof. Environment: CADICAL, DRATTRIM, LOCAL, T3. Usage:
  `python3 sat9.py OUTDIR TIMEOUT s…`. OUTDIR must be outside the repo (scratch).
- `scripts/cpsat9.py`: the same model in CP-SAT (pre-check, uncertified).
- `scripts/types27.py`: type-imposed CP-SAT (tBBB, cyclic ansatz) and an exact pencil-decomposition classifier.
- `scripts/sa_check.py`: S_A and S_A + B at q = 9, 27, 81 with classification.
- `scripts/stab9.py`: collineation counts of the wave-42 q = 9 witnesses (imports the wave-42 `pg.py` read-only,
  because the witness coordinates use its GF(9) encoding).
- `scripts/variance_bound.py`: Prop 3.1 numbers.
- `data/`: sat9_runs.txt, cpsat9_precheck.txt, sa_check.txt, types_tBBB_cyclic.jsonl, stab9.txt, variance_bound.txt.

Solvers: CaDiCaL 3.1.0 and drat-trim compiled from source into a scratch directory outside the repo. No proof file
is kept, since no run finished UNSAT.

## 5. Untried variants

- A cutting-planes certificate (VeriPB) for q = 9, s = 16, matching what CP-SAT does. Then the same for 17, 24, 25
  with longer runs.
- Classify the weight-18 and weight-22 codewords of the ternary C_1(2,9) (this decides 16 and 25 conceptually via
  §1). **Done in deepen.md** (exhaustive computation, not certified).
- At q = 27: local-search sampling of (1..4)-sets started from S_A perturbations; tBBB with a cyclic symmetry plus a
  Frobenius twist.
- Search the shifted two-additive-graph condition of Remark 3.2 at q = 27 and 81 (a finite search over pairs of
  F_3-linear maps), or use Rédei-polynomial constraints from Σ_T (b − ma)^{q−1} = −κ_m.

## TRIED_LOG entry draft

### W47-C3-deepen — characteristic-3 theorem C3: q = 9 exact sizes, q = 27 types, constructions, char-3 ingredients
- **Wave / dir:** wave 47, `2026-12-13_wave47_c3_deepen/` (memo.md; scripts/plane.py, sat9.py, cpsat9.py,
  types27.py, sa_check.py, stab9.py, variance_bound.py; data/)
- **Direction:** characteristic-3 structure (side result) + identification of the char-3 input for the prime case
- **Method & exact parameters:**
  - Moment-fixed global counts F = t2 + t3, K = t3 + 3t4 and per-point identities as implied constraints.
  - Normal form: a point on three 4-secants (proved for 16 ≤ s ≤ 25 at q = 9).
  - CaDiCaL 3.1.0 + DRAT on q = 9, s = 16 (300 s, 240 s, 7 t3-cubes × 25 s).
  - CP-SAT, 1 worker: s = 16 (22 s), 17/24/25 (90 s each).
  - Exact pencil classification of S_A(9, 27) and S_A + B.
  - tBBB with the cyclic centre symmetry at q = 9 and q = 27 (180 s).
  - Collineation counts of the 9 q = 9 type witnesses.
  - Variance bound for the load codeword at primes.
  - About 43 CPU-min.
- **Outcome:**
  - DATA: q = 9, s = 16 INFEASIBLE by CP-SAT (uncertified). No DRAT certificate: all CaDiCaL runs UNKNOWN, and even
    the SAT controls s = 18, 21 are not found in 60 s. s = 17, 24, 25 UNKNOWN. s = 21 exists (cAAB witness
    re-verified).
  - DATA: q = 27 only S_A (tAAB) and S_A + B (tAAA) are known; the tBBB cyclic ansatz is instant at q = 9 and
    UNKNOWN at q = 27. Local-search sampling not done.
  - SOLID (weak): an unshifted union of two additive graphs is never a collinear type. The shifted union is reduced to
    an explicit condition on (f, g), not searched. The h ≥ 4 spectrum stays {2q, 2q+1} ⊆ … ⊆ [2q, 2q+5].
  - SOLID: the characteristic-dependent inputs of C3 are χ1 (4 ≡ 1 mod 3: the defect codeword has weight
    F = O(q)), χ2 (p | q: codeword), χ3 (SW 4.3, h ≥ 3 and q > 27) and χ4 (F_3-coefficient arithmetic in the type
    table). The draft claim "only χ1–χ3 use characteristic 3" is FALSE (review E1).
  - SOLID but elementary (Prop 3.1): at any p ≥ C, the load codeword A·1_S − j𝟙 of a (1..C)-set has weight
    ≥ N·(sq/N)(1 − s/N)/(C−1)² ≥ N/(C−1)² = Θ(p²). So H_χ fails for p ≥ max(C, p0(C, c)) (one-directional).
  - Partial repeat of W42 Prop 1 / BARRIERS rows 35 and 121 for the prime-side part; Lemma 1.2 and Remark 3.2 not found
    in the repo or the literature read.
  - ROUTE TO PROOF: no.
- **Why it stopped:** C3's mechanism is the congruence 4 ≡ 1 (mod 3). At primes p ≥ C the second moment forces the
  load codeword to weight Θ(p²), so no codeword-stability theorem applies. The q = 9 certificates need a
  cutting-planes proof system or a finer cube split, beyond budget.
- **Untried variants:** VeriPB certificate for q = 9 s = 16; classify the weight-18/22 codewords of ternary C_1(2,9)
  (done in deepen.md);
  q = 27 local-search sampling; the shifted two-graph search for the collinear types; the characteristic-p analogue for
  (1..p+1)-sets of PG(2,p^h).
