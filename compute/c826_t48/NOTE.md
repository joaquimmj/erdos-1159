# q = 13, case 8-26, t4 = 48 only (k = 8, s = 26): facts, split, encoding, calibration (2026-12-06)

Scope: **only t4 = 48** of case 8-26 (t4 = 36 excluded, results/q13_826/NOTE_t36.md; 39..47 open). Status: **closed 2026-12-06: all 6,600
items `s UNSATISFIABLE` + drat-trim `s VERIFIED` (Actions run 47610916472; §7).** Split of 6,600 SAT items; 30 items (all 10
pencils, all three t, the 4 slowest of a 40-item screening among them) closed locally with drat-trim `s VERIFIED` (§5).
**The side constraints use only the spectrum and per-point arithmetic (tier A0): no level-2 certificate, no Lemma T,
no BB86.** Projected cost on Actions ≈ 70-80 job-hours (§6). Modelled on `../c724_t39/NOTE.md`.
Reviewers of this directory so far: two skeptic agents (programs), not refuted, one minor fix to accept826.py; no human referee.

## 1. Facts (exact; `facts826.py`)
`python3 compute/c826_t48/facts826.py compute/c826_t48/cert_8_26_48_noT.json` re-derives the spectrum and the per-point
types, enumerates all integer level-1 vectors independently, reads the level-2 survivors and asserts the facts below.
Tiers of justification:
- **A0** = the spectrum equations and per-point double counting only (no LP, no certificate, no lemma):
  (E0) Σ t_i = N = 183, (E1) Σ i t_i = 14·26, (E2) Σ i(i−1) t_i = 26·25 give t2 = 37 − 3 t3, t1 = 98 + 3 t3 and
  t1 + t2 + t3 + t4 = 183 + t3, so **t = (98, 37, 0, 48) is the only spectrum and t3 = 0: every line meets S in 1, 2 or
  4 points.** For P ∈ S the lines through P partition S \ {P}: v1+v2+v3+v4 = 14 and v2 + 2v3 + 3v4 = 25; with v3 = 0,
  v2 = 25 − 3v4 and v1 = 2v4 − 11. v1 ≥ 0 gives **v4 ≥ 6** (A0-1; minimality even gives v1 ≥ 1, not needed), v4 ≤ k = 8,
  so the S-types are exactly (1,7,0,6), (3,4,0,7), (5,1,0,8) (A0-2). **Every S-point with v4 = 8 has type (5,1,0,8)**
  (A0-3). Outside S: v1 + 2v2 + 4v4 = 26, so v2 = 12 − 3v4, v1 = 2 + 2v4, v4 ≤ 4 (types (2,12,0,0), (4,9,0,1), (6,6,0,2),
  (8,3,0,3), (10,0,0,4)). With a, b, c = #S-points of the three types: a + b + c = 26 and Σ_S v4 = 4 t4 = 192 give
  2a + b = 16 (= deficit Σ_S (8 − v4) = 8·26 − 4·48) and **c = 10 + a ≥ 10**: an S-point of type (5,1,0,8) exists (A0-4),
  and a ≤ 8.
- **A** = all 57 integer level-1 vectors (double counting rows of verify_l2bbC4.py; the row Σ_all v3 = 14 t3 = 0 kills
  every type with v3 ≥ 1; the remaining 8 unknowns are enumerated directly). The list equals the 57 vectors of the
  certificate (independent check). Not used by run.sh.
- **B** = the 24 level-2 survivors of `compute/l2box2526/item.py 8-26-48` (A + 33 exactly verified level-2
  certificates, verify_l2bbC4.py VERIFIER-OK). Run three times: TMAX = 3 (results/counting/l2box2526/level2_T3.txt,
  cert 4f803f4891351600), TMAX = 4 (`l2_T4.txt`, cert d3692b9b2eb72e8d) and TMAX = 99 (`l2_T99.txt`, cert
  2868664cd6a5d92e = `cert_8_26_48_noT.json`): with TMAX = 99 the Lemma T filter is vacuous (a 4-secant has only 10
  outside points) and the root bound x_(10,0,0,4) ≤ 1188 is vacuous, and no lemma filter is on (lemma-free). All three
  give the same 57 vectors and the **same 24 survivors** (SURVHASH 50aabe907ae01a46), so Lemma T (any TMAX) adds
  nothing at level 2 here and tier B needs no Lemma T. Facts in every survivor: B1 no outside point of type (2,12,0,0)
  (every outside point is on a 4-secant; 21 of the 57 level-1 vectors have such a point, all certified); B2 a ≤ 7;
  B3 143 ≤ #(outside, v4 ≥ 3) ≤ 152; B4 #(outside v4 = 1) ≤ 3, 3 ≤ #(v4 = 2) ≤ 14, 16 ≤ #(v4 = 4) ≤ 23.
  **Not used by run.sh** (measured: no gain, §5). (Cosmetic: the TMAX = 99 verifier line prints the TMAX ≥ 6 label
  "Lemma T hand bound"; with TMAX = 99 the filter can never fire.)
