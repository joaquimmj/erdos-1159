# Adversarial review: W44-sg-core-bounded-kelly

Reviewer: independent adversarial reviewer, 2026-12-13. Budget: 1 core, `nice 19`, about 20 CPU-min.

**Independent code.** I wrote my own prime-field PG(2,p) code. It shares nothing with `scripts/pg2.py`: it enumerates lines by dot product and uses a different SG encoding (y_l with s ≥ 3y, s ≤ 1 + (C−1)y). The scripts live in scratch only and are not part of the repo. No repo file was edited except this one.

Literature checked:
- Cohen arXiv:2508.21241 (abstract);
- Roulleau arXiv:2412.19334 (full text);
- Kühne–Szemberg–Tutaj-Gasińska arXiv:2401.14766 (abstract, plus its citation in Roulleau).

TRIED_LOG was checked against W4-fp-greentao, W20-bmy-liftA, W21-height and W28-p3-char0.

## Verdict summary

The negative conclusion survives. Several supporting claims are overstated, one stated consequence is false as written, and the novelty claims ignore both prior art and repo history. The most important new fact for this memo is that **(B) with C = 3 already has a non-Hesse sporadic at p = 11 (19 points).** It is known in the literature, and I reproduced it here.

## Per-claim verdicts

| # | Claim | Verdict |
|---|---|---|
| L1 | maxload ≤ SGcore ≤ \|S\|; when C = 3 and char ≠ 2, a non-collinear SG-free set has at least 9 points (STS, Fano needs char 2) | **Correct.** |
| P2(a) | G_p = {(x, x^p)} is SG-free, with lines meeting it in 0, 1 or p points | **Correct.** For r = 1, G_p is a line (out/linearized.txt, q = 7 gives {7:1}). Non-collinear examples need r ≥ 2. |
| P2(b) | Φ is SG-free, (q−1)/(p−1) points, lines meet it in 0, 1 or p+1 points, r ≥ 3 | **Correct.** The proof checks out: the kernel is an F_p-space of dimension ≤ 2, and there is a degree-p² < q argument. |
| P2 consequence | "(B) is false whenever C ≥ p (p odd) or C ≥ p+1" (TRIED_LOG draft) and "the correct statement is (B′)" | **WRONG as written.** (B) is stated over *prime* fields. There G_p and Φ are collinear or do not exist. For p ≤ C the whole plane has at most C²+C+1 points, so (B) is trivially true at those primes. The linearised families only show that the **extension of (B) to F_{p^r}** fails when char ≤ C. (B′) is a different and stronger conjecture, not a "correction" of (B). |
| P2 / P3 novelty | "linearised families … cubic-subgroup characterisation … not found in the literature read" | **PRIOR ART.** Roulleau, arXiv:2412.19334 (Dec 2024), Thm 1: for every power q of 3, the q points of the smooth part of the cuspidal cubic y²z = x³ over F_q have dual arrangement with only triple points. That is exactly G_3 / Prop 3 in char 3. The same paper gives the char-2 version, C_{2^n−1}: the nonzero points of F_{2^n} on the cuspidal cubic. Its sizes equal those of Φ at p = 2, and it is matroid-isomorphic to the KSzT char-2 series (arXiv:2401.14766). Only the odd-p, (p+1)-rich Φ may be new. Prop 3 (3T = 0) is classical in spirit, as the memo itself admits. |
| P3 | A subgroup T of an irreducible cubic is SG-free iff 3T = 0; off char 3 this gives at most 9 points | **Correct** for subgroups. I checked the coset case too: x+H is SG-free iff 3x = 0 and 3H = 0, so the 9-point bound still holds. The sentence "makes rigorous … for cubic-supported sets" **overclaims**. Arbitrary SG-free subsets of a cubic are not shown to be cosets. Restrict it to subgroups and cosets. |
| T4(a,b) | Lefschetz and Chebotarev transfer | **Correct.** Minor: D must include the *norms* of the nonzero determinants, not just the determinants. |
| T4(c) | (B) ⇒ M_C(ℂ) ≤ f(C); M_C(ℂ) < ∞ is open | **Correct, but not new.** For C = 3, M_3(ℂ) < ∞ is the dual of Urzúa's Question 3 (complex arrangements with only triple points). The repo already records this as W4-fp-greentao Prop A. The Lefschetz transfer and the char-0 question Q (≤ 4 per line) were analysed in **W28-p3-char0**. Both must be cited. The memo's "mirrors W4 Prop A" understates this: for C = 3, Theorem 4(c) *is* W4's obstruction. |
| P5 | Hirzebruch filter: (3/4)t_3 ≥ n + Σ(k−4)t_k for liftable sets | **Correct.** This is the 1986 inequality, and Bojanowski's stronger version implies it. I re-checked all 8 table rows, including Σ C(k,2)t_k = C(n,2). **Repeat:** W20-bmy-liftA already ran a Hirzebruch liftability census (721 sets: "every violator non-liftable"). Cite it. **Incompleteness:** the filter does not detect every non-liftable set. The 19-point F_11 STS below passes it (42.75 ≥ 19). |
| 2.1 | Cores of q9/q27 YES sets and p11..19 witnesses | **Reproduced** with independent code for p = 11, 13, 17 and 19: 21 {3:28, 4:21}, 5, 5, 9 {3:12}, all OPTIMAL. |
| 2.2 | Cap-5 witnesses p = 19..43, "63/63 OPTIMAL" | **Values correct**, but **coverage is misreported.** At p = 19 the run took only the first 20 of the 78 W16 files, in alphabetical order, and none of the 179 (p = 13), 119 (p = 17) or 2 (p = 11) W16 witnesses. I ran all 78 p = 19 files and the 2 p = 11 files myself, all OPTIMAL: p = 19 gives 9 ×39, 5 ×38, 45 ×1 (only s45_1 is Wiman); p = 11 gives 5 ×2. So the conclusion survives, but the memo must state the sampling. The p = 13 and p = 17 W16 sets remain untested. |
| 2.3 | p = 113 core = 21 "proven (60 s run: k = 22 INFEASIBLE)" | **UNLOGGED / NOT REPRODUCED.** out/ holds only the 12 s run (value 12, unproven) and the 60 s indicator run (value 5). My run: k = 21 is FEASIBLE, giving Klein {3:28, 4:21}, so 21 is a valid lower bound. k = 22 is **UNKNOWN after 150 s**. Either log the 60 s run in out/ or downgrade p = 113 to "≥ 21". |
| 2.3 / summary | "the largest core is 45, every core is a line or a known char-0 configuration, no growth with p" | **OVERCLAIM.** For 14 of the 20 large sets, and for p = 113 unless logged, only *lower* bounds exist, and k = maxload+1 is UNKNOWN. p = 113 shows how weak these bounds are: the 12 s run reported 12 and the indicator run reported 5, but the truth is at least 21. "Cores ≤ 45" and "flat up to p = 193" are not established. Write "best cores found ≤ 45; upper bounds certified only for 6 of 20". |
| 2.3 | Identifications (Klein, Wiman, Fermat n = 6, Hesse) | **Heuristic.** They rest on the line spectrum only, with no isomorphism test, so label them as such. The field conditions are consistent: (−7/p) = 1 at 11, 37, 43, 71 and 113; 19 ≡ 1 mod 3 and (5/19) = 1; 6 \| 102. Klein at p = 11 and Wiman at p = 19 are already in the repo (W21-height: "Wiman to PG(2,19/25)", Klein to PG(2,11)). Cite them. |
| 2.4 | maxsg table | **Reproduced** with independent code and the same normal form: q = 5, C = 3 INFEASIBLE; q = 7, C = 3 gives 9 {3:12}; q = 5, C = 4 gives 16 {3:16, 4:12}; q = 7, C = 4 gives 22 {3:21, 4:28}; q = 5, C = 5 gives 25; q = 7, C = 5 found 29 {3:6, 4:18, 5:28} (FEASIBLE, not proven optimal). **Missing:** q = 11, C = 3 is listed as "UNKNOWN". I found a **19-point non-collinear SG-free 3-rich set in PG(2,11)** in 39 s, spectrum {3:57}, verified (points below). It matches the known rigid 19-line arrangement over F_11 with only triple points (KSzT 2024, cited in Roulleau). So f_11(3) ≥ 19 > 9, and the memo's untried variant "test 'Hesse only' for C = 3 at p ≤ 31" is already answered negatively at p = 11. |
| 2.5 | (A) "fails" at q = 9 (size-22 (1..4)-sets with core 4) | **Overstated.** (A) is asymptotic (q ≥ q0, εq). A single q = 9 with core 4 = maxload ≥ ε·9 for every ε ≤ 4/9 says nothing. The memo's own caveat is correct; the summary's "(A) fails even where cap 4 exists" is not. Also only 13 sets were found, at sizes 18–28, so this is weak sampling. |
| 3 | "(A) fails on the data" | **Not established.** Data at p ≤ 193 (cores 5–21, mostly lower bounds) is consistent with (A) for any ε ≲ 0.04. Moreover (A) restricted to primes is *implied* by #1159-NO (vacuously), so prime data cannot refute it. The valid reasons the route fails: (A) has no mechanism, it is a "bounded loads ⇒ structure" statement of the barrier type, and its field-agnostic form gets no support from q = 9; (B) contains Urzúa Q3 (C = 3) and the open complex finiteness for every C. |
| Hygiene | Labels, budget, reproducibility | Mostly fine; the code is self-contained. Two problems: the p = 113 "proven" claim has no log, and the reproduction line in §4 is an unlogged REPL command. |

