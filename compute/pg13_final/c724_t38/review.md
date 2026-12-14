# Adversarial review: compute/pg13_final/c724_t38 (goal W3-724t38: case 7-24, t4 = 38)

Reviewer re-ran everything below from the repository root at nice 19 on at most 2 cores (`taskset -c 0,1`).
Scratch files are in a private scratch directory. Nothing in the repository was edited except this file. Nothing was committed.

## Per-claim verdicts

| # | claim | verdict | evidence (re-run by reviewer) |
|---|---|---|---|
| 1 | sha256 of every file in SHA256SUMS | **OK** | `sha256sum -c SHA256SUMS`: all 31 entries OK. |
| 2 | Written proof: sum_P f = t1(t1-1) - 2t1t2 - 5t1t3 = 3,105 by (E2) | **OK** | f = 2C(v1,2) - 2v1v2 - 5v1v3. The (E2) identities sum C(v_i,2) = C(t_i,2) and sum v_i v_j = t_i t_j are proved in sec_02_prelim (two lines meet in exactly one point). 115*114 - 4830 - 5175 = 3105. |
| 3 | On S: f = (8/3) v1 (2 - v2 - 2v3) <= 0 | **OK** | Re-derived by hand: v4 = (23 - v2 - 2v3)/3, so v1 - 1 - 2v2 - 5v3 = (16 - 8v2 - 16v3)/3. v2 + 2v3 is congruent to 2 mod 3, so it is >= 2. The proof holds for every v4, so for every k, and also for v1 = 0, where f = 0. |
| 4 | Outside S: f = (1/3) v1 (29 - 8v2 - 16v3), positive only on (10,1,0,3), f = 70 | **OK** | Re-derived: 3v1 + 2v2 + v3 = 32. f > 0 needs v2 + 2v3 <= 3, and v2 + 2v3 must be 1 mod 3, so (v2,v3) = (1,0), giving v1 = 10, v4 = 3 and f = 10*21/3 = 70. `check_handproof.py` confirms this by enumerating all 26 S-types and 14 outside types (no v4 <= k cut). |
| 5 | 70 x_tr >= 3105 gives x_tr >= 45 > 42 = 2t2, contradicting Lemma l2T(a), T = 2 | **OK** | Lemma l2T(a) (sec_07, proof via Lemma triple + Prop. tmax(a)) gives x_tr <= T t_w for every T >= 2, with w = 2 at s = 24. (RB) counts pairs (triple point, 2-secant), and Lemma triple says each triple point lies on exactly one 2-secant. Positive control: the old survivor satisfies (E2) and gives sum f = 3105 exactly (triple contribution 4410), so the identity is exercised on a real level-one solution. |
| 6 | Dependencies: only (E2) + Prop. tmax(a). Nothing new to trust | **OK** | The old route used l2T(b) with T = 3, whose written proof also goes through Prop. tmax(a). The new route drops Lemma P(P1), the 2,819 level-2 certificates and Lemma bb. W1 (DRAT proofs of tmax(a) not stored) is still open, as the worker states. |
| 7 | certs/T2int: multipliers (2,-2,-5) on rows C(v1,2), v1v2, v1v3. Repo verifier TMAX=2 prints CASE IMPOSSIBLE | **OK** | `git status` shows `compute/lemmaT25/verify_l2bbTg.py` unmodified (last commit ed03e4d). The verifier rebuilds the type list from definitions and asserts that it equals the file's (`type list differs`). It asserts t4box == TMAX*t2 and rebuilds the rows itself. Output reproduced: 40 types, 1 Farkas leaf, 0 vectors, CASE IMPOSSIBLE (7,24,38). |
| 8 | check_farkas_T2.py: exact, plain box, max w.x = 2940 < 3105 | **OK** | Reproduced: `y.b = 3105`, `max = 2940`. The checker is stdlib-only, imports no repository code, rebuilds the types (asserts equality with the file) and the 20 equations in the stated order. It hard-codes T = 2 and x_tr <= 2t2. |
| 9 | certs/T2 (generator output): single Farkas leaf, both checkers accept (953.03 < 1406.84) | **OK** | Reproduced. **Regeneration:** `TMAX=2 T4BOX=1 P=13 l2bbTg.py 7 24 38` reproduces sha256 e5c609e1... bit for bit. |
| 10 | No silent restriction in the encoding | **OK** | The type lists of the T2/T2int files are the full v4 <= k = 7 list (26 S + 14 outside = 40), as in the paper's (B1) box. The only extra bound is x_(10,1,0,3) <= 42, which is (RB). The written proof uses no k bound at all. Negative control: deleting the triple type from the file makes both checkers fail with a type-list assertion. |
| 11 | Negative controls | **OK** | Both checkers reject: multipliers (2,-2,-6), (2,-2,0) and (-2,2,5); the same file with t4box = 63 / TMAX = 3 (max 4410 > 3105); the T2int multipliers on the t4 = 37 type set (R = 2204 < 70*36); and TMAX=3 on the real T2int file (t4box assertion). Note: with (2,-2,-4) the repository verifier accepts and the stdlib checker rejects. This is expected and sound, because the repository verifier first tightens the root box by propagation (rule B2, proved in Lemma bb). It shows that the two checkers are not equivalent, and the claim does not need them to be. |
| 12 | certs/BB_T3 (T = 3 + (P1) as v1 >= 3): 47 nodes, 7 vectors, all level-2 certified, CASE IMPOSSIBLE | **OK** | Reproduced. `diff` of verify_l2bbT4bb.py and l2bbT4bb.py against the c724_l2box originals shows only the BB restriction (plus docstring and a print line). Regeneration reproduces sha256 88a5259e... bit for bit. Node count 47, 28 types, and all 7 vectors are among the certified vectors of the T = 3 tree (checked by matching full type vectors). |
| 13 | certs/T3 .gz: uncompressed sha256 2e0924568cdcf968... = Table tab:A724 / results/counting/c724_l2box/run_47537866724.txt | **OK** | Decompressed: 11,482,597 bytes, sha256 2e0924568cdcf968a139e83efde98886876e92053660833a650a2c3f820252b9, equal to the logged `cert=2e0924568cdcf968`. 81,823 nodes, 2,820 vectors. Triple counts: 63 for 2,332 vectors, 62 for 488. |
| 14 | T3 tree verify (TMAX=3): 2,820 vectors, 2,819 certified, 1 not certified | **OK** (identical to stored verify_T3.out and logged run) | Re-run by reviewer with `compute/c724_l2box/verify_l2bbT4.py` on the decompressed archive. |
| 15 | check_survivor.py: 20 equations hold, 3 S-points with v1 < 3, 63 triples > 42 | **OK** | Reproduced. Matches the survivor printed in Prop. A724 and the reviewer's own sum-f identity check. |
| 16 | .tex snippet numbers | **OK** | 3,105; (8/3)v1(2 - v2 - 2v3); v2 + 2v3 in {0,1} gives 3v4 in {23,22}; outside v2 + 2v3 + 3v4 = 10; (1/3)v1(29 - 8v2 - 16v3); v2 + 2v3 <= 3 and 1 mod 3; f = 70; 45 > 42; 70*42 = 2,940; hashes 71cc5e0676bfe1df and e5c609e18f839b9d; 81,823 / 2,820 / 2,819 / 488 / 2,332; 28 of 40; 47 nodes; 2p+1-s = 3; the remark tuples (R, ceil(R/70), 2t2) for t4 = 38..41 match `check_handproof.out`. All verified. |
| 17 | Side: T = 2 certificates for 7-24, t4 in {31,...,37,39,40}, accepted by verify_l2bbTg.py TMAX=2; stdlib checker only 35-38 | **OK** (not part of W3) | Reproduced all 9 CASE IMPOSSIBLE results. The stdlib checker accepts 35, 36 and 37 (and 38). It fails on 32-34 and 39 (they need propagation), and on 31 and 40, which have no root Farkas leaf. The worker's summary lists "32-37 and 39" as single leaves, and the side/ directory also contains t4 = 34 (9 files). That is consistent with the snippet's "all nine files". |
| 18 | No absolute paths in archive files; folder excluded from git | **OK** | grep for /home, /tmp, /root outside work/ finds nothing. `git check-ignore` gives .git/info/exclude:9 `compute/pg13_final/`. |

