# Wave 29: does PG(2,64) have a cap-4 blocking set? (TRIED_LOG id W29-pg64cap4)

Date: 2026-12-12. Question: is c(PG(2,4^k)) = 4 at k = 3? The context is W28-p1-mod3stab Prop 3: a cap-4 family in PG(2,4^k) would be a hard barrier for any mod-3 + counting route.
Inputs read first: OBJECTIVE_1159, BARRIERS_INDEX, TRIED_LOG (W25-nondesarguesian, W28-p1-mod3stab, W15-sq-witnesses, W15-sq-cap4Q25).
Compute: 1 core, nice 19, about 55 CPU minutes in total.
Reviewed adversarially (`review.md`, GO after required edits R1–R7, all applied below). The review also closed the order-19-translation case (§2, review computation).

Labels used below:
- **[SOLID]** proved here, or an exact computation that was checked.
- **[SOLVER]** a solver verdict without a proof certificate.
- **[HEURISTIC]** argued, not proved.
- **[NOT EVIDENCE]** a timeout or a search that was skipped.

## 0. Result

- **No cap-4 blocking set of PG(2,64) was found.** The search covered the group-invariant families listed below, and every model that finished came out INFEASIBLE. Nothing was found, so there is no witness.
- c(PG(2,64)) stays in {4,5}:
  - the lower bound 4 comes from the moments;
  - the upper bound 5 is the stored witness `PG64_c5` from wave 25.
- **Which families are excluded [SOLVER]:**
  - **Singer normaliser Z_4161 ⋊ Z_18.** Every subgroup with at most about 220 point orbits is excluded (110 models).
    - This covers every union of cosets of the Singer subgroups of order 19, 57, 73, 219, 1387 and 4161, with or without Frobenius.
    - Orders 219, 1387 and 4161 are excluded by the window alone (one coset has more than 150 points), and order 73 by the 9-point Baer lines. Only orders 57 and 19 needed computation.
    - It also covers the cosets of the order-19 subgroup combined with any Frobenius power.
    - Of these, 109 of the 109 CP-SAT INFEASIBLE verdicts were re-solved by a second, independent SAT encoding, which agrees on all of them.
    - **Order-19 translations alone (review computation):** no union of any number of order-19 Singer cosets is cap-4 blocking. Reviewer: exhaustive C DFS on the Z_219 reduction, 0 solutions in 15083 nodes, with the PG(2,16) order-13 control recovering {0,7,14}; plus an independent CaDiCaL UNSAT in 25.5 s with x_0 = 1 and no window; no DRAT.
  - **Subgroups of four other groups.** In total 103 models are INFEASIBLE (single solver):
    - the stabiliser of a conic/hyperoval;
    - the diagonal torus (62 distinct partitions from the cyclic groups diag(ζ, ζ^k, 1), plus 2 of order 21);
    - the stabiliser of a Baer subplane PG(2,8);
    - the stabiliser of the Hermitian unital.
- **Left open by this run [NOT EVIDENCE]:** groups of order ≤ 9 (between 237 and 4161 orbits). (The order-19 Singer translations, the closest analogue at q = 64 of the PG(2,16) order-39 construction, were UNKNOWN in this run and are now excluded by the review computation above.)

**ROUTE TO PROOF: no.** This is a data step only. A positive answer would have been a barrier. The negative answer is restricted to symmetric sets and is not a lower bound.

## 1. Setting and window

The constraint on |S| comes from the moments.
- Every plane of order q satisfies Σ_L y_L = s(q+1) and Σ_L y_L(y_L − 1) = s(s−1).
- If 1 ≤ y_L ≤ 4 for every line, then Σ (y−1)(y−4) ≤ 0, which gives s² − 261 s + 16644 ≤ 0.
- Hence **111 ≤ |S| ≤ 150** [SOLID]. At q = 16 the same argument gives 25..44, and the known 39-point cap-4 set lies inside that range.

Two models were used.
- **Singer model** (`scripts/singer64.py`).
  - Points are ω^i for i in Z_4161, built from GF(2^18) with the primitive polynomial x^18 + x^7 + 1; primitivity is asserted in the script.
  - Lines are the translates D + j of the trace-zero set D (|D| = 65). The script checks that D is a planar difference set: every nonzero difference occurs exactly once. It also checks that 2D = D.
  - The collineations used are x ↦ μx + a with μ ∈ ⟨2⟩, a group of order 18. Together with the translations they form the normaliser of the Singer cycle.
