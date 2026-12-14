# Adversarial review: W46-prank-sg-invariant (p-rank of the 3-rich incidence matrix)

Reviewer run: about 40 CPU-min, 1 core, nice 19. The reviewer wrote its own code (own GF(q) arithmetic for
q = 9, 27, own PG(2,q) incidence, exact Gaussian elimination mod l without random compression, and a Gram-matrix
certificate for the prime witnesses). It is kept in the session scratchpad and not added to the repo. No
repo files were edited except this review. Nothing was committed. The directory is excluded through
`.git/info/exclude` (pattern `notes/research/2026-12-13_wave4*/`), so hygiene is clean. The modified
TRIED_LOG / BARRIERS_INDEX / PRIOR_ART in the working tree contain no W46 text (grep for "W46" and "prank" gives 0).

## Verdict summary

**NO-GO as a route to proof. The memo's negative conclusion stands.** All the data I re-derived
independently match the memo. The claim that this is untried in the repo is wrong, though. W31-entropy-slicerank
already computed rank invariants of 3-rich/collinear incidence restricted to S, over F_2, F_3, F_char and Q, on
prime witnesses, Baer, the unital and the q = 9/27 cap-4 sets, with the same outcome (full rank s on witnesses
and random controls; deficits only on subfield/3^r constructions). Its Prop SR4 (monotone separation) already
covers this invariant. Several counts and one interpretive "solid" claim (Prop 4) need correction. Prop 3 can be
sharpened to an exact statement.

## Per-claim verdicts

