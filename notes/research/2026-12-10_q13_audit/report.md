# Adversarial audit: "PG(2,13) has no cap-4 blocking set, c(PG(2,13)) = 5"

Repo: /home/user/erdos-1159 (branch dev). Nothing in the repo was edited.
There were 7 audit items, each audited through 3 independent lenses (21 reports). I re-checked the serious gaps myself in the repo; those are marked [verified by synthesis].

## 0. Bottom line

- **No lens found a mathematical error or an uncovered subcase.** No lens found a wrong UNSAT, a missing item or an unsound drop rule. Every recorded number that was recomputed independently matched: case lists, t4 windows, drop counts, CNF clause sets, certificate hashes, and acceptance re-runs.
- **Most "gaps" are gaps in statement, archive or provenance.** The paper relies on steps it does not state, or on results the repo does not hold. A referee would reject the current text for these reasons even though the mathematics holds.
- **Two results are still pending, and the paper discloses both.**
  - The 11 cases still open (7-26 ... 10-33) are not closed. The theorem "c(PG(2,13)) = 5" cannot be claimed until they are.
  - Lemma Delta has not been read by a human expert. The exclusion of s = 23 depends on it.
- **There is one real code defect.** lrat-check-strict has an unpatched heap overflow (1 lens). It has no impact on the actual runs, because lrat-trim must also verify every item.

## 1. Verdicts per item

| item | lens 0 | lens 1 | lens 2 |
|---|---|---|---|
| reduction (24 cases) | sound | gap-minor | sound |
| coverage (allt4q split) | gap-minor | sound | gap-minor |
| dcnf (direct CNF relaxation) | sound | sound | sound |
| d1 (R8g / D1 / D1o / R11d) | gap-minor | gap-minor | gap-minor |
| lemmaT (Lemma T, TMAX, 6-24/6-25/7-24) | gap-minor | gap-minor | gap-minor |
| pipeline (xcc + DRAT routes, checkers, acceptance) | gap-minor | gap-minor | gap-minor |
| closedcases (12-13 closed cases) | gap-minor | gap-minor | gap-minor |

No lens gave the verdict gap-serious.

## 2. Deduplicated gaps, ranked by severity

Severity scale:
- **S1:** the claimed theorem would currently be unsupported as written. Fix before claiming.
- **S2:** a load-bearing step that is unstated, unarchived or unbound. A referee would block on it.
- **S3:** provenance or hardening.
- **S4:** nit.

### S1. Load-bearing results not archived and not stated: window kills 6-24/33, 7-24/31, 7-24/32, 10-33/73
- **Raised by:** 3 lenses: reduction L1, closedcases L0, L1 and L2, lemmaT L0. [verified by synthesis]
- **Where the claim lives:** compute/l2cat/items.py lines 1-2 drops these t4 values as "verified level-2 kills". The paper's case table takes its windows from items.py.
- **What is missing:** `grep` over results/ finds no certificate, ITEM line or verifier log for any of them. results/counting/verify_out_p13.txt and polynomial/verify_o_p13.txt still list them as open. polynomial/NOTE.md attributes 7-24/31 to Lemma P/Delta, and 7-24/32 to a patched generator that is not committed. No theorem in the paper states these kills.
- **Consequence:** as written, the closures of 6-24 and 7-24 (and later 10-33) do not cover every t4 left by the stated theorems.
- **Reproduction:** auditors reproduced every one of them lemma-free, with exact verification:
  - 6-24-33: 1 vector, 1/1 certificates
  - 7-24-31: 4/4
  - 7-24-32: 439/439
  - 10-33-73: 6/6
- **Fix:**
  - Run `compute/l2cat/l2bb.py` + `verify_l2bb.py` (P=13, LEMMAS unset) for the 4 items. Commit the certificate JSONs and the verifier outputs under results/counting/l2kills/. Total run time is about 2 min.
  - Add a proposition next to Thm poly: "6-24/33, 7-24/31,32, 10-33/73 are excluded by level-2 certificates (unconditional)".
  - Change items.py and the table caption to cite that proposition.
  - Cite the lemma-free run for 7-24/31. This removes its dependence on Lemma Delta.

### S1. Lemma T and its consequences are not in the paper
- **Raised by:** 3 lenses: lemmaT L0, L1 and L2. [verified by synthesis]
- **What is missing:**
  - Lemma T appears only as a bullet in "Tools" (paper.tex about l.938), and the case table cites it at l.855. Its statement and proof exist only in the docstring of results/counting/lemmaT/lemmaT.py, plus compute/lemmaT25/README.md for s = 25.
  - The following steps are used but never stated: the corollary n <= 6 and the centre argument; "triple point = outside point of type (10,1,0,3) / (10,0,1,3)"; "such a point lies on exactly one LI-secant", which justifies both the composition filter and the root bound x_TRIPLE <= TMAX * t_LI.
