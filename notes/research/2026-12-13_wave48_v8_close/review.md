# Adversarial review: W48 v8-close (memo.md, scripts/, out/)

**Scope.** I re-derived the cube cover, the Frobenius reduction, Lemma P bookkeeping and the profile list. I audited all 28 `out/q8_*.jsonl` files and `aggregates.jsonl`, re-ran parts of the lead pipeline (bit-for-bit hash reproduction), and built an **independent encoding**. Everything ran in a reviewer scratch directory outside the repository. My encoding uses:
- its own GF(8), built from t³+t²+1 (the lead uses X³+X+1);
- its own PG(2,q) with a different point order;
- pysat sequential counters (at least 1, at most 4 on every line, and exact load on each pencil line);
- a **different symmetry scheme (B)**: the three 3-lines go on l∞, x = 0, x = 1; (1:0:0) and (1:1:0) ∈ S; (0,0) ∈ S;
- **different cubes**: the third point of S on l∞ × the two remaining points on x = 0.

I also checked TRIED_LOG, BARRIERS_INDEX, the W43/W45 memos and reviews and the W48 q = 27 review, and ran one web search. Compute was about 8 CPU-min, one core, nice 19. I edited no repository file other than this one and committed nothing.

## Per-claim verdicts

| # | Claim | Verdict |
|---|---|---|
| 1 | **(0,6,3,0) ↔ (0,0,6,3), s = 21/22, UNSAT (LRAT)** | **CONFIRMED.** The jsonl files hold 42 + 42 distinct cube CNF hashes, all `UNSAT`/`VERIFIED`, and agg.py reproduces ee17149e… and 7c4e5cad…. Re-running the lead's pipeline on cube 17 gives the same CNF sha 602d1a9b… and proof sha f464ac1b… (CaDiCaL 3.1.0). **Independent:** my encoding (scheme B, my own cubes, no Frobenius) gives **126/126 cubes UNSAT**, at most 2.0 s per cube and 191 s in total, with no LRAT on my side. The same encoding finds a **SAT** (2,5,2,0) set with \|S\| = 18 within the first placement, so it is not trivially UNSAT. |
| 2 | **(0,3,6,0) ↔ (0,0,3,6) UNSAT (LRAT)**, 840 cubes | **CONFIRMED** as a certificate: 840/840 VERIFIED, aggregate 744159ec… reproduced from the records. Independent: my encoding gives **45/45 sampled cubes UNSAT** (cubes 0–14, 1250–1264 and 2505–2519 of my 2520). That is a sample, not a full independent re-run. |
| 3 | Cube cover (`vertical_cubes`) is exhaustive and the cubes partition the models | **CONFIRMED.** Every pencil line other than l∞ is vertical, and O is its only non-affine point, so it carries exactly k − σ affine points of S. The known symmetry-breaking points are unit clauses, and all other affine points of the line are fixed true or false. The load placement on x = c (c ≠ 0, 1), together with the fixed e-literals on x = 0, x = 1 and l∞, determines every pencil load. Raw counts re-derived by hand all match the headers: 126, 2520, 756, 1890, 15, 6, 756, 630, 105, 756, 840, 42, 42, 6300. |
| 4 | Frobenius reduction (factor 3) | **CONFIRMED and sound.** φ fixes O, x = 0, x = 1, l∞, (0,0), (0,1) and (1,0), and it permutes the x = c lines. The constraint set is semantically φ-invariant, because the totalizers are symmetric in the pencil lines. `frob_reduce` drops a cube only when that cube is the image of an earlier representative, so it is sound even if a vert list is not φ-closed. Free action holds in every class here: no x = 0 choice and no placement is φ-invariant, except where the other factor breaks the symmetry (σ=1 (1,0,8,0) and (1,5,3,0) via the single load-1 placement). All 14 classes reduce by exactly 3. **Nit:** the q = 4 test with verts 0,1,2 (18 → 18) does not test the Frobenius reduction, because {0, 1, 2} is not φ-closed at q = 4. |
| 5 | Empirical cover test | **Accepted as supporting evidence.** It is exhaustive at q = 4, 5 and a capped MiniSat enumeration at q = 8, 9, so those samples are not uniform. The proof in §2 carries the claim; the test is a sanity check. |
| 6 | All 44 window profiles with V < 4 are excluded | **CONFIRMED.** I enumerated them independently: 2 at V = 0, 4 at 8/9, 6 at 14/9, 10 at 2, 8 at 20/9, 4 at 26/9 and 10 at 32/9. Window: s² − 37s + 292 ≤ 0 gives [12, 25]. I matched every profile to its exclusion: certificate, Lemma-P partner, or partner outside the window. The 4 window exclusions are σ0 (0,2,7,0) s=25, σ1 (0,7,2,0) s=12, σ0 (1,0,8,0) s=25 and σ1 (0,8,0,1) s=12. The unpaired profiles (a4 > 0 with σ = 0, or a1 > 0 with σ = 1) are each run directly. The levels below 2 rest on W45, which was reviewed. |
| 7 | 20/9, 26/9 and 32/9 classes LRAT-UNSAT | **CONFIRMED** from the records. All 14 aggregates are complete: no missing or bad cubes, no duplicate CNF hash across the 4970 cubes, and both parts present for each split class. Sums: 4970 cubes, 102.3 CPU-min solving, 19.6 CPU-min checking, maximum 16.41 s per cube, matching the memo. Re-ran (5,4,0,0): agg 92915dbd… reproduced bit for bit. |
| 8 | V = 4 attained by the W43 (2,5,2,0) witness; minimum over all 73 points is 4 | **CONFIRMED.** I re-ran `check_witness.py`. Independently, my own encoding found another \|S\| = 18 set with pencil loads [1,1,2,2,2,2,2,3,3] at O, which is V = 4. |
| 9 | **V\*(8) = 4 exactly (solid)** | **CONFIRMED**, conditional on the cover proof (re-derived) and on the W45 certificates for V < 2 (reviewed there). The LRAT proofs were checked by the lead and deleted. The repository keeps hashes plus a deterministic regeneration path, and I reproduced two of them. |
| 10 | Comparison with q = 7: "ladder breaks at (1,6,1,0) and its partner" | **INCOMPLETE.** W43 has 4 realised V = 2 profiles at q = 7: (1,6,1,0) ↔ (0,1,6,1) **and** (4,4,0,0) ↔ (0,4,4,0). |
| 11 | §4 "q = 8 is more rigid than q = 7" | **HEURISTIC; the wording overreaches.** V is not normalised across q (the pencil has q + 1 lines and the window changes), so V\*(8) = 4 > 2 = V\*(7) is not a like-for-like rigidity comparison. The sound part is the qualitative statement that V\*(8) > 0 for a non-prime q. |
| 12 | §5 "Refuted: 'V\* > 0 marks primes'" | **CONFIRMED as a refutation of the biconditional, but the directions are mislabelled.** q = 8 refutes "V\* > 0 ⇒ q prime". q = 5 (and q = 3) refute "q prime ⇒ V\* > 0". State each direction explicitly. |
| 13 | "char 3 ⇒ V\* = 0 may be a small-q effect" (citing the q = 27 memo as unreviewed) | **NEEDS UPDATE.** The W48 q = 27 memo is now reviewed (GO as a negative result). Its review requires the wording "the additive (graph-F₃-affine) ansatz gives no U2/B0 set at q = 27, 81". The elation-invariant model is still undecided at q = 27, so V\*(27) is open. Do not write "the mechanism dies". |
| 14 | ROUTE TO PROOF: no | **AGREED.** |
| 15 | Novelty | **Acceptable** with "not found in the repo / literature read". The web search (one query) found no SAT/LRAT treatment of (1..4)-sets of PG(2,8). Not a repeat: this executes the W45-vstar-arithmetic untried variants 1–2 (TRIED_LOG line 3309). |
| 16 | Hygiene | (a) The kept-proof directory holds **45** gzipped proofs: the 42 (0,6,3,0) proofs plus 3 (0,3,6,0) proofs c0–c2. The memo says 42. (b) `scripts/__pycache__/` is inside the lead directory; delete it before any commit. (c) Cost figures are inconsistent: `run_all.sh` says "about 125 CPU-min", the memo §6 says "about 2 CPU-hours", the memo header says 130 CPU-min. Harmonise. (d) Recorded runs used per-cube timeouts of 120–600 s and a `budget=`, while run_all.sh uses 600 s. As noted, this does not affect the hashes. Confirmed: the max solve was 16.4 s. (e) Labels are correct: "unreviewed", solid/data/heuristic. No commits; only the lead directory was written. |

