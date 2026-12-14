# Adversarial review: W34-c3 direction–load trade-off (DLT)

Reviewer setup: 1 core, nice 19, about 15 CPU-minutes. Independent scripts were written from scratch in the session
scratchpad; none of the memo's scripts were imported. Only this file was written.

Independent checks run:
- v1/v2: all five prime c_B witnesses re-checked from `out/cb_runs.txt` (blocking, cap, Lemma 3(d) identity,
  2-regular slopes). max |D_h| over all 2^p splittings was brute-forced at p = 7, 11, 13, 17, 19, with no use of
  the Γ_m/GF(2) shortcut.
- v3: own CP-SAT encoding (OR-tools, 1 worker, 60 s) of "cap ≤ C and ≥ k bijective slopes", using the same
  normalisation f(0) = 0 and 0, 1 ∈ D.
- v4: every SAT witness in `out/dlt_free_small.txt` re-checked (cap, bijective slopes). Lemma 2 checked on each:
  power sums vanish for j < k, and every determined slope has ≥ k + 1 non-tangent lines.
- v5: own GF(9) = F_3[i] arithmetic, brute force over all 512 splittings of the x³ / −x³ + x + c family.
- v6: own low-degree enumeration (d ≤ 6, same normalisation) at p = 7..31.
- Literature: Gács 2003 statement (web search); W26/W31 TRIED_LOG entries; c1 review.

## Per-claim verdicts