- **What depends on it:** the closures of 6-24, 6-25 and 7-24.
- **Status of the mathematics:** all 3 lenses re-derived T1, T2 and the corollary and found no error.
- **Fix:** add Lemma T as a numbered lemma with proof (T1 power sums plus Newton, T2 eta_Q degree <= f, centres, 12n <= 3(22-d)+nd), together with the "exactly one LI-secant" lemma and the root bound B4.

### S2. "What is not machine-checked" (paper.tex l.994-1001) is incomplete
- **Raised by:** 3 lenses: coverage L0 and L2, lemmaT L0 and L2, pipeline L0, closedcases L1. [verified by synthesis]
- **What the list names:** Lemma R8g, D1o, the all-t4 coverage and the dcnf relaxation.
- **What the list omits:**
  - (a) Lemma T, its corollary and B4.
  - (b) The WLOG frames of T3/T4 and the AGL(1,13) representatives in enum3/enum4.
  - (c) Rule R11d.
  - (d) Rule D1 and dropd1.py.
  - (e) Blokhuis-Brouwer 1986 / Lemma P(P1). It is used by D1 at s = 25 (7-25, 6-25), by the 7-24 t4 = 38 survivor, and by the 7-24 t4 = 39 `--tan 3` option.
  - (f) The typeprune claim: certificates for U(t4) imply that a kept k-point exists.
  - (g) The exhaustive-search programs for 6-27 t4 = 40.
  - (h) The integrity of the CI logs (trust base).
- **Fix:** rewrite the paragraph to list every item above.

### S2. D1o and R11d are not stated or proved in the paper; R11d's justification is wrong for the xcc route
- **Raised by:** 3 lenses: coverage L0 and L2, d1 L0, L1 and L2.
- **The problem:**
  - The paper states R8g only as an inequality about the lex-minimal N*. It then says "R8g does not use minimality", which contradicts the statement as given.
  - The statement D1o actually needs is a map statement: for any N in N(F*), any admissible (u,v) and any tangent l_e, h(N) is in N(F*) with Z' = zimg. It exists only in the dropd1o.py docstring §2.
  - R11d is justified in the paper and in dropd1.py §4 as "the lex-leader clauses refute by an empty clause". The xcc dcnf CNF has no clsvec clauses. The correct justification is a corollary of harditems Lemma 2.3: if 1 is in Stab(tau).0, then rank cls(t) <= rank cls(Z) for the leader frame.
  - The dropd1.py §2 proof cites the "uniqueness of the normalising map" from ENCODING §12.1, but that section only shows existence.
- **What depends on it:** the 11 open cases (run with `--drop d1or11d`).
- **Status of the mathematics:** sound. All lenses re-derived it, and drop counts were recomputed independently (D1o 0/80/120 per pencil; kept totals 472,700).
- **Fix:** rewrite R8g as a map lemma with its 5-line proof: h(x,y,z) = (x, y, (z-ux-(e-u)y)/(v-u)), plus the uniqueness computation (the stabiliser is trivial). Derive D1 (lex) and D1o (any injective K_t) as corollaries, with the rule "one key only, never a union; never with --elz". Add R11d as a corollary of Lemma 2.3, and promote Lemma 2.3 out of harditems/NOTE.md, which is still labelled "exploration, not evidence".

### S2. 6-24 t4 = 36: cited evidence not archived; ">= 60" claim not derived
- **Raised by:** 3 lenses: lemmaT L0, L1 and L2, closedcases L0 and L1.
- **The problem:** paper l.854 cites "597/597 TMAX=3" and ">= 60 outside points of type (10,1,0,3)". Neither is in the repo: lemmaT/certs holds only l2_6_35_T4 and l2_7_33_T5. [verified by synthesis]
- **Reproduction:**
  - The level-1 LP minimum of x is exactly 60.
  - A hand derivation exists: all S-points have v4 = 6, Σ_out C(v4,2) = 270 and Σ_out v4 = 360 give 60 <= x, against x <= 3*t2 = 45.
  - The 597/597 run was also reproduced.
- **Fix:** add the three-line derivation to the paper, and archive the certificate or log of the TMAX=3 run.

### S2. Stale or contradictory paper text: Q1 bullet (l.808-812)
- **Raised by:** 2 lenses: lemmaT L0 and L2. [verified by synthesis]
- **The problem:** the bullet still says that tomography lowers the bound "to 4", and that only 6-24/35 and 7-24/33 are excluded. This contradicts the case table (TMAX = 3, 6-24 and 7-24 closed).
- **Fix:** rewrite the bullet.

