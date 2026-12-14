# Review of W50-cap6-71-73 (adversarial, 2026-12-13)

Scope: memo.md, scripts/, out/, witnesses/. Budget used: 1 core at nice 19, about 25 min. Reviewer code lives in the
reviewer scratchpad (own numpy line checker, stabiliser computation, Lemma TF brute force, group-closure check). It is
not committed and not in this directory.

## Verdict: GO (the p = 71 result stands), with the REQUIRED edits below

## Per-claim verdicts

| # | Claim | Verdict | How it was checked |
|---|---|---|---|
| 1 | c(PG(2,71)) <= 6, 213 points, histogram {1:1281, 2:1116, 3:742, 4:861, 5:525, 6:588} | **CONFIRMED** | sha256 matches (dd78f519…0f37). The reviewer's own numpy all-lines checker gives 213 distinct normalised points, 5113 lines, min 1, max 6, the same histogram. All four repo checkers were re-run and print OK: src/verify.py, compute/sweep/verify_pairs.py, compute/lsinv/verify_lines.py, W47 check_dual.py. Negative control: src/verify.py with C = 5 prints FAIL. |
| 2 | Invariance under G = <diag(45, 32, 1), (x,y,z) -> (y,z,x)>, with S = 3 vertices + 10 regular orbits of size 21; each triangle side holds 2 points; no coordinate transposition fixes S | **CONFIRMED** | 45 has order 7 mod 71 and 45³ = 32. Orbit sizes recomputed: {3: 1, 21: 10}. Each side line holds exactly 2 points. None of the 3 transpositions preserves S. The exponent argument (1,3,0) ~ (2,4,1), the squares mod 7, is correct, so this is the Klein-type F21. |
| 2b | "The full stabiliser was not computed" | **SUPERSEDED (stronger result)** | The reviewer computed it. Line-profile classes of S have sizes 3 + 10×21, and the size-3 class is the fundamental triangle. So every collineation fixing S permutes the triangle (PΓL = PGL at prime p) and is monomial. All 6·70² monomial maps were enumerated: exactly 21 preserve S. **Stab(S) = F21 exactly.** |
| 3 | Why the catalogue missed it (5113 prime; not gl2/mm; Klein run only as a whole group) | **CONFIRMED** | 5113 is prime (sympy). toruscyc:7 = (μ7×μ7)⋊C3 is ruled out by Lemma P (needs m ≤ C). TRIED_LOG line 551: PSL(2,7) cap ≤ 6 at 71 UNSAT, consistent with a hit only in the subgroup. No F21 / order-21 search was found in compute/ or notes/ (grep). This wave carries out the W47 untried variant (TRIED_LOG line 1204), so it is not a repeat. |
| 4 | Lemma TF: h·gcd(d,p+1)/d twisted-Frobenius extensions up to F_{p²}^*-conjugation | **CONFIRMED (folklore-level)** | Re-derived: (ζσ)² = N(ζ); conjugation by β gives β^{1−p}ζ; Hilbert 90; N(μ_d) = μ_{d/gcd(d,p+1)}. Reviewer brute force at p = 3, 5, 7, 11, 13, every d \| p²−1 (54 cases): the closure test of μ_d ∪ μ_d ζσ plus orbits under β-conjugation gives 0 mismatches. Caveat: classes are counted up to F_{p²}^*-conjugation only. PGL(3,p)-conjugacy can merge classes, so this is "at most", not "exactly", as a count of searches. |
| 5 | Admissibility filter: homology subgroups of <diag(w^s,w^t,1)> have orders gcd(t,m), gcd(s,m), gcd(s−t,m), each ≤ C | **CONFIRMED** | Re-derived. Any line through the centre P that carries S-points off {P} ∪ axis carries a full orbit of size n. If no such line exists, S ⊆ axis ∪ {P}, which forces the whole axis into S, so C ≥ p+1. The filter is sound. |
| 5b | "At 73 no diagonal C_m ⋊ C_3 passes the filter (no 'cy' spec was enumerated)" | **FALSE as stated** | dg:3:1:2 (w of order 3, 3 \| 72) has homology orders gcd(2,3) = gcd(1,3) = gcd(−1,3) = 1. It passes Lemma P and is normalised by the 3-cycle: <diag(1,w,w²), 3-cycle> is the Heisenberg group of order 9. `enum_dg` drops it only because its orbit estimate N/m = 1801 is above maxorb = 1500. That estimate ignores X; with the 3-cycle the instance has about 600 orbits. The true statement is "no cy spec with m ≥ 4". |
| 6 | No F21 at 73 | **CONFIRMED (stronger)** | 73 ≡ 3 mod 7, and 7 divides none of p, p−1, p+1, p²+p+1. So PGL(3,73) has no element of order 7 at all. |
| 7 | Verdict counts (71: 11/2/30/2/25; dup 10/7; deep 1/2/14. 73: 27/7/44/2/53; dup 22/5/10; deep 18 NOSOL) and calibration spec counts 26/40/89/47 | **CONFIRMED** | Recounted from the out/*.log files. |
| 8 | Dedupe defect "repaired"; skipped gl2t-signature duplicates "were the same group" | **PARTLY FALSE** | At 71, 8 DUPs were not re-run. Among them, **gl2t:8:−1 (cyclic C8; element orders 1,2,4,4,8,8,8,8) was skipped as DUP_OF gl2t:4:35, which is Q8 (orders 1,2,4×6).** These groups are not isomorphic. The reviewer confirmed this by closure with the memo's own generators, and Q8 also follows from τiτ⁻¹ = i^p = −i, τ² = −1. So an admissible group at 71 (h = 2, d/h = 4) was never run. At 73, 16 dg specs marked DUP_OF gl2t were not re-run. The 6 checked by closure (dg:8:4:1, 12:6:1, 6:3:2, 4:2:1, 6:0:1:xz:12, 4:0:1:xz) have the same element-order profile as their targets: plausible, not proved conjugate. The calibration runs also used the defective dedupe (12/20/57/28 DUPs at 47/53/61/67), and none were re-run. So calibration hit counts are lower bounds, and "0 at 67" is partly an artefact. |
| 9 | Calibration witnesses (32 files) pass two checkers; q = 9, 27 SOL counts | **UNVERIFIABLE from stored files** | The witness files were not kept. The arithmetic is consistent: Baer {1:78, 4:13} and unital {1:28, 4:63} at q = 9 are correct. At q = 27, {1:470, 2:27, 3:52, 4:208} sums to 757 lines, 1512 = 54·28 incidences and 1431 = C(54,2) pairs. |
| 10 | "Checked by four programs … (out/verify_all.txt …)" | **TRUE but undocumented** | All four checkers pass (reviewer re-run), but out/verify_all.txt and verify_all.sh record only two. |
| 11 | "\|S\| = 3p, the centre of the window [2p, Cp]" | **FALSE** | At C = 6 the centre of [2p, 6p] is 4p. 3p lies inside the window, not at its centre. |
| 12 | "Seeds 1 and 2 failed, so these sets are rare/not abundant even inside G" | **OVERCLAIM** | Two short failed tabu runs (8 s and 20 s) do not measure abundance. |
| 13 | Novelty / "the best known cap there was 7" | **CONFIRMED for the repo only** | No 71/cap-6 set exists in the repo (grep; OVERVIEW table lists 71 at 7). The literature is not settled: the Illés–Pisinger SA tables (q ≤ 607; PRIOR_ART line 33) are unread, and a web search found nothing either way. The memo's wording "not found in the repo or the literature read" is acceptable. The summary's bare "the best known cap there was 7" is not. |
| 14 | Best known caps 41..79: 5,5,6,6,6,6,6,6,7,6; 73 is the only prime < 80 at 7 | **CONFIRMED** | Checked against the OVERVIEW witness table plus this hit. |
| 15 | "\|S\| ≤ C-moment / first-moment models predict cap 6 at 71; non-discriminating" | **ACCEPTED (data only)** | Not re-derived; the memo labels it correctly. |
| 16 | ROUTE TO PROOF: no | **CONFIRMED** | This is a single orbit-union lottery ticket with no structure that scales. |

Hygiene: no git repository is present, so "no other files edited" cannot be verified from history. File timestamps
outside this directory were not examined. Compute was 95 min against a 90 min target: a minor overrun, already disclosed.
The labels SOLID/HEURISTIC/NOT EVIDENCE are used correctly, except for items 5b, 8 and 11.

## REQUIRED edits (memo.md and the TRIED_LOG draft)

1. §1: replace "The full stabiliser was not computed" with "Stab(S) = F21 exactly (review: the triangle is the unique
   size-3 line-profile class, so the stabiliser is monomial; all 6·70² monomial maps were enumerated)".
2. §1: delete "the centre of" in "|S| = 3p, the centre of the window [2p, Cp]" (the centre at C = 6 is 4p). Write
   "inside the window".
3. §1 and the summary: replace "So such sets are not abundant even inside G" / "rare" with "two short seeds failed;
   no abundance estimate".
4. §1 and the summary: "best known cap was 7" must read "best known in the repo was 7 (Illés–Pisinger tables unread)".
5. §2 (end): replace "at 73 no diagonal C_m ⋊ C_3 passes the filter (no 'cy' spec was enumerated)" with "at 73 the only
   admissible cy group is dg:3:1:2:cy (Heisenberg, order 9, about 600 orbits). It was excluded by the orbit-estimate cap
   (N/m ignores the normaliser), not by Lemma P, and was not run". Add it to Untried variants.
6. §4 pipeline defect: state that at 71 the 8 gl2t-signature DUPs were not re-run, and that **gl2t:8:−1 (C8) is not
   isomorphic to gl2t:4:35 (Q8)**, so C8 at 71 was never searched. At 73, 16 dg DUP_OF gl2t specs were not re-run
   (element-order profiles match, conjugacy not proved). Remove "in the cases checked by hand they are the same group",
   or limit it to the cases actually checked. The summary line "All skipped dg specs at 71 and 73 were re-run" must be
   corrected accordingly.
7. §3: state that the calibration runs used the defective dedupe (12/20/57/28 DUPs, not re-run). Hit counts are lower
   bounds, and the miss at 67 is partly an artefact.
8. Lemma TF: write "up to conjugation by F_{p²}^*" in the statement (already there) and add "PGL(3,p)-conjugacy may merge
   classes". Keep the label SOLID, folklore-level.
9. verify_all.sh / out/verify_all.txt: add the outputs of compute/lsinv/verify_lines.py and W47 check_dual.py (both
   print OK on re-run), or cite this review for them.
10. §3/§5: mark the calibration and q = 9, 27 witness claims as "not re-checkable from stored files" (the witnesses were
    not kept). Alternatively, store them.
11. TRIED_LOG draft: carry over items 1, 5, 6 and 7. Add to Untried variants: gl2t:8:−1 at 71, and dg:3:1:2:cy at 73.

## Final

GO for recording c(PG(2,71)) ≤ 6 (SOLID, independently verified, Stab = F21) after the required edits. The negative
statements at 73 and the dedupe repair are weaker than written.

SURVIVES AS ROUTE TO PROOF: no — a single 213-point orbit-union lottery ticket (Stab(S) = F21, 10 regular orbits + triangle) that improves one upper bound and carries no scalable structure bearing on whether C is bounded.