- **Coordinate model** (`scripts/coords64.py`).
  - The field is GF(64) = GF(2)[x]/(x^6 + x + 1).
  - Points and lines are normalised triples, 4161 of each. Every line was checked to carry 65 points.
  - A collineation acts as P ↦ M·P^(2^e).
  - Invariant sets were checked in the code:
    - the hyperoval (the conic {(s², st, t²)} plus the nucleus (0,1,0));
    - the Hermitian unital x z^8 + x^8 z + y^9 = 0, with 513 points;
    - the Baer subplane PG(2,8), with 73 points.
  - Every unitary generator was checked to preserve the unital.

The orbit model for a group G is set up as follows.
- There is one Boolean variable per point orbit.
- For each line-orbit representative, 1 ≤ load ≤ 4.
- The total size must lie in [111, 150].
- In pass 2 and in `groups64.py`, the two moment identities are added as redundant constraints: the load is one-hot in {1..4}, s is one-hot over the window, and Σ w·y = 65 s and Σ w·y(y−1) = s(s−1). These identities hold for every point set, so adding them excludes nothing [SOLID].
- The solver is CP-SAT (OR-Tools 9.15) with one worker.

**Positive control [SOLID].** The same Singer orbit encoding, run with plain SAT on PG(2,16) with translations by 7 (the order-39 subgroup), finds a 39-point set with loads in [1,4]. This reproduces wave 25 (`data/control_crosscheck.out`).

## 2. Family 1: subgroups of the Singer normaliser (`singer_models.py`, `singer_pass2.py`)

**Enumeration.**
- Subgroups are given as ⟨x ↦ x+m, x ↦ μx+a⟩, with m | 4161, μ = 2^t for t | 18, and a ranging over Z_{gcd(μ−1, m)}.
- This lists every subgroup of Z_4161 ⋊ Z_18 up to conjugacy by translations, some of them more than once.
- There are 352 generator choices. They give 124 distinct orbit partitions; the other choices are duplicates of these.

| outcome | count | details |
|---|---|---|
| INFEASIBLE (CP-SAT) [SOLVER] | 109 | includes every pure-translation case: order 4161 (1 orbit), 1387 (3 cosets), 219 (19 cosets), 73 (57 cosets), 57 (73 cosets); every case with any Frobenius power and m ≤ 219; ⟨x+219, 512x⟩ (order 38, 146 orbits, 59 s) |
| UNKNOWN [NOT EVIDENCE] | 9 (8 after review) | order-19 translations alone (219 orbits; 60 s + 240 s with moments; **closed negative in review**, see below); m = 1387 with μ = 8, 64, 512 (244 / 463 / 730 orbits); m = 4161 with μ = 2 (237 orbits, 60 + 240 s), μ = 4 (3 lifts, about 463 orbits), μ = 8 (707) |
| skipped (> 800 orbits) | 6 | order-3 Singer subgroup (1387), x ↦ 64x(+a) (1387–1389), the involution x ↦ 512x (2117), the trivial group |

**Cross-check [SOLID as a computation; the verdicts are SOLVER].** All 109 INFEASIBLE models were re-solved with an independent encoding:
- pysat with CaDiCaL 1.5.3;
- a totalizer at-most-4 constraint and one at-least-1 clause per line;
- no window constraint and no moment constraint.

All 109 came out UNSAT. There were no disagreements. No DRAT proofs were produced.