### S2. Missing CNF-rebuild acceptance and unbound leaf CNFs in the DRAT routes
- **Raised by:** 3 lenses: pipeline L0, L1 and L2, closedcases L0, L1 and L2.
- **The problem, per route:**
  - **8-25 primary route:** no script rebuilds the 6,600 CNF hashes. item.sh line 7 appends an unlogged `$EXTRA` to the gen2 flags. [verified by synthesis]
  - **7-24 t4 = 39:** accept739.py checks only indices and verdicts. The tier-B certificate (27 MB, 73558a2c...) is not archived.
  - **9-28 / 10-31:** only the base CNF hashes are rebuilt. The 220 leaf CNFs per item (base + units.py) are bound only by an unverifiable leafdigest. The shas of item.sh and units.py are not logged.
- **Mitigation:** sampled rehashes all matched: 8-25 at 265, 40 and 12 samples; 7-24-39 at 10 samples; 9-28 and 10-31 bases. Item lists are exact. git shows item.sh and units.py unchanged since before the runs. 8-25 is also closed by the cube-and-conquer route.
- **Fix:**
  - Commit full rehash scripts and outputs for 8-25 (about 2 CPU-h) and 7-24-39 (about 8 CPU-h).
  - Make check_base.py rebuild a sample of leaf CNFs with units.py.
  - Log the shas of units.py and item.sh in future runs.
  - Write ENCODING §19 generically in k, so that it covers 10-31.

### S2. 6-27 t4 = 40 has no DRAT/LRAT certificate
- **Raised by:** 2 lenses: closedcases L0 and L2 (and L1 as a note), pipeline L0.
- **The problem:** the value is excluded only by exhaustive exact search (three programs, 112/112 items). This contradicts the closure rule in results/q13_cap4_status.md ("every item UNSAT with drat-trim s VERIFIED").
- **Fix (preferred):** run 6-27 through the allt4q/xcc route, which covers every t4, so the case gets an LRAT closure. Otherwise state the weaker standard and list the programs in the trust base.

### S2. Archive of large level-2 certificates and survivors
- **Raised by:** 3 lenses: lemmaT L1 and L2, closedcases L0 and L2.
- **The problem:**
  - Only ITEM lines with hashes exist for 7-24 t4 = 35, 36, 37, 38, 40 and for 6-25 t4 = 33..37. The certificates are 30-173 MB.
  - The 7-24 t4 = 38 survivor (it violates BB86) is recorded only as prose in compute/c724_l2box/README.md.
- **Mitigation:** regeneration is deterministic. Auditors regenerated 7-24-35, 7-24-38, 7-24-40 and 6-25-33..37 and got identical hashes.
- **Fix:**
  - Publish the certificates, or give regeneration commands with the expected hashes in the paper.
  - Archive the SURV line.
  - Add a `v1 >= 2q+1-s` option to the verifier, so that 7-24-38 ends in CASE IMPOSSIBLE mechanically.

### S2 (opportunity, raised by 1 lens; strongly recommended). Simpler and stronger route for 6-24 and 7-24
- **Raised by:** lemmaT L0, with partial confirmation from L2 (MILP).
- **The proposal:** T3 (TMAX = 2 on any line with |S\l| = 22, which includes 2-secants at s = 24) is already proved. With the root bound x <= 2*t2 it kills 6-24/35 and 7-24/35..40 at level 1, in about 1 s each, with exact verification.
- **What it removes:** the dependence of these cases on BB86, on T4/T5/T6, and on the 18,480-item SAT split for 7-24 t4 = 39.
- **Fix:** run `compute/lemmaT25/itemg.py` with TMAX = 2 on 6-24 (t4 = 33, 35, 36) and 7-24 (t4 = 31..40). Archive the results and make this the primary route; keep the old routes as cross-checks. This also simplifies the S1 window fix.

### S3. lrat-check-strict heap overflow (raised by 1 lens; real code defect)
- **Raised by:** pipeline L2.
- **The defect:** in addClause, `if (tableSize+size >= tableAlloc) tableAlloc = tableAlloc*3>>1` grows the table only once, so a long or duplicate-literal lemma overflows the heap. The auditor reproduced it with ASan. I confirmed that the patch does not touch this line. [verified by synthesis]
- **Impact:** none on the actual runs. Honest lemmas have at most 169 literals, and lrat-trim must also verify every item. But xccl is declared untrusted.
- **Fix:** grow the table in a loop, reject duplicate literals and size > nVar, and add an ASan test to test_xcc.py.

### S3. Unpinned code and tools
- **Raised by:** 3 lenses: d1 L0, L1 and L2, pipeline L0 and L2.
- **The problems:**
  - accept.py prints but does not pin the shas of dropd1o.py (e86e8c735c11fb35) and dropd1.py (92da09561674a3ef).
  - accept.py does not assert the mkcaseq sha (it currently matches f40d9ff35ae7fa22).
  - drat-trim is cloned at an unpinned HEAD, and its commit is not logged. The DRAT routes rely on that single checker.
