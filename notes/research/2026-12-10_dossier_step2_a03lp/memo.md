# Memo: counting constraints (a),(b) and the A03 local-profile LP

Date: 2026-12-10. Sources: two work reports and their reviews (both reviews returned ok=true), and dossier
14_DEEP_DIVES §1 and §5.4. Scratch files are under ./
(constraints/, rev_con/, a03lp/, rev_lp/). No tracked file was changed, nothing was committed or pushed, and no
GitHub Actions run was dispatched.

## 1. Constraints (a) counting window and (b) mod-3 lemma (q = 13, cap 4)

**Proofs: OK.** Worker and reviewer agree. The reviewer re-proved both by hand and with sympy. They match
dossier §1.2 and §1.4.
- (a) Weighting the three identities by (i−1)(i−4) gives t2+t3 = −(s² − 57s + 732)/2, which is exact. So
  s ∈ [20,37], and the t2+t3 values for s = 20..37 are correct.
- Given (s, t4), the spectrum is unique: t2 = 3t4 − (s² − 43s + 549), t3 = T23 − t2, t1 = 183 − T23 − t4.
- (b) If s ≢ 2 (mod 3), every point outside S lies on a 2- or 3-secant. If s ≢ 1 (mod 3), every point of S does.
  Both are the v2 = v3 = 0 case of the point equation (E0).
- The reviewer confirmed the per-case table of D = T23 − v2 − v3 (the non-P0 count of 2- and 3-secants) and the
  t4 windows from plan_t4.txt.

**Already implied?** Yes, completely.
- Counting layer: the window is paper Prop. "quad". The case list, the certificates and typeprune enumerate only
  spectra that solve (I1)–(I3), and every admissible E0 type already satisfies (b). Nothing is left to prune.
- Direct CNF: every dcnf model plus P0 is a cap-4 blocking set of size s. So (a), with the exact D, and (b) hold in
  every model. Adding them removes no model.
- The reviewer tested this on 40 random q = 7 items. For each one, the models projected onto the point variables
  were identical for plain, A, B and AB.
- The only constraint that is not implied is T, the typeprune t4 window. It is sound only through the typeprune
  plan claim, which is already in the trust base.

**Measured effect: slower, never faster.**
- Kissat 4.0.4 with drat-trim on 11 sampled items (7-25 to 7-28). AB/plain total CPU was 1.02 to 1.57, with a
  geometric mean of about 1.165 over the 10 runs that finished. 7-28 #13677 with AB timed out at 1800 s wall.
- Single-variant runs: definitions alone 1.08, A 1.21–1.35, B 1.11–1.24, T 1.56, ABT 1.45.
- Plain CDCL with DRAT is already 53–326x slower than xccl 1.3. The gap grows with the case (7-25 at about 55x,
  7-28 at about 300x).
- All UNSAT results were verified: drat-trim printed `s VERIFIED`, and xccl's results passed both LRAT checkers.
- The reviewer reran 7-25 #20205 and #25692 and got 1.58 and 0.99, against 1.57 and 1.02 reported. Proof sizes,
  node counts and shas were identical.
- The encoding was checked clause by clause. The AB clause prefix is byte-identical to the plain CNF, and its
  sha16 455ad01b5e355a37 equals xccl's canonical sha.
- Controls behaved as expected. Positive: Klein (q = 11) is SAT under plain, A, B and AB. Negative: D−1, D+1 and the
  wrong-direction mod-3 clauses are all UNSAT.

**Recommendation: do not adopt.** Worker and reviewer agree. The constraints add no logical strength, CDCL shows
no speedup, and CDCL is 2 to 2.5 orders of magnitude behind xccl. Building them into xccl would change the
canonical CNF and require a new review, and nothing measured suggests it would pay off. If the owner insists
anyway, the worker's acceptance and regression plan in §4 of the report is sound:
- pinned aug.py with a byte-identical dcnf prefix and a sha check;
- a written soundness lemma, plus positive and negative controls;
- an LRAT export checked by cake_lpr or lrat-trim, because kissat proofs contain about 7.8k RAT lemmas, which
  lrat-check-strict rejects;