| Claim | Verdict | Notes |
|---|---|---|
| Data: rk_p(M_3) = rk_Q = \|S\|, free_3 = 0 on 446/446 prime witnesses | **CONFIRMED (repo outputs) / PARTLY RE-DERIVED** | `out/witnesses_*.json` gives 446 sets (425 small + 21 big), all lo = 1, C ∈ {4..8}, rank_p = rankQ = n, free = 0. Full-rank claims are certificates: random compression can only lower rank, and rk_l ≤ rk_Q. I reran it independently (own incidence code; Gram MᵀM mod p as a certificate, with my own random compression as fallback) on 428 of the 446 sets: all 427 sets with p ≤ 47 and the K8 p = 181 set (n = 722, rank_p = 722). All have rank_p = n, free = 0, lo = 1 and C < p, with 0 failures. The other K7/K8 sets (p = 59..193) were not rerun within the time budget, because int64 compression without BLAS is slow. The Gram matrix alone is *not* always full mod p: it is full for 377/427, and it has rank 126/129 at p = 47 and 721/722 at p = 181. So the Gram certificate is weaker than M. |
| §3.1 "Defects of M_3 at l < 50: 13 sets at l = 2, 5 at l = 3, 1 at l = 41" | **MISLABELED** | `summarize.py` counts these over all 429 "small" rows, which include the Baer, unital, q = 27 two-graph and KSzT sets. It reports 13 / **6** / 1, not 13 / 5 / 1. Over prime witnesses only: **10 at l = 2, 4 at l = 3, 1 at l = 41** (PG2_13_cap5_s22_1). |
| Prop 1 (Smith form; δ_l depends only on the abstract incidence structure) | **CORRECT, TAUTOLOGICAL** | It is true for any integer matrix. The sentence "not attached to the field" is misleading, because *which* lines are 3-rich is exactly the field geometry (Baer subplanes, the (x,x³) core). |
| Prop 2 (row weights ≡ 0 mod l ⇒ 1 ∈ ker) | **CORRECT; COUNT WRONG** | "243 of 420 W16 sets" is wrong: 243 is the count over all 428 small "top" rows (it includes q13/q17/q19_cap5). Over the 420 W16 sets, **241** have δ_5(M_5) > 0. Of these, 233 have rk_Q(M_5) = n, which is where the mechanism forces δ_5 ≥ 1. For the other 8, "explains" is too strong. |
| Prop 3 (Gram bound: δ_l = 0 unless l \| (r−1)(n+r−1)) | **CORRECT; CAN BE SHARPENED (suggested)** | Verified: MᵀM = 8I+J (KSzT, unital), 3I+J (Baer q = 9), 12I+J (core q = 27, r = 13), all independently. Sharper statement, by the same proof: ker M ⊆ ker MᵀM. If l ∤ r−1, then ker MᵀM ⊆ ⟨1⟩, so **δ_l = 1 iff every k-rich line has \|L∩S\| ≡ 0 (mod l), else 0**. This gives the KSzT δ_3 = 1 (all lines of size 3) and the unital δ_3 = 0 (3 ∤ 4) exactly; the memo's "Gram allows ≤1, actual 0" is then explained. This is the classical fact that for p ∤ r−λ the p-rank is v or v−1, with v−1 iff p \| k (Hamada; Assmus–Key). At l = p with C < p, it says δ_p > 0 needs p \| r−1, i.e. **r ∈ {1, p+1}** since r ≤ p+1. With non-constant r_P, the same argument gives δ_p ≤ 1 for any SG-free S unless some r_P ∈ {1, p+1}. |
| Prop 4 (pencil identity; "the plane over F_p adds nothing to ker M_3") | **IDENTITY CORRECT; CONCLUSION UNPROVED / OVERSTATED** | Σ_{L∋X} Rw(L) = W + p·w_X[X∈S] is correct but runs over *all* lines through X. It is an identity in w and gives no information on ker M_3. "Restricting to 3-rich lines gives back the pencil identity" is false as stated: the sum over 3-rich lines through X is not W. The memo's own data refute the spirit of "the plane adds nothing": the 3-deficiencies of the Baer subplane (δ_3 = 6) and of the (x,x³) core (δ_3 = 4 = the AG(3,3) STS 3-rank 23) come entirely from char-3 geometry. This must be relabelled as an observation (an identity), not a "solid" statement that the kernel is plane-blind. |
| Heuristic 5 (full rank generic) | **OK as heuristic** | The row/column counts are right: Θ(p²) 3-rich lines are forced, since loads in {1,2} with mean σ ≥ 2 contradict Σ C(load,2) = C(\|S\|,2); and r_P ≥ (σp − p − 1)/(C−2). The last sentence ("full rank is generic and so contradicts nothing") is a non sequitur as logic. It is better phrased as SR4 (W31): rk M_3 is monotone in S and bounded by \|S\|, so it cannot separate. |
| §3.2 "p is not special" (0 vs 0.00; 1 vs 1.39) | **CORRECT BUT ZERO POWER for M_3** | For M_3 there are *no* defects at any l in the control windows, so "0 vs 0.00" tests nothing. State it as "M_3 has no l-defect for any l > 41 on any witness". The M_C statistic (1 vs 1.39) is a single event and is fine as descriptive data only. |
| §3.3 random controls | **CONFIRMED (reproduced from out/)** | This duplicates W31's random controls in substance. |
| §3.4 YES side and KSzT table | **CONFIRMED INDEPENDENTLY** | Own code: Baer q = 9 n = 13, 13 lines, δ_2 = 1, δ_3 = 6. Unital n = 28, 63 lines, δ_2 = 7, δ_3 = 0. Core q = 27: 117 lines, δ_3 = 4. Two-graph + (0,1,0): n = 54, 260 3-rich lines, δ_2 = 2, δ_3 = 0; k = 4: 208 lines, rank 52. KSzT: loads {3:57, 1:57, 0:19}, MᵀM = 8I+J, δ_3 = 1, δ_11 = 0. Note that KSzT has 0-lines; the memo says "not blocking", which is correct. |
| Unital 2-rank 21 "not checked against literature" | **RESOLVED: KNOWN, AND ALREADY IN REPO** | 21 = q³ − q² + q for q = 3 (the 2-rank formula for Hermitian unitals when 2 \| q+1). It is also consistent with McGuire–Tonchev–Ward 1998 / Jaffe–Tonchev 1998 (2-ranks of 28-point unitals: 19 for Ree only, none 20, four classes at 21) and Brouwer 1981. It was already recorded in the repo: W31-entropy-slicerank, "The unital has T1 rank 21/28 over F_2". |
| §0 repetition check: "Nothing else in TRIED_LOG or BARRIERS_INDEX computes ranks of S-restricted incidence matrices" | **FALSE** | W31-entropy-slicerank §2.3 (TRIED_LOG entry, `2026-12-12_wave31_entropy_slicerank/memo.md`) computed ranks of A[·,S], T1 = [collinear] and T2 = [distinct and collinear] (P \| (Q,R) flattening; its columns are 1_{L∩S} − e_Q − e_R on lines L with ≥ 3 points of S), over F_2, F_3, F_char and Q, on prime witnesses, Baer q = 9/25, the unital, cap-4 q = 9/27 and random controls. Result: full rank s on witnesses and controls; deficits only on 3^r / subfield sets. Prop SR4 there (monotone separation) is a barrier that applies verbatim to rk(M_3), which is monotone in S and ≤ \|S\|. W3-supersat4 also computed F_3 ranks of incidence matrices (ambient). M_3 is a genuinely different matrix: over F_l with l > C, span(T2 columns) ⊇ row space of M_3, so full T2 rank does not imply full M_3 rank. So the new data are a small increment, not a new direction. |
| Novelty wording | **MUST BE DOWNGRADED** | The computations are a variant of W31 §2.3. Props 2–3 are classical (Hamada; Assmus–Key; the p ∤ r−λ rank theorem). Prop 1 is the Smith form. |
| Untried variant "Smith form p-part of C_p\|_S (all lines)" | **LARGELY DEAD** | W31 Lemma SR3: if every point lies on a tangent, A[·,S] contains unit rows, so its Smith form is trivial. Ranks of A[·,S] are already in W31. Say so. |
| Hygiene | **OK, minor** | The `run_witnesses.py` docstring says `out/witnesses.json`; the actual files are `out/witnesses_small.json` / `_big.json`. Reproduction commands are present. pg2.py and constructions.py are copied (stated). |