- **T** = Lemma T at s = 26: every 4-secant carries ≤ TMAX outside points of type (10,0,0,4) (TMAX = 6 by hand, unreviewed;
  TMAX = 4 via T5 transfer, reviewed by agents; TMAX = 3 one program, compute/n4g, not to DRAT standard). Encodable as
  `--sec4cube TMAX`. **Not used by run.sh** (measured slower, §5).
- Blokhuis–Brouwer (BB86): v1 ≥ 2q + 1 − s = 1 on S, already implied by A0 (v1 = 2v4 − 11 ≥ 1). Not used.

## 2. Normal form and split
Setting: S a minimal cap-4 set of PG(2,13) with |S| = 26, k = max_{P∈S} v4(P) = 8 and t4 = 48.
1. **P0**: by A0-4 choose P0 ∈ S with v4(P0) = 8 = k (ENCODING.md §5 step 1 requires exactly this); by A0-3 its type is
   (5,1,0,8): the 14 lines through P0 are 8 four-secants, 5 tangents, 1 two-secant and no three-secant (t3 = 0).
2. **Pencil** (as ../c724_t39 §2 and ../c724_t40 §2): a frame (L0, L1, L2) is a tangent L0 at P0 and an ordered pair of
   4-secants L1 ≠ L2 through P0. Steps 1, 2, 5 of ENCODING §5 send it to (x = 0, y = 0, y = x); the composite acts on the
   pencil coordinates (L0 ↦ ∞) as the unique Möbius map sending (L0, L1, L2) to (∞, 0, 1) (ENCODING §12.2), and every
   frame is available (§12.1). Choose the frame whose string (sizes of y = μx, μ = 2..12) is lexicographically minimal.
   `pencilreps826.py 6 4 1 0` (byte copy of ../c724_t39/pencilreps724.py) keeps **10 of 2,310** normalised pencils
   (`reps.txt`: M = the six other 4-secant slopes, T = four tangent slopes, B2 = the 2-secant slope, B3 = '-').
   Checks: `--orbits 6 4 1 0` (the PGL(2,13)-orbits of the 10 reps are distinct and their normalised members are all 2,310
   pencils), `--test` (reproduces ../c624_t36/reps.txt), and `split826.py` (independent: Burnside's lemma over all 2,184
   elements of PGL(2,13) gives 10 orbits of labelings with 5 tangents, 1 two-secant, 8 four-secants; the same count
   gives 14 and 236 for ../c724_t39 and ../c624_t36).
3. **t = l1** (ENCODING §12.4, Lemma R4): after the frame is fixed, the three points of S ∩ L1 \ {P0} may be ordered as
   (Q1, R, fourth) freely; steps 3, 4, 6 fix every line through P0 and step 5 depends only on L2, so the pencil string of
   step 2 is unchanged, and some ordering gives t ∈ {2, 3, 4} (anharmonic orbits {2,7,12}, {3,5,6,8,9,11}, {4,10};
   `split826.py` checks all 286 3-sets of F_13). This replaces the t ↔ 1/t reduction of ENCODING §8 used by c724_t39
   (six values) and halves the item count; R4 is the lemma used by the closed splits of 8-25 and 9-28 (ENCODING §12, §19).
4. **Z** = S ∩ L2 \ {P0} = {(1,1,z) : z ∈ Z}, all 220 3-subsets of {1..12} (ENCODING §9; (1,1,0) lies on M1).
Items: 10 × 3 × 220 = **6,600**; each coordinate is a partition (one value per normalised set), so the disjunction of the
items is the whole t4 = 48 sub-case. Index map (run.sh, accept826.py): idx = ((rep−1)·3 + pos(t))·220 + pos(Z);
`split826.py` checks it is a bijection.
Not used: the point (1,b,z) of the 2-secant y = bx through P0 (`--two z`, 12 values; (1,b,0) is on M1, a tangent at
Q1): measured 5-9 s per item but 84 s in total against 45 s unsplit (§5).