- a speed gate on 30–40 items per closed case. Rerunning the closed cases is pointless, because the added clauses
  are implied.

**Disagreements or caveats.** None on substance. Review nits:
1. "Every xccl prune would be RUP over d-defs plus totalizer" holds only if xccl prunes exactly when unit
   propagation conflicts. That is a design requirement, not automatic, and it matters only on the adoption path.
2. "About 1.2x" is a rough figure: single runs on a loaded box. Its direction is robust.
3. The Klein CNFs in constraints/klein/ predate the worker and came from gen_aug.py. No stored result file existed
   for the aug.py Klein controls. The reviewer regenerated them with aug.py and they reproduce exactly.
4. My addition, from the reviewer's q = 7 test: aug.py hits an assertion instead of emitting UNSAT in two
   situations. One is when the P0 type itself violates the mod-3 lemma (3 of 40 items). The other is when
   D = −1 (1 item). Plain was UNSAT in all of these, so nothing unsound happened, but a production version would
   have to handle these cases.

## 2. A03 local-profile LP (dossier §1.4 "next concrete step")

**Setup.** The base LP has profile-count variables x (points of S) and y (points outside S) and the spectrum
t1..t4, with incidence rows and the §1.1 identities. LP2 adds the following, all proved valid:
- t is fixed to each integer solution of the identities;
- ten pair-of-lines rows: Σ a_i a_j = t_i t_j and Σ C(a_i, 2) = C(t_i, 2);
- an s counts as LP2-infeasible only if every integer t for it is infeasible.

The mod-3 lemma is automatic in this LP, because the profiles are integer. All solving used exact rational
arithmetic.

**Results.** An s marked infeasible has a Farkas certificate, checked in exact integer arithmetic. Every feasible
s has an exact basic solution. "Holes" are infeasible s strictly inside the feasible range.

| q | window | base LP infeasible s | LP2 infeasible s | LP2 feasible band |
|---|---|---|---|---|
| 7 | 10–23 | 10, 23 | 10, 11, 23 | 12–22 |
| 11 | 17–32 | 17, 32 | 17, 18, 31, 32 | 19–30 |
| 13 | 20–37 | 20, 21, 36, 37 | 20, 21, 35, 36, 37 | 22–34 |
| 17 | 27–46 | 27, 28, 44 (hole), 46 | 27–29, 44–46 | 30–43 |
| 19 | 30–51 | 30, 31, 50, 51 | 30–32, 48 (hole), 50, 51 | 33–49 except 48 |
| 23 | 37–60 | 37, 38, 59, 60 | 37–40, 58–60 | 41–57 |
| 29 | 48–73 | 48, 49, 71–73 | 48–50, 70–73 | 51–69 |

**Verdict: feasible for every q tested.** There is no infeasible q, so this gives no proof that c ≥ 5. The LP
only trims 2 to 5 values of s at each edge of the window.

**Coverage.**
- Base LP: q = 2..145 and the primes up to 199. Certificates for q = 143–145 were not stored.
- LP2: q = 2..60 and the primes 61–157. LP2 was not run for the primes 163–199, because of the CPU budget.

**Certificate checking.**
- The author re-checked every stored certificate from scratch: base 1079/1079, LP2 11328/11328, and LP2 with every
  integer t 389/389.
- The reviewer checked them against independently built matrices, with their own plane, a brute-force profile
  enumeration and brute-force t sets:
  - base: q = 7–31, 31 certificates checked, 0 failed;
  - LP2: q = 7–29, 212 certificates checked, 0 failed;
  - every LP2-infeasible s has a certificate for every integer t.
- The reviewer's float HiGHS ranges match summary.txt for q = 7, 8, 9, 11, 13, 17, 19 and 23.

