# Adversarial review — W39-hjelmslev (first-order lift obstruction ob(S); Hjelmslev (1..C)-sets)

Reviewer: independent adversarial pass, 2026-12-13. Budget: 1 core, nice 19, about 15 CPU-minutes.
The reviewer's own code is in the session scratchpad. It is not in the repo, and no repo file other than this one was written.
- `ind.py` builds the full unreduced system over F_p, with unknowns (ξ_s, α_ℓ) ∈ (F_q³)², no α-elimination and no gauge. It works over GR(p², r) with naive coefficient lifts and decides solvability by rank(A) vs rank(A|b) with python-flint `nmod_mat`.
- `ph.py` builds the PH(2,R) planes directly and runs CaDiCaL 1.5.3 through pysat with sequential-counter cardinality.

## 1. Independent recomputation (all agree with the memo)

| object | memo | reviewer (independent code) |
|---|---|---|
| Hesse 9_4 12_3 at p = 7 (also 13, 19) | ob = 0, h¹ = 2 | ob = 0, h¹ = 2, h⁰ = 8 |
| PG(2,p), p = 2, 3, 5, 7 | ob ≠ 0 | ob ≠ 0 (h¹ = 1, 8, 70, 236) |
| Möbius–Kantor 8_3 at p = 3 | ob ≠ 0 | ob ≠ 0, h¹ = 1, **h⁰ = 9** (the non-reduced double root, as claimed) |
| 8_3 in GR(9,2), GR(9,3) | ob ≠ 0 | ob ≠ 0 (h¹ = 1, h⁰ = 9) |
| 8_3 at p = 7, 13 | (not stated) | ob = 0, h¹ = 0 (control: lifts when x² − x + 1 has a simple root) |
| Baer PG(2,3) ⊂ PG(2,9) | ob ≠ 0, h¹ = 8 | ob ≠ 0, h¹ = 8 |
| A(3,2,1), q = 9, n = 18, loads 1..4 | profile 3:16, 4:16, h¹ = 20, ob ≠ 0 | identical |
| A(3,3,1), q = 27, n = 54, loads 1..4 | 3:52, 4:208, h¹ = 368, ob ≠ 0 | identical |
| random sets of the same size, q = 9, 27 (3 each) | ob ≠ 0 | ob ≠ 0 |
| results/q11_cap4.txt | ob = 0, Klein profile, h¹ = 36 | ob = 0, (28, 21), h¹ = 36 |
| W16 PG2_11_cap5_s21_1 | ob = 0, (10,15,6), h¹ = 24 | identical |
| W16 PG2_13_cap5_s21_1 | ob = 0, (9 four, 12 five), h¹ = 20 | identical |
| q13_cap5, PG2_11_cap5_s33_1 | ob ≠ 0 | ob ≠ 0 (h¹ = 61, 102) |
| all 26 list_wit_small files with p ≤ 47 (files with > 130 points restricted to a random 130-point subset, which is valid by functoriality) | ob ≠ 0 | ob ≠ 0 in all 26 |
| PH(2,Z/4), C = 3 | UNSAT | UNSAT (CaDiCaL, own encoding) |
| PH(2,F_2[ε]), C = 3 | SAT | SAT |
| PH(2,Z/9), C = 3 | UNSAT | UNSAT (CaDiCaL, own encoding, ~4 min) |
| PH(2,F_3[ε]), C = 3 | UNSAT | not rechecked (stopped for budget) |

