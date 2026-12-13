# Adversarial review: W46-curve-incidence-test

Reviewer scope: memo.md, scripts/, out/. I wrote independent code (plain Python and numpy, sharing no code with `curvemax.c` or `common.py`) in the session scratchpad. It ran on 1 core at nice 19 for about 10 CPU-min. I also grepped BARRIERS_INDEX.md and TRIED_LOG.md and ran one arXiv/web search. I edited no other file and committed nothing.

## Independent checks run

| check | method | result |
|---|---|---|
| Line loads of p73, p97, p103, p139 K7; W16 p19 s33 and p37 s93; K_r p151 and p193 | direct incidence count | [1,7], [1,7], [1,7], [1,7]; [1,5], [1,5]; [1,8], [1,8]. All match. |
| Exact conic maximum at p = 11, 13 (q11_cap4, q13_cap5, W16 p11 s21/s33, p13 s21/s30/s45) and W16 p17 s33 | enumerate **every** nondegenerate conic (det ≠ 0), not pencils | 8, 8, 6, 9, 6, 9, 12, 10. Identical to the memo. |
| Exact cubic maximum, q11_cap4 | own batched pencil scan over all C(21,8) subsets | 12. Matches. On W16 p11 s21 and p13 s21 the 13-point maxima are reducible (line plus conic), consistent with m* = 12. |
| Hesse pencil, all members, on every sweep witness p41..p139 | direct evaluation | p73 t=13: 90/90, so S contains the whole curve (confirmed). **p103: t=84 and t=72 each carry 45 points of S (|E| = 117, smooth: t³ ≠ 27). Their union is 81 of 315 points. p139: 27 points on t=136 etc.** No other p reaches more than 15. |
| W16 p37 s93, p19 s33 | Hesse pencil | 4 whole members of 27 (union 81/93); 2 whole members of 18. Confirmed. |
| K_r p151, p193 | all curves y z² = c x³ and coordinate permutations | 4 cuspidal cubics, each with exactly p points of S. Confirmed. |
| q = 27 two-graph | own GF(27) = F₃[a]/(a³ − a − 1) | |S| = 54, loads 1..4, 28 points on y z² = x³. Confirmed. |
| §4 "not forbidden" | union of a stored cap-C witness with a projective image of yz = x² or yz² = x³ (40 placements each) | p43 and p37 cap-5 witnesses: cap 7 with a conic, cap 8 with a cuspidal cubic. p59 K7: cap 9 and 10. |

## Per-claim verdicts

