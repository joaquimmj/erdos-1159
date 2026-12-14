# Wave 53: direction-dependent partition-of-unity weights (D_min test)

Status: research memo, reviewed (crosscheck/review.md, an independent re-implementation that reproduces every value); NO SEPARATION: existence of direction-dependent weights ⇔ S blocks the affine lines (C plays no role), D_min is monotone under inclusion and frame-dependent, and tracks |S| only empirically (D ≈ 0.965 q(q+1)/|S| − 1.78, R² 0.93; not a function of |S|), and char 3 is not lower than primes. Corrections from the review applied (§6).

Verdict: **NO SEPARATION** under the pre-registered criterion.

Verdict line: D_min tracks the counting null q(q+1)/|S| empirically in every family (a genericity heuristic, not a function of |S|; see §6) (char 3, primes, random minimal blocking
sets). The char-3 (1..4)-sets at q = 27 have D_hom/q = 0.33 in the file frame and 0.48 in generic frames, against
0.15–0.62 at primes. D = 0 occurs only when all line loads are ≡ 1 mod p (Baer subplane, unital, a line), plus one
q = 9 local-search set. That is the known mod-p phenomenon, and the repo has already recorded it as blind beyond
C = 2.

## 0. Pre-registration (written before any computation)

Setting. S is a point set of PG(2,q), coordinates fixed by the witness file; the line z = 0 is the line at
infinity. Directions m ∈ F_q ∪ {∞} are the points (1:m:0) and (0:1:0). For each direction m and each affine line L
of direction m, the condition is

  Σ_{P ∈ S ∩ L} w(P, m) = 1,

where S ∩ L includes the point at infinity of L when it lies in S.

