# Review: W48-multicentre-joint (adversarial)

Reviewer: independent code in a scratch directory outside the repo. The reviewer wrote its own PG(2,p) for p prime, its own GF(9) = F_3[i]/(i²+1), its own tier tests, and its own CP-SAT model with Element tables. Tier 3 is tested by solving the 4×4 Vandermonde moment system directly, not through the lead's Lagrange code. Only `mc.py`'s `POLYS` / `check` were read, never imported.

Budget: about 12 CPU-minutes, one core, nice 19. No repo file other than this one was written. Nothing was committed.

## Verdict per claim

| # | Claim | Verdict | Evidence / comment |
|---|---|---|---|
| 1 | Relaxation family R(q,𝒞,d): validity, monotone in 𝒞 and in d; tier 4 is exact | **CONFIRMED** | Each tier polynomial is ≥ 0 on {1,…,4}, so every tier is implied line by line. Adding a centre replaces an aggregate share by individual rows that imply it. Tier-4 exactness follows from −∏(n−i) being ≤ 0 off-window and 0 on it. |
| 1a | "Extreme rays of quadratics ≥ 0 on {1..4} are n−1, 4−n, (n−1)(4−n), adjacent products" | **INACCURATE (nit)** | The extreme rays are (n−1)(n−2), (n−2)(n−3), (n−3)(n−4) and (n−1)(4−n). n−1 = ½(n−1)(n−2) + ½(n−1)(4−n) is not extreme, and likewise for 4−n. The conclusion stands: Π_2 is the full second-moment tier, and its n−1 and 4−n rows are redundant. |
| 2 | Prop 1 (tier 0 is UNSAT iff the centres block every line, so k ≥ q+1, equality only for a line) | **CONFIRMED** at q = 7 | It rests on W45-q7-core-extraction review R1 (all 98 off-pencil rows are necessary, with SAT witnesses), which was checked in that review. The model obtained by dropping UB(L) satisfies R(7,𝒞,0) whenever L is far. "Equality only for a line" is the elementary minimum-blocking-set fact. For q ≠ 7, only the blocking-set half is proved, as the memo says. |
| 3 | Lemma 2 (pinned lines; k = q collinear centres gives the exact problem) | **CONFIRMED** | Proof re-derived. Checked by computer at q = 5, 7, 9 for every choice of the missing point P* ∈ ℓ∞: exactly q far lines, and every point off ℓ∞ has F_Q equal to a single far line. |
| 4 | Tier-1 SAT table at q = 7 (arc k = 2..8, collinear k = 3..6) | **CONFIRMED** | All 11 stored models were re-checked with the reviewer's own plane and tier tests. The far-bad load lists match exactly. The k = 8 arc set is an arc, hence a conic (Segre). The reviewer also built its own conic y = x² ∪ {O}: SAT in < 0.1 s, far-bad loads (0,0,0,7). **Scope:** the conic through O is unique up to collineations fixing O, so SAT covers every arc that lies in a conic through O. It does not cover complete 6-arcs of PG(2,7), which were not tested. Collinear sets on a line through O are covered in general, because the stabiliser acts 2-transitively on slopes. |
| 5 | Variant B (all three triangle centres U2; the two extra centres with V < 2), q = 7 and the q = 9 control | **CONFIRMED** | The memo's variant-B models are not stored (`variantB.py` pops "S"). The reviewer re-solved both variants at q = 7 and q = 9 with its own model and GF(9): all OPTIMAL, models re-checked, profiles of the extra centres verified. In the q = 7 "V < 2" run the solver even returned both extra centres as U2. |
| 6 | Lemma E table (admissible bad multisets) | **CONFIRMED exactly** | Independent enumeration over partitions with fixed sum, using the Vandermonde-solve tier-3 test, reproduced every entry for q = 5, 7, 8, 9, 11, 13 and all d = 1, 2, 3. Added: q = 3 and q = 4 also give 0/0 at d = 3. The q = 8 example (0,2⁶,4) is confirmed, and for P ∈ S it is (1,3⁶,5). |
| 7 | "R(7,{O},3) is the exact U2 problem, hence UNSAT (W45 certificates)" | **CONFIRMED (solid by reduction)** | Every far line passes through some P ≠ O, and Lemma E at P forces every far load into [1,4]. The RoundingSat/CP-SAT verdicts are numerical and redundant. |
| 7a | Mechanism "a load-0 line needs ≥ 6 load-2 lines and ≥ 1 load-4 line" | **ILLUSTRATION ONLY (nit)** | The argument ignores compensation by loads ≥ 5 (ℓ_2(5) = 4 > 0). The enumeration is the proof. Label the sentence as illustrative. |
| 7b | "At q ≤ 7 tier 3 is the exact problem" / "it stops being exact at q = 8" | **OVERSTATED** | (i) The memo enumerated only q = 5, 7. The reviewer's run covers q = 3, 4, so "q ∈ {3,4,5,7}" is now supported, but the memo must say which q were enumerated. (ii) From q = 8 on, what fails is the *per-point* exactness argument (Lemma E). Whether R(8,{O},3) or R(11,{O},3) is globally exact or UNSAT is open: the instances are UNKNOWN at 90 s. At q = 8 exact U2 is UNSAT, so the relaxation may well be UNSAT too. |
| 8 | Tier 2, k = 1 SAT witness {0:1, 1:16, 2:16, 4:16} | **CONFIRMED** | Re-checked with independent code. |
| 8a | "Witness extends to no second centre (200 random greedy orders over 48 candidates)", labelled heuristic | **STRONGER THAN STATED** | The reviewer tested all 56 points c ≠ O directly: R(7,{O,c},2) fails for this x at every c. So "this witness extends to no second centre" is **solid** and deterministic. With C = {O}, the greedy loop already tries every candidate, so the 200 orders are redundant. Only the inference "k = 2 may be UNSAT" is heuristic. |
| 9 | Tier 2, k = 2 and 3, undecided | **CONFIRMED as open** | See the addendum for the reviewer's own CP-SAT attempt. The symmetry units were re-derived and are valid. k = 2: (x,y) ↦ (ax, bx+cy) fixes O and A; S has ≥ 12 affine points with x ≠ 0; the second point of S on x = 1 is affine because O ∉ S. k = 3: the torus is regular off the sides, which carry ≤ 8 < 16 points of S. |
| 10 | Controls q = 5, 9 | **CONFIRMED in substance** | The reviewer's own q = 9 tier-1 k = 1 solve is SAT with a re-checked model. Its tier-2 k = 1 free solve at q = 9 was UNKNOWN at 60 s, which is a solver weakness, as the memo notes for d = 3. |
| 11 | **Arithmetic remark (§3, summary item 6): "SAT at every q = 3^r where (1..4)-sets exist … a bounded-k certificate must fail at q = 9, 27, …"** | **INCORRECT as stated** | Every R(q,𝒞,d) imposes **U2 at O**. A (1..4)-set at q = 3^r gives a model only if it has a point with all pencil loads equal to 2. U2 is known only at q = 4, 5, 9, and its existence at q = 27 is **unknown**: BARRIERS row 93, and the memo's own §0.6 ("no U2 set is known there"). So the transfer to "all q = 3^r", and the analogy with BARRIERS row 15 (Tarski–Seidenberg on polynomial-in-q LP/SDP), are unsupported. What is true: the relaxation is SAT at q = 9 (and 4, 5). The tiers use no arithmetic of q. A "for all primes" certificate must fail at q = 9 at least. Whether it fails at q = 27 depends on the open existence of U2 there. |
| 12 | "Nothing uses primality" | **CONFIRMED (heuristic)** | Correct as an observation about the encodings. |
| 13 | Novelty / repeat | **Partial execution of a logged untried variant; no repeat** | TRIED_LOG W45-f3-incidence-test lists as untried: "Joint multi-centre model: three non-collinear centres with central q = 7 profiles imposed simultaneously and consistently (exact incidence on the triangle grid); Sherali–Adams level 2 on the primal". W48 executes the first half. Sherali–Adams level 2 is *not* executed: tier d is a per-point moment aggregate, not SA lifting. The memo should say both. Tier 1 at k = 1 overlaps W43's per-point-identity LP/ILP and W45-f3's two-point model; the new content is the joint centres and exact x. Literature: a quick web search found nothing on local moment relaxations of this type ([arXiv 2605.23644](https://arxiv.org/pdf/2605.23644.pdf) and [arXiv 2610.28541](https://arxiv.org/pdf/2610.28541) are about secant distributions and are not relevant). The phrase "not found in the repo / literature read" is acceptable. |
| 14 | Labels / hygiene | **Mostly fine** | OPB files are outside the repo, with sha prefixes only. `regen.sh` is present. `control_q9.py` depends on W45's `inst.py` (documented) and contains a dead line (`inst.to_cnf(...) if False else None`). Variant-B models are not stored; they should be, or the jsonl should say so. |

## REQUIRED edits

R1. **Fix the arithmetic remark** in memo §3, the summary, and the TRIED_LOG "Why it stopped" line. Replace "SAT at every q = 3^r where (1..4)-sets exist (…) must fail at q = 9, 27, …" with the following: the relaxations are implied by the exact U2 problem, so they are SAT at q = 4, 5, 9, where U2 exists. Existence at q = 27 is unknown (row 93), so no transfer to all q = 3^r is claimed. Drop or qualify "consistent with BARRIERS row 15". Row 15's mechanism (Tarski–Seidenberg feasibility at q = 3^r) is not available for a U2-anchored 0/1 program.

R2. **Lemma E scope.** State the enumerated q explicitly: "0 admissible bad multisets at d = 3 for q = 3, 4, 5, 7 (reviewer added 3, 4)". Replace "it stops being exact at q = 8" / "disappears from q = 8 on" with: "the per-point exactness argument fails from q = 8. Whether R(q,{O},3) is exact or UNSAT at q = 8, 11 is open (UNKNOWN at 90 s)."

R3. **Relabel the tier-2 lifting result.** "This witness extends to no second centre" is **solid** (all 56 candidates checked; reviewer confirmed). Delete "200 random greedy orders" as evidence. Keep "k = 2 may be UNSAT" as heuristic.

R4. **Mechanism sentence** (§2.3; summary "needs at least 7 compensating lines"): mark it as an illustration that ignores loads ≥ 5. The enumeration is the proof.

R5. **Π_2 sentence:** correct the list of extreme rays to (n−1)(n−2), (n−2)(n−3), (n−3)(n−4), (n−1)(4−n). Note that the n−1 and 4−n rows are redundant at tier 2.

R6. **Arc scope:** say that the arc ladder covers every arc contained in a conic through O (all such are equivalent under the stabiliser of O). Complete 6-arcs of PG(2,7) were not tested.

R7. **TRIED_LOG draft:** add "executes the first half of the W45-f3-incidence-test untried variant (joint multi-centre). Sherali–Adams level 2 on the primal remains untried." Note the partial overlap with W43 per-point identities at k = 1.

R8. **Hygiene:** store the variant-B models (or state that they are not stored), and remove the dead line in `control_q9.py`.

## GO / NO-GO

**GO as a recorded negative result after R1–R8. NO-GO as a route.**

- Every SAT model and Lemma E were reproduced independently.
- Lemma 2 and Prop 1 hold.
- The tier-3 UNSAT is the exact problem in disguise, as the memo says.
- The one substantive error is the q = 3^r transfer (R1). It weakens the "primality" paragraph to "no arithmetic input is used; q = 9 is a counterexample to any all-q certificate". It does not change the verdict.
- Tier 2 at k = 2, 3 stays open. Any UNSAT there would still be a q = 7 fact, with per-point slack growing in q (Lemma E, d = 2 column).

## Addendum: reviewer's tier-2 attempt

The reviewer ran its own CP-SAT model (one worker, seed 3, Element-table encoding of (n−1)(4−n), own plane) on both open cells. Both came back undecided:
- k = 2, centres O, (0,0), units (1,0), (1,1): UNKNOWN at 300 s.
- k = 3, the triangle, unit (1,1): UNKNOWN at 150 s.

This agrees with the memo. The cells stay open. Total reviewer compute was about 12 CPU-minutes.

SURVIVES AS ROUTE TO PROOF: no — tiers 0–1 need about q centres (the global obstruction), tier 3 at k = 1 is the exact problem at q ≤ 7 by Lemma E (verified), tier 2 at k = 2, 3 is undecided and loosens with q, and nothing uses primality.
