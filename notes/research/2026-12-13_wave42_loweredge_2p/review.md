# Adversarial review: W42-loweredge-2p

Reviewer run on 2026-12-13. Compute was one core at nice 19, about 3 CPU-minutes. My own code is in the session
scratchpad (`rv/chk.py`, `rv/c3.py`, `rv/fm.py`) and was not added to the repo.

My checks were independent of the memo's code:
- a homogeneous checker that tests every line [u:v:w] by dot product mod p, with its own parser for the index form;
- a separate GF(9)/GF(27) implementation with different moduli (x²+2x+2 and x³+2x²+1), and every non-square ν;
- the first-moment sum recomputed from scratch.

Literature: Szőnyi–Weiner arXiv:1901.09649 (PDF downloaded, Thm 1.1 and its proof read). PRIOR_ART.md row BBW 2003.
emis.univie.ac.at and scite.ai cannot be reached from this session, so BBW 2003 was not re-read.

Repo search covered: TRIED_LOG (W1-A05, W3-sporadic, W16-cap5data, W28-p1, W37-mine-blocking B11, wave-9 fingerprint
entry at TRIED_LOG l.1306), BARRIERS_INDEX, W3-sporadic coords, and the sibling memo
2026-12-13_wave42_szonyi_weiner_defect.

## Verdict per claim

