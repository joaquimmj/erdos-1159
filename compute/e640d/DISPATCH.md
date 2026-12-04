# compute/e640d: case 6-27, t4 = 40 of PG(2,13), exhaustive config-level search in the D-frame

Dispatch: `compute.yml` with name = e640d, chunks = 4, tools = no (only gcc + python3). Each job runs WORKERS = 4 items
in parallel. 112 items = 7 F x 2 implementations x SUB = 8 sub-splits; item n goes to job n mod chunks.
Measured locally (`WORKERS=2 SUB=8 run.sh 0 1`, 1 core per item): tomod 95-98 s per item (5,491 s for its 56 items),
tomo2d 37-39 s per item (2,166 s); 2.1 core-hours in total, so chunks = 4 needs about 10 min per job.
Local result of that run: 112/112 items `rc=0 leaves=0 sols=0` (no configuration survives even the power-sum stage).

Output: one line per item
`RESULT 6-27 t4=40 item n F=f impl=tomod|tomo2d sub=j/8 rc=0 leaves=L sols=K nodes=[...] time=..s in_sha=..`
Success criterion: 112 distinct items, all `rc=0 ... sols=0`. Any `SOL` line is a set A passing every line-size test of
the frame and must be examined (add X = (1:0:0), Y = (1:1:0) and check with src/verify.py and the case parameters).
Collect: `grep -h '^RESULT' logs | awk '{print $5}' | sort -u | wc -l` (= 112) and `grep -h '^RESULT' logs | grep -vc 'sols=0'` (= 0).

## Reduction (written proof; every step is elementary)
Case 6-27 (k = 6, s = 27), t4 = 40, t = (104, 3, 36, 40); S-points have v4 <= 6 and sum_S v4 = 160, so 4 <= v4 <= 6.
1. S-types (v1,v2,v3,v4) with sum 14, v2 + 2v3 + 3v4 = 26, v1 >= 1, 4 <= v4 <= 6: v4 = 6: (4,0,4,6), (3,2,3,6),
   (2,4,2,6), (1,6,1,6); v4 = 5: (3,1,5,5), (2,3,4,5), (1,5,3,5); v4 = 4: (3,0,7,4), (2,2,6,4), (1,4,5,4).
   Deficit 6 - v4 sums to 2 over S; v2 odd forces v4 = 5 (deficit 1). The 2-secant graph (vertices S, three edges)
   has at most two odd-degree vertices, so it is a triangle or a 3-edge path (star, matching, P3 + K2 have >= 4).
   Path U-X-Y-V: U, V are (3,1,5,5), so X, Y have deficit 0 and v2 = 2: type (3,2,3,6). Triangle: at most one
   vertex has deficit 2, so two vertices X, Y are (3,2,3,6). In both cases every other 2-secant meets XY in X or Y.
   (Same as compute/e627t39/NOTE_structure.md 6.1; the four level-2 survivors of `l2bb.py 6 27 40` agree.)
2. The 12 points Q of XY other than X, Y are not in S and lie on exactly one 2-secant (XY), so v2(Q) = 1 and
   (v1 + v2 + v3 + v4 = 14, v1 + 2v2 + 3v3 + 4v4 = 27) 2v3 + 3v4 = 12: types (9,1,0,4), (8,1,3,2), (7,1,6,0).
   (E3) on XY: sum_{Q in XY} v4(Q) = t4 = 40, X and Y give 12, so the twelve v4(Q) in {0,2,4} sum to 28: at least two
   are 4. Let D be a point of XY of type (9,1,0,4).
3. Frame: XY = line at infinity, X = direction of slope 0, Y = slope 1, D = vertical (a projectivity maps any three
   distinct collinear points to (1:0:0), (1:1:0), (0:1:0)). A = S minus {X, Y}, |A| = 25, all affine.
   Columns (lines through D other than XY): A-size = S-size: 4 lines of size 4 (x in F, |F| = 4), 9 of size 1.
   Slope 0 / slope 1 (lines through X / Y other than XY): A-size = S-size - 1, multiset {0^3, 1, 2^3, 3^6}.
   Slopes 2..12 (direction Q of type (n1,1,n3,n4) above): A-size = S-size, multiset 1^n1 3^n3 4^n4,
   (n1,n3,n4) in {(9,0,4), (8,3,2), (7,6,0)}.
4. Normalisation: (a,b) -> (alpha a + gamma, alpha b + delta) fixes the slopes 0, 1 and the vertical and preserves all
   of 3. (alpha, gamma) maps F to one of the 7 orbit representatives of 4-subsets of GF(13) under x -> alpha x + gamma
   (in_d.py asserts the list), then delta (which shifts every intercept by delta) makes the slope-2 size vector the
   lex-min of its 13 translates.
5. Lemma (power sums; same proof as NOTE_split.md 8.2): with n_m(c) = |A cap {y = mx + c}|, P_k(m) = sum_c n_m(c) c^k
   = sum_{(a,b) in A} (b - m a)^k (mod 13) is a polynomial in m of degree <= k whose m^k coefficient is (-1)^k Sigma_k,
   Sigma_k = sum_x ncol(x) x^k; so Q_k(m) = P_k(m) - (-m)^k Sigma_k has degree <= k - 1, k = 1..12.
6. Search (tomod.c / tomo2d.c): choose the 13 size vectors of slopes 0..12 subject to 3-5; a node is cut only when some
   slope has no vector matching the values of P_1..P_d forced by the d slopes already chosen. At a leaf A is rebuilt
   (point (a,b) is in A iff ncol(a) + sum_m n_m(b - m a) = 25 + 13, every point must give 25 or 38) and every line
   size is checked. sols = 0 for all items means: no 25-set A with the column sizes and slope multisets of 3, so case
   6-27 has no set with t4 = 40.
Dependencies: the level-1 certificates leaving t4 in {39, 40} for 6-27 (results/counting), and t4 = 39 handled
separately (compute/e627t39, NOTE_structure.md section 5).

## Tests (tests/, after `gcc -O2 -o tomod tomod.c; gcc -O2 -o tomo2d tomo2d.c` in this directory)
- `python3 tests/test_tomod.py` and `BIN=tomo2d python3 tests/test_tomod.py`: 30 random AG(2,5) instances (random
  column sizes, mixed profile lists per slope, random s0) against brute force over all sets with those column sizes:
  identical solution sets; real cap-4 sets (4 PG(2,7) sets x 3 random frames, Klein's PG(2,11) set) in random frames
  are found (13 frames; results dir from env RESULTS, default ../../results). Both implementations give the same
  number of solutions on every instance. Last local run: brute 30/30, real 13/13 for each implementation.
- `python3 tests/test_chunks.py`: the sub-split is a partition (union over chunks = unsplit output, no repeats); 22/22.
