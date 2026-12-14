# Adversarial review: W42 two absorbers on a cubic at the window centre

Reviewer compute: about 6 CPU-min on one core at nice 19. Scratch code is outside the repo, in a session scratchpad:
- `ls3col.c`, a copy of ls3.c with one change: UNRES plus a per-line cap on the vertical lines and V forbidden;
- `myver.py`, an independent verifier using numpy and its own GF(9) and GF(27);
- `nu.py`, a pencil statistic on repo witnesses.

No repo file other than this review was edited, and nothing was committed.

## Verdict: GO, as a KILL record, after the required edits R1–R6

The kill stands, and the reviewer's new control makes it stronger. The memo's main heuristic, "the handicap is the forced load-≤3 pencil at V, not size and not search", had an open confound: UNRES and the column shapes use different move sets. I closed it (§2). Several statements need correcting: the SUCCESS reading, the ν numbers and count, the q = 9 attribution, and the missing note that the search is known to be weak.

## 1. Per-claim verdicts

| # | Claim | Verdict |
|---|---|---|
| L1 | Line types of Γ_{x³}, p > 3: T3 = (p−1)(p−2)/6, T2 = p−1, T1 = (p²−p+2)/2, T0 = (p²−1)/3 | **CONFIRMED.** The algebra was re-derived (3T3+2T2+T1 = p², and T0 follows). Own brute force agrees at every prime 5..53, including p ≡ 2 mod 3. Folklore (Bézout, cuspidal cubic). Nit: verify.py computes T0 as p² − Σ, so it does not check the T0 formula independently. |
| L2 | Second-moment window and centre Cq/2 | **CONFIRMED.** The expansion is correct; windows are [1.382, 3.618], [1.268, 4.732] and [1.209, 5.791]. The repo witnesses (53/168, 61/195, 37/77, 41/99) satisfy it. Nit: the exact quadratic has centre (C(q+1)+1)/2 = 3q+3.5 for C = 6, so "exact centre 3p" holds only asymptotically. |
| L3 | Column shapes with V ∉ S force ν ≤ 1 at V | **CONFIRMED (trivial).** Missing case: when V ∈ S (6 of the 72 prime column-shape solutions, which are exactly the ν = 6..11 outliers in pencil.txt) the shape still forces ≤ 1 line of load ≥ 5 through V ∈ S. UNRES p = 41 solutions have min over P ∈ S of #{load ≥ 5} = 11–15 (reviewer computation). So the "exception" is not an escape from the obstruction (R4). |
| O4 | ν of UNRES solutions = 6..16 ≈ 0.35p, "the random level"; 39 solutions | **PARTLY WRONG.** (a) pencil.txt holds **51** UNRES solutions at p ≥ 29, not 39 (27 at C = 6, 24 at C = 7). (b) 0.35q is the per-point **mean** of heavy lines: 14.4–16.5 at p = 41 (reviewer). ν is a **minimum** over about q² points: 8–11 at p = 41, i.e. ≈ 0.2–0.27p. "ν ≈ 0.35p" is wrong. The substance (far from ≤ 1) holds. (c) p = 59, 61 UNRES data are C = 7 only. |
| O4' | Handicap is the pencil, not the size or the search | **CONFIRMED, upgraded by a new control (§2).** Still search data, not a SAT statement. |
| P5 | Random-absorber model: 2/5/8% edge | **CONFIRMED arithmetically** (poisson_model.py re-read; the numbers match the output). It is a heuristic model and is labelled as one. |
| D1 | Main table / extra runs | **CONFIRMED** against data/sweep.txt, table.md and extra.txt (all cells spot-checked: 41/43/47/53 at C = 6, 37 at C = 5, the 60 s runs, the 8-seed p = 47 runs, the 12/12 capped UNRES). |
| D2 | 207 solutions verified | **CONFIRMED** for all q = 9, 27, 17, 19 solutions (72/72) with the reviewer's own verifier: independent GF(27) multiplication, modulus t³+2t+1 checked to have no roots in F3, lines as normalised [a:b:c], and the x³-containment check. |
| D3 | q = 27, C = 4: CUBIC solutions = Γ_{x³} ∪ Γ_{a x^{3^i}+d} ∪ {pt} | **CONFIRMED** (fit27: 26 off-cubic points fitted; the graphs share one point, so 27 + 26 + 1 = 54 = 2q). The memo's "∪ {one point}" next to "\|S\| = 2q" needs the shared point said explicitly (R5). Known (W25-nondesarguesian / W33). |
| D4 | q = 9: "Γ_{x³} ∪ Γ_{a x³+7}: the Baer-type set already in W34" | **WRONG ATTRIBUTION.** The reviewer's fit gives three 18-point sets, each 9 + 8 + 1, with (a, d) = (8, 7), (4, 7), (5, 7) and the extra point (1:0:0) or V. W34 found the **13-point Baer subplane**, a different object. This is the two-additive-graph (W33) construction at q = 9 (R3). |
| S | SUCCESS: "repo has c(53), c(61) ≤ 6, so success needed cap 5 at p ≥ 53" | **WRONG.** The repo has no cap-6 set at **p = 59** (wave28_p4_violfloor memo l.74: "No cap-6 set is known at 59, 71, 73"; W22B: nothing at K = 6 for 59). A C = 6 solve at p = 59 would have met SUCCESS. The shape fails there (v = 45), so the outcome is unchanged, but the sentence is false (R1). |
| K | KILL not literally triggered; dominated by UNRES | **CONFIRMED.** Fair reading. |
| F | "Fails" = local search failure | **CONFIRMED but incomplete.** The baseline misses sets known to exist at C = 5 (cap-5 sets are known at every prime 23..43) and at C = 6 for p = 47, 53, 61 (c ≤ 6 known; the 168-point W2 witness at 53 is itself ≈ 3.17p, in this size class). This must be stated next to the C = 5 and C ≥ 47 failures (R2). |
| N | Novelty / repeat | **Not a repeat.** It is the first untried variant of W34-c4 and is not in TRIED_LOG or BARRIERS_INDEX. No novelty is claimed, and none should be. Literature: unions of curves as blocking sets with Bézout load bounds are standard (Asgarli–Ghioca–Yip, [arXiv 2510.15332](https://arxiv.org/pdf/2510.15332), [2208.13299](https://ar5iv.labs.arxiv.org/html/2208.13299); Bruen–Fisher cubic unions over F_{3^r}). Nothing there on cubic graph + absorbers at p prime. |
| P | Primality never used | **CONFIRMED.** |

## 2. New reviewer control: same move set, column constraint only

Confound: UNRES (add/swap moves on free points) and FREE3/CUBIC (in-column moves) differ in both constraint and neighbourhood. In `ls3col.c` I kept UNRES's moves exactly and added only "vertical lines have load ≤ k, V ∉ S" (penalty on those lines; V never added). Settings: C = 6, 8 s, noise 0.01, tenure 0.

| p | constraint | result |
|---|---|---|
| 41 | none, cap 120 (sanity) | 2/2 solved |
| 41 | verticals ≤ 3, cap 3p+7 / 3p−3 | **0/9**, best v = 2, 2, 2, 3, 3, 3, 3, 3, 4 (FREE3: 2; CUBIC: 2) |
| 43 | verticals ≤ 3, cap 3p+7 / 3p−3 | **0/6**, best v = 5..8 (FREE3: 3; CUBIC: 4) |
| 41 | verticals ≤ **4**, V ∉ S | **3/3 solved** (0.5–3.3 s; 119–122 points; verified by myver.py) |

The column constraint alone reproduces the column-shape failure, with the same move set and size. Relaxing the vertical cap from 3 to 4 removes it. This localises the handicap to the load-≤3 pencil much more sharply than the memo's evidence did. It remains search data.

Repo witnesses (`nu.py`): the W2 cap-6 witnesses have min #{load ≥ 4 lines through P ∉ S} = 16 (p = 53, 168 points) and 20 (p = 61, 195 points). The cap-5 p = 37 witness (77 points) has 3. None admits the three-graph shape (which needs ≤ 1). This answers the memo's third untried variant for these three witnesses and is consistent with the heuristic.

## 3. REQUIRED edits

- **R1** (§5 SUCCESS, TRIED_LOG "Why it stopped", lead summary): replace "success would have needed cap 5 at p ≥ 53" with: "c(53), c(61) ≤ 6 are known, but no cap-6 set is known at p = 59 (wave 28 p4, W22B), so a C = 6 solve at 59 would have counted. CUBIC best there is v = 45; cap 5 at p ≥ 47 is also unknown."
- **R2** (§2.1/§6/TRIED_LOG): state that the search misses known sets: cap 5 is known at every prime 23..43 (c(41) ≤ 5 with 99 points), and c ≤ 6 at 47, 53, 61 (the W2 53-witness has 168 ≈ 3.17p points, the same size class). Every variant failing there measures search strength, and C = 5 does not discriminate (as already noted in W34).
- **R3** (§2.3 q = 9): drop "the Baer-type set already in W34". Write: 18-point Γ_{x³} ∪ Γ_{a x³+7} ∪ {pt} (a ∈ {4, 5, 8}; one shared point), the two-additive-graph construction of W33; W34's q = 9 object was the 13-point Baer subplane.
- **R4** (Obs. 4, TRIED_LOG): (a) 51 UNRES solutions, not 39; (b) replace "ν ≈ 0.35p, matches the random level" with "the per-point mean of heavy lines is ≈ 0.35p (random level); the minimum ν is 6..16 ≈ 0.2–0.27p"; (c) add the V ∈ S case: the shape then forces ≤ 1 line of load ≥ 5 through V ∈ S, against 11–15 in UNRES solutions at p = 41.
- **R5** (§2.3 q = 27): say that the second graph shares one point with Γ_{x³} (26 + 27 + 1 = 54 = 2q).
- **R6** (§2.2 / Obs. 4 / TRIED_LOG): add the reviewer control of §2: UNRES moves with vertical cap 3 and V ∉ S fail at p = 41 (0/9, v = 2–4) and p = 43 (0/6, v = 5–8); with vertical cap 4 it solves 3/3 at p = 41. Cite this review. Keep the label "heuristic, search data".

Recommended (not required): Lemma 2 "exact centre" → "asymptotic centre (exact (C(q+1)+1)/2)"; note that verify.py's T0 check is not independent; replace the summary's "ν about 0.35p" in the lead text.

## 4. Hygiene

- Labels (solid / heuristic / data) are appropriate.
- No commit, no edits outside the directory.
- Compute stated (31 min, within the cap); the downscaled protocol is disclosed.
- The scripts reproduce the cited files: the tables and pencil.txt were re-read against the raw data, with only the count and wording issues above.
- The TRIED_LOG draft needs R1, R2, R4 and R6 propagated.

SURVIVES AS ROUTE TO PROOF: no — the cubic two-absorber set is a three-graph shape whose only distinctive constraint, the load-≤3 pencil at V, reproduces the failure alone under unrestricted moves (reviewer control) and disappears when relaxed to 4. Nothing uses primality, and no new cap was reached; cap 6 at p = 59 was open, but the shape fails there with v = 45.