| # | Claim | Verdict | Notes |
|---|---|---|---|
| 1 | Bijective slope ⇔ undetermined direction; "determined" reading false (x²) | **CONFIRMED** | Trivial. Re-derived. |
| 2 | Rédei/LS: k ≤ (p−3)/2, equality only for x^{(p+1)/2} | CONFIRMED (cited) | p = 11, C = 6, k = 4 = (p−3)/2 is the LS case by the LS theorem. v3 reproduced it, and k = 5 is UNSAT. |
| 3 | Gács: ≥ ⌊2(p−1)/3⌋ + 1 directions unless LS | PLAUSIBLE (cited) | Later papers (Somlai, arXiv 2212.12823) quote the gap up to ⌊2(p−1)/3⌋ + 1. GLS 2008 gives a slightly different ceiling form, and Somlai lists the proof as hard to reproduce. Keep the label "cited". |
| 4 | Lemma 1, k(C−1) ≤ (C−2)p + 1 | **CONFIRMED** | Re-derived: Σ_m Σ_b L² = p² + p(p−1); bijective slopes give p, others ≤ Cp. |
| 5 | Lemma 2 (Rédei moments): σ_j ≡ 0 for j < k; deg(L_m − 1) ≤ q−1−k; ≥ k+1 non-tangent lines | **CONFIRMED, hypothesis mis-stated** | Proof re-derived. It holds for every q, using only deg σ_j ≤ j, Newton with no division, and Σ_b P(b)b^j = −c_{q−1−j}. The residue step needs only **C ≤ char**, not C < char: L ≡ 1 (mod p) with 0 ≤ L ≤ C ≤ p forces L = 1. v4 checked it on 35 witnesses. See edit R3. |
| 6 | "Over F₂₅, F₄₉, x³ has 0 bijective slopes, as Lemma 2 predicts" | **REFUTED (attribution)** | Lemma 2 says nothing at k = 0 or 1. The real reason is Dickson's classification: x³ − mx is never a PP when q ≡ 1 (mod 3) and p ≠ 3. |
| 7 | "DLT really needs char > C, which is exactly the hypothesis of Lemma 2" | **PARTLY WRONG** | The controls x^p have cap = char, so Lemma 2 *does* apply to them (the conclusions hold, see `char3_control.txt`) while DLT fails. Consequence: no argument that uses only Lemma-2 information can prove DLT, because that information cannot tell char = C from char > C. This sharpens, not weakens, the memo's negative verdict. |
| 8 | Lemma 3(a) blocking ⇔ no isolated vertex; loads = degree + [m ∈ T] | **CONFIRMED** | There are no loops because f ≠ g pointwise. |
| 9 | Lemma 3(b) unicyclic ⇔ ∃ splitting with m bijective; 2^{#comp} splittings | **CONFIRMED** | Parallel edges (2-cycles) also give exactly 2 orientations. |
| 10 | Lemma 3(c) "m ∈ D_f ∩ D_g ⇔ Γ_m 2-regular" | **FALSE as stated (⇐ fails for the fixed labelling)** | Counterexample at p = 5, m = 0: f = (0,0,1,1,2), g = (2,3,3,4,4). Γ_0 is 2-regular but f is not a permutation. The correct statement is: Γ_m 2-regular ⇔ **some** relabelling of the columns has m ∈ D_f ∩ D_g (orient each cycle consistently). The table column "D_f ∩ D_g possible" already uses the correct form, so no downstream number changes. |
| 11 | Lemma 3(d) identity and the 2-regular bound | **CONFIRMED** | Re-derived per slope: Cp − P_m + (C−4)p·i_m with P_m = Σdeg² − 2p and Σ_m P_m = 4p(p−1). v1 matched the identity exactly on all 5 witnesses (84, 220, 286, 850, 1558). The bound needs C ≥ 4: min(C−2, 2C−6) = 0 at C = 3. At C = 3 the total is −p² + 4p − p\|T\| < 0, so B0 is impossible for p ≥ 5. That is the missing justification for "4 ≤ c_B(11), c_B(13)". |
| 12 | Step (4) refuted: Σ(4−x)(x−1) = 4p, exactly 2p defect lines; total over all lines 6p + (4−\|T\|)(\|T\|−1) | **CONFIRMED** | Repeats the c1 review, item 2 (W33 identity). Correctly attributed. |
| 13 | Low degree: max \|D_f\| ≤ 1 for p ≥ 17, d ≤ 6; exceptions x⁴ (p = 7), x⁶ (p = 11), 6 quintic classes (p = 13) | **CONFIRMED** (v6 for p ≤ 31) | Cohen 1990 threshold (d²−3d+4)² = 484 at d = 6, so the data at p ≤ 101 agree with Cohen but are not covered by it. Say so. |
| 14 | SAT max-k table | **CONFIRMED** | v3 reproduced every UNSAT independently: (11,3,2), (11,4,3), (11,5,4), (11,6,5), (13,3,3), (13,4,3), (13,5,4), (13,6,4). It found SAT (17,3,3) and timed out on (23,·). v4 checked all witnesses as valid. Entries marked T are lower bounds only; "exact maximum" applies to p = 11, 13 only. |
| 15 | Normalisation f(0) = 0, 0, 1 ∈ D valid | CONFIRMED | (x,y) ↦ (ax+b, cy+dx+e) acts on slopes as m ↦ (cm+d)/a, which is 2-transitive. |
| 16 | Random sampling / annealing | CONFIRMED as stated (weak) | The memo itself says these are uninformative. |
| 17 | First-moment model "matches" the table; random regime ends at p ≈ 233/1759/14431/1.3·10⁵ | **HEURISTIC, overstated** | Per cell it does not match: at p = 11 the model gives 2 everywhere, observed 3 (C = 5) and 4 (C = 6, LS). The model has no C(p,k) factor for the choice of D. The thresholds are computed at k = 1. Say "same order of magnitude", not "matches". |
| 18 | c_B(7) = 5 | CONFIRMED | C = 4 UNSAT certified by c1 (LRAT + DRAT). The C = 5 witness was re-checked (v1). |
| 19 | "Every witness found has \|T\| = C" | **FALSE** | The p = 7 witness has \|T\| = 1 with C = 5 (`out/cb_runs.txt`). |
| 20 | Splittings: max \|D_h\| = 1 and no 2-regular slope on every prime witness; q = 9 gives 5 and {3, 7} | **CONFIRMED** | v2 brute-forced all 2^17 and 2^19 splittings, both giving 1. v5 gives max 5 and \|D_f ∩ D_g\| = 2 at q = 9 for every admissible constant c. |
| 21 | "(TG_C) **is** the statement c_B(p) > C" | **IMPRECISE (off by one)** | T-slopes get +1 load. Correct statement: TG(C, K = C) ⇒ c_B(p) > C, and c_B(p) > max(C+1, K) ⇒ TG(C, K) (take T = the exceptional slopes). So the *family* {TG(C, K)} ⇔ c_B → ∞. The conclusion (the DLT reduction is vacuous) survives unchanged. |
| 22 | DLT ⇒ c_B → ∞ is vacuous | **CONFIRMED** | DLT only adds "Z_m(f), Z_m(g) ≠ ∅" off ≤ 2N slopes. Every cap-C pair would satisfy this automatically, and the existing witnesses do (max \|D_h\| = 1). DLT therefore cannot exclude anything the witnesses look like. |
| 23 | TG_K "true at random" heuristic (p ≳ 70) | HEURISTIC, OK | Re-derived: p²e^{−2} > 2p ln p gives p ≈ 60–70. |

## Repeat / novelty check

- **Partial repeat of W26-construct-redei.** That entry computed N_B(p) = max #undetermined directions of a graph
  with all loads ≤ B, by CP-SAT at p = 11..29 and B = 2, 3, 4. The quantity is the same as DLT's max k. Its values
  agree with this memo's table: N_3 = 1 and N_4 = 2 at p = 11; N_3 = N_4 = 2 at p = 13 OPTIMAL; N = 3 at p = 17.
  This memo extends it with C = 5, 6, new UNSATs, p = 19 C = 3 (2 vs 1) and p = 23 C = 4 (3 vs 2). It does not cite W26.
- **W31-directions, "Untried variants"** names exactly "a direction–load tradeoff N_C(p) = O_C(1) … would be a
  theorem, but only a barrier for this route and for W26-construct-redei". This memo executes that variant and
  reaches the same conclusion for a third route (shape B0). That is consistent, but it must be stated.
- Lemma 2 is the standard Rédei-polynomial / BBM power-sum argument. It is close to W31-bbm-arcs L2 and Thm P
  (char p > C). Label it a "variant of W31-bbm-arcs L2", not as new.
- Lemma 3(d) generalises the W33 / c1 identity, and the memo says so. Lemma 3(a)–(c) (the Γ_m reformulation) is
  new in the repo as far as grep shows.
- arXiv 2609.21779 / 2609.20495 are recorded as "not read in full" in PRIOR_ART. Keep them labelled cited.

## REQUIRED edits

- **R1.** Lemma 3(c): replace "m ∈ D_f ∩ D_g iff Γ_m is 2-regular" with "m ∈ D_f ∩ D_g ⇒ Γ_m 2-regular; conversely,
  Γ_m 2-regular ⇔ m ∈ D_h ∩ D_{h'} for some complementary pair of splittings (h, h')". Add the p = 5 counterexample.
  Fix the same wording in the TRIED_LOG draft ("common ⇔ 2-regular").
- **R2.** §2(ii): delete "Every witness found has |T| = C". Replace it with "|T| = C for p = 11..19; |T| = 1 at p = 7".
- **R3.** Lemma 2: state the hypothesis as C ≤ char. Replace "there the hypothesis C < char fails" and "which is
  exactly the hypothesis of Lemma 2" with: "Lemma 2 still holds at char = C (controls), where DLT fails; so
  Lemma-2-type information cannot prove DLT, and any proof must separate char > C from char = C."
- **R4.** Delete "as Lemma 2 predicts" for x³ over F₂₅ and F₄₉. Attribute it to Dickson (no PP x³ − mx when
  q ≡ 1 mod 3).
- **R5.** Gap section: replace "(TG_C) is the statement c_B(p) > C itself" with the two-sided sandwich of item 21,
  and conclude "{TG(C, K)}_{C,K} ⇔ c_B → ∞".
- **R6.** Cite W26-construct-redei (same N_B(p) computation; state agreement and extension) and W31-directions
  (this memo executes its untried variant). Label Lemma 2 as a variant of W31-bbm-arcs L2.
- **R7.** Lemma 3(d): say C ≥ 4 for the 2-regular bound. Add the C = 3 consequence (total < 0, so no B0 for p ≥ 5),
  which justifies the lower bounds c_B(11), c_B(13) ≥ 4.
- **R8.** (i-d): change "matches (i-b)" to "is of the same order as (i-b)". Note the per-cell mismatch at p = 11 and
  the missing choice-of-D factor.
- **R9.** TRIED_LOG draft:
  - Complete the UNSAT list. Add p = 13 C = 3 at k = 3, p = 11 C = 6 at k = 5 and p = 13 C = 6 at k = 4.
  - Rewrite "k = 4 is reached only by LS at p = 11 (C = 6) and at p = 23 (C = 5, 6)". The p = 23 examples are not LS
    (LS at p = 23 has k = 10 and cap 12).
  - Call the table "exact for p = 11, 13; lower bounds for p ≥ 17".
- **R10.** (i-a): note that Cohen's threshold, 484 at d = 6, lies above p = 101. The data are consistent with Cohen,
  not an instance of it.

## GO / NO-GO

**NO-GO** as a proof route. The negative verdict is correct, and the review strengthens it in two ways.
- The reduction DLT ⇒ c_B → ∞ is vacuous: the TG family is equivalent to the target, and the witnesses already
  satisfy DLT.
- The algebraic tool the memo has (Lemma 2) cannot prove DLT itself, because it is blind to char = C versus
  char > C.

The memo is **GO for filing** once R1–R10 are applied. The solid content is Lemmas 1, 2 and 3(a), (b), (d),
corrected 3(c), the independently reproduced UNSATs, and the brute-force splitting data. Hygiene is fine: 128 KB,
text and scripts only, no other repo files touched.

SURVIVES AS ROUTE TO PROOF: no — DLT ⇒ c_B(p) → ∞ needs the family (TG_K), which is equivalent to c_B → ∞ itself (up to C ↦ C+1), prime witnesses already satisfy DLT with max |D_h| = 1, and Lemma 2 (the only algebraic input) holds at char = C where DLT fails, so it cannot prove DLT either.
