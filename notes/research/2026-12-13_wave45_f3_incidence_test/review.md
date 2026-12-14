# Review — W45-f3-incidence-test (adversarial)

Reviewer scope: memo.md, scripts/, out/. Independent code in the reviewer's scratch directory, outside the repo:
- my own PG(2,q) for q = 5, 7, 9, 11 (GF(9) built as F_3[i]);
- a pysat/CaDiCaL 1.9.5 window solver with sequential-counter cardinalities and no symmetry breaking, with an assertion check on every model;
- an F_3 rank routine.

Compute: about 6 CPU-minutes, one core, nice 19. No repo files were edited apart from this review. Nothing was committed.

## Per-claim verdicts

**C1. Proposition 2.1 (F_3 layer is implied by the pencil) — CONFIRMED (re-derived), with wording fixes.**
- Part 1: (I_P) is the double count Σ_{L∋P} n_L = s + q·x_P with the line PO removed. Rechecked exactly on random sets at q = 5, 7, 9, 11.
- Part 2: re-derived line by line.
  - Σ_{P∈L} G(P) = q·g_L + Γ.
  - Γ ≡ q(s − q − σ), from (b′) over M∖O.
  - Summing the right-hand sides over L gives q(s − q − σ) − q + q·N(L). So N(L) ≡ 1 + g_L when 3 ∤ q.
- Independent cross-check: the incidence matrix H between points P ≠ O and lines L ∌ O has full rank q² over F_3 at q = 5, 7, 11. So G determines g uniquely, consistent with part 2.
- At q = 9 the rank is 36 = 6² < 81. That is the Hamada-type rank, so the F_3 dual has a 45-dimensional kernel. This supports the memo's "degenerates when 3 | q".

**C2. F_3-only model feasible on all 24 q = 7 profiles — CONFIRMED.** This follows from C1, so the computation is redundant but consistent.

**C3. "Exact F_3 dual is a worse solver encoding" — PLAUSIBLE.** It is correctly labelled Heuristic (one solver, 300 s).

**C4. Window table: 16 central profiles SAT under [0,4] and [1,5] — CONFIRMED independently.**
- My solver, with an arbitrary pencil-load order and no symmetry breaking, found SAT for all 32 instances (16 profiles × 2 windows), each in ≤ 0.1 s.
- Every model was asserted to have the exact pencil and off-pencil loads inside the window.
- My models differ from the memo's. Example: U2/U3 in [1,5] gives {1:18, 2:12, 3:10, 4:5, 5:4}.
- [1,6] and [1,∞) follow because they are weaker.

**C5. Edge UNSATs (DRAT) — NOT REPRODUCED by me; accepted on the log.**
- Fixing the pencil-load order is valid. All edge profiles have a minority load class of ≤ 3 lines, and PGL(2,q) is 3-transitive on the pencil.
- These rows are redundant with W43 anyway.

**C6. Controls — CONFIRMED.** Exact [1,4] is SAT at q = 5 (U2 |S| = 12, U3 |S| = 13) and q = 9 (|S| = 20, 21) with my code.
- I did not independently reproduce q = 7 U2/U3 UNSAT. Without symmetry breaking it did not finish in about 2 min, so I stopped it to save the core budget.
- The memo relies on its own run plus W38/W43 DRAT. Acceptable.

**C7. Two-point model is a valid relaxation and feasible on all 16 central profiles — CONFIRMED.**
- Every constraint was re-derived and is valid for every (1..4)-set and every O′:
  - row and column sums;
  - Σ k′_j + k0 = s + qσ′;
  - the q² − q far lines each meet every row, every column and OO′ once;
  - the per-point identities at grid points and R_m;
  - the S-incidence sums;
  - both second moments. Pairs in distinct rows and columns, and grid×R pairs, lie only on far lines.
- Column sorting is a valid symmetry.
- I reran U2 and U3 at q = 7 (all O′-types: OPTIMAL, verified) and 0;(6,2,0,0) (all 4 types INFEASIBLE).
- Limitation, not an error: each O′-type is tested separately. The model imposes no joint consistency across different O′ and no constraint on the profile at O′ beyond loads in [1,4].

**C8. "Nothing separates q = 7 from q = 9; nothing uses primality" — CONFIRMED** for the models tested.