1. **Lemma 1(a) (partition certification for conics): CORRECT.** 3g+1 points in g parts put 4 points in one part. Four points of an irreducible conic, no three collinear, impose independent conditions, so the pencil through them contains E. Nit: (c) says "≥ 5 points"; ≥ 4 is enough.
2. **Lemma 1(b) (8 points of an irreducible cubic are independent): CORRECT.** This is the standard "no 4 on a line, no 7 on a conic" criterion, read over F̄_p. It needs *absolute* irreducibility; an F_p-irreducible but geometrically reducible cubic has ≤ 1 rational point, so this is harmless. Please say "absolutely irreducible".
3. **Lemma 1(c) and the quartic detection threshold: MINOR FLAW.** 13 points of an irreducible quartic need not impose independent conditions on quartics. By Cayley–Bacharach, 12 of them can be a complete intersection with a cubic. Such subsets are skipped, so `[det95]` for quartics is slightly optimistic. State this.
4. **Lemma 2 (pencil floor): CORRECT.** If the k_d points are dependent, the linear system is larger and the bound only improves. It needs S not to lie in a degree-d curve, which holds trivially here.
5. **`curvemax.c` implementation: no bug found.** Conic and cubic values were reproduced by independent code. The m* line test (a, b plus d−1 points a + λb, λ = 1..d−1 as field indices) is valid for prime q and for GF(3^r) with d ≤ 4.
6. **Table §2, cubic column at p ≥ 59: WRONG ENTRIES and a WRONG CONCLUSION.** p103 is listed as W = 24 [84]. The true maximum is **≥ 45** (0.44p; W − U ≥ +21). p139 is listed as 25; the true value is ≥ 27. The memo's own `out/hesse_split.txt` already shows "(36, 84), (36, 72)" off the triangle plus 9 base points at p = 103. The memo did not report this. It then claims "found the 90-point and the p-point cubics, and nothing comparable anywhere else".
7. **Headline "the only witnesses with Θ(p) points on a cubic are made of whole invariant cubics": REFUTED.** At p = 103, S meets two smooth invariant Hesse cubics in 45 of their 117 points each. That is a partial cover (81/315 = 26% of S on 2 cubics), not a union of whole curves. It is exactly the "Θ(p) on O(1) curves without containment" situation that AGY / W25 / W38 do *not* exclude. The scan at p ≥ 59 is blind below 0.6–0.9p, so "only" cannot be claimed in any case.
8. **"Unstructured witnesses are random-level" (conics): DATA OK, interpretation overstated.** At p = 151..193 the conic maxima 20–24 are about 0.11–0.16p. So every tested witness satisfies H(8, 2, 0.1) and the data are *consistent with* H at small δ. The evidence against H is only the trend (W ≈ uniform controls, decreasing ratio). That is a weak, pre-asymptotic heuristic. Also, H(C, D, δ) for large p is implied vacuously by NO_C (no (1..C)-sets exist), exactly like S\* in W33-synthesis. Finite-p data cannot falsify it.
9. **Whole-curve decompositions (p73 Hesse 90/90, p37 4 members, p19 2 members, K_r 4 cuspidal cubics): CONFIRMED (solid).** Not new for K_r: W33-synthesis already records "kr:3 cap-8 set at p = 151 = 4 cubics + 2 vertices". W31-elliptic-pencil and W21-covers covered Hesse members. Nit: 90 is the largest multiple of 9 ≤ 91, so it is the maximum for a Hesse member with rational 3-torsion. Say so instead of "one below Hasse–Weil".
10. **Char-3 calibration: CONFIRMED** (q = 27 independently; q = 9 unital and q = 243 not rechecked, but both are standard).
11. **§4 CP-SAT certificates: VALID, but TRIVIAL and a REPEAT.** For any (1..C)-set T, T ∪ Q (Q a conic) is a (1..C+2)-set, and T ∪ cuspidal cubic is a (1..C+3)-set. The stored cap-5 witnesses at p ≤ 43 give the conic certificates at C = 7 directly; I checked this. The K7/K8 sweep witnesses extend it to p ≤ 193 at cap 9/10. More importantly, the argument shows that "bounded loads forbid Θ(p) on a curve" is equivalent to NO up to C → C+3. W44-dual-gowers §6 already states the conic version ("a conic meets every line in ≤ 2 points"). The CP-SAT runs add only the cubic case at cap 7 rather than 8, and the C-values 5–6 at p ≤ 29.
12. **"Bounded loads neither force nor forbid Θ(p) on a curve": OVERCLAIM as stated.**
    - "Do not force" is a finite-p heuristic, it is vacuous-asymptotic (verdict 8), and it is contradicted by p103 for cubics.
    - "Do not forbid" asymptotically is equivalent to YES for #1159 (verdict 11), so it is neither shown nor showable here.
    - What the data do support: forbidding curve-richness cannot be a lemma separate from NO itself.
13. **Novelty wording: TOO STRONG.** This partly repeats several entries:
    - W33-synthesis: free prime witnesses at random level for k ≤ 2, D ≤ 3 coverings; kr:3 = 4 cubics.
    - W32-classify-small: richest conic and cubic against controls.
    - W21-covers: rich conics and cubics; "needs rich curves nothing forces".
    - W44 §6: the "not forbidden" point.
    What is new: the degree-4 scan at p ≤ 23, the uniform table on all 41 witnesses, the exact conic values at p ≤ 89, and the Hesse decompositions at p = 19, 37, 73 (and 103).
