# Adversarial review: W52 asymmetric witnesses (memo.md, scripts/, out/)

Reviewer: independent code in a scratch directory (not added to the repo). About 12 CPU-min, 1 core, nice 19. No other file was edited and nothing was committed.

## 0. Independent checks run

1. **Sets.** I wrote my own PG(2,p) incidence code and ran it on all 26 files in `witnesses/`.
   - Line loads are in [1, C] for all 26, and the sizes match the memo.
   - Stabiliser, by a method independent of `pgcore.stabiliser`: colour refinement (2 rounds) of each point's load histogram plus the multiset of (joining-line load, colour of the other point). In **all 26** sets every point gets its own colour. Any collineation of S preserves colours, so it fixes every point of S, including a frame, and is therefore the identity (PΓL = PGL for prime p).
   - **Trivial stabiliser CONFIRMED for all 26.**
2. **Reported curves.** I re-evaluated the stored best-conic and best-cubic coefficients (`out/stats.jsonl`) on every A-set. All 52 counts match R2 and R3.
   - At p = 139 I recomputed the overlaps with the seed `p139_K8_G36`:
     - f = 0.25: 24 seed points on the conic; 19 of the A-set's 25 conic points are seed points. Inh = 39. Matches the memo.
     - f = 0.5: 15 seed points on the conic; 11 of 25 are seed points. Inh = 22. Matches the memo.
     - f = 1: 6 and 5 seed points on the conic; 2 and 0 of the A-set's conic points are seed points. Inh = 4 and 5.
3. **Lemma CB, brute force over all forms with my own GF(q) code** (q = 9, 27 via F_3[x]/(x²+1) and F_3[x]/(x³+2x+1)). Left side: Σ_[F] C(m_F, k) by enumerating every form up to scalars. Right side: the closed form from the line histogram, with rk(T) = d + 1 + (k − j) when one line holds j ≥ d + 2 points of T, and rk(T) = k otherwise.
   - Conics, k = 1..5: q = 5, 7, 9; 3 sets each (|S| = 12–13, collinear clusters 0–6). **All equal.**
   - Cubics, k = 1..7: q = 5; 2 sets (|S| = 11, clusters 5 and 6). **All equal.**
   - Sharpness: at q = 7, 6 points on a conic fail at k = 6 = 2d + 2, as expected. The range k ≤ 2d + 1 is the right one.
   - Rank criterion at q = 27, d = 2 and 3: 300 subsets, 85 defective, **0 mismatches**.
4. **N3_rest.** Recomputed from `out/n3_loadprofile.md` (see claim 5).
5. **Not rerun:** the plain-search reach and timings, the 20000-net scans, and the conic batches. I took these from the logs; the stored curves reproduce exactly.

## 1. Per-claim verdicts

**C1. 26 verified (1..C)-sets with trivial stabiliser (C = 7 at p = 59, 71, 73; C = 8 at 103, 113; C = 9 at 139). — CONFIRMED (independent code).**
- New relative to W25-structure-stabilisers, where trivial stabilisers occurred only at p ≤ 43. These are the first asymmetric cap-7/8 sets at p ≥ 59 in the repo.

**C2. Plain-search reach: cap 7 up to about 73 (fails at 83 in 200 s), cap 8 up to about 113 (fails at 127 and 137 in 240 s); "search failure, not non-existence". — DATA, correctly hedged.**
- The failures are single short runs (one or two per prime). "Sharp reach" is too strong for that.
- The CSP-threshold reading is labelled heuristic. OK.

**C3. Pre-registered decision: no statistic EXCEEDS; R2 (f = 1) and R3 at RANDOM LEVEL; R2 (f < 1) and N3_rest INTERMEDIATE. — CONFIRMED as stated (summary tables reproduce), but low power.**
- Six controls per prime; the sd of the integer R2 is 0.4–1.3, so z is coarse. A single-unit change moves z by about 2.
- "RANDOM LEVEL" here means "not separated by a 6-control test". It is not positive evidence of randomness.

**C4. R2 (f < 1) excess is inherited from the seed (post hoc). — PARTLY CONFIRMED.**
- f = 0.25 at p = 139: 19 of 25 conic points are seed points. Inherited: confirmed.
- f = 0.5 at p = 139: only 11 of 25 are seed points and 14 are fresh. "Inherited" is only partial for this set. It is better described as upper tail plus partial inheritance: the post-hoc U batch also reaches 25 (1 of 12).
- p = 103 f = 0.5 (R2 = 24): the memo gives no seed-overlap figure for this conic, so its attribution is unchecked.
- The sentence "For the f = 1 sets and the controls they are 0–2" is ambiguous. On my count the *seed points on the conic* are 5–6 for the f = 1 sets; only the *A-points coming from the seed* are 0–2.
- The batches (103: 20.93 vs 21.00; 139: 22.9 vs 23.2) support the conclusion "random level for f = 1".
- "R2 equals the first-moment level at all six primes": DATA, and fine. It is not "explained" by Lemma CB (see C7).

