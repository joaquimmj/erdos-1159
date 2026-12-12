# Wave 22, lead A: structure of the cap-5 set of PG(2,41), and whether it extends to a family (11 December 2026)

Scripts, logs and witnesses are in `scratch:w22/leadA/` (scratch only, not committed).
Every number below was recomputed in this session.

## Summary
- **Solid.** The 99-point cap-5 set S of PG(2,41) has full stabiliser G48 = (mu4 x mu4) ⋊ C3 in PGL(3,41), of order 48.
  Here mu4 = {1, 9, 32, 40} are the 4th roots of unity mod 41, acting as diagonal matrices diag(1,a,b), and C3 permutes
  the coordinates cyclically. The search group tetra(41) (A4, order 12) is a subgroup of index 4.
- **Solid (explicit recipe).** S = Δ ∪ G48·(1:1:2) ∪ G48·(1:4:17), where Δ = {(1:0:0), (0:1:0), (0:0:1)}. The two
  G48-orbits have 48 points each, so |S| = 3 + 48 + 48 = 99.
  - Equivalently, let φ(x:y:z) = (x^4:y^4:z^4) be the Fermat 4-cover. Then S = Δ ∪ φ^{-1}(T), where T consists of two
    cyclic triples in the u-plane: {(1:1:16), (1:16:1), (16:1:1)} and {(1:10:4), (1:31:23), (1:25:37)}.
- **Solid, but solver-dependent.** With glucose4 and no proof, S is the only G48-invariant cap-5 set of PG(2,41) up to
  the normaliser N(G48) (order 96). The enumeration finds exactly 2 invariant solutions, and they are S and its image
  under N(G48). A G48-invariant search takes 0.2 s (45 point orbits). The tetrahedral search in the sweep took 4436 s.
