# Adversarial review: W45 V\*(q) arithmetic (memo.md, scripts/, out/)

**Scope.** I re-derived every lemma. I wrote my own code in the reviewer scratchpad:
- my own GF(q), with GF(8) built from t³+t²+1, a different modulus from the lead's X³+X+1;
- my own PG(2,q) with a different point order;
- full-equivalence sequential counters on every line;
- symmetry scheme B, which puts the largest load on l_inf with (1:0:0), (1:1:0) ∈ S, and differs from the lead's scheme;
- an exhaustive Lemma-P test at q = 3.

I also re-ran parts of the lead's pipeline with CaDiCaL 3.1.0 and lrat-check. I checked TRIED_LOG, BARRIERS_INDEX, W38, W42-deepen and W43 (memo and review), and ran one quick web/arXiv search. Total about 15 CPU-min, one core, nice 19. I touched no repo file other than this one and committed nothing.

## Per-claim verdicts

| # | Claim | Verdict |
|---|---|---|
| 1 | **Lemma P**: S ↦ S ∪ {O} is a bijection between {O ∉ S, no load-4 pencil line} and {O ∈ S, no load-1 pencil line}. It maps (0,(a1,a2,a3,0),s) ↔ (1,(0,a1,a2,a3),s+1) and leaves V_O invariant. | **CONFIRMED.** Re-derived: pencil loads go up by 1 into [2,4], other lines are unchanged, and μ = (s+qσ)/(q+1) goes up by exactly 1. An exhaustive check over all 4330 (1..4)-sets of PG(2,3) gives the same count on both sides for every paired profile (0 mismatches). My solver also gives the same verdicts for paired instances: q = 7 (6,2,0,0)/(0,6,2,0) and (5,3,0,0)/(0,5,3,0); q = 8 (6,3,0,0)/(0,6,3,0) and (2,5,2,0)/(0,2,5,2), both SAT. U2 ≡ U3 is correct. It is elementary (a one-line observation). |
| 2 | Novelty of Lemma P | **Acceptable** with the wording "not found in the repo / literature read". No TRIED_LOG or BARRIERS entry has it, and W43 and its review treated U2 and U3 as separate instances. **Cross-link:** W42-szonyi-weiner deepen, Lemma 3.1, uses the same move (adding or removing a centre shifts the loads of its pencil by 1) in another context. Cite it as an analogue. |
| 3 | Window exclusions via Lemma P (2 at q = 7, 4 at q = 8 with V ≤ 4, 2 at q = 11 with V ≤ 3) | **CONFIRMED.** I enumerated profiles and windows independently: q = 7 [10,23], q = 8 [12,25], q = 11 [17,32]. The excluded profiles and the level counts match `out/pairing_q*.txt` exactly. The window inequality s² − (4q+5)s + 4(q²+q+1) ≤ 0 was re-derived from Σ(n−1)(n−4) ≤ 0. At q = 11 the 28 LP-feasible profiles (W43 agg_q11) are closed under pairing, so "14 classes" is correct. |
| 4 | Lemma F (Frobenius) and the cube cover | **CONFIRMED.** I checked that φ is a collineation of the lead's plane at q = 8, 9, 16, mapping the line with coordinates (a,b,c) to the line (a^p,b^p,c^p). φ fixes O, x = 0, x = 1, l_inf, (0,0), (0,1) and (1,0), so the base CNF is φ-invariant and one cube per orbit is sound. The cubes are exhaustive: the loads are fixed exactly by e_{L,k}, and the x0 cubes enumerate exactly k0−σ−|known| points. The cube counts check out: 36 → 12 for (1,7,1,0), and 6 → 2 for (0,8,1,0). For the (0,8,1,0) run without frob, cubes 0 and 1 are (0,2) and (0,3), which lie in different orbits ({2,4,6} and {3,5,7}), so the cover is complete. **Nit:** Frobenius does not "divide by 3" in every case: (3,6,0,0) goes 20 → 8 because of fixed subsets. |
| 5 | Symmetry breaking | **CONFIRMED** (it is the W43 scheme, reviewed there). My different scheme B gives the same verdicts on every instance I ran. |
| 6 | LRAT pipeline | **CONFIRMED.** I re-ran `cnc.py` on q = 8 (3,6,0,0) cubes 0–1 and on (6,3,0,0). The CNF sha256, the proof sha256 and agg_sha reproduce bit-for-bit, so the claim that CaDiCaL is deterministic is now tested, not just assumed. lrat-check prints `c NOT VERIFIED` on a truncated proof. The substring test `'c VERIFIED' in stdout` does not match that line, so it does not accept incomplete proofs. |
| 7 | V\*(7) = 2 fully certified | **CONFIRMED, but the bookkeeping is wrong.** My independent solver gives UNSAT for all four new LRAT instances in ≤ 0.1 s. However, "16 DRAT + 4 LRAT + 2 window = 24" does not add up (that is 22 distinct profiles). W43 `ladder_q7.txt` plus `ladder_q7_certify.txt` actually hold **21** DRAT-verified profiles: the 16 central ones plus 0;(0,1,7,0);23, 1;(0,7,1,0);10, 0;(0,2,6,0);22, 0;(6,2,0,0);10 and 1;(0,0,2,6);23. Adding the 3 new LRAT profiles gives 24. Notes: the window exclusion of the two V = 7/8 edge profiles is a redundant second proof, and the LRAT run on 0;(6,2,0,0);10 duplicates an existing DRAT. Also say that V = 2 is attained by the W43 witnesses, which were checked there. |
| 8 | V\*(8) ≥ 2 certified | **CONFIRMED.** U3 is W38 DRAT, independently reproduced by the W38 reviewer; my solver also gives UNSAT, in 52 s with no cubes. With Lemma P that covers U2. The V = 8/9 and 14/9 classes have complete LRAT cube covers, and (0,2,7,0);25 and σ=1 (0,7,2,0);12 are excluded by window plus Lemma P. All 12 profiles with V < 2 are covered. |
| 9 | q = 8 V = 2: (1,7,1,0), (3,6,0,0), (6,3,0,0) classes UNSAT (LRAT) | **CONFIRMED.** jsonl shows 12/12, 8/8 and 1/1 verified. Independently, my encoding gives (6,3,0,0) and (0,6,3,0) UNSAT in 0.3 s each, and (3,6,0,0) UNSAT in 43 s. I did not re-run (1,7,1,0) because of budget. |
| 10 | V\*(8) ∈ {2, 20/9, 26/9, 32/9, 4}, with "= 2 iff (0,6,3,0) is realisable (granting HiGHS for (0,3,6,0))" | **CONFIRMED** as a conditional statement. My enumeration gives no other V levels in (2, 4]. The "7 classes" at 20/9 to 32/9 are the 7 **LP-feasible** classes: (0,5,4,0); (1,6,2,0); (2,6,1,0); (0,8,0,1); (1,5,3,0); (3,5,1,0); σ=1 (1,0,8,0). The other profiles at those levels are LP-infeasible (W43 agg_q8). Say "LP-feasible". |
| 11 | (0,6,3,0) ↔ (0,0,6,3) OPEN | **CONFIRMED open.** My probe (own encoding, no cubes) was UNKNOWN for both sides (see Probe below). |
| 12 | q = 11 nothing decided; polynomial pair family gives 0 U2 sets at q = 5, 7, 8, 11, 16 and 24 at q = 9 | **Plausible, labelled data.** I re-derived the normalisation f ∈ {0, x², x³} (char ≠ 3; in char 2 the x² term is still removable, since 3 = 1 ≠ 0). The q = 9 example g = 2+4x+2x³ = −x³+dx+e is W34-c1's family. Not re-run. Note that 0 at q = 5 means this family misses the known q = 5 U2 sets, which are SAT. It is a narrow family, so its silence at q = 11 is weak evidence. Say so. |
| 13 | q = 13 vacuous (c(PG(2,13)) = 5) | **CONFIRMED**: this is the repo's paper result (compute/pg13_final). V\*(13) = ∞ is a convention (the minimum over an empty set). Say that. |
| 14 | "V\* > 0 does not track q mod 3: **refuted (at this data size)**" | **OVERSTATED.** The data refute "V\* > 0 ⇔ q ≢ 0 (mod 3)", because q = 4 and 5 give 0. They do **not** refute the one-way "q ≡ 0 (mod 3) ⇒ V\* = 0". Both residue-0 data points (3, 9) are 0, and q = 27 is not decided: W34-c1 found only that one *family* fails there, which is not a SAT verdict. Similarly, "prime vs prime power" has 3 composite data points (4, 8, 9) against 3 primes. Label it "no correlation visible in 7 data points (heuristic)" and keep the char-3 one-way implication open. |
| 15 | ROUTE TO PROOF: no | **AGREED.** |
| 16 | Hygiene | (a) **`run_all.sh` does not reproduce the recorded (0,8,1,0) hashes.** The recorded run had no frob, so cube literals are in their original order. run_all.sh uses `x0 frob`, which emits sorted literals. I checked: the frob CNFs hash to 01558562… and 777a4edf…, not ebd190d7… and 44432371…. They are the same cubes with a different CNF byte order. (b) `q7_lp_only_certify.jsonl` and `q8_lp_V2_certify.jsonl` keep only summary lines with agg_sha. They have no per-cube CNF or proof sha, which contradicts "out/\*.jsonl keeps the sha256 of every cube CNF and proof". (c) The memo's header says "unreviewed", which is fine. No commits and no other files touched: confirmed by directory listing. |

