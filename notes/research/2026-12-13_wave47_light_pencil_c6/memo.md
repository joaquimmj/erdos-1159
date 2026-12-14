# Wave 47 — the light-pencil lemma at C = 6 (W47-light-pencil-C6)

Status: research memo, reviewed (review.md); light-pencil lemma FALSE at every q = 7..27 (reviewer added 7, 8) and at p = 31, 37, 41; the p = 41 witness is in the known K3 index-2 cuspidal-cubic family (AGY-barrier-covered); only the existence reading of W42's pencil heuristic is refuted; no route. Review edits E1–E7 applied.

Lens: the W42 cubic-centre review observed that a point V ∉ S whose lines all have load ≤ 3 except one
(a "light pencil") reproduces the three-graph failure of local search at |S| ≈ 3p, C = 6, from p = 41 on.
Task: prove a counting/moment lemma, or get DRAT-certified UNSAT, for

* (L-out) there is V ∉ S such that all but at most one line through V have load ≤ 3,
* (L-in) there is V ∈ S such that at most one line through V has load ≥ 5,

in (1..6)-sets of PG(2,p), p = 11..23, |S| in the C = 6 moment window; controls q = 9, 27.

**Short answer.** Both statements are SAT, with explicit witnesses, at every q ∈ {9, 11, 13, 17, 19, 23, 27}.
The extreme form also holds: all q+1 lines through V have load exactly 3 (V ∉ S, |S| = 3q+3, which is the
window centre to within 0.5). Symmetric SAT gives light-pencil (1..6)-sets at p = 31, 37 and 41. At p = 41 there is an
explicit cubic-plus-two-χ-twisted-cubics witness, a CUBIC-shape C = 6 solution where W42's local search failed.
There is no lemma to prove at p ≤ 41. Any prime-using obstruction of this kind would have to start above p = 41.
(The reviewer also found all four variants SAT at q = 7 and 8.) The p = 41 witness is not found in the repo, but it
belongs to a known, barrier-covered family (K₃ index-2 half-orbits of cuspidal cubics; §3). ROUTE TO PROOF: no.

All numbers below come from `scripts/` (one core, nice 19, about 47 CPU-minutes in total, most of it CDCL timeouts).

## 1. Set-up and trivial lemmas

PG(2,q), V = (0:1:0), ℓ∞ = {z = 0}. The lines through V are ℓ∞ and the q "verticals" x = a.
The moment window for a (1..C)-set of size s comes from Σ_L (n_L − 1)(C − n_L) ≥ 0:

  s² − (C(q+1)+1) s + C(q²+q+1) ≤ 0,  centre (C(q+1)+1)/2 = 3q + 3.5 for C = 6.

| q | 9 | 11 | 13 | 17 | 19 | 23 | 27 | 31 | 37 | 41 |
|---|---|---|---|---|---|---|---|---|---|---|
| C = 6 window | [10.9, 50.1] | [13.4, 59.6] | [15.9, 69.1] | [20.9, 88.1] | [23.4, 97.6] | [28.5, 116.5] | [33.5, 135.5] | [38.6, 154.4] | [46.2, 182.8] | [51.2, 201.8] |

**Lemma 0 (three-graph form; solid, trivial).** Let ℓ_e be the exceptional line through V (WLOG ℓ∞).
V ∉ S and every vertical has load in [1,3] if and only if S ∖ ℓ∞ = Γ_{f1} ∪ Γ_{f2} ∪ Γ_{f3}, where the f_i are partial functions
F_q → F_q whose domains cover F_q. So (L-out) is exactly W42's free three-graph shape FREE3, with any
points on ℓ∞ ∖ {V} allowed. It is also the shape of the reviewer's "vertical cap 3" control. In particular
|S| ≤ 3q + 6, which still contains the window centre.

