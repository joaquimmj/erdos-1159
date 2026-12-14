# Adversarial review: W54-charC-corridor

Reviewer scope: memo.md, scripts/, out/. My own code is in a scratch directory outside the repo and is not committed. I used 1 core at nice 19, about 4 CPU-min. I edited no file except this one and committed nothing.

## 0. Independent checks I ran

1. **Witness re-verification with my own code** (`myver.py`, written from scratch). It shares nothing with `verify.py`, `hc_singer.c` or the stored D files.
   - I took the primitive polynomial f from `dset.py` (seed 12345) and re-checked that it is primitive (order of x = p^{3h} − 1).
   - I defined lines from the **trace**: D' = {k : Tr_{q³/q}(ω^k) = 0}, where Tr is computed with my own Frobenius matrix. So the lines are Desarguesian by construction, not "some cyclic plane". D' passed the full planarity check.
   - Loads were computed by direct translation sums.
   - Fermat-cubic membership: I computed the coordinates (a:b:c), where ω^i = a + bω + cω², with my own F_p linear algebra in the basis g^e ω^j (g = ω^N), and evaluated a³ + b³ + c³ in F_{q³}.

   | witness | result |
   |---|---|
   | `q169_C9_tangent85.txt` | \|S\| = 676; load histogram [0, 2657, 4580, 5508, 5381, 4271, 2910, 1744, 1088, 592], identical to the memo; minload 1, maxload 9; k(0) = 85. CONFIRMED. |
   | `q169_C9_fermat119.txt` + fix file | \|S\| = 723, loads 1..9; 119/119 fix points lie on x³ + y³ + z³ = 0, are in S, and are essential; 714 essential points. CONFIRMED. |
   | `p167_C9_tangent85.txt` | \|S\| = 664, loads 1..9, k(0) = 85. CONFIRMED. |

   I also reduced each set to a **minimal** (1..9)-set by greedy deletion of non-essential points, which I proved and checked: deleting a point with no tangent never destroys an existing tangent.
   - tangent85 → 672 points, k(0) = 85;
   - fermat119 → 714 points, all 119 cubic points still in the set and essential;
   - p167 → 661 points, k(0) = 85.

   So the Ess hit holds for a minimal set directly. The memo relies on W52 Lemma 0(c) for this. That is fine, but a stored minimal witness would be better.

2. **Small-q tests** of the BB tangent lemma (k_t ≥ 2q + 1 − |B| on minimal nontrivial blocking sets) and of the F5 column bound (q ≤ |S| − 1 ≤ (C − 1)(q + 1 − k)).
   - Own GF(p^h) tables and coordinate PG(2, q); random line-union seeds reduced to minimal blocking sets.
   - q = 7, 11, 13 (300/200/200 trials) and q = 9, 25, 27 (300/100/100): **0 violations**.
   - Expected, since both are theorems. No counterexample.
3. **F1 rederived:** Σ(n−1)(C−n) ≥ 0 at C = 3 gives s² − (3q+4)s + 3(q²+q+1) ≤ 0. The discriminant is −3q² + 12q + 4 < 0 for q ≥ 5. So there is no (1..3)-set for q ≥ 5. CONFIRMED.
4. **Arithmetic:**
   - 1772893 is prime; 4829007 = 3 · 1609669; 17³: q² + q + 1 = 19 · 1270657.
   - Column bounds: 409 (q = 169, kf = 119), 428 (q = 121, kf = 61), 1549 (q = 343, kf = 172), 681 (q = 169, kf = 85). All recomputed and CONFIRMED.
   - Moment window (C + √(C² − 4C))/2 rederived; f₁ ≤ 2/3 at |S| = 2q (two-point distribution {1, 4}) rederived.
5. **Repo and literature:** TRIED_LOG (W52, W42-loweredge-2p, W30/W38/W51), BARRIERS_INDEX rows 51, 151, 160; arXiv search (Asgarli–Ghioca–Yip 2510.15332 and the Erdős–Silverman–Stein / Abbott–Liu line). I found no bounded-cap (C < p) construction at q = p³. The claim "none known in literature read" stands.

## 1. Per-claim verdicts