### Probe (reviewer, not a verdict)

I ran my own encoding (symmetry scheme B, no cubes) on the open class:
- σ = 0 (0,6,3,0), s = 21, with CaDiCaL 1.9.5 (pysat): **UNKNOWN at 240 s**.
- σ = 1 (0,0,6,3), s = 22, with kissat 4.0.4 (pysat): **UNKNOWN at 200 s**.

So the class is still open, and no quick SAT witness turned up. This is consistent with the memo.

## REQUIRED edits

- **R1 (bookkeeping, §0 item 2, §3.1, §6).** Replace "16 DRAT + 4 LRAT + 2 window" with the correct breakdown. W43 has 21 DRAT-verified profiles (16 central plus 0;(0,1,7,0);23, 1;(0,7,1,0);10, 0;(0,2,6,0);22, 0;(6,2,0,0);10, 1;(0,0,2,6);23). This memo adds 3 new LRAT exclusions (1;(0,6,2,0);11, 0;(5,3,0,0);11, 1;(0,5,3,0);12), for 24 in total. The Lemma-P window argument is a second, redundant proof for the two V = 7/8 edge profiles. Cite the W43 checked witnesses for V = 2 being attained.
- **R2 (§4, §6 "Refuted", TRIED_LOG).** Scope the arithmetic negative. The data refute "V\* > 0 ⇔ q ≢ 0 (mod 3)" and "V\* > 0 ⇔ q prime". "Characteristic 3 ⇒ V\* = 0" stays **open**: q = 27 is undecided, and W34-c1 only failed with one family. Downgrade "refuted" to "no correlation visible in 7 data points (heuristic)". Also add q = 3 to the list of trivial cases.
- **R3 (§3.2, TRIED_LOG).** Say "7 **LP-feasible** classes" for 20/9 to 32/9, and name them. Note that V = 20/9 can only come from the (0,5,4,0) class, and that this class has only HiGHS behind it.
- **R4 (reproducibility, §7 and lead summary).** Either change the (0,8,1,0) line in run_all.sh to the actual run (x0 without frob, cubes 0 and 1 only), or record the frob-order hashes. Re-run the four q = 7 and the q = 8 (6,3,0,0) certifications with full per-cube output; each takes < 1 s. Alternatively, weaken the claim "every cube CNF and proof sha256 is kept". Replace "not re-tested" with "re-tested by the reviewer on (3,6,0,0) cubes 0–1 and (6,3,0,0): CNF, proof and agg hashes reproduce".
- **R5 (novelty, §1).** Add the cross-link to W42-szonyi-weiner deepen Lemma 3.1, which uses the same add/remove-a-point move in another context. Keep "elementary, one-line".
- **R6 (§3.3).** Note that the polynomial family also finds 0 sets at q = 5, where U2 is SAT. That shows the family is narrow, so "no algebraic witness at q = 11" is weak data. Say V\*(13) = ∞ is the empty-minimum convention.
- **R7 (nit, §2).** "Frobenius divides cube counts by 3" should read "by up to 3". For example (3,6,0,0) goes 20 → 8.

## GO / NO-GO

**GO as certified data** once R1–R4 are applied:
- Lemma P is correct and useful.
- V\*(7) = 2 is now fully certificate-backed.
- V\*(8) ≥ 2 is certified, with the (1,7,1,0), (3,6,0,0) and (6,3,0,0) classes at V = 2 LRAT-UNSAT.
- My independent encoding confirms every instance I re-ran.

**NO-GO as a route.**

SURVIVES AS ROUTE TO PROOF: no — Lemma P and the LRAT certificates are correct, but they certify finite-q thresholds (V\*(7) = 2, V\*(8) ≥ 2) for a restricted pencil shape. That shape is already broken at bounded V at q = 7 and 8, and is satisfiable (V\* = 0) at q = 3, 4, 5, 9. Nothing in it yields a lemma uniform in q.
