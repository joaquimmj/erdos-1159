# Adversarial review: W45-q7-core-extraction

Reviewer: independent adversarial review, 2026-12-13. Compute: about 12 CPU-minutes, one core, nice 19. No other repo file was
edited and nothing was committed. Reviewer scripts are in scratch, not in the repo
(`rev/ind.py`, `t1.py`–`t8.py` in a scratch directory). `ind.py` is an independent re-implementation:
its own PG(2,q) for prime q plus GF(9) built as F3[i]/(i²+1), its own row builder, the pysat CardEnc sequential-counter
encoding (not the memo's binomial one), and CaDiCaL 1.9.5 via pysat.

## Verdict summary

- **GO** for the computational core: the certificates, the 79 necessary rows, and the controls.
- **NO-GO** for the memo as written. Two claims are normalisation artefacts, and one is under-tested; the reviewer's
  checks support it once it is extended. All three need edits before the memo enters TRIED_LOG.

## Per-claim verdicts

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | U3, U2, B0 at q = 7 UNSAT with scheme-A units (full, 118 rows) | **CONFIRMED** | Independent encoding (`t1.py`): all three UNSAT, 1.6–2.1 s each. |
| 2 | VeriPB / LRAT / DRAT certificates (full and MUS) | **CONFIRMED (spot-checked)** | OPB files in scratch match the table hashes. They are row-for-row equal to the reviewer's independent rows for U2 full, U3 full and B0 MUS (`t7.py`). VeriPB 3.0.2 re-run on U2 full gives `s VERIFIED UNSATISFIABLE`. lrat-check re-run on B0 MUS gives `c VERIFIED`, and the sha matches 5b1167e117760fd0. All 3 MUS label sets are UNSAT under the independent encoding (`t2.py`). |
| 3 | Encoding controls SAT (U3 at q = 5, 9; U2, B0 at q = 9) | **CONFIRMED** at q = 9 | Independent GF(9) (`t8.py`): U3 gives \|S\| = 21, U2 gives 20, B0 gives 20. All three are SAT, and the models are re-checked by the assert in `ind.solve`. |
| 4 | Prop. 1: 79 of 118 rows necessary for U2 and U3 (with units) | **CONFIRMED**, but it is a symmetry triviality and the memo understates it | All 79 U2 witnesses and the 8 U3 witnesses re-checked with independent code: each violates exactly its own row. Load histogram for U2 UB: {6: 33, 7: 15, 8: 1}, as claimed. See Required edit R1. |
| 5 | "No single pencil row is necessary" | **TRUE, but the memo's argument is invalid for EL(x=0), EL(x=1) and O (U2)** | Dropping EL:56 (x = 0) or EL:42 (x = 1) removes the hypothesis that makes the units (0,0), (0,1), (1,0) WLOG. "Units + all minus EL:56 is UNSAT" therefore says nothing about the unnormalised problem. The reviewer re-ran these cases with units moved to verticals that keep their EL row, for example (1,0), (1,1), (2,0). All stay UNSAT, for U3 and U2. For U2 with O ∈ S, using units (0,0), (1,0), the result is UNSAT (`t3.py`). So the claim survives, but only with this extra check. |
| 6 | MUS pencil part: "8 EU + 3 EL suffice"; "3 of 8 pencil lower bounds suffice" | **REFUTED as a statement about the problem** (true only inside the normalised system) | The units force x = 0 to its required load: O + (0,0) + (0,1) gives 3 for U3, and (0,0) + (0,1) gives 2 for U2. So the SB units silently replace EL:56. Test: take all 98 off-pencil rows, all 8 EU, O, and only the MUS's 3 EL rows, with valid units on two verticals in that triple. This is **SAT** for every MUS triple of every seed, U3 and U2 (`t4.py`). Example: U3 with E = {ℓ∞, x=2, x=4} has a model with \|S\| = 13, pencil loads (3,2,3,3,2,3,2,2) and every off-pencil load in [1,4]. More strongly, **all 56 three-subsets of pencil lower bounds are SAT** (`t6.py`), and 42 of the 70 four-subsets are UNSAT, for both U2 and U3 (`t5.py`). The unnormalised core needs **at least 4** pencil lower bounds. The 94-row "MUS" is a MUS only relative to the hard units. |
| 7 | B0 MUS (96 rows) uses no ℓ∞ row | **CONFIRMED** | The units remain valid without ℓ∞ rows, because they only need EL on x = 0 and x = 1. Caveat as in #6: EL(x=0) is again absorbed by the units. |
| 8 | Near-witness loads 6–8 | **CONFIRMED** for the witnesses recorded | Every satisfying model found of "all rows except UB(L)" gives L load ≥ 6; this is a property of the models found, not of all models. See #9 for the actual bound. |
| 9 | "UB(L) ≤ 5 stays UNSAT" (12 / 12, numerical) | **CONFIRMED and extended**. The memo's general conclusion did not follow from its 6 lines. | Relaxing line L moves under the group, so "units + relax(L) UNSAT" for 6 lines does not give the unnormalised statement for any line. That needs all 49 lines with units. The reviewer ran all 49 off-pencil lines × {U2, U3} with units: **all UNSAT** (`t6.py`, 63–69 s per shape, independent encoding, no proof log). Combined with the orbit argument (R1), the unnormalised statement "one line ≤ 5, all others ≤ 4" is UNSAT for every line at q = 7. Label: numerical. k = 6 is attained, by the witnesses. |
| 10 | q = 8 sample, 10 / 10 critical | **Plausible, not re-run.** The SAT direction is normalisation-safe. | By R1, two checks (one UB and one LB) already imply the whole unnormalised q = 8 statement. |
| 11 | Lens answer "no small configuration core" | **TRUE but weak** | See R1. Once one off-pencil row is critical, the transitive group (x,y) ↦ (x, by+cx+d) forces every off-pencil row into every core. This is a known general phenomenon: symmetric MUS extraction, Bleukx et al., arXiv:2412.13606. "Global core" does not exclude a global counting or polynomial proof. What W43 excluded is pair counting, not all global aggregation. |
| 12 | "No primality signature" | heuristic, acceptable | Labelled heuristic in the memo. |
| 13 | Novelty | acceptable | Not a repeat. It is the untried variant listed in W43-cp-certified-mining (TRIED_LOG l. 3002). No BARRIERS_INDEX row covers it. |

## REQUIRED edits

R1. **Add the orbit argument to §3.2 and §4, and fix the untried variant.** G0 = {(x,y,z) ↦ (x, by+cx+dz, z)} fixes O and
every pencil line. It is transitive on the 49 lines not through O, because y = mx + t ↦ y = (bm+c)x + (bt+d). Every
"necessary" result has a SAT witness, which needs no normalisation. So the following hold in the unnormalised system:
- all 49 LB rows and all 49 UB rows are necessary for U2 and U3 (98 rows, not 79);
- the 19 "trivial" LB rows are trivial only because of the units.

Consequences:
- Two solves suffice for this result, so the "79 of 118" result is a symmetry consequence. Say so, and cite arXiv:2412.13606.
- Delete the untried variant "necessary rows without SB units (needs a faster SB-free solve)". It is resolved.

R2. **Correct the pencil-flexibility claims** in §0.2, §3.1, §3.2, §4 "What remains flexible", §5 and the TRIED_LOG
draft. "8 EU + 3 EL suffice" and "3 of 8 pencil lower bounds suffice" hold only relative to the SB units, which imply
EL(x=0). In the unnormalised problem:
- all 3-subsets of pencil lower bounds are SAT;
- 42 of the 70 4-subsets are UNSAT (U2 and U3).

Cite this review. State that the 94- and 96-row cores are MUSes of the *normalised* formula, with SB and O hard.

R3. **§3.2 "No single pencil row is necessary".** Add that for EL(x=0), EL(x=1), and O in U2, the scheme-A units are not
WLOG once that row is dropped. These cases were confirmed UNSAT by the reviewer with relocated units. Either reproduce
that check in the memo's scripts or cite this review.

R4. **§3.3 "≤ 5" test.** State that a relaxation of one line is not group-invariant. With units, all 49 lines must be
tested to conclude anything about the unnormalised problem. Replace "12/12 tested" with "all 49 lines × {U2, U3} UNSAT
(reviewer, independent encoding; numerical)". Alternatively, keep 12/12 and drop the general sentence "the obstruction
cannot be repaired by letting one line carry 5 points".

R5. **Hygiene.**
- (a) `out/families_q7.jsonl` contains the U2 block twice (18 lines). `regen.sh` writes 12. Remove the duplicate.
- (b) `regen.sh` runs 3 MUS seeds, but the memo reports 4 for U3, and `mus_q7_U3.jsonl` has 4 lines. Make these agree.
- (c) `regen.sh` does not produce `out/lrat_recheck_q7.txt` or `out/nec_q7_U3_sample.json`. Add them, or note it.
- (d) `certify_q7.jsonl` `lrat`/`lrat_sha` fields are wrong. The memo says so; the file itself should be rewritten or the
  fields should be marked as invalid.
- (e) §0 item 3 calls the claim "solid on the samples" and then "numerical". Use one label.

R6. **§4 / ROUTE wording.** Replace "any proof must use all off-pencil line constraints … there is no local lemma to
lift" with a weaker statement. Every *axiom-level* refutation uses all of these rows, and this follows from symmetry.
It does not rule out a short global argument: counting and polynomial proofs use all lines symmetrically anyway. The
NO verdict rests on W43 (pair counting fails) together with the absence of any proper sub-configuration. It does not
rest on criticality alone.

## GO / NO-GO

**NO-GO as written; GO after R1–R6.** The certificates and the necessary-row data are sound, and the reviewer
re-verified them independently. The pencil-flexibility headline (R2) is refuted for the actual problem. The main
"global core" finding is correct, but it is essentially forced by transitivity (R1), so it carries less information
than the memo suggests.

Sources: arXiv:2412.13606 (Bleukx et al., "Exploiting Symmetries in MUS Computation"), https://arxiv.org/abs/2412.13606

SURVIVES AS ROUTE TO PROOF: no — the q = 7 cores are UNSAT-certified but criticality of all off-pencil rows is a symmetry consequence of one critical row, the claimed small pencil core is a normalisation artefact, and nothing smaller than the whole system exists to lift to q = 13 (already excluded by c(PG(2,13)) = 5).