- **Fix:**
  - Pin the three shas in accept.py and refuse a mismatch.
  - Log the drat-trim commit.
  - Re-check a sample of DRAT proofs with a second checker (drat-trim -L to lrat-check-strict or lrat-trim, or cake_lpr).

### S3. Other process issues
- **Single --drop per case:** at m = 2, D1 is not a subset of D1o. Assert one --drop per case (d1 L1).
- **--subset exit code:** accept.py --subset returns exit 0. Give it a distinct code (pipeline L0).
- **check_base.py duplicate test:** it compares `w[4]` against a prefix-stripped value, so the de-duplication step it needs is unscripted. Fix the comparison (pipeline L0).
- **TOCTOU wording:** NOTE §3 claims "cannot alter the CNF undetected", which overstates the TOCTOU protection. Reword it (pipeline L1).
- **Plan certificates:** 7-27 and 8-29 cannot be regenerated from plan_cmds.sh. Record the commands (coverage L2).

### S4. Nits (1 lens each unless noted)
- **Counting checkers:** verify_certs.py and mycheck.py do not assert that z = 0 when k = None. The paper wrongly says that no checker tests this; verify_o.py does. Raised by 1 lens; a second lens independently asserted the property in its own checker.
- **Lemma Delta (ii):** spell out the total-degree argument and that π(b-aY,Y) ≢ 0. Raised by 2 lenses.
- **Lemma P:** add the hypothesis s >= p+1.
- **"No Farkas certificate" for 7-22:** the claim holds at level one only; note that Delta_1 also excludes the case.
- **Bound s <= 1+3k+2(q-k):** it is not sharp (it ignores the tangent). This is harmless.
- **harditems §2.3 "steps 3-6 fix every line through P0":** step 5 does not. Same wording in dropd1 §1 and dropd1o §1.
- **harditems l.18 "type forced":** true only for single-type cases. Raised by 2 lenses.
- **xccl version 1.3:** missing from the paper. The NOTE samples only one full UP-implication check.
- **NOTE "minimality dropped":** say "beyond the tangents at P0 and Q1".
- **Stale status text:** results/q13_825/README.md still says "under review". The status file says "TMAX 4" for 7-24/33, but the certificate uses TMAX = 5.
- **Misnamed test sets:** test_sets/q7_cap4_k*_s*.txt are not minimal, so their names do not describe the minimal case.
- **cnf4.py docstring:** it cites a README that does not exist.
- **Closed-case count:** the paper says 13 closed cases in Q1, while the status table lists 12. Reconcile the numbers.

## 3. Declared dependencies (not defects, but they must stay visible)
- **Lemma Delta:** not yet checked by a human expert. All 3 reduction lenses re-derived it, and random tests at p = 5 and p = 7 found no violations. It is needed for 6-23 and 7-23, i.e. for s >= 24. 7-22 has an independent hand proof.
- **Blokhuis-Brouwer 1986:** a published result, reproved in the paper as Lemma P (P1). It is used for 7-25 and 6-25 (D1 with m = 2) and for 7-24 t4 = 38 and 39. The S2 "opportunity" route removes it from 7-24.
- **CI log integrity:** collect.sh pulls the logs from the Actions API, and these logs expire.
- **11 open cases:** 7-26 ... 10-33 are not closed yet. The claimed theorem requires all of them, accepted with `accept.py --drop d1or11d` after the S2 D1o/R11d text is written.

## 4. Priority action list
1. **Window kills:** archive the four kills and add a proposition (S1). About 10 min of compute.
2. **TMAX = 2 route:** run itemg.py with TMAX = 2 on 6-24 and 7-24 and archive the results (S2 opportunity). About 1 min of compute; it simplifies everything else for those cases.
3. **Paper text:**
   - add Lemma T, B4 and "exactly one LI-secant";
   - restate R8g as a map lemma, with D1/D1o corollaries;
   - add R11d as a corollary of Lemma 2.3;
   - add the 6-24/36 three-line argument;
   - fix the Q1 bullet;
   - complete the not-machine-checked list.
4. **Rehash and acceptance scripts:** 8-25 (full rehash), 7-24-39 (full rehash), 9-28 and 10-31 (leaf sampling). Archive the outputs.
5. **6-27:** move it to the xcc/LRAT route, or downgrade the closure rule.
6. **Hardening:** fix the lrat-check-strict growth loop; pin the dropd1, dropd1o, mkcaseq and drat-trim versions; get a second-checker sample for the DRAT routes.
7. **Human review:** get an expert to read Lemma Delta, Lemma T and Lemma 2.3/R8g.