**Lemma 1 (in vs out; solid, trivial; restated per review E5).** For V ∈ S put T = S ∖ {V}. Lines not through V keep
their loads, and lines through V lose 1. So (L-in) for S is the same as: V ∉ T, all but one line through V have T-load
in [0,3] (not [1,3]), the exceptional line has T-load ≤ **5** (not ≤ 6), and all other lines have loads in [1,6].
Neither variant contains the other. What holds:
* (i) an (L-out) set whose exceptional line has load ≤ 5 gives an (L-in) set by adding V;
* (ii) an (L-in) set whose pencil T-loads are all ≥ 1 gives an (L-out) set by removing V;
* (iii) exactly: "S ∪ {V} with all q+1 pencil loads 4" ⇔ "S with all q+1 pencil loads 3".
The q = 27 transfer in §2 uses only (iii). The data agree (§2).

**Lemma 2 (no moment contradiction; solid).** The second moment does not exclude (L-out) at any q: the
pencil contributes Σ_{L∋V}(n_L−1)(6−n_L) ≤ 6(q+1) to the slack, and the remaining lines can carry any
non-negative slack. This is confirmed a fortiori by the SAT witnesses in §2, which sit at the centre.
A valid counting lemma would need a constraint finer than the line-load moments. Before this memo none
had been proposed for this shape. After §2, any such constraint would have to fail for p ≤ 41.

## 2. Exact SAT at q = 9..27 (scripts/enc.py, check.py, verify_prime.py)

Encoding: one variable per point. Every line has an at-least-1 clause and an at-most-C sequential counter.
Pencil lines use at-most-A (A = 3 out / 4 in) and an optional at-least-vlo. The translation group fixing V and every
vertical setwise lets us WLOG put (0:0:1) ∈ S. Solver: CaDiCaL (`-q`), 60 s limit per run. Every SAT model was
re-checked by `check.py` (loads, V-membership, pencil) and, for primes, by `verify_prime.py`, which recomputes
all p²+p+1 lines by direct arithmetic mod p without the plane module. Witnesses are in `data/` (point indices plus
coordinates).

| q | (L-out) free size: s, pencil | (L-in): s, pencil | verticals exactly 3: s | all q+1 pencil lines = 3 (out): s | all = 4 (in): s |
|---|---|---|---|---|---|
| 9 (control) | 33, {3⁹, 6} | 33, {4⁹, 6} | 33 | 30 | 31 |
| 11 | 26 | 26 | 34 | **36** | 37 |
| 13 | 31 | 33 | 40 | **42** | 43 |
| 17 | 48 | 49 | 56 | **54** | 55 |
| 19 | 56 | 54 | 61 | **60** | 61 |
| 23 | 67 | 58 | 70 | **72** | 73 |
| 27 (control) | 68 | 70 | — (not run) | 84 (= the in-model minus V, Lemma 1) | 85 |

All runs were SAT within 49 s (all within 9 s for q ≤ 23). The exception is q = 27 full-out, which timed out at 60 s and is covered by Lemma 1 (iii) from the full-in model.
The reviewer's independent encoder (no symmetry breaking) also returns SAT for all four variants (free and full, out
and in) at **q = 7 and q = 8**, C = 6.
At q = 9 the free solver already returns the exact U3 pencil {3⁹, 6}. The bold column is the strongest form:
|S| = 3q+3, the window centre. Line spectra of the full witnesses use all loads 1..6, e.g. q = 23:
{1:112, 2:107, 3:121, 4:86, 5:67, 6:60}.

**Result (solid, computer-verified):** for q ∈ {9,11,13,17,19,23,27} there are
(1..6)-sets S with a point V ∉ S on which all q+1 lines have load exactly 3 (|S| = 3q+3). Adding V gives
(1..6)-sets with V ∈ S and all lines through V of load 4. So neither (L-out) nor (L-in) can be refuted at
p = 11..23, at any size in the window. There is nothing for DRAT to certify. The char-3 controls behave like
the primes. **There is no prime/char-3 dichotomy to extract.**

Checkers (corrected per review E7): for primes, every witness passed `check.py` (on plane.py) and `verify_prime.py`
(direct mod-p arithmetic). For q = 9 and 27, `verify_prime.py` does not apply, so only `check.py` was run by this
lead; the reviewer's independent checker (own GF(9)/GF(27) arithmetic and line enumeration, no shared code) supplies
the second check; it was run on all 38 files in `data/` and all pass (`construct41.txt` duplicates `ms_41_20_3.txt`).

