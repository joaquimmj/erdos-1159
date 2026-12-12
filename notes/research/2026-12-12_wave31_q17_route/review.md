# Review of W31-q17-route (adversarial)

Scope: `memo.md`, `scripts/`, `scripts/out/`. Budget used: about 6 CPU-minutes on 1 core at nice 19. All reruns were
done in a scratch copy, not in the repository. No other file was edited and nothing was committed or dispatched.

## Independent checks

1. **Level 1 at q = 17, rerun from scratch.** I ran `scripts/level1_regen.py` (P = 17) in a fresh copy of
   `results/counting` + `src`, then the repo's `verify_certs.py 17` and `final_status.py 17`.
   - The result is 87 certificates, and the (s, t, k) key set is **equal** to the archived `certs_p17.json`.
   - The only remaining failure is (s = 31, t = (210,3,34,60), k = 9), which is LP-feasible and ILP-infeasible. The
     archived level-2 certificate closes it.
   - The verifier output is byte-identical to `verify_out_p17.txt`, and the `final_status` output to
     `final_status_p17.txt`: 30 of 44 open, window [30, 43].
   - `scripts/out/myfinal17.txt` and `myfinal19.txt` are identical to the repo's `final_status_p17.txt` and
     `final_status_p19.txt`.
   - The 85 + 8 rounding failures of a plain `cert.py` run were not re-observed (I ran only the retry script). That
     claim is solver-dependent and harmless.
2. **q = 9 positive control, rerun.** 45 certificates and 24 of 33 cases open. `k=4 s=13: open, t4 in [13]`: the
   Baer subplane survives.
   - I checked t = (78,0,0,13) by hand: there are 13 subplane lines, each a 4-secant, and every other line of the 91
     meets the subplane in exactly 1 point.
   - Confirmed.
3. **Item counts, independent code.**
   - My code builds PGL(2,p) explicitly as permutations of PG(1,p) and reads cycle types from the actual group, not
     from the class formula. It runs Burnside by DP over cycles. NT is computed by union-find under x → 1/x, 1−x.
   - q = 13: 7-25 84,480; 8-27 25,740; 8-28 48,840; 9-29 4,620; 9-30 12,540; 9-31 20,460. These match the memo, and
     match the paper and `compute/allt4q/NOTE.md` where no type is pruned.
   - q = 17 total: **239,882,160**, identical.
   - The type rule (v1 ≥ 1 by minimality, v2 + 2v3 + 3k = s − 1) and the orbit model (lex-min reps of
     `pencilreps826.py` = PGL(2,p)-orbits of colourings) are correct.
4. **Type-pruning controls.** The six q = 13 kept counts (137,280; 258,720; 40,920; 75,240; 56,100; 20,460) are the
   certified counts of `compute/allt4p/NOTE.md`. The q = 17 pruning itself is MILP-only. The [solver] label is
   correct.
5. **Timing reproducibility.** I built xccl from `compute/xcc/xccl.c` and reran
   `timeitem.sh 17 10 36 4,3,1 2 2 1`. It gave 264,858 search nodes, **exactly** the logged value. Generating the CNF
   takes about 2 s per item.
6. **Cost arithmetic.**
   - I recomputed every row of the §3 table: kept × s/item × 0.70 / 3600. All rows match, and the total is
     7.54·10⁸.
   - I re-derived 10-36 from the 5 logged sub-items: mean 1.14·10⁶ nodes × 560² / 16.1 / 3.26·10⁵ × 2.17 ≈
     1.5·10⁵ s per item, as in the table.
   - Ratios: 10¹⁰ / 7.5·10⁸ ≈ 13; 7.5·10⁸ / 10⁴ ≈ 7·10⁴; 7.5·10⁸ / 5,600 ≈ 1.3·10⁵; 1.18·10⁶ for s ≤ 32;
     11,000 + 8,000 s = 317 min < 355 min. All correct.
7. **sym1719.**
   - `run.sh` selects the classes with d ∈ {2, 3} through `cyc.classes`. SOLVE and DRAT default to 11,000 and
     8,000. `compute.yml` has `timeout-minutes: 355`.
   - b1c2da1 is contained in `dev`, `origin/dev` and `main`.
   - The claims hold.
8. **Repeat check.**
   - TRIED_LOG W10-q17(C) already gave about 2.4·10⁸ items, about 10¹⁰ CPU-h, "10-31 as engineering test", and
     "dispatch sym1719".
   - This lead is a **refinement** of W10-q17, not a new direction. What it adds:
     - the exact count;
     - the P0-type pruning (×7.5);
     - the kept-type timings;
     - the rounding-failure observation.
   - Its conclusion is the same as W10's. The memo says so in "Novelty", but the TRIED_LOG draft should say it too
     (R1).
   - BARRIERS_INDEX: consistent. Level 1 is counting and is blocked as an asymptotic tool. The memo does not claim
     otherwise.
9. **Hygiene.** No absolute paths, no user or host names, no tooling or authorship mentions in `memo.md` or the
   scripts. `timeitem.sh` uses `mktemp` under `$TMPDIR`. This is fine.

## Per-claim verdicts

