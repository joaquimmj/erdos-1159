# part E2: close case 6-27 of PG(2,13) (t4 = 39 by DRAT, t4 = 40 by finer cubes)

## 0. Status (2026-12-04, third session)
- t4 = 39: **ready for dispatch**: `compute/e627t39/` (3,346 cubes of section 3.6, CaDiCaL + DRAT + drat-trim, one
  RESULT line per cube; 10 chunks x 4 workers, about 30 min). Section 9. The earlier blocker (drat-trim > 1,700 s on
  kissat proofs, e.g. cube (70,0)) is gone with CaDiCaL: cube (70,0) solves in 0.4 s, proof 0.3 MB, drat-trim 1 s.
  Local sample of 12 cubes spread over all i: all UNSAT, all `s VERIFIED`. Not a closed result until the run is back.
- t4 = 40: **[open]**, section 10 (measurements and cost estimates; no compute experiment worth dispatching yet).
- Lemma P / Lemma Delta (results/counting/polynomial) give nothing for s = 27: Delta applies only for w = 3, 4
  (e = 11, 10; w = 2 needs e = 12 > p - 2), and there beta_w = t3 + 2t4 + (w-1)(w-2) - w(s-p-2) - e(e-1) is negative:
  beta_3 = -27 / -28, beta_4 = -15 / -16 for t4 = 39 / 40, so Delta is vacuous; Lemma P is implied by (E0) for s >= 26.
  (Consistent with verify_o_p13.txt, which keeps t4 in {39, 40} for 6-27.)

Status labels: **[proved]** written derivation (+ exact script check), **[tested]** soundness test passed,
**[solver]** SAT verdict with drat-trim, **[open]**. Nothing here is committed or pushed; no Actions dispatched.
Builds on `../E/NOTE.md` (sections 2, 5, 6 there). Tools: cadical, kissat, drat-trim from the shared tools dir.

