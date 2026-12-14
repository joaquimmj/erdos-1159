# Adversarial review: W33-synthesis (memo.md, scripts/, out/)

Reviewer compute: about 12 CPU-minutes, 1 core, nice 19. My own scripts are in the reviewer scratchpad (thin.py,
thin2.py, verify.py, tg.py, me.py). They are not added to the repo. Nothing outside this file was edited, and nothing
was committed.

## 1. Per-claim verdicts

| Claim | Verdict | Notes |
|---|---|---|
| Theorem E as quoted (AGY Thm 3.2, Entin) | **confirmed as quoted** | I re-read AGY arXiv:2510.15332v2 Thm 3.1/3.2 on arXiv. The statement, the hypotheses (reflexive, geometrically irreducible components, lines not tangent, error O_{d̃}(q^{-1/2})) and the remark "p > d ⇒ reflexive" match the memo. AGY assert no separate full-product-monodromy statement; it is built into Entin's formula. Entin was not read (the memo says so too). |
| Lemma 3.1 (der(d)/d! ≥ 1/3, equality at d = 3) | **confirmed** | Recomputed: 0.5, 0.333, 0.375, 0.3667, 0.3681, ... |
| Lemma 3.2 (Closure Lemma) | **confirmed (solid mod Entin), not new** | I re-derived the proof. Bézout for non-F_p-components, line components into E, and the count (3^{-k}p/2 + k(C+D²))(p+1) < (3^{-k} − c p^{-1/2})p² all hold. It needs the O_{d̃} constant to be uniform over all curves of degree ≤ kD, which AGY's statement gives. p₁ depends on C (the memo says so; the lead summary writes p₁(k,D)). **Repeat:** the same split (rational lines / non-geometrically-irreducible via Bézout / reflexive via Entin, AGY Thm 3.2) is W1-A01-defin (TRIED_LOG §1, "Theorem: definable cap-C set misses ≥ δq² lines"). The only addition is the exceptional set E, which is a one-line extension. |
| Prop 3.3 and vacuity | **confirmed, tautological** | S*(C) ⇔ NO_C at large p. "NO reduces to S*" is therefore a restatement, not a reduction. The memo concedes this in §3.3, but §0 item 4, the ROUTE line and the lead summary still present it as "reduces NO to a single missing step". |
| S* as an inverse statement | **not new** | The W30-dichotomy untried variant (TRIED_LOG, W30-dichotomy) already reads: "An inverse theorem for (k,C)-arcs of size ≥ εp in PG(2,p) for bounded C: 'ε-close to a union of bounded-degree curves or torus orbits'". That is S*⁺. W28-p3-char0 also lists "robust Thm 5 (most points on a bounded-degree curve)". Neither is cited. |
| Lemma 2.1 (characteristic filter) | **confirmed** | Follows from W33-type1n Thm A/B (reviewed GO). The citation for c(PG(2,3^r)) = 4 should be type1n Thm A (p = 3) plus the moment lower bound, not "W25 and two-graph sets": W30-sumproduct notes that the two-graph sets are (1..4)-sets only for r odd. |
| Lemma 2.2 (centre filter) | **confirmed (restatement)** | Correctly attributed to W32/W33-sdp. |
| Map F1–F7, "H2 reduces to H1" | **heuristic, acceptable** | "in practice" is the right qualifier. The table rows match the cited barriers. |
| Observation 3.4 | **confirmed for the listed families** | y = x^Q and conics in char 2 are strange, hence non-reflexive. The "because additive root sets are subspaces" explanation is heuristic wording. |
| Prop 3.6 (as stated, S = Γ(F_p) exactly) | **confirmed** | The σ_alg table was recomputed. |
| **Consequence of 3.6: "algebra is a handicap at primes; no extremal/variational principle can produce S\*"** | **REFUTED as an argument** | S\* covers *subsets* S ⊆ Γ(F_p) ∪ E, not only full curve sets. Subsets of k > K/3 curves can have loads ≤ K while their skew fraction is only bounded below by 3^{-k}, far under σ_alg(K). Independent test (thin2.py): unions of k random general cubic graphs y = f_i(x) at p = 307, greedily thinned to all loads ≤ K, with add-back and swaps. **K = 12, k = 7: skew fraction 0.0007–0.0008 (two seeds), below m₁₂ = 0.0016 and 16× below σ_alg(12) = 0.0123.** K = 12, k = 6: 0.0017–0.0018 (≈ m₁₂). K = 9, k = 5: 0.023 (< σ_alg(9) = 0.037, > m₉ = 0.011). At p = 503 (shorter run), K = 12, k = 7: 0.0019. Asymptotically the only lower bound for such subsets is 3^{-k}, which drops below m_K once k ≳ 0.5K. So S\*-structured sets are **not** provably worse than random-like ones, and the "no extremal principle" conclusion is unsupported. The σ_alg/m_K ratio table compares the wrong class. |
| m_K table | **reproduced** | An independent SLSQP solve gives 0.1844 (2.26), 0.0628 (3.50), 0.0108 (5.46), 0.0016 (7.52). It remains a heuristic reference. The max-entropy law h_k ∝ e^{ak+bk²}/k! is already in W30-dichotomy (fit to witnesses) and W1-A06 H5. Only the min-over-μ table is new. |
| Gibbs form G_K | **heuristic, not new in substance** | The W30-dichotomy untried variant reads "a local Gibbs model with h_k ∝ … per line". The memo should cite it. |
| Two-graph skew data (out/eta.txt) | **reproduced** | Independent code gives 0.1332 / 0.1078 / 0.1154 at p = 29 / 101 / 233. At q = 27 (own GF(27)), every non-square ν gives 0 skew non-vertical lines and max non-vertical load 4. Square ν gives 156 to 234 skew lines and loads up to 6. At primes the set is not cap 4 (max load 5–6); the memo's table shows this. |
| Curve-cover and κ data | **plausible, weak** | The detection limits are honestly stated, and the kr:3 positive control failed, as the memo reports. The reading "k(C) or p₀(C) must grow so fast that S\* is vacuous at witness primes" overreaches: only k ≤ 2, D ≤ 3 was tested. The sentence "3^{−k}p/2 < s/2 forces k ≥ log₃(p/s) + O(1), which holds trivially since s ≈ Cp" is garbled (log₃(p/s) < 0). |
| SAT shapes A/B | **witnesses confirmed; bookkeeping errors** | Independent load check: shape A (11,5): 23 points, loads 1..5, pencil at O = {1, 3×11}. Shape B (9,4): 18 points, loads 1..4, pencil at O = {1, 2, 3×8}. Errors: (i) out/sat_pencil3.txt also has shape A q = 9 KILLED, which the memo omits. (ii) The memo says "within 60 s" but the log uses a 75 s external kill. (iii) §0 item 9 and the lead summary say shape B has "every line but one" of load 3, but shape B has two lines through O not of load 3. **Partial repeat:** W33-type1n Prop F already ran SAT on the looser "Boros shape" at primes (1 or 2 affine points per vertical line). It found SAT at p = 7, C = 4 (12 points), p = 11 and 13 at C = 5, and p = 13, C = 6 with exactly 2 per vertical line. Its reading: the shape "does not separate primes from prime powers at SAT scale". Not cited. |
| Attack 1 (fixed characteristic) | **sound idea; repo status wrong; detector gap** | It is not true that "only one q = 27 cap-4 set exists". W25-nondesarguesian enumerated all 27³−1 additive two-graph sets at q = 27, and type1n Thm A gives cap-4 sets at q = 81, 243. Unconstrained search at q = 27 does seem untried; W30-sumproduct did CP-SAT at q = 25, 49, 121 only. Detector gap: at q = 81 the Q = 9 Thm-A sets lie on curves of degree 9, which curvecover.py cannot see. A "falsifier" there could be a false positive unless degree-Q additive graphs, or κ at the vertex, are checked. |
| Attack 2 | **partly tried (type1n Prop F)** | Still reasonable as certified shape A/B decisions. |
| Attacks 3, 5 | **untried, reasonable** | Attack 3's "θ = 1/2 trivial" bullet is fine. |
| Attack 4 | **near-repeat** | Of the W30-dichotomy Gibbs untried variant, as noted above. |
| YES table N1–N9 | **acceptable** | N8 is heuristic and labelled so. N1 is solid mod Entin. |
| Hygiene | **OK** | Scripts and outputs are present and consistent. pg.py is a declared copy. The 13-minute runaway SAT run is disclosed. No git action. |