## 3. Encoding (`gen826.py`, copy of ../c724_t39/gen724.py; without the new options its clauses are identical, tested)
run.sh: `gen826.py 13 8 26 --t4 48 --t3 0 --v4min 6 --p0type 5,1,0 --l1 t --l2 Z --p0 M --pencil "M;T;B2;-"`.
Justification of each flag: t4 48 (the sub-case), t3 0 (A0, spectrum), v4min 6 (A0-1), p0type 5,1,0 (choice §2.1, A0-3;
also implied by the pencil), l1 (§2.3, R4), l2 (§2.4, ENCODING §9), p0 and pencil (§2.2). Always on in the base CNF
(ENCODING §5-§6, gen_cube.py): line counters 1 ≤ |ℓ ∩ S| ≤ 4, y_ℓ ⇔ |ℓ ∩ S| = 4, the units of the normal form, exactly k
4-secants through P0, v4 ≤ k at every other S-point (k = max), |S| = 26, exactly 48 four-secants. Hence the sub-case
uses only A0 and the normal form: **no level-2 certificate, no Lemma T (any TMAX), no BB86.**
New options of gen826.py (not in run.sh): `--two z` (S on the 2-secant through P0 is P0 and (1,b,z)), `--sec4cube m[:j]`
(every 4-secant carries ≤ m outside points with v4 ≥ j, default j = 4: Lemma T form), `--outcnt "j:lo-hi;..."`
(lo ≤ #(outside, v4 = j) ≤ hi). Tests: `test826.py` (copy of ../c724_t39/test724.py): gen826 without the three new
options is clause-for-clause identical to ../c724_t39/gen724.py on a 7-24 item with the c724_t39 run.sh options and on
two 8-26 items (one with exactly the run.sh options); on Klein's 21-set of PG(2,11) and the five PG(2,7) sets, 18
random normalisations satisfy the CNF with the set's exact parameters (all old options plus sec4cube = exact maximum
with j = the largest outside v4, outcnt = exact counts for every j, and --two on the 7 normalisations whose P0 has a
single 2-secant) and every tightened parameter (sec4cube − 1, each outcnt ± 1, every wrong z of --two) rejects the image.
All pass (116 s). The 8-26-48 constants themselves cannot be tested on a real set (none is known); they come from §1.

## 4. Reproduce
    python3 compute/c826_t48/facts826.py compute/c826_t48/cert_8_26_48_noT.json      # < 1 s
    python3 compute/c826_t48/split826.py; python3 compute/c826_t48/pencilreps826.py --orbits 6 4 1 0
    python3 compute/c826_t48/pencilreps826.py --test; python3 compute/c826_t48/test826.py      # ~2 min
    bash compute/c826_t48/run.sh 0 1            # with TOOLS (kissat, drat-trim) and todo.txt; see DISPATCH.md
Level 2 (optional, ~2 s each; scratch venv with numpy/scipy as in compute/l2box2526/README.md):
`OUT=certs TMAX=99 python3 compute/l2box2526/item.py 8-26-48` (and TMAX=4, 3).

## 5. Measurements (this machine, 4 cores shared with another session's two kissat jobs; 1 core per item, nice 10;
kissat 4.0.4, cadical 3.1.0, drat-trim; times in s)
**Option choice** (scratch script with the run.sh generator line plus/minus options; kissat with proof output, two runs
in parallel; items r1 = (rep 1, t 3, Z {1,2,3}), r6 = (6, 2, {4,8,11}), r10 = (10, 4, {10,11,12})):

| options besides --t4 48 --l1 --l2 --p0 --pencil | r1 solve | r6 | r10 | drat-trim |
|---|---|---|---|---|
| --t3 0 --p0type 5,1,0 | 46 | | | |
| + --v4min 6 (**run.sh**) | 44 | 44 | 55 | (calibration below) |
| + --v4min 6 --tan 1 | 47 | | | |
| + --v4min 6 --def 16 --n5max 8 --tan 1 (all A0) | 52, 65 | 54 | 65 | 46 / 60 / 58 |
| all A0 + --outv4 1 (B1) | 43, 45, 44 | 48 | 51 | 42 / 59 / 56 |
| all A0 + --outv4 1 --out3 143-152 --outcnt "1:0-3;2:3-14;4:16-23" (B) | 73 | | | |
| all A0 + --outv4 1 --sec4cube 4 (T, TMAX = 4) | 70 | | | |
| all A0 + --pcount | 163 | | | |
| all A0 + --outv4 1 --two z, z = 1..12 | 5.0-9.1 each, **84 in total** (unsplit: 45) | | | |

