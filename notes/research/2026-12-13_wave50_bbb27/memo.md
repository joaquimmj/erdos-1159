# Wave 50 (lens `bbb27`): the triangle ABB/BBB classes of Theorem C3 at q = 27, and the (1..4)-spectrum of PG(2,27)

Status: research memo, reviewed (review.md); GO as a characteristic-3 side result, NO-GO as a route: every (1..4)-set of PG(2,27) has 54 ≤ |S| ≤ 59 (53, 60 excluded; SOLID mod Szőnyi–Weiner Thm 3.6), no tBBB/tABB with an automorphism group of order divisible by 9 (CERTIFIED, DRAT + independent CP-SAT); ⟨ρ⟩, ⟨φ⟩, ⟨ρφ⟩, ⟨τ⟩ UNKNOWN; nothing transfers to primes. Review edits R1–R5 applied. Wave 50 was stopped during deepen (STATUS_STOPPED.md); this lead had no deepen files.
Date 2026-12-13, branch dev.

Inputs read:
- wave 42 `2026-12-13_wave42_szonyi_weiner_defect/` (memo, deepen, both reviews);
- wave 47 `2026-12-13_wave47_c3_deepen/` (memo, deepen, both reviews);
- wave 48 `2026-12-13_wave48_char3_q27/` (memo, to avoid duplication: it treats V\*/B0 sets, not the C3 types);
- TRIED_LOG entries W42-szonyi-weiner-defect, W47-C3-deepen, W48-char3-q27, and the BARRIERS_INDEX rows on C3.
- Literature: Szőnyi–Weiner arXiv:1901.09649 (full text, Sections 2–4, read for this memo), and the abstracts of
  Lavrauw–Storme–Van de Voorde arXiv:1201.3290 and Adriaensen arXiv:2309.00490.

Labels:
- **SOLID**: proved here, or a cited theorem applied inside hypotheses verified here.
- **CERTIFIED**: SAT verdict UNSAT with a DRAT proof checked by drat-trim, confirmed by a second solver and by an
  independent CP-SAT model.
- **DATA**: computation, not certified.
- **HEURISTIC**, **REFUTED**.

Novelty is only ever "not found in the repo / literature read".

Compute: see §6. The machine was shared with other jobs, so every process here got 40–70 % of a core. CPU times
are the solvers' own process times.

## 0. Summary

1. **Theorem C3 holds at q = 27 as well (SOLID mod SW Thm 3.6, hypotheses verified at q = 27; §1).**
   - Szőnyi–Weiner's Thm 4.3 excludes q = 27 only because of one pigeonhole step (Property 3.5) in the proof of
     their Thm 1.2.
   - At q = 27 that step can be checked directly: it holds for every defect count δ ≤ 97.
   - The C3 defect codeword has weight F ≤ 3q + 1 = 82. So the conclusion "c is a combination of exactly
     ⌈w/(q+1)⌉ lines" holds for it, and the whole C3 type table applies at q = 27.
   - **Corollary (SOLID mod SW 3.6).** Every (1..4)-set of PG(2,27) has 54 ≤ |S| ≤ 59.
     - This sharpens Theorem 27 of wave 42 (53 ≤ |S| ≤ 60).
     - s = 53 and s = 60 have F = 76. That is not a support size of exactly ⌈76/28⌉ = 3 lines, which are
       {3q−2, 3q, 3q+1} = {79, 81, 82}.
     - So here the "F(s) must be a weight" principle does exclude two sizes. It needs the exact-line-count
       conclusion, not the weight alone: a weight-76 codeword is not excluded by any result read.
   - The spectrum is then {54, 55} ∪ {56, 57 iff the collinear chain exists} ∪ {58 iff tBBB, the chain or cBBB4
     exists} ∪ {59 iff tBBB exists}.
   - The pure weight test cannot decide 54–59: F = 79, 81, 82, 82, 81, 79 are all 3-line supports.
2. **Symmetry reduction for tBBB at q = 27 (SOLID, §2).**
   - Every automorphism of a tBBB set fixes the centre triangle.
   - No nontrivial torus element is an automorphism (orbits of size 2 or 13 against |T| = 49).
   - Hence a tBBB set with a nontrivial automorphism is invariant under a conjugate of at least one of
     τ (transposition), ρ (cyclic), φ (Frobenius) or ρφ (order-6 stabilisers contain conjugates of two of them).
   - Each subgroup of order 9 of the triangle stabiliser is conjugate to ⟨ρ, φ⟩ (Sylow).