## REQUIRED edits

- **R1 (§3 comparison with q = 7).** Add the (4,4,0,0) ↔ (0,4,4,0) class as a second realised V = 2 class at q = 7, citing W43.
- **R2 (§0.6, §4, TRIED_LOG draft).** Replace "q = 8 is *more* rigid than the prime q = 7" with "V\*(8) > 0 although q = 8 is not prime (V values are not normalised across q, so 4 > 2 is not a rigidity ranking)". Keep "heuristic".
- **R3 (§5 Refuted).** Spell out the directions: q = 8 refutes "V\* > 0 ⇒ q prime"; q = 3 and q = 5 refute "q prime ⇒ V\* > 0".
- **R4 (§0.6, §4).** Update the q = 27 citation to "reviewed (W48-char3-q27)". Use its wording: "the additive (graph-F₃-affine) ansatz has no U2/B0 set at q = 27, 81; the elation-invariant model is undecided; V\*(27) open".
- **R5 (hygiene).** Correct the kept-proof count (45: 42 for (0,6,3,0) plus 3 for (0,3,6,0)). Delete `scripts/__pycache__/`. Harmonise the CPU figures between the memo header, §6 and run_all.sh.
- **R6 (§2 test).** Note that the q = 4 verts 0,1,2 test does not exercise the Frobenius reduction (18 → 18). Note that the q = 8/9 samples are capped MiniSat enumerations, not uniform samples.
- **R7 (§5 Solid).** Add "independently re-checked by the reviewer: (0,6,3,0) 126/126 cubes UNSAT with a different field modulus, point order, symmetry scheme and cube family (no LRAT); (0,3,6,0) 45 sampled cubes UNSAT; hashes reproduced for (5,4,0,0) and (0,6,3,0) cube 17".

## GO / NO-GO

**GO as certified data** once R1–R7 are applied:
- V\*(8) = 4 exactly.
- Every exclusion is backed by an LRAT certificate, Lemma P or the moment window.
- No q = 8 verdict depends on HiGHS any more.
- The cube cover and the Frobenius reduction are correct.
- The headline class is reproduced by an independent encoding.

**NO-GO as a route.**

SURVIVES AS ROUTE TO PROOF: no — V\*(8) = 4 is a correct, certified finite-q fact about one restricted shape (low-variance pencils). It holds at a non-prime q, so it carries no primality input. It gives no lemma uniform in q.