The 19-point SG-free set in PG(2,11) (C = 3; reviewer's CP-SAT, normal form; every line meets it in 0, 1 or 3 points):
(1,0,0) (1,0,1) (1,1,0) (1,1,8) (1,2,1) (1,2,2) (1,3,9) (1,3,10) (1,4,6) (1,4,9) (1,6,4) (1,6,8) (1,8,2) (1,8,6) (1,9,4) (1,9,10) (0,1,0) (0,1,1) (0,0,1)

## REQUIRED edits

1. **Fix the false consequence.** In §1 (after Prop 2), in §3 and in the TRIED_LOG draft, replace "(B) is false whenever C ≥ p …" with: "the extension of (B) to prime-power fields F_{p^r} fails when char ≤ C; over prime fields (B) is unaffected (trivial for p ≤ C)." Present (B′) as a separate, stronger conjecture, not as "the correct statement" of (B).
2. **Prior art.** Cite Roulleau arXiv:2412.19334, Thm 1, for G_3 / the cuspidal cubic in char 3, and for the char-2 cuspidal family. Cite KSzT arXiv:2401.14766 for the char-2 infinite series and the rigid 19-line F_11 example. Remove "linearised families … cubic-subgroup characterisation" from the novelty claims; only odd-p Φ may be new.
3. **Repo repeats.** Cite W4-fp-greentao Prop A (Urzúa Q3 = the C = 3 case of Theorem 4(c)), W28-p3-char0 (Lefschetz transfer, question Q), W20-bmy-liftA (Hirzebruch liftability census) and W21-height (Klein p = 11, Wiman p = 19). Downgrade the novelty paragraph accordingly.
4. **C = 3 at p = 11.** Add f_11(3) ≥ 19 to §2.4, with the point list above or a re-run. Note that it passes the Hirzebruch filter, so Prop 5 is a one-sided test. Delete or replace the untried variant "test 'Hesse only' at p ≤ 31".
5. **p = 113.** Log the 60 s clause-model run in out/, or change it to "≥ 21 (Klein found), upper bound not certified". The reviewer's k = 22 was UNKNOWN at 150 s.
6. **Upper-bound language.** In the summary, §2.3 "Reading", §3(i) and the TRIED_LOG outcome, replace "cores ≤ 45, no growth up to p = 193" with "best cores found ≤ 45; certified exact for 6 of 20 large sets (5 if p = 113 is not logged); the others are lower bounds, which can be far from the truth (p = 113: 12 s run gave 12, true ≥ 21)".
7. **(A) wording.** Replace "(A) fails on the data / fails even at q = 9" with "(A) is unsupported: the q = 9 data (core = maxload at size 22) is not evidence against an asymptotic εq statement, and prime data cannot test (A) because (A) at primes is implied by #1159-NO." Base the ROUTE verdict on the missing mechanism for (A), plus (B) ⊇ the open complex problem.
8. **Coverage of 2.2.** State that p = 19 used 20 of 78 W16 files, chosen alphabetically, and that the p = 11/13/17 W16 witnesses were not run. Add the reviewer's full p = 19 histogram (9 ×39, 5 ×38, 45 ×1) and p = 11 (5 ×2).
9. **Minor fixes.**
   - Label the spectrum-based identifications as heuristic.
   - In T4(b), D must include the norms of the nonzero determinants.
   - Restrict P3's "cubic-supported sets" to subgroups and cosets.

## Final

The two-step route reduces #1159 to (A), which has no mechanism and is untestable at primes. (B) contains Urzúa's open Question 3 (C = 3) and its bounded-rich generalisations, and over prime fields it already has a non-Hesse sporadic at p = 11. Nothing here gives a lever on #1159. The memo's verdict is right, but it must rest on these reasons, not on "(A) fails on the data".

SURVIVES AS ROUTE TO PROOF: no — (A) has no mechanism, is implied vacuously by the NO answer at primes so prime data cannot test it, and the q = 9 data is not evidence either way; (B) contains the open Urzúa Q3 / complex bounded-rich SG finiteness problem, and already has a non-Hesse 19-point sporadic at p = 11 (KSzT 2024, reproduced here).