3. **Frobenius-plus-cyclic ansatz ⟨ρ, φ⟩: no tBBB at q = 27 (CERTIFIED, §3).**
   - kissat 4.0.4 and CaDiCaL 3.1.0 each return UNSAT in 0.4 s; both DRAT proofs are VERIFIED by drat-trim.
   - The same holds without the redundant |T| constraint (kissat UNSAT, DRAT VERIFIED).
   - An independent CP-SAT model (one variable per point, symmetry as equalities, wave-47 field code) returns
     INFEASIBLE.
   - Positive controls at q = 9: SAT in every encoding, and the decoded sets are tBBB by both checkers.
   - By the Sylow remark this covers **every** tBBB set of PG(2,27) whose automorphism group has order divisible by 9.
4. **Cyclic ansatz ⟨ρ⟩ and the other prime-order classes (DATA, §3): undecided.**
   - ⟨ρ⟩: kissat 1872 CPU-s (5.41 M conflicts) and CaDiCaL 1869 CPU-s (2.78 M conflicts), both UNKNOWN.
     An earlier interrupted kissat run (673 s) was also UNKNOWN.
   - ⟨φ⟩: kissat ≈ 1190 CPU-s, UNKNOWN.
   - ⟨ρφ⟩ and ⟨τ⟩: kissat 181 s and 179 s, UNKNOWN.
   - No witness was found. The ⟨ρ⟩ model has 252 orbit variables, against 92 for ⟨ρ, φ⟩, and is far harder: the
     order-9 ansatz dies in 0.4 s, the order-3 ansatz survives 31 minutes in both solvers.
   - tABB ⟺ tBBB (add or remove an A-centre, W42), so every statement here covers both triangle classes.
5. **q = 9 calibration (SOLID by exhaustive enumeration, two-way checked; §4).**
   - PG(2,9) has exactly 3 tBBB configurations on a fixed triangle up to the triangle stabiliser (|M| = 768).
   - Their stabilisers have orders 6, 2 and 3: all are symmetric.
   - So at q = 9 the symmetric ansätze lose nothing.
6. **Local-search sampling at q = 27 (DATA, §5): uninformative beyond S_A.**
   - 74 runs at sizes 54–59. The only (1..4)-sets found are S_A(27) (s = 54, tAAB) and S_A + B-centre
     (s = 55, tAAA), both from perturbed S_A starts.
   - The same code finds tBBB/tABB easily at q = 9.
   - At q = 27, random starts fall into a trivial attractor: a full line in S plus scattered points, with exactly
     one violated line (load 28). This happens in 13 of the 15 random runs of batch 2 (12 with a full line, 1 with a
     load-26 line; of the other two, one has 4 violated lines and one 43), so the "v = 1" near-misses of batch 1 are,
     very probably, this artefact.
   - Perturbed S_A starts at s ≥ 56 stall at S_A plus extra points, with 7–27 overloaded lines (load 5–6).
   - No near-miss has a nearly-three-pencil defect except S_A-type (AAA/AAB) ones. Local search samples nothing near
     tBBB.
7. **q = 81 lift: not attempted**, since no q = 27 witness was found.

**ROUTE TO PROOF: no** — everything here is characteristic 3: the codeword step uses 4 ≡ 1 mod 3 and 3 | q
(W47 χ1–χ4).
- The q = 27 results narrow a finite char-3 question: the spectrum lies in 54–59, and tBBB/tABB is certified
  impossible under the order-9 symmetry.
- The single question left at q = 27 (do tBBB, the chain or cBBB4 exist?) stays open. The order-3 ansätze are
  UNKNOWN after 30 min.
- Nothing here bears on primes, where the load codeword has weight Θ(p²) (W47 Prop 3.1).

## 1. Theorem C3 at q = 27, and the spectrum (SOLID mod SW Thm 3.6)

**What SW actually need.** In arXiv:1901.09649:
- Thm 4.3 (q > 27, h > 2) is the dual of Thm 1.2.
- The proof of Thm 1.2 is "Thm 3.6 + Property 3.5".
- Thm 3.6 needs only 17 < q, δ < (⌊√q⌋+1)(q+1−⌊√q⌋) (= 138 at q = 27) and Property 3.5.
- Property 3.5: through every point with more than q/2 non-k lines, more than 2δ/(q+1) + 5 of those lines have
  the same multiplicity residue r.
