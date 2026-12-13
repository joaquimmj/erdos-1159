# Adversarial review: wave 55, BR-7 completion functionals (`memo.md`)

Reviewer: independent adversarial review, 2026-12-13. About 5 core-minutes at nice 19 on one core. Own code is in the session
scratchpad and not stored in the repo. It uses its own GF(9) (x² = 2) and GF(27) (x³ = x + 1), its own PG(2,q)
incidence, and HiGHS via scipy `milp`. Repo files checked: BARRIERS_INDEX rows 40, 63, 118, 121, 134; TRIED_LOG
(W51-gap-audit, W31-directions, W42-*, W47-C3-deepen); the wave-51 memo BR-7 brief; the W55-D3 memo and its review.
Literature checked: Szőnyi–Weiner, arXiv:1901.09649 (JCTA 2018), Thm 1.1.

## Verdict

- **GO** as a closure memo for BR-7 once the required edits are made. **NO-GO** as a route.
- The negative conclusion holds. Every exact value I recomputed matches the memo.
- Three things are overstated:
  - **Novelty.** Prop 0, Prop D2 and Prop F3(b) are repeats or classical.
  - **F3.** The F3 "witness = DM" comparison holds by construction.
  - **q = 27.** The F2 char-3 kill at q = 27 has no controls behind it.

## Per-claim verdicts