**C9. ROUTE TO PROOF: no — CONFIRMED.**

## Repeat / novelty check
- This is not a repeat. It executes exactly the untried variant listed under W43-pencil-variance-ladder (TRIED_LOG, "W38 §2.5's exact F₃ reformulation at the level of individual line incidences, plus two-point … pencil profiles").
- Partial overlaps that the memo should cite:
  - W38 §2.5 itself already states "the congruence N2(x) ≡ 1 + q·g(x) is automatic" and that the slice view "recovers exactly g = ε(N2 − 1). This is circular". Prop 2.1(2) is essentially this remark, written out per incidence and for any profile.
  - BARRIERS row 88 / W34-c1: for B0 (= U2), "standard mod-3 residues … give no obstruction".
  - BARRIERS row 40 / W28-p1 (already cited).
- Literature: one arXiv/web search found nothing on per-incidence F_3 forms for (1..C)-sets (closest: arXiv:2409.14213, k-avoiding sets, unrelated). Prop 2.1 is elementary and folklore-level, and should not be sold as new.

## REQUIRED edits
1. **Prop 2.1(1), overclaim on "all of W38 §2.4".** Only the mod-3 statements of §2.4 follow for arbitrary loads:
   - δ(P) ≥ 1 and e(m) ≥ 1 in the F_3 sense (a line with g ≠ 0);
   - the δ = 1 rule *mod 3*.

   The following are integer or moment consequences of the range [1,4] and are NOT implied:
   - |𝒟| = 2q;
   - Σ_{P∈L∖O} δ(P) = 2q;
   - Σ(δ−2)² = 2q² − 4q;
   - the literal loads "3" and "2" in the δ = 1 rule.

   Rewrite as "all mod-3 statements of W38 §2.4".
2. **Profile dependence.** "Every point lies on a line with n ≢ 1 mod 3" holds only when s − q − k_M + q·x_P ≢ 0 (mod 3). That is true for U2 and U3 when 3 ∤ q, but not for every profile. Say so.
3. **Prop 2.1(3).** "Its solutions are exactly the pairs (x, residues of loads)" needs 3 ∤ q. For 3 | q only feasibility holds; the kernel has dimension 45 at q = 9. Add the remark that part 2 is equivalent to rank_{F_3} H = q² for 3 ∤ q, with H the incidence matrix of points P ≠ O against lines L ∌ O: rank 25, 49, 121 at q = 5, 7, 11 and 36 at q = 9.
4. **Novelty wording.** Replace "Proposition 2.1 in this per-incidence form … not found" with: "Prop 2.1 is an elementary per-incidence restatement of W38 §2.5's own remark (congruence automatic; slice view circular) and of W28-p1; cf. W34-c1 for B0 = U2." Keep the novelty claim only for the window-sharpness data and the two-point-model data.
5. **§3, "no residue-class argument can reproduce it".** Too vague. Replace with the precise statement: "any refutation of a central profile must use both n_L ≥ 1 and n_L ≤ 4 off the pencil (with the exact pencil); residues mod 3 add nothing (Prop 2.1)."
6. **§4/§5 scope.** Say "this two-point aggregated relaxation (each O′ tested separately, no cross-O′ consistency)" rather than "counting relative to two points does not see it".
7. **Hygiene, minor.** `out/f3_dual.txt` lists the q = 7 U2/U3 F3-mode rows twice, because regen.sh runs them in both loops. Dedupe them or note it in the memo.

## Hygiene
- The directory is excluded through `.git/info/exclude` (`notes/research/2026-12-13_wave4*/`). Nothing was committed.
- No proofs or CNFs are in the repo. Scripts, outputs and regen.sh are present and consistent with the logs.

## GO / NO-GO
- **NO-GO as a route to proof.** The KILL verdict for both models is confirmed.
- **GO for archiving** (TRIED_LOG entry plus a BARRIERS note) after required edits 1–6, which are wording and scope only. No result changes.

SURVIVES AS ROUTE TO PROOF: no — the F_3 layer is implied by the pencil alone (re-derived; the F_3 incidence matrix has full rank for 3 ∤ q), every central q = 7 profile becomes SAT once 0 or 5 is allowed (independently reproduced, 32/32), and the two-point relaxation is feasible on all central profiles, so nothing separates q = 7 from q = 9.
