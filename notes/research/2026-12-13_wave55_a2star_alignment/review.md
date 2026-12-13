# Review: W55-A2star-alignment (wave 55, memo.md)

Reviewer: adversarial review. About 12 CPU-minutes, one process, nice 19. The reviewer wrote its own code
independently: its own GF(q) tables (q = 9, 25, 27 built from a brute-forced irreducible polynomial), its own projective
chart (the last point of S∩ℓ is used as V and a different R0/O than a2core.py), its own exact cofactor-free alignment
search (DFS with prefix-determined Lagrange filtering, not the W40 max_fit recursion), and the A2* bound with
ρ̄ = the class mean. Admissibility is the true one, d0 < p and h ≤ p − 2, with p the characteristic.
The scripts are in the session scratchpad (`rev/indep.py`, `run1..6.py`, `admscan.py`). They are not stored in the repo.
The identity d_m = e − k·v_C(m) is asserted on every clean direction of every line processed, and it never failed.

## Verdict

**GO as a barrier memo after the required edits. NO-GO as a route.** The NO-route conclusion stands, and it is
stronger than the memo argues. The census, though, contains a factual error (an omitted-witness problem) and
several over-strong data claims. Three of these break headline statements: "125/129", "aligned/B ≤ 0.509" and
"no admissible direction for C ≥ 7".

## Per-claim verdicts

