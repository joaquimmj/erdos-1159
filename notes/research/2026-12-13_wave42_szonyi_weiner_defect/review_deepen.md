# Adversarial review of deepen.md (W42-szonyi-weiner-defect, deepening)

Reviewer run: 2026-12-13, one core, nice 19, about 6 CPU-minutes. I wrote my own code for this review: a polynomial-basis GF(p^r), its own PG(2,q) incidence, an F_3 rank routine, a pencil-decomposition search, the S_A builder, the n1 statistics and a CP-SAT model. It lives in the session scratchpad and is not in the repo. I re-read SW arXiv:1901.09649v1 (Thms 4.2, 4.3, Ex. 4.6/4.7, Thm 4.8) from the PDF. The only file I touched is this one. Nothing was committed.

## Verdict table

| # | Claim (deepen.md) | Label | Verdict |
|---|---|---|---|
| 1 | R1–R8 applied (§1) | – | **CONFIRMED.** The 9-row table, the per-set k = 0 counts (674 / 109), the "≤ 3 pencils" wording, the citations and the hygiene note are all present |
| 2 | R2 exception list by factorisation | SOLID | **CONFIRMED.** Re-derived with my own algebra. F = q+1: ab = 4·3^h with consecutive a, b gives only (3,4), so q = 3. F = 2q+1: (2,3), so q = 3. F = 2q: a(a+3) = 2·3^h gives a ∈ {3,6}, so q ∈ {9,27} (s = 16, 25 / 49, 64). F = 0: 8·3^{h−1}+1 is a square only for h ≤ 2 |
| 3 | §2.1 symmetry breaking (no (1..3)-set for q ≥ 5; t4 ≥ 11/12/21/35/41; a point on two 4-secants; the stabiliser (ax, by, cx+dy+z) is 2-transitive on each L_i − P) | SOLID | **CONFIRMED.** The discriminant −3q²+12q+4 and t3 + 3t4 = s(s−1)/2 − 10s + 91 were both re-derived, and every t4 value matches. Checked that the stabiliser acts on L1 − P as t ↦ (t+c)/a, which is AGL(1,q), and that the five unit clauses in deepen_sat9.py match the stated normal form |
| 4 | q = 9: all 9 type rows realised; size 21 exists (cAAB) | DATA | **CONFIRMED independently.** All 10 q = 9 witnesses in data/deepen_types.jsonl (9 types plus the cBBB1+inv set) have loads in [1,4] and the stated size. A brute-force pencil decomposition gives exactly the claimed centres, λ, A/B status, side loads and x_m. Examples: tABB sides {3,4,4}; cAAB s = 21 with x_m = 3 and F = 28 |
| 5 | q = 9 sizes 16, 24, 25 undecided; no DRAT certificate; s = 17 not run | DATA | **CONFIRMED as stated** (an honest negative). My own CP-SAT with the same symmetry breaking gave UNKNOWN at 80 s for s = 16; the 24 and 25 results are in the addendum |
| 6 | Lemma 3.1: adding or removing a centre gives tAAA⟺tAAB, tABB⟺tBBB, and the collinear chain | SOLID | **CONFIRMED** by re-derivation. Load bookkeeping: non-side lines through a B-centre go 2→3, sides / m go +1, and nothing exceeds 4 in the listed moves. The nested q = 9 witnesses agree. **Editorial:** the list of moves is printed twice in a row in §3 |
| 7 | Lemma 3.2: triangle sides all carry k ∈ {0,3} | SOLID | **CONFIRMED.** From row/column/through-Z counts, \|T\| = 2(q−1) − \|σ_·\| for all three sides. Matches the sizes 18/19 (k = 0) and 22/23 (k = 3, \|T\| = 13) |
| 8 | Collinear types: T = S − m has 2q points, centre-direction lines 2, other lines {1,4} or {0,3}; \|σ\| ∈ {1,4} | SOLID / remark | **CONFIRMED** (follows from the table: \|σ\| = x_m − #A). The "power-sum identity \|σ\| ≡ 1 mod 3" was not re-derived. It is not needed |
| 9 | S_A(q) ∪ {(1,0,0)} is a (1..4)-set of size 2q+1 for **every** q = 3^h | SOLID | **CONFIRMED**, and the argument is now complete for every h. deepen cites only memo.md plus data at q = 9, 27, 81, so the "every h" step needs the general proof that S_A(q) is a (1..4)-set. Here it is. x ↦ x³ − mx is F_3-linear with kernel of size 1 or 3, and size 3 iff m is a nonzero square. Exactly one of m and m/ν is a square for m ≠ 0, so a non-vertical line meets the two graphs in 1 + {0,3} points (3 through the origin). Vertical lines get 2 or 3, z = 0 gets 1, and y = b gets 2 (1 for b = 0). Adding (1,0,0) raises y = b to 3 (y = 0 to 2) and z = 0 to 2. Independent load counts: q = 9: 19 points, loads {1,2,3,4}; q = 27: 55; q = 81: 163, max load 4. **Please add this proof to deepen.md** |
| 10 | Conditional spectrum for h ≥ 4; 2q+2 is a size ⟺ 2q+3 is | SOLID mod SW 4.3 | **CONFIRMED.** u = 2 occurs only in cABB and u = 3 only in cAAB, which are in the same chain |
| 11 | **Theorem 27**: every (1..4)-set of PG(2,27) has 53 ≤ \|S\| ≤ 60 | SOLID mod SW 4.2 | **CONFIRMED, with one slip to fix** (below). See the step check after this table |
| 12 | v_φ ∉ C_1 (rank 217→218 at q = 27, 37→38 at q = 9) | DATA/SOLID | **CONFIRMED independently, and strengthened.** deepen tested one φ. I tested **every** nonzero F_3-functional: all 8 at q = 9 and all 26 at q = 27. Each v_φ has weight 2q and point sums ≡ 0, and each raises the rank by 1. Sanity check: an explicit pencil combination does not raise the rank. This also removes any dependence on the homothety-orbit step |
| 13 | Realised at q = 27: 54 and 55; open: 53, 56–60 | DATA | **CONFIRMED** (54 and 55 from item 9). 56–59 are the C3-type values (F ∈ {79, 81, 82}) and 53, 60 have F = 76 > 72.75, as stated |
| 14 | memo.md's q = 27 list replaced | – | **CONFIRMED.** Thm 4.3 needs 27 < q strictly (PDF p. 11), so the old list was not rigorous |
| 15 | q = 27 type runs UNKNOWN (100 s; 5 × 25 s with invariance) | DATA | **ACCEPTED** as reported (jsonl status lines present). Note that the q = 9 invariance run with a = 3 is INFEASIBLE, which deepen does not mention |
| 16 | H_p lower bound δ ≥ δ_0 − c(p+1) | SOLID | **CONFIRMED.** Points off the c lines number ≥ N − c(p+1), and at most max-class of them have n1 ≡ κ |
| 17 | H_p table (11 witnesses) | DATA | **REPRODUCED exactly** with my own prime-plane code. δ_0/N = .649, .368, .667, .746, .756, .696, .687, .701, .782, .782, .814. (δ_0 − 3(p+1))/p = 1.86 … 47.46. Lines needed = 4.6 … 49.7. Random controls (10 per p, other seed) agree with deepen's ranges |
| 18 | "H_p is KILLED" | SOLID + DATA | **CONFIRMED as a data-level kill, overstated as SOLID.** The witnesses refute H_p for every p ≤ 61 with any ε(p) ≤ 0.6p and c ≤ 3, which is far outside any useful constant regime. But H_p is an asymptotic statement about (1..C)-sets. Finite witnesses cannot refute it formally, and it would hold vacuously if such sets stop existing for large p, which is exactly the NO question. Relabel it "DATA (refuted on all known witnesses, no structure at any tested p)" |
| 19 | Witnesses "at random level", "mildly below random" | DATA/HEURISTIC | **CONFIRMED with a wording fix.** §0 says the witness range is "0.65–0.81". That omits p = 11 (0.368), which §0 itself quotes two lines earlier as "0.37–0.81". §0 says "below random at p = 11–41", while §5 and the summary say "p = 23–41". p = 13 is also below random (0.667 vs 0.72–0.78). The random controls are unconstrained subsets, not (1..C)-sets, so the comparison is only heuristic |
| 20 | ROUTE TO PROOF: no | – | **AGREED** |

### Theorem 27, step by step

- **Moment identity.** F = (−s(s−1) + 4s(q+1) − 4(q²+q+1))/2 = (6q + 5u − u² − 4)/2, which is 79 + (5u − u²)/2 at q = 27. Re-derived.
- **Threshold.** SW Thm 4.2 has hypotheses only 17 < q and w < (√q/2)(q+1) = 72.75 (PDF p. 11). F ≤ 72 ⟺ (u−7)(u+2) ≥ 0. Confirmed.
- **Point sums.** Each point sum is ≡ 1 − s. Confirmed.
- **Case 1 (triangle).** The map g: F* → Z/3 is a homomorphism, and 3 ∤ 26, so g = 0. The residual vector is supported on the sides with weight ≤ 3 < q+1, so it is 0 by Assmus–Key (Result 4.5(1)). The support values are {0, 28, 54, 55, 79, 81}. In the range u ≤ −2 or u ≥ 7 only 54 (u ∈ {−5, 10}) can occur; I checked the discriminants 433, 217 and the u-values myself. Confirmed.
- **Case 1 slip (REQUIRED FIX).** deepen writes s = 3q + x_m − (q+1)ε_1 ∈ {2q, 2q+3, 3q+1, 3q+4}.
  - The correct pencil count is Σ_{L∋P}|L∩S| = s + q·[P∈S], so s = 3q + x_m − qε_1.
  - Counting at P2 as well gives 2q + x_m = s + qε_2, which forces ε_1 = 1, ε_2 = 0 and s = 2q + x_m ∈ {55, 58}.
  - The conclusion ("never 49 or 64") is unaffected.
- **Case 2 (collinear).** φ is additive; I re-derived this with x = 0 and y = x. The step "φ = 0 gives an exact pencil combination" adds the support values {28, 54, 55, 81, 82} (u ∈ {1, 2, 3, 4}, or 54 handled as in case 1). The point-sum argument μ = 0 holds: the sum is 0 at affine points, and at centres it is Σ_b φ(b) = 0 plus μ. v_φ ∉ C_1 holds for all φ (item 12). Confirmed.
- **Window ends.** u = −10 and u = 15 give F = 4, so they are inside the window; F < 0 for u = −11 and u = 16. F = 0 has no integer root at q = 27. Confirmed.

Net: Theorem 27 is correct mod SW Thm 4.2, which is a cited theorem applied within its stated hypotheses. Novelty: I did not search beyond the repo, and the claim is suitably hedged.

## Attempts to refute (all failed)

- **A φ inside the code.** Tried all 26 functionals at q = 27 and all 8 at q = 9. None is in the code.
- **A q = 9 witness of the wrong type.** None. Every decomposition matches its label, and the only candidate centres found were the claimed ones.
- **S_A(q) failing at some h.** No. I gave a general proof for every h and checked q = 81 numerically.
- **H_p numbers inflated by an encoding error.** No. A different field implementation and plane indexing gave identical δ_0.
- **The q = 9 symmetry breaking excluding solutions.** No. The stabiliser and the transitivity were re-derived. The extra "exactly 4" on L1 and L2 is justified because P lies on two 4-secants and the lines can be named L1, L2.

## REQUIRED edits

- **E1 (§4, case 1).** Replace s = 3q + x_m − (q+1)ε_1 ∈ {2q, 2q+3, 3q+1, 3q+4} with s = 3q + x_m − qε_1. Together with the count at P2 this gives s = 2q + x_m ∈ {55, 58}. The conclusion is unchanged.
- **E2 (§3 constructions / §0 item 2).** Add the general-h proof that S_A(q) is a (1..4)-set (item 9). Without it, the claim "for every q = 3^h" rests on data at h ≤ 4.
- **E3 (§3 Lemma 3.1).** Delete the duplicated list of moves.
- **E4 (§0 item 6, §5, lead summary).** Make the ranges consistent: witnesses δ_0/N 0.37–0.81, or 0.65–0.81 excluding p = 11; "below random" at p = 11, 13, 23–41. Relabel the KILL as DATA-level, not SOLID. It refutes H_p at every tested p, not asymptotically, and H_p is vacuous if (1..C)-sets stop existing. Say that the random controls are unconstrained subsets.
- **E5 (§4 / item 12).** Record that membership was tested for all nonzero φ (8 and 26), or keep the homothety argument and say only one φ was tested. I ran the full check, so this can be cited.
- **E6 (§3 table / data).** Mention the INFEASIBLE q = 9 run with a = 3 in the invariance runs, for completeness.

## Optional

- **The weight of v_φ.** v_φ has weight exactly 2q and point sums 0. It is a weight-2q vector with constant point sums that is not a codeword: a clean characteristic-3 contrast with Ex. 4.6/4.7, worth one sentence.
- **Sizes 53 and 60 at q = 27.** These have F = 76. Ruling them out would need a non-pencil codeword analysis at weight 76 ≈ 2.7(q+1), beyond SW Thm 4.2. The natural next step is the hull C ∩ C^⊥ at s ≡ 1 mod 3, as deepen §7 suggests for q = 9.

## GO / NO-GO

- **GO** to log the deepening, after E1–E6, as a characteristic-3 structure result:
  - the type equivalences;
  - S_A(q) + centre at every h;
  - Theorem 27, solid mod SW Thm 4.2;
  - the q = 9 type witnesses, including s = 21;
  - a data-level kill of H_p.
- **NO-GO** as a route to proof. Every solid item uses 3 | q (point sums ≡ 1 − s), 3 ∤ q − 1, or v_φ ∉ C_1. At primes the Ex. 4.7 analogue is in the code, so case 2 does not close. The prime transcription H_p fails on every known witness by Θ(p) lines, at random level.

SURVIVES AS ROUTE TO PROOF: no — all verified results (Theorem 27, type equivalences, S_A+centre) are characteristic-3 consequences of SW Thm 4.2/4.3 that need 3 | q and v_φ ∉ C_1; the prime-side hypothesis H_p is refuted on all 11 witnesses (reproduced independently) at random-set level, so the missing step is still "bounded loads ⇒ structure" at primes.

## Addendum: reviewer CP-SAT at q = 9

I ran my own model: 91 Booleans, per-line 1 ≤ load ≤ 4, |S| = s, deepen's §2.1 normal form, one worker, 80 s. It returned UNKNOWN for s = 16, 24 and 25. Sizes 16, 17, 24 and 25 at q = 9 therefore stay undecided, which is consistent with deepen.