**Controls.**
- Exact profiles satisfy every row: q = 7 at s = 16, and Klein at q = 11, s = 21.
- Every cap-4 set the reviewer found by SAT satisfied every row. Exact SAT agreement: q = 4 (s = 7..14) and q = 5
  (s = 9..16) equal the LP2 ranges.
- At q = 7, SAT finds s = 10, 11 and 23 UNSAT, s = 22 UNSAT although LP2-feasible, and s = 12 SAT.
- No LP-infeasible s ever had an actual set.

**Structure.**
- The base-LP infeasibilities are reproduced, for every q ≤ 145 except (8, 12), by two refined mod-3 covering
  inequalities, both re-proved by the reviewer. For example, with r = (s−1) mod 3 = 1, they give
  2t2 + (3/2)t3 ≥ s.
- The extra LP2 infeasibilities are dense Farkas combinations of the pair rows, with no clean closed form.

**Reviewer verdict: ok.** There is no invalid row and no failed certificate. Corrections to the report:
1. **Missed t2=0-only case.** q = 7, s = 22 is also LP2-feasible only with t2 = 0, at t = (15, 0, 7, 35). So the
   t2=0-only cases are q = 13 s = 22, q = 19 s = 49 and q = 7 s = 22. SAT shows that no cap-4 set of size 22 exists
   in PG(2,7), so LP2 is not sharp at q = 7 either, not only at q = 11 s = 19.
2. "The band grows like √q and never closes" is an observed trend up to q ≤ 157 (LP2) and q ≤ 199 (base). It is
   not a theorem.
3. The q = 9 sentence is misleading. LP2 at q = 9 is feasible at s = 13, 16–26 and 28. What holds only at the
   window ends is D = 0, which is where the Baer subplane and the Hermitian unital sit.
4. MILP infeasible verdicts are numerical only. Every infeasibility that matters is LP2-certified anyway.
5. The SAT cross-checks at q = 8 (s = 14, 25) and q = 9 (s = 14, 15, 27) timed out, so those holes have no
   independent existence check.

These are reporting corrections. None of them changes the conclusion.

## 3. Cross-check against the open q = 13 cases, and dossier §5.4 (my additions)

**The LP does not reach the open q = 13 cases.** I derived this from a03lp/pairs_full.log; it is not reviewed.
- All open case sizes s = 26–33 are LP2-feasible.
- Per s, the only integer t that LP2 excludes are t2 = 0 at s = 28 and s = 31, and t2 = 30 at s = 33. Through
  t2 = 3t4 − (s² − 43s + 549), these correspond to t4 = 43, 59 and 83.
- All three values already lie outside the typeprune t4 windows: 7-28 is 44–49, 8-28 is 45–56, 8-31 and 9-31
  start at 60, and 10-33 is 73–82.
- So LP2 adds nothing to the q = 13 pipeline either.

**The §5.4 question, "does every minimum cap-4 set have t2 = 0?": answered no at q = 7.**
- s = 10 and s = 11 are ruled out twice: LP2 certifies both as infeasible, and the reviewer's SAT runs
  (rev_lp/sat7.log, sat7_old.log) report both UNSAT. The same SAT runs found a cap-4 set with s = 12 and
  t = (36, 12, 0, 9).
- So the minimum at q = 7 is 12, and this minimum set has t2 = 12 and t3 = 0: all its defect lines are 2-secants,
  the opposite of Klein.
- Caveats: one SAT model, and I did not rebuild it independently. Neither report draws this conclusion.
- It also follows that the repo's q = 7 witness of size 16 is not minimum. This is consistent with LP2.

## 4. Bottom line

- (a) and (b) are correct, but already implied and slower in practice: do not adopt.
- The A03 LP is correct and certified, but feasible for every q tested: counting over local profiles and pairs of
  lines does not prove c(PG(2,p)) ≥ 5. As §1.4 anticipated, A03 needs a non-counting ingredient.
- No substantive disagreement between workers and reviewers. The open items are reporting fixes (LP §2,
  items 1–3) and the aug.py assertion handling noted in §1, item 4.