- SW verify Property 3.5 by pigeonhole: a point with > q/2 non-k lines has at least q − 1 − δ/(q+1) of them
  (Lemma 2.5), spread over p − 1 residues. They need q > 27 only to make that pigeonhole bound beat
  2δ/(q+1) + 5 for **every** δ up to 138.

**Lemma 1.1 (SOLID).** At q = 27, p = 3, Property 3.5 holds for every multiset with δ ≤ 97 non-k lines.

*Proof.*
- Lemma 2.5 of SW (hypotheses 17 < q and δ < 138; its discriminant condition 4δ/(q+1)² ≤ 4/5 holds for
  δ ≤ 156) says that a point carries at most min(δ/28 + 2, 6) or at least max(28 − δ/28 − 2, 22) non-k lines.
- For δ ≤ 97 a point with more than 13.5 non-k lines therefore carries n ≥ ⌈max(26 − δ/28, 22)⌉ ≥ 23 of them.
- The multiplicities of these lines lie in the p − 1 = 2 residues ≠ k, so some residue occurs ⌈n/2⌉ ≥ 12 times.
- Also 12 > 2δ/28 + 5 for δ ≤ 97: at δ = 97 the right side is 11.93.
- `scripts/sw27_check.py` checks every δ exactly in rational arithmetic; the first failure is at δ = 98. ∎

(`sw27_check.py` uses the over-inclusive range 78–82 for 3-line supports; this is conservative for the exclusion, and
the exact set {79, 81, 82} is derived in the text.)

**Corollary 1.2 (SOLID mod SW Thm 3.6).** Let c be a codeword of the ternary line code C_1(2,27) with
w(c) ≤ 97. Then c is a linear combination of exactly ⌈w(c)/28⌉ distinct lines. The derivation is word for word
SW's proof of Thm 4.3 from Thm 3.6.

**Theorem 1.3 (SOLID mod SW Thm 3.6).** Theorem C3 (wave 42 deepen §1: u ∈ [0, 5], v = Σ λ_j P_j\*, the 9-row
type table) holds for q = 27.
- In C3 the only input that needs h ≥ 4 is SW Thm 4.3, applied to the defect codeword v of weight
  F = (158 + 5u − u²)/2 ≤ 82.
- Corollary 1.2 replaces it for every F ≤ 97.
- The rest of the proof is characteristic-3 counting and F_3 arithmetic, unchanged.

Consequently, every (1..4)-set of PG(2,27) has **54 ≤ |S| ≤ 59** and is of one of the types tAAA, tAAB, tABB,
tBBB, cAAA, cAAB, cABB, cBBB1, cBBB4.

- The exclusion of 53 and 60 is the weight principle in its sharp form. F(53) = F(60) = 76, and ⌈76/28⌉ = 3.
  The supports of exactly three distinct lines are 3q − 2 = 79 and 3q = 81 (triangle with λ ∈ {1, 2}), and
  3q = 81 and 3q + 1 = 82 (concurrent). The lines must be distinct with nonzero coefficients; 76 is none of these
  (`data/sw27_check.txt`, which lists every u in the moment window).
- The two extreme moment values F = 2q = 54 (s = 49, 64) were already excluded by wave 42 (pencil count
  s = 2q + x_m ∈ {55, 58}).

**Answer to the lens question "does the PG(2,9) method give the full spectrum at q = 27?"** Partly.
- The weight principle plus the exact line count (Cor. 1.2) removes 53 and 60.
- It cannot remove 54–59, since F = 79, 81, 82, 82, 81, 79 are all realised by three lines.
- The hull refinement of the q = 9 argument (s ≡ 1 mod 3 puts v in C ∩ C⊥) applies to s = 55, 58. It gives nothing
  new there: the triangle/concurrent combinations with Σλ ≡ 0 are themselves hull words.
- So at q = 27 the spectrum question is exactly the existence question for the three classes:
  - spectrum(27) = {54, 55} ∪ {56, 57 : chain} ∪ {58 : tBBB or chain or cBBB4} ∪ {59 : tBBB},
  - with 54 (S_A) and 55 (S_A + B-centre) realised (wave 47 `sa_check`).
