# Wave 38 — Pencil-uniform (1..4)-sets: a restricted-shape stepping stone

Lens: prove, for large primes p, that PG(2,p) has no (1..4)-set S with a point O whose pencil is
(almost) uniform, using the per-direction identity, graph-like pieces over the pencil, and the
Rédei / Lovász–Schrijver / Blokhuis–Ball–Brouwer–Storme–Szőnyi / Gács direction spectrum; certify with DRAT.

Status: research memo, reviewed (review.md); NO-GO as a route to proof: characteristic-blind structure theory for one zero-variance pencil profile plus DRAT certificates at q = 7, 8 only (q = 11 undecided). Review edits 1–9 applied.

Origin: the lens is the "pencil-uniform subproblem at the window centre" of **W33-synthesis §2** (shapes A/B, the
per-direction identity, Rédei/Gács direction spectra, the C = 5 falsity at p = 11, shape A UNSAT at q = 7 without proof
logging). W33's untried variant (2), certified shapes A/B for p = 11..23, was **not** attempted here; this memo works
on a different shape (U3, s = 2q+3) and certifies only q = 7, 8.

**Outcome in one line.** The restricted theorem is **not proved**. The pencil-uniform shape (U3) has an
exact structure theory (Section 2, solid): O ∈ S, |S| = 2q+3 (the centre of the window), all
D = 3q+1 defect lines, 2q of them off the pencil, a defect in every parallel class when 3 ∤ q, an exact
per-direction identity R(m) = 4q − 2e(m), mean-uniform pencils at *every* other point, and an exact
F_3 reformulation. But none of it uses that q is prime, and the direction-spectrum tools cannot act
(Section 4: every graph piece determines nearly all directions automatically). Certified data: U3 is
impossible at q = 7 and q = 8 (DRAT). It exists at q = 4, 5, 9. q = 11 was not decided in budget,
q = 13 follows from c(PG(2,13)) = 5, q = 17 was not attempted, and the q = 27 positive control was not
found in budget (relabelled after review: U3 at q = 27 is of unknown existence, since no U3 set is known there; the known
q = 27 cap-4 set is the two-graph shape B set of W25/W33, so q = 27 is not a positive control). The C = 5 analogue holds at p = 11: a (1..5)-set with all 12 pencil lines of load 3 exists.

Notation: q is the order, p means q prime; n_L = |S ∩ L|; t_k = #{lines of load k}; s = |S|;
O = (0:1:0). The lines through O are the verticals x = c and l_inf. Slope m means the parallel class
through (1:m:0). A = S minus l_inf (affine part).

## 1. Variants

- **U3**: every line through O has load exactly 3.
- **U3m1**: all lines through O but one have load 3.
- **U23**: every line through O has load in {2,3}.
- **U34**: every line through O has load in {3,4}.
- **Uk:K**: every line through O has load exactly K (used for the C = 5 check).

## 2. Structure of U3 (all statements SOLID, elementary; checked on every example in `out/analyze_*.txt`)

**2.1 Window and size.** For a (1..4)-set, Σ(n−1)(n−4) ≤ 0 gives
s² − (4q+5)s + 4(q²+q+1) ≤ 0, so s ∈ [(4q+5 − √(24q+9))/2, (4q+5 + √(24q+9))/2]
(`scripts/moments.py`: q = 11 → [17,32], 13 → [20,37], 17 → [27,46]).

In U3, if O ∉ S then s = 3(q+1), which exceeds the upper end for q ≥ 7. So **O ∈ S and s = 1 + 2(q+1) = 2q+3**.
This is the integer next to the window centre 2q+2.5.

**2.2 Defect count.** With D = t2 + t3, the moment identities give 8D = 24q+9 − (2s−4q−5)². (This identity is **W1-A03-T1**.) At s = 2q+3
this is D = 3q+1, the maximum possible. The q+1 pencil lines are defects (load 3), so exactly
**2q defect lines avoid O** (set 𝒟; d2 + d3 = 2q by load). Moreover t3 = d3 + q + 1,
3 t4 = q² − d3 and t1 = q² − 2q − t4.