| # | Claim | Verdict |
|---|---|---|
| 1 | KILL witnesses (17,5,33), (19,5,33), (19,5,34), (17,6,34), (19,6,38), (23,7,49), (37,5,77) | **Confirmed** by my independent checker. Every set is valid and the load spectra match `data/verify_*.txt` exactly. **The list is incomplete and understated, though (see R1).** The repo already holds much stronger witnesses, and the memo's "new local-search" sets are dominated by them. |
| 1b | "p = 29, C = 6, \|S\| ≤ 65 (first KILL clause) not decided" | **Wrong. It is decided (SAT) by repo data.** The W3-sporadic icosahedral set `coords/icosa_p29_C6.txt` has **51 = 2p−7 points, loads {1:570, 2:120, 3:70, 4:60, 5:36, 6:15}**, verified here. Both KILL clauses are met. |
| 2 | Consequences for p0(C) | **Correct but too weak.** Being a (1..C)-set is monotone in C, so every cap-5 witness is also a cap-6, cap-7, ... witness. Repo witnesses give: p0(C) > 37 for all C ≥ 5 and K ≥ 3 (from (37,5,77)); p0(C) > 29 for C ≥ 6 and K ≥ −7 (icosa (29,6,51)); p0(C) > 41 for C ≥ 7 and K ≥ −7 (icosa (41,7,75 = 2p−7), verified); p0(5) > 19 for K ≥ −5, and p0(6) > 19 for K ≥ −7 (icosa I31 (19,6,31), verified). |
| 3 | Exact minima at (7,4) 12, (11,4) 21 and (13,5) 21; "the p = 13 21-set is not a projective triangle; literature not checked" | Numbers **confirmed**, and my checker reproduces the (13,5,21) spectrum {1:126, 2:36, 4:9, 5:12}. The literature remark is **already answered in the repo.** PRIOR_ART.md (row "Blokhuis, Brouwer & Wilbrink, Adv. Geom. 2003 §5.3") records this as the known sporadic minimal blocking set of size 3(p+1)/2 in PG(2,13) with cap 5. The 12-set at p = 7 is the known BBW / dual-Hesse set (W1-A05, TRIED_LOG l.3225). Lovász–Schrijver gives uniqueness of the triangle only under a (p+3)/2-secant. The "deserves a look" remark and the untried variant must go (R3). Also note that (13,5,21) is itself a 2p−5 witness. |
| 4 | Prop D, δ_k ≥ [(b−k(n+1))² + n(b−k²)]/C² | **Confirmed** by re-derivation. Σx = b(n+1) and Σx² = b(b+n) give Σ(x−k)² = (b−k(n+1))² + n(b−k²), since the k² terms combine to k²(n²+n+1). The equivalence "≠ k ⇔ ≢ k mod p" for 0 ≤ k ≤ C < p holds, and for k > C every line counts. It is elementary and correct. |
| 4b | Cor D1 (p ≥ 2C⁴, b ≥ p+1 ⇒ δ_k > √(p/2)(p+1) for all k) | **True. The memo's numeric step is sloppy:** "(7/8)p > C²√(p/2) once p > 0.66C⁴" ignores the factor (p+1)/p and does not justify p+1−C² ≥ 7p/8. A clean proof: C² ≤ √(p/2), so δ_k ≥ p(p+1−C²)/C² ≥ p(p+1−√(p/2))/√(p/2) > √(p/2)(p+1), because (p+1)/2 > √(p/2) (R4). The SW threshold √(q/2)(q+1) is **confirmed** from the proof of Thm 1.1 (contradiction δ ≥ √(q/2)(q+1)); Thm 1.1 also needs q > 17. The novelty is **internal duplication.** W1-A05 Prop V (SW vacuous for cap-4 sets, q ≥ 20) covers C = 4. W28-p1 ("SW step needs defect sets of half the forced size") and W37-mine-blocking B11 / W30 catalogue class H3 ("our defect is Θ(p²)") log the same conclusion. Prop D is a clean uniform generalisation (all C, all subsets, all k), not a new obstruction (R2). |
| 5 | Char-3 calibration at q = 27: 54 points, minimal, 79 lines ≢ 1 mod 3 < 103, integer δ_1 = 287 ≥ 132 | **Confirmed independently**: other modulus, all four non-squares ν tested, minimality checked directly (every point lies on a tangent). At q = 9 the values 18, 25 and 41 also match. The content **overlaps the same-day sibling** 2026-12-13_wave42_szonyi_weiner_defect (items 3–4: SW Thm 4.3 / 1.1 in char 3 forces three pencils on S_A(9, 27, 81)) and W33 Thm A. Cross-reference it rather than present it as a separate finding (R5). |
| 6 | Moment LP + BB row "changes nothing for p ≥ 61"; σ_5 ≈ 1.382, σ_6 ≈ 1.268, σ_8 ≈ 1.172 | σ_C, the identity Σ(C−x)(x−1) = Cb(p+1) − b(b−1) − CN, and the §2.3 discriminant −4p²+4p+1 are **confirmed**. The phrase "for every p ≥ 61" is **only computed at p ∈ {61, 101, 211}**. The analytic remark ("implied by Blokhuis as soon as C ≥ 3") is a one-line assertion with no proof. Relabel this as computed at those p, or prove it (R6). |
| 7 | First-moment heuristic: last primes 53/59/61 (K = 0) and 61/71/73 (K = 7) | **Reproduced exactly** by my own code. It is correctly labelled heuristic. The local-search "trend" (excess 0 to +21) is an artefact of a weak 30 s, single-seed search. The repo has (29,6,51 = 2p−7), (41,7,75 = 2p−7), (23,6,48 = 2p+2), (29,6,66) and (31,6,71 = 2p+9), all at or below the memo's LS values. The sentence "the structured cap-5 set at p = 37 beats every local-search value above p = 23" must be rewritten (R1). |
| 8 | Near-two-graph shape (min_R #lines ≥ 3 through R) | Data only and plausible; not re-run. The references "c1 Lemma 1", "c3 Lemma 3 (Γ_m)" and "c4 §3" are not TRIED_LOG ids and cannot be resolved by a reader (R7). |
| — | ROUTE TO PROOF: no | **Agreed.** The finite lemma is refuted, and more strongly than claimed: witnesses at 2p−7 exist at p = 19, 29, 41. The asymptotic form gets no prime-sensitive input from this memo beyond what W1-A05, W28-p1 and W37 already logged. |

## Repeat check
- Re-reading existing data: every cap-5 KILL witness comes from W16-cap5data. The stronger cap-6/7 witnesses are in
  W3-sporadic, which the memo's §1 "first checks" missed. The finite KILL could have been settled from the repo with no
  new compute.
- "SW stability is vacuous at primes for bounded loads" is already logged three times: W1-A05 Prop V, W28-p1 and W37
  B11/H3.
- The char-3 S_A calibration duplicates the sibling wave-42 SW-defect memo.
- New material: Prop D in uniform form; the moment LP + BB row computation; the LS witness files; the first-moment
  table. All of it is modest.

## Hygiene
- Labels are mostly correct. Cor D1 is "solid" only after the proof fix in R4. Item 6 is overlabelled (R6).
- `run_scan.sh` does not include (17, 6), yet `data/ls_p17_C6_s34.txt` exists. State how it was produced (R8).
  `ls_min` is not built in place, which is fine.
- The lead dir is excluded through `.git/info/exclude`, and the working tree is clean. Nothing was committed. The
  summary says TRIED_LOG and BARRIERS_INDEX showed as modified, but that does not match the tree now. This is harmless,
  but do not repeat it in the log entry.
- Novelty wording "not found in the repo / literature read" is fine in principle. In practice it is violated for the
  (13,5,21) remark, Prop D and the new-witness claims.

## REQUIRED edits
- **R1.** Update the KILL table (§0 item 1, §3.1, §3.2, the TRIED_LOG draft and the lead summary):
  - Add the verified repo witnesses (19,6,31 = 2p−7) I31, (29,6,51 = 2p−7), (41,7,75 = 2p−7) and (23,6,48 = 2p+2), all
    from W3-sporadic `coords/`.
  - Mark the first KILL clause (29, 6, ≤ 65) as **decided (SAT, 51 points)**.
  - Drop "new" for (17,6,34), which is already logged at TRIED_LOG l.1306, and for (19,6,38) and (23,7,49), which are
    dominated.
  - Delete the sentence that the p = 37 set beats every LS value above 23.
  - Replace the "local-search trend" with "a weak-search artefact".
- **R2.** Restate the §0 item 2 consequences using monotonicity in C, as in verdict row 2 above.
- **R3.** Answer the §1 (13,5,21) remark from PRIOR_ART.md: it is the known BBW 2003 §5.3 sporadic 3(p+1)/2 set. Remove
  "literature not checked" and the corresponding untried variant. Note that (13,5,21) is itself 2p−5.
- **R4.** Replace the Cor D1 numeric argument with the clean inequality above. Add "SW Thm 1.1 requires q > 17".
- **R5.** Label Prop D / Cor D1 as a uniform generalisation of W1-A05 Prop V, with the same conclusion as W28-p1 and
  W37-mine-blocking B11 (class H3). It is not a new obstruction. Cross-reference the sibling wave-42 SW-defect memo for
  §2.5.
- **R6.** In §0 item 6 and §2.2, change "for p ≥ 61" to "at p = 61, 101, 211 (computed)". Either prove the analytic
  remark or label it heuristic.
- **R7.** Replace c1 / c3 / c4 with TRIED_LOG ids.
- **R8.** State how `ls_p17_C6_s34.txt` was generated (seed, command), or add (17, 6) to `run_scan.sh`.
- **R9.** In the TRIED_LOG draft, use this reviewer's results: "KILL met from repo data alone (W16-cap5data,
  W3-sporadic); witnesses down to 2p−7 at p = 19, 29, 41". Keep "ROUTE TO PROOF: no".

## GO / NO-GO
**GO for logging** as a NO / data entry once R1–R9 are applied. **NO-GO as a route to proof.** No new result here
survives as a lever. The finite KILL is a re-reading of existing repo data. Prop D re-proves, in uniform form, a
vacuity already logged three times. The asymptotic lower-edge lemma is untouched.

SURVIVES AS ROUTE TO PROOF: no — the finite lower-edge lemma is refuted by existing repo witnesses, even at 2p−7 for p = 19, 29, 41; Prop D/Cor D1 (correct) only re-establish the logged vacuity of Szőnyi–Weiner stability at primes, and no prime-sensitive input reaches 2p for the asymptotic form.