## 3. Larger p: is the W42 failure real? (scripts/symenc.py, construct41.py)

Plain CDCL on (L-out) timed out at 120 s for p = 29, 31, 37, 41. The full-U3 version (verticals exactly 3) timed out at
60 s for p = 29, 31. To push further I imposed invariance under g: (x,y) ↦ (w x, w^e y) with ord(w) = k. Such a g fixes
V and ℓ∞ and permutes the verticals. Results, 30–60 s per run:

* SAT: p = 31 (k=5, e=1; s = 82), p = 37 (k=12, e=5; s = 103), **p = 41 (k=20, e=3; s = 122 = 3p − 1)**. The p = 31
  and 37 sets lie well below 3p, so "light-pencil sets near the window centre" is shown only at p = 41.
* Quick UNSAT (symmetry artefacts, not certified, no claim): (29,7,1), (37,6,1), (37,9,1), (41,8,1), (43,6,1), (43,7,1), (43,42,3).
* Timeouts: (29,2,1), (31,3,1), (37,3,1), (37,4,1), (37,6,2), (37,4,3), (41,5,0/1/2/4), (41,10,3/9), (41,4,3), (41,8,3),
  (43,7,2/3/6), (43,14,3/13), (43,21,3), (47,23,3), (53,26,3), (59,29,3), (59,58,3), (59,29,5).

**Explicit p = 41 witness (solid; verified by verify_prime.py from the formula in construct41.py):**

  S = {(0:0:1), (1:0:0)} ∪ {(x, 3x³) : x ≠ 0} ∪ {(x, 10x³), (x, 37x³) : χ(x) = 1} ∪ {(x, 22x³), (x, 29x³) : χ(x) = −1},

|S| = 122. All lines have load in [1,6]. Line spectrum {1:392, 2:441, 3:260, 4:260, 5:190, 6:180}. All 40 verticals x ≠ 0 have load 3; x = 0 and ℓ∞ have
load 1. Up to the collineation (x,y) ↦ (x, y/3), which fixes V, ℓ∞ and every vertical and maps Γ_{3x³} to Γ_{x³}
(review E2), this is W42's CUBIC shape Γ_{x³} ∪ Γ_{g1} ∪ Γ_{g2} with χ-twisted cubic absorbers (after the map,
(10/3 or 22/3)·x³ and (37/3 or 29/3)·x³) and I = {(1:0:0)}. W42 reports that this shape fails at p = 41 in 60 s of
local search (best: 1 violated line). It is also a light pencil, against the W42 reviewer's control (vertical cap 3:
0/9 at p = 41).

Family (review E3): the set is invariant under the cyclic group of all diag(w, w³, 1) with w a square, i.e.
diag(a², a⁶, 1) for a primitive root a (H_{2,6}), the index-2 subgroup of the split torus K₃. It consists of the two
triangle vertices (0:0:1), (1:0:0) and five half-orbits of cuspidal cubics: the standard K_r recipe of the split-torus
family of W9-construct-C1/C3, W24, W25 and W28-p5-torusK. That family is already barrier-covered asymptotically
(Theorem K*/K*e, AGY in substance), with no effective bite at p = 41.

**What this refutes (review E1).** The CUBIC shape (up to (x,y) ↦ (x,y/3)), and hence the vertical-cap-3 constraint,
is satisfiable at p = 41, C = 6. W42's failure and the W42 reviewer control there are search failures, not
obstructions. Only the **existence reading** of W42's pencil remark is refuted. W42's search-difficulty heuristic (the
pencil handicaps local search, while unrestricted search succeeds) is not tested here. No new cap: c(41) ≤ 5 is known.
p = 43..59 were not reached by this light-pencil search. (Cap 6 at p = 59 is no longer open: the sibling lead
W47-cap6-p59 gives c(PG(2,59)) ≤ 6 with a 175-point μ₁₂ mixed-torus set. The reviewer computed its pencils: every point
outside S lies on ≥ 16 lines of load ≥ 4 and every point of S on ≥ 22 lines of load ≥ 5, so that set has no light
pencil. Open question: is there a light-pencil (1..6)-set at p ≥ 43?)