**2.3 Mean-uniform pencils everywhere.** Use Σ_{L∋P} n_L = s + q·[P∈S], and remove the line PO (load 3):
- For P ∈ S∖O, the other q lines have average load exactly 3: **a'_4 = 2a'_1 + a'_2**, and
  3a'_1 + 2a'_2 + a'_3 = q. In particular a'_1 ≤ q/3 tangents pass through P.
- For P ∉ S, the other q lines have average load exactly 2: **b'_1 = b'_3 + 2b'_4**, and
  b'_2 + 2b'_3 + 3b'_4 = q.

So uniformity at one point forces the zero-mean-deviation condition at every point.

**2.4 Mod 3 (needs 3 ∤ q).** (This is the W1-A03-T1 / W1-A05 mod-3 pencil identity, specialised; see also W28-p1.) From 2.3, 2a'_2 + a'_3 ≡ q and b'_2 + 2b'_3 ≡ q (mod 3), and both are nonzero.
So **every point P ≠ O lies on δ(P) ≥ 1 lines of 𝒟**. Every 𝒟-line meets every line L ∋ O in a point
other than O, so **Σ_{P∈L∖O} δ(P) = 2q for each of the q+1 lines L through O**. In particular every parallel
class (L = l_inf) holds e(m) ≥ 1 defects, with Σ_m e(m) = 2q.

Counting pairs of 𝒟-lines gives Σ_{P≠O} δ = 2q(q+1) and Σ δ² = 6q², so, with q²+q points P ≠ O, Σ(δ−2)² = 6q² − 8q(q+1) + 4(q²+q) = **2q² − 4q** (corrected in review;
checked: 16, 30, 126 at q = 4, 5, 9).

A point with δ(P) = 1 lies on a defect line whose load is fixed by q mod 3 and by whether P ∈ S:
- q ≡ 1: load 3 if P ∈ S, load 2 if P ∉ S.
- q ≡ 2: the reverse.

**2.5 Exact F_3 reformulation.** Dualise. The lines not through O form an affine plane AG. 𝒟 becomes 2q points
with weights w = n−1 ∈ {1,2}. Put g = ε·w with ε ≡ q (mod 3), and G(ℓ) = Σ_{y∈ℓ} g(y) ∈ F_3 for the affine
lines ℓ (= points P ≠ O). Then U3 is equivalent to the following three conditions:
- (a) G(ℓ) ∈ {1,2} for every ℓ.
- (b) every parallel class contains exactly two ℓ with G = 2.
- (c) for every point x, N2(x) := #{ℓ ∋ x : G(ℓ) = 2} is ≤ 4, and N2(x) ≠ 0 when q·g(x) ≡ 2.

Here S = {O} ∪ {P : G(P*) = 2}. The congruence N2(x) ≡ 1 + q·g(x) is automatic. So the integer
constraint N2 ≤ 4 carries the content; the sparsity |supp g| = 2q is a consequence of (a)–(c) through the moments,
not an extra constraint (corrected in review).

The Fourier/slice view of (b) recovers exactly g = ε(N2 − 1). This is circular, as expected from
the wave-28 mod-3 row (W28-p1-mod3stab). The support 𝒟* is an affine blocking set of size 2q, one more
than Jamison's 2q−1. Such sets are abundant (a line plus any transversal of the other parallel lines),
so Jamison / Brouwer–Schrijver gives no rigidity.

**2.6 Per-direction identity.** For slope m let n_b be the affine loads. Let D(m) = #{b : n_b ≥ 1} and
R(m) = Σ n_b(n_b−1) (ordered collinear pairs of A in direction m). Since Σ n_b = 2q:

  **D(m) = 2q − R(m)/2 + Σ_b C(n_b−1, 2)**.

Here D(m) is the number of lines *hit*, which is not W33's definition. With **W33-synthesis §2's definition
D(m) = #{lines of slope m with affine load in {2,3}}** (defect lines), the identity D(m) = 2q − R(m)/2 holds for every
slope in U3 (re-derived in review for both kinds of slope: 2q − R/2 = e(m)) and is equivalent to R(m) = 4q − 2e(m)
below. So this section restates W33's identity in U3; it does not refute or correct it. (An earlier draft claimed that
"all n_b ≤ 2 never occurs in U3 for q ≥ 7"; that is unproved, since t4(m) ≥ (q − 2e(m))/3 gives it only when
e(m) < q/2, and it is withdrawn.) In U3, D(m) = q for the q−2 slopes with (1:m:0) ∉ S, and
a direct count for the other two gives the same formula:

  **R(m) = 4q − 2e(m) for all q slopes**, with Σ_m R(m) = 4q(q−1) and Σ_m e(m) = 2q.