| claim | label in memo | verdict |
|---|---|---|
| Level 1 q = 17: 87 certs + archived L2 cert, 30/44 open, same t4 windows, 30 ≤ \|S\| ≤ 43 | solid | **CONFIRMED** (independent rerun, byte-identical verifier and status output) |
| q = 19: 100 certs, 31/47 open, 34 ≤ \|S\| ≤ 47 | solid | CONFIRMED via the output file (identical to the repo; not rerun) |
| Controls q = 13 (27/37), q = 9 (Baer 4-13 survives) | solid | q = 9 CONFIRMED by rerun; q = 13 not rerun (matches NOTE.md §3) |
| Level 1 cannot give a NO (no primality) | — | CONFIRMED (the q = 9 Baer case survives; consistent with BARRIERS_INDEX) |
| Exact item count 239,882,160 (q = 17) | solid | **CONFIRMED** by independent code. It is exact for the *ported* allt4q item scheme (t over NT(p) anharmonic reps, Z ∈ C(p−1,3)); see R4 |
| q = 19: 1,650,699,456 | solid | not rerun; same code path, plausible |
| Type pruning to 32,019,120 | solver | CORRECTLY LABELLED. The q = 13 controls match certified counts. An unsound drop would only *raise* the cost, so the verdict does not depend on it |
| ≈ 7·10⁸ core-hours (±10×) | heuristic | ARITHMETIC CONFIRMED; **the ±10× band is not justified** (R2). See below for a floor that does not depend on the band |
| Only 10-31 fits 10⁴ (≈ 4.3·10³) | heuristic | plausible: it rests on one measured full item (358 s, reproduces W10's 1.18·10⁸ nodes) |
| Comparison with W10's 10¹⁰ (×13: ×7.5 pruning, rest = kept types easier) | heuristic | arithmetic OK; the explanation is plausible but rests on 1 type per case |
| sym1719 ready, command, ≈ 64 core-h, risks | — | CONFIRMED. Even a full success does not change the cost |
| c(PG(2,17)) ∈ {4,5}; either value leaves #1159 open | — | CONFIRMED: cap 3 is impossible for q ≥ 5 (README), and `results/q17_cap5.txt` exists. The reasoning in §5 is sound |

### Attack on the infeasibility verdict

The heuristic constants all have untested weaknesses:
- OVER₂ comes from one item whose sub-items are tiny (about 6·10³ nodes). Per-type cost differs by about 8× between
  W10's random types and the kept types. 2–5 heavy-tailed samples per case. F comes from q = 13 on contended runners.
- Any of these could move a case by more than 10×.

The verdict "not within 10⁴ core-hours" survives anyway. It needs a per-item cost of only about 1.6 s:
- 10⁴ h / (32.0 M × 0.70 kept items) ≈ 1.6 s per item.
- That is below the measured cost of generating the CNF (about 2 s), and far below the cost of the cheapest measured
  q = 17 full item (358 s search only).
- If each of the 22.4 M kept items cost only the **q = 13 mean** (5,600 h / 575,148 ≈ 35 s), the total would already
  be ≈ 2.2·10⁵ h, i.e. 20× over budget.

So the NO-feasibility conclusion is robust. The 7·10⁸ point estimate is not.

## REQUIRED edits (before commit)

- **R1 (repeat label).** The TRIED_LOG draft should say, in "Direction" or at the top of "Outcome", that this is a
  refinement of W10-q17(C) with the same conclusion, and list only the exact count, type pruning, kept-type timing and
  rounding observation as new. In "Untried variants", mark "dispatch sym1719" and "run 10-31 as engineering test"
  as carried over from W10-q17, not as new suggestions.
- **R2 (uncertainty).** In §0, §3 and the TRIED_LOG draft, replace "±10×" / "within a factor of about 10" with
  "order-of-magnitude estimate; per-case error can exceed 10×". The reasons: OVER₂ from one item, a single kept type
  sampled per case, 2–5 heavy-tailed samples, and three capped cases. Add the robust floor of the section above
  (q = 13 mean per item × 22.4 M kept items ≈ 2.2·10⁵ h > 10⁴; break-even 1.6 s per item) as the stated basis of
  "not feasible within 10⁴".
- **R3 (units).** §3 and the TRIED_LOG: the paper's 5,600 h, and hence F = 2.17, are logged per-item wall times. Each
  item runs one search and two checkers, four items per job on shared runners, so these are runner-slot hours, not
  measured CPU-core-hours. Say so once, with "core-hours" meaning item-slot hours.
- **R4 (scope of "exact").** In §2.1, write "exact for the allt4q item scheme ported to p (t over the NT(p)
  anharmonic representatives, Z over C(p−1,3))", since the port itself is a modelling choice, not a theorem.

Optional (nits):
- N1. In §5, "a prime with no subfield structure" is redundant, since no prime field has a proper subfield. Write
  "at a prime q > 11".
- N2. Use "≈ 7.5·10⁸ (lower bound for 11-38/39/40)" consistently instead of mixing 7·10⁸ and ≥ 7.5·10⁸.
- N3. F bias: the 4 local q = 13 items were random rows, not restricted to D1o+R11d-kept rows. R11d removes trivially
  refuted items, so F may be biased slightly. Mention this in one clause.
- N4. KEEP = 0.70: D1's m = max(1, 2p+1−s) differs at q = 17 (m = 35 − s), so carry-over is untested. The memo
  already labels it an assumption; mentioning m would make it concrete.

## GO / NO-GO

**GO for commit after R1–R4.** These are wording edits only, and no number changes. The solid parts reproduce exactly
under independent rerun and independent code. The solver and heuristic parts are labelled correctly, and the
infeasibility conclusion holds by a margin of more than 20× under a floor argument that uses no fitted constant. Do
not dispatch sym1719 on the strength of this memo alone. It is cheap (≈ 64 core-h), but it does not advance #1159 and
does not change the cost. Whether to run it is a separate decision for the user.

SURVIVES AS ROUTE TO PROOF: no — a finite feasibility study at one prime (a refinement of W10-q17): deciding c(PG(2,17)) by the q = 13 route costs at least about 2·10⁵ and plausibly about 10⁹ core-hours, far beyond 10⁴, and either value of c(PG(2,17)) leaves the asymptotic question of #1159 open.