## 4. First-moment heuristic (scripts/first_moment.py; HEURISTIC)

For a uniformly random full-U3 set (3 of the q points on each of the q+1 pencil lines), a line not through V has load
exactly Binomial(q+1, 3/q). An unrestricted random (3q+3)-set has hypergeometric loads with the same mean. The
light pencil costs only entropy, about 1.45q nats (e.g. −58 nats at p = 41, −85 at 59), against a line penalty of order q².
Independence first moment ln E: full-U3 stays positive up to about q ≈ 160 (ln E = 103 at 151, −144 at 173). Unrestricted stays positive up to about 185.
These absolute thresholds are **not credible** (review E6): the same model predicts unrestricted C = 6 sets up to about
185, while the best searches fail from p ≈ 47 and p = 59 needed a symmetry. Only the relative entropy cost of the pencil
(≈ 1.4–1.5q nats; 58 at p = 41) means anything: a light pencil costs little compared with the line penalty, so it
cannot create a constant-C obstruction on its own. The model compares the two shapes; it does not predict existence.

## 5. Side check: three translated parabolas (scripts/parabola3.py; quick kill, known family)

S_A = {y = x² + c : c ∈ A}, |A| = 3, plus V (in) or plus one slope point (out). Here the lines meet S_A in
L(β) = Σ_{c∈A}(1 + χ(β − c)) points. In-mode works iff no β has β − A all non-squares. Valid 3-sets (with 0 ∈ A):
15, 15, 12 at p = 11, 13, 17, and none for 19 ≤ p ≤ 101. Out-mode (max L ≤ 5 as well) fails already at 11. This is the
W35-pseudorandom parabola-pencil family and its Paley e.c. barrier, so it adds nothing beyond the AGY definable-set
obstruction.

## 6. Relation to W38-U3 and the W43 variance ladder

* W38-U3 (C = 4): all lines through O of load 3 forces O ∈ S and s = 2q+3. It is DRAT-UNSAT at q = 7, 8 and SAT at 4, 5, 9.
  The C = 6 analogue (Lemma 1 (iii): all lines through V of load 3 with V ∉ S, or all of load 4 with V ∈ S) is SAT at
  every q tested from 9 to 27, and by the reviewer's runs also at q = 7 and 8, exactly the q where W38-U3 is DRAT-UNSAT
  (apples-to-apples). So the C = 4 small-q obstruction does not survive to C = 6.
* W43 ladder: V*(q) = minimal pencil variance Σ_{L∋O}(n_L − μ)². At C = 4: V*(5) = V*(9) = 0 and V*(7) = 2.
  At C = 6 the ladder is flat: V*₆(q) = 0 for q = 7, 8 (review), 9, 11, 13, 17, 19, 23, 27 (full-U3 witnesses, V ∉ S, μ = 3). On
  pencil profiles, C = 6 behaves like q = 9 at C = 4 (no local obstruction), at every small prime.
* So the C = 6 window centre has no local (single-pencil) obstruction in the range where exact solving works.
  The W42 failure at p = 41 was a search failure, not an obstruction (existence reading only). This is consistent with the standing barrier
  "bounded loads ⇏ intermediate-scale structure": the pencil is an O(q)-entropy restriction, invisible to
  local counting.

## 7. Labels

* SOLID: Lemmas 0–2 (Lemma 1 as restated). SAT witnesses at q = 9, 11, 13, 17, 19, 23, 27 (all five variants), including
  the full-pencil form at the window centre (reviewer: also q = 7, 8). Light-pencil witnesses at p = 31, 37, 41. The
  explicit p = 41 formula. Prime cases checked by check.py and verify_prime.py; q = 9, 27 by check.py and the reviewer's
  independent checker.
* REFUTED: "light-pencil lemma" at every q = 7..27 tested and at p = 31, 37, 41 (both variants). The **existence
  reading** of the W42 remark (CUBIC shape / vertical cap 3 has no C = 6 solution at p = 41). The search-difficulty
  reading is untested.