This was checked exactly on q = 4, 5, 9 (`out/analyze_q*.txt`). The identity fails for the C = 5 example,
as it should. Fourier form: Σ_{t≠0} |Â(t·v_m)|² = 2q(q − e(m)) on each ray, and Â vanishes on the
vertical ray.

## 3. Computation (`scripts/`, `out/sat_results.txt`)

**3.1 Symmetry breaking (solid).** Collineations fixing O act 3-transitively on the pencil. The maps
(x,y) ↦ (x, by+d) and (x,y) ↦ (x, y+cx) fix every line through O. Two normalisations follow:
- **Scheme A**: (0,0), (0,1), (1,0) ∈ S. This needs x = 0 to carry ≥ 2 and x = 1 to carry ≥ 1 affine points.
  For U23, x = 0 is chosen of load 3; the all-load-2 cases are separate.
- **Scheme B (U3)**: S ∩ {x=0} = {O,(0,0),(0,1)} and S ∩ l_inf = {O,(1:0:0),(1:1:0)}. The stabiliser of
  O, x = 0 and l_inf is (x,y) ↦ (ax, by+cx+d), and it is sharply 2-transitive on both pairs.

The encoding is sequential-counter cardinality, the solver is CaDiCaL with a DRAT proof checked by
drat-trim, and SAT models are re-verified independently (`decode.py`).

**3.2 Results** (one core, nice 19):

| q | U3 | U3m1 | U23 | U34 |
|---|---|---|---|---|
| 4 | SAT (11 pts) | – | – | – |
| 5 | SAT (13) | SAT | SAT | SAT |
| 7 | **UNSAT, s VERIFIED** | **UNSAT, s VERIFIED** | SAT (O ∈ S); O ∉ S: all-2 case **UNSAT VERIFIED**, rest unknown 60 s | s = 17 **UNSAT VERIFIED**; s = 18..23 unknown (60 s each) |
| 8 | **UNSAT, s VERIFIED** (81 s + 117 s check, scheme A; review: scheme B 3.7 s, drat-trim 3.1 s) | – | unknown 60 s | unknown 60 s |
| 9 (control) | SAT (21 = 2q+3; e(m) = 2 for all m) | SAT | SAT | SAT |
| 11 | unknown: CaDiCaL 300 s, CP-SAT 240 s, scheme-B cubes 60 s each; review scheme B 240 s: unknown | – | – | – |
| 13 | no: there is no (1..4)-set at all (c(PG(2,13)) = 5, `paper/pg13`) | no | no | no |
| 17 | not attempted (the repo estimates q = 17 cap-4 as infeasible) | | | |
| 27 | existence unknown (no known U3 set; not a positive control): not found in 150 s plain; Frobenius-invariant 120 s CaDiCaL / 150 s CP-SAT | | | |

- **C = 5 analogue at p = 11 is false, as announced** (a repeat: W33-synthesis already reports shape A SAT at (11,5)). A (1..5)-set of 25 points has all 12 lines through O
  of load 3 (SAT, 1 s, verified; `out/q11_C5_Uk-3_O1.set`).
- None of the 60+ known minimal witnesses in the repo (q = 7, 8, 9, 11, 16, 27; the cap-5 sets at 13, 17, 19)
  has a U3 point (`out/profiles.txt`). Only five q = 9 sets have U23 points. These witnesses are near the
  window's lower end, not its centre.
- Hardness: CDCL fails at q = 11 within minutes, while q = 7, 8 close in seconds. This is consistent with
  2.4: the obstruction is a mod-3 counting fact, which resolution handles badly.

## 4. Why the direction spectrum cannot act here (lemma SOLID, barrier HEURISTIC)

**Graph-like pieces.** A has two points per vertical. Each of the 2^q splits A = Γ_f ⊔ Γ_g gives graphs of
functions f, g. Γ_f contains no line (load ≤ 4 < p), so f is non-linear. Rédei / Lovász–Schrijver then give
|D_f| ≥ (p+3)/2 automatically, and Gács gives |D_f| ≥ 2(p−1)/3 + 1 or = (p+3)/2.