- Literature status (as read): SW Thm 4.3 excludes q = 27 in its statement. Adriaensen arXiv:2309.00490 needs
  q ≥ 32. No result excluding weight 76 at q = 27 was found in the literature read (the abstract of LSV
  arXiv:1201.3290 states no gap result; the earlier remark about it is withdrawn). A q = 27 statement of Cor. 1.2 type was not found in the repo or
  the literature read. It is a routine check of SW's argument and may well be known to specialists.

## 2. Symmetries of a tBBB set (SOLID)

Notation: centres X = (1,0,0), Y = (0,1,0), Z = (0,0,1); torus 𝒯 = {(x,y,1) : xy ≠ 0}; T = S ∩ 𝒯; side sets
σ_YZ, σ_XZ, σ_XY of size k = 3 each (wave-42 Lemma 3.2). So |T| = 2(q−1) − 3 = 49 and |S| = 58.

**Lemma 2.1.** Every collineation g with g(S) = S permutes {X, Y, Z}.

*Proof.* g preserves the loads, hence v = (1 − x_L) mod 3 = 2X\* + 2Y\* + 2Z\*. The support of v is the union of
the three pencils (the sides have v = 1). A non-centre point lies on at most 3 support lines, while a centre lies
on q + 1 = 28. ∎

**Lemma 2.2.** Let M = Stab_{PΓL(3,27)}{X, Y, Z} = 𝒯_0 ⋊ (S_3 × Gal), where 𝒯_0 ≅ (F_27^\*)² is the diagonal
group. Then |M| = 676 · 6 · 3 = 2³ · 3² · 13². Moreover:
- (a) No nontrivial element of 𝒯_0 stabilises a tBBB set S. Indeed diag(a, b, 1) ≠ 1 acts on 𝒯 without fixed
  points, so it would split T into orbits of size dividing its order (a divisor of 26, > 1). But |T| = 49 is
  divisible by neither 2 nor 13.
- (b) Every involution of M outside 𝒯_0 is M-conjugate to τ: (x:y:z) ↦ (y:x:z), or to its ρ-conjugates.
  - Gal has odd order, so such an involution is τ·t with t = diag(a, a⁻¹, 1).
  - Conjugating by diag(c, d, 1) replaces a by ac/d.
- (c) The Sylow 3-subgroup of M has order 9, and ⟨ρ, φ⟩ is one (ρ: (x:y:z) ↦ (y:z:x), φ the coordinatewise
  Frobenius; they commute). So:
  - every subgroup of order 9 is conjugate to ⟨ρ, φ⟩;
  - every subgroup of order 3 is conjugate to ⟨ρ⟩, ⟨φ⟩, ⟨ρφ⟩ or ⟨ρ²φ⟩;
  - τ conjugates ρφ to ρ²φ (τρτ = ρ², τφτ = φ).
- (d) The Sylow 13-subgroup of the normal subgroup 𝒯_0 has order 13² = the full 13-part of |M|, so every element
  of order 13 lies in 𝒯_0. An automorphism of order divisible by 13 has a power of order 13, which (a) excludes.

**Corollary 2.3.** If a tBBB set of PG(2,27) has a nontrivial automorphism, then it is M-conjugate to a set
invariant under one of ⟨τ⟩, ⟨ρ⟩, ⟨φ⟩, ⟨ρφ⟩. If its automorphism group has order divisible by 9, it is conjugate to a
⟨ρ, φ⟩-invariant set. (The W47 lemma "cyclic centre symmetry is torus-conjugate to the pure cycle" is the special
case ⟨ρ⟩.)

## 3. Symmetric SAT ansätze for tBBB at q = 27

**Encoding** (`scripts/gen_tbbb.py`, field `scripts/gf.py`, modulus x³ = x + 1).
- One Boolean per orbit of the imposed group on the 754 non-centre points. The centres are outside S.
- Each line orbit gets one cardinality constraint (sequential counter, both directions):
  - load 2 on a line through exactly one centre;
  - load 3 on a side;
  - load ∈ {1, 4} on every other line.
- Redundant constraint (wave-42 Lemma 3.2): |T| = 49. The `+nored` variant drops it.
- This is exactly the tBBB row of the C3 table: v = 2X\* + 2Y\* + 2Z\* forces these loads, and conversely.
- tABB needs no separate run: tABB ⟺ tBBB by adding or removing an A-centre (wave 42 deepen, §2). So "tABB exists at
  q = 27" ⟺ "tBBB exists at q = 27", and every statement below holds for both classes.