**Order-19 translations alone: closed negative (review computation; exhaustive computation + solver verdict, no DRAT; source `review.md`, row 11 and appendix).** The model ⟨x+219⟩ has 219 cosets, each a 19-arc inside a 57-arc (spectrum {0:3097, 1:893, 2:171}). It reduces to the cyclic problem on Z_219: find X with load(j) = Σ_{c∈X} A[(c−j) mod 219] ∈ [1,4] for all j, where A is the residue histogram of D mod 219 (support 56, nine 2's); translations fix 0 ∈ X. Two methods, both independent of the author's code (own GF(2^18) with x^18+x^5+x^2+x+1):
- (a) exhaustive C DFS (branch on the uncovered line with fewest admissible cosets, sibling exclusion, prune on load ≤ 4): 0 solutions, 15083 nodes, 5.6 s; the tree dies on load/coverage pruning alone, so no union of order-19 cosets of any size is a cap-4 blocking set. Positive control: the same program on PG(2,16) with order-13 cosets (Z_21) finds exactly X = {0,7,14}, the order-39 coset.
- (b) pysat CaDiCaL 1.5.3: per line an at-least-1 clause plus a sequential-counter at-most-4, unit x_0, no window: UNSAT in 25.5 s.

So: no union of any number of order-19 Singer cosets is cap-4 blocking. Reviewer: exhaustive C DFS on the Z_219 reduction, 0 solutions in 15083 nodes, with the PG(2,16) order-13 control recovering {0,7,14}; plus an independent CaDiCaL UNSAT in 25.5 s with x_0 = 1 and no window; no DRAT.

**Geometry of the cosets [SOLID, `data/arcs57.out`].**
- A coset of the order-57 subgroup (57 = q − √q + 1) is a complete 57-arc. Its line spectrum is {0: 2052, 1: 513, 2: 1596}. That these orbits are arcs is classical (Kestenband; Fisher–Hirschfeld–Thas), and is recomputed here.
- A coset of the order-73 subgroup is a Baer subplane PG(2,8). Its line spectrum is {1: 4088, 9: 73}.

Consequences:
- Any union of two 57-arcs automatically has cap ≤ 4. Counting does not exclude pairs, because off-arc points lie on 32 or 36 external lines. Exclusion is by exhaustive direct count (reviewer): all 2628 pairs of order-57 cosets fail to block, each leaving ≥ 912 external lines [SOLID, exhaustive]. (The solver also finds them INFEASIBLE.)
- Pairs of Baer subplanes are excluded already because the Baer lines carry 9 points.

**Comparison with q = 16 [HEURISTIC].**
- In PG(2,16) the cap-4 sets are single orbits of the order-39 subgroup, where 39 = 3·13 and 13 = q − √q + 1. Each is a union of three 13-arcs permuted by an element of order 3 taken from the Baer factor 21.
- At q = 64, the order-3 part already sits in the arc factor 57 = 3·19. So no Singer subgroup has orbits of size 111..150 except the order-57 cosets (taken in pairs, 114), the order-73 cosets (in pairs, 146) and the order-19 cosets (6 or 7 of them, 114 or 133).
- The first two are INFEASIBLE. The third, the model a direct analogy would suggest, was UNKNOWN in this run and is excluded by the review computation above (no union of any number of order-19 cosets blocks).
- With any Frobenius power added it is INFEASIBLE: for example ⟨x+219, 64x⟩ (order 57, 75 orbits) and ⟨x+219, 512x⟩ (order 38, 146 orbits).

## 3. Family 2: subgroups of other overgroups (`groups64.py`)

These runs used 10 s per model (8 s for the Baer and unitary groups), with the moment constraints added.

| overgroup | INFEASIBLE [SOLVER] | UNKNOWN | skipped (> 400 orbits) |
|---|---|---|---|
| conic/hyperoval stabiliser PΓL(2,64) | 25 distinct partitions (listed below) | C21 (201 orbits), C9·⟨σ²⟩, C9·⟨σ³⟩, C7·⟨σ²⟩, C7·⟨σ³⟩, E4·C3 | C9, C7, C5, E2, E4, E8 |
| diagonal torus | 64: 62 distinct partitions from diag(ζ, ζ^k, 1), k = 0..62 (k = 32 duplicates one of them; 69–131 orbits; every cyclic subgroup of order 63 of the torus is conjugate to some diag(ζ, ζ^k, 1)), plus diag(ζ³, 1, 1) and diag(ζ³, ζ³, 1) | – | – |
| Baer PG(2,8) stabiliser PΓL(3,8) | 8: T49, T49·C3, T49·S3, T49·S3·⟨x^8⟩, T49·C3·⟨σ⟩, C7×C7·⟨σ⟩, a Sylow-2 subgroup generated by GF(8)-elations, a group of elations with axes through a common point | C7(diag(w, w², w⁴))·C3 (201) | – |
| unitary PΓU(3,8) | 6: C63, C63·⟨σ⟩, C63 + an involution swapping x and z, the group generated by three unitary unipotents, alone, with C7 and with C9 (8 more generator choices duplicate these) | – | C9×C9 (521), one unipotent involution (1057) |

The 25 INFEASIBLE conic cases are:
- the cyclic groups C63 and C65, each alone and C63 with Frobenius σ, σ², σ³;
- C21, C9 and C7 with σ (and C21 also with σ², σ³);
- C13;
- the Frobenius-dihedral groups;
- the elementary abelian translation groups E16 and E32 on the conic, E8·C7, and E64⋊C7 and E64⋊C3 (the generators named E4+C7 / E8+C3 generate the full translation group);
- PGL(2,8), PGL(2,4), PGL(2,4)·⟨σ⟩ and PGL(2,2)·⟨σ⟩;
- the dihedral groups D126, D42, D18 and D14·⟨σ³⟩.

Notes on this table:
- The torus run was stopped before the remaining order-21 subgroups diag(ζ³, ζ^{3k}, 1) and the torus ⋊ Frobenius groups. These are not tried.
- None of the family-2 verdicts was re-solved by a second solver; they are single-solver CP-SAT verdicts.
- **Hyperoval unions [SOLID, elementary].** No union of two hyperovals is a blocking set. The 2016 lines external to O₁ would have to be secants of O₂. But the points of O₂ ∖ O₁ cover at most 16·|O₂ ∖ O₁| ≤ 1056 of these lines (each point lies on 32 external lines of O₁, and each such secant contains 2 of these points).
- Sets invariant under the full hyperoval stabiliser, or under its large subgroups listed above, are INFEASIBLE.

## 4. What this does and does not say

- It does **not** say that c(PG(2,64)) = 5. Only symmetric sets are excluded, and nothing is certified by DRAT.
- Groups of order ≤ 9 were barely touched:
  - 8 Singer-normaliser models (after the review closed the order-19 translations) and 7 coordinate models are UNKNOWN;
  - every group of order 2 or 3 was skipped.
- In PG(2,16), cap-4 sets occur already under groups of order 4 (wave 25: 225/225 semilinear groups of order 4). At q = 64, groups of order ≤ 9 would carry 450 or more orbits, which is the region where CP-SAT times out here.
- [HEURISTIC] At q = 16 the cap-4 sets sit inside very structured families, and the analogous structured families at q = 64 are all INFEASIBLE. Taken alone, that pattern points toward "c(PG(2,64)) = 5", not toward a cap-4 family over 4^k. The pattern is weak: it rests on 1 order, and the largest search space (small groups) is untouched. It is marginally stronger now that the order-19 case is closed.
- Relevance to W28 Prop 3: no barrier was produced. A mod-3 + counting route is still not shown to be blocked over PG(2,4^k), k ≥ 3. It remains blocked by PG(2,16) itself (Prop 3, which only needs one plane of order ≡ 1 mod 3).

## 5. Files

- `scripts/singer64.py`: GF(2^18), the difference set D, the self-checks.
- `scripts/singer_models.py`: pass 1 (60 s per model).
- `scripts/singer_pass2.py`: pass 2 for UNKNOWN models, with moment constraints (240 s if ≤ 300 orbits, else 60 s).
- `scripts/control_crosscheck.py`: the PG(2,16) control and the 109-model independent SAT cross-check.
- `scripts/arcs57.py`: spectra of the order-57 and order-73 cosets.
- `scripts/coords64.py`: the coordinate model.
- `scripts/make_inc64.py`: regenerates `data/inc64.pkl` (not stored; about 5 s).
- `scripts/groups64.py`: family 2.
- `data/*.jsonl`, `*.log`, `*.out`: all verdicts. `SHA256SUMS` covers scripts/ and data/.
- The order-19 closure is a review computation; its method is described in `review.md` (row 11 and appendix); its code is not stored here.

Reproduce, from `scripts/`:
- `python3 singer64.py`
- `python3 singer_models.py 800 60 ../data/singer_models_pass1.jsonl`
- `python3 singer_pass2.py ../data/singer_models_pass1.jsonl ../data/singer_models_pass2.jsonl 240 60`
- `python3 control_crosscheck.py`
- `python3 make_inc64.py`
- `python3 groups64.py 10 400 OUT conic torus`, then `python3 groups64.py 8 400 OUT baer unitary`

Novelty: no PG(2,64) cap-4 search was found in the repo. Illés–Pisinger, which may contain q = 64 data, is still unread (W25-lit).

## TRIED_LOG entry draft

```
### W29-pg64cap4 — Cap-4 blocking sets in PG(2,64): group-invariant exhaustive families
- **Wave / dir:** wave 29, 2026-12-12_wave29_pg64cap4 (memo.md, scripts/, data/, review.md)
- **Direction:** data (test of c(PG(2,4^k)) = 4 at k = 3, as a barrier for the W28-p1 Prop 3 mod-3 + counting route)
- **Method & exact parameters:** window 111 <= |S| <= 150 from the two moments. (1) Singer model of PG(2,64): GF(2^18) with x^18+x^7+1, trace-zero difference set D (planarity and 2D = D asserted); all subgroups <x+m, 2^t x + a> of Z_4161 x| Z_18 (m | 4161, t | 18, a mod gcd(2^t-1, m)): 352 choices, 124 distinct orbit partitions; orbit model with 1 <= load <= 4 and the size window, CP-SAT with 1 worker, 60 s per model; UNKNOWN models re-run with the moment identities as redundant constraints (240 s if <= 300 orbits, else 60 s); every INFEASIBLE model re-solved with pysat CaDiCaL 1.5.3, totalizer encoding, no window. Positive control: the same encoding finds the 39-point order-39-coset cap-4 set of PG(2,16). (2) Coordinate model (GF(64), x^6+x+1), 8-10 s per model with the moment constraints: subgroups of the conic/hyperoval stabiliser (C63, C65, C21, C13, C9, C7, C5, E2..E32 translations on the conic, E64⋊C7 and E64⋊C3 (the generators named E4+C7 / E8+C3 generate the full translation group), PGL(2,8), PGL(2,4), PGL(2,2), dihedral, with Frobenius powers), torus groups diag(z, z^k, 1) (62 distinct partitions; every cyclic order-63 torus subgroup is conjugate to one) plus diag(z^3,1,1) and diag(z^3,z^3,1), Baer PG(2,8) stabiliser subgroups (T49 with C3/S3/Frobenius, C7xC7.<sigma>, GF(8)-elation groups), Hermitian-unital subgroups (C63, C63xC9, unipotent subgroups with C7/C9, Frobenius, swap). Spectra of the order-57 coset (57-arc: 0/1/2 = 2052/513/1596) and the order-73 coset (Baer: 1/9 = 4088/73).
- **Outcome:** No cap-4 set found. Singer normaliser: 110 excluded (109 CP-SAT + CaDiCaL; order-19 translations by the reviewer's exhaustive DFS + CaDiCaL), 8 UNKNOWN (m = 1387 with mu = 8, 64, 512; mu = 2, 4, 8 on the full cycle), 6 skipped (> 800 orbits: order 3, x -> 64x, x -> 512x, trivial). Order-19 translations (review computation): no union of any number of order-19 Singer cosets is cap-4 blocking. Reviewer: exhaustive C DFS on the Z_219 reduction, 0 solutions in 15083 nodes, with the PG(2,16) order-13 control recovering {0,7,14}; plus an independent CaDiCaL UNSAT in 25.5 s with x_0 = 1 and no window; no DRAT. So every union of Singer-subgroup cosets is excluded for every subgroup order >= 19, with or without Frobenius (orders 219, 1387, 4161 by the window alone, 73 by the 9-point Baer lines); pairs of 57-arcs never block (exhaustive: all 2628 pairs leave >= 912 external lines) and pairs of Baer subplanes never block. Coordinate families: 103 INFEASIBLE (single solver: conic 25, torus 64, Baer 8, unitary 6), 7 UNKNOWN, 8 skipped. Elementary: no union of two hyperovals blocks. c(PG(2,64)) stays in {4,5}. Reviewed adversarially (review.md): GO after R1–R7 (label/typo fixes; order-19 case closed by the reviewer). ROUTE TO PROOF: no.
- **Why it stopped:** budget (75 CPU-minute cap, 1 core); small groups (order <= 9, >= 237 orbits) time out under CP-SAT.
- **Untried variants:** a DRAT-producing re-run of the order-19 translation model (closed in review without a certificate); groups of order 2..9 (local search for feasibility, cube-and-conquer for exclusion); the remaining torus groups (order 21, torus x| Frobenius); the PG(2,16) semilinear groups of order 4 lifted to q = 64 ((x,y) -> (a x^s, b y^s)); a DRAT re-run of the 109 + 103 INFEASIBLE models; c(PG(2,256)) by the same Singer method; read Illés–Pisinger for q = 64.
```