**Lemma 4.1 (solid; not new: this is W34-c3 (2026-12-12_wave34_c3_direction_load_tradeoff) Lemma 3(b), same proof by orientations).** Let G_m be the multigraph whose vertices are the lines of slope m and whose edges are
the columns (joining the lines through a column's two points). Slope m is undetermined by some split iff
every component of G_m is unicyclic. The good splits are then exactly the 2^{#components} orientations with
in-degree 1. Since a 4-line has 4 points, every slope with a line of ≥ 3 affine points is determined by Γ_f
or by Γ_g, for every split.

**Lemma 4.2 (true but vacuous, U3: weaker than Rédei).** Let ν(f) be the number of undetermined slopes of a piece. Then
ν(f) ≤ p/2 + 5, using a'_1 ≤ p/3 from 2.3 and t1(m) ≥ 2p/3 − e(m).

This only *upper*-bounds ν, as Rédei does (|D_f| ≥ (p+3)/2 gives ν ≤ (p−3)/2, corrected in review; so Lemma 4.2 is vacuous). So the two are compatible, and no contradiction
can come from the spectrum unless one proves a piece with ν ≥ (p−1)/2. Data: max_f ν(f) = 1 at q = 5 and 9
(U3), and 1 at p = 11 (C = 5 example), against the (q−1)/2 needed. This is the same situation as W31-directions
(ν ≤ 3 on prime witnesses; the needed lemma is circular).

**Rédei polynomial.** For each slope off S, H_m(T) = (T^p − T)·K_m(T)³·E_m(T) with deg E_m ≤ 2e(m). This is a
"cube up to a short factor" structure, but it lies in the excess-p regime. That is the W16 "2/3 barrier"
(Rédei discriminant vacuous in the cap-4 window), not a lacunary polynomial.

## 5. Variants: theory

- **U3m1**: s = 2q+3 + (n0 − 3) ∈ {2q+1, 2q+2, 2q+4}, and O ∈ S for q ≥ 11. The structure of Section 2 holds up
  to O(1) corrections. The defect weights on points of the exceptional line are shifted by n0 − 3 (mod 3).
- **U23 (O ∈ S)**: s = q + 2 + k3 with k3 ≥ s_lo − q − 2 ≈ q + ½ − √(6q). So U23 with O ∈ S is "U3 minus
  O(√q) load-2 lines", sizes 2q+3 − O(√q).
- **U23 (O ∉ S)**: s = 2q + 2 + k3 with k3 ≲ √(6q): almost all pencil loads are 2, at the centre.
- **U34 (O ∈ S)**: s = 2q + 3 + k4 with k4 ≤ (√(24q+9) − 1)/2. The mod-3 forcing of 2.4 is lost on points of
  load-3 pencil lines when k4 ≡ q (mod 3). This is the weakest variant.

## 6. How far from general

Even a proved U3 theorem covers one pencil profile out of many. At the centre s = 2q+3, a point P ∈ S has
any profile (a1..a4) with a2 + 2a3 + 3a4 = 2q + 2. U3 is the unique zero-variance profile. The variants
cover variance O(√q) (U23, U34) and O(1) (U3m1). A general (1..4)-set need not have *any* low-variance point.
On the repo's witnesses, pencil variances are Θ(1) per line and the minimal sets sit away from the centre.
So the remaining profiles are all those with Σ_{L∋O}(n_L − 3)² ≥ ω(√q) at every point, which is essentially
the whole problem. Section 2.3 shows that U3 at one point already forces mean-uniformity everywhere. This
makes U3 a genuinely special subclass rather than a generic intermediate step.

## 7. Labels

- **Solid**: 2.1–2.6 (2.2 identity = W1-A03-T1; 2.6 restates W33's identity); Lemma 4.1 (= W34-c3 Lemma 3(b)); Lemma 4.2 (vacuous); the symmetry schemes; the DRAT results (q = 7: U3, U3m1, U34 s = 17,
  U23-all-2 with O ∉ S; q = 8: U3); the SAT witnesses (q = 4, 5, 9; C = 5 at p = 11).
- **Heuristic**: "the direction spectrum cannot be the missing step for U3"; "the U3 obstruction at
  q = 7, 8 is mod-3 counting".
- **Refuted**: any C = 5 version (false at p = 11; repeat of W33-synthesis). (The earlier label "D(m) = 2p − R(m)/2
  refuted" is withdrawn: with W33's definition of D(m) the identity holds in U3.)
- **Open**: U3 at q = 11, 16, 17, 19, …; U3 at q = 27 (existence unknown).

Novelty: the U3 structure package (2.3 everywhere-mean-uniformity, the F_3 dual form 2.5) and the DRAT certificates
are not found in the repo / literature read; 2.2 and 2.4 are W1-A03-T1 (and W28-p1 Prop 1 / W1-A05); 2.6 is W33's
identity; Lemma 4.1 is W34-c3 Lemma 3(b).

## 8. Files

All under this directory:
- `scripts/plane.py`: GF(q) for q = 4, 8, 9, 16, 25, 27 and primes; PG(2,q).
- `scripts/pu_cnf.py`: CNF builder (variants, schemes A/B, cubes, Frobenius restriction).
- `scripts/run_case.sh`: solve, run drat-trim, decode.
- `scripts/pu_cpsat.py`: CP-SAT with the redundant pencil identities.
- `scripts/decode.py`: model check.
- `scripts/analyze_u3.py`: profiles, identity check, direction spectrum of all splits.
- `scripts/profiles.py`: pencil profiles of the repo witnesses.
- `scripts/moments.py`: window.
- `scripts/pu_anneal.py`: annealing (weak; it fails even at q = 9).
- `out/`: verdict table, witness sets, analyses.

Total compute: about 40 CPU-minutes.

## TRIED_LOG entry draft

### W38-pencil-uniform-c4 — Pencil-uniform (1..4)-sets (all lines through O of load 3) and variants U3m1/U23/U34
- **Wave / dir:** wave 38, `2026-12-12_wave38_pencil_uniform_c4/`
- **Direction:** NO (lower bound), restricted shape / stepping stone
- **Method & exact parameters:**
  - Moments and per-point pencil identities.
  - Mod-3 defect structure (3 ∤ q) and the exact F_3 dual reformulation.
  - Per-direction identity (W33-synthesis, with W33's D(m) = #defect lines of slope m), equivalent to R(m) = 4q − 2e(m) in U3.
  - Graph-piece direction spectrum: all 2^q splits; Lemmas 4.1 and 4.2.
  - CaDiCaL + drat-trim with symmetry schemes A/B; CP-SAT with the redundant pencil identities.
  - Range q = 4..11, 27; one core, about 40 min.
- **Outcome:**
  - SOLID: U3 forces O ∈ S, s = 2q+3, t2+t3 = 3q+1 with 2q off-pencil defects, and mean load 3/2 on every
    other pencil.
  - SOLID (3 ∤ q): every point ≠ O is on a defect line; Σ e(m) = 2q with e(m) ≥ 1; R(m) = 4q − 2e(m).
  - DRAT: U3 UNSAT at q = 7 and 8; U3m1 UNSAT at q = 7.
  - SAT: U3 at q = 4, 5, 9; C = 5 analogue SAT at p = 11.
  - Undecided: q = 11 (300 s; review scheme B 240 s). U3 at q = 27: existence unknown (not a control). q = 17 not attempted.
  - C = 5 at p = 11 repeats W33-synthesis; W33 untried variant (2) (certified shapes A/B, p = 11..23) remains untried.
  - The direction spectrum is vacuous here: pieces are non-linear graphs with ν ≤ 1 observed, while a
    contradiction needs ν ≥ (p−1)/2 and Rédei gives ν ≤ (p−3)/2.
  - Nothing uses primality. ROUTE TO PROOF: no.
- **Why it stopped:** the restriction yields exact structure but no prime-using step. The obstruction at
  q = 7, 8 looks like mod-3 counting, and the direction tools only upper-bound ν.
- **Untried variants:**
  - Decide U3 at q = 11, 16, 17 with a pseudo-Boolean / cutting-planes solver (mod-3 counting is hard for
    resolution). Or use a custom search over the dual F_3 form (2.5), branching on the 2q defect lines.
  - Positive control at q = 27 with a larger group (e.g. Frobenius × a translation group).
  - "U3 at two points".
  - Classify the affine F_3-weighted blocking sets of size 2q with all line sums nonzero and conditions
    (b) and (c) for prime q.
