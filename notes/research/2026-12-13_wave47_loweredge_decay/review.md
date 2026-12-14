# Adversarial review: W47-loweredge-decay

Reviewer run: 2026-12-13. Used under 10 CPU-min on 1 core at nice 19. My own scripts are in the scratchpad and are not
part of the repo. I edited no other file and committed nothing.

## What I re-did independently
- **Witness loads.** A new homogeneous-coordinate checker (numpy) loops over all p²+p+1 lines. All 7 witness files
  pass with the stated size, min and max load, and the same histograms as `data/verify_witnesses.txt`.
- **Group invariance.** Using the repo generators, but my own action and normalisation code:
  - `wit_p71_*` is invariant under a group of order 60 (icosa, p = 71).
  - The S4 sets (43, 81), (43, 89) and (53, 105) are invariant under the order-24 octa group.
- **Minimality, rerun with a different solver.** I used kissat 4.0.4 on the memo's CNF (the encoding is the memo's;
  I read it and found the order encoding and the Sinz counter sound for UNSAT).
  - icosa (71, 8, ≤146): UNSAT.
  - octa (43, 8, ≤80): UNSAT.
  - octa (43, 7, ≤88): UNSAT.
  - icosa (29, 6, ≤50): UNSAT.
  - icosa (71, 7, ≤147): SAT.
  - So the "group-minimum" claims are reproduced. They are uncertified, since no DRAT proof was produced.
- **First moment, my own code, both laws.**

  | model | C | last prime E ≥ 1 at K = −7 / 0 / +5 / +7 | log10 E at s = 2p+5 for p = 67 / 71 / 73 |
  |---|---|---|---|
  | binomial (memo) | 7 | 43 / 61 / 67 / 71 | 9.5 / **−4.7** / −12.5 |
  | binomial (memo) | 8 | 43 / 61 / 67 / 73 | 11.4 / **−2.5** / −10.1 |
  | **hypergeometric (W42, the heuristic under test)** | 5 | 41 / 53 / 61 / 61 | −21.9 / −40.1 / −50.0 |
  | hypergeometric | 6 | 43 / 59 / 67 / 71 | 6.5 / −8.3 / −16.5 |
  | hypergeometric | 7 | 47 / 61 / **71** / 73 | 14.0 / **+0.2** / −7.4 |
  | hypergeometric | 8 | 47 / 61 / **71** / 73 | 15.8 / **+2.2** / −5.3 |

  My hypergeometric code reproduces W42 `data/firstmoment.txt` exactly (K = 0 and K = 7).
- **G-moment values.** I re-evaluated the memo's own `gmoment.logE_curve` at the exact witness sizes.
- **Upper-bound witnesses.**
  - I31 at p = 19 (`icosa_p19_C6.txt`): 31 points, loads 1..6.
  - W42 `ls_p17_C6_s31`: 31 points, loads 1..6.
  - `hesse_sub_p19_C5`: 33 points, loads 1..5.
  - `p17_C5_s33`: 33 points, loads 1..5.
  - All are OK.
- **Lemma M4.** I re-derived it by hand.
  - D = Σ(4−x)(x−1) = 4s(n+1) − s(s−1) − 4N.
  - The mod-3 step and the bound s ≤ 3D/2 are correct.
  - D(19, 30) = 6 and D(17, 27) = 14 are correct.
  - The window arithmetic for W1-A03-T1 (s ≥ 32 at 19, s ≥ 28 at 17) is correct.
- **Copies.** `gsweep.py`, `groups3.py`, `plane.py` and `verify_homog.py` are byte-identical to their sources.

## Per-claim verdicts