| # | Claim | Verdict | Notes |
|---|---|---|---|
| 1 | Prop 0: at primes σ ≥ 0 for every object, so a BR-7 lemma "σ(Y(S)) < 0" is equivalent to NO | CONFIRMED (trivial), **REPEAT**, **mislabelled** | Repeats W55-D3 Prop 1 (whose review calls it a repeat of W51 Prop B and W37 Result A) and W31 Prop 2.1 (BARRIERS row 63: the direction lemma ν ≥ (p−1)/2 is equivalent to NO). The W55-D3 review's objection (claim 3) applies unchanged: every last step of a proof by contradiction is "equivalent to NO", so Prop 0 alone does not show circularity. **Szőnyi–Weiner is not prime-only.** arXiv:1901.09649 Thm 1.1 holds for all q = p^h > 17. Also, F3's δ_SW is a distance with no threshold f(p), so Prop 0 does not literally apply to F3 as measured. |
| 2 | Prop T: a covering subset of T₁(S) has ≥ \|S\| lines in every plane | CONFIRMED (one line) | It is tight on every witness where T₁ covers (q7: 4 = 16 − 12; Klein: 3 = 21 − 18; p = 19: 20). The W-vs-DM gap on T₁ has the witness *farther* from Blokhuis-tightness than DM. That is the wrong direction for a route, so the "gap" never threatened the kill. Say so. |
| 3 | Prop D2: for q = 3^h, the graph of x³ determines exactly the nonzero squares, so σ_dir((q−1)/2) = −4 | CONFIRMED (own code at q = 9, 27: 4 and 13 directions, equal to the set of squares) and **CLASSICAL** | (a³ − b³)/(a − b) = (a − b)². This is the standard Rédei-type example x^p with (q−1)/(p−1) directions (Blokhuis–Ball–Brouwer–Storme–Szőnyi 1999; Ball 2003). It is also in the repo: W31 (row 63: "x³-completion q = 27: ν = 14") and the W35 3^r mechanism. The exact value −4 depends on the cap \|U\| ≤ q in the definition. |
| 4 | Prop F3: (a) δ_k ≥ #{n_L ≢ k}/(q+1); (b) Θ(q) at p > C; (c) δ_SW(NT) ≤ 3; (d) δ = 0 if all loads ≡ 1 | (a), (c), (d) CONFIRMED; (b) **REPEAT** | (b) is W47 Prop 3.1 (N − t_j ≥ N/(C−1)²) divided by q+1, and the same fact as W42 Prop D / Cor D1. W42 Cor D1 (for p ≥ 2C⁴ the number of non-k lines exceeds √(p/2)(p+1), so SW Thm 1.1 never applies) is the actual SW-side kill and must be cited. (c): three vertex changes 0→2, 0→2, 1→2 give the sum of three lines, ≡ q+3 ≡ 3 on the sides. Checked. |
| 5 | F1 small classes at primes: W = DM within 0–2 (q7 T₂–T₄: 1, 3, 2) | CONFIRMED at q = 7 (own MILP: β = 4, 2, 2, so σ_add = 1, 3, 2); count "39 of 41" UNVERIFIED | Klein T₃ and D differ by 3 (19 vs 16), with DM unmatched (L1 = 56). The text says both "0–2" and "0–3". Reconcile. |
| 6 | F1 dense classes: σ_in = 0 at p = 7 and −2 at q = 9 for all sets | CONFIRMED from outputs | At q = 9 the value −2 is Bruen's bound q + √q + 1 = 13 for square q, a classical fact. Say "Bruen", not just "density". |
| 7 | S_A(27): D = NT exactly; σ_add(T₃) = 12 from two near-full pencils | CONFIRMED (own code: D equals NT as sets at q = 9 and 27; T₃ ∪ {x = 0, y = 1} is a nontrivial dual blocking set of 54 lines, so σ_add ≤ 12, and it equals 12 by the memo's exact MILP) | The memo calls this "reproduced in kind" (NTm gives 19, not 12). The two-pencil sub-near-triangle reproduces the value **exactly**: σ_add = 2(q−1) + 2 − 1.5(q+1) = q/2 − 1.5 in every plane (3 at q = 9, which matches the output). Use this exact control. |
| 8 | Baer(9): σ = −2 reproduced by DM; a 13-line set with degrees in {1, 4} is a dual Baer subplane | CONFIRMED (counting: 13 points of degree 4, each line meets 4 of them, so it is a subplane of order 3, the closure of a quadrangle, hence Baer) | This makes **DM degenerate here**: the control is the witness up to collineation. "DM reproduces" is no evidence of randomness. The same holds for F3 Baer DM = 0 (load histogram {1: 78, 4: 13} forces a Baer subplane). Say this explicitly. |
| 9 | F2 primes: W = RW = DM (Klein 0/2/2; p = 13 W ≥ DM) | CONFIRMED from outputs; **method caveat** | The script excludes collinear U only on lines with > 2N − 3 points of A. Collinear U of size ≤ 2N − 3 (up to C) are allowed, so the computed σ_dir can be *below* the true value (pulled toward 0) whenever N ≤ (C+3)/2. This compresses differences in the nonnegative range at N = 4, 5. Only 4 lines ℓ are sampled. Partial **repeat** of W31 (ν ≤ 3 on ~3,300 prime flags); cite it. |
| 10 | F2 char 3: q = 9 violations reproduced in sign by all controls; S_A(27) −4 by Prop D2 | q = 9 CONFIRMED but **uninformative**; q = 27 **kill not established by controls** | At q = 9 Szőnyi's theorem does not apply and every set violates, so q = 9 cannot discriminate. At q = 27 no controls were computed. The kill there rests on "the violation is the defining construction (D2)", not on the pre-registered NT/DM criterion. Relabel it. |
| 11 | F3: witnesses at RW/DM level at primes; NT = 3 "the smallest value of any set tested" | **Comparison tautological**; "smallest" **FALSE** | Only counting bounds are compared at primes. cb is a function of the load histogram alone, so DM (which matches that histogram) has the same cb by construction. No exact δ_SW is known at any prime (the q = 7 ILP gave [6,57], and its lower bound 6 > 5 is not used). The lower bounds 20, 15 at p = 29, 23 are below q + 1 − C = 25, 19, so they do not even place the witnesses "far". Baer, unital and DM-Baer have δ = 0 < 3 at q = 9, and S_A(9) and S_A(27) have lower bound 3. "NT smallest" holds at primes only, and only for the bounds. |
| 12 | ROUTE TO PROOF: no | CONFIRMED | Prop 0 (repeat) plus the absence of any structure step. No measured witness is closer to tightness than its control at a prime. |

## Hygiene

- `out/f3_ilp_attempt_q7.txt` ends in a Python traceback (`best` is None when every residue times out). Either fix
  `f3_szonyi_weiner.py` (skip when best is None) or note the crash in the memo §7.
- The memo's §7 command for F3 (`11 20`) does not match the reported "180 s" run. State the actual time limit.
- Nothing is committed (the directory is not under git here). Scripts use relative paths to the W32 data and the
  drafts witnesses; both exist.

## REQUIRED edits

1. **Novelty.** Delete "none was found in the repo or the literature read" for Prop 0, D2 and F3. Write:
   - Prop 0 = repeat of W55-D3 Prop 1 / W51 Prop B / W37 Result A / W31 Prop 2.1, with the W55-D3 review's
     "overstated interpretation" caveat;
   - Prop D2 = the classical x^p Rédei example (BBBSS 1999), already in W31 and W35;
   - Prop F3(b) = W47 Prop 3.1 / W42 Prop D, and cite W42 Cor D1 as the SW-side kill;
   - only Prop T, F3(c) and the exact two-pencil value σ_add = q/2 − 1.5 are not found elsewhere, and they are trivial.

   Apply the same change in the TRIED_LOG draft.
2. **Szőnyi–Weiner label.** It is not a "prime-only bound": Thm 1.1 of arXiv:1901.09649 holds for q = p^h > 17.
   Fix §0 and §2, and say that F3's δ_SW has no f(p), so Prop 0 applies to it only through W42 Cor D1.
3. **F3 reading.** Replace "witnesses at RW/DM level" with "only histogram-determined counting bounds compared; DM
   equal by construction; no exact prime value". Remove "NT smallest of any set tested", or restrict it to prime
   planes and lower bounds. Report the q = 7 lower bound 6.
4. **DM degeneracy.** State that for Baer(9) (F1 T₄ and F3) the L1 = 0 DM control is forced to be a Baer subplane, so
   it is not an independent control. The −2 is Bruen's bound.
5. **S_A(27) T₃.** Replace "reproduced in kind (NTm 19)" with the exact two-pencil control (σ_add = q/2 − 1.5 = 12).
6. **F2.**
   - q = 9 is uninformative, because the theorem fails for every set.
   - At q = 27 no controls were run. Label that cell "explained by construction (D2), not control-killed".
   - Add the collinear-relaxation caveat (computed σ_dir ≤ true σ_dir for N ≤ (C+3)/2) and the 4-line sampling caveat.
   - Cite W31.
7. **Prop T direction.** Note that the T₁ gap has the witness farther from tightness than DM, so it was never a
   candidate signal.
8. **F1 count.** Reconcile "39 of 41 within 0–2" with "0–3" and with Klein T₃/D (difference 3, DM unmatched).
9. **Hygiene.** Note or fix the f3 traceback, and correct the §7 F3 command/time limit.

## Final

SURVIVES AS ROUTE TO PROOF: no — the BR-7 lemmas are NO-equivalent at primes (a repeat of W31/W51/W55-D3); no prime
witness is closer to completion-tightness than its control; the char-3 signals are Bruen's bound, the classical x³
Rédei example and the 4 ≡ 1 (mod 3) mechanism; the F3 prime comparison holds by construction and SW is vacuous at
primes by W42 Cor D1.