**Checkers.**
- Checker 1: `scripts/decode.py` (gf.py loads, C3 decomposition in `classify_ls.py`).
- Checker 2: `scripts/check2.py`, which does not import gf.py. It re-implements F_{3^h} as polynomial arithmetic,
  enumerates all lines as normalised coefficient triples and decomposes v independently.
- Third model for the decisive case: `scripts/cpsat_tbbb.py`, CP-SAT, one variable per point, symmetry as equalities,
  no redundant constraint. It uses the wave-47 field code (`plane.py`), so it has its own coordinates.

**Results** (solvers kissat 4.0.4, CaDiCaL 3.1.0, drat-trim; CP-SAT 9.15, 1 worker; all at nice 19 on a shared
machine).

| ansatz | orbit vars | solver, CPU | result |
|---|---|---|---|
| ⟨ρ, φ⟩ (order 9) | 92 | kissat 0.41 s; CaDiCaL < 1 s | **UNSAT, both DRAT proofs VERIFIED** (drat-trim 0.53 s / 0.49 s) |
| ⟨ρ, φ⟩ without the \|T\| constraint | 92 | kissat 0.07 s | UNSAT, DRAT VERIFIED |
| ⟨ρ, φ⟩, CP-SAT model | 1 per point | 0.1 s | INFEASIBLE |
| ⟨ρ⟩ (cyclic centre) | 252 | kissat 1872 s (5.41 M conflicts); CaDiCaL 1869 s (2.78 M conflicts) | UNKNOWN |
| ⟨φ⟩ (Frobenius) | 258 | kissat ≈ 1190 s | UNKNOWN |
| ⟨ρφ⟩ | 260 | kissat 181 s | UNKNOWN |
| ⟨τ⟩ (transposition) | 391 | kissat 179 s | UNKNOWN |

Full log: `data/sat_runs.txt`. CNFs and proofs are kept out of the repo; they can be regenerated with
`python3 scripts/gen_tbbb.py 3 GROUP out.cnf`.

**Theorem 3.1 (CERTIFIED).** No tBBB set and no tABB set of PG(2,27) is invariant under a subgroup of order 9 of the
stabiliser of its centre triangle. Equivalently (Cor. 2.3), every tBBB/tABB set of PG(2,27), if one exists, has
an automorphism group of order 1, 2, 3 or 6, with 3-part at most 3.
- For tABB: v is again a combination of the three pencils of the triangle with nonzero coefficients. Its support
  is the union of the three pencils, so the proof of Lemma 2.1 applies verbatim and automorphisms fix the triangle.
- The A-centre is the unique centre lying in S, so every automorphism of S fixes it. Hence
  Aut(S) ≤ Aut(S \ {A}), and S \ {A} is tBBB (W42). An order-9 group on a tABB set would give one on a tBBB set.

**What the ⟨ρ⟩ runs mean.** UNKNOWN after 31 CPU-minutes per solver, on a 252-variable symmetric core. This is a
DATA-level non-result, neither evidence for nor against existence (see §4.1 on why no heuristic prior is usable).
- The order-9 model has only 92 orbit variables, and Remark 3.2 already fixes its PG(2,3)-part.
- ρ adds a single fixed point (1:1:1) and a fixed line x + y + z = 0, which is all the structure it contributes.

**Remark 3.2 (SOLID, elementary).** Suppose a tBBB set S is φ-invariant, where φ is the Frobenius of F_27/F_3.
- Then S ∩ PG(2,3) consists exactly of the four torus points (±1, ±1, 1).
  - Each side of the triangle has 2 non-centre F_3-points and load 3 ≡ 0, so it has none of them in S (the rest of
    S on the side comes in φ-orbits of size 3).
  - A line y = ±x through Z has 3 non-centre F_3-points (one on the side, two in the torus) and load 2. With the side
    point excluded, both torus points are in S.
  - Lines through X and Y are handled in the same way.
- The 4 F_3-lines through no centre then carry exactly one point of S ∩ PG(2,3), consistent with load ≡ 1.
- So the φ-ansatz is not refuted by the subplane alone.
- ρ-invariance: ρ is unipotent (one Jordan block in characteristic 3). It fixes only (1:1:1) and the line
  x + y + z = 0, and 58 ≡ 1 mod 3 forces (1:1:1) ∈ S. No contradiction arises at this level either.
