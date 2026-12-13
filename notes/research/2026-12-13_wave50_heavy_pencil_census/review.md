# Adversarial review: W50-heavy-pencil-census

Reviewer: independent reviewer, 2026-12-13. Budget: one core at nice 19, about 15 CPU-minutes. Nothing in the
lead's directory was edited except for adding this file. The reviewer also deleted a `scripts/__pycache__/` that
its own import of `yes_sets.py` had created. Nothing was committed.

## What the reviewer did

1. **Independent checker** (`chk.py` in the reviewer's scratchpad; reproduction sketch at the end). It has its own
   file parser and its own normalisation (last nonzero coordinate = 1, the opposite of checker A). It projects from
   every V using `np.cross` on integer triples with a pow-based inverse table, and checks blocking from the outside
   points. It shares no code with `pg.py`. It was run on 10 key witnesses and on the p = 571 set (plus one R1 draw
   at p = 571).
2. **Independent YES-set brute force** at q = 9 and q = 27. It uses its own GF(3^r) polynomial arithmetic
   (i² = −1 for q = 9; t³ = t + 2 for q = 27) and an explicit incidence list, with no numpy and no `pg.py`.
3. **Re-derivation** of Lemmas P, F, G and M, and of the Poisson constant.
4. **Recomputation** of every §4 aggregate from `out/census_table.tsv`.
5. **Repeat check** against TRIED_LOG.md, BARRIERS_INDEX.md, the paper (Sec. 2 and Lemma `lem:P`) and the W47
   memos. One web search (Asgarli–Ghioca–Yip arXiv 2510.15332 and the Erdős–Silverman–Stein background) found
   nothing on heavy-pencil statistics.

## Per-claim verdicts

| # | Claim | Verdict | Notes |
|---|---|---|---|
| 1 | Census m_4 values for the witnesses quoted in §1, §4 and §5 | **CONFIRMED** (independent code) | p=23 nsf-4 (53): m_4 = 1, out/in 1/8, m_3 = 8. p=41 light pencil (122): m_4 = 0, in 20, m_3 = 17. p=31 Hesse (57): m_4 = 1, m_3 = 4. p=59 icosa C7 (135): m_4 = 3, m_3 = 19. p=23 s50 (C6): m_4 = 0, m_3 = 3. p=37 t_37_5 (77): m_4 = 3. p=53 octa (105): m_4 = 3. p=43 octa (81): m_4 = 1. p=59 gl2 (175, C6): m_4 = 16, in 30, m_{C−1} = 8. p=41 icosa C7 (75): m_4 = 1. All maximum loads and blocking were confirmed, and every value matches `census_table.tsv`. p = 571: see row 11. |
| 2 | "H50 refuted at every C = 5..8" | **CONFIRMED for the literal statement at C = 6, 7, 8; only OPERATIONAL at C = 5** | H50 says ∃ c(C) > 0 with m_4 ≥ c(C)·p at *every* prime. Any witness with m_4 = 0 refutes that literally. Such witnesses exist at C = 6 (p = 23 \|S\| = 50, 52, 72; p = 41 \|S\| = 122), and by Lemma M they also refute C = 7, 8. At C = 5 the smallest m_4 is 1 (p = 23), so c(5) = 1/23 is still consistent with all C = 5 data. There C = 5 is refuted only by the pre-registered operational rule (m_4 ≤ 3 at p ≥ 23), which is a convention and not a disproof. No finite census can touch the asymptotic reading ("for p ≥ p_0"); §5.4 says so, but §1 and §8 say "refuted at every C" without qualification. **REQUIRED E1.** |
| 3 | YES sets: two-graph sets at q = 9, 25, 27, 49, 81 have m_3 = m_4 = 0 at V∞ | **CONFIRMED (numbers); two descriptive statements FALSE** | Brute force at q = 9 and 27 confirms m_3 = m_4 = 0 at (0:0:1). (a) "No points at infinity were needed" (§3) is false. The two affine graphs share (0,0), so they have 2q − 1 points and the line at infinity is unblocked (min load 0, independently checked at q = 9 and 27). `yes_sets.find` adds the ideal point (0:1:0), which `PL.pts[S]` shows at q = 9. (b) "Every line through it has load 2" (summary and §1) is false: the pencil at V∞ has loads {1, 2}. The line x = 0 holds only (0,0), and the line at infinity holds only (0:1:0), so each has load 1. The conclusion h_3(V∞) = 0 still holds. **REQUIRED E2.** |
| 4 | Lemma P (pencil sum) | **SOLID, standard** | This is the per-point equation of the paper's Lemma `lem:std` / Sec. 2 (e.g. v_1 + v_3 + v_4 = 14, 2v_3 + 3v_4 = 21 at q = 13), stated for general C. **Name clash:** the paper already has a Lemma P (`lem:P`, "pencil", a different statement), and W32 cites "Lemmas P, Δ, T". Rename it, e.g. "Lemma Σ" or "pencil-sum identity". **REQUIRED E3.** |
| 5 | Lemma F (floor/ceiling) | **SOLID** (re-derived) | The lower bound uses n_L ≤ C. The upper bound uses n_L ≥ 1, i.e. the blocking property, which the statement should name. Checked numbers: p = 571, s = 2163, C = 8 gives an outside floor ⌈447/5⌉ = 90 and an inside floor ⌈1018/5⌉ = 204, as in the memo. Consequence (ii) (V ∈ S floor > 0 iff s > 2q + 3) is correct. Novelty wording should say this is the C-general form of the paper's per-point moment identities (moment window, W32/W43), not a new tool. **REQUIRED E4** (wording only). |
| 6 | Lemma G (shape) | **SOLID** | This is W47 Lemma 0 with k exceptional lines, as the memo says. The memo's further claim that the asymptotic H50 is "at least as strong as the open two-graph statement (W34-c3)" is right in one direction only: H50 ⇒ no bounded-cap two-graph sets at large p, because those have h_3(V) = 0. H50 is also *implied* by NO, so "special case of NO" should read "a consequence of NO (weaker than NO), but still implies the two-graph exclusion". Calling it a "special case" invites misreading. **REQUIRED E5** (wording). |
| 7 | Lemma M | **SOLID, trivial** | — |
| 8 | Size-effect statistics: corr 0.95 / 0.94, excess +0.035(p+1), SD 0.052(p+1) | **CONFIRMED up to rounding** | Recomputed: 0.948, 0.942, mean excess 0.0366(p+1) (round to 0.037), SD 0.053. The label HEURISTIC is correct. A correlation across p and \|S\| strata is partly driven by the strata themselves, so it is not evidence that no prime effect exists inside a stratum. The label already covers this. |
| 9 | §4 per-C table | **CONFIRMED with one mislabelled column** | n = 53/90/26/45, the p ranges, #(m_4 ≤ 3) = 13/30/5/4, min and median ratios, and the m_4 > max R1 counts all reproduce. The last column is the median over sets of m_4 / max(1, R1 median) (`analyse.py` line 38), not "median m_4 / median R1". With the max(1, ·) clamp, the C = 5 value of 2.00 is largely an artefact of R1 ≈ 0–3. R2 counts 0/53, 3/90, 0/26 and 0/21 (run) reproduce. **REQUIRED E6** (relabel the column). |
| 10 | "For p ≥ 71 no witness at \|S\| ≲ 2.5p is known except W47's (71, 7, 147)" | **FALSE as stated** | `sweep_p41_151/witnesses/p97_K7.txt` (p = 97, C = 7, \|S\| = 237 = 2.42(p+1)) is in the census, with m_4 = 14 against R1 median 12. It agrees with the size-effect reading, so the conclusion is unaffected, but the sentence must list it. **REQUIRED E7.** |
| 11 | Large p at the random level: p = 571, m_4 = 274 vs R1 266 | **CONFIRMED** (independent) | Witness m_4 = 274 (in 412). The reviewer's R1 draw gives 267. See the "p = 571 independent recheck" section below. |
| 12 | "p = 59 h ≥ 16 is at the random level" | **CONFIRMED** (m_4 = 16 independently; R1 = 13 is from the lead's table) | It matches the W47 review figure (≥ 16 heavy lines through every outside point). |
| 13 | Poisson estimate m_4 ≈ 0.14p at \|S\| = 2p | **CORRECT arithmetic, HEURISTIC** | P(Poi(2) ≥ 4) = 1 − e^{−2}(1 + 2 + 2 + 4/3) = 0.143. This is the *mean*. The minimum over p² points is lower by O(√(p log p)), which is lower order. Label is fine. |
| 14 | Two independent checkers | **PARTLY INDEPENDENT** | A and B share `pg.py`'s Field tables and B maps results back through checker A's `canon`, so a field-table bug would hit both. `test_small.py` (brute force) and the reviewer's code, which is fully separate, close this gap for the quoted rows. No change needed beyond the wording in E8. |
| 15 | Novelty | **Over-worded for Lemma F; OK for the census numbers** | Lemma P is the paper's standard equation. Lemma F is its immediate C-general consequence. Lemma G is W47 Lemma 0. The census numbers themselves are new. Several witnesses' m_4 values were already known from W47 (the light pencil at p = 41 has h_4 ≤ 1 by construction; p = 59 has h_4 ≥ 16). |
| 16 | Repeat check | **Partial repeat, disclosed in part** | The C = 6 refutation was pre-declared from W47-light-pencil-C6, as the memo says. The YES half repeats W38/W47 (U2/U3 two-graph shapes). The heavy-pencil "lens" is a pencil-profile statistic in the same family as W38-pencil-uniform-c4 and W43-pencil-variance-ladder, and the TRIED_LOG draft should cite both. No entry in BARRIERS_INDEX duplicates the census itself. **REQUIRED E9** (cross-references). |
| 17 | SAT run (C = 5 light pencil at p = 23 timed out) labelled NO EVIDENCE | **CORRECT** | — |
| 18 | ROUTE TO PROOF: no | **AGREED** | — |

## p = 571 independent recheck

Independent code on `results/lsinv/run_49002426202/p571_K8_singer_721_0.txt`: |S| = 2163, max load 8, blocking, **m_4 = 274 (outside), 412 (inside)**, exactly as in the memo. One independent uniform R1 draw of the same size gives m_4 = 267 (memo R1 = 266). **CONFIRMED**: the p = 571 set is at the random level (excess 7–8 lines, about 0.013(p+1)).

## Hygiene

- The `pkill -f cadical` incident is disclosed in the lead summary. **It is missing from memo.md.** The memo must
  record it, saying that CaDiCaL processes of the concurrent w48b0/w51 job may have been killed and that the owner
  should re-check those runs. At review time `run_lrat_cubes.py` (scratchpad w48b0/w51) was still running.
  **REQUIRED E10.**
- The memo says "about 45 CPU-minutes" and the summary says "about 47". Pick one.
- `scripts/work/` is absent, so there are no large intermediates. The `out/` files are small (< 35 kB each). Nothing
  was committed.
- The memo is consistent in using `(1..C)`. The file name `wit_p71_C8_icosa_s147.txt` is a C = 7 set (max load 7),
  which the census records correctly. Mention it in a footnote to avoid confusion.

## REQUIRED edits

- **E1.** §1, §6 (REFUTED) and §8 Outcome: state "H50 is refuted *literally* at C = 6, 7, 8 (witnesses with
  m_4 = 0 at p = 23, 41). At C = 5 it is refuted only by the pre-registered operational rule (smallest m_4 = 1);
  the literal and asymptotic forms at C = 5 are untouched. The asymptotic form is untestable at every C."
- **E2.** §3: delete "No points at infinity were needed". Replace with "the two graphs share (0,0), giving 2q − 1
  affine points; the ideal point (0:1:0) is added to block ℓ∞, so |S| = 2q". In §1 and the summary, replace "every
  line through it has load 2" with "every line through it has load ≤ 2 (q − 1 lines of load 2, and x = 0 and ℓ∞ of
  load 1)".
- **E3.** Rename Lemma P to avoid clashing with the paper's `lem:P`, and cite paper `lem:std` / Sec. 2 per-point
  equations as the source.
- **E4.** Lemma F: say that the upper bound uses the blocking property (n_L ≥ 1). Reword its novelty as "C-general
  form of the standard per-point moment identities". The novelty line should not present it as a new floor.
- **E5.** Lemma G and §5.4: replace "special case of NO" with "a consequence of NO, which itself implies the
  bounded-cap two-graph exclusion (W34-c3 / c_B(p) → ∞), so as hard as that open question".
- **E6.** §4 table: rename the last column to "median over sets of m_4 / max(1, R1 median)", and note that C = 5's
  2.00 is a small-number artefact.
- **E7.** §5.4: add (97, 7, 237), with m_4 = 14 against R1 = 12, to the list of p ≥ 71 witnesses below 2.5p.
- **E8.** §3 and §6: write "two checkers sharing field tables (A, B) plus an independent brute force (q ≤ 9)", not
  "two independent checkers". Also mention the reviewer's fully independent recheck.
- **E9.** §8 TRIED_LOG draft: add cross-references to W38-pencil-uniform-c4, W43-pencil-variance-ladder and
  W47-light-pencil-C6 (the C = 6 refutation was already implied by W47's light-pencil sets). Mark the YES side as
  a repeat of known two-graph shapes.
- **E10.** Add the `pkill -f cadical` side effect to memo.md (a Hygiene subsection) and to the TRIED_LOG draft.
  Also fix the CPU-minute figure (45 vs 47) and the mean excess (0.035 → 0.037).

## Verdict

**GO as data, with edits E1–E10. NO-GO as a route to proof.** The numbers reproduce with fully independent code,
including the decisive m_4 = 0 witnesses at p = 23 and p = 41. The lemmas are correct but standard. The
refutation is literal only for C ≥ 6. The YES-side description contains two factual errors that do not affect
the conclusion.

### Reproduction sketch (reviewer)
`chk.py census(p, S)`: normalise last nonzero = 1. For chunks of V, take `np.cross(V, S) % p`, normalise, unique
(row, line-key) counts, add load = count + [V ∈ S], then h_t = number of keys with load ≥ t. A V ∉ S with fewer
than p + 1 distinct lines means a line is unblocked. `yes.py`: polynomial GF(3^r), explicit incidence lists,
S = {(1:x:x³)} ∪ {(1:x:νx³)} plus a single ideal point.

SURVIVES AS ROUTE TO PROOF: no — H50 fails literally at C ≥ 6 (independently verified m_4 = 0 witnesses at p = 23, 41) and its asymptotic form is a consequence of NO, not a lever for it; large m_4 is a size effect.
