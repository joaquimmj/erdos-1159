# Adversarial review: W47-C3-deepen (`2026-12-13_wave47_c3_deepen/`)

Reviewer date 2026-12-13. Read: memo.md, all scripts, all data, the wave-42 memo/deepen/reviews (read-only),
BARRIERS_INDEX rows 35, 40, 121, TRIED_LOG W42 entries. Literature: arXiv:1201.3290 (Lavrauw–Storme–Van de Voorde,
full text), the 1201.3297 abstract. Own code (scratch, outside the repo): an independent GF(3^h)/PG(2,q) implementation,
an independent CP-SAT model for q = 9, s = 16, independent witness and S_A checks, and a Prop 3.1 check on repo
prime witnesses. About 12 CPU-min, 1 core, nice 19. No repo file other than this review was written. Nothing was
committed.

## Per-claim verdicts

| # | Claim (label) | Verdict |
|---|---|---|
| 1 | Lemma 1.1: F = t2+t3, K = t3+3t4 fixed by the moments, plus per-point identity (SOLID) | **CONFIRMED.** I re-derived both polynomials. The numbers (18,51), (22,57), (28,91), (22,127), (18,141) were recomputed by hand. The tBBB witness gives t = (·, 24, 3, 33), so F = 27 and K = 102 as predicted. |
| 2 | Lemma 1.2: for 16 ≤ s ≤ 25, some P ∈ S lies on three 4-secants; normal form (SOLID) | **CONFIRMED.** t4 ≥ ⌈(K−F)/3⌉ ≥ 11 for every s in 16..25 (checked s = 16..25 one by one), so 4t4 > 2s. The stabiliser computation is correct: on y = 0 it acts as u ↦ (u+c)/a, which is sharply 2-transitive; then d acts as a translation on x = 0 and preserves x = y. The memo writes the y = 0 action in other coordinates (at/(ct+1)); that is equivalent. |
| 3 | q = 9, s = 16: CP-SAT INFEASIBLE in 22 s (DATA, uncertified) | **REPRODUCED independently.** My own field, plane and model (normal form + the implied F/K constraints) give INFEASIBLE in 18.6 s. The s = 18 control is OPTIMAL in 5.3 s. Without the F/K constraints the result is UNKNOWN at 150 s, consistent with the memo. Still uncertified; the label is correct. |
| 4 | CaDiCaL/DRAT runs all UNKNOWN; CNF hashes recorded; no proof files (DATA) | Accepted as reported; I did not re-run. Hygiene is fine: CNF and DRAT files go to an OUTDIR outside the repo, and no stray files are in the lead dir. |
| 5 | 17, 24, 25 UNKNOWN; 21 exists (DATA) | Accepted. |
| 6 | Codeword reduction: if all weight-18 words of ternary C_1(2,9) are two-line differences, then s ∉ {16, 25} (SOLID reduction) | **CONFIRMED as a reduction.** **Literature attribution is wrong (required edit E3).** The gap ]q+1, 2q[ at q = p² is Lavrauw–Storme–Van de Voorde, arXiv:1201.3290, Theorem 4 (via Remark 1). It is not Chouinard's thesis, which treats q = p prime. Chouinard (Thm 1(2) as quoted there) classifies weight 2p only for p prime. LSV Remark 2 classifies the weight-2q words of C ∩ C⊥ only for q prime. So weight 2q at q = 9 is indeed not settled by what was read. **Sharper observation the memo missed:** Σ_{L∋X} v_L ≡ 1 − s (mod 3). So for s ≡ 1 (mod 3), which covers s = 16 and 25, v lies in C ∩ C⊥ of the dual plane. LSV Theorem 5 gives minimum weight 2q for C ∩ C⊥ and Lemma 4 gives C ∩ C⊥ = ⟨H1 − H2⟩. So s = 16, 25 are exactly minimum-weight words of C ∩ C⊥, and only the classification of those at q = 9 is missing. This narrows the open question and should be stated. |
| 7 | S_A(27) is tAAB and S_A(27) + B is tAAA (DATA) | **REPRODUCED independently** (my own GF(27) with x³ = x + 1 and my own nonsquare). The line-type counts match the table: AAB has side loads AA 2 and AB 1, single-centre lines 3/3/2, all other lines 1 or 4. AAA has all sides 2. The same holds at q = 9. |
| 8 | Cyclic tBBB at q = 9 found; UNKNOWN at q = 27 (DATA) | **REPRODUCED.** The jsonl set has s = 22 and loads 1..4. All three centres are outside S. Single-centre lines have load 2 (24 lines), sides load 3 (3 lines), the rest load 1 or 4. The lemma on conjugating monomial order-3 maps is correct and slightly stronger than stated: 3 ∤ q − 1, so every scalar is a cube and the scalar factor can always be removed. It is restricted to linear maps, which is fine. |
| 9 | Collineation counts as lower bounds; "ABB/BBB may be a small-q accident" (HEURISTIC) | Accepted as HEURISTIC. Not re-run. The reading is weak: counts of 1 and 3 versus 6–18 at a single q say nothing about h ≥ 4. Keep the label. |
| 10 | Remark 3.2 (SOLID, weak) | **CONFIRMED as a sketch.** The unshifted case is trivial (two graphs share (0,0)). In the shifted case, the "{0,3}" class gives affine counts 3, 3, 0 on the three cosets. It is admissible only because the direction point is in S (giving 4, 4, 1). Please say so explicitly. As written, "counts {0,3}" reads as if 0-lines were allowed. The withdrawal of the earlier draft is properly recorded. |
| 11 | h ≥ 4 spectrum {2q,2q+1} ⊆ … ⊆ [2q,2q+5], 2q+2 ⟺ 2q+3 (SOLID mod SW 4.3) | Inherited from wave 42 (review_deepen row 10 confirmed). Nothing new. |
| 12 | "Only three steps depend on the characteristic; support-size arithmetic and the type table hold in any characteristic" (SOLID) | **REFUTED as stated (required edit E1).** The wave-42 proof of C3 (memo §3) uses F_3 arithmetic beyond χ1–χ3. (i) The triangle support "3q − 3 + #{sides with λi = λj}, which is 3 or 1" uses \|F_3^*\| = 2 (pigeonhole on two nonzero scalars). It also uses that λi + λj vanishes exactly when λi ≠ λj. (ii) "2q if λ1 + λ2 ≡ 0" and "3q if Σλ ≡ 0" are mod-3 cancellations. (iii) Part (c) decodes loads from residues (v = 1 ⟺ x = 3, v = 2 ⟺ x = 2), fixes side loads "mod 3 by λi + λj", and splits the centres into A (λ = 1) and B (λ = 2). All of these are characteristic-3 facts. Only the pencil-counting identities (s = ε + (q−1)(x−ε) + …) and the moment formula for F are characteristic-free. Either fold these steps into χ1/χ2 as "the coefficient field is F_3" (a fourth item χ4) or drop the claim "everything else holds in any characteristic". |
| 13 | Prop 3.1: wt(A·1_S − j𝟙) ≥ N·Var/(C−1)² ≥ N/(C−1)² (SOLID) | **TRUE, with a proof gap and an overstatement of its content.** (a) The key inequality, the variance formula Var = (sq/N)(1 − s/N) (re-derived) and the handling of j outside 1..C are correct. On the repo witnesses, q7_cap4 has N − max t_j = 34 ≥ 9.0 and q11_cap4 has 49 ≥ 21.6. (b) **Gap:** the proof treats only 3(q+1)/2 ≤ s ≤ N/2 and never shows s ≤ N/2. For C close to p, s can a priori exceed N/2. The fix is that Var is symmetric under s ↔ N − s, and for C ≤ q the complement of S is also a blocking set containing no line. So Blokhuis gives N − s ≥ 3(p+1)/2, and Var ≥ 1 holds on the whole feasible range (E4). (c) **Content:** wt(w_j) is just N − t_j. Prop 3.1 says only that no single load value occupies more than a 1 − 1/(C−1)² fraction of the lines. The codeword wrapper adds nothing. It is an elementary second-moment remark and a quantitative form of the already-indexed barriers (BARRIERS row 121: "M_e is k mod p for free only when p = 3", δ_min data; row 35: mod-p code arguments see nothing beyond C = 2). It is not a new obstruction. The novelty wording must be toned down (E5). (d) `variance_bound.py` scans s up to Cq + 1, which includes infeasible sizes: Σx_L = s(q+1) ≤ CN fails at p = 5, C = 5, s = 26 and at p = 7, C = 6, s = 43. Those table rows are artefacts. This does not affect the C = 4 headline. |
| 14 | "H_χ is false for every set at every prime p ≥ C" (§0.4) / "H_χ is equivalent to C ≥ p + 1 by Prop 3.1" (SOLID) | **OVERSTATED (required edit E2).** H_χ carries an unspecified constant c. Prop 3.1 refutes it only for p ≥ p0(C, c). The memo's own table shows the bound below the SW 4.2 threshold at p = 5 and p = 7 for C = 4, and below 1 for C = 8 up to p ≈ 300. "Equivalent" is wrong: Prop 3.1 gives only ¬H_χ for p ≥ max(C, p0). Nothing shows that C ≥ p + 1 implies H_χ. The lead summary's "fails at every prime" must become "fails for every prime p ≥ max(C, p0(C)), p0(4) = 11 against the SW 4.2 constant". |
| 15 | "C3's mechanism cannot be followed at primes" (SOLID/HEURISTIC) | **ACCEPTED, but only for the mechanism "A·1_S − j𝟙 small".** Prop 3.1 does not cover other codewords such as A·(c ∘ 1_S) with non-constant weights, or A·1_S − A·1_T for an auxiliary T. State the scope. This conclusion repeats wave 42 (row 121, Prop 1) in quantitative form. |
| 16 | χ3 wording in the lead summary ("needs h ≥ 3") | Minor: SW Thm 4.3 needs h > 2 **and** q > 27, so at p = 3 it needs h ≥ 4. The memo table has this right; the summary does not. The summary also writes Var = (sp/N)(…); it should be (sq/N). |

## Repeat check

- Prime-side part (Prop 3.1, H_χ, χ1): partial repeat of W42-szonyi-weiner-defect (Prop 1, δ_min data, BARRIERS
  row 121) and of the W26 mod-p code barrier (row 35). New content: a proved but elementary lower bound replacing the
  wave-42 δ data.
- q = 9 exact work: a continuation of the wave-42 untried variants, not a repeat. The independent s = 16 INFEASIBLE
  is the only new decision, and it is uncertified.
- q = 27 / constructions: essentially nothing new (two S_A sets, already in wave 42).

## REQUIRED edits

- **E1.** §0.4, §3 table and the TRIED_LOG draft: remove "support sizes / A/B centres / type table: no
  characteristic used". List the F_3-coefficient facts as an additional char-3 input, or merge them into χ1 with
  explicit wording: residue decoding of loads, \|F_3^*\| = 2 for the triangle support, λ ∈ {1, 2} ↔ A/B. Then
  "exactly three characteristic-dependent inputs" becomes "three main inputs plus F_3-coefficient arithmetic".
- **E2.** Replace "false for every (1..C)-set at every prime p ≥ C" and "equivalent to C ≥ p + 1" with "false for
  p ≥ max(C, p0(C, c))". The equivalence becomes a one-directional implication. Fix the lead summary ("every prime")
  to match.
- **E3.** Replace the Chouinard attribution for the ]q+1, 2q[ gap at q = 9 with Lavrauw–Storme–Van de Voorde
  arXiv:1201.3290, Theorem 4 / Remark 1. Add that Chouinard's weight-2p classification and LSV Remark 2 are for q
  prime only. Add the C ∩ C⊥ sharpening (verdict row 6): s ≡ 1 (mod 3) puts v in C ∩ C⊥, whose minimum weight is 2q
  (LSV Thm 5). The open question becomes "classify the minimum-weight words of C ∩ C⊥ for ternary PG(2,9)".
- **E4.** Prop 3.1 proof: add the complement/Blokhuis symmetry step, covering s > N/2. In `variance_bound.py`, cap
  s at min(⌊CN/(q+1)⌋, N − ⌈3(p+1)/2⌉), or flag the rows p = 5/C = 5 and p = 7/C = 6 as infeasible-s artefacts.
- **E5.** Novelty: call Prop 3.1 "an elementary second-moment bound on N − max_j t_j, the quantitative form of wave-42
  Prop 1 / BARRIERS rows 35 and 121". Drop "the useful result" framing, and label the prime-side part a partial
  repeat in the TRIED_LOG draft.
- **E6.** Remark 3.2: state that the {0,3} class requires the direction point in S (giving 1/4 lines).
- **E7.** Lead summary: fix "h ≥ 3" to "h ≥ 3 and q > 27 (so h ≥ 4 at p = 3)", and fix "sp/N" to "sq/N".

## Recommended (not required)

- Add the C ∩ C⊥ / per-point condition (no point on exactly one 2/3-secant when s ≡ 1 mod 3) explicitly to the CNF.
  The LOCAL=1 identities imply it, but a direct clause form may propagate better.
- A VeriPB cutting-planes certificate for s = 16 remains the right next step. My independent reproduction raises
  confidence in INFEASIBLE but is not a certificate.

## GO / NO-GO

**NO-GO as a route; GO for archiving after E1–E7.** The data claims (s = 16 CP-SAT INFEASIBLE, S_A types, cyclic
tBBB at q = 9) reproduce with independent code. Lemmas 1.1, 1.2 and Remark 3.2 hold. The headline SOLID claim about
"what C3 takes from characteristic 3" is partly refuted (E1). Prop 3.1 is true but elementary, has a fixable gap, and
is overstated (E2, E4, E5).

SURVIVES AS ROUTE TO PROOF: no — the prime-side content is an elementary variance remark that repeats the wave-42 /
W26 barriers, "only χ1–χ3 use characteristic 3" is false (the type table uses F_3 arithmetic), and the q = 9 decisions
remain uncertified.