14. **Hygiene: OK.** Nothing is tracked by git, as the memo says. Scripts are reproducible. `out/hesse_split.txt` counts exclude triangle points; say so in the memo.
15. **Literature:** a web/arXiv search ("Blocking sets from a union of plane curves" arXiv 2510.15332; Asgarli–Ghioca–Yip 2208.13299, 2211.08523) found only containment-type results (AGY family, already in the repo). Nothing on curve richness of bounded-load sets. No conflict.

## REQUIRED edits

- **R1.** §2 table: p103 cubic W = **≥ 45** (two smooth Hesse members t = 84, 72, 45/117 each, union 81/315); p139 cubic ≥ 27. Add p103 to "What the richest curves are" as a **partial** cover. Delete "nothing comparable anywhere else".
- **R2.** Rewrite the headline, the Verdict, the ROUTE line and the TRIED_LOG outcome. Replace "the only witnesses with Θ(p) points on a cubic are made of whole invariant cubics" with: "curve-rich witnesses found are group-invariant sets whose orbits lie on invariant cubics. Mostly these are whole curves, but at p = 103 the set covers 45/117 points of each of two Hesse cubics (not containment, so outside AGY)". Add that the cubic scan at p ≥ 59 cannot rule out cubics with < 0.6p points.
- **R3.** §4: state the trivial union lemma (T ∪ conic is (1..C+2), T ∪ cubic is (1..C+3)). Say the certificates follow from it except for the cubic C = 7 cases. Say "not forbidden" asymptotically ⇔ YES (up to +3), and credit W44 §6. Downgrade the CP-SAT results from a headline result to a side remark.
- **R4.** §5.1 / Status: add the vacuity caveat. H(C, D, δ) at large p is implied by NO_C, as S\* is in W33. At p ≤ 193 every witness has conic max ≥ 0.11p, so the data are consistent with H for δ ≤ 0.1. The evidence is only "witness = random control, ratio decreasing". Change "bounded loads do not force" to "no pre-asymptotic evidence that bounded loads force".
- **R5.** Novelty paragraph: cite W33-synthesis (K_r = 4 cubics, random-level k ≤ 2 D ≤ 3), W32-classify-small, W21-covers, W31-elliptic-pencil, W44 §6. Narrow the "not found" claim to the degree-4 scan, the exact conic table and the Hesse decompositions at p = 19/37/73/103.
- **R6.** Lemma 1: say "absolutely irreducible"; use "≥ 4" in (c); add the Cayley–Bacharach caveat for quartic detection thresholds.
- **R7.** TRIED_LOG draft: move the §4 certificates from SOLID to a trivial corollary; add the p103 partial-cover finding; add "repeat of W33-synthesis / W44 §6 in part" to Why it stopped.

## GO / NO-GO

**NO-GO as a route** (agrees with the memo's ROUTE: no). The reasons change:
- The decisive point is structural, not numerical. Forbidding curve richness is NO itself (union lemma). Forcing it, H, is vacuous at large p, so finite data cannot test it.
- The p103 partial Hesse cover shows that witnesses *can* put Θ(p) points on O(1) invariant cubics without being covered by them. This is exactly the gap W44 identified (AGY excludes containment, not proportion).

The memo is acceptable as a data note after R1–R7.

SURVIVES AS ROUTE TO PROOF: no — forbidding Θ(p) curve-incidence under bounded loads is equivalent to NO (union with a conic or cubic costs only +2/+3 in C), H is vacuous asymptotically, and the p = 103 witness (45/117 points on each of two Hesse cubics, not contained) sits exactly in the containment-vs-proportion gap that AGY does not cover.