## REQUIRED edits (memo.md and the TRIED_LOG draft)

1. **§0 / TRIED_LOG draft:** add W31-entropy-slicerank (T1/T2 flattening ranks over F_2, F_3, F_char, Q on the
   same kinds of sets; Prop SR4 monotone-separation barrier) as the closest prior repo work. Delete the sentence
   "Nothing else in TRIED_LOG or BARRIERS_INDEX computes ranks of S-restricted incidence matrices". State that
   M_3 differs from W31's T2 (its F_l row space, l > C, is contained in T2's), so this is a variant, and that SR4
   already rules out separation by any rank of this type (rk M_3 is monotone in S and ≤ |S|).
2. **Novelty line:** replace with "Variant of W31-entropy-slicerank §2.3. Props 1–3 are standard (Smith form;
   Hamada / Assmus–Key rank theorem for p ∤ r−λ). New: only the M_3 data on 446 witnesses and the l-window count."
3. **Unital 2-rank:** replace "not checked" with "21 = q³−q²+q (q = 3); agrees with the literature on 28-point
   unitals (Brouwer 1981; Jaffe–Tonchev 1998; McGuire–Tonchev–Ward 1998) and with W31".
4. **Prop 4:** relabel it as an "identity (no kernel information)". Delete "Restricting the pencil identity to
   3-rich lines gives back the pencil identity" and "the plane adds nothing to ker M_3". Note that the Baer
   (δ_3 = 6) and the (x,x³) core (δ_3 = 4) deficits are char-p geometric, so the field does affect ker M_3
   through which lines are 3-rich.
5. **§3.1 counts:** split the counts into witnesses only (l = 2: 10, l = 3: 4, l = 41: 1) and YES/KSzT sets. The
   current "13 / 5" is a mixed count, and the l = 3 figure does not match `summarize.py` (6).
6. **Prop 2 count:** change "243 of 420 W16 sets" to "241 of 420 W16 sets (233 of them with rk_Q(M_5) = |S|,
   where the mechanism forces δ_5 ≥ 1)".
7. **§3.2 wording:** for M_3, say "no l-defect at any l > 41 on any witness; the l-window comparison has no power
   for M_3". Keep "1 vs 1.39" for M_C as descriptive only.
8. **Heuristic 5, last sentence:** replace the "generic, so contradicts nothing" logic with a pointer to SR4.
9. **Untried variants:** note that the "full restricted code C_p|_S Smith form" variant is mostly killed by W31
   Lemma SR3 (tangent rows are unit vectors) and that W31 already has the A[·,S] ranks.
10. **Hygiene:** fix the `run_witnesses.py` docstring output name.

Suggested (not required): replace Prop 3 with the sharp form: if l ∤ r−1, δ_l ∈ {0,1}, and δ_l = 1 iff every k-rich
line meets S in a multiple of l. At l = p with C < p, a constant-r SG-free piece has δ_p > 0 only if r = p+1.
This turns "a congruence on counts" into an exact criterion.

## GO / NO-GO

**NO-GO** (as a route). The data are correct and independently reproduced, but the invariant is full on every
witness, on random sets and on the main YES sets. It is monotone and bounded by |S| (W31 SR4), so it cannot
separate. Accept as a TRIED_LOG entry after the required edits, labelled a variant of W31-entropy-slicerank.

SURVIVES AS ROUTE TO PROOF: no — rk_p(M_3) = |S| on all witnesses, random sets and YES sets (independently reproduced), it is a monotone rank already barred by W31 SR4, and the claimed novelty and "untried" status are wrong (W31-entropy-slicerank computed the same family of restricted collinearity ranks).