| claim | verdict | note |
|---|---|---|
| F1: strong lane empty at p = 7 | **CONFIRMED** | Rederived. Only the *strong* lane (C ≤ p − 4) is empty. The lane p > C (C ≤ 6) exists at q = 343 and is untested. The summary sentence "p = 7 has no lane at all" is wrong (edit R1). |
| F2: C ≤ p excludes subfield pieces | **CONFIRMED, overstated** | It excludes full F_p-sublines, hence full subgeometries, Baer subplanes and Rédei-type F_p-linear sets. It does **not** exclude partial pieces, e.g. a large subset of a Baer subplane with ≤ C points per subline. The words "Baer and subgeometry pieces are excluded automatically" must say "complete sublines / subgeometries" (R2). |
| F3: \|S\| ≥ 3(q+1)/2 in the lane | **CONFIRMED** (modulo Szőnyi 1997) | Proof correct: minimal subset; loads ≤ C ≤ p force load 1; q+1 ∤ q²+q+1. Classical / folklore, as the memo says. |
| F4: BCL(C, δ) ⇒ \|S\| ≥ (2−δ)q + 2 | **CONFIRMED** (modulo Blokhuis–Brouwer) | Off-by-one checked: \|S₀\| ≤ (2−δ)q + 1 ⇒ k ≥ δq. This is W52 Cor. BB without the Prop O step. W52 itself noted that this bound "lies below the 2p window" and is mild. Calling it "the open lower-edge theorem" as a central obstruction is fair (W42: open), but the novelty claim must name W52 Cor. BB (it does, partly). |
| F5: column bound | **CONFIRMED (trivial)** | "Every failure sits exactly at this bound" / "explains every failure" is **HEURISTIC**, not solid. F5 bounds \|S\| from above. Sizes 409, 428 and 1549 are above the moment-window lower edge, so F5 does not forbid sets there. The failures are search failures at the sizes the search prefers (q = 343, kf = 172 failed at size 1520 < 1549). Relabel (R4). |
| F6: concentration is moment-blind | **PARTLY CONFIRMED** | The part about the first two moments is trivially solid: Σn and Σn(n−1) are fixed by \|S\|, and τ = O(q) ≪ q². The clause "nor their LP/SDP strengthenings with O(1)-size types (W19, W33-sdp)" is **not proved** in the memo; it is HEURISTIC. Split the label (R3). |
| q = 169 (T) hit, 0.503q | **CONFIRMED** independently, including the minimal subset | |
| q = 169 (E) hit, 0.704q | **CONFIRMED** independently, including the minimal subset | Weak discriminating power: 714/723 points of a size-4.3q (1..9)-set are essential anyway, and a cubic adds ≤ 3 per line. "Many essential cubic points" is nearly automatic at these sizes (R6). |
| Prime controls identical | DATA, plausible | One seed, 10 s per cell. p167 witness confirmed. |
| p³ at p = 11, 13 "beyond search" | **OVERSTATED** | 60 s and one seed (about 1.1–1.9·10⁵ iterations on 1.77M / 4.8M lines; C = 12 at q = 1331 was still improving at 19 s). This shows only that a 60-s run fails. The weak lane C ≤ 10 at q = 1331 (20620 uncovered after 60 s) was never given a longer budget. "Frontier ≥ 13" is a budget artefact, not a measurement (R5). |
| "No Singer-subgroup symmetry" at 1331 | CONFIRMED (N prime) | The Frobenius multiplier group (order 9) and other PGL(3, q) subgroups are still available; the memo §6 already lists these as untried. |
| "What the hit kills" | **OVERSTATED / partly REPEAT** | Every prime p > C is already in the char > C lane. The memo's own controls (p = 167, 173) kill exactly the same q0 range for (T). For (E), W52's union + pruning data at primes (≥ 0.4p essential smooth-cubic points in 64/92 runs, p up to 1229, caps C + 3) already refute finite-threshold Ess far beyond 169. So the prime-square hit adds only "non-prime q in the lane shows no extra resistance". It kills no proof class that prime data had not already killed, unless a proof is restricted to non-prime q (R7). |
| Corollary (d) "q0(9) > 173 at primes" | **WEAK** | Superseded by W52 prime data for Ess. State the strongest known bounds or drop the clause (R7). |
| Novelty | Partly REPEAT | Forced-(E) at primes repeats W52 union + pruning in substance. F4 is W52 Cor. BB minus Prop O. New: forced-tangent concentration ≈ 0.5q at primes and at p² up to the column bound, F3/F5/F6 written out, and the p³ frontier numbers. |
| Hygiene | OK | No large files. The witness files and scripts are small. `run_all.sh` regenerates the witnesses. The fix file format is undocumented (line 1 = "m #forbid", line 2 = A, line 3 = forbidden); document it. Git shows no added files from this wave. |

