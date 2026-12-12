# Adversarial review — W35-pseudorandom (wave 35, pseudorandomness / TCS lens)

Reviewer scope: memo.md, scripts/, data/. Independent code (own GF(p^r) built from scratch, own line enumeration, no import of the memo's gf.py) in a separate working directory outside the repo; about 4 CPU-min at nice 19 on one core. arXiv IDs checked against arxiv.org (titles and abstracts). TRIED_LOG.md, BARRIERS_INDEX.md, PRIOR_ART.md, the dossier and the wave-26/30/31/32 memos were grepped for repeats.

## 1. Independent reproduction

| Item | Memo | Reviewer (independent code) | Verdict |
|---|---|---|---|
| Prop. 2.1 load formula vs brute force over all lines of PG(2,q) | agrees at q = 9, 13, 27, 31 | agrees at q = 9, 13, 27, 31 (3 random A each, K = 2..5) | CONFIRMED |
| Exact family optimum (0 ∈ A', S∞ = {(∞)}) | 4 / 6 / 8 / 8 at q = 9 / 13 / 27 / 31 | 4 / 6 / 8 / 8; per-K counts of blocking A' identical (q = 27: 0, 0, 0, 468, 8905, 55562, 218218; q = 31: 0, 0, 0, 500, 13965, 113106, 548835) | CONFIRMED |
| S∞ = {(∞)} is optimal within the family | implicit | proved: Σ_β L(β) = Kq so max L ≥ K; with S∞ = {(m₀)} the cap is max(K, maxL + 1) ≥ max(K + 1, maxL); any β with L(β) = 0 forces q slopes into S∞ | CONFIRMED (add the one-line argument) |
| Search witnesses p = 61, 101, 199, 307, 401, 461, 499 | caps 8, 10, 10, 10, 10, 12, 12 | recomputed from the listed A' with the 1-D formula: same caps, min L ≥ 1; full-plane brute force at p = 61 and 101: loads in [1, 8] and [1, 10] | CONFIRMED |
| Bruen–Fisher {±x³} histogram, q = 27 | {1: 469, 2: 26, 3: 26, 4: 208} | identical; all loads of PG(2,27) in [1, 4] | CONFIRMED |
| Same lists at q = 9, p = 31, 101 | P(0) = 0.198, 0.146, 0.118 | identical histograms | CONFIRMED |
| F₃-subspaces A' at q = 9, 27 | q = 9: some lines cap 4, others cap 5; q = 27: lines min load 0, planes cap 12 | same | CONFIRMED |
| Lemma W constant: Σ_{t≥2} C(n,t)(t−1) = n2^{n−1} − 2ⁿ + 1; positivity when n2ⁿ ≤ √q; x ∈ B contributes ≤ 1/2 | as stated | re-derived | CONFIRMED |
| n_q values (2n_q = 2 for q < 64; 4 for 64 ≤ q < 576) | as in table | re-derived | CONFIRMED |

No counterexample to any computational or algebraic statement was found. The problems are all in novelty, comparison and wording.

## 2. Per-claim verdicts

**Dictionary, Props 1.1–1.5.** CORRECT, and elementary restatements. Prop. 1.3: "weak (2, C) subspace design = C-arc condition" is fine. Prop. 1.4: the evasive-set constructions are bounded-degree in d = 2, so AGY applies; agreed. Novelty: viewpoint only.

**Prop. 2.1 / Cor. 2.2 (parabola pencil = Paley domination with bounded degree).** CORRECT (independently verified). **NOT NEW in the repo.** W31-ultra-approx memo, Prop. 4 (line ~178), already says: "S must be {O} ∪ ⋃_{c∈A} P_c … Blocking means 2A + (squares ∪ {0}) = F_p, a dominating set in the Paley graph, which by Weil needs |A| ≥ (1/2 − o(1)) log₂ p". TRIED_LOG (line ~2083) also lists "an approximate Paley-domination lemma" as an untried variant. The literature has it too: Szőnyi 1992 (Combinatorica 12) uses parabolas with a_i − a_j non-squares (Paley independent sets), cap ≈ 2k (dossier C04, RESEARCH_BRIEF l.132). Only the explicit upper half of Cor. 2.2 ("bounded degree into A'": L = 2·deg + [β ∈ A']) is a small addition. The memo's scope sentence "TRIED_LOG.md and BARRIERS_INDEX.md contain no entry on … Paley e.c./domination" is **false**.

**Theorem 2.3 (cap ≥ 2n_q).** PROOF CORRECT. **Mostly a repeat.** The K-part (K ≥ n_q + 1, i.e. parabola unions need ≥ (1/2 − o(1))log₂ q curves) is W9-construct-C1 Lemma L5, which TRIED_LOG records as "known (Szőnyi 1992, Ughi 1988, Asgarli–Ghioca–Yip 2025)". It is also W31-ultra-approx Prop. 4, and W26-ergodic-bands for interval bands ("Rigorous for quadratic φ: Weil gives runs of non-values ≈ ½ log₂ p, hence empty windows"). The same Weil template appears as W13-kestenband Lemma W and as the polar Schreier sets (BARRIERS_INDEX row 62). What is new is only the ε ≡ +1 step, which gives the cap 2n_q instead of n_q + 1: a factor 2 from the same lemma. "Quantifies AGY" is not new either: AGY already gives "≥ c₀ log q conics needed" (RESEARCH_BRIEF l.134).

**"Asymptotically worse than random" (Summary 2, §2.2 remark 3, §6, lead summary).** **UNSUPPORTED; must be removed or rewritten.** (i) The figure "1.05 ln p" is, per TRIED_LOG l.2413, an affine-fit slope of a first-moment *existence* model. Its local slopes rise from 0.97 to 1.60, so they exceed 1.44 at the top of the fitted range. The plain-model threshold is about e·ln p. (ii) Actual random and greedy constructions in the repo have caps of about 2.2–2.3 ln p and 1.75–2.04 ln p (W1-B02-greedy), which is *above* log₂ q ≈ 1.44 ln q. (iii) The comparison sets a proven lower bound for the family against a heuristic, fitted existence level, and that is not a theorem. Correct statement: "The family lower bound log₂q(1 − o(1)) exceeds the fitted first-moment slope 1.05 ln p but not its local slopes (up to 1.6), and it lies below the caps that random and greedy constructions actually reach. It does not show that the family is worse than random." The family data (8–12 against repo ≤ 8–9) are the only evidence that the family is weaker than the best known witnesses, and that evidence is empirical.

**"Closes open item 22 for quadratic f".** TRUE AS A STATEMENT, BUT NOT DUE TO THIS MEMO. It already follows from L5 (known) or W31 Prop. 4 for every A, and W26-ergodic-bands proved it for interval bands. Reword as "records that the quadratic case of item 22 is already settled by W9-C1 L5 / W26-ergodic-bands / W31-ultra-approx Prop. 4 (Szőnyi, Ughi, AGY); Thm 2.3 sharpens the constant to cap ≥ 2n_q". The item-22 note in TRIED_LOG may then be updated.

**Abbott–Liu identification.** Labelled heuristic; fine. The repo supports it: PRIOR_ART and RESEARCH_BRIEF describe AL2 as "unions of parabolas chosen by quadratic residues". Keep the heuristic label, since AL is unread. The Graham–Ringrose remark needs care. GR bound the *least non-residue*, which gives a run of *residues*. A run of *non-residues* of that length follows for p ≡ 3 mod 4 (multiply by −1). Say "for infinitely many p ≡ 3 mod 4 (GR, with the congruence imposed)" or label it heuristic.

**Double-line pencils, higher degree.** Labelled sketch or heuristic; fine.

**§2.3 (q = 9 F₃-line).** CONFIRMED. Fine as data.

**§2.4 table.** Data CONFIRMED. Wording errors:
- Lead summary: "Every value is above the repo's existing witnesses". **False at p = 61**: the family gives 8 and the repo has ≤ 8, so they are equal.
- The column "known c or repo best" has q = 13 → c = 5. This relies on the repo's q = 13 cap-4 exclusion (PRIOR_ART still calls q = 13 "the smallest undecided order"), so cite the source.
- The "Exact rows: … all K ≤ 7" note is only K ≤ 6 for q = 9, 13. That is still sufficient, but say so.

**Prop. 3.1 (Bruen–Fisher as subspace-polynomial word).** Statement CORRECT, confirmed. **The proof has a gap and the summaries misstate the result.** For m ≠ 0, b = 0 the two graphs share (0,0), so the agreement is 3, not 1 or 4: 26 lines at q = 27. Summary 3 and the lead summary say "every line gets agreement in {1, 4}", but the histogram shows 2 and 3 as well. Also, "x³ − mx is a permutation exactly when m is a non-square" must read "exactly when m is not a non-zero square" (m = 0 also gives a permutation). **Not new in the repo.** The same F₃-linear argument is in W30-sumproduct (memo l.92, 157), W30-incidence review (l.13–14: "x³ ∓ a·x is F₃-linear … −1 is a non-square for r odd") and W32-vosper-critical Prop. K ({load ≥ 3} = Im(x³ ∓ mx)). Cite them. The only new element is the coding-theory name.

**Literature attribution in §3.** All 13 arXiv IDs exist with the stated titles. 2610.15815 is about *binary* extension fields, and its abstract says the method uses BCH weight enumerators and quadratic forms, not subspace polynomials. "Exactly the algebra behind … 2610.15815" is therefore an overstatement: say "the same low-vs-prime characteristic dichotomy". The subspace-polynomial attribution is fair for BKR; for 2611.07607 it was not verified (abstract only). 2609.05870 explicitly extends to bounded-input-list recovery, but it needs slack γ, so agreement must be at least γn. The memo's regime statement is correct.

**Prop. 4.1.** The count is CORRECT. **The lead summary drops a hypothesis.** "≥ 4q²/C²" needs s ≥ 2q, which is not known for general C. The standard variance count gives s² − (C(q+1)+1)s + C(q²+q+1) ≤ 0, i.e. s ≳ q(C − √(C² − 4C))/2. That equals 2q only at C = 4 and tends to about q(1 + 1/C) for large C. Use the unconditional form s ≥ q + 1 (the lines through a point off S partition S), giving ≥ q(q+1)/(C(C−1)) > q²/C² lines of load ≥ 2. The conclusion (Θ(q²/C²) lines with agreement ≥ 2) survives. The point itself is fairly obvious: no list-decoding bound was ever going to apply at agreement O(1).

**Heuristic 4.2 and the transfer table.** Labelled heuristic or bookkeeping; acceptable. They restate the repo-wide "intermediate scale" barrier (W30-lit-typeset row 58) in TCS language.

**Untried variant "zero-error two-sided list recovery via hidden derivatives at agreement O(1)".** This is a likely repeat. A multiplicity or derivative polynomial-method attack on lines with O(1) agreement in PG(2,p) is the Rédei polynomial with multiplicities, G_m = ∏(T − c)^{x_{m,c} − 1}. That is Lemma Δ / Szőnyi–Weiner, and the wave-32 "general-p transfer of the q = 13 cap-4 proof" (BARRIERS_INDEX row 75) is a no-route verdict on it. The memo should say that this variant must first be compared with Lemma Δ and BARRIERS_INDEX row 75. As written it looks like a fresh lead, but it is the repo's own exhausted tool under a new name.

**Hygiene.** Scripts are present and reproduce; no files are in git; compute is within budget. Small issues: data/pencil_search.txt contains a stray "Terminated" line, and the p = 461 witness (cap 12) is in data but not in the table. Labels are mostly used, but "New barrier (solid)" in the lead summary must become "known + factor-2 sharpening".

## 3. REQUIRED edits

1. Novelty and scope: delete "contain no entry on … Paley e.c./domination". Cite W9-construct-C1 L5 (known: Szőnyi 1992, Ughi 1988, AGY 2510.15332), W31-ultra-approx Prop. 4 (Paley domination), W26-ergodic-bands (quadratic bands, Weil) and W13 Lemma W / BARRIERS row 62. Relabel Prop. 2.1 / Cor. 2.2 / Thm 2.3 as "known reformulation + factor-2 sharpening (cap ≥ 2n_q instead of ≥ n_q + 1)". Replace the §5 sentence "Novelty … not found in the repo" accordingly.
2. Remove "asymptotically worse than random" and "provably worse than random" everywhere (Summary 2, §2.2, §6, TRIED_LOG draft, lead summary). Use the corrected statement in §2 above.
3. Item 22: reword as "already settled by L5 / W26 / W31; Thm 2.3 sharpens the constant".
4. Prop. 3.1: fix the proof (case b = 0, agreement 3; the m = 0 permutation) and fix the summaries ("agreement ∈ {1, 2, 3, 4}, never 0"). Cite W30-sumproduct, W30-incidence and W32-vosper-critical Prop. K as prior repo derivations.
5. Prop. 4.1 / lead summary: state the unconditional bound > q²/C², or keep "for s ≥ 2q" explicit.
6. §2.4 / lead summary: "above the repo witnesses" becomes "equal at p = 61, above at p ≥ 101". Cite the source for c(13) = 5. Fix the "K ≤ 7" note.
7. §3 literature: downgrade "exactly the algebra behind 2610.15815" to "the same characteristic dichotomy" (2610.15815 is binary and uses BCH/quadratic forms).
8. Untried variant (hidden derivatives at O(1) agreement): add "compare first with Lemma Δ (Rédei with multiplicities) and BARRIERS_INDEX row 75; likely a repeat".
9. Optional: add the one-line proof that S∞ = {(∞)} is optimal in the family; GR remark restricted to p ≡ 3 mod 4 or labelled heuristic.

## 4. GO / NO-GO

- Filing as a TRIED_LOG entry: **GO after the required edits**. Data and proofs are correct and reproducible. The dictionary is a useful index entry for future TCS-flavoured proposals, so they are not repeated.
- Filing Thm 2.3 as a "new solid family barrier" in BARRIERS_INDEX: **NO-GO**. At most a one-line addendum to the existing L5 / W31 Prop. 4 row: "cap ≥ 2n_q (factor 2)".
- Further compute on parabola pencils or Paley bounded domination: **NO-GO**. The family is covered by known theorems, and the data are 0–3 above the repo witnesses.
- As a route to a proof: **NO-GO**.

SURVIVES AS ROUTE TO PROOF: no — every algebraic and computational claim reproduces, but the only new mathematics is a factor-2 sharpening of a known Weil bound (L5 / W31 Prop. 4, Szőnyi–Ughi–AGY), Prop. 3.1 repeats W30/W32, "worse than random" is unsupported, and the one NO-direction suggestion (zero-error list recovery via hidden derivatives) is NO itself, reached through the repo's already-exhausted Rédei-with-multiplicities machinery.