## 1. Affine model of 6-27, t4 = 39 (recap of ../E/NOTE.md 2 and 5.1, plus profiles)
t = (105,0,39,39) forces one S-point P0 of type (1,0,13,0) and 26 of type (4,0,4,6) (E 2.2). Put the tangent L0 at
P0 at infinity, P0 = vertical direction; A = S minus P0, |A| = 26, affine point (a,b) = projective (1,a,b).
Every constraint below holds for A (derivations):
- (C1) every column x = a has exactly 2 points of A (it is a 3-secant through P0);
- (C2) every non-vertical line meets A in 1, 3 or 4 points (t2 = 0, cap 4, blocking);
- (C3) slope profile: each slope class has exactly 3 lines of size 4 and 2 of size 3 (so 8 of size 1). Reason: the
  point at infinity of slope m is not in S and not P0, so it has type (9,0,2,3) (all 13 points of L0 minus P0 are
  w-points, E 2.5: sum_{Q in L0} v4(Q) = 39 = 13 + 2 #w); its 4-secants/3-secants are lines of slope m (L0 is a tangent);
- (C4) A-point profile: among the 13 non-vertical lines through P in A: 6 of size 4, 3 of size 3 (type (4,0,4,6) minus
  the vertical 3-secant);
- (C5) affine point not in A: (#4-lines, #3-lines) among non-vertical lines = (1,4) (type u = (8,0,5,1)) or (3,1)
  (type w = (9,0,2,3)), again minus the vertical 3-secant.
Generator: `gentomo.py` (generic: columns, sizes, slope profiles, point profiles, cfg/units/forbid, powers, uline),
parameters `P13`. Cardinalities via the full-equivalence counter of `src/gen_cube.py` (copied, unchanged).

## 2. Soundness test of the generator + normalisation [tested]
`test_gentomo.py`: for the four PG(2,7) cap-4 test sets and Klein's 21-set of PG(2,11), random P0 in S with a tangent
L0, random frames: the affine set is normalised exactly as in section 3 (lex-min slope, orbit rep, units), all its
parameters (column sizes, sizes, per-slope profiles, point profiles) are read off and the CNF is built with them,
the cfg, the units and (p = 7) the lex forbids; CaDiCaL must accept the set as unit clauses. Negative control: two
slope-0 sizes swapped must be rejected.

## 3. Symmetry and cubes (exhaustiveness)
G = {(a,b) -> (alpha a + gamma, mu a + beta b + delta)} (alpha, beta != 0) fixes P0 and L0, maps columns to columns
and slope classes to slope classes, line sizes and point profiles are invariant, so G maps models to models.
3.1 Slope-0 config (sizes of y = c, c in GF(13)) up to c -> beta c + delta: (a,b) -> (a, beta b + delta) realises it.
    Configs with profile (C3): 12,870; orbits: 85 (`orbits.py`), reps R[0..84] = lex-min of each orbit.
3.2 Units: (a,b) -> (alpha a + gamma, b) fixes every line y = c; move two points of the first 4-line y = c4 of R[i]
    to x = 0 and x = 1. Cube i: cfg(0) = R[i], units (0,c4), (1,c4). The 85 cubes cover the case.
3.3 Lex (optional): all slope configs are carried along by G with their orbits unchanged (shear (a,b)->(a,b-m a)
    sends slope m to slope 0 with the same size vector). Choose slope 0 with minimal orbit index first; then in cube i
    no slope 1..12 has a config in an orbit < i. `--lex` adds those forbids.
3.4 Depth 2 (`--c1 j`, instead of 3.2): (a,b) -> (a + gamma, b) fixes slope-0 lines and translates slope-1 intercepts;
    slope-1 config = translation-class rep with P_1 equal to P_1(R[i]) (section 4: P_1 is constant in m and invariant
    under translation). 76 classes per i (6,460 cubes).

3.5 Depth 3 (`mk39.py --c2`): slope-2 config with P_1 = P_1(0) and P_2(2) = 2 P_2(1) - P_2(0) (P_2 affine in m).
3.6 **Double lex** (`mk39L.py`, `test_lex2.py` [tested]): key(v) = (orbit index of v, lex-min translate of v).
    Step 1 as 3.3 (slope with minimal orbit -> slope 0 by a shear, then R[i] by (beta, delta)). Step 2: among slopes
    m != 0 take one with minimal key; (a,b) -> (m a, b) sends it to slope 1 (slope 0 and every size vector unchanged;
    slope m' -> m'/m), then (a,b) -> (a + gamma, b) translates slope-1 intercepts to the lex-min translate (slope 0
    unchanged; keys unchanged). Hence cube (i, j): slope 0 = R[i], slope 1 = T1(i)[j] (translation-class reps with orbit
    >= i and P_1 = P_1(R[i]), sorted by key), slopes 1..12 have orbit >= i, slopes 2..12 have key >= key(slope 1).
    Cubes: sum_i |T1(i)| = **3,346**. Test: on the PG(2,7) sets (random P0, tangent, frame), normalise2 is applied and
    the CNF with all forbids accepts the set (16/16).

## 4. Implied constraints
4.1 Power sums [proved, E 5.2; tested `test_powers.py`]: P_k(m) = sum_c n_m(c) c^k (mod 13) has degree <= k-1 in m,
    1 <= k <= 11. Encoded as: one-hot prefix sums of P_k(m) from the size indicators, and the k-th cyclic difference
    sum_j (-1)^(k-j) C(k,j) P_k(m+j) = 0 for every m (the kernel of (shift - 1)^k on functions GF(13) -> GF(13) is
    exactly the polynomials of degree <= k-1: both have dimension k). New variables are functionally defined
    (forward implications + at-most-one), so the clauses are implied by (C1) and the point variables.
    Test: random 2-per-column (and 3-per-column) sets for p = 5, 7, 11, 13 are models; random sets with unequal
    columns (column constraints dropped) are rejected.
4.2 u-points per line [proved]: (E3) sum_{Q in l} v4(Q) = 39 + 13[l is a 4-secant]. Non-vertical l with i points of A:
    infinite point w (3), i A-points (6), 13-i outside affine points (1 or 3): 3 + 6i + 3(13-i) - 2u = 39 + 13[i=4],
    so u = 1, 6, 3 for i = 4, 3, 1; column: P0 (0) + 2*6 + 3*11 - 2u = 39, u = 3. Implied by (C1)-(C5) alone (t4 = 39
    is the sum of (C3)), so adding it cuts no model.

4.3 Selectors (`gentomo.add_sel`, `--sel`; tested `test_sel.py` 12/12 incl. negative control): s(m,v) <-> slope m has
    size vector v (13 binary clauses s -> E, one clause E... -> s); clause OR_{v allowed} s(m,v) (implied: the
    allowed list contains every vector with the slope profile (C3) that the cube's lex conditions allow); s(m,v) ->
    P_k(m) = P_k(v) (implied through the power chains). With selectors CDCL branches on whole slope configs, like the
    tomography search of NOTE_structure.md (tomo.py), and the power chains prune by unit propagation.
4.4 Order encoding of the key rank (`mk39i.py`, per-orbit CNF): g[m][t] <-> rank(slope m) >= t; tested in test_sel.py.

## 5. Runs (local, 1 core, nice 10)
| CNF | options | solver | time | verdict |
|---|---|---|---|---|
| c0 | cube 0 | cadical | 300 s | none |
| c0p | cube 0 --pow 11 | cadical | 600 s | none |
| d0_0, d0_0u | depth-2 cube (0,0) --pow 11 [--u] | cadical | 280 s each | none |
| d0_0u | same | kissat | 280 s | none |
| c84L | cube 84 --lex --pow 11 --u | kissat | 280 s | none |
| small7 | p=7 analogue (2 per column, sizes 1,3,4) | kissat | 9-12 s | UNSAT (scaling probe) |
| small11 | p=11 analogue | kissat | 280 s | none |
| e0 | depth-3 cube (0,0,0) --pow 11 --u | kissat | 79 s | UNSAT (no proof kept) |
| L0_0_0, L0_40_5, L20_10_3, L40_5_2 | double-lex depth-3, --pow 11 | kissat | 147/154/209/131 s | UNSAT (no proof kept) |
| S0_0 | double-lex depth-2 cube (0,0) --pow 11 --sel | kissat | 19 s | **UNSAT, drat-trim s VERIFIED (37 s)**, cnf ecf0c8c50bad977f |
| I0 | per-orbit CNF i=0 (mk39i.py) | kissat | > 20 min wall, proof > 5 GB | stopped (proof too large) |

## 6. Plan for t4 = 39: 3,346 selector cubes (i, j) [split proved exhaustive in 3.6]
`search39.py i j` (config-level search in the order the CNF propagates: slopes 2, 3, ... with predicted power sums)
needs 525 nodes and 1 'virtual' leaf (all 13 configs equal) for cube (0,0): the selector CNF is small for CDCL.
`run39.py i [jlo jhi]` builds each cube (mk39L i j --pow 11 --sel), runs kissat with binary DRAT + drat-trim
(`runk.sh`), appends to results39.txt. Workflow plan: `e627.yml` (85 jobs, one per i, 4 workers each).

## 8. Case 6-27, t4 = 40 (frame of ../E/NOTE.md 6.2)
8.1 Generator `gen40.py` (generic, new): A = S minus {X, Y}, rows = lines through Y (slope 0), columns = lines through X,
    slopes 1..12; S-size = A-size + 1 on rows/columns. Constraints: col0/row0 sets, row/column size multisets,
    sizes {1,3,4} on slopes 1..12 with per-slope profile in {(7,6,0), (8,3,2), (9,0,4)} (= type of the point at
    infinity: (n1, 1, n3, n4) with 2 n3 + 3 n4 = 12), full point types (v1,v2,v3,v4) over the 14 affine lines
    (A-points: from NOTE_structure.md 6.1; outside points: v2 = [a = 0] + [b = 0], v2 + 2 v3 + 3 v4 = 13), 28 four-secants among
    slopes 1..12, optional exact count of A-points with a given v4.
    Triangle: Z = (0,0) of type (3,2,3,6) or (2,2,6,4), other A-points (4,0,4,6) or (3,0,7,4), exactly one A-point
    with v4 = 4 (deficit sum 2, X and Y have v4 = 6, v4 = 5 needs odd v2). Path: U = (0,1), V = (1,0) of type
    (3,1,5,5), all other A-points (4,0,4,6).
8.2 Generalised power sums [proved]: P_k(m) = sum_c n_m(c) c^k = sum_A (b - m a)^k (m = 0: rows) is a polynomial in
    m of degree <= k whose m^k coefficient is (-1)^k Sigma_k, Sigma_k = sum_a ncol(a) a^k. So Q_k(m) = P_k(m) -
    (-m)^k Sigma_k has degree <= k-1, k = 1..12 (k = 12 is allowed here since Sigma_12 is explicit). Encoded with
    one-hot chains (Sigma_k from the column size indicators) and Delta^k Q_k = 0.
8.3 Selectors on rows, columns, slopes as in 4.3. Symmetry: triangle: (a,b) -> (alpha a, beta b) and transposition:
    column vector canonical under a -> alpha a (1,542 classes of the 18,480 vectors), rows canonical under
    b -> beta b and >= the column vector. Path: only transposition (U <-> V): rows >= columns (18,480 column cubes).
    `mk40.py tri|path j`. Test `test_gen40.py` [tested]: on the PG(2,7) test sets, 2-secants XY, random frames, all
    parameters read off, powers K = 6, selectors on everything, true column vector as cube: 8/8 accepted; negative
    controls (n4 + 1; true row vector removed from the row selectors) rejected.
8.4 Measurements: triangle column cube 0 (mk40.py tri 0, 422k vars, 6.0M clauses): kissat **no verdict in 900 s**.
    Config-level size (`search40.py tri 5`, fixed order slopes 1..12 under a (column, row) cube, predictions from
    8.2, forward checking): about 8.5e5 nodes per (column, row) cube, all branches die at depth 5-6 (no config-level
    leaf in 5 random cubes); the top of the tree (1,177 and 106,657 nodes at depths 2-3) is the same for every cube.
    Triangle has about 1,542 x 771 = 1.2e6 (column, row) cubes -> about 1e12 config nodes; path about 1.7e8 cubes.
    **[open]** Neither a DRAT proof nor a cheap enough split was found for t4 = 40.

## 9. t4 = 39: DRAT run ready (third session)
- Cause of the slow checks: kissat. Cube (70,0) (`runs39/q70_0.cnf`, 1.3M clauses): kissat 3.2 s, proof 22 MB,
  drat-trim > 1,700 s; **CaDiCaL 0.4 s, proof 0.3 MB, drat-trim 1.0 s `s VERIFIED`** (`m/times.txt`, `m/c.dt`).
- `compute/e627t39/`: `cube39.py CHUNK CHUNKS` builds cube n = (i, j) of section 3.6 exactly as `run39.py` / `mk39L.py
  i j --pow 11 --sel` (same builder, same selector lists), runs `cadical -q --no-binary cnf proof`, drat-trim on
  UNSAT, prints one line `RESULT 6-27 t4=39 cube n i= j= UNSAT cadical=..s drat-trim=..s [s VERIFIED]
  cnf_sha256= proof_sha256= proof_bytes=`, deletes the files. `run.sh` runs 4 workers per job; cube n goes to
  stream n mod (4 chunks). Dispatch: chunks = 10 (about 30 min per job). DISPATCH.md there.
- Local test (`m/sample39.log`, `WORKERS=1 run.sh 0 280`: cubes 0, 280, ..., 3080, i = 0..62): 12/12 UNSAT and
  `s VERIFIED`; CaDiCaL 0.4-34.5 s (cube 0 = (0,0) the slowest), drat-trim 0.7-16.4 s, build ~6-15 s. Largest
  CNF (i = 0): 4.19M clauses, 245k variables, 610 MB RSS for the Python build.
- What the run proves, if all 3,346 lines come back `s VERIFIED`: no set satisfies the CNF of any cube; with the
  exhaustiveness of the split (3.6, tested by test_lex2.py) and the soundness of every clause family (1, 4.1-4.3,
  tested), case 6-27 has no solution with t4 = 39. This is the DRAT counterpart of NOTE_structure.md section 5 (tomography search).
  It still rests on the forced structure of NOTE_structure.md 2.1-2.3 (`check_counts.py`) and on D's certificates for t4 in {39, 40}.

## 10. t4 = 40: measurements (third session) [open]
- Triangle column cube 0 (`mk40.py tri 0`, 6.0M clauses, build 16 s): **CaDiCaL no verdict in 1,000 s** (proof
  148 MB at the stop). Kissat: no verdict in 900 s (8.4).
- Depth 2, (column, row) cubes (`mk40r.py tri j --row r` = mk40.py with the row selectors cut to one row vector):
  (0, 5) and (0, 600): **CaDiCaL no verdict in 300 s each** (proofs ~100 MB). There are ~1.2e6 such cubes for the
  triangle, so this split is out of reach (> 1e8 core-s).
- Unification (not implemented, not tested): the path case can use the triangle's symmetry reduction. In the XY
  frame both cases have column 0 and row 0 of A-size 1 and the other columns/rows with A-sizes {0 x3, 2 x3, 3 x6};
  instead of fixing U = (0,1), V = (1,0) by the scalings, use the scalings to make the column vector canonical
  under a -> alpha a and the row vector canonical under b -> beta b (transposition: rows >= columns), leaving
  U = (0,u), V = (v,0) to the solver. Path then has 1,542 column cubes instead of 18,480; the config-level
  (tomography) problem of the two cases is literally the same (they differ only at the point level: (0,0) in A or not).
- Why t4 = 40 is much harder than t4 = 39: 39 has the uniform pencil of P0 (sum_A a^k = 0) and one rigid slope
  profile on all 13 directions, so fixing 2 slopes fixes P_1, P_2 everywhere and the group has order 13^3 12^2;
  in t4 = 40 the XY frame keeps only the scalings and transposition (order 288), the 12 slope directions have three
  possible profiles, and no frame (L_inf, vertical D) has column A-sizes constant off one column (the condition
  for sum_A a^k = 0 up to one term). By hand: 12 columns of A-size c and one of size x with 12c + x = 27 - w
  (w = |L_inf cap S|); D not in S: c = |l cap S| would need c = 1 (x >= 11) or 12 two-secants (t2 = 3); D in S:
  c = |l cap S| - 1 = 2 would need v3(D) >= 12 (all S-types here have v3 <= 7), c = 1 needs 12 two-secants. Lemma P / Delta are vacuous at s = 27 (section 0). Nothing dispatched for t4 = 40.
