# compute/t827_39: case 8-27 (k = 8, s = 27), t4 = 39 of PG(2,13), exhaustive tomography search

Dispatch: `compute.yml` with name = t827_39, chunks = 2..4, tools = no (gcc + python3 only). 20 items = 2 implementations
x SUB = 10 sub-splits (one vertical orbit each); item n goes to job n mod chunks; WORKERS items in parallel per job.
Measured locally (1 core per item): tomo14 4.5-5 min per item, tomo14b about 7 min per item (probe); about 2 core-hours
in total. Success criterion: 20 distinct items, all `rc=0 ... sols=0`; any SOL line is a 24-set A passing every
line-size test of the frame and must be examined (add the three points of l_inf and check with src/verify.py).
Collect: `grep -h '^RESULT' logs | awk '{print $5}' | sort -u | wc -l` (= 20), `grep -h '^RESULT' logs | grep -vc 'sols=0'` (= 0).

## Reduction (every step elementary; no level-2 catalogue, no Lemma P / Delta needed)
1. Spectrum. s = 27, t4 = 39 and the identities of ENCODING.md section 1 give t = (105, 0, 39, 39) (in_827.py asserts
   this is the only solution). So t2 = 0 and v2(P) = 0 for every point P.
2. Types (E0). S-points: v1 + v3 + v4 = 14, 2 v3 + 3 v4 = 26, v1 >= 1, v4 <= k = 8: (1,0,13,0), (2,0,10,2), (3,0,7,4),
   (4,0,4,6), (5,0,1,8). Outside points: v1 + v3 + v4 = 14, v1 + 3 v3 + 4 v4 = 27, i.e. 2 v3 + 3 v4 = 13:
   (8,0,5,1), (9,0,2,3). (in_827.py derives both lists from (E0) and asserts them.)
3. Case k = 8 means some P0 in S lies on 8 four-secants; the only such type is (5,0,1,8), so P0 lies on exactly one
   3-secant l, with S cap l = {P0, Q1, Q2}; the other 11 points of l are outside S.
4. (E3) on l: sum_{Q in l} (v1, v2, v3, v4)(Q) = (t1, t2, t3 + 13, t4) = (105, 0, 52, 39). Every point of l has v3 >= 1.
   The type multisets of (P0; Q1, Q2; 11 outside points) with these sums: 15 (in_827.py, asserted; equal to the list
   from linems.py NOCAP=1, which uses the type list of compute/l2cat/l2bb.setup instead).
5. Frame. A collineation maps l to the line at infinity, P0 to the vertical direction (0:1:0), Q1 to slope 0 (1:0:0),
   Q2 to slope 1 (1:1:0) (the stabiliser of l induces PGL(2,13) on l, which is 3-transitive). A = S minus l, |A| = 24,
   all affine. For a point Q of l of type v, the 13 lines through Q other than l meet A in |m cap S| - [Q in S] points:
   the size multiset is v minus one 3-line, shifted down by one if Q is in S. Vertical (P0): {0^5, 3^8}. Slopes 0, 1:
   one of the S-types of step 2. Slopes 2..12: (8,0,5,1) -> {1^8, 3^4, 4}, (9,0,2,3) -> {1^9, 3, 4^3}. The 14 types
   form one of the 15 multisets of step 4 (tag rule).
6. Normalisation. (a,b) -> (beta a + gamma, beta b + delta) fixes every point of l_inf and maps intercepts c of
   direction (1:m:0) to beta c + delta - m gamma and vertical intercepts to beta c + gamma. Choose (beta, gamma) so that
   the vertical size vector is the lex-min of its orbit under c -> beta c + gamma (10 orbit representatives), then
   delta so that the slope-2 vector is the lex-min of its 13 translates.
7. Lemma (power sums). F_k(x, y) = sum_{(a,b) in A} (x b + y a)^k is a binary form of degree k; for the direction with
   representative z = (1, -m) (lines b - m a = c) or z = (0, 1) (lines a = c), sum_c n_z(c) c^k = F_k(z). A nonzero
   binary form of degree k <= 12 has at most k projective zeros, so F_k is fixed by its values at any k + 1 of the 14
   directions. (This is the lemma of compute/e640d/DISPATCH.md 5 with the vertical treated like any other direction.)
8. Search: choose the 14 size vectors (arrangements of the allowed multisets) direction by direction; a vector must
   match F_1..F_{d-1} predicted from the d directions already chosen. At a leaf A is rebuilt (an affine point lies on one
   line of each of the 14 directions; the sizes sum to |A| + 13 if it is in A, to |A| otherwise; anything else is
   rejected) and every line size is checked. sols = 0 for every item means: no 24-set A as in step 5, so no cap-4
   blocking set of PG(2,13) in case 8-27 has t4 = 39.
Dependencies: only ENCODING.md section 1, (E0), (E3) (proved in compute/e627t39/NOTE_structure.md 1 and checked
there on real sets), and the correctness of tomo14.c / tomo14b.c (tests below).

## Implementations
- tomo14.c: dynamic order (open direction with the fewest matching candidates), projective Lagrange prediction,
  forward check (every open direction keeps a candidate), tag multiset pruned on prefixes.
- tomo14b.c: written separately: static order (n1, n2, then by list size), the form's coefficients solved by
  Gauss-Jordan mod p, candidates from position bitmasks, bucket on (moment 1, moment 2), tag rule only at the leaf.

## Tests (after `gcc -O2 -o tomo14 tomo14.c; gcc -O2 -o tomo14b tomo14b.c` here)
- `python3 tests/test_tomo14.py` (and `BIN=$PWD/tomo14b ...`): 25 random AG(2,5) instances (random profile lists per
  direction, tag rules, normalisations) against brute force over all N-subsets: identical solution sets;
  real cap-4 sets (the 4 PG(2,7) sets of results/test_sets/, Klein's PG(2,11) set) in random frames l_inf = an i-secant
  (i = 1..4), S-points of l at vertical / slope 0 / slope 1, all types with v_i >= 1 allowed per direction:
  the normalised image of the set is found. Local: tomo14 brute 25/25, real 57/57; tomo14b brute 25/25,
  real 3-secant frames (LINES=3, the frame used here) 15/15; LINES=2,4 partly (9/9 before stopped: slow when the
  instance has many solutions, no tag pruning).
- `python3 tests/test_chunks.py`: the sub-split is a partition for both binaries (24/24).

## Local result (2026-12-05, 2 cores, nice)
- tomo14: chunks 0/2 and 1/2 (all 10 vertical orbits): `leaves 0 sols 0` both (local_logs/827_39N_c*.out); nodes per
  depth (chunk 0) 1 5 3575 2556125 118412231 299093190 83365 2 0 ...; about 4.5 min per orbit.
- tomo14b: subs 0..9 of 10: all `rc=0 leaves 0 sols 0` (local_logs/tomo14b_results.txt), 390-500 s each.
- Input sha256 1f10cf9680c89aa0... (in_827.txt; equal to the independent linems.py NOCAP=1 FIXV=5018 output).
So no 24-set A exists in the frame, and case 8-27 has no cap-4 blocking set with t4 = 39 (given the reduction above).