| # | Claim | Verdict |
|---|---|---|
| 1a | A5-invariant (1..7)-set, (71, 7, 147 = 2p+5), smallest A5-invariant at C = 7, 8 | **CONFIRMED** (witness solid). Group-minimality reproduced with kissat but uncertified, so label it "solver UNSAT, no DRAT". |
| 1b | "First-moment extinction prediction fails / heuristic curve beaten at (C, K) = (7, 5), (8, 5)"; log10 E = −4.7 / −2.5; model last prime 67 | **REFUTED as stated.** The heuristic under test (W42 §3.4) uses the hypergeometric law. Under it, log10 E(71, 7, 147) = +0.2 and log10 E(71, 8, 147) = +2.2, and the last prime with E ≥ 1 at 2p+5 is **71** for C = 7 and C = 8. The witness sits exactly at the model's edge, not beyond it. The "exceedance" exists only in the memo's binomial surrogate (which mixes binom(N, s) with unconditioned Bin(p+1, s/N) loads). The memo's statement that "the crossing primes agree with W42" holds only at K = 0; at K = −7 and K = +5 the two models disagree (C = 7: 43 vs 47 and 67 vs 71). |
| 2 | S4 witnesses (43, 8, 81), (43, 7, 89), (53, 8, 105); S4-minimal at 43 | CONFIRMED (witnesses solid; minimality is solver UNSAT reproduced with kissat, uncertified) |
| 3 | Table §3.2 (largest p with a witness ≤ 2p+K vs model) | Witness columns CONFIRMED against the W3-sporadic coords and W42. The model column must be replaced by the hypergeometric values (C = 5: 41/53/61; C = 6: 43/59/67; C = 7: 47/61/71; C = 8: 47/61/71). After that, **no entry exceeds the model curve**: (7, +5) and (8, +5) tie at 71. "none for p ≥ 17" should read "none known". |
| 4 | G-invariant first moment gives log10 E_G of −5.9, −7.0, −12.0 and −7.6 | Numerically **partly wrong**. Re-evaluated at the actual sizes: (29, 6, 51) −5.91 ✓; (41, 7, 75) **−7.81** (the memo's −7.0 is the value at s = 82); (71, 7, 147) −11.98 ✓; S4 (43, 8, 81) **−7.02** (−7.6 is the value at s = 79). The row "A5 (41, 6, 75) −7.2" is **not a set**: the repo A5 set at (41, 6) has 105 points (`icosa_p41_C6.txt`), and −7.2 is the value at s = 82. "E_A5 < 1 for all s ≤ 3p" is CONFIRMED (max log10 E = −2.9, −3.3, −2.8, −4.2 at (29,6), (41,6), (41,7), (71,7)). For S4 at (43, 8), E_G ≥ 1 for s ≥ 108, as the data say. The model also mixes an exact orbit count with Bernoulli(s/N) inclusions, so it is a heuristic of the same crude type as 1b. Label: computation solid, interpretation heuristic. |
| 5 | Excess table; "non-monotone, so no 2p + f(p) law, hence no prime-sensitive intermediate structure" | Data CONFIRMED as upper bounds from a restricted search. The **inference is overreach**. The memo itself says the large-p entries are search artefacts, and a non-monotone sequence of upper bounds says nothing about whether the true minimum m(p, C) − 2p is monotone. Downgrade to "no evidence either way". |
| 6 | (a) Exact minima not certified; m(19,6) ∈ {30, 31}; open question = BBW-type sporadic set at p = 19 | **SUPERSEDED by a cited theorem that is already in the repo.** See below. The open question is closed in the literature. |
| 6' | Lemma M4 | CONFIRMED (solid, elementary, weaker than W1-A03-T1, as the memo says) |
| 7a | q = 9: m(9, C) = 13 for C = 4..8 (Baer subplane, Bruen) | CONFIRMED (standard) |
| 7b | q = 27: Frobenius-invariant 63 (C = 7), 69 (C = 8) | **Internally inconsistent.** A (1..7)-set is a (1..8)-set, so the best C = 8 value found is ≤ 63, not 69; `data/charthree.txt` calls 69 the "min". Neither set is saved as a witness file, so neither can be checked. Label: data, unverified. |
| R | ROUTE TO PROOF: no | AGREE, for different reasons (below) |

### Part (a): the BBW classification decides (19, 6), and the memo misreads PRIOR_ART
- **What the repo already cites.** PRIOR_ART.md (lines 16–20 and 102–104) cites:
  - Blokhuis–Brouwer–Wilbrink 2003: all minimal blocking sets of size 3(p+1)/2 in PG(2,p) for p < 41;
  - Blokhuis, ICM 2002 survey, arXiv:math/0304463 (read in the repo).
- **What those sources say.** At these sizes the only non-Rédei examples are the 12-point set in PG(2,7) and the
  21-point set in PG(2,13), and there are none at other primes in range. I confirmed this by web search on the BBW
  abstract.
- **The memo's error.** It says only "such sets are known at p = 7, 13", which turns a completed classification into
  an open question.
- **The consequence.**
  - A minimum (1..C)-set is a minimal blocking set (the memo's own argument).
  - A Rédei-type blocking set B has a line with |B| − p points, so at size 3(p+1)/2 that line holds (p+3)/2 points:
    11 at p = 19 and 10 at p = 17. Both exceed C ≤ 6.
  - So size 3(p+1)/2 is impossible for C ≤ 6 at p = 17 and p = 19.
- **The corrected values (cited + witness):**
  - **m(19, 6) = 31**, attained by I31;
  - m(19, 5) ∈ [31, 33];
  - m(17, 6) ∈ [28, 31];
  - m(17, 5) ∈ [28, 33].
- **Effect on the SAT runs.** The 450 s of SAT on (19, 6, 30) were unnecessary. The "untried variant" (classify
  BBW-type sets at p = 19) is already done in the literature.
- **Label.** "cited (BBW 2003 / Blokhuis 2002), computer classification".

### Repeat and novelty check
- This executes the W42-loweredge-2p untried variants (TRIED_LOG line 2966 and the line before it). It is not a
  repeat.
- BARRIERS_INDEX line 118 (lower-edge lemma NO-GO) is consistent with it. This memo adds witnesses but no new barrier
  class.
- The novelty wording ("not found in the repo / literature read") is acceptable.
- The new witnesses (71, 7, 147), (43, 8, 81) and (53, 8, 105) are not in the repo coords or TRIED_LOG. I did not run
  an external literature search for them.

### Hygiene
- The copies are identical to their sources. The witnesses carry headers.
- The header of `wit_p71_C8_*` says "(1..7)"; the memo explains this.
- Not a git repo, so I could not check for side effects by diff. Files modified after this run elsewhere belong to
  other waves (48, 49).
- `charthree.py` saves no witnesses, so claim 7b cannot be checked.
- `$CADICAL` is not set in this environment, so `gsat_size.py` fails out of the box. The memo should give the solver
  path or say how to set it.

## REQUIRED edits
- **R1.** Retract the headline in §0 row 1, §0 ROUTE, §3.2 "Refuted (as an existence predictor)", §5 bullet 2, the
  lead summary and the TRIED_LOG draft "REFUTED" line.
  - Replace with: "Under the W42 (hypergeometric) model the A5 set (71, 7/8, 147) lies exactly at the last prime with
    E ≥ 1 (log10 E = +0.2 and +2.2). It exceeds only the binomial surrogate (−4.7 and −2.5). No falsification of the
    W42 heuristic."
  - Correct "the crossing primes agree with W42" to: "they agree only at K = 0".
- **R2.** Replace the model columns in §1 and §3.2, and the TRIED_LOG draft, by the hypergeometric values:
  - C = 5: 41/53/61;
  - C = 6: 43/59/67;
  - C = 7: 47/61/71;
  - C = 8: 47/61/71.
  - Either drop the binomial values or keep them labelled as a surrogate.
  - Also restate §5 "p0(7) > 71 for K = 5". It holds as a witness fact, but it is not "beyond the model".
- **R3.** Rewrite Part (a) (§0 row 6, §2, lead summary, TRIED_LOG draft):
  - by BBW 2003 / Blokhuis 2002 (cited in PRIOR_ART.md), no minimal blocking set of size 3(p+1)/2 at p = 17 or 19
    has max load ≤ 6;
  - hence m(19,6) = 31 (cited + I31), m(19,5) ∈ [31,33], m(17,6) ∈ [28,31], m(17,5) ∈ [28,33];
  - delete the "open question: sporadic BBW-type set at p = 19" and the matching untried variant;
  - state that the 30-point SAT runs are superseded.
- **R4.** Fix the §3.3 table and the summary figures:
  - (41, 7, 75): −7.8;
  - (43, 8, 81): −7.0;
  - delete the row "A5 (41, 6, 75)" (no such set; the A5 (41, 6) set has 105 points);
  - the lead's "−5.9, −7.0, −12.0, −7.6" becomes "−5.9, −7.8, −12.0, −7.0";
  - relabel §0 row 4: "computation of a heuristic model".
- **R5.** q = 27: the best C = 8 value found is ≤ 63, not 69 (fix §0 row 7, §4, the TRIED_LOG draft and the "min"
  wording in `charthree.txt`/memo). Mark 63 as "unverified, no witness saved", or save and check it.
- **R6.** Soften §3.4 and the ROUTE wording. A non-monotone sequence of upper bounds from a restricted symmetric
  search is no evidence against a 2p + f(p) law for the true minimum. Say "no evidence either way". Remove "hence no
  intermediate structure using primality".
- **R7.** Label all group-minimality statements (A5 at 71; S4 at 43, 47) as "solver UNSAT (CaDiCaL; reproduced with
  kissat in review), uncertified".
- **R8.** §3.2: change "none for p ≥ 17" to "none known for p ≥ 17". Give the solver path or the `CADICAL`
  instruction in §6.

## GO / NO-GO
- **GO as a data / NO-side entry, after R1–R8.** The witnesses are solid and new to the repo, and after R3 the
  (19, 6) value is settled from a cited theorem.
- **NO-GO for the headline.** The claimed falsification of the first-moment extinction curve does not survive with
  the model the memo set out to test.
- **NO-GO as a route.**

SURVIVES AS ROUTE TO PROOF: no — the only claimed beyond-model point (71, 7/8, 147) lies exactly at the W42 hypergeometric model's last prime with E ≥ 1 (log10 E = +0.2 / +2.2), so nothing falsifies or confirms the heuristic; Part (a) is settled by the already-cited BBW classification (m(19,6) = 31), and the excess data are restricted-search upper bounds that cannot show any prime-sensitive lower-edge law.
