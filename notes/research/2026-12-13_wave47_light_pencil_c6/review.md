# Review — W47-light-pencil-C6 (adversarial)

Reviewer compute: about 15 CPU-minutes on one core at nice 19. Scratch code only. No repo file other than this
review was edited, and nothing was committed.

## What I did

- **Independent checker.** I wrote my own field arithmetic (my own GF(9) and GF(27) multiplication, with an
  irreducibility check of the moduli; plain mod-p arithmetic for primes) and my own line enumeration. It reads only the
  `c points` lines and shares no code with plane.py, check.py or verify_prime.py. I ran it on **all 38 files in data/**.
- **Independent encoder.** Own plane, pysat `kmtotalizer` cardinality constraints, CaDiCaL 1.5.3 through pysat, no
  symmetry breaking. I used it to re-decide the variants at q = 7, 8, 9, 11, 13, 17 and the full-pencil variant at
  q = 23, and to retry q = 29.
- **p = 41 formula.** I rebuilt the set from the formula with my own code and compared it with `ms_41_20_3.txt`.
- **Pencil statistic on the p = 59 cap-6 witness** from this wave's sibling lead (W47-cap6-p59).
- **Other checks.** I reran parabola3.py (p = 11..101) and first_moment.py. I read the W42 memo and review, the
  TRIED_LOG entries W38-pencil-uniform-c4, W43-pencil-variance-ladder, W9-construct-C1/C3, W23-krmu and
  W28-p5-torusK, and BARRIERS_INDEX. I ran one literature query; the only relevant hit is Asgarli–Ghioca–Yip,
  arXiv 2510.15332, which the repo already uses.

## Per-claim verdicts

| # | Claim | Verdict |
|---|---|---|
| L0 | (L-out) is the same as the free three-graph shape; \|S\| ≤ 3q+6 | **CONFIRMED** (trivial). |
| L1 | (L-in) is (L-out) with the pencil lower bound dropped, so the two variants "cannot behave differently" | **IMPRECISE.** After removing V, the exceptional line has T-load ≤ **5**, not ≤ 6. Neither variant contains the other. What is true: (i) an L-out set whose exceptional line has load ≤ 5 gives an L-in set by adding V; (ii) an L-in set whose pencil T-loads are all ≥ 1 gives an L-out set by removing V. The full-pencil equivalence ("all loads 3" ⇔ "all loads 4 with V") is exact, and that is all the q = 27 transfer uses, so the data are unaffected. See E5. |
| L2 | The line-load moments give no contradiction | **CONFIRMED** (trivial; the witnesses settle it anyway). |
| D1 | SAT witnesses for all five variants at q = 9, 11, 13, 17, 19, 23, 27 | **CONFIRMED independently.** My checker passes all 35 witness files for q ≤ 27. Sizes and pencil profiles match the table exactly: 30/31, 36/37, 42/43, 54/55, 60/61, 72/73 and 84/85 for the full-pencil out/in variants; every line has load in [1,6]. My encoder independently returns SAT for every variant at q = 9, 11, 13, 17 and for the full-out variant at q = 23 (23 s). |
| D2 | Prime / char-3 behaviour is the same; no dichotomy | **CONFIRMED.** Strengthened: my encoder finds all four variants (free and full, out and in) SAT at **q = 7 and q = 8** as well (C = 6). These are exactly the q where the C = 4 analogue (W38-U3) is DRAT-UNSAT. As a control, my encoder reproduces W38: U3 at C = 4 is SAT at q = 5, and q = 7 does not return SAT in 100 s. |
| D3 | Symmetric witnesses at p = 31 (82 points), 37 (103) and 41 (122) | **CONFIRMED** (my checker). The pencils are {3²⁰, 2⁵, 1⁶, 6}, {3²⁴, 2¹², 1, 6} and {3⁴⁰, 1²}. The p = 31 and 37 sets lie well below 3p, so "light-pencil sets near the window centre" is shown only at p = 41. |
| D4 | Explicit p = 41 formula | **CONFIRMED.** My rebuild equals ms_41_20_3.txt exactly (122 points). Every line load is in [1,6]; all 40 verticals with x ≠ 0 have load 3; x = 0 and ℓ∞ have load 1. |
| D5 | "This is W42's CUBIC shape" | **CONFIRMED, but needs a sentence.** W42 fixes h₁ = x³, while the witness has 3x³. The collineation (x,y) ↦ (x, y/3) fixes V, ℓ∞ and every vertical and maps Γ_{3x³} to Γ_{x³}, so the witness is CUBIC up to equivalence (the absorbers become (10/3)x³, …), with I = {(1:0:0)}. The memo must state this (E2). |
| R1 | "The W42 heuristic is refuted at p = 41" | **OVERCLAIM.** W42 Obs. 4 and the W42 review are explicit that the "pencil handicap" is search data, "not a SAT verdict", and that "the counting identities do not forbid such a pencil". The W42 review (R2) also says the search is known to be weak. The witness refutes only the **existence reading**: that the CUBIC shape, or the vertical-cap-3 constraint, has no C = 6 solution at p = 41. It does not touch the **search-difficulty reading**, under which the pencil-constrained search fails while unrestricted search solves 12/12; that remains true and untested here. What is new and solid: W42's failure at p = 41, and the reviewer control (cap 3: 0/9), are search failures, not obstructions. See E1. |
| N1 | Novelty: "the p = 41 witness … not found in the repo or literature" | **NEEDS QUALIFYING.** The set is invariant under the cyclic group of all diag(w, w³, 1) with w a square, i.e. diag(a², a⁶, 1) for a primitive root a. This is the index-2 subgroup of the split torus K₃. It is exactly W9-construct-C1's untried family "diag(a^s, a^t, 1) with both gcds > 1", which W28-p5-torusK covers with Theorem K* / K*e: dead at bounded width asymptotically (AGY in substance), with no effective bite at p = 41. The witness is the two triangle vertices (0:0:1) and (1:0:0) together with five half-orbits of cuspidal cubics, which is the standard K_r recipe (BARRIERS_INDEX rows for waves 24, 25 and 28). So: the specific set is not in the repo, but it belongs to a known, barrier-covered family. A C = 6 set at p = 41 is not new, since c(41) ≤ 5. See E3. |
| O1 | "p = 43..59 not reached; nothing at p = 59, where cap 6 is open" | **STALE.** The same-wave lead W47-cap6-p59 (reviewed GO as data) gives c(PG(2,59)) ≤ 6: 175 points, μ₁₂ of the mixed torus. I computed its pencils. Every point outside S lies on ≥ **16** lines of load ≥ 4, and every point of S lies on ≥ **22** lines of load ≥ 5. So that witness has no light pencil, and the open question "light-pencil (1..6)-set at p = 59" stands. But "cap 6 at 59 is open" must go everywhere (E4). |
| H1 | First-moment thresholds ≈ 160 (pencil) vs ≈ 185 (free) | **NUMBERS REPRODUCED; interpretation must be weakened.** The same model predicts unrestricted C = 6 sets up to about 185, but the best searches fail from p ≈ 47 and p = 59 needed a symmetry. So the absolute thresholds are not credible. Only the relative entropy cost (≈ 1.4–1.5q nats; 58 nats at p = 41) means anything. The summary and ROUTE line ("heuristically above about 150") use the absolute number (E6). |
| P1 | Three parabolas: valid only at p = 11, 13, 17 | **CONFIRMED** (counts 15, 15, 12; 0 for 19..101; out-mode 0 everywhere). Nit: the parabola3.py docstring says all p+1 lines through V have load 4 in in-mode, but ℓ∞ has load 1. |
| W43 | Flat ladder V*₆(q) = 0 for q = 9..27 | **CONFIRMED** (it follows from D1). With the reviewer's q = 7, 8 runs it is 0 for q = 7..27. |
| Hyg | Checks, reproduction, compute | Mostly fine. (a) "Each witness passed two checkers" is false for q = 9 and 27: verify_prime.py is prime-only, so only check.py (on plane.py) checked them. My checker now supplies the second check; say so. (b) enc.py's `symm` option forces (0:0:1) ∈ S. In 'in' mode this is not WLOG, because the vertical x = 0 may contain only V. That is harmless here, since every in-mode run was SAT, but add a comment. (c) "38 witness files" counts construct41.txt, which duplicates ms_41_20_3.txt. (d) Not a repeat: the lead executes W42's listed untried variant (TRIED_LOG line 1145). |

## REQUIRED edits

- **E1.** Replace "W42 heuristic refuted" (summary, §3, §6, §7, TRIED_LOG draft) with:

  > The CUBIC shape (up to (x,y) ↦ (x,y/3)), and hence the vertical-cap-3 constraint, is satisfiable at p = 41, C = 6. W42's failure and the reviewer control there are search failures, not obstructions. W42's search-difficulty heuristic (the pencil handicaps local search) is not tested here.

- **E2.** Add the (x,y) ↦ (x,y/3) equivalence to §3 when calling the witness "W42's CUBIC shape".
- **E3.** Novelty and the open variant.
  - Describe the p = 41 witness as K₃-index-2 (diag(a², a⁶, 1), i.e. H_{2,6}) half-orbits of cuspidal cubics plus two triangle vertices: the split-torus family of W9-C1/C3, W24, W25 and W28-p5-torusK.
  - Novelty wording: "this set is not found in the repo; the family is known and barrier-covered (Theorem K*e / AGY, asymptotic only)".
  - The untried variant "χ-twisted cubic family at 43..71" should cite this and suggest the existing krenum/hst1d 1-D census tools.
- **E4.** Remove "cap 6 at p = 59 is open" everywhere. Cite W47-cap6-p59 (c(59) ≤ 6) and the reviewer's pencil statistic for it (min heavy-line counts 16 and 22, so no light pencil). The open question becomes: "is there a light-pencil (1..6)-set at p ≥ 43?"
- **E5.** Restate Lemma 1 precisely: exceptional-line T-load ≤ 5, the two one-way transfers, and the exact full-pencil equivalence. Delete "cannot behave differently".
- **E6.** Label §4 thresholds as relative only. Drop "heuristically above about 150" from the short answer, §6 and the ROUTE line, or say explicitly that the same model overpredicts unrestricted existence.
- **E7.** Hygiene.
  - Correct the "two checkers" claim for q = 9 and 27 and cite this review's independent checker.
  - Add the reviewer q = 7, 8 C = 6 SAT results to §6 (they make the W38 comparison apples-to-apples).
  - Add the enc.py `symm`/in-mode comment and fix the parabola3.py docstring (ℓ∞ load 1).

## GO / NO-GO

**GO as data. NO-GO as a route.** Every witness is independently verified, and so is the p = 41 formula. The
negative conclusion (no single-pencil obstruction for q ≤ 41 at C = 6) holds and is slightly strengthened (q = 7, 8).
The headline "W42 heuristic refuted" and the novelty and p = 59 wording must be corrected (E1–E4) before the
TRIED_LOG entry goes in.

SURVIVES AS ROUTE TO PROOF: no — light-pencil (1..6)-sets exist at every q from 7 to 27 (including the exact window-centre pencil) and at p = 31, 37, 41, so no local single-pencil lemma exists in the testable range; the p = 41 witness lies in the known split-torus (K₃ index-2) family, already barrier-covered asymptotically, and nothing uses primality.