Not recomputed: the p ≥ 167 subsample certificates (too large for the reviewer's unreduced system in the budget) and the 2500-set heuristic table. The heuristic table was checked against data/accident.txt only: 46/446 and 5/450 are the correct sums.

## 2. Per-claim verdicts

**Prop 3.1 (a), (b), (d): CORRECT.**
- The expansion (ℓ̃ + pα)·(s̃ + pξ) = p(c + α·s + ℓ·ξ) is right.
- Non-incidences are automatically preserved.
- Two points with distinct reductions have a unique join.

**Prop 3.1 (c): CORRECT formula, WRONG wording.**
- J as defined acts on (ξ, α) ∈ ⊕F_q³/⟨s⟩ ⊕ F_q³/⟨ℓ⟩, which has dimension 2n + 2|Λ|. Its generic rank is 2n + 2|Λ| − 8, not 2n − 8.
- "rank 2n − 8" is the rank of the α-eliminated system in hj.py, which is also what the table "rank J (F_q)" column reports.
- The dim H¹ formula is right: I checked it on Baer (8), Klein (36), Hesse-21 (20) and W16-s21 (24).

**Lemma T: CORRECT, but it is a special case of Prop 3.1(a).**
- ω(a) = a + p·a·q(a), so the Teichmüller lift is a lift change by η = (s_i q(s_i)).
- Calling it a "Lemma" and "solid" is fine. Calling it novel is not: it is one line from (a).
- Its interpretive weight ("Teichmüller is blind") is already W28-p3-char0.

**Lemma 1 / Corollary 1 (section lemma): CORRECT.** I re-derived the k = q + 1 case: with d = cov − 1 ≥ 0, Σd = q and Σd² = q², so a single d equals q and the coverage is q + 1 > C. This is elementary. Its only consequence is that the Hjelmslev problem decouples, so it is a negative by-product.

**Theorem B (von Staudt p-cycle): CORRECT** (the chain was re-derived step by step).
- Novelty is overstated. It is the ring version of the classical fact that PG(2,p) and the von Staudt chain realise only in characteristic p (Brylawski's characteristic gadgets).
- The repo already has this as BARRIERS_INDEX row 20 ("Local realisability / von Staudt gadgets: known") and TRIED_LOG W20-gadgets-theory. Neither is cited in §1.
- Overclaim, memo l. 195 and §2 l. 125: "explains the C = 3 UNSAT for Z/4" / "c(PH(2,Z/4)) = 4 > 3 … because the Fano plane does not lift". Theorem B excludes only Fano-shaped (section) subsets. Corollary 1 does not apply at C = 3 > q = 2. So Theorem B does not imply that no (1..3)-set of PH(2,Z/4) exists. The UNSAT is a separate solver fact, now confirmed independently. Theorem B is consistent with it, not an explanation of it.

**Möbius–Kantor mechanism: CORRECT as computation; the iff-over-rings is UNPROVED (the memo admits this).**
- (2+3y)² − (2+3y) + 1 = 3 + 9(y + y²) ≡ 3 mod 9 is correct.
- Any root in GR(9,r) would reduce to the unique root 2 of (x+1)² over F_{3^r}. So x² − x + 1 has no root in GR(9,r).
- The step "8_3 lifts over R ⇔ R has a root" is quoted from the field case. The computer certificates (memo and reviewer: Z/9, GR(9,2), GR(9,3), plus h⁰ = 9 showing the non-reduced point) cover the instances used.
- Label it "classical over fields; ring version computed on instances".

**Q1 conclusion "F_3-linearity does not make ob vanish": CONFIRMED** on all sets tested, with independent code.

**Q2, the three ob = 0 witnesses: CONFIRMED.**
- The Hesse-21 identification is by line profile and h¹ only. The memo says this; the summary/TRIED_LOG wording "the Hesse 21-configuration at p = 13" must be weakened to "profile-consistent with".
- "All three come from characteristic 0, or are small enough to look as if they do" is HEURISTIC, since one has unidentified origin. Label it so.

**Q2 counts: INCONSISTENT.**
- Obstructed files: 56 (primes_small) + 6 (extra) + 8 (big) = 70. The memo (l. 21) and the lead summary say "the other 64".
- results/q13_cap5_illes_pisinger24.txt and W16 PG2_13_cap5_s24_1.txt are byte-identical up to comments, and both are counted. So there are 69 distinct obstructed sets.
- Subsampling starts at p = 167, not 211: primes_small.txt has sub=650 for p = 167..199. The TRIED_LOG draft says "p ≥ 167" (correct); the memo §0/§5 and the summary say 211..1229.
- l. 274 says "excess is 0 or 1", but data/minimal.txt has excess −1 several times (p = 11 witness, q = 9 seed 0, q = 27 seed 2).
- l. 24 says 12–29 points; the §5 table says 12–27. Harmonise.

**Witness vs random minimal certificates: CORRECT as data.** The interpretation "same as random" is fair at 2–3 seeds. Label it "small sample".

**Prop N: CORRECT but near-tautological.**
- The argument is right: concurrent lines in distinct directions in A_ℓ give a fixed coverage profile, and the constant lift in F_q[ε] realises it.
- The scope is identities in PH-incidence counts of a section lift. It does not exclude mod-p² identities built from other data (for example the coordinates or the carry itself), which the memo concedes.
- The summary phrase "No mod-p² refinement of the moment identities can force ob ≠ 0" is acceptable only with "built from incidence counts" attached.

**Heuristic p^{−h}: properly labelled heuristic.** The h = 1 excess at p = 11 (0.157 vs 0.091) is noted.

**PH-level values:**
- c(PH(2,Z/4)) = 4 vs c(PH(2,F_2[ε])) = 3: C = 3 verdicts confirmed independently.
- C = 4 SAT was not re-checked (constructive and cheap; low risk).
- Uncertified-UNSAT labelling is correct.

## 3. Overlap / repeat / literature

- **Partial repeat.** The prime-witness census is W20-bmy-liftA's first-order liftability census, extended to p ≤ 1229. The memo declares this.
- The headline "ob ≠ 0 is generic, ob = 0 ⇔ char-0 origin" is the first-order shadow of W21-height ("χ = {p} generic") and W20-liftA ("W_2-liftable ⇒ char 0, empirical"). It is new in form, not in substance.
- W20-gadgets-theory and BARRIERS row 20 (von Staudt gadgets, Brylawski 1982, Bell–Funk–Kim–Mayhew 1802.10262) must be added to §1.
- New relative to the repo: the GR(9,r) computations, Möbius–Kantor as the char-3 minimal certificate, Corollary 1, and the PH-level c values.
- Literature (one web search): Honold–Landjev, Hall–Rao (arXiv 1302.4502) and Kreuzer's notes treat PH planes over chain rings. Kreuzer lists "characteristic numbers of finite Hjelmslev planes" as a topic. Nothing found directly stating "PG(2,p) is not a subplane of PH(2,Z/p²)". The novelty wording "not found in the literature I read" should become "not found; Theorem B is very likely folklore (von Staudt / Brylawski)".

## 4. REQUIRED edits

1. §0 item 2, §5 and the lead summary: "64 witness files" → "70 witness files (69 distinct; q13_cap5_illes_pisinger24 duplicates W16 PG2_13_cap5_s24_1)". Subsample range "p = 211..1229" → "p = 167..1229". Mention the 3 mod-r B-sets in the count.
2. Prop 3.1(c) and the §4 table header: say that rank 2n − 8 refers to the α-eliminated system of hj.py. J on (ξ, α) has rank 2n + 2|Λ| − 8.
3. §2 l. 125 and §4 l. 195: delete "explains the C = 3 UNSAT for Z/4" and the causal "because". Replace with "Theorem B rules out the Fano-section candidate; the C = 3 UNSAT itself is a (reviewer-confirmed) solver verdict".
4. §1 overlap: add W20-gadgets-theory, BARRIERS row 20 and W21-height as substantive overlaps. Mark Theorem B "solid; likely folklore (von Staudt chain, Brylawski characteristic gadgets)", not new.
5. Lemma T: add "special case of Prop 3.1(a)".
6. Möbius–Kantor: label "realisable over R ⇔ root of x² − x + 1" as "classical over fields; over GR(9,r) verified by computation (q = 3, 9, 27)". Do not label it solid.
7. Hesse-21 witness: "the Hesse 21-point configuration at p = 13" → "a 21-point set whose profile matches the Hesse 21-configuration (equivalence not checked)", in §0, the TRIED_LOG draft and the summary. Label "all three come from characteristic 0" as heuristic.
8. §5 l. 274: "excess 0 or 1" → "−1 to 1". Make the size ranges consistent (12–29 overall; 12–27 for the witnesses).
9. Prop N headline and summary: add "built from PH-incidence counts of a lift". Label Prop N "solid (elementary)".
10. The TRIED_LOG draft must carry items 1, 3, 4 and 7. Add "Reviewed (adversarial, review.md)".

No mathematical error was found that changes a verdict. All the required edits are about wording, labels or counts.

## 5. GO / NO-GO

**GO** for logging as a NO-route / barrier entry once the required edits are made. **NO-GO** as a route.
- The negative conclusion is robust and confirmed independently.
- ob(S) ≠ 0 holds for random sets and for the char-3 YES sets.
- ob(S) = 0 holds for the p = 11 cap-4 witness (Klein) and two other 21-point witnesses.
- The only rigorous char-p effects (Theorem B, Möbius–Kantor) need a (p+1)-point line or p = 3.

PH(2,Z/9) at C = 3 UNSAT was reproduced by the reviewer's own CaDiCaL encoding. PH(2,F_3[ε]) at C = 3 was not rechecked. Both remain "solver verdict, uncertified" (no DRAT).

SURVIVES AS ROUTE TO PROOF: no — ob ≠ 0 is generic (random and char-3 YES sets, independently confirmed) and ob = 0 occurs for the p = 11 cap-4 witness, so the class separates neither primes from 3^r nor blocking from random sets; counting identities cannot see it, and its only rigorous char-p effects (Theorem B, Möbius–Kantor) live at (p+1)-lines or p = 3.