| # | Claim | Verdict |
|---|---|---|
| Prop 1 | C = 4: "aligned > B on some line" ⟺ no (1..4)-set of that size | **CORRECT but tautological.** Any statement that combines with A2* to give a contradiction has this property. It shows the lemma is not a *weakening* of NO. It does not show the lemma "cannot be a step towards a proof": an equivalent structural reformulation can be a step if it is easier to prove. The memo's real argument is §4 (no mechanism) together with untestability. Reword (R1). |
| Prop 1, B bound | B ≥ (p+1+2d0)(5p+2−2d0)/(9(p+1)); 0.556/0.640/0.750/0.889·p | **VERIFIED** (re-derived with e = p+1, ρ̄ ≥ 0). Nit: at w = 1 the exact centre gives e = p + 3/2, not p + 1; the O(1) change does not matter. |
| Prop 2 | d_m = e − k·v_C(m); admissible ⟺ v_C ≥ (e−p+2)/(C−2); centre fractions 0.44, 0.63, 0.72, 0.78, 0.82 | **VERIFIED** (re-derived; identity asserted on all lines of 30+ sets). **Partial repeat:** W40 Prop E already writes f = (e−d0)/k for the C-secant count, W40 l. 26 has d_m = v₂ + 2v₃, and W37-recombine had "A2 vacuous for C ≥ 5 (defect degree Θ(p))". The exact admissibility threshold is a new, clean formulation. Cite W37/W40 (R6). |
| Cor 3 | A2 is a C = 4 tool | **CORRECT as a reduction, a repeat in substance** of W37 "vacuous for C ≥ 5". The supporting data claim "no witness with C ≥ 7 has an admissible direction on any line" is **REFUTED** on stored witnesses (see census). |
| Prop 4 | > B points of one line with the same v_4 | **CORRECT, trivial** (aligned sets are inside one class by definition). |
| V-independence | aligned max independent of V | **CONSISTENT**: the reviewer uses a different V and chart, and its maxima match a2core.py on every set compared. |
| Census "125/129, centre 43/44" | admissible aligned ≤ 5p/9 | **INCORRECT as stated.** (i) For 12 sets the all-line admissible class exceeds 5p/9, so the kill there rests on 80 sampled lines only. The reviewer's exhaustive all-line run finds **p23_C6_s49: 13 > 12.78** on line (10,5,1) (w = 6, e = 20, d0 = 20, h = 20, admissible, whole class of 13 aligned). a2core.py's own analyse_line confirms 13 on that line. So the true count is ≤ 124/129. The other sampled sets re-checked exhaustively agree with the memo (q13 6, q17 3, q19 3, I31 14, s48 14, s50 14, s51 5, s52 5, p31_K5_octa 4, p37_K5_singer 6; Klein 4, q7 4). (ii) **The census is not "all stored witnesses p ≤ 139".** The pattern `p*_C6_s*.txt` skips 39 of the 91 files in W3-sporadic/coords. All 20 the reviewer checked are (1..C)-sets (min load ≥ 1). On them: hesse_p7_C4 (a third C = 4 prime witness, p = 7, s = 12) gives 4 > 3.89; A5_p11_C5 and icosa_p11_C5 give 9 > 6.11; hesse_p13_C5 gives 9 > 7.22; **icosa_p31_C7 (C = 7) gives 25 > 17.2; hesse_p31_C8 (C = 8) gives 24 > 17.2**; icosa_p29_C7 (actually C = 6) gives 22 > 16.1. All of these are below the centre, and all are group-invariant. |
| "aligned/B ≤ 0.509 everywhere" | | **REFUTED.** (i) The script drops d0 = 0 classes (`if d0 == 0: … continue`), although they are aligned and admissible: Klein has w = 4 lines with a pure class of 4 at B = 5.0 (ratio 0.80). (ii) The ratio is taken only at each set's largest aligned set, not maximised over (line, class). (iii) On omitted witnesses, hesse_p7_C4 (w = 2, e = 3, d0 = 0: 3 = B = 3.0) and hesse_p13_C5 (4 = B = 4.0) **attain A2* with equality** (Cor T* tight). hesse_p31_C8 has 0.538 at d0 = 18. There is no A2* violation anywhere. |
| "C ≥ 7: no admissible direction on any line (45 sets)" | | **TRUE on the 45 sets, FALSE as a statement about stored witnesses.** icosa_p31_C7 has admissible classes of up to 25 directions, hesse_p31_C8 up to 24, both fully aligned. These are small (s ≈ 2p) sets far below the centre. The admissibility threshold (e−p+2)/(C−2) is small there, so this is a size effect, not a contradiction of Prop 2. The ROUTE sentence "heavy pencils that no witness with C ≥ 7 has on any line" must be restricted. |
| "trivial-stabiliser sets ≤ 6 vs null ≤ 4; every set ≥ null + 2 is group-invariant" | | Not re-run on the W52 sets. **CONSISTENT** with the reviewer's extra sets: every large aligned value found (13, 14, 22, 24, 25) is on a group-invariant set. |
| Kill criterion "met" | | **Met only out of scope.** It is met at C = 5, 6 (q17_cap5 3, q19_cap5 3 at the centre, verified exhaustively), where A2 was already known to be vacuous (W37). At C = 4, the only case where the lemma could matter, the only centre witness, q7_cap4, *satisfies* the literal lemma (4 > 3.89, B > p). Klein and hesse_p7_C4 are below the centre. So at C = 4 the kill is neither met nor testable (Prop 1). State this (R2). |
| Char-3 controls | S_A(9) 8/8, S_A(27) 26/26, 18/19 q = 9 sets "admissible … above B" | **Alignment VERIFIED** (S_A(27): 26/26 at d0 = 1 on line (0,0,1); the memo's d0 = 2 line is another of the same kind). **"Admissible" is formal**: a2core calls a2star(q, q, …), with q in place of p. With the true condition (h ≤ p − 2 = 1) no class at q = 9, 25 or 27 is admissible. The memo's own §4(e) says A2 is unavailable there. Relabel "formally admissible / formally above B" (R3), as W40 did. |
| Char-5 control S_A(25) | 24/24 at d0 = 14 > B, "new", "extends W40" | **Alignment VERIFIED** (24/24, d0 = 13 on line (0,0,1) in the reviewer's chart). The comparison with B is formal (d0 ≥ p = 5). s = 50 is far below the C = 6 centre (rel −1.14). **Novelty over-claimed:** W40 Prop C3 is stated for every char r ∣ k, so k = 5 = char is an instance of it. Alignment beyond d0 < char was already in W40 (q = 27 at d0 = 5 > 3). Downgrade to "an instance of W40 Prop C3, measured" (R4). |
| Near-misses, relaxations | null-level | Not re-run. Plausible. The memo already labels them search failures and heuristic. |
| §4(a) subresultant count | Y-degree ≤ (e−j)(e−1−j); ≈ p²/9 | **VERIFIED** (standard weighted-degree bound). XY^p − X^pY does vanish on all of PG(2,p). The conclusion is a statement about this one mechanism and is correctly worded as such. |
| §4(b) power sums | "SOLID, W40 Prop E/F" | **MISLABELLED.** π_j = ψ_j + kφ_j is SOLID, but "only one free weight" is W40 **Prop F, which is DATA** (exact on profiles d ≤ 30 at p = 101, 1009). Label it DATA/HEURISTIC (R5). |
| §4(c) cubic character | χ(G(t,m)) = χ(E_m(t)) | **Identity VERIFIED** (n − 1 = ε + 3[n = 4]; 3 ∣ p² − 1). "No route" is HEURISTIC, and so is the link to the W45 mod-3 layer (W45 tested a different statistic). The degree-e character sum over p points is trivial by Weil (e ≈ p), and that is the cleaner reason (R5). |
| §4(d), (e) | Frobenius linear vs cubes nonlinear; primality only via Newton h < p | **Correct as explanations, HEURISTIC as completeness**, as labelled. Nit: the monic cubes form a variety of dimension f in a 3f-dimensional space (not f + 1 in 3f + 1). Prop E also needs p ∤ k(k−1). |
| Literature | | No source states this lemma; the §4 tools are classical Rédei/Szőnyi/BBBSS. No novelty is claimed for them, which is correct. |
| Repeat check | | It executes the W51-gap-audit untried variant ("A2* alignment lemma tested on stored prime witnesses"). Not a repeat as a test, but Prop 2/Cor 3 overlap W37/W40 as noted. |

## REQUIRED edits

- **R1 (Prop 1 wording, summary, ROUTE line).** Replace "cannot be a step towards a proof" / "a proof of the lemma *is* a proof" with: "at C = 4 the lemma (with A2*'s threshold) is a reformulation of non-existence, not a weaker statement. Like any final contradiction step, it has content only through a method that proves it, and §4 finds none. It is untestable on existing sets at p ≥ 13."
- **R2 (kill criterion).** Say that the kill is met only at C ≥ 5, where W37 already had A2 vacuous, and below the centre. At the C = 4 centre the only witness (q7_cap4) satisfies the literal lemma.
- **R3 (census counts).** Replace "125/129" with "≤ 124/129 (p23_C6_s49: 13 > 12.78 on line (10,5,1), found by an exhaustive all-line run)". Mark the 12 sets whose admissible class exceeds 5p/9 as "sampled only", or rerun them on all lines (cheap: under 1 min each at p ≤ 37). Recompute the "centre band 43/44" figure.
- **R4 (witness coverage).** Delete "all files at p ≤ 139 found in the repo witness folders". The census omits 39 W3-sporadic files (hesse_*, A5_*, icosa*, klein_*, octa_*, p17_C5_s33–35, …). Either add them or state the selection. At minimum report hesse_p7_C4 (C = 4: 4 > 3.89), A5/icosa_p11_C5 (9 > 6.11), hesse_p13_C5 (9 > 7.22), icosa_p31_C7 (25 > 17.2, C = 7), hesse_p31_C8 (24 > 17.2, C = 8), all below the centre and group-invariant.
- **R5 (aligned/B and d0 = 0).** Include d0 = 0 (pure) classes in the admissible maximum, and maximise aligned/B over all (line, class) pairs. Replace "aligned/B ≤ 0.509 everywhere" with "A2* is attained with equality at d0 = 0 on hesse_p7_C4 and hesse_p13_C5 (Cor T* tight, small sets); Klein 0.80 at d0 = 0; otherwise ≤ 0.54 (hesse_p31_C8)". Drop "symmetric sets stay ≤ 0.51 B" from the ROUTE line and the BARRIERS/TRIED_LOG drafts.
- **R6 (C ≥ 7 claim).** Restrict "no line has a single A2-admissible direction" to "on the 45 census sets (p ≥ 59, sizes near the window)". Note that small-size C = 7, 8 sets at p = 31 have fully aligned admissible classes of 24–25 directions. Remove "that no witness with C ≥ 7 has on any line" from the ROUTE line.
- **R7 (formal admissibility).** In the controls (§3, summary #6, drafts), relabel q = 9/25/27 "admissible … above B" as "formally (q in place of p); A2 not admissible since h > p − 2". Note that S_A(25) is at rel −1.14.
- **R8 (novelty).** Char-5 control: "an instance of W40 Prop C3 (char ∣ k); alignment beyond d0 < char was already seen in W40 at q = 27". Prop 2/Cor 3: cite W40 Prop E (f = (e−d0)/k) and W37-recombine ("vacuous for C ≥ 5").
- **R9 (labels).** §4(b): "only one free weight" is DATA (W40 Prop F), not SOLID. §4(c): "no route" and the W45 link are HEURISTIC.
- **R10 (hygiene, nits).** The run_witnesses.py docstring says "all lines if q ≤ 31", but the run used 80 samples. `max_class = 60` truncation is unused at p ≤ 139 (no class > 60); say so. Use e = p + 3/2 at the w = 1 centre, or say "e ≈ p". Cube variety dimension f in 3f. Prop E needs p ∤ k(k−1).

## GO / NO-GO

GO as a barrier/negative memo once R1–R10 are applied. NO-GO as a route to proof. The BARRIERS row and the
TRIED_LOG draft must be updated with R2–R8 before they are merged: change the 125/129 count, add the omitted witnesses,
the d0 = 0 equality cases, the C ≥ 7 restriction, formal admissibility and the novelty downgrade.

SURVIVES AS ROUTE TO PROOF: no — at C = 4 the lemma is only a reformulation of non-existence and nothing proves it (the §4 mechanisms fail at p ∤ C−1), and at C ≥ 5 A2 is vacuous at the centre (W37); the corrected census (p23 s49 13 > 5p/9, omitted symmetric sets, A2* equality at d0 = 0) changes the data statements but not this conclusion.
