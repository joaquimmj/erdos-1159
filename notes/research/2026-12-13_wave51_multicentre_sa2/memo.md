# Wave 51: the joint multi-centre relaxation R(7, C, 2) at k = 2 and k = 3, with stronger encodings and a degree-2 product LP

Status: research memo, reviewed (review.md); partial negative result (Lemma M solid, 1/16 profile cubes of R(7,{O,A},2) closed with VeriPB, the degree-2 product LP (SA level 1 plus pairwise products of centre-line bounds) is feasible even for the exact q = 7 problem, so no certificate in this LP cone), NO-GO as a route; review edits R1–R8 applied.

Direction: NO (lower bound), restricted shape U2 (≡ U3 by W45 Lemma P).
Lens: decide the tier-2 cells that W48 left open, R(7, {O, A}, 2) and R(7, {O, A, B}, 2) (triangle). Use stronger
encodings (native PB cardinality reasoning in RoundingSat, redundant counting identities, cube-and-conquer) and a
degree-2 product LP (SA level 1 plus pairwise products of centre-line bounds). (An earlier draft called this LP "Sherali–Adams level 2"; it is not: SA level 2
multiplies constraints by x_a·x_b and gives degree 3.) This executes the W48 untried variants "tier 2 at k = 2, 3
with a stronger encoding" and "SA on centre-line pairs". If UNSAT, certify, then test q = 11, 13.
Kill: SAT at q = 11 with k ≤ 3.

Labels: **solid** = proof, or a solver verdict with a re-checked model (SAT), or an UNSAT verdict certified by
VeriPB; **numerical** = solver verdict without a certificate; **heuristic**; **refuted**.
Novelty phrase: "not found in the repo / literature read".
Compute: about 55 CPU-minutes over about 75 wall-minutes, at most 2 processes, nice 19. The machine was shared
(load average ≈ 10 on 4 cores), so the wall-clock time limits below correspond to roughly 1/3 of that in CPU time.

## 0. Summary

1. **Monotonicity (solid, §1).** R(q, C ∪ {B}, d) ⊆ R(q, C, d). So R(7, triangle, 2) UNSAT would follow from
   R(7, {O, A}, 2) UNSAT, and k = 2 is the cell to decide. Both centre configurations are single orbits under the
   stabiliser of O (which preserves U2).