(The r6/r10 "B1" runs also passed `--n5max 7`, which gen826 ignored because the earlier `--n5max 8` wins; so they are
all A0 + outv4 1.) The B and T constraints gain at most ~10 % and some make kissat slower, so run.sh keeps the A0 line.

**Calibration** (`CALIBRATION.tsv`; exactly run.sh through a copy with scratch paths, SC = CC = 1800 s):
- spread sample, 26 items (all 10 reps, all 3 t, 24 of the 30 (rep, t) groups, 26 different Z, including idx 0 and
  6599): **26/26 `s UNSATISFIABLE` + `s VERIFIED`**; solve 37-66 (mean 49.3), check 38-65 (mean 51.5); 2,625 s wall for
  the 26 items one after another = 101 s per item including generation.
- screening for hard items: 40 further random items, kissat solve only (`-n`, no proof, **not checked**;
  `screen_solve_only.tsv`): all `s UNSATISFIABLE`, 34.6-65.3 s, mean 48.7. The 4 slowest (idx 3614, 2637, 5225, 124)
  through run.sh: **4/4 UNSAT + VERIFIED**, solve 58-68, check 58-66, max total 134 s.
- together: **30 distinct items UNSAT + drat-trim VERIFIED** (kissat; solve mean 51.3, check mean 53.0, max total 134;
  all 10 reps, all 3 t, 25 (rep, t) groups). SOLVER=cadical on items 0 and 4417: 57 + 39 and 58 + 44, VERIFIED.
  No item came near the 1,800 s limits; the spread is narrow (max / mean ≈ 1.3 for solve + check).

## 6. Projection for GitHub Actions (extrapolation, not a bound)
Local mean 104 s per item (solve + check). Actions/local ratio of the c724 runs: 1.45 (c724_t40, run 47438316447) and
1.58 (c724_t39 calibration run 47541192060: 32.1 s vs 20.3 s), so ≈ 150-165 s per item on a runner at PAR = 4.
6,600 items × 150-165 s ≈ **275-300 runner core-hours ≈ 70-76 job-hours** (4 items at a time per 4-vCPU job), far
below the ~2,000 job-hour threshold; no stronger split is needed (the `--two z` split would multiply the items by 12 and
the total work by ≈ 1.9, §5).
Plan (DISPATCH.md): calibration chunks = 2 with todo.txt = `0-219 4620-4839` (440 items, ≈ 2.3-2.5 h per job); then
todo.txt = `220-4619 4840-6599` (6,160 items), chunks = 20 (308 items per job, ≈ 3.2-3.5 h at PAR = 4; BUDGET = 17,000 s
leaves room for a 2x slowdown), one wave of 20 concurrent jobs ≈ 3.5-4 h wall. Acceptance: `accept826.py` on all ITEM
lines (6,600 distinct indices, each with the (rep, t, Z) of run.sh, `s UNSATISFIABLE` and `s VERIFIED`).

## 7. Result (2026-12-06)
Actions run 47610916472 (commit 59ec354, chunks = 24, todo.txt `0-6599`): 24/24 jobs, every `summary chunk` line
`275 unsat-verified, 0 not started, 0 models, of 275`. All 6,600 items `s UNSATISFIABLE` + drat-trim `s VERIFIED`;
solve 31-122 s (mean 65.0), check mean 65.7 s, about 1 h 50 per job.
`python3 compute/c826_t48/accept826.py results/q13_826_t48/items_done.txt` -> `items 6600/6600, missing 0, bad 0`,
ACCEPTED (`results/q13_826_t48/acceptance.txt`; chunk summaries `results/q13_826_t48/summaries_run_47610916472.txt`).
With the split argument of §1-§3: **8-26 t4 = 48 is excluded.** Side constraints: tier A0 only (no level-2
certificate, no Lemma T, no BB86). Reviewers: agents (programs), no human referee.

