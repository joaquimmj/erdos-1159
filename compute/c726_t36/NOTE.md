# q = 13, case 7-26, t4 = 36 only (k = 7, s = 26): facts, split, encoding, calibration (2026-12-06)

Scope: **only t4 = 36** of case 7-26. Status: **prepared; calibration (922 items, chunks=2) done 2026-12-06 (Actions run 47623016251: 922/922 `s UNSATISFIABLE` + `s VERIFIED`, solve mean 38.2 s, check mean 58.5 s; `../../results/q13_726_t36/calibration_run_47623016251.txt`); full run not dispatched.** Split: 332,710 SAT items (frame D, §2);
25 sampled items (all three lam classes x all seven Z0 classes, plus 4 more) closed locally, every one `s UNSATISFIABLE`
+ drat-trim `s VERIFIED` (§5). Projected cost on Actions ≈ 2,000-2,300 job-hours (§6): at the edge of what the task
allows. Modelled on `../c724_t39/NOTE.md`. Reviewers so far: two skeptic agents (programs; 2026-12-06), not refuted, minor findings only (unused gen726
options, accept726.py rejects duplicate indices so calibration and full-run logs must be deduplicated); no human referee.

## 1. Facts (exact; `facts726.py`)
`python3 compute/c726_t36/facts726.py [--verify]` (stdlib; ~3 min; `--verify` re-runs `../l2box2526/verify_l2bbC4.py`
on the three certificate files in `l2/`). Certificates (from `../l2box2526/item.py`, T4BOX=1, P=13; lemma-free, i.e. no
Lemma P / Delta filters): `l2/p13_k7_s26_t36_T99.json` (TMAX = 99, so the Lemma T filter and the root bound (B6),
x <= 891 >= 157, are vacuous; sha256 prefix 5222c7f2cee148de; 39 level-1 vectors, 18 certified, **21 survivors**),
`..._T4.json` (409bf1f6e8cde610, **15** survivors) and `..._T3.json` (d6922cf726583bb3, **1** survivor; = the certificate
of results/counting/l2box2526). TMAX = 4 and TMAX = 3 are information only: **no fact used below depends on Lemma T.**
Spectrum: t = (t1, t2, t3, t4) = (110, 1, 36, 36), unique (checked). Tiers:
- **0** = spectrum + one hand step: t2 = 1, so every point lies on at most one 2-secant; with the type equations this
  leaves 8 S-types and 5 outside types (enumerated in the script): S: (1,1,12,0), (2,0,11,1), (2,1,9,2), (3,0,8,3),
  (3,1,6,4), (4,0,5,5), (4,1,3,6), (5,0,2,7); outside: **(8,0,6,0), (8,1,4,1), (9,0,3,2), (9,1,1,3), (10,0,0,4)**.
  Deficit sum_{P in S} (7 - v4(P)) = 7·26 - 4·36 = **38** ((E1), double counting).
- **A** = all integer level-1 vectors: the script recomputes them **independently** (exact Gaussian elimination over
  the 13 tier-0 types, bounded enumeration of the 5 free variables) and finds the same 39 vectors as the certificate.
  A3: every vector has **18..27 outside points of type (10,0,0,4)**, so such a point D exists (used by the frame, §2).
  (A1: 6..12 S-points with v4 = 7; A2: 29..33 outside points with v4 >= 3; not used.)
- **B0** = the 21 lemma-free level-2 survivors (exactly verified certificates for the other 18 vectors; no Lemma T,
  no Lemma P / Delta, no BB86): S-types only **(2,1,9,2), (3,0,8,3), (3,1,6,4), (4,0,5,5), (4,1,3,6), (5,0,2,7)**, hence
  **v4 >= 2 and v1 >= 2 on S**. (BB86 gives only v1 >= 2q+1-s = 1 here.)
- Information (not used): TMAX = 4 (T5 transfer, reviewed by agents) leaves 15 survivors without the type (2,1,9,2);
  TMAX = 3 (one exact program, not reviewed to the DRAT standard) leaves 1 survivor: S (3,1,6,4)×2, (4,0,5,5)×16,
  (5,0,2,7)×8; outside (8,0,6,0)×4, (8,1,4,1)×4, (9,0,3,2)×116, (9,1,1,3)×8, (10,0,0,4)×25. Both are subsets of the 21.

Side constraints in run.sh and the fact each one uses:

| option | meaning | tier |
|---|---|---|
| `--t4 36 --t3 36 --t2 1` | exactly 36 4-secants, 36 3-secants, one 2-secant | 0 (spectrum) |
| `--def 38` (with `--v4min 2`) | sum_{P in S} (7 - v4(P)) = 38 | 0 ((E1)); exact with v4 >= 2 (B0) |
| `--v4min 2` | v4 >= 2 on S | B0 |
| `--tan 2` | every S-point on >= 2 tangents | B0 |
| `--stypes` (6 types) | every S-point has one of the six B0 types | B0 |
| `--notypes` (5 types) | every outside point has one of the five tier-0 outside types | 0 |
| `--frame4 "lam;Zinf;Z0;Z1"` | normal form of §2 (D of type (10,0,0,4)) | A (A3) + §2 |
| (always, gen_cube) | 1 <= \|l cap S\| <= 4 for every line, \|S\| = 26, v4 <= 7 at every point | case definition |