2. **The degree-2 product LP (SA level 1 plus pairwise products of centre-line bounds) gives no certificate here (solid as an LP fact, numerical LP).** The LP with variables x_a, z_ab, McCormick,
   level-1 products x_a·g, (1 − x_a)·g with every centre-line bound, level-2 products g·h for every pair of
   centre-line bounds (including g·h on the same line, i.e. the line's own second moment), U2 equalities
   multiplied by x_a, and the tier-2 far aggregates is **feasible** for k = 1, 2, 3, and even for the **exact**
   q = 7 U2 problem (all 57 lines exact; 24 975 rows, HiGHS 184 s). So no certificate in this degree-2 LP cone
   exists. The LP points are not PSD as moment matrices (minimum eigenvalue about −1.5), so the LP alone says
   nothing about Lasserre/SOS in general. The reviewer added a PSD 58×58 moment matrix (Clarabel): the result is
   `optimal_inaccurate`-feasible for k = 2 and for the exact problem (numerical only). Precedents: W5-sdp (R2/R2+
   Lasserre already feasible for the unrestricted problem at q = 7..19), W26-arith-momentLP, W33-sdp-prime-axioms;
   this is a U2-restricted variant of W5-sdp. A short LP certificate in this family would need degree ≥ 3 (cubic
   lifts, ≈ 3·10⁴ extra variables at q = 7) (heuristic).
3. **k = 2, cube-and-conquer on the pencil profile at A (16 profiles).**
   - Cube 0 (A also U2, i.e. profile (x_A; a) = (0; 0,8,0,0)): **UNSAT, VeriPB-certified** (RoundingSat 67 s,
     proof 182 MB, an upper bound on certificate size; VERIFIED in 4.7 s). An independent CP-SAT model refutes the
     same cube in about 9 s (reviewer, uncertified). Cube 0 is the only cube closed; it is not shown to be the
     easiest.
   - Cube 1 (0; 1,6,1,0) and cube 15 (1; 2,1,1,4): TIMEOUT at 420 s wall (≈ 140 s CPU).
   - The other 13 cubes were not finished (killed at the budget).
   So **k = 2 at tier 2 remains undecided at q = 7**; one of 16 profile cubes is closed.
4. **SAT hunts (numerical).** CP-SAT (W48 encoding, one worker, 900 s wall) is UNKNOWN on R(7, triangle, 2) and on
   R(11, triangle, 2); CP-SAT on the q = 11 cube 0 of k = 2 (both O and A U2) is UNKNOWN at 600 s. **The kill condition
   (SAT at q = 11 with k ≤ 3) was not triggered, and was not refuted either.**
5. **Slack grows with q (solid, enumeration).** At k = 2 a point P off the line OA has q − 1 far lines. The number
   of admissible bad tier-2 far-load multisets at such a point is 5–8 at q = 7 and 29–45 at q = 11
   (out/badms_k2_q*.txt; the reviewer's enumeration also gives 53–82 at q = 13), against 0 for the single centre
   at tier 3 (W48 Lemma E; note this comparison mixes tier 2 with tier 3). Any k = 2 certificate at q = 7
   therefore has to be global over the points, not a per-point exclusion. *Heuristic:* the same certificate is
   weaker by a factor of ~5 at q = 11 (the count of bad multisets does not measure certificate strength).
6. **The key question.** "Is there a bounded-k local certificate at primes that fails at q = 9?"
   - Every relaxation here is implied by the exact problem. So *any* certificate fails at q = 9 for free, because
     U2 sets exist there (W48 controls). Failing at q = 9 is not evidence of arithmetic.
   - The relaxation sees q only through counts (s = 2q + 2, pencil sizes, the window [1, 4]). The data so far
     show that the tier-2 per-point slack *increases* with q. A bounded-k certificate valid for all primes would
     have to get stronger as q grows, while its local ingredients get weaker.
   - At q = 7 the only candidate (k = 2, tier 2) is still open (1/16 cubes closed). The certificate for cube 0
     involves all 57 points. Nothing here is local in the sense needed (a configuration of bounded size).

ROUTE TO PROOF: no. The degree-2 product LP (SA level 1 plus pairwise products of centre-line bounds) is feasible even for the exact q = 7 problem; the k = 2 tier-2 cell
needs global search (one cube in 16 closed); per-point slack grows with q; nothing in the relaxation can
distinguish q = 7, 11 from q = 9.

## 1. Setting and monotonicity

R(q, C, d) is the W48 relaxation: x_P ∈ {0, 1} for every point, U2 at O = (0:1:0) (O ∉ S, every line through O
has load 2, so s = 2q + 2), every line through a centre has load in [1, 4], and every far line (through no
centre) is constrained only through the per-point aggregates Σ_{L ∈ F_P} p(n_L) ≥ 0, with p in
{n − 1, 4 − n, (n − 1)(4 − n)} at tier 2.

**Lemma M (monotonicity, solid).** If C ⊆ C′ then R(q, C′, d) ⊆ R(q, C, d).
*Proof.* A line that is far for C′ is far for C. For a point P, F′_P ⊆ F_P, and every line in F_P \ F′_P is
exact for C′, so 1 ≤ n_L ≤ 4 and p(n_L) ≥ 0 for each tier polynomial. Hence Σ_{F_P} p = Σ_{F′_P} p + Σ_{F_P \ F′_P} p ≥ 0. ∎

Consequently, k = 2 UNSAT ⇒ triangle UNSAT. Units used (valid, from W48): k = 2: (1,0), (1,1) ∈ S (the group
(x, y) ↦ (ax, bx + cy) fixes O, A and preserves U2 and every pencil profile at A); triangle: (1,1) ∈ S (diagonal
torus). The profile cubes at A are invariant under these groups, so the units remain valid inside each cube.

## 2. The degree-2 product LP (SA level 1 plus pairwise products of centre-line bounds) (scripts/sa_lp.py, out/sa_lp_q7.jsonl)

Variables x_a (57) and z_ab (1596). Rows:
- McCormick for every pair;
- level 1: x_a·g ≥ 0 and (1 − x_a)·g ≥ 0 for every centre-line bound g ∈ {n_L − 1, 4 − n_L};
- level 2 on centre-line pairs: g·h ≥ 0 for every pair (g, h) of centre-line bounds, L = M allowed;
- U2 equalities e, and e·x_a = 0 for every a;
- tier-2 far aggregates (degree 2 in x, linear in (x, z)).

| q = 7 | rows | status | max x_a |
|---|---|---|---|
| k = 1 | 7 454 | feasible | 0.573 |
| k = 2 | 9 390 | feasible | 0.596 |
| k = 3 (triangle) | 11 205 | feasible | 0.881 |
| exact (all lines exact) | 24 975 | feasible | 0.826 |

**Reading (solid as an LP fact, numerically: HiGHS reports an optimal feasible point; the reviewer re-ran k1 and k2
with maximum row violation 3e-14 and 3e-13).** No certificate in this degree-2 LP cone exists, even for the exact
problem. W45's UNSAT certificates for exact U2 at q = 7 are long resolution or cutting-planes proofs; this LP shows
that none of them is a certificate in this cone. It does not say anything about Lasserre/SOS in general: the LP points
are not PSD (minimum eigenvalue −1.51 for k1, −1.58 for k2). With a PSD moment matrix added the problem is still
numerically feasible (Clarabel `optimal_inaccurate`, k2 28 s, exact 31 s; reviewer, numerical). This is a
U2-restricted variant of W5-sdp (which found R2/R2+ Lasserre feasible for the unrestricted problem at q = 7..19);
see also W26-arith-momentLP and W33-sdp-prime-axioms.

## 3. Integer runs at q = 7

### 3.1 Encodings (scripts/opb2.py, scripts/cp2.py)

- OPB (RoundingSat): the W48 unary encoding (y_{L,t} = [n_L ≥ t]), extended with unary bits on the centre lines,
  plus redundant rows: Σ x = s; the per-point incidence identity Σ_{L ∋ P} n_L = s + q·x_P written in unary bits;
  the global pair identity Σ_L C(n_L, 2) = C(s, 2). Cubes fix (x_A; a_1, …, a_4) at A. With these rows the
  instance has 453 variables and 809 rows.
- CP-SAT (cp2.py): value indicators per line, the same identities. On the known-SAT k = 1 tier-2 instance it
  found no model in 90 s (W48's plainer encoding finds one in 20–31 s). So the redundant identities do not help
  CP-SAT find models, and the hunts used the W48 encoding.

### 3.2 Profile cubes for k = 2 (out/cubes_q7_k2_*.jsonl, out/cube0_q7_k2_d2_proof.jsonl)

There are 16 pencil profiles at A compatible with U2 at O (the line AO has load 2, so a_2 ≥ 1):

x_A = 0: (0,8,0,0), (1,6,1,0), (2,4,2,0), (2,5,0,1), (3,2,3,0), (3,3,1,1), (4,1,2,1), (4,2,0,2);
x_A = 1: (0,1,7,0), (0,2,5,1), (0,3,3,2), (0,4,1,3), (1,1,4,2), (1,2,2,3), (1,3,0,4), (2,1,1,4).

| cube | profile at A | result |
|---|---|---|
| 0 | (0; 0,8,0,0), A is U2 | UNSAT, RoundingSat 82 s / 67 s (with proof log, 182 MB) |
| 1 | (0; 1,6,1,0) | TIMEOUT 120 s and 420 s wall |
| 15 | (1; 2,1,1,4) | TIMEOUT 420 s wall |
| 2–14 | — | not finished (budget) |

**Certificate (solid).** Cube 0 was re-run with proof logging: RoundingSat UNSAT in 67 s, proof log 182 MB
(sha256 prefix a7a3b15585444d85, OPB prefix f34dd06b6e143958), **VeriPB 3.0.2: VERIFIED UNSATISFIABLE** in 4.7 s
(out/veripb_cube0_q7_k2.jsonl). So: *there is no point set S in PG(2,7) with U2 at O and at A = (0,0), every line
through O or A of load 1..4, and the tier-2 per-point far aggregates satisfied* (with the W48 units, which are
valid for this cube). By Lemma M the same holds with any further centres.

**Independent confirmations (review).** The reviewer regenerated the cube-0 OPB from the scripts and got the same
sha256 prefix f34dd06b6e143958 (453 variables, 809 rows). On 19 000 random sets with U2 at O and every line through O
or A of load 1..4, every non-aggregate row (unary links, Σx = s, per-point identity, pair identity, cube rows) holds
for each of the 16 cubes, so the redundant rows are valid and the cubes partition the space. An independent CP-SAT
model (own plane code, 1 worker) returns INFEASIBLE on cube 0 in 8.4 s and 9.2 s (uncertified). The reviewer's
120 s CP-SAT runs on cubes 1–5 were UNKNOWN. The VeriPB log reports "unchecked deletion, weaker guarantee", which is
harmless for an UNSAT verdict.

**Storage.** The OPB file and the .pbp proof (182 MB) live outside the repository and are not stored; only sha256
prefixes are recorded. The RoundingSat and VeriPB binaries used are no longer available, so the certificate cannot
be re-checked from the repository alone. Regeneration: `python3 scripts/cubes.py 7 k2 2 420 only=0 proof` with
W51_BIN holding RoundingSat and VeriPB 3.0.2 and W51_WORK a scratch directory outside the repository. The RoundingSat
build was not recorded in the run log; the repo's only RoundingSat build with working proof logging is RoundingSat 2,
commit d4edbf7 (W39/W43), with VeriPB 3.0.2 commit 618134f (W43), presumably the ones used.

Note that W48 variant B (all three triangle centres U2) is SAT at tier 1. So for two U2 centres, tier 2 is what
closes the cube.

### 3.3 SAT hunts (out/hunt_*.jsonl)

| instance | solver | wall limit | result |
|---|---|---|---|
| R(7, triangle, 2), unit (1,1) | CP-SAT (W48 encoding), 1 worker, seed 1 | 900 s | UNKNOWN |
| R(11, triangle, 2), unit (1,1) | same, seed 0 | 900 s | UNKNOWN |
| R(11, {O, A}, 2) with A also U2 (cube 0 at q = 11), units (1,0), (1,1) | same | 600 s | UNKNOWN |

No model was found, so the kill condition is not triggered. UNKNOWN at q = 11 is weak evidence: CP-SAT with one
worker also failed to find the existing q = 9 tier-3 model in 60 s (W48 §0.6).

## 4. What this says about a bounded-k local certificate

- **No certificate in this degree-2 LP cone (solid as an LP fact).** The degree-2 product LP (SA level 1 plus pairwise products of centre-line bounds) is feasible for the
  exact problem, so no certificate in this cone exists for any k. This says nothing about Lasserre/SOS in general
  (LP points not PSD; LP + PSD numerically feasible, reviewer).
- **k = 2 is not a "local" certificate even if it closes.** RoundingSat's proof for cube 0 is 182 MB (an upper
  bound; CP-SAT refutes the same cube in about 9 s, uncertified). Every point of the plane is involved: x is exact everywhere, and the tier-2 aggregates live at all
  57 points. A bounded-k certificate in the sense of W48 means "bounded number of centres", but the variables
  are global. The relaxation is local only in which lines are individually bounded.
- **Wrong direction in q (solid on the enumeration).** At k = 2 the per-point slack grows from 5–8 bad
  multisets (q = 7) to 29–45 (q = 11) and 53–82 (q = 13, reviewer). For k fixed the fraction of individually bounded lines is about k/q, so it
  goes to 0. A certificate that works for all primes would have to come from a global counting argument over
  the far lines. That is again the missing step "bounded loads ⇒ intermediate-scale structure".
- **q = 9 (heuristic remark).** Every R(q, C, d) is SAT at q = 9 because U2 sets exist there, so the
  q = 9 test cannot discriminate between certificates. A certificate that is UNSAT at q = 7, 11, 13 and SAT at
  9 would need either to use arithmetic of q (which the counts cannot) or to be the exact problem in disguise
  (W48 Lemma E at tier 3).

## 5. Labels

- **Solid:** Lemma M; the degree-2 product LP feasibility table (LP solver, feasible points); the bad-multiset counts;
  the VeriPB-certified UNSAT of cube 0 (k = 2, A also U2) at q = 7.
- **Numerical:** the TIMEOUT/UNKNOWN verdicts; the q = 7 and q = 11 hunts (UNKNOWN); LP + PSD feasibility
  (reviewer, Clarabel); CP-SAT INFEASIBLE on cube 0 in about 9 s (reviewer).
- **Heuristic:** "a k = 2 certificate would not be local"; the q-direction remark; "weaker by a factor of ~5 at
  q = 11".
- **Open:** R(7, {O, A}, 2) (15 of 16 profile cubes); R(7, triangle, 2); R(11, C, 2) for k ≤ 3; q = 13 untouched.
- **Novelty:** modest. The LP feasibility is a U2-restricted variant of W5-sdp (centre-line products, exact q = 7
  U2 instance); the profile-cube split is W45/W48-style cube-and-conquer on a cell not run before. The exact U2-restricted LP
  instance was not found in the repo / literature read.

## 6. Files and reproduction

- `scripts/plane.py`, `scripts/mc.py`, `scripts/mc_cp.py`: copied from W48 (relaxation, checker, CP-SAT).
- `scripts/tools.py`: environment variables W51_BIN (roundingsat, veripb) and W51_WORK (scratch, outside the
  repository; OPB and proof files are stored there, only sha256 prefixes are recorded).
- `scripts/sa_lp.py`: the degree-2 product LP (HiGHS; named "SA" in the code). `python3 sa_lp.py 7 k1,k2,k3,exact`.
- `scripts/opb2.py`, `scripts/cubes.py`: OPB with redundant identities and profile cubes; RoundingSat driver.
  `python3 cubes.py 7 k2 2 420 only=1,3` etc.; `proof` enables proof logging.
- `scripts/cp2.py`: strengthened CP-SAT model (not used for verdicts).
- `scripts/hunt.py`, `scripts/hunt_b.py`: CP-SAT SAT hunts (W48 encoding).
- `scripts/badms.py`: tier-2 bad multisets at k = 2.
- `out/`: one jsonl or txt per experiment. `*_partial.jsonl` are runs killed early, kept for the record.

## 7. TRIED_LOG entry draft

### W51-multicentre-SA2 — deciding R(7, C, 2) at k = 2, 3: degree-2 product LP, PB cubes, q = 11 hunt
- **Wave / dir:** wave 51, `2026-12-13_wave51_multicentre_sa2/`
- **Direction:** NO (lower bound), restricted shape U2 (≡ U3). Sequel to W48-multicentre-joint; executes its untried
  variants "tier 2 at k = 2, 3 with a stronger encoding" and "SA on centre-line pairs".
- **Method & exact parameters:**
  - Lemma M (more centres ⇒ stronger relaxation), so k = 2 decides the triangle.
  - Degree-2 product LP, SA level 1 plus pairwise products of centre-line bounds (x, z_ab; McCormick; level-1 products with centre-line bounds; level-2 products
    of all pairs of centre-line bounds; U2 equalities × x_a; tier-2 aggregates), HiGHS, q = 7, k = 1, 2, 3 and
    the exact problem.
  - RoundingSat on unary OPB plus redundant identities (Σx = s, per-point incidence identity, Σ C(n_L,2) =
    C(s,2)), cube-and-conquer over the 16 pencil profiles at the second centre A, units from W48; VeriPB on the
    closed cube.
  - CP-SAT SAT hunts (W48 encoding, one worker): R(7, triangle, 2), R(11, triangle, 2) 900 s;
    R(11, {O, A} with A also U2, 2) 600 s.
  - Bad tier-2 multiset enumeration at k = 2, q = 7 and 11.
  - About 55 CPU-min on a shared machine.
- **Outcome:**
  - The degree-2 product LP is feasible for k = 1, 2, 3 *and for the exact q = 7 U2 problem*: no certificate in
    this LP cone. LP points are not PSD (min eigenvalue ≈ −1.5); LP + PSD is numerically feasible (Clarabel
    `optimal_inaccurate`, reviewer). Nothing follows for Lasserre in general; a U2-restricted variant of W5-sdp.
  - k = 2: cube 0 (A also U2) UNSAT (RoundingSat 67 s, 182 MB proof as an upper bound, not stored; VeriPB VERIFIED
    in 4.7 s; reviewer CP-SAT INFEASIBLE in about 9 s, uncertified); cubes 1 and 15 TIMEOUT at 420 s wall; 13 cubes not run to
    completion. R(7, {O, A}, 2) and the triangle stay open.
  - Hunts UNKNOWN (R(7, triangle, 2) and R(11, triangle, 2) at 900 s; q = 11 cube 0 at 600 s). Kill condition not triggered, not refuted.
  - Per-point tier-2 slack at k = 2: 5–8 bad multisets at q = 7, 29–45 at q = 11, 53–82 at q = 13. Every
    relaxation is automatically SAT at q = 4, 5, 9 (U2 exists there), so it cannot separate primes.
  - ROUTE TO PROOF: no.
- **Why it stopped:** budget: 15 of 16 profile cubes are open (cubes 1 and 15 TIMEOUT at 420 s), and the degree-2
  product LP is feasible even for the exact problem. Any bounded-k certificate at q = 7 is a global search
  certificate, not a local configuration, and its per-point ingredients weaken as q grows. Failure at q = 9 is
  automatic (U2 exists there) and carries no arithmetic information.
- **Untried variants:**
  - CP-SAT closes cube 0 in about 9 s against RoundingSat's 67 s, so CP-SAT with per-cube proof logging (VeriPB,
    or DRAT/LRAT) is a cheap first pass on cubes 1–15 (the reviewer's 120 s CP-SAT runs on cubes 1–5 were UNKNOWN).
  - Finer cubes for k = 2 (profile at A × loads of the 7 lines through A modulo AGL(1,7)), about 10³ cubes,
    ~1 CPU-h each at the current rate — out of budget.
  - Degree-3 SA restricted to triples on centre lines.
  - A dedicated DFS over S = 2-subsets of the 8 lines through O (21⁸ before symmetry) with tier-2 pruning in C.
