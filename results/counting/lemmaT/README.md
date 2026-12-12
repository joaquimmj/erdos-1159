# Lemma T (cube directions) and two level-2 exclusions at q = 13, s = 24

**Lemma T** (proof in the docstring of `lemmaT.py`). S ⊂ PG(2,p), l a line, A = S \ l with |A| = p + 3f, f ≥ 1,
3f ≤ p − 2. With π_k(Y) = (1/3) Σ_A (b − aY)^k and e_j from Newton's identities, H(X,Y) = X^f − e_1 X^{f−1} + …
has total degree ≤ f. At every direction R_m ∉ S whose other lines all meet A in 1 or 4 points (a cube direction),
H(X,m) = Π (X − d) over the intercepts d of its f four-lines. Hence every affine point lies on at most f such
four-lines, or on one in every direction (a centre; at most f centres). No minimality or cap-4 hypothesis is used.
Checks: `python3 lemmaT.py ../../q11_cap4.txt 11` (Klein's set), `lemmaT.py --random ...`, `test_hroot.py`,
`test_rho4poly.py`, `test_gen6.py`. An independent reader re-derived the proof and found no gap.

**Corollary** (s = 24 at q = 13, cases 6-24 and 7-24): call an outside point of type (10,1,0,3) a triple point; it lies
on one 2-secant l, and on l (|A| = 22, f = 3) the triple points are exactly the cube directions. Then every 2-secant
carries at most 6 triple points; with exactly 6 there are three centres in S and further rigid structure.

**Conditional exclusions** (level 2 of `compute/l2cat` with the extra filter "at most TMAX triple points on a
2-secant", `l2bbT.py`; exact verifier `verify_l2bbT.py`, stdlib Fractions, `TMAX` from the environment):
- `TMAX=5`: case 7-24 with t4 = 33 is impossible (`certs/l2_7_33_T5.json.gz`, 1,566/1,566 certificates);
- `TMAX=4`: case 6-24 with t4 = 35 is impossible (`certs/l2_6_35_T4.json.gz`, 201/201).
Both were re-verified by an independent reader with their own level-2 code.

**TMAX = 4 is proved** (`n6_n5/README.md`, programs in `compute/n6tomo/` and `compute/n5h/`): no 2-secant of a
24-point cap-4 set carries 6 triple points (T6: 4,092 tomography frames, all UNSAT with drat-trim s VERIFIED, plus a
second exact search) or 5 (T5: 69,375 candidates, 69,303 DRAT-verified UNSAT, the 72 others all images of one set
A* that cannot be completed; two independent enumerations agree). Each of T6, T5 and the use of the certificates was
checked by an independent adversarial reader with their own code. Hence **case 6-24 with t4 = 35 and case 7-24 with
t4 = 33 are excluded** (no lemma P/Δ is used; Lemma T is proved by hand).
Usage: `gunzip -c certs/l2_6_35_T4.json.gz > c.json; TMAX=4 python3 verify_l2bbT.py c.json`.

**TMAX = 3 is proved** (T4, `compute/n4h`, `n4/`): no 2-secant of a 24-point cap-4 set carries 4 triple points. All
7,259 canonical candidates of the Lemma T frame with 4 triple slopes are UNSAT with drat-trim s VERIFIED
(`n4/drat_items.txt`; `check4.py` rebuilt every CNF hash); an independent C search over all 135,715 candidates
(`h4.c`, `n4/h4_*.txt`) finds no set. Tests: `test4.py ../../results/q11_cap4.txt 11 4`, `test_enum4.py cand4.txt 100
canon4.txt`. Reviewed by three independent readers with their own code. Consequence: **case 6-24 with t4 = 36 is
impossible** (it needs at least 60 triple points, but t2 = 15 gives at most 45; the level-2 verifier with TMAX = 3 also
certifies it, 597/597), so case 6-24 is closed.

**6-24 with t4 = 36, the derivation** (paper, corollary in the subsection on cube directions). t = (117,15,15,36) is forced;
sum over S of v4 = 4 t4 = 144 = 6 * 24 and v4 <= k = 6 give v4 = 6 at every point of S. By (E1), (E2):
sum over outside points of v4 = 14 * 36 - 144 = 360 and of C(v4,2) = C(36,2) - 24 C(6,2) = 270. An outside point has
v4 <= 3 (3 v4 + 14 <= 24); with y_j = #outside points with v4 = j: y2 + 3 y3 = 270, y1 + 2 y2 + 3 y3 = 360, so
y1 = 3 y3 - 180 >= 0 and y3 >= 60. An outside point with v4 = 3 has type (10,1,0,3) (v2 + 2 v3 = 1), lies on exactly
one 2-secant, and every 2-secant carries at most TMAX = 3 of them: y3 <= 3 t2 = 45. Contradiction.
The TMAX = 3 certificate (597/597) is archived since 2026-12-10: `certs/l2_6_36_T3.json.gz`, generator and verifier
output `certs/out_6_36_T3.txt` (local re-run, lemma-free; sha256 of the uncompressed file a335ae558db8101c...).
Usage: `gunzip -c certs/l2_6_36_T3.json.gz > c.json; TMAX=3 python3 verify_l2bbT.py c.json`.

**TMAX = 2 is proved** for every line l with |S \ l| = 22 and |S| in {24, 25, 26} (T3, `compute/lemmaT25`, 1,711 frames
DRAT, Actions run 48210142728). Every certificate above was checked with a filter "at most TMAX triple points" for a
TMAX >= 2, so it stays valid under T3 alone; T4, T5, T6 are then an independent second route to TMAX <= 3 at s = 24.