* HEURISTIC: §4, relative entropy cost only; absolute thresholds not credible. The symmetric quick-UNSATs carry no
  information about unrestricted sets.
* OPEN: light-pencil (1..6)-sets at p ≥ 43. The χ-twisted cubic (K₃ index-2) family of §3 at larger p.
* Novelty: the specific p = 41 set and the C = 6 full-pencil data were not found in the repo or the literature read;
  the p = 41 set's family (split torus K₃, index 2) is known and barrier-covered (Theorem K*e / AGY, asymptotic only).

## 8. Reproduction

`scripts/run_all.sh` (set CADICAL to a CaDiCaL binary) reruns every SAT call. `python3 scripts/construct41.py data/construct41.txt`
rebuilds and verifies the p = 41 witness. `check.py q 6 out|in A file` and `verify_prime.py p 6 file` check the
witnesses in `data/`. `plane.py` is a copy of the W43 plane module.

## TRIED_LOG entry draft

### W47-light-pencil-C6 — Light-pencil lemma at C = 6 (V ∉ S with all but one line of load ≤ 3; V ∈ S with ≤ 1 line of load ≥ 5)
- **Wave / dir:** wave 47, `2026-12-13_wave47_light_pencil_c6/` (memo.md; scripts/enc.py, symenc.py, check.py, verify_prime.py, save.py, construct41.py, first_moment.py, parabola3.py, run_all.sh, plane.py; data/)
- **Direction:** NO (local lemma), the untried variant of W42-twoabsorber-cubic-centre → lemma false
- **Method & exact parameters:** CNF (sequential counters; pencil at V = (0:1:0), ℓ∞ exceptional), CaDiCaL 60–120 s per run, q = 9, 11, 13, 17, 19, 23, 27, with variants free / verticals exactly 3 / all q+1 pencil lines exactly 3 (out) or 4 (in). Symmetric SAT under (x,y) ↦ (wx, w^e y) at p = 29..59. Independence first-moment comparison. Three-parabola family p ≤ 101. About 47 CPU-min.
- **Outcome:** SOLID: (L-out) is exactly the free three-graph shape (Lemma 0); (L-in) and (L-out) are related by one-way transfers (exceptional-line T-load ≤ 5) and an exact full-pencil equivalence (Lemma 1, restated in review). All variants are SAT at every q tested (9..27; reviewer also 7, 8), including the window-centre form "all q+1 lines through V of load 3, |S| = 3q+3". Light-pencil witnesses at p = 31, 37, 41. Explicit p = 41 set {O, (1:0:0)} ∪ Γ_{3x³} ∪ {10x³, 37x³ on squares} ∪ {22x³, 29x³ on non-squares}, |S| = 122: CUBIC shape up to (x,y) ↦ (x,y/3); it is K₃ index-2 (diag(a², a⁶, 1)) half-orbits of cuspidal cubics plus two triangle vertices, a known family already barrier-covered (W28-p5-torusK Theorem K*e / AGY, asymptotic only). REFUTED: only the existence reading of the W42 pencil remark at p = 41 (the search-difficulty reading is untested). C = 6 pencil-variance ladder flat (V*₆ = 0, q = 7..27), unlike W38-U3 / W43 at C = 4. HEURISTIC: the light pencil costs ≈ 1.45q nats of entropy (relative cost only; absolute first-moment thresholds not credible). Three parabolas: none for 19 ≤ p ≤ 101 (W35 Paley e.c.). Novelty: the specific set not found in the repo; the family is known.
- **Why it stopped:** nothing to certify; no prime/char-3 dichotomy; any single-pencil obstruction would have to start above p = 41. ROUTE TO PROOF: no.
- **Untried variants:** χ-twisted cubic (K₃ index-2) three-graph family searched directly at p = 43..71 with the existing krenum/hst1d 1-D census tools. Light-pencil (1..6)-sets at p ≥ 43 (cap 6 at p = 59 is known from W47-cap6-p59, but that set has no light pencil). Symmetric SAT with k = (p−1)/2, e = 3 and longer limits at 43..61. Two light pencils (two points V, V′) at C = 6.