- **False (as a route to #1159).** No family comes out of this. The recipe has a fixed size of 99 points, so it fails to
  block for every p ≡ 1 (mod 4) from 37 to 397. Pulling back whole invariant curves (the natural curve recipe) leaves
  hundreds to thousands of lines unblocked for p ≳ 40. G_m-invariant SAT search with m = 3..6 gives cap ≤ 7 up to p = 109
  and nothing beyond it within 60 s.
- **Curves (Green Problem 68).** S lies on exactly one curve of degree ≤ 12, of degree 12: φ*(D), the pullback of the
  unique cubic D through the 9 points of Δ ∪ T. No curve of degree ≤ 11 contains S. This is forced by the symmetry
  (any 9 points of the u-plane lie on a cubic), so it is not extra structure. The cap-7 witnesses lie on no curve of
  degree ≤ 12.

## 1. Stabiliser (task 1)
- Point invariant: for each P in S, count the lines through P by their size |ℓ∩S|. This splits S into classes of size
  3, 48 and 48. The class of size 3 is Δ.
- Any element of Stab(S) preserves these classes, so it fixes Δ as a set and is monomial. I enumerated all
  6·40·40 = 9600 monomial elements of PGL(3,41); exactly 48 of them preserve S (`a2.py`). The 48 are the even
  permutations combined with diag(1,a,b), a, b ∈ mu4.
- Orbits of tetra(41) on S: 3 + 8×12. G48 merges these into 3 + 48 + 48, which are exactly the three invariant classes.
- The normaliser of G48 is monomial (its Sylow 2-subgroup mu4² fixes exactly Δ) and has order 96 (`norm48.py`). S has
  2 images under it. The second image is the set our pysat run returned first (`p41_g48.txt`, verified by all three
  checkers).

## 2. Curves through the orbits (task 2)
I computed the dimension of the space of degree-d forms vanishing on each set, for d = 1..12 (`a4.py`, `curves.py`).

| set | size | dimension for d = 1..12 |
|---|---|---|
| orbit A = G48·(1:1:2) | 48 | 0,0,0,0,0,0,0,3,9,18,30,43 |
| orbit B = G48·(1:4:17) | 48 | same as A |
| A ∪ B | 96 | 0 up to d = 11; 4 at d = 12 |
| S | 99 | 0 up to d = 11; 1 at d = 12 |

- Each orbit lies on degree-8 curves: the pullbacks φ*(conic) of the conics through its 3 u-points.
- S lies on the unique degree-12 curve φ*(D), where
  D: (u²v + v²w + w²u) + 6(uv² + vw² + wu²) + uvw = 0 (`a5.py`).
- D has 36 points over F_41. Fifteen of them lie in Im φ; T uses 9 of these 15 (Δ plus 2 of the 4 cyclic triples).
- The full pullback φ*(D)(F_41) has 195 points and line intersections between 1 and 9. So S is a subset of about half
  of the points of a degree-12 curve. It is not the whole curve.
- In short, S is a union of 3 invariant curve-pieces (Δ and two octics), or a piece of one degree-12 curve. The degree
  is low only because the symmetry is a degree-4 cover. Nothing beyond the symmetry is visible.

## 3. Recipe (task 3)
S = Δ ∪ φ^{-1}({cyclic orbit of (1:1:16)} ∪ {cyclic orbit of (1:10:4)}), with φ = 4th-power map on coordinates.

Two constraints are worth recording.
- On every line through a vertex, any G_m-invariant set (G_m = mu_m² ⋊ C3) meets the line in multiples of m off the
  vertex.
- So cap K forces m ≤ K − 1 when Δ ⊂ S, and m ≤ K otherwise. The symmetry group is therefore bounded, and the number of
  orbits needed grows like p/(16·something). No closed-form recipe of bounded size can block once p ≳ 66: a
  nontrivial blocking set needs at least 3(p+1)/2 points, and S has 99.

## 4. Family tests (task 4)
**(a) Same recipe transplanted** (same integer representatives, p ≡ 1 mod 4, 13 ≤ p ≤ 397; `transplant.py`):
- It blocks only for p = 13, 17, 29, 41, with caps 6, 9, 9, 5.
- For p ≥ 37 it leaves lines unblocked: 48 at p = 37, 336 at 53, 656 at 61, then growing to 122752 at 397.
- FALSE as a family.

**(b) Whole invariant-curve pullbacks** S = Δ ∪ (φ_m^{-1}(D) ∩ torus), with m = 2, 3, 4 and D a random cyclic conic or
cubic (60 samples per case, 13 ≤ p ≤ 113; `curvefam.py`, `curvefam.log`):
- Cases with zero unblocked lines occur only for p ≤ 37, plus degenerate cases (m = 2 conics containing lines, with cap
  ≈ p) and one case at p = 61 (m = 4 cubic, cap 13).
- For p ≥ 67 the best non-degenerate sample leaves between 32 (p = 73, m = 4 cubic) and 2208 (p = 103) lines
  unblocked.
- FALSE as a family. This matches the heuristic below.

**(c) G_m-invariant SAT search** (G_m = toruscyc:m, order 3m², m | p−1; pysat glucose4; 40–60 s per instance; no proofs;
`gs.py`, `fam.py`, `fam2.py`). The table gives the smallest K found SAT for each p and m. "U" means UNSAT, uncertified,
for that K. "–" means m does not divide p−1. "T" means timeout.

| p | m=2 (A4) | m=3 | m=4 (G48) | m=5 | m=6 | m=7 |
|---|---|---|---|---|---|---|
| 13 | 5 | 5 | 5 | – | 6 | – |
| 17 | 5 | – | 6 (5 U) | – | – | – |
| 19 | 5 | 5 | – | – | 7 (6 U) | – |
| 23 | 5 | – | – | – | – | – |
| 29 | 5 | – | 6 (5 U) | – | – | 7 U |
| 31 | 5 | 6 (5 U) | – | 6 (5 U) | 7 | – |
| 37 | | 5 | 6 (5 U) | – | 7 | – |
| 41 | | – | **5** | 7 (5,6 U) | – | – |
| 43 | | 7 (5,6 U) | – | – | 7 | 7 U |
| 53 | | – | 6 (5 U) | – | – | – |
| 61 | | 7 | 7 (5,6 U) | 7 (5,6 U) | 7 (6 U) | – |
| 67 | | 7 (5,6 T) | – | – | 7 (6 U) | – |
| 71 | | – | – | 7 (5,6 U) | – | 7 U |
| 73 | | T | 7 | – | 7 | – |
| 79 | | T | – | – | 7 | – |
| 89 | | – | 7 | – | – | – |
| 97 | | T | T | – | 7 | – |
| 101 | | – | T | 7 | – | – |
| 103 | | T | – | – | 7 | – |
| 109 | | T | T | – | 7 | – |
| 113–271 | | T | T | T | T (127: U) | – |

Notes on the table:
- Rows 73–271 were run at K = 7 only.
- Runs for p > 271 were stopped. All of them were heading to timeout.
- The p = 41 G48 hit is the only cap-5 point among the p ≡ 1 (mod 4) primes from 17 to 61.

Verification and novelty:
- The K = 5, 6, 7 witnesses at p = 13, 37, 41, 53, 73, 79, 89, 97, 101, 103 and 109 were each re-checked by
  `src/verify.py`, `compute/sweep/verify_pairs.py` and `indep_check.py`. All print OK.
- Every other SAT result passed the solver script's all-lines numpy check.
- None of these improves the repo records: 37 cap 5, 53 cap 6, 79 cap 6, and cap 7 at 73–109 are already there.

**Verdict for task 4:** no bounded-cap family. For p ≳ 110 the G_m searches time out at K = 7 even with 200–2000
orbits. This says nothing about existence; it is a solver limit, not evidence.

## 5. Cap-7 witnesses (task 5)
Script `c7.py`. I checked invariance under every candidate group in the sweep, plus toruscyc:m.

| p | stabilising group found | orbit sizes | lowest curve per orbit | whole S on a curve of degree ≤ 12? |
|---|---|---|---|---|
| 59 | A5 (icosa); also contains A4 | 15, 30, 30, 60, 60 | 5, 6, 6, 6, 6 (60-orbits on a unique sextic each: a member of the invariant pencil) | no |
| 71 | Klein PSL(2,7) | 21, 168 | 6 (21-orbit); 168-orbit on nothing of degree ≤ 8 | no |
| 73 | Hesse order 36 | 9, 9, 18, 36×6 | 3, 3, 5, 6/3/6 (one 36-orbit on a cubic of the Hesse pencil) | no |
| 83 | Singer C19⋊C3 | 19, 57×5 | – | no |
| 97 | Hesse G216 | 9 (inflections), 12 (triangle vertices), 216 (regular orbit) | – | no |
| 109 | Singer C21⋊C3 | 21, 63×6 | 5 (21-orbit); 63-orbits on nothing of degree ≤ 8 | no |

- In every witness the point-profile classes equal the orbits, so no larger stabiliser is visible.
- Small orbits sit on invariant curves (Hesse cubics, the icosahedral sextic pencil), as group theory forces. The bulk
  orbits (60 to 216 points) are generic, and no witness lies on a curve of degree ≤ 12.
- Only the p = 41 set does, because of its mu4² (Fermat-cover) symmetry.

## Heuristic (not proved): why curve families fail
- Let S be a union of bounded-degree curves. A line misses all of them exactly when the Frobenius element of the line
  section has no fixed point on any component. By Chebotarev applied to the family of lines, this happens for a
  positive proportion of lines, unless the joint monodromy group is "intersective" (every element fixes a point in some
  orbit).
- For independent S_d-monodromy components, the missed proportion is about ∏(1 − 1/1! + … ± 1/d!) > 0, so missed lines
  are about c·p².
- The measured fractions (5–35% of lines missed) fit this.
- A bounded-cap family on bounded-degree curves would therefore need intersective joint monodromy. Lines (the triangle)
  are the trivial example, and they give cap p+1. This only restates the difficulty; it gives nothing new on #1159.

## Bottom line
- The p = 41 cap-5 set is completely explained: a G48 = mu4² ⋊ C3 (Fermat 4-cover) symmetric set made of 3 orbits,
  unique up to the normaliser.
- Its symmetry lowers the SAT search from 4436 s to 0.2 s, and this is the useful practical outcome. Searching under
  toruscyc:m is a cheap new spec for the sweep: `gsweep.py` already supports it, but `sweep.py candidates()` never
  calls it.
- The structure does not give an infinite family. The fixed recipe, curve pullbacks and G_m-invariant search all fail
  or time out beyond p ≈ 110.
- No evidence for answer YES to #1159 comes out of this lead.