## 2. Normal form and split (frame D; `leaves726.py`)
**Lemma D.** Let S be a set of case 7-26, t4 = 36. By A3 there is a point D not in S of type (10,0,0,4): D lies on
exactly four 4-secants and ten tangents (no 2- or 3-secant). Choose an ordered triple (M_inf, M_0, M_1) of distinct
4-secants through D (any; the fourth 4-secant M_f is called free). There is a collineation T with T(D) = (0,0,1),
T(M_inf) = {x = 0}, T(M_0) = {y = 0}, T(M_1) = {y = x}: PGL(3,13) is transitive on points, and the stabiliser of D acts on
the pencil at D as PGL(2,13), which is sharply 3-transitive. Then T(M_f) = {y = lam x}, lam in F13 \ {0, 1}, and
T(S) meets x = 0, y = 0, y = x in the points (0,1,z), z in Zinf; (1,0,z), z in Z0; (1,1,z), z in Z1 (three 4-subsets
of F13); every other line through (0,0,1) except y = lam x is a tangent. T(S) is again a set of case 7-26, t4 = 36.
Call c = (lam, Zinf, Z0, Z1) its configuration.
**Group.** G = {h ∘ sigma}: sigma = diag(M, 1), M in GL(2,13) permuting the directions (0,1), (1,0), (1,1) of the three
fixed lines (6 elements up to scalars; it fixes D and maps the free line to a line y = lam' x); h = (a,b,c):
(x,y,z) -> (x, y, ax + by + cz), c != 0 (the 2,028 perspectivities with centre D: Zinf -> b + c Zinf, Z0 -> a + c Z0,
Z1 -> a + b + c Z1, lines through D fixed). Every g in G maps a configuration of S to a configuration of g(S). |G| = 12,168.
**Leaves.** Key of c = (lam, Z0, Zinf, Z1) (sorted tuples); a leaf is a configuration that is lex-minimal in its G-orbit.
Every S has a configuration (Lemma D) and the lex-minimal element of its orbit is a leaf, the configuration of g(S)
for some g in G; so the disjunction of the leaf CNFs covers the whole sub-case (exhaustive). `leaves726.py --write`
enumerates them: lam in {2, 3, 4} (minima of the three cross-ratio classes {2,7,12}, {3,5,6,8,9,11}, {4,10}), Z0 in the 7
AGL(1,13)-classes of 4-subsets, Zinf minimal under its admissible translations, then the full lex-min test against
every sigma fixing lam and every h achieving the minimal Z0, Zinf (also returning |stabiliser|).
Result: **332,710 leaves** (lam = 2: 91,946; 3: 180,536; 4: 60,228), file `leaves726.txt.gz`
(decompressed sha256 prefix 7445351fdd85004a; one line 'lam Zinf Z0 Z1' per leaf; item idx = line number - 1).
Checks: (1) orbit-stabiliser count: sum over leaves of |G|/|Stab| = 4,020,784,625 = 11 · C(13,4)^3, the number of all
configurations (lam in 11 values) — every configuration lies in the orbit of exactly one leaf (leaves are pairwise
inequivalent since each is the minimum of its orbit). (2) `--test 40`: for random configurations and random g in G
realised as explicit 3x3 matrices on the 12 points (images read off the image points, not from the formulas),
canon(c) = canon(g c) by brute force over G, and canon(c) passes the leaf test.
**Not used:** symmetries outside G (e.g. the Klein four-group of the four 4-secants, other choices of D, the
2-secant); they would only shrink the list. The free line's points, the 2-secant and the ten tangents are left to
the solver.

## 3. Encoding (`gen726.py`, copy of ../c724_t39/gen724.py with new options; without them the clauses are identical)
New options (all gated; `test726.py` part 1 checks clause identity with ../c724_t39/gen724.py on two argument lists):
`--frame4 "lam;Zinf;Z0;Z1"` (§2: D = (0,0,1) not in S, y = 1 on the four lines, |l cap S| = 1 on the other ten lines
through D, units for all points of the three fixed lines; with frame4 the P0 units/pencil of the old frames are off and
v4 <= k is imposed at every point), `--t2 n` (exactly n 2-secants), `--cnt "S7:6-12;O4:21-27"` (count windows of
points in / outside S with v4 = j; experiments only), `--sec4cube m` (every 4-secant carries <= m outside points with
v4 >= 4; Lemma T form at s = 26; experiments only), `--frame3`, `--rows`, `--cols` (frame R of §5; experiments only),
and the frame-P options of the earlier attempt (`--frame2`, `--sec2pair`, `--l12any`, `--l1set`, `--l2set`, `--pen01`,
`--p0min`, `--notypes`, `--stypes` existed in gen724).
Tests (`test726.py`, 39 s, all pass): part 1 clause identity; part 2 frame P on four PG(2,7) sets (earlier attempt); part 3
**frame D** on q7_cap4_k6_s20 (the only test set with outside points of type (p-3,0,0,4): 3 such points): 6 random
normalisations (random D, random ordered triple, random perspectivity; T computed by linear algebra) satisfy the CNF
with --frame4 (lam, Zinf, Z0, Z1 read off the image) and the set's exact t2, t3, def, tan, stypes, notypes and exact
--cnt windows; every tightened parameter (lam, Zinf, Z0, Z1 changed by one element, t2 ± 1, three cnt windows shifted
up, three down) rejects it. The 7-26-36 constants themselves cannot be tested on a real set (none is known).

## 4. Reproduce
    python3 compute/c726_t36/facts726.py --verify
    python3 compute/c726_t36/leaves726.py --count; python3 compute/c726_t36/leaves726.py --test 40
    python3 compute/c726_t36/leaves726.py --write /tmp/l.gz   # must print sha256 7445351fdd85004a, 332710 leaves (~70 s)
    python3 compute/c726_t36/test726.py
    bash compute/c726_t36/run.sh 0 1      # with TOOLS (kissat, cadical, drat-trim) and todo.txt; see DISPATCH.md

## 5. Measurements (this machine, 4 cores shared, at most 2 used, nice 10, 1 core per item; kissat 4.0.4, cadical, drat-trim)
**Frame D (proposed).** Calibration through run.sh itself (WD/TODO in scratch), 25 leaves: idx 0, one random leaf
of each (lam, Z0) class (21 classes), 3 more random: **25/25 `s UNSATISFIABLE` + `s VERIFIED`** (`CALIBRATION.tsv`,
CNF and proof hashes): kissat solve 10-39 s (mean 27.1), drat-trim 12-54 s (mean 34.4), max 88 s per item; generation
0.6 s. SOLVER=cadical on the same 25 (PAR=1; same CNF hashes): also **25/25 UNSAT + VERIFIED**, solve 16-62 s (mean 37.2),
check 6-34 s (mean 18.8), max 96 s per item (about 9 % less in total than kissat; the runs had different PAR). Before that, 13 random (non-canonical) configurations: solve 14-47 s,
check 18-52 s. One configuration without Z1 (only two lines fixed): no verdict in 900 s, so Z1 stays in the split.
**Frame P (the earlier attempt in this directory, superseded).** P0 of type (5,0,2,7), the unique 2-secant as {z = 0},
canonical P0-pencils (1,208 reps) × the set S ∩ P0A: 4,748 items (its files pencilreps726.py, reps.txt, split726.py were
removed from this directory on 2026-12-06; they are not used).
Earlier scratch runs: items 0 and 38 no verdict at 1,862 s; a (4,4) item no verdict at 1,617 s. With S ∩ P0B fixed as
well (311,316 leaves) I measured: (3,3) leaf 560 + 585 s, (3,4) leaf 148 + 129 s, (4,4) leaf 92 + 80 s (kissat + drat-trim).
On the (4,4) leaf: B0 count windows 83 + 81; the exact TMAX = 3 survivor (3 S-types, exact counts) 91 + 93;
`--sec4cube 4` 109 + 112; `--p0min 2` 88 + 78; without t3/def/tan/v4min 81 + 77; cadical 80 + 44; kissat --unsat
100 + 89. Extrapolation from these three leaves: ≈ 15,900 core-hours locally (≈ 5,800 job-hours on Actions): not viable.
**Frame R** (A = (1,0,0), B = (0,1,0) on the 2-secant {z = 0}, sizes of all 26 other lines through A and B fixed;
`--frame3`): two random pattern pairs, no verdict in 600 s each. Not pursued.

## 6. Projection for GitHub Actions (extrapolation, not a bound)
Local per item: 27.1 + 34.4 + 0.6 ≈ 62 s (kissat). Actions/local ratio 1.45 (c724_t40) to 1.58 (c724_t39 calibration:
32.1 s vs 20.3 s): ≈ 90-98 s per item per runner core. 332,710 items ≈ 8,300-9,100 runner core-hours ≈
**2,100-2,300 job-hours at PAR = 4** (4 vCPU). With chunks = 500 (≈ 665 items per chunk, ≈ 4.2-4.5 h at PAR = 4,
BUDGET 17,000 s): 500 jobs, i.e. 25 waves of 20 concurrent jobs (≈ 5-6 days of continuous use at 20 jobs).
With SOLVER=cadical the local mean is ≈ 57 s per item, ≈ 1,900-2,100 job-hours. Either way the cost sits at the
~2,000 job-hour line; dispatch needs an explicit decision (DISPATCH.md: calibration run of 922 items first).