- Neither remark decides its ansatz; the SAT runs were needed.

## 4. q = 9 calibration (SOLID by exhaustive enumeration, two-way checked)

- `scripts/enum9.py` enumerates every tBBB set of PG(2,9) on the fixed triangle in torus normal form (CaDiCaL
  blocking-clause enumeration: 108 normal-form solutions). It then closes them under M = 𝒯_0 ⋊ (S_3 × Gal),
  |M| = 64 · 6 · 2 = 768.
  - Result: **768 tBBB sets on a fixed triangle, in 3 M-orbits, with stabilisers of order 6, 2 and 3**
    (`data/enum9.txt`).
- `scripts/enum9_classes.py` (new cross-check) counts, among the 768 sets, those invariant under each generator
  (`data/enum9_classes.txt`):
  - τ: 0; ρ: 6; φ: 8; ρφ: 2; the torus involution diag(−1, 1, 1): 0.
  - This agrees with the stabiliser orders: the order-2 stabilisers are Frobenius-type, since at q = 9 φ is an
    involution and there is no τ-type involution.
- SAT positive controls at q = 9: the ρ, φ, ⟨ρ, φ⟩, ρφ and free (+nf) models are SAT, and every decoded set is a
  (1..4)-set of type tBBB under both checkers. The τ model is UNSAT, consistent with the count 0 above.
- So at q = 9 every tBBB set has a nontrivial stabiliser, and every one is reached by some prime-order ansatz.
  The analogous statement at q = 27 is the open point.
- **The random first-moment model is useless here (HEURISTIC, computed by hand in §4.1).** At q = 9 it predicts
  about 2^{−83} tBBB sets on a fixed triangle, against the true 768. The char-3 correlations (all loads ≡ 1 mod 3
  off the pencils) are invisible to it. So the q = 27 UNSAT results must not be read against a random-model
  expectation; no prediction for q = 27 is offered.

### 4.1 The first-moment estimate

- Fix the triangle. A tBBB set is a choice of 3 side points per side and T ⊂ 𝒯, |T| = 2q − 5, such that:
  - each of the 3(q − 1) non-side lines through a centre has prescribed load (2 minus the side indicator);
  - each of the (q − 1)² lines through no centre has load ∈ {1, 4}.
- Model the (q − 1)² loads as independent Poisson variables with mean
  μ = ((2q − 5)(q − 2) + 9(q − 1))/(q − 1)².
  - q = 9: μ = 2.55, and P(load ∈ {1, 4}) = 0.336.
  - q = 27: μ = 2.16, and P(load ∈ {1, 4}) = 0.353.
- log2 E ≈ log2 C((q−1)², 2q − 5) + 3 log2 C(q − 1, 3) − (pencil-line constraints, ≈ 1.9 bits each)
  − (q − 1)² log2(1/P).
  - q = 9: 46.6 + 17.4 − 46 − 101 ≈ −83.
  - q = 27: 254 + 34 − 148 − 1015 ≈ −875.
- The q = 9 value is wrong by a factor ≥ 2^92, so the model carries no information at q = 27.

## 5. Local-search sampling of (1..4)-sets at q = 27 (DATA)

**Tool.** `scripts/ls27.c`, with the variant `scripts/ls27b.c`, which also prints the final set of a failed run.
- Fixed size s; swap moves guided by a random violated line; Metropolis at T = 0.6; breakout weights.
- Starts are either uniformly random, or S_A(27) with 4–15 points removed and then random points added up to s.
- Each solution is classified by checker 1 (`classify_ls.py`) and re-checked by checker 2.
- Near-misses are analysed by `scripts/near27.py`: the bad-line loads, and the distance from v to the best
  combination of ≤ 3 pencils.

**Calibration at q = 9.** The same code finds 20 (1..4)-sets: four each of sizes 18 (tAAB), 19 (tAAA),
20 (dual unital, type "none"), 22 (tBBB) and 23 (tABB). Every one was checked by checker 2. Size 21 (cAAB) was not
reached (`data/ls9_classified.jsonl`). So at q = 9 local search finds tBBB/tABB easily from random starts.

