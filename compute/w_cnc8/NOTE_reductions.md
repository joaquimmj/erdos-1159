# part G: closing q = 13 cases with DRAT proofs (2026-12-03)

Directory: this one. Files: `gen_cube.py` (byte-identical copy of `src/gen_cube.py`, sha256 df71d9b2…), `gen2.py`
(copy of part C generator, only change: imports the local `gen_cube.py`), `verify.py` (copy of `src/verify.py`),
`test_G.py` (exhaustiveness test, own normal-form code), `run1.sh` (CaDiCaL + DRAT + drat-trim + sha256, one line),
`results.tsv` (all runs), `cal/` (calibration runs).

## 1. Reductions used, with derivations
Setting: ENCODING.md §§3-10 for p = 13, case (k, s), S minimal cap-4. Normal form P0 = (0,0,1), L0 = {x=0} tangent,
L1 = {y=0}, Q1 = (1,0,0), M1 = {z=0} tangent at Q1, L2 = {y=x}, R = (1,0,1). The lines through P0 other than L0 are
y = μx, μ ∈ F_p ("pencil coordinate"); K := {μ : y = μx is a 4-secant}, |K| = k, 0, 1 ∈ K, M := K \ {0,1}.
Flags in every run: `--drop pt,t4` (ENCODING.md §6: dropping implied constraint groups only enlarges the solution set).

**(--l1, --p0, --l2)**: ENCODING.md §§8-10 (each a partition of the case into subcases, proved there).

**R4 (t only up to the anharmonic group; t ∈ {3, 2, 4}).** Fix P0, L0, L1. On L1 the points of S other than P0 are
(1,0,z) for z in a 3-set {q, r, w}. Steps 3, 4, 6 of ENCODING.md §5 act on L1 as z ↦ (z − q)/(r − q) (translation
by the elation of step 3, identity for step 4 since L1 = {y=0} is the axis, scaling by step 6), so choosing (Q1, R) =
((1,0,q), (1,0,r)) gives t = (w − q)/(r − q). Over the 6 orderings of {q, r, w} this runs over the orbit
{t, 1/t, 1−t, 1/(1−t), t/(t−1), (t−1)/t}. For p = 13 the orbits of {2..12} are {3,5,6,8,9,11}, {2,7,12}, {4,10}
(computed by hand and by `gen2.anh`). The maps of steps 3, 4, 6 fix every line through P0, so K is unchanged, and the
choice of M1 (step 4) is made after (Q1, R) and is free among the tangents at Q1. Hence every case has a normal form
with t ∈ {3, 2, 4}. (Strengthens ENCODING.md §8, which uses only {t, 1/t}.)