## Remarks (non-blocking)

1. **Integration is incomplete.** The snippet replaces the t4 = 38 paragraph of Prop. A724 and item (iii) of "Status of route A". The paper also cites Lemma P(P1) for the t4 = 38 survivor in other places, all of which must change if the snippet is adopted:
   - "Status of route A" item (i);
   - sec_07 about line 886 ("uses Lemma P(P1) in three places");
   - sec_08_main.tex lines 279-281, 322, 434-435 and 442;
   - sec_09_verification.tex lines 163-164, 265, 334-335, 347-350, 378 and 395;
   - the Prop. A724 tag line and Table tab:A724 (the "1 survivor" row could cite the new root leaf).

   Also, Remark rem:A724T2 says the T = 3 certificate is "not archived"; it now is.
2. In the snippet, Prop. A724's proof for t4 = 38 uses Lemma l2T(a) directly. It no longer uses Lemma bb or Lemma level2 for this value, so the sentence "the written ingredients" should be adjusted to match.
3. For t4 = 39 the same written inequality (R = 3990 > 70*48) gives a one-line exclusion that needs no propagation. This is stronger than "one-leaf certificate via propagation", and it would remove the DRAT split from the proof path if the authors want that (outside W3).
4. Reproducibility depends on the platform (numpy 2.5.3 / scipy 1.18.1 / highspy). The reviewer's regeneration on this machine matched all hashes for T2 and BB. T3 was not regenerated (the archived file matches the logged hash).

ACCEPT: yes — the written level-one argument (70 x_tr >= 3105 > 70*42) is correct for every k. It is confirmed by two exact checkers on certs/T2int and by the generator output certs/T2, which regenerates bit for bit. Every hash and number checks out. It depends only on (E2) and Prop. tmax(a), so W1 remains the open item. The snippet still needs follow-up edits in sec_07/08/09 wherever (P1) is cited for t4 = 38.