**q = 27, batch 1** (`data/ls27_batch1_summary.txt`): 44 runs, sizes 54–59, alternating random and perturbed-S_A
starts, 1.5·10⁶ steps each.
- Solutions: S_A-perturbed at 54 (4/4) and 55 (4/4), all of type tAAB / tAAA (checked by both checkers;
  `data/ls27_classified.jsonl`, 4 distinct sets).
- Everything else ends with violated lines:
  - random starts: almost always exactly one violated line;
  - S_A starts at s ≥ 56: 7, 14, 19–20 or 24–26 violated lines, except two S_A-perturbed runs that end with v = 1
    (s = 57 and s = 59), very probably the same full-line artefact.

**q = 27, batch 2** (`scripts/ls27b.c`, `data/ls27b_summary.json`, `data/near27.jsonl`): 30 runs, sizes 56–59 and
54, random and S_A starts, final sets analysed by `near27.py`.
- Random starts: in 13 of 15 runs there is a unique violated line (of the other two, one has 4 violated lines with
  loads 0, 0, 5, 26, and one has 43). In 12 of the 13 the final set **contains that full line**; in one case the line
  has load 26.
  - This is a trivial attractor. A line ℓ ⊂ S meets every other line once, so the other s − 28 ≈ 30 points need only
    avoid putting 4 points on a line. The penalty max(0, x − 4) = 24 on ℓ is too weak to leave it.
  - So the "one violated line" near-misses of batch 1 are artefacts of the cost function, not near-tBBB sets.
- S_A starts:
  - s = 54: all 3 runs return S_A (tAAB).
  - s = 56: 7 lines of load 5, and v is at Hamming distance 28 from an AAA three-pencil word (an S_A + B-type
    neighbour).
  - s = 57, 58, 59: 13, 18–20, 25–27 lines of load 5 or 6. No three-pencil structure (distance = weight of v); these
    are S_A plus extra points.
- **Conclusion (DATA):** local search at q = 27 does not sample the tBBB/tABB/chain/cBBB4 region at all. Its failure
  is not evidence of non-existence. A fixed-structure search (the SAT models of §3) is the only informative tool
  used here.
- An improved cost (penalising loads ≥ 5 superlinearly, or forbidding full lines) is the obvious next variant; it
  was not run.

## 6. Compute

This session, all at nice 19 with at most 2 solver processes at a time:
- ⟨ρ⟩ kissat + CaDiCaL: 2 × 31 CPU-min.
- ⟨φ⟩ kissat ≈ 20 CPU-min.
- ⟨ρφ⟩ and ⟨τ⟩: 3 CPU-min each.
- Local search: about 18 CPU-min.
- Checks, enumeration and CP-SAT: under 3 CPU-min.

Total about 110 CPU-min over about 85 wall-minutes. An earlier interrupted session spent about 35 more CPU-min
(the ⟨ρ⟩ 673 s run, local-search batch 1, q = 9 enumeration).

This exceeds the 60 CPU-minute default of the wave brief. The lens asked for ≥ 30 min per solver on the ⟨ρ⟩ ansatz,
which alone is 62 CPU-min. Proof files (up to 630 MB) were deleted after the UNKNOWN verdicts.

## 7. q = 81 lift

Not attempted: no q = 27 tBBB, tABB, chain or cBBB4 set was found. The symmetric ansatz ⟨ρ, φ⟩, which is the natural
candidate for a Frobenius-compatible lift, is certified empty at q = 27.

## 8. Assessment and what remains

- **Settled at q = 27 (SOLID mod SW Thm 3.6, hypotheses checked):**
  - Theorem C3 holds.
  - The (1..4)-spectrum lies in {54, …, 59}.
  - 54 and 55 are realised.
- **Settled (CERTIFIED):** no tBBB/tABB set has a symmetry group of order 9 on its triangle.
- **Open:**
  - tBBB/tABB with an automorphism of order 2 or 3 (⟨τ⟩, ⟨ρ⟩, ⟨φ⟩, ⟨ρφ⟩ all UNKNOWN), and asymmetric tBBB.
  - The collinear chain (sizes 56, 57) and cBBB4 (58) were not attacked in this wave.
  - Hence 56–59 are all undecided.
- **Spectrum method:** the "F(s) is a code weight" principle at q = 27 removes exactly 53 and 60, and only through the
  exact-line-count form (Cor. 1.2). The weights alone (weight-gap results) do not decide anything in 54–59.