**R5 (K canonical under re-choice of L1, L2).** Fix P0, L0 and some coordinate system with P0 = (0,0,1),
L0 = {x=0}; let K0 be the pencil coordinates of the k 4-secants. Steps 2 and 5 of §5 are the only steps that move lines
through P0, and on the pencil coordinate they act as the affine map μ ↦ (μ − a)/(b − a) where a, b ∈ K0 are the
coordinates of the chosen L1, L2 (step 2 = an element of AGL(1,p) sending a to 0; step 5 = diag(1,1/μ',1), μ ↦ μ/μ',
sending L2 to 1). Steps 3, 4, 6 fix every line through P0. So the final K is (K0 − a)/(b − a) and every ordered pair
a ≠ b of K0 is available. Choose (a, b) with K lexmin in {(K0 − a)/(b − a)} = canon_K(K) = K (gen2.canon_X lists
these M). R4 is applied afterwards on the chosen L1 (it does not change K), and R8 after that (it fixes every line
through P0 and every point of L1, so it changes neither K nor t). Subcase counts for p = 13 (3 values of t times the
canonical K): k = 6: 42, 7: 42, 8: 30, 9: 21, 10: 9, 11: 3, 12: 3.

**R8 (`--elz`).** part C NOTES.md R8 (independently verified). Choose M1 among the tangents {z = c y} at Q1 so that Z
is lexmin among its translates Z − c (c a tangent); clauses: for c ∉ Z with sorted(Z − c) <lex Z, line z = cy is not a
tangent. The elations (x,y,z) ↦ (x,y,z − cy) fix P0, L0, every point of L1 and every line through P0.

**R9 (`--size2`, replaces the |S| counter).** The lines through P0 partition S \ {P0}. In a (t, M) subcase the units
fix: L0 has no further point; the k lines y = μx, μ ∈ K are 4-secants (y units on L1, L2 and the --p0 units), each with
exactly 3 further points (line counters). So |S| = 1 + 3k + #{(1, μ, z) ∈ S : μ ∉ K}, and |S| = s iff that count is
s − 1 − 3k. (In tight cases s = 3k + 1 every point (1, μ, z), μ ∉ K, is excluded.)

**`--lx m:Zm` (split on a third 4-secant).** For m ∈ M the line y = mx is a 4-secant through P0, so S ∩ {y = mx} =
{P0} ∪ {(1, m, z) : z ∈ Zm} for exactly one 3-set Zm; (1, m, 0) ∈ M1 \ {Q1} is not in S, so Zm ⊂ {1..12}. The 220
choices of Zm partition a subcase. No symmetry is used for it.

**Exhaustiveness test** `test_G.py` (output in `test_G.out`): on the four q = 7 test sets (k = 5, 6) and Klein's q = 11
set (k = 4), for every P0 with f(P0) = k and every tangent L0 at P0, it enumerates all normal forms (all ordered
(L1, L2), (Q1, R), all tangents M1) by its own linear algebra, asserts that at least one is canonical (t ∈ reps,
K = canon_K(K), Z lexmin among the translates by tangents), and checks with CaDiCaL that sampled canonical images satisfy
the CNF with exactly the flags of the runs (`--drop pt,t4 --l1 t --p0 M --size2`, plus `--l2 Z --elz`, plus
`--lx m:Zm`). Negative control: normal forms with non-lexmin Z are rejected by `--elz` and accepted without it.

## 2. Session 2026-12-04: cost table and compute/ experiments
**New options in my local gen2.py (NOT used in any compute/ experiment):** `--t4set a,b,..` (exact t4 window from the
results/counting certificates; gap values forbidden by (¬[t4≥v] ∨ [t4≥v+1])) and `--lemP` (Lemma P of
results/counting/polynomial/NOTE.md §2 for every P ∈ S: (P1) #tangents ≥ 2p+1−s when ≥ 2; (P2) v3+v4 ≤ e if p ∤ e;
(P3) v4 ≤ e−1 if p ∤ e(e−1) and e−1 < k; e = s−p−1). Soundness: `test_lemP.py` (45 CNF checks SAT on the PG(2,7)
sets and Klein's set with lemP + t4set = {t4, t4+2}; 30 negative controls with t4 ∉ window rejected) and a
tightness control in `negctl/` (Klein, (v1,v2,v3,v4) = (4,0,4,4) at every point: P1 bound 4 / P2 bound 8 accepted,
5 / 7 rejected). Result: these extras (and part C `--dc --out`, both implied double counts) make the
7-24 leaves 7-10x SLOWER (4 pairs: 1.0-3.8 s → 15-32 s) and do not solve 7-24 / 6-24 Z-items in 150 s. Dropped.

**Leaf split `--lx m:Zm` with m = min M** (exhaustive: y = mx is a 4-secant through P0, so S ∩ (y = mx) \ {P0} is a
3-set {(1,m,z)}, and (1,m,0) ∈ M1 \ {Q1} is not in S). In compute/*_lx a leaf CNF = base CNF (gen2 without --lx)
+ the 13 unit clauses of `units.py`; `test_units.py` checks that this has the same header and clause multiset as
gen2 --lx (9 leaves of 7-24, 6-24, 8-25), and the bash assembly in item.sh was compared once to gen2 --lx (identical
sorted clause lists; negative control base ≠ lx).

**Cost table** (local, one shared core under nice 10, machine load 2-5; CaDiCaL solve + drat-trim check per item):
| case | level | #items | sample | per item | total (CPU-h, local) |
|---|---|---|---|---|---|
| 8-25 | (t,K,Z) | 6,600 | 19, all VERIFIED | 4-11 s + 4-10 s | ~35-45 |
| 9-28 | (t,K,Z) | 4,620 | 2 | >90 s (timeout) | — |
| 9-28 | +Zm | 1,016,400 | 4 (+3 smoke), all VERIFIED | 1.1-1.6 s + 0.9-2.0 s (+~1 s overhead) | ~900-1,300 |
| 7-24 | (t,K,Z) | 9,240 | 3 (+3 variants) | >90-150 s | — |
| 7-24 | +Zm | 2,032,800 | 20 (+8 smoke), all VERIFIED | 1.0-6.5 s + 0.6-4.6 s (mean ~4.7 s total) | ~2,700-3,400 |
| 8-26 | +Zm | 1,452,000 | 2 | 2.5-3.3 s + 1.5-2.7 s | ~2,000-2,600 (2 samples only) |
| 10-31 | +Zm | 435,600 | 4 | 7-13 s + 6-11 s | ~2,000-2,500 |
| 9-29 | +Zm | 1,016,400 | 2 | 13-15 s + 12-15 s | ~7,500 |
| 6-24 | +Zm | 2,032,800 | 6: 4 at 84-107 s + 82-98 s, 2 >120 s | ≥190 s | ≥110,000 (infeasible) |
| 6-25 | +Zm | 2,032,800 | 4, all >120 s | — | infeasible |
| 6-27 | +Zm | 2,032,800 | 3, all >120 s | — | infeasible |
GitHub: 20 runners x 4 vCPU x 5.75 h ≈ 460 core-h per round (per-core speed relative to here unknown, probably ≥ 1x).
So 8-25 is one short round; 9-28 ≈ 2-3 rounds; 7-24 ≈ 6-8 rounds; 8-26 / 10-31 ≈ 4-6 rounds each (if confirmed).
6-24, 6-25, 6-27 need a different method (theory or a much stronger split).

**compute/ experiments prepared** (each tested locally on 2-3 items with tiny limits): `compute/q13_8_25`,
`compute/q13_9_28_lx`, `compute/q13_7_24_lx` (see their DISPATCH.md). Same code serves 8-26 / 10-31 by changing
cases.txt.