Main model (homogeneous). Each affine point P carries a binary form F_P(m0:m1) of degree D, evaluated at the fixed
representatives (1, m) and (0, 1). Equivalently: a polynomial f_P(m) of degree ≤ D at finite slopes, and its
m^D-coefficient at the vertical direction. A point at infinity (m') of S is used only in direction m', so it
carries one free scalar. D_hom(S) is the least D for which the linear system over F_q is solvable. Because the
codes are not nested in D (see §1), D_hom is found by scanning upward.

Secondary model (separate block, nested, monotone). This is the polynomial f_P of degree ≤ D at finite slopes,
plus a free value at the vertical direction. D_sep ≤ D_hom, and D_sep ≤ q − 1 for any blocking set.

Variants:
- V1: one global polynomial G(x, y, m) of total degree ≤ D for affine points at finite slopes, one G_v(x, y) of
  degree ≤ D at the vertical direction, and free scalars at the points at infinity.
- V2: main model, imposing only the lines with |S ∩ L| ≤ 2.
- V3: main model at q = 9, 27 with coefficients restricted to F_3.

Null model (counting). Generic behaviour is solvable once the unknowns cover the equations: about
|S|(D+1) ≳ q(q+1), so D_count := ⌈q(q+1)/|S|⌉ − 1 and D/q ≈ q/|S|. Under this null, D_min tracks q/|S|, not the
characteristic.

Criterion (fixed now):
- **SEPARATION** if D_min/q at primes grows or stays ≥ 1/2, while the char-3 (1..4)-sets have D_min/q → 0 or
  bounded D_min.
- **NO SEPARATION** if both families show the same behaviour, e.g. both follow the counting null D ≈ q(q+1)/|S|,
  or char-3 ratios are not smaller than the prime ratios at comparable q/|S|.
- **UNCLEAR** otherwise, e.g. mixed behaviour, or too few char-3 points (only q = 9, 27) to call a trend.

A NO-proof strategy based on this invariant would need D_min to be small (bounded, or o(q)) in char 3 and
large at primes. It must fail at q = 3^r.


## 1. Method (as run)

- Code: `scripts/ff.py` builds GF(p^h) by tables. The modulus convention is the one used by the wave-25 plane
  builder, so its witness files read directly. The wave-39 q = 9 files use modulus x²+2x+2, and that encoding is
  passed explicitly. `scripts/gelim.c` does Gauss–Jordan elimination over any table field (q ≤ 256).
  `scripts/weights.py` builds the systems and the D searches.
- Every reported "solvable" was re-checked by substituting the solution back (`matvec`, plain loops, independent
  of the C code).
- Cross-check (`scripts/crosscheck_sympy.py`, `out/crosscheck_sympy.txt`): sympy DomainMatrix ranks agree with
  the C code. Cases checked:
  - q11_cap4 at D = 4: rank A = 101, rank [A|b] = 102, unsolvable. At D = 5: 109 = 109, solvable.
  - PG9_c4 at D = 2 and 3, with the GF(9) system expanded to GF(3) (the GF(3) rank of A is twice the GF(9) rank):
    2·57 = 114 ≠ 115, unsolvable; 2·67 = 134 = 134, solvable.
- Non-monotonicity. The homogeneous codes are not nested in D. A form of degree D+1 < q that agrees with a
  degree-D form at all finite slopes must have value 0 at the vertical direction. So D_hom is scanned upward from
  D_sep; D_sep ≤ D_hom always holds. D_sep is monotone and found by bisection.
- Frame dependence. D_sep depends only on the flag (vertical point V, line at infinity). D_hom depends on the full
  frame. For each set, 3–4 random projectivities ("generic frames") were evaluated besides the file frame.
- Sets (`scripts/sets.py`):
  - char 3: q = 9: PG9_c4; three wave-39 local-search sets; three wave-48 additive sets (k = 1, 2, 3); the Baer
    subplane; the Hermitian unital. q = 27: PG27_c4, and four two-graph sets {y = ±ℓ(x)} ∪ {ideal point}, with ℓ
    F_3-linear, regenerated here.
  - primes: the OVERVIEW §4a best witnesses for p = 11..41, plus up to 3 wave-16 cap-5 sets per p (small, middle and
    large size).
  - q = 25: PG25_c5 and Baer(25).
  - controls: the line y = x with its ideal point; 2 random minimal blocking sets per q (random blocking set, then
    deletions in random order; C = 6..10).
- Not done: q = 81. The repo has no (1..4)-set at q = 81 (the additive ansatz gives 0 sets, wave 48), and Baer and
  unital sets there have cap 10. q = 49: the only witness is in Singer-index form, with no coordinates; not
  converted.
- Compute: about 10 CPU-minutes in total, 2 processes, nice 19.

## 2. Table (main model; full table with all columns in `out/table.md`, raw data in `out/*.jsonl`)

Column key:
- D_hom: file frame.
- gen.: min..max over random frames.
- D_cnt = ⌈q(q+1)/|S|⌉ − 1.
- V1: global polynomial in (x, y, m).
- V2: lines with |S∩L| ≤ 2 only.
- V3: coefficients in F_3; "none" = unsolvable for every D ≤ q.
- 1-mod-p: all affine line loads ≡ 1 mod p.

| q | family | set | C | \|S\| | D_hom | D_hom/q | gen. | D_sep | D_cnt | V1 | V2 | V3 | 1-mod-p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 9 | char3 | PG9_c4 | 4 | 22 | 3 | 0.33 | 3..3 | 3 | 4 | 6 | 2 | none | no |
| 9 | char3 | w39_q9_C4_seed0 | 4 | 23 | 2 | 0.22 | 2..2 | 2 | 3 | 6 | 2 | none | no |
| 9 | char3 | w39_q9_C4_seed1 | 4 | 19 | 0 | 0.00 | 0..0 | 0 | 4 | 6 | 0 | 0 | no |
| 9 | char3 | w39_q9_C4_seed3 | 4 | 20 | 3 | 0.33 | 3..3 | 3 | 4 | 7 | 3 | 6 | no |
| 9 | char3 | w48add_k1 | 4 | 19 | 3 | 0.33 | 3..4 | 2 | 4 | 4 | 3 | 7 | no |
| 9 | char3 | w48add_k2 | 4 | 20 | 2 | 0.22 | 3..4 | 2 | 4 | 4 | 2 | 6 | no |
| 9 | char3 | w48add_k3 | 4 | 21 | 2 | 0.22 | 3..3 | 0 | 4 | 0 | 2 | 6 | no |
| 9 | char3-struct | baer9 | 4 | 13 | 0 | 0.00 | 0..0 | 0 | 6 | 0 | 0 | 0 | yes |
| 9 | char3-struct | unital9 | 4 | 28 | 0 | 0.00 | 0..0 | 0 | 3 | 0 | 0 | 0 | yes |
| 27 | char3 | PG27_c4 | 4 | 54 | 9 | 0.33 | 9..13 | 0 | 13 | 10 | 9 | 23 | no |
| 27 | char3 | twograph27_l0_0_20 | 4 | 54 | 9 | 0.33 | 13..13 | 0 | 13 | 10 | 9 | 13 | no |
| 27 | char3 | twograph27_l0_26_0 | 4 | 54 | 9 | 0.33 | 13..13 | 0 | 13 | 10 | 9 | 13 | no |
| 27 | char3 | twograph27_l0_22_0 | 4 | 54 | 9 | 0.33 | 13..13 | 0 | 13 | 10 | 9 | 13 | no |
| 27 | char3 | twograph27_l0_0_13 | 4 | 54 | 9 | 0.33 | 13..13 | 0 | 13 | 10 | 9 | 13 | no |
| 25 | q25 | PG25_c5 | 5 | 45 | 12 | 0.48 | 14..14 | 12 | 14 | 18 | 0 | - | no |
| 25 | q25-struct | baer25 | 6 | 31 | 0 | 0.00 | 0..0 | 0 | 20 | 0 | 0 | - | yes |
| 11 | prime | q11_cap4 | 4 | 21 | 5 | 0.45 | 4..5 | 4 | 6 | 8 | 0 | - | no |
| 13 | prime | hesse_p13_C5 | 5 | 21 | 8 | 0.62 | 7..7 | 8 | 8 | 12 | 7 | - | no |
| 13 | prime | q13_cap5_illes_pisinger24 | 5 | 24 | 6 | 0.46 | 6..6 | 6 | 7 | 10 | 5 | - | no |
| 17 | prime | p17_C5_s33 | 5 | 33 | 7 | 0.41 | 7..7 | 7 | 9 | 12 | 7 | - | no |
| 19 | prime | hesse_sub_p19_C5 | 5 | 33 | 10 | 0.53 | 10..10 | 10 | 11 | 15 | 10 | - | no |
| 23 | prime | PG2_23_cap5_56pts | 5 | 56 | 7 | 0.30 | 7..7 | 7 | 9 | 14 | 6 | - | no |
| 29 | prime | PG2_29_cap5_78pts | 5 | 78 | 8 | 0.28 | 7..8 | 7 | 11 | 16 | 6 | - | no |
| 31 | prime | p31_K5_singer_3_1 | 5 | 75 | 10 | 0.32 | 9..9 | 9 | 13 | 18 | 8 | - | no |
| 37 | prime | p37_K5_w2 | 5 | 77 | 16 | 0.43 | 16..16 | 15 | 18 | 23 | 13 | - | no |
| 41 | prime | p41_K5 | 5 | 99 | 17 | 0.41 | 17..17 | 17 | 17 | 24 | 17 | - | no |
| 11 | prime | PG2_11_cap5_s21_1 | 5 | 21 | 5 | 0.45 | 4..5 | 5 | 6 | 9 | 5 | - | no |
| 11 | prime | PG2_11_cap5_s33_1 | 5 | 33 | 2 | 0.18 | 2..2 | 2 | 3 | 7 | 1 | - | no |
| 13 | prime | PG2_13_cap5_s21_1 | 5 | 21 | 8 | 0.62 | 7..8 | 8 | 8 | 12 | 7 | - | no |
| 13 | prime | PG2_13_cap5_s34_7 | 5 | 34 | 3 | 0.23 | 3..4 | 3 | 5 | 8 | 3 | - | no |
| 13 | prime | PG2_13_cap5_s45_8 | 5 | 45 | 2 | 0.15 | 2..2 | 2 | 4 | 8 | 2 | - | no |
| 17 | prime | PG2_17_cap5_s33_1 | 5 | 33 | 7 | 0.41 | 7..7 | 7 | 9 | 12 | 7 | - | no |
| 17 | prime | PG2_17_cap5_s44_3 | 5 | 44 | 5 | 0.29 | 5..5 | 5 | 6 | 11 | 4 | - | no |
| 17 | prime | PG2_17_cap5_s53_6 | 5 | 53 | 3 | 0.18 | 3..4 | 3 | 5 | 10 | 2 | - | no |
| 19 | prime | PG2_19_cap5_s33_1 | 5 | 33 | 10 | 0.53 | 10..10 | 10 | 11 | 15 | 10 | - | no |
| 19 | prime | PG2_19_cap5_s49_2 | 5 | 49 | 5 | 0.26 | 5..5 | 5 | 7 | 12 | 5 | - | no |
| 19 | prime | PG2_19_cap5_s56_4 | 5 | 56 | 4 | 0.21 | 4..4 | 4 | 6 | 11 | 3 | - | no |
| 23 | prime | PG2_23_cap5_s53_1 | 5 | 53 | 9 | 0.39 | 8..8 | 8 | 10 | 15 | 7 | - | no |
| 23 | prime | PG2_23_cap5_s61_1 | 5 | 61 | 6 | 0.26 | 6..6 | 6 | 9 | 14 | 5 | - | no |
| 23 | prime | PG2_23_cap5_s69_1 | 5 | 69 | 5 | 0.22 | 5..5 | 5 | 7 | 13 | 3 | - | no |
| 31 | prime | PG2_31_cap5_s75_1 | 5 | 75 | 10 | 0.32 | 10..10 | 9 | 13 | 18 | 8 | - | no |
| 31 | prime | PG2_31_cap5_s77_1 | 5 | 77 | 10 | 0.32 | 9..10 | 10 | 12 | 18 | 7 | - | no |
| 37 | prime | PG2_37_cap5_s77_1 | 5 | 77 | 16 | 0.43 | 16..16 | 15 | 18 | 23 | 13 | - | no |
| 37 | prime | PG2_37_cap5_s84_1 | 5 | 84 | 13 | 0.35 | 12..13 | 12 | 16 | 22 | 12 | - | no |
| 37 | prime | PG2_37_cap5_s93_1 | 5 | 93 | 13 | 0.35 | 13..13 | 13 | 15 | 22 | 8 | - | no |
| 9 | control-line | line | 10 | 10 | 0 | 0.00 | 0..0 | 0 | 8 | 0 | 0 | 0 | yes |
| 9 | control-random | randmin_0 | 7 | 19 | 3 | 0.33 | 3..4 | 3 | 4 | 7 | 3 | none | no |
| 9 | control-random | randmin_1 | 7 | 20 | 3 | 0.33 | 3..4 | 3 | 4 | 7 | 3 | none | no |
| 11 | control-line | line | 12 | 12 | 0 | 0.00 | 0..0 | 0 | 10 | 0 | 0 | - | yes |
| 11 | control-random | randmin_0 | 7 | 25 | 3 | 0.27 | 3..3 | 3 | 5 | 8 | 3 | - | no |
| 11 | control-random | randmin_1 | 6 | 25 | 4 | 0.36 | 4..4 | 4 | 5 | 8 | 3 | - | no |
| 13 | control-line | line | 14 | 14 | 0 | 0.00 | 0..0 | 0 | 12 | 0 | 0 | - | yes |
| 13 | control-random | randmin_0 | 7 | 29 | 5 | 0.38 | 4..4 | 5 | 6 | 9 | 5 | - | no |
| 13 | control-random | randmin_1 | 8 | 29 | 5 | 0.38 | 4..5 | 4 | 6 | 9 | 4 | - | no |
| 17 | control-line | line | 18 | 18 | 0 | 0.00 | 0..0 | 0 | 16 | 0 | 0 | - | yes |
| 17 | control-random | randmin_0 | 7 | 42 | 5 | 0.29 | 5..5 | 5 | 7 | 11 | 4 | - | no |
| 17 | control-random | randmin_1 | 8 | 42 | 5 | 0.29 | 5..5 | 5 | 7 | 11 | 4 | - | no |
| 19 | control-line | line | 20 | 20 | 0 | 0.00 | 0..0 | 0 | 18 | 0 | 0 | - | yes |
| 19 | control-random | randmin_0 | 8 | 48 | 6 | 0.32 | 5..6 | 5 | 7 | 12 | 6 | - | no |
| 19 | control-random | randmin_1 | 8 | 48 | 5 | 0.26 | 5..6 | 5 | 7 | 12 | 4 | - | no |
| 23 | control-line | line | 24 | 24 | 0 | 0.00 | 0..0 | 0 | 22 | 0 | 0 | - | yes |
| 23 | control-random | randmin_0 | 9 | 62 | 7 | 0.30 | 6..6 | 6 | 8 | 14 | 5 | - | no |
| 23 | control-random | randmin_1 | 9 | 64 | 6 | 0.26 | 6..6 | 6 | 8 | 13 | 4 | - | no |
| 27 | control-line | line | 28 | 28 | 0 | 0.00 | 0..0 | 0 | 26 | 0 | 0 | 0 | yes |
| 27 | control-random | randmin_0 | 9 | 77 | 6 | 0.22 | 6..6 | 6 | 9 | 15 | 4 | none | no |
| 27 | control-random | randmin_1 | 9 | 78 | 6 | 0.22 | 6..6 | 6 | 9 | 15 | 4 | none | no |
| 29 | control-line | line | 30 | 30 | 0 | 0.00 | 0..0 | 0 | 28 | 0 | 0 | - | yes |
| 29 | control-random | randmin_0 | 10 | 83 | 7 | 0.24 | 7..7 | 7 | 10 | 16 | 5 | - | no |
| 29 | control-random | randmin_1 | 10 | 87 | 7 | 0.24 | 6..6 | 6 | 9 | 16 | 4 | - | no |
| 31 | control-line | line | 32 | 32 | 0 | 0.00 | 0..0 | 0 | 30 | 0 | 0 | - | yes |
| 31 | control-random | randmin_0 | 10 | 95 | 7 | 0.23 | 7..7 | 7 | 10 | 16 | 5 | - | no |
| 31 | control-random | randmin_1 | 10 | 91 | 7 | 0.23 | 7..7 | 7 | 10 | 16 | 5 | - | no |

Ratio D_hom(generic) / (q(q+1)/|S|), excluding sets whose loads are all ≡ 1 mod p:

| family | n | min | median | max |
|---|---|---|---|---|
| char 3 (q = 9, 27) | 12 | 0.00 | 0.87 | 0.93 |
| primes 11..41 | 29 | 0.49 | 0.76 | 0.98 |
| random minimal blocking | 18 | 0.57 | 0.68 | 0.89 |
| PG25_c5 | 1 | 0.97 | | |

(The 0.00 is w39_q9_C4_seed1, which has a global degree-0 solution although it has loads 2 and 3.)

## 3. Findings

1. **(solid, computation) Main model: no separation.** D_hom is governed empirically by |S|/q and by the frame, not by the
   characteristic or by C (it is not a function of |S|: three |S| = 21 sets at q = 13 give D_hom = 8, 6, 0; §6). In generic frames:
   - the q = 27 two-graph and PG27 sets give D_hom = 13 = D_count (ratio 0.48);
   - primes give 0.15–0.62 (p = 41: 17/41 = 0.41);
   - random minimal blocking sets give 0.22–0.38. They are larger, so their D is smaller.

   Neither half of the separation criterion holds. Primes do not stay ≥ 1/2 (median about 0.35). Char-3 (1..4)-sets
   do not go to 0: 0.22–0.33 at q = 9, 0.33–0.48 at q = 27. The only D = 0 cases are special sets.
2. **(solid, elementary) D = 0 in char p ⇐ all loads ≡ 1 mod p.** This covers the Baer subplane and unital at
   q = 9 (loads 1, 4), Baer(25) (loads 1, 6), and any line (loads 1, q+1). At a prime p ≥ 5 with C < p+1 no
   blocking set has all loads ≡ 1 mod p, so this route cannot separate anything new. This is the 1-mod-p
   phenomenon: TRIED_LOG W26 ("no purely mod-p argument sees anything beyond C = 2") and the pencil-excess
   Lemma 4 entry.
3. **(data, frame artefact) File-frame D_sep = 0 for the q = 27 two-graph sets.** Constant weights work on every
   line not through V = (0:1:0), because all those lines have loads in {1, 4}. In generic frames D_sep = 9. The
   degree-0 V-scan (`scripts/vscan.py`, `out/vscan_*.jsonl`) asks, for every point V, whether one weight per point
   satisfies all lines not through V. Counts of sets with such a V:
   - char 3: q = 27, 5/5 sets (exactly one V, not on S); q = 9, 1 of 7 non-structured sets (w48add_k3), and
     seed1, which has a global solution;
   - primes: 0/29;
   - random controls: 0/18.

   This is a char-3 / prime difference, but it is the construction's 1-mod-3 pencil structure. It is not a
   property of (1..4)-sets: PG9_c4, w39 seed0 and seed3, and w48 k1 and k2 have no such V. It is not part of the
   pre-registered criterion. A NO argument built on it would have to rule out F_p-weighted sets with all line sums
   1 outside one pencil at primes. Nothing here says that is easier than the mod-p barrier already recorded.
4. **(data, post hoc, single q) V1 (one global polynomial rule).** At q = 27:
   - the char-3 sets give V1 = 10 (0.37);
   - random minimal blocking sets give 15 (0.56).

   At nearby primes V1 is 13–18 (q = 23..31: 0.55–0.65; random controls at q = 29, 31: 16, i.e. 0.52–0.55), and 23–24 at p = 37 and 41 (0.59–0.62). The q = 27 sets
   are algebraic: y² = ℓ(x)² is a curve of degree 6. The low V1 is consistent with "low-degree algebraic set", not
   with characteristic. Algebraic prime sets (Hesse, Klein, Singer orbits) do not show it, but no algebraic
   bounded-cap family exists at primes to compare with. Only one char-3 q is available (q = 81 has no witness,
   q = 243 is out of reach), so no trend can be called.
5. **V2, V3.**
   - V2 (only lines with |S∩L| ≤ 2) lowers D by 0–3 everywhere. Same picture.
   - V3 (coefficients in F_3) raises D a lot at q = 9 and 27. In 2 of 7 q = 9 cases and in the random q = 9 and
     q = 27 controls, no D ≤ q works. The two-graph sets need 13, PG27_c4 needs 23. Nothing becomes small.

## 4. Verdict

**SEPARATION: no.** D_min/q follows the counting null q/|S| empirically (ratio to q(q+1)/|S| about 0.5–1 in every family; least squares on the 60 rows not all ≡ 1 mod p: D ≈ 0.965·q(q+1)/|S| − 1.78, R² = 0.93, and adding C or a char-3 indicator raises R² only to 0.945, with C coefficient −0.26 and char-3 coefficient +0.40).
The char-3 (1..4)-sets are not lower than primes or random sets at comparable |S|/q. The only D = 0 cases are the
1-mod-p sets, whose blindness is already recorded. The post-hoc observations (§3.3, §3.4) are structure-of-
construction effects at a single q, and they are not evidence for a NO route.

Novelty: the direction-polynomial weight invariant D_min and the elementary lemmas of §6 were not found in the repo /
literature read. The degree-0 case is the classical F_p column-space question, already covered by W26.

## 5. Files

- `scripts/ff.py`: field tables.
- `scripts/geom.py`: coordinates and loads.
- `scripts/gelim.c`: elimination. Build with `gcc -O3 -shared -fPIC -o libgelim.so gelim.c` in `scripts/`.
- `scripts/weights.py`: models, V1, D searches.
- `scripts/sets.py`: set loading and generation.
- `scripts/run.py`: main table. Usage: `python3 scripts/run.py {char3|primes|sq|controls} OUT [V1_QMAX] [FRAMES]`.
- `scripts/vscan.py`: degree-0 V-scan.
- `scripts/v1extra.py`: V1 for q ≥ 25.
- `scripts/crosscheck_sympy.py`: independent rank check.
- `scripts/table.py`: builds `out/table.md`.
- `out/`: `char3.jsonl`, `primes.jsonl`, `sq.jsonl`, `controls.jsonl`, `vscan_*.jsonl`, `v1extra_*.jsonl`,
  `crosscheck_sympy.txt`, `table.md`.
- `crosscheck/`: independent re-implementation and review (`cc.py`, `load.py`, `run_cc.py`, `extra.py`,
  `sympy_check.py`, outputs `out_cc.jsonl`, `out_extra.jsonl`, `sympy_check.txt`, `review.md`). The compiled
  library `libgelim.so` is not stored; rebuild it with the command above.

## 6. Corrections and additions from the review (crosscheck/review.md)

- **Reproduction.** Every value recomputed independently (own field arithmetic, F_p-expanded systems, sympy ranks)
  equals this memo's value on the 8 witness sets and controls checked. The witness-file moduli were determined
  independently (PG9_c4: x²+x+2; wave-39 q = 9: x²+2x+2; PG27_c4: x³+2x²+1).
- **Existence ⇔ affine blocking; C plays no role (Lemma 2, Fredholm alternative).** At D = q−1 the sep system is
  solvable iff every affine line meets S. So D_sep ≤ q−1 and D_hom ≤ q exactly for sets blocking all affine lines,
  whatever C is. C enters only through how far below q−1 the threshold falls.
- **Monotone under inclusion (Lemma 1).** If T ⊆ S is solvable at degree D, so is S (zero weights on S \ T). Any
  set containing a line, a Baer subplane or a unital has D = 0, for C as large as q+1 (line + 7 random points at
  q = 13, C = 14: D = 0). So D_min cannot be a lower-bound invariant that grows with C.
- **D_hom = 0 (Lemma 3).** It is a property of the 0/1 incidence matrix (same over F_q and F_p). It is impossible if
  S ∩ ℓ∞ = ∅ and S ⊉ AG(2,q); sufficient conditions are all loads ≡ 1 mod p, or at p = 3 signed ±1 weights (the w39
  seed1 case). All are mod-p coincidences blind beyond C = 2.
- **Not a function of |S| or of the line spectrum; frame-dependent.** q = 13, |S| = 21: Hesse C = 5 gives D_hom 8 / 7
  (file / random frame), the projective triangle C = 8 gives 6 / 8, line + 7 points gives 0 / 0. PG27_c4: D_sep 0 vs
  9, D_hom 9 vs 13 across frames; projective triangle at q = 17: D_hom 8 vs 11. The counting rule
  D ≈ q(q+1)/|S| − 1 is a genericity heuristic, not a theorem.
- **Char 3 is not lower than primes.** q = 9 small-D values are forced by square-order substructure (Baer subplanes
  are (1..4)-sets at q = 9), so q = 27 is the only informative char-3 order: D_hom/q = 0.33 (file frame) / 0.48
  (random frames), against 0.15–0.62 at primes. In the regression the char-3 coefficient is +0.40 (higher, not
  lower).
- **Nothing uses primality.** The model is uniform over F_q; F_3-linearised polynomials have degrees that are powers
  of 3 and are charged in full, so additive structure is not rewarded. The only characteristic-dependent mechanisms
  are the mod-p identities of Lemma 3.
- **Same limitation for rank / interpolation reformulations.** Any reformulation of these weights as a rank or
  interpolation condition inherits the same defect: maximal rank (solvability) is equivalent to affine blocking, so
  it cannot see the cap C.

ROUTE TO PROOF: no.