## 2. REQUIRED edits

1. **§0 item 7, §3.6 "Consequence", §3.7 bullet 3, the ROUTE line, the TRIED_LOG draft ("so no extremal principle gives S\*"):**
   - Restrict the claim to full curve sets S = Γ(F_p).
   - State that subsets of Γ(F_p) are bounded below only by 3^{-k} and can beat m_K. Cite the reviewer test: p = 307, 7 cubic graphs thinned to loads ≤ 12, skew 0.0007 < m₁₂ = 0.0016.
   - Remove "no extremal or variational principle can produce S\*", or relabel it as an open question.
2. **Novelty and repeat citations:**
   - Closure Lemma = W1-A01-defin + E (call it "routine extension of W1-A01-defin / AGY Thm 3.1", not new).
   - S\*/S\*⁺ = the W30-dichotomy untried variant (and W28-p3-char0 "robust Thm 5").
   - Max-entropy law: W30-dichotomy and W1-A06 H5. Gibbs model: W30-dichotomy untried.
   - Pencil SAT: W33-type1n Prop F.
   - Remove these from the "Novelty" list, or qualify them.
3. **Tautology wording:** in §0 item 4 and the ROUTE line, write "S\*(C) is equivalent to NO_C at large p (vacuity), so this is a reformulation, not a reduction". Do not write "NO reduces exactly to S\*".
4. **§3.5 Reading:**
   - Delete or fix the garbled "k ≥ log₃(p/s)" sentence.
   - Replace "must grow so fast that the S\* parameters are vacuous at the witness primes" with "the data exclude only k ≤ 2, D ≤ 3 coverings at the witness primes (and not kr:3-type k = 4 structure, per the failed control)".
