# Adversarial review: wave-22 lead A (structure of the cap-5 set of PG(2,41))

Reviewer scripts (my own code; I did not reuse the lead's scripts) are in
`scratch:w22/review_A/` (`lib.py`, `v1.py`–`v8.py`).
Lead memo: `notes/research/2026-12-11_wave22_leadA_structure/memo.md`. Nothing here is committed.

## Verdict per claim

| # | Claim | Verdict | Reason (recomputed) |
|---|---|---|---|
| 1 | Profile classes of S are 3, 48 and 48, and the class of 3 is the coordinate triangle Δ | CONFIRMED | `v1.py`: classes [3,48,48]; the class of 3 is {(1:0:0),(0:1:0),(0:0:1)}. |
| 2 | The full stabiliser is monomial and has order 48 = (mu4×mu4)⋊C3, mu4={1,9,32,40} | CONFIRMED | Δ is an invariant, so the stabiliser is monomial. PGL(3,41) is the full collineation group because 41 is prime. I checked all 6·40² monomial maps: 48 fix S, using only cyclic permutations, with a,b in {1,9,32,40}. |
| 3 | tetra(41) (A4) has index 4, and its 8 orbits of size 12 merge into two 48-orbits | CONFIRMED | tetra = diag(±1)⋊C3, which is inside G48. The tetra orbits on S are [3, 12×8]. |
| 4 | Recipe: S = Δ ∪ G48·(1:1:2) ∪ G48·(1:4:17), with 99 points | CONFIRMED | `v1.py`: the recipe equals the witness exactly. |
| 5 | Fermat images are {(1:1:16),(1:16:1),(16:1:1)} and {(1:10:4),(1:31:23),(1:25:37)} | CONFIRMED | Recomputed; (1:18:18) = (16:1:1). |
| 6 | S is the only G48-invariant cap-5 set up to the normaliser (2 solutions) | CONFIRMED (solver verdict, no proof certificate) | My own encoding (45 point orbits, 45 line orbits, explicit forbidden subsets) finds exactly 2 solutions with both CaDiCaL 1.5.3 and MiniSat 2.2. The second solution is S with y and z swapped, and it equals the lead's `p41_g48.txt`. The lead labels this correctly as a solver result. |
| 7 | `gsweep.py` supports `toruscyc:m`, but `sweep.py candidates()` never tries it | CONFIRMED | `candidates()` lists only singer, octa, tetra, hesse, hesse_sub, klein and icosa. |
| 8 | The tetrahedral search took 4436 s | CONFIRMED | The sweep memo's log line gives t = 4436 s. I did not time the 0.2 s figure, but my own G48 enumeration took 0.5 s. |
| 9 | Each 48-orbit lies on a 3-dimensional family of degree-8 curves, and on nothing of degree ≤ 7 | CONFIRMED | `v3.py`: the dimension of vanishing forms is 0 for d ≤ 7 and 3 for d = 8, for both orbits. |
| 10 | S lies on no curve of degree ≤ 11, and on exactly one of degree 12, namely φ*(D) | CONFIRMED | dim = 0 for d ≤ 11, and 1 for d = 12. D vanishes on Δ ∪ T. φ*(D) has 195 points, and S ⊂ φ*(D). |
| 11 | "Forced by symmetry: any 9 points lie on a cubic" | CONFIRMED | φ(S) = Δ ∪ T has 9 points, and there are 10 cubic monomials. |
| 12 | Cap-7 witnesses (59, 71, 73, 83, 97, 109): orbit and profile classes, small orbits on invariant curves, no curve of degree ≤ 12, p = 97 is 9 + 12 + 216 | CONFIRMED, but the significance is weak | `v5.py`/`v6.py`. Classes: 59 [15,30,30,60,60]; 71 [21,168]; 73 [9,9,18,36×6]; 83 [19,57×5]; 97 [9,12,216]; 109 [21,63×6]. No form of degree ≤ 12 vanishes on any of these sets. At 59 each 30- and 60-orbit lies on a unique sextic. At 73 two of the 36-orbits lie on a cubic; the 9-orbits lying on cubics is automatic. At 97 the 9 flexes and the 12 Hesse triangle vertices are contained in S, and the remaining 216 points form one class. Caveats: every set has more than 91 points (91 is the number of degree-12 monomials), so "no curve of degree ≤ 12" is the generic expectation. "No larger stabiliser visible" was not tested beyond profiles, and the lead hedges it correctly. |
| 13 | Transplanted recipe blocks only at p = 13, 17, 29, 41 (caps 6, 9, 9, 5); 48 unblocked lines at 37, rising to 122752 at 397 | CONFIRMED | `v4.py` at p = 13, 17, 29, 37, 41, 53, 61, 97, 397: unblocked counts 0, 0, 0, 48, 0, 336, 656, 3296, 122752. |
| 13b | "This is unavoidable: 99 points < 3(p+1)/2" | OVERCLAIM | Blokhuis' bound 3(p+1)/2 exceeds 99 only for p ≥ 67. For p = 37, 53 and 61 the failure is observed, not forced by that bound. |
| 14 | Whole invariant curves block every line only for p ≤ 37, plus degenerate cases and one p = 61 case with cap 13 | REFUTED (as stated) | The lead's own `curvefam.log` has p = 41, m = 4 with 0 unblocked lines: conic (1,16), cap 9, 195 points; and cubic (39,1,27,35), cap 9, 147 points. I recomputed both: 0 unblocked lines, max 9. These cases are not degenerate (cap 9 is far below p). This does not change the conclusion. |
| 14b | For p ≥ 67, the best non-degenerate sample leaves 32 to 2208 lines unblocked | REFUTED (minor number) | Parsing the log, the per-prime best ranges from 32 (p = 73) to 2256 (p = 107). 2208 is a p = 103 row. |
| 15 | G_m SAT (m = 3..7): best cap 5 at p = 13, 19, 37, 41 and 6 at 17, 29, 31, 53; cap 7 at 43, 61, …, 109 | CONFIRMED (for m ≥ 3 only) | Witness files exist for each case. `v7.py` checks 40 toruscyc witnesses for G_m-invariance and their caps; all pass. Note that the m = 2 rows of the memo table give cap 5 at p = 17, 23, 29, 31, so the summary is correct only because it excludes m = 2. |
| 16 | "p = 41 with G48 is the only cap-5 hit among p ≡ 1 (mod 4), 17 ≤ p ≤ 61" | REFUTED (as worded) | The lead's own table and witnesses give cap 5 at p = 37 with m = 3 (`p37_K5_toruscyc_3`, 93 points), and at p = 17 and 29 with m = 2. I verified each with all three verifiers. The statement holds only inside the m = 4 column. My SAT run is UNSAT for m = 4, K = 5 at p = 17, 29, 37, 53, and UNSAT for m = 4, K = 6 at p = 61. |
| 17 | Witnesses re-checked with the three verifiers | CONFIRMED | I ran `src/verify.py`, `verify_pairs.py` and `indep_check.py` on 10 lead witnesses (p = 17, 23, 29, 31, 37, 41, 53, 73, 101, 109). All print OK. |
| 18 | p = 113–271 timeouts; p = 127, m = 6, K = 7 UNSAT | CONFIRMED as log content; the UNSAT is uncertified | `fam2_K7.log` matches. My own encoding with CaDiCaL also returns UNSAT, in 17.9 s, with 171 orbits. Two encodings and two solvers agree, but there is no DRAT certificate. |
| 19 | Structural limit: with Δ ⊂ S, cap K forces m ≤ K−1 | CONFIRMED, with a missing hypothesis | diag(1,a,a) fixes each line through (1:0:0) and acts freely on its points with x·y·z ≠ 0. So any point of S off the sides of Δ gives a line with 1 + m ≤ K points. This needs S ⊄ sides of Δ, which is trivially true for a blocking set. All 40 witnesses are consistent: p13 K6 m=6 has Δ ⊄ S. The follow-up sentence "no closed-form recipe can come from this group" is a heuristic, not a proof. |
| 20 | Chebotarev / "intersective monodromy" explanation | UNVERIFIED (correctly labelled as a heuristic) | Not a proof, and no reference is given. The miss rates fit it, but that is not evidence of a mechanism. |
| 21 | Citation "Green's Problem 68" | Exists; content UNVERIFIED | erdosproblems.com/1159 says #1159 "is mentioned after Problem 68 on Green's open problems list". Green's primary text was not accessible: the Oxford host is not allowed. Repo memo W11 already flags a "[read]" inconsistency in PRIOR_ART.md. The lead uses the label only as a heading, which is fine. |

## Overall verdict

The p = 41 structure results all survive independent recomputation: stabiliser of order 48, explicit recipe, Fermat-cover picture, uniqueness under G48 by two SAT solvers, and the degree-12 curve. The negative "no family" conclusion also stands. The lead's own data say the same, and none of it bears on YES/NO for #1159.

Errors to fix in the memo:
- (a) "Only cap-5 hit for p ≡ 1 mod 4, 17..61" is false as worded. p = 37 with m = 3 is also cap 5, and so are p = 17 and 29 with m = 2. It is true only for m = 4.
- (b) "Curves block only for p ≤ 37" omits two non-degenerate p = 41, m = 4 cap-9 cases.
- (c) The 3(p+1)/2 bound forces failure only for p ≥ 67, not for p ≥ 37.
- (d) The upper end of the miss range is 2256, not 2208.

All four are wording or bookkeeping errors. None of them affects the main conclusions.

Most important surviving fact: the cap-5 set of PG(2,41) is exactly Δ ∪ G48·(1:1:2) ∪ G48·(1:4:17), with |Aut| = 48 = (mu4×mu4)⋊C3. Up to the monomial normaliser it is the unique G48-invariant cap-5 set (2 solutions, two solvers, no proof certificate). The same recipe fails to block for every p ≡ 1 (mod 4) from 37 to 397 except 41.
