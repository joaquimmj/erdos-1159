# q = 13, case 7-24, t4 = 39 only (k = 7, s = 24): facts, split, encoding, calibration (2026-12-05)

Scope: **only t4 = 39** of case 7-24 (36, 37, 38 see §6). Status: **closed 2026-12-05: all 18,480 items UNSAT + drat-trim `s VERIFIED` on Actions (runs 47541192060, 47559221123; `accept739.py`).** Original status: prepared, not dispatched. Split of
18,480 items; 20 sampled items (all 14 pencils, all six l1) closed locally with drat-trim `s VERIFIED` (§5). Modelled on `../c724_t40/NOTE724.md`.

## 1. Facts (exact; `facts739.py`)
`python3 facts739.py results/counting/l2T24/run_47508316774_tmax3.txt [p13_k7_s24_t39.json]` recomputes the type list
(stdlib, as verify_l2bbT.py), checks the SURVHASH 0118c51adde38652 of the 11 SURV lines and the level-1 equations of each
survivor, and asserts the facts below. The optional 2nd file is the certificate of the run (sha256 prefix
73558a2cd38ff920 = `cert=` of run 47508316774, VERIFIER-OK; not in the repo, 27 MB; a local regeneration had the same hash).
Spectrum: t = (t1,t2,t3,t4) = (114, 24, 6, 39), unique, so **t3 = 6** exactly. Tiers of justification:
- **A** = all 8,015 integer level-1 vectors (double counting + the exact tree check; no lemma):
  A1 some S-point has type (v1,v2,v3,v4) = (5,2,0,7); A2 ≥ 12 S-points with v4 = 7; A3 72 ≤ #(outside, v4 = 3) ≤ 78;
  A4 v4 ≥ 3 on S. (A point of type (6,0,1,7) need not exist at this tier.)
- **A+T** = A plus T4 (TMAX = 3, proved, `results/counting/lemmaT/README.md`): an outside point with v4 = 3 has type
  (10,1,0,3) (by (E0)), lies on exactly one 2-secant, and a 2-secant carries ≤ 3 of them, so #(outside, v4 = 3) ≤ 3 t2 = 72.
  With A3: **exactly 72**, hence **every 2-secant carries exactly 3** such points. The 120 vectors with this value all
  have **outside v4 ∈ {2, 3}** (so v4 ≥ 2 outside; 87 outside points with v4 = 2).
- **B** = the 11 level-2 survivors (A + TMAX = 3 in the compositions + 8,004 exactly verified level-2 certificates):
  B1 v4 ∈ {5, 7} on S: 18 points with v4 = 7, 6 with v4 = 5, **none with v4 = 6**; B2 exactly 12 S-points of type
  (5,2,0,7) and **exactly 6 of type (6,0,1,7)**; B3 = A+T facts. S-types (union): (1,8,0,5), (2,6,1,5), (3,4,2,5),
  (4,2,3,5), (5,0,4,5), (5,2,0,7), (6,0,1,7); outside types: (8,4,0,2), (9,2,1,2), (10,0,2,2), (10,1,0,3).
- **B+BB** = B plus Blokhuis–Brouwer 1986 (v1 ≥ 2q+1−s = 3 on S; = Lemma P (P1), used as `--tan 3` as in c724_t40):
  only survivor 1 remains, x* = S: (3,4,2,5)×6, (5,2,0,7)×12, (6,0,1,7)×6; outside: (8,4,0,2)×30, (9,2,1,2)×48,
  (10,0,2,2)×9, (10,1,0,3)×72. So every S-point has one of 3 types.
- Always: deficit Σ_{P∈S}(7 − v4(P)) = 7·24 − 4·39 = 12 ((E1)); with B1, #(v4 = 5) = 6.

## 2. Normal form and split
- P0: by B2 choose P0 of **type (6,0,1,7)** (v4 = 7 = k, so ENCODING.md §5 step 1 allows it): 7 four-secants, 6 tangents,
  1 three-secant, no 2-secant through P0. This choice uses tier B. (Type (5,2,0,7) would use only A1 but gives
  38 pencils and slower items: 50,160 items, item 55 = 19 + 15 s, ≈ 3.5× the cost; measured, §5.)
- Pencil (as ../c724_t40 §2, canonical frame with lexicographically minimal string): `pencilreps724.py 5 5 0 1` keeps
  **14 of 2,772** pencils (`reps.txt`). Checks: `--test` (reproduces c624_t36/reps.txt), and the new independent
  `--orbits 5 5 0 1`: the PGL(2,13)-orbits of the 14 reps are distinct and their normalised members are all 2,772 pencils.
- l1 ∈ {2,3,4,5,6,12} (ENCODING §8; diag(1,1,1/t) fixes every line through P0, so the pencil is unchanged).
- Z = S ∩ L2 \ {P0}, all 220 3-subsets of {(1,1,z): z = 1..12} (§9).
Items: 14 × 6 × 220 = **18,480**; each split is a partition, so their disjunction is the whole t4 = 39 sub-case.