- **Not done:**
  - a cube-and-conquer split of the ⟨ρ⟩ model (e.g. on the 9 side variables: by Lemma 2.2(b)-type normalisation
    there are few side patterns up to the residual torus action);
  - LRAT certificates for the 0.4 s UNSAT (DRAT suffices);
  - the chain/cBBB4 ansätze;
  - a better local-search cost;
  - the q = 81 lift.

## 9. TRIED_LOG entry draft

### W50-BBB27 — Triangle ABB/BBB classes of Theorem C3 at q = 27: symmetric SAT ansätze, local search, and the q = 27 spectrum via SW Thm 3.6
- **Wave / dir:** wave 50, `2026-12-13_wave50_bbb27/` (memo.md; scripts/gf.py, gen_tbbb.py, decode.py, check2.py, cpsat_tbbb.py, enum9.py, enum9_classes.py, classify_ls.py, ls27.c, ls27b.c, near27.py, sa27.py, sw27_check.py, watch_cpu.sh; data/)
- **Direction:** characteristic-3 side result (finite window of Theorem C3 at q = 27); continues W42-szonyi-weiner-defect and W47-C3-deepen.
- **Method & exact parameters:**
  - SW arXiv:1901.09649 Property 3.5 checked at q = 27 by exact pigeonhole (holds for δ ≤ 97), giving the Thm 4.3 conclusion for codewords of weight ≤ 97, hence C3 at q = 27.
  - Symmetry reduction of tBBB (Aut fixes the triangle; no torus element; classes τ, ρ, φ, ρφ; Sylow-3 = ⟨ρ, φ⟩).
  - Orbit-compressed CNF (sequential counters), kissat 4.0.4 / CaDiCaL 3.1.0 + drat-trim, CP-SAT cross-model; ⟨ρ⟩ 31 CPU-min per solver, ⟨φ⟩ ≈ 20 min, ⟨ρφ⟩ and ⟨τ⟩ 3 min.
  - q = 9 exhaustive enumeration (768 tBBB sets per triangle, 3 orbits) with invariance counts.
  - Local search (breakout + Metropolis, 74 runs at q = 27, sizes 54–59) with near-miss analysis.
  - About 110 CPU-min (plus about 35 in an interrupted earlier session).
- **Outcome:**
  - SOLID mod SW Thm 3.6: C3 holds at q = 27, and every (1..4)-set of PG(2,27) has 54 ≤ |S| ≤ 59. 53 and 60 are excluded because F = 76 is not a support size of exactly 3 lines. The weight principle alone cannot touch 54–59, where F ∈ {79, 81, 82} are 3-line supports.
  - CERTIFIED (two solvers, DRAT verified, plus CP-SAT): no ⟨ρ, φ⟩-invariant tBBB at q = 27; hence no tBBB/tABB set with automorphism group of order divisible by 9.
  - DATA: ⟨ρ⟩ UNKNOWN after 1872 s (kissat) and 1869 s (CaDiCaL); ⟨φ⟩, ⟨ρφ⟩, ⟨τ⟩ UNKNOWN.
  - q = 9: 768 tBBB sets on a triangle, all with nontrivial stabiliser (6, 2, 3); invariant counts τ 0, ρ 6, φ 8, ρφ 2; the τ ansatz is UNSAT at q = 9.
  - Local search at q = 27 finds only S_A and S_A + B. Random starts collapse to a "full line + points" attractor (batch 2: 13 of 15 with one violated line, 12 of them a full line of load 28), so the near-misses are cost-function artefacts. Uninformative.
  - The random first-moment model is off by ≥ 2^92 at q = 9, so no prior is available.
  - Novelty: the q = 27 instance of SW 4.3 and the 54–59 window not found in the repo / literature read; may be routine for specialists.
  - ROUTE TO PROOF: no.
- **Why it stopped:** the order-3 ansätze (252–391 orbit variables) are beyond 30 CPU-min of CDCL. Local search is trapped by trivial attractors. Everything is characteristic 3 (4 ≡ 1 mod 3), with no transfer to primes.
- **Untried variants:**
  - cube-and-conquer on the side points for ⟨ρ⟩ / ⟨φ⟩;
  - ansätze for the collinear chain and cBBB4 at q = 27;
  - local search with superlinear overload penalty or full lines forbidden;
  - the q = 81 lift (needs a q = 27 witness first).