## 2. REQUIRED edits

- **R1.** Verdict 1, lead summary and TRIED_LOG: replace "p = 7 has no lane at all" with "the strong lane C ≤ p − 4 is empty at p = 7 (F1). The lane p > C (C ≤ 6) exists at q = 343 and is UNTESTED, because it lies below the local-search frontier C = 10."
- **R2.** F2 and §2: "excludes complete F_p-sublines, hence full subgeometries / Baer subplanes / F_p-linear Rédei sets; partial subgeometry pieces (≤ C points per subline) are not excluded". Drop "subfield pieces are excluded automatically" or qualify it the same way.
- **R3.** F6: label "SOLID for inequalities in the first two load moments and for LPs on the load distribution; HEURISTIC for SDP / type-based strengthenings (W19, W33-sdp)". Move the latter clause to §5 HEURISTIC.
- **R4.** F5: keep the bound as SOLID. Move "every failure at 0.5–0.7q sits exactly at / is explained by the column bound" to DATA/HEURISTIC. F5 does not forbid sets of size ≤ 409 / 428 / 1549. The q = 343, kf = 172 run failed at 1520 < 1549, which is below the bound.
- **R5.** p³ status: replace "out of reach of search" / "beyond search" / "frontier ≥ 13" with "not reached by a single-seed 60-s local search (≈10⁵ iterations)". State that the weak lane C ≤ 10 at q = 1331 is a feasible longer-budget target (C = 10: 20620 uncovered after 60 s) and was not attempted. Put it first among the untried variants, before 17³.
- **R6.** §3b / (E): add that at |S| ≈ 4.3q, C = 9, 99% of points are essential (714/723) and a cubic contributes ≤ 3 per line, so the (E) test has little discriminating power. The meaningful test is (E) near the lower edge (|S| ≲ 2.5q), already listed as untried.
- **R7.** §4 "Killed", Corollary (d), the lead summary and TRIED_LOG: primes p > C lie in the lane. The controls p = 167, 173 (T) and W52 union + pruning at primes up to 1229 (E) already kill finite-threshold char > C proofs at least as far. Restate the q = 169 contribution as: "no difference between p² and primes in the lane at q ≈ 170; it kills no proof class beyond those already killed by prime data, except proofs restricted to non-prime q". Cite W52 union_prune as prior for (E).
- **R8.** Store the minimal reductions (672 / 714 points), or state that the reviewer verified minimal reduction: all 119 cubic points stay essential, and k(0) = 85 is preserved. Document the fix-file format.
- **R9.** Labels: the pre-registered HIT stands, but call it "HIT at r = 2 (deviation from the lens' r = 3)" everywhere, including the TRIED_LOG title line. Under REFUTED, add "at finite q; primes already gave this".

## 3. GO / NO-GO

- **GO** as a DATA / NO entry for TRIED_LOG, after R1–R9.
  - The witnesses are correct: verified with independent Desarguesian (trace-defined) code, including minimal reductions.
  - F1–F5 are correct, F6 in part.
- **NO-GO** as a route.
  - The lane p > C contains the primes, and nothing measured separates p² from primes.
  - The p³ question the lens actually asks stays untested, at a budget that does not justify "beyond search".
- **BARRIERS:** no new row. At most a sentence under row 151: "the char > C escape: no finite-q difference from primes at q = 169 (C = 9); asymptotic BCL / Ess in char > C ⇒ asymptotic lower edge (2−δ)q (W52 Cor. BB / F4), open".

SURVIVES AS ROUTE TO PROOF: no — the char > C lane includes the primes, and the verified q = 169 hits (T 0.503q, E 0.704q, at the F5 column bound) behave exactly like prime controls and W52 prime data; an asymptotic char > C proof still needs the open lower-edge theorem (F4) plus a non-moment structure input, and the p³ test was only shown out of reach of 60-s single-seed search, not decided.