5. **SAT bookkeeping (§0 item 9, §5 item 2, TRIED_LOG draft):**
   - Add "shape A q = 9: no verdict".
   - Change "60 s" to "75 s external kill".
   - Fix the shape-B description: two lines through O are not of load 3.
   - Note that the looser Boros shape is SAT at (7,4) (type1n Prop F).
6. **Attack 1:**
   - Correct the repo status: W25 two-graph enumeration at q = 27, and type1n Thm A sets at 81, 243.
   - Add a degree-Q additive-graph detector (or vertex-κ) to the falsifier at q = 81, so that Q = 9 Thm-A sets are not miscounted as non-algebraic.
7. **Lemma 2.1 proof:** cite type1n Thm A (p = 3) + the moment lower bound for c(PG(2,3^r)) = 4 (r ≥ 2), not the two-graph sets, which are cap 4 only for r odd.

Optional:
- State that Theorem E's product formula carries the joint-independence (full product monodromy) content implicitly, and that it is taken from AGY's quotation.
- Write p₁(k, D, C) everywhere.

## 3. GO / NO-GO

**GO as a synthesis memo, after required edits 1–7.** The proofs that are claimed solid (Lemmas 2.1, 3.1, 3.2, Prop 3.3, Prop 3.6 as literally stated) survive. The witnesses and data tables reproduce independently. The main defect is §3.6: its "algebra is a handicap, so no extremal principle gives S\*" argument compares full curve sets, but S\* is about subsets, and thinned subsets of curve unions beat σ_alg(K) and even m_K at p = 307. Several "new" items repeat W1-A01-defin, W30-dichotomy and W33-type1n Prop F.

SURVIVES AS ROUTE TO PROOF: no — S\*(C) is equivalent to NO_C at large primes (vacuity), so the "reduction" is a reformulation with no mechanism; its prime side is the known W1-A01/AGY argument, and the memo's one structural argument about S\* (Prop 3.6 consequence) is refuted for the subset class S\* actually uses.
