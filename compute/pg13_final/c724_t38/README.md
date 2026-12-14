# compute/pg13_final/c724_t38: case 7-24 with t4 = 38, machine-checked (weak point W3)

Spectrum t = (115, 21, 9, 38), p = 13, s = 24. Until now (paper, proof of Prop. A724): a T = 3 tree with 2,820
level-1 vectors, 2,819 certified at level 2, and one survivor excluded only in the text by Lemma P(P1)
(Blokhuis-Brouwer) or by the root bound (RB) with T = 2. That certificate file was not archived.

## Result

**t4 = 38 is excluded at level one by the root bound (RB) with T = 2 (Lemma l2T(a), i.e. Prop. tmax(a)) and the
equations (E2). No tree, no level two, no Lemma P, no k are needed.** Short proof (`c724_t38_snippet.tex`):
f(P) = v1(v1 - 1 - 2 v2 - 5 v3) sums to t1(t1-1) - 2 t1 t2 - 5 t1 t3 = 3,105; f <= 0 on every S-type, and on outside
types f > 0 only for the triple type (10,1,0,3), where f = 70. So 70 x_tr >= 3,105, x_tr >= 45 > 42 = 2 t2.

| what | file | sha256 | checked by | output |
|---|---|---|---|---|
| level-1 Farkas certificate, integer multipliers (2, -2, -5) on rows C(v1,2), v1v2, v1v3 | `certs/T2int_p13_k7_s24_t38.json` | `71cc5e0676bfe1df9805244ba06057cc602135f6270422bfc8a42e883a27025b` | (1) `compute/lemmaT25/verify_l2bbTg.py`, TMAX=2 (repository verifier, unchanged); (2) `check_farkas_T2.py` (new, stdlib, exact, plain box, no propagation) | CASE IMPOSSIBLE (k,s,t4) = (7, 24, 38); FARKAS-OK, max_box w.x = 2940 < 3105 = y.b |
| same, as found by the generator `compute/lemmaT25/l2bbTg.py` (TMAX=2 T4BOX=1): tree = one Farkas leaf | `certs/T2_p13_k7_s24_t38.json` | `e5c609e18f839b9d8addc353064d5aa0b584cad85ec8e08ad3fbdf34bceca82d` | both checkers above | `verify_T2.out`, `check_farkas_T2.out` (953.03 < 1406.84) |
| numbers of the written proof, for every spectrum of s = 24 and every k | - | - | `check_handproof.py` | `check_handproof.out`: kills t4 = 38, 39, 40, 41 under T = 2 |
| second derivation: T = 3 + (P1) as S-type restriction v1 >= 3 (28 of 40 types), level 2 | `certs/BB_T3_p13_k7_s24_t38.json` | `88a5259e11ebb5d9242797e33f84001374f65f077994c880d6fc0abeb9ec72a9` | `verify_l2bbT4bb.py` (= `compute/c724_l2box/verify_l2bbT4.py` + the (P1) restriction; `diff` shows only it) | 47 nodes, 7 vectors, 7 level-2 certificates verified exactly, CASE IMPOSSIBLE |
| the old T = 3 tree, regenerated (same hash as logged in Table tab:A724) and now archived | `certs/T3_p13_k7_s24_t38.json.gz` (uncompressed 11,482,597 bytes) | uncompressed `2e0924568cdcf968a139e83efde98886876e92053660833a650a2c3f820252b9`; gz `04d8850d9f0562aa0d5c846e0427449b19848438b973f61838eac6225647c0cc` | `compute/c724_l2box/verify_l2bbT4.py`, TMAX=3 | `verify_T3.out` |
| the old survivor, re-derived from the definitions | - | - | `check_survivor.py` | `check_survivor.out`: 20 level-1 equations hold; 3 S-points with v1 < 3 (P1); 63 triple points > 42 |

Facts from the regenerated T = 3 tree: 81,823 nodes, 2,820 vectors, 2,819 certified + 1 survivor (exactly the vector
of `compute/c724_l2box/README.md`); the triple counts of the 2,820 vectors are 62 (488 vectors) and 63 (2,332), so
every one violates x_tr <= 2 t2 = 42 -- consistent with the level-one bound above. The 7 vectors of the (P1) tree are
among the 2,819 certified vectors of the T = 3 tree.

## What the new proof depends on

Equations (E2) (Lemma typevec) and Lemma l2T(a) with T = 2, i.e. Lemma triple + Prop. tmax(a) (1,711 DRAT-verified
frames; those DRAT proofs are not stored -- weak point W1, not addressed here). The old route used Lemma l2T with
T = 3, whose proof in the paper also goes through Prop. tmax(a), so the new route adds nothing to trust and drops the
2,819 level-2 certificates, Lemma P(P1) and the survivor. The (P1) route (second derivation) uses T = 3, which has a
second independent derivation (Remark tmaxb), plus Lemma P(P1).

## Side result (not needed for W3; for Remark rem:A724T2)

With TMAX=2 T4BOX=1 the generator gives, for 7-24 and every t4 in {31,...,40}, a certificate that
`verify_l2bbTg.py` (TMAX=2) accepts with CASE IMPOSSIBLE (`side/`, `side/verify_side_T2.out`): a root Farkas leaf for
t4 in {32,...,37,39}, a propagation-infeasible root for t4 = 40, an 11-node tree with 4 level-1 vectors (all level-2
certified) for t4 = 31. The stdlib checker `check_farkas_T2.py` (plain box, no propagation) accepts the files for
t4 = 35, 36, 37, 38 only; for the others the repository verifier's propagation step is needed. In particular t4 = 37
(today: 30,114 vectors, 10,393 s verification) and t4 = 39 (today: DRAT split, Prop. B739) have one-leaf certificates
under T = 2.

## Reproduce

`bash compute/pg13_final/c724_t38/run.sh` (seconds; FULL=1 adds the T = 3 tree, 1,035 s locally; REGEN=1 regenerates the
three certificates). Local run: one core, nice 19; generation 1 s (T = 2), 1 s (P1), 301 s (T = 3); numpy 2.5.3,
scipy 1.18.1, highspy. `work/` holds raw generator logs and scratch copies (not for the archive).
