# compute/l2box2526: level 1/2 at s = 25, 26 with the Lemma T filter and a root bound (2026-12-05) -- prepared, NOT dispatched

Generalisation of `compute/c724_l2box` (s = 24, root bound (B4)) to the open items at s = 25 and s = 26 of q = 13:
6-25 t4 = 35..37, 7-25 t4 = 35..43, 7-26 t4 = 36..45, 8-26 t4 = 39..48 (`items.py`; 8-26 t4 = 36 is already excluded).

## Cube types and the three root bounds

Setting (as in `results/counting/lemmaT/lemmaT.py`): S a cap-4 blocking set of PG(2,13), |S| = s, l a line with
|S ∩ l| = i, A = S \ l with |A| = s − i = 13 + 3f. A point R ∈ l \ S is a *cube direction* of (S, l) if every line through
R other than l meets A in 1 or 4 points. **Lemma T statement used with a parameter TMAX:** for the frame with f = 3
(|A| = 22), every line l carries at most TMAX cube directions.

`cube_line(s)` (generator) and the block `CUBE = ...` (verifier, written separately) give, at p = 13, the unique line
size i with s − i = 22 and the cube type c = (10,0,0,3) + e_i (types are (v1,v2,v3,v4) of an outside point):

| s | i | cube type c | c_i = number of i-secants through such a point |
|---|---|---|---|
| 24 | 2 | (10,1,0,3) | 1 |
| 25 | 3 | (10,0,1,3) | 1 |
| 26 | 4 | (10,0,0,4) | 4 |

(The other line sizes give |A| − 13 ∈ {10, 8, 7} at s = 24 (i = 1, 3, 4), {11, 10, 8} at s = 25 (i = 1, 2, 4) and {12, 11, 10} at
s = 26 (i = 1, 2, 3): not multiples of 3, or 12 = 3·4 > p − 2 = 11. So the line size i in the table is the only Lemma T
frame; the filter and the bounds are used only for p = 13, s ∈ {24, 25, 26}, where f = 3; `cube_line` returns {} otherwise.)

**Claim 1.** Let R ∉ S be a point of type c and l any i-secant through R. Then R is a cube direction of (S, l).
*Proof.* A point of type c lies on 10 tangents, 3 four-secants and one more i-secant (counted in c). Removing l, the
other 13 lines through R are 10 tangents and 3 four-secants (s = 24: c = (10,1,0,3), l the unique 2-secant; s = 25:
c = (10,0,1,3), l the unique 3-secant; s = 26: c = (10,0,0,4), l one of the four 4-secants and the other three remain).
A line m ≠ l through R meets l only in R ∉ S, so |m ∩ A| = |m ∩ S| ∈ {1, 4}. □

**Claim 2 (root bound).** c_i · x_c ≤ TMAX · t_i, where x_c = number of outside points of type c, t_i = number of
i-secants. *Proof.* Count the pairs (R, l) with R of type c and l an i-secant through R. Each R gives exactly c_i pairs.
By Claim 1, every such R is a cube direction of (S, l), so each i-secant l occurs in at most TMAX pairs. □

Specialisations (all with floor, x_c is an integer):
- **(B4) s = 24:** x_(10,1,0,3) ≤ TMAX · t2 (exactly the bound of `compute/c724_l2box`).
- **(B5) s = 25:** x_(10,0,1,3) ≤ TMAX · t3 (each (10,0,1,3) point lies on exactly one 3-secant, on which it is a cube
  direction; each 3-secant has at most TMAX cube directions).
- **(B6) s = 26:** 4 · x_(10,0,0,4) ≤ TMAX · t4, i.e. x_(10,0,0,4) ≤ ⌊TMAX · t4 / 4⌋ (each (10,0,0,4) point is a cube
  direction on each of its four 4-secants).

**Filter (level 2).** By Claim 1, a line composition of type i (the multiset of point types on one i-secant) with more
than TMAX outside points of type c is impossible; `compositions()` (generator) and `comps()` (verifier) drop it. At s = 24
this is the old filter `i == 2 and #(10,1,0,3) > TMAX` of `l2bbT.py` / `verify_l2bbT.py`.

**Status of TMAX.** s = 24: TMAX = 3 is proved (Lemma T by hand + T4/T5/T6 computations, `results/counting/lemmaT/`).
s = 25, 26: the hand argument of Lemma T gives TMAX = 6 (workflow plan, not yet reviewed by hand; see
`results/q13_cap4_status.md`, last items); TMAX = 4 (transfer of T5) and TMAX = 3 (transfer of T4, `h4g`) are scratch
computations, **not in the repository and not reviewed**. Every s = 25, 26 result below with TMAX = 3 or 4 is therefore
**conditional on that TMAX**; the verifier prints `CONDITIONAL ON TMAX = n AT s = ...` and `item.py` reports
`IMPOSSIBLE-VERIFIED-IF-TMAXn` for such items.