**C5. N3_rest INTERMEDIATE is explained by load kurtosis (post hoc). — WEAKENED; one stated number is false.**
- The memo says p59_C7_f0.25 is at **+3.6 sd**. `out/n3_loadprofile.md` gives **+4.02 sd**. The memo is stale.
- The memo says "with K alone as the reference, the differences shrink to ≤ 0.001". **FALSE.** A − mean(K):
  - p = 59: +0.0049 and +0.0017.
  - p = 71: +0.0026 and +0.0028 for the two seeded sets, whose seed overlap is only 9 and 3, so they are not inherited. The K sd there is about 0.0002, so this is more than 10 K-sd above every K control.
  - p = 73: +0.0024.
  - Only at p ≥ 103 are all differences ≤ 0.001.
- The k4 fit is effectively a two-cluster contrast (U: k4 ≈ 3.0–3.4; K: 2.28–2.65). At p ≤ 73 the A-sets sit at 2.06–2.17, **outside** the control range, not "at the bottom edge". The correction is a genuine extrapolation.
- The p = 71 seeded excess is not covered by the "inherited" explanation, because overlap with the seed is ≤ 9.
- Correct status: HEURISTIC / post hoc. The verdict line "no U³ structure beyond the one-point law" must be downgraded to "consistent with a load-kurtosis effect under a linear extrapolation; small residual excess at p ≤ 73 not explained".
- Magnitude: Δ ≤ 0.005 ≪ 1, the same scale W49 already called null. So this does not create a lead, but the memo must not overstate it.

**C6. R3 blindness below about 0.5p (39-point cubic missed at p = 139). — CONFIRMED and honestly stated.**
- Inh = 39 reproduced against R3 = 27.
- This limitation means the R3 "RANDOM LEVEL" verdict says nothing about the 0.2p–0.5p band, which is the band the barrier is about.

**C7. Lemma CB. — CORRECT (statement and range verified, sharp at 2d + 2). Novelty: NOT new; wording overreaches in two places.**
- Proof: a double count plus the classical criterion (k ≤ 2d + 1 points fail to impose independent conditions only if d + 2 of them are collinear). The rank formula d + 1 + (k − j) holds because at most one line can carry ≥ d + 2 points of T when k ≤ 2d + 1. It should be written out, since "determined by the collinear clusters" is vague.
- Prior art: the same double count (moments of point counts of plane curves over F_q via ranks of evaluation maps on k-subsets, and the count of configurations failing to impose independent conditions) is the engine of Kaplan–Matei, "Counting plane cubic curves over finite fields with a prescribed number of rational intersection points", arXiv:2003.13944. This is also projective Reed–Muller weight-enumerator territory. The memo should cite it and call CB "a direct specialisation of a known moment method", not just "a classical consequence".
- Overreach 1: "moment methods of order ≤ 2d + 1 cannot distinguish (1..C)-sets from random sets". What is proved is only that these moments carry *no information beyond s and the line-load histogram*. The histogram itself does distinguish (1..C)-sets: they have no empty lines.
- Overreach 1, continued: the "O(k⁵/q²)" size of the truncation effect is an unproved estimate and must be labelled HEURISTIC in the outcome too.
- Overreach 2: CB is about m_F, counting all points on V(F), line components included. The statistics R2 and R3 use m*, with line components removed. "This explains section 3.1" is therefore unjustified: m* ≈ 20–30 is a tail far beyond order 2d + 1, as the memo itself says. Delete "This explains section 3.1".

**C8. Inheritance "fades linearly in f" (conclusions bullet). — CONTRADICTED by the memo's own §3.4.**
- §3.4 says the pre-registered predictor (1 − f)·|E0 ∩ W| is wrong and that the overlap with the seed is the right variable.
- At p = 71 and 73 the seeded searches drift to overlap 3–12 even at f = 0.25.

**C9. "This closes the escape route left by W46/W49". — OVERSTATED.**
- The escape route is closed only for (a) p ≤ 113 at cap 7/8, (b) conics, (c) cubics with ≳ 0.5p points, and (d) N3_rest.
- The memo itself says the large-p cap-7/8 question is untouched. The headline should say "narrowed", not "closed".

**C10. Repeat check.**
- Partial repeat of W46-curve-incidence-test, which found curve richness at random level on unstructured witnesses, including trivial-stabiliser cap-5 sets at p ≤ 43, with the same blindness caveat.
- Partial repeat of W49-exact-cubic-richness and W49-prime-T1-normalised (same detectors and engines).
- The CB conclusion is a sharper form of W31-ultra-approx: overlap moments up to order 4 are random-like.
- New: the asymmetric sets at p ≥ 59, the plain-search reach data, and the explicit form of CB.
- The barrier is the same as BARRIERS_INDEX "bounded loads ⇒ intermediate-scale structure" (W30-dichotomy / W33 S*). The memo should cite W46-curve-incidence-test and W31-ultra-approx explicitly as predecessors.