## 3. Encoding (`gen724.py`, copy of ../c724_t40/gen724.py; without the new options its clauses are identical, tested)
run.sh: `--t4 39 --t3 6 --v4min 5 --nov4 6 --outv4 2 --def 12 --n5max 6 --tan 3 --p0type 6,0,1 --out3 72-72`
+ `--l1 --l2 --p0 --pencil`. Justification: t3 (spectrum), v4min 5 and nov4 6 (B1), outv4 2 (A+T), def 12 ((E1)),
n5max 6 (B1; implied by def 12 + v4min 5), tan 3 (BB86), p0type (choice §2, implied by the pencil), out3 72-72 (A+T).
New options: `--nov4 j` (no S-point with v4 = j), `--outv4 b` for b ≥ 2 (via the point's 4-secant counter; b = 1 keeps
the old clause), `--sec2tri lo-hi` (every 2-secant carries lo..hi outside points with v4 ≥ 3; sound here with 3-3 by
A+T), `--stypes` (allowed S-types, encoded through (v3, v4); sound here with the 3 types of B+BB). The last two are
not in run.sh: on item 55 (P0 (5,2,0,7)) they made kissat slower (25 + 19 s against 19 + 15 s).
Tests: `test724.py` (Klein's 21-set of PG(2,11), the five PG(2,7) sets of results/): 18 random normalisations, the CNF
with the set's exact parameters (all old options plus nov4, outv4 = exact minimum (2 for q7 k6 s20), sec2tri = exact
range over 2-secants ((0,3), (3,5) for the q7 k6 sets), stypes = the set's S-types) accepts the image; each tightened
parameter (also nov4 + an occurring value, outv4 + 1, sec2tri narrowed, stypes minus one type) rejects it. All pass.
The 7-24-39 constants themselves cannot be tested on a real set (none is known); they come from §1.

## 4. Reproduce
    python3 compute/c724_t39/facts739.py results/counting/l2T24/run_47508316774_tmax3.txt [cert.json]
    python3 compute/c724_t39/pencilreps724.py --test; python3 compute/c724_t39/pencilreps724.py --orbits 5 5 0 1
    python3 compute/c724_t39/test724.py          # ~90 s
    bash compute/c724_t39/run.sh 0 1             # with TOOLS (kissat, drat-trim) and todo.txt; see DISPATCH.md

## 5. Measurements (this machine, 4 cores shared with other jobs, 1 core per item, nice 10; kissat 4.0.4, drat-trim)
P0 (6,0,1,7), exactly the run.sh options, through a copy of run.sh with scratch paths (`CALIBRATION.tsv`, CNF and proof
hashes): **20 of 20 items `s UNSATISFIABLE` + `s VERIFIED`**, covering all 14 pencils and all six l1: solve 10-15 s
(mean 12.1), check 6-11 s (mean 8.2), max 26 s; 19.7 s wall per item with generation (8 items in 157.7 s). cadical 3.1.0
on items 0, 9000: 12 + 5 s, 13 + 6 s (similar). No item came close to the 1,800 s limits.
Extrapolation (not a bound): 18,480 × 20 s ≈ **103 core-hours** locally; × 1.45 (Actions/local ratio of c724_t40, run
47438316447: 27 + 21 s against 18 + 15 s) ≈ 150 runner core-hours ≈ 37 job-hours at PAR = 4 (16 chunks of ~2.3 h).
P0 (5,2,0,7) (not used): item 55: 19 + 15 s; with --sec2tri 3-3 --stypes: 25 + 19 s; the whole (rep 1, l1 = 2) group
without Z split (with sec2tri/stypes): no verdict in 900 s (kissat). Same per-item cost as c724_t40, 50,160 items.

## 6. t4 = 36, 37, 38: the root bound T4BOX (`compute/c724_l2box/`)
The level-1 enumeration of compute/l2T24 does not know T4; the bound x_(10,1,0,3) ≤ 3 t2 (A+T above, valid in every
case 7-24 / 6-24 item since T4 holds for every 24-point cap-4 set) can be put on the root box. `compute/c724_l2box/l2bbT4.py`
(env T4BOX=1) and `compute/c724_l2box/verify_l2bbT4.py` are copies of compute/l2T24's l2bbT.py / verify_l2bbT.py with exactly that
addition (assertion p = 13, s = 24, TMAX = 3; the certificate records "t4box": 3 t2 and the verifier re-imposes it and
prints it). On 7-24-39: 120 vectors instead of 8,015 (exactly those with x = 72 of the old list), the same 11
survivors, 5 s instead of 483 s. Locally: 7-24-38: 2,820 vectors, 1 survivor (verified), which has S-points with
v1 ∈ {1,2} and so violates BB86; 7-24-37: 30,114 vectors, 0 survivors; 7-24-36: 13,800 vectors, 0 survivors (generator
results; the exact verification of 36/37 was still running locally when this was written). Details and the recommendation: compute/c724_l2box/README.md.

## 7. Review (2026-12-05, reviewer agents, programs; no human referee)
Four independent reviewer agents (facts, exhaustiveness of the split, CNF clauses, T4 root bound) re-derived the facts
with their own MILP/LP model (unique spectrum; 72 ≤ #outside v4 = 3 ≤ 78, LP minimum already 72; the 120 vectors and the
11 survivors reproduced independently), re-ran `pencilreps724.py` and `--orbits`, and checked every run.sh flag against
the fact it cites. No blocker or major finding. Minor points taken: facts739 now asserts uncertified entries = survivor
entries; the P0 choice (6,0,1,7) already follows from A+T (each of the 120 vectors has ≥ 2 such S-points), so only
`--v4min 5` and `--nov4 6` need tier B.