## Files

- `l2bbC4.py`: copy of `compute/c724_l2box/l2bbT4.py` with `cube_line(s)` (filter for the cube type of s) and, with env
  `T4BOX=1`, the root bound of Claim 2 (hi of the cube type set to ⌊TMAX t_i / c_i⌋ before presolve). Certificate keys:
  s = 24: `t4box` = TMAX·t2 and nothing else new (byte-identical to l2bbT4.py, see Regression); s = 25, 26: `tmax`
  (always) and `cubebox` (with T4BOX=1). `diff ../c724_l2box/l2bbT4.py l2bbC4.py` shows only these changes.
- `verify_l2bbC4.py`: copy of `compute/c724_l2box/verify_l2bbT4.py`. It derives the cube type and c_i from (p, s) itself,
  takes TMAX from the file (`tmax`; at s = 24 `t4box / t2`; legacy s = 24 files without either: env TMAX), recomputes
  the bound ⌊TMAX t_i / c_i⌋ from t, asserts the recorded value equals it, and imposes its own value on the root box;
  the level-2 filter uses the same TMAX. If env TMAX is set, it must agree with the file. It prints the TMAX status line.
- `item.py`, `items.py`, `run.sh`, `todo.txt`: as in `compute/c724_l2box` (item.py: env TMAX (default 3), OUT (default
  out), certificate `OUT/p13_k{k}_s{s}_t{t4}_T{TMAX}.json`). Actions: `compute.yml` name = `l2box2526`, tools = no; run.sh
  restricts to `todo.txt` if present. Local: `TMAX=3 PY=... python3 item.py 7-25-43`.
- `measure.py`: level-1 size only (stops the generator when the level-1 count is printed, or after L1 seconds).

## Regression (s = 24, byte-identical)

Run 2026-12-05 locally (nice 10, scratch venv Python 3.13.18, numpy 2.5.5, scipy 1.18.1): `TMAX=3 T4BOX=1 P=13`
`l2bbT4.py` (old) and `l2bbC4.py` (new) on 7-24-39 (from `compute/c724_l2box/items.py`) and 7-24-40, and without
T4BOX (`TMAX=3` only, the l2T24 setting) on the same two items:

| item | setting | sha256 old = new |
|---|---|---|
| 7-24-39 | T4BOX=1 | 8d57d5cc93d56cfe... (120 level-1 vectors, 109 certified, 11 survivors) |
| 7-24-40 | T4BOX=1 | 7d33c2f38be0dce6... (0 level-1 vectors) |
| 7-24-39 | no box | 73558a2cd38ff920... (8,015 vectors, 8,004 certified, 11 survivors) |
| 7-24-40 | no box | 1da9f91ea020b0f2... (19 vectors, 19 certified; = the l2T24 certificate sha in the status file) |

All four pairs byte-identical. verify_l2bbC4.py and verify_l2bbT4.py agree on the three small files (7-24-39 box: 109
verified, 11 not certified; 7-24-40 box and no box: CASE IMPOSSIBLE). Negative checks: env TMAX=4 on a TMAX=3 file and
a legacy file without TMAX in file or env are rejected (AssertionError).

## Results (local, 1 core) and what is left

`results/counting/l2box2526/README.md`: level-1 sizes with TMAX = 3 and 4 (240 s cap) for all 32 items; level 2 +
verifier with TMAX = 3 for every item with < 20,000 level-1 vectors. **No item is excluded, even conditionally on
TMAX = 3**: 6-25-35/36/37, 7-25-35, 7-25-43, 7-26-36, 7-26-37, 8-26-47, 8-26-48 have verified survivors.
`todo.txt` lists the 23 items whose level 1 did not finish in 240 s (or has > 20,000 vectors: 7-26-38). They are not
worth an Actions run in this form: the root bound is inactive for them except at small t_i, and the lemma-free
catalogue (`results/counting/l2cat_q13`) already timed out on them at 3,000 s with 30,000-240,000 vectors listed; the
completed neighbours all have survivors. Dispatch (if wanted): `compute.yml` name = `l2box2526`, tools = no, env TMAX.

Note on TMAX at s = 25, 26: the scratch T4-transfer outputs (`h4g`, slices m3 = 2..11) report 0 cap-4 sets
(EXTENDABLE NL=2,3,4: 0) in every slice; this was not reviewed and is not in the repository.