**C11. Hygiene.**
- Nothing is git-added. The directory is git-*ignored* through `.git/info/exclude` (pattern `notes/research/2026-12-13_wave5*/`), so a plain `git add` will silently skip it. Recording it needs `git add -f`, or a change to the local exclude.
- The p = 139 cap-9 extension is disclosed and labelled consistently.
- The pre-registration contains an honest disclosure of one prior look (p = 101). As W49's review noted, the pre-registration is the author's statement and cannot be verified from the files; say so.
- The compute figure is "about 60 CPU-min". §5 sums to 21 + 25 + 15 = 61. OK.

## 2. REQUIRED edits

R1. §3.2: change "+3.6 sd" to "+4.0 sd" (matches `out/n3_loadprofile.md`).

R2. §3.2: delete "With K alone as the reference, the differences shrink to ≤ 0.001". Replace it with the true figures:
- A − mean(K) is up to +0.005 at p = 59, +0.0028 at p = 71 (seeded sets with overlap ≤ 9, so not inherited) and +0.0024 at p = 73;
- it is ≤ 0.001 only at p ≥ 103.

R3. §3.2: the A-sets' k4 at p ≤ 73 (2.06–2.17) is *outside* the control range (min 2.28), not "at or below the bottom". Downgrade the verdict to "HEURISTIC, post hoc: consistent with a load-kurtosis effect under linear extrapolation; residual excess at p ≤ 73 of size ≤ 0.005 unexplained (same scale W49 calls null)". Apply the same downgrade in §5 and in the TRIED_LOG Outcome ("explained by the load kurtosis" → "consistent with a load-kurtosis effect (extrapolated)").

R4. §3.1:
- f = 0.5 at p = 139 is only *partly* inherited (11 of 25 seed points; 14 fresh); describe it as partial inheritance plus upper tail (the U batch also reaches 25).
- Clarify "they are 0–2": seed points on the conic are 5–6 for the f = 1 sets; A-points from the seed are 0–2.
- Give the seed overlap for the p = 103 f = 0.5 conic (R2 = 24), or mark it unchecked.

R5. §4 and §5:
- Cite Kaplan–Matei arXiv:2003.13944 (the same moment/rank double count for plane curves over F_q) and call CB "a direct specialisation of known methods (classical; not new)".
- Write out the rank formula rk(T) = d + 1 + (k − j).
- State that CB concerns m_F (line components counted), not m*.
- Delete "This explains section 3.1".
- Replace "cannot distinguish (1..C)-sets from random sets" with "carry no information beyond s and the line-load histogram".
- Label the O(k⁵/q²) estimate HEURISTIC.

R6. §5 conclusions:
- Replace "fade linearly in f" with "fade with the overlap with the seed, not with f".
- Replace "This closes the escape route" with "narrows the escape route (p ≤ 113 at cap 7/8; conics; cubics ≳ 0.5p; N3_rest only)".

R7. §1: add "pre-registration is the author's statement; not verifiable from the files".

R8. TRIED_LOG draft:
- Add "partial repeat of W46-curve-incidence-test (random level on p ≤ 43 asymmetric witnesses) and W31-ultra-approx (low moments random-like); CB is a specialisation of Kaplan–Matei-type moment counts".
- Reword "Plain search reaches … only up to" as "single short runs failed at …" (C2).
- In "Why it stopped", replace "Low moments are provably uninformative" with "low moments (order ≤ 2d + 1) are functions of the line histogram".

R9. §3.3 / TRIED_LOG: keep the blindness caveat, and add to the Outcome that the R3 "RANDOM LEVEL" verdict carries no information in the 0.2p–0.5p band, which is the band relevant to the barrier.

## 3. GO / NO-GO

- **NO-GO as a route to proof.** The data are sound: sets, stabilisers and curves all reproduce independently. Lemma CB is correct but known in substance.
- **GO to record** in TRIED_LOG as a data entry after R1–R9. The NO conclusion ("asymmetric sets give no new handle as far as these detectors see") survives. Two numerical statements in §3.2 are wrong, and the N3_rest "explanation" and the "closes the escape route" headline must be downgraded.

SURVIVES AS ROUTE TO PROOF: no — the asymmetric sets reproduce and are random-like as far as these detectors reach; Lemma CB is correct but is a known moment/rank double count (cf. Kaplan–Matei) that only says low moments see the line histogram; nothing yields "bounded loads ⇒ intermediate-scale structure".
