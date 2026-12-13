# Wave 45 — Incidence-level F_3 model and two-point counting model on the q = 7 pencil profiles

Status: research memo, reviewed (review.md); KILL for both models confirmed (no route to proof), required edits 1–7 applied; Prop 2.1 is solid but known in substance (W38 §2.5, W28-p1, W34-c1).

Lens: the untested items of W43-pencil-variance-ladder (review E3) and W38-pencil-uniform-c4 §2.5.
(i) Implement W38 §2.5's exact F_3 reformulation at the level of individual line incidences, not
aggregated counts. (ii) Add counting relative to two points (pair-of-points pencil profiles). Test
both on the q = 7 profiles U2, U3 and the other profiles with V < 2 (24 in all). Run the same
encodings at q = 5 and q = 9, where U2 and U3 are SAT.
**KILL** if the F_3 or the two-point model is feasible on all q = 7 UNSAT profiles.
**GO** only if a model separates q = 7 from q = 9.

**Outcome in one line: KILL, for both models.**
- (F_3) The incidence-level F_3 system has no content beyond the pencil at O. Proposition 2.1
  (solid) shows it is satisfied by *every* set with the prescribed pencil profile, at every q and for
  every profile. All of the q = 7 obstruction is in the integer load range 1 ≤ n_L ≤ 4. Computation
  agrees: the literal F_3 model is feasible on all 24 profiles.
- The obstruction is also *sharp* in that range. For each of the 16 central profiles that need
  SAT (W43), widening the off-pencil window by one unit at either end makes the profile realisable:
  [0,4] and [1,5] are both SAT. Only the 8 window-edge profiles (W43's LP-infeasible ones) survive
  some widenings.
- (two-point) The two-point model is feasible, for every admissible type of the second point, on
  all 16 central q = 7 profiles, U2 and U3 included. It refutes exactly W43's 8 LP-infeasible edge
  profiles and nothing else. So this two-point aggregated relaxation (each O′ tested separately, no
  cross-O′ consistency), with per-point identities at all q² grid points and second moments, does not
  see the q = 7 obstruction.
- Nothing separates q = 7 from q = 9 except the exact problem itself. Nothing uses primality.

Notation as in W38/W43: O = (0:1:0), σ = [O ∈ S], profile a = (a_1..a_4), s = Σ k a_k − qσ,
n_L = |S ∩ L|, Vsum = pencil variance (W43 §1). "Central" profiles are the 16 q = 7 profiles with
V < 2 that W43 certified UNSAT by DRAT and that its counting LP admits. "Edge" profiles are the other 8,
which are LP-infeasible in W43.

## 1. What was tested (inputs)

- q = 7: all 24 profiles with Vsum < 2. V = 0: U2 = 0;(0,8,0,0);16 and U3 = 1;(0,0,8,0);17. V = 7/8:
  six profiles, V = 3/2: eight, V = 15/8: eight (list in `out/windows_q7.txt`). W43 proved all 24 impossible.
- Controls: q = 5 and q = 9, profiles with V = 0. Here U2 and U3 are SAT (W34-c1 B0, W38, W43 review).
  Reproduced in `out/windows_exact_U.txt`: U2 and U3 are SAT at q = 5 (s = 12, 13) and q = 9 (s = 20, 21).
  At q = 7 both are UNSAT with drat-trim VERIFIED. The other two V = 0 profiles at q = 5 (s = 18, s = 7)
  lie at the window edges and are UNSAT.
- Remark on the controls. Every model below is a relaxation of the exact problem, so it is
  automatically feasible wherever the exact problem is SAT (q = 5, 9 U2/U3). The q = 5 and 9 runs are
  therefore validity checks of the encodings: an infeasible relaxation there would expose a bug. None
  did. "Separating q = 7 from q = 9" thus means exactly "infeasible on some central q = 7 profile".

## 2. The incidence-level F_3 model (solid)

**Setting.** Fix a profile at O. For every point P ≠ O let M(P) be the line PO, of load k_M. The
exact per-point identity is

  Σ_{L ∋ P, L ∌ O} (n_L − 1) = s + q·x_P − k_M − q.        (I_P)

Put w_L = (n_L − 1) mod 3 on the q² lines not through O. The **literal F_3 model** (`scripts/f3_dual.py`)
generalises W38 §2.5 to an arbitrary profile. Its unknowns are x_P ∈ {0,1} and g_L ∈ F_3, and its
conditions are:
- (a′) G(P) := Σ_{L∋P, L∌O} g_L ≡ (s − q − k_M) + q·x_P (mod 3) for every P ≠ O. For 3 ∤ q this
  is W38 (a): G(P) takes one of two values on each parallel class, and x_P is read off G(P).
- (b′) the exact pencil: each line M through O has k_M − σ further points of S.
- (c′) N(L) := Σ_{P∈L} x_P ≡ 1 + g_L (mod 3). The range condition 1 ≤ N(L) ≤ 4 is kept in mode
  "exact" and dropped in mode "F3".

For U3 (and also U2), (a′) reads G(P) ≡ 1 + x_P after scaling by ε ≡ q. That is exactly W38 (a)–(c).

**Proposition 2.1 (solid; elementary).** Let q be any order and (σ,a) any profile. Then:
1. For every 0/1 vector x with the prescribed pencil at O, the choice g_L := (n_L − 1) mod 3
   satisfies (a′), (b′) and the congruence part of (c′). Every mod-3 consequence of the per-point
   identities holds, and with it all *mod-3* statements of W38 §2.4: δ(P) ≥ 1 and e(m) ≥ 1 in the F_3
   sense (a line with g ≠ 0), and the δ = 1 rule mod 3. The integer / moment consequences of the
   range [1,4] in W38 §2.4 are NOT implied: |𝒟| = 2q, Σ_{P∈L∖O} δ(P) = 2q, Σ(δ−2)² = 2q² − 4q, and the
   literal loads "3" and "2" in the δ = 1 rule. The statement "every point lies on a line with
   n ≢ 1 mod 3" holds only when s − q − k_M + q·x_P ≢ 0 (mod 3); this is true for U2 and U3 when 3 ∤ q,
   but not for every profile.
2. Conversely, for 3 ∤ q, (a′) and (b′) alone force the congruence (c′), with g arbitrary in F_3.
   Equivalently (review): rank_{F_3} H = q² for 3 ∤ q, where H is the incidence matrix of the points
   P ≠ O against the lines L ∌ O, so G determines g. Computed ranks: 25, 49, 121 at q = 5, 7, 11, and
   only 36 at q = 9 (kernel of dimension 45).
3. Hence the F_3 model without the range is feasible **for every profile at every q**. For 3 ∤ q its
   solutions are exactly the pairs (x, residues of the loads of x) with x any set having the pencil
   profile; for 3 | q only feasibility holds (the g-part is not determined by G).

*Proof.*
1. (I_P) holds for every 0/1 vector with the given pencil, as an identity of double counting; reduce
   it mod 3.
2. Sum (a′) over the q+1 points of a line L ∌ O. Each other line not through O meets L in one point
   ≠ O, so Σ_{P∈L} G(P) = q·g_L + Γ, where Γ = Σ_{L′∌O} g_{L′}. Summing (a′) over M ∖ O with (b′)
   gives Γ ≡ q(s − q − σ). Summing the right-hand sides of (a′) over L gives (q+1)(s−q) − (s + qσ) + q·N(L).
   Comparing, q·N(L) ≡ q·g_L + q, so N(L) ≡ 1 + g_L when 3 ∤ q.
3. Follows from 1 and 2. ∎

For 3 | q (q = 9, 27) the term q·x_P disappears from (a′). G is then constant on each parallel
class, so the dual form cannot recover S at all and degenerates. The F_3 reformulation is a
char ≠ 3 object. This is the only characteristic-dependent feature of the F_3 model, and it does not
separate anything: at q = 7 the model is already vacuous.

So W38's remark "the integer constraint N2 ≤ 4 carries the content" is exact in the strongest sense:
the F_3 part carries *none* of the content. This matches BARRIERS row 40 (W28-p1: "mod-3 stability is
automatic for C = 4 and equals the moment identity I1") and W35-proofcomplexity's T3. Here it holds
per incidence, not only in aggregate.

**Computation (`out/f3_dual.txt`; CP-SAT, one worker; every solution re-checked independently).**
- F3 mode: feasible on all 24 q = 7 profiles (≤ 2 s each), on U2 and U3 at q = 5, and in block mode
  (N ≥ 1, no upper bound) on U2 and U3 at q = 5 and 7.
- Exact mode (= the original problem in dual variables): SAT at q = 5 (U2, U3). UNKNOWN after 300 s at
  q = 7 for both U2 and U3, while CaDiCaL on the primal closes them in 2–3 s. The F_3 dual encoding is
  not even a better solver encoding.

**Verdict on the F_3 model: KILL** (proved for all profiles and all q; confirmed on the 24).

## 3. Integer load windows: where the content lives (certified)

Since F_3 sees nothing, the natural next question is which integer bits carry the q = 7 obstruction.
R[lo,hi] keeps the exact pencil at O and requires lo ≤ n_L ≤ hi off the pencil
(`scripts/relax_cnf.py`, `run_relax.py`). The exact problem is R[1,4]. The pure-F_3/pencil-only model
is R[0,∞). The widenings [0,4] (add 0 ≡ 3) and [1,5] (add 5 ≡ 2) are the two "one more residue
representative" relaxations.

The encoding uses unary counters with full equivalences and the W43 symmetry breaking. That breaking is
valid because every R[lo,hi] is invariant under the stabiliser of O. The solver is CaDiCaL 3.1. Every UNSAT
has a DRAT proof checked by drat-trim (VERIFIED; proofs kept outside the repo, sha256 prefixes in the
log). Every SAT model is re-solved with the pysat CaDiCaL 1.9.5, because CaDiCaL 3.1 printed an
incomplete model at q = 9, as W43 also saw. Each model is then re-checked by an independent load count.

| q = 7 profiles | R[1,∞) (blocking) | R[0,4] | R[1,6] | R[1,5] |
|---|---|---|---|---|
| 16 central (incl. U2, U3) | SAT 16/16 | **SAT 16/16** | SAT 16/16 | **SAT 16/16** |
| 0;(0,1,7,0);23 (edge, top) | SAT | UNSAT (DRAT, 45 s) | SAT | SAT |
| 0;(0,2,6,0);22, 1;(0,0,2,6);23 (edge, top) | SAT | UNKNOWN 60 s | SAT | SAT |
| 1;(0,7,1,0);10, 0;(6,2,0,0);10, 1;(0,6,2,0);11, 0;(5,3,0,0);11, 1;(0,5,3,0);12 (edge, bottom) | SAT | SAT | UNSAT (DRAT) | UNSAT (DRAT) |

(`out/windows_q7.txt`; all SAT times ≤ 0.1 s.)

**Facts (solid).**
- For every central q = 7 profile, U2 and U3 included, the impossibility is **sharp at both ends of
  the load range**. Allowing a single extra value, either 0 or 5, makes the profile realisable, and
  each relaxation is solved in under 0.1 s.
- Example: U3 at q = 7 with loads in [1,5] is realised with off-pencil load counts
  {1:18, 2:13, 3:7, 4:8, 5:3}, and in [0,4] with {0:7, 1:6, 2:10, 3:18, 4:8}.
- So the obstruction is neither a mod-3 statement nor a "blocking" statement nor a "cap" statement
  alone. It is the conjunction of the exact bounds 1 and 4: any refutation of a central profile must
  use both n_L ≥ 1 and n_L ≤ 4 off the pencil (with the exact pencil); residues mod 3 add nothing
  (Prop. 2.1).
- The surviving obstructions in the relaxed windows are the edge profiles, where size alone already
  bites: s ≤ 12 against a cap of 5 or 6 (lower edge), and s ≥ 22 against admitting empty lines (upper edge).

These are the same 16 central profiles that W43's aggregated counting admits. The windows show that
nothing coarser than the exact two-sided range explains them.

## 4. The two-point model (pair-of-points pencil profiles)

**Model (`scripts/twopoint.py`).** Take a second point O′ ≠ O on a pencil line of load k0, with
σ′ = [O′ ∈ S].

Exact, incidence-level part:
- The q × q grid of points off OO′ has rows = lines through O other than OO′ and columns = lines
  through O′ other than OO′. Its entries are X_ij ∈ {0,1}.
- Row sums are k_i − σ, from the profile at O. Column sums are k′_j − σ′, with column loads
  k′_j ∈ [1,4] free (sorted, since column labels are arbitrary), Σ k′_j + k0 = s + qσ′.
- The q−1 points R_m of OO′ ∖ {O, O′} have membership r_m, with Σ r_m = k0 − σ − σ′.

Per-point part:
- At every grid point, the q−1 lines through neither O nor O′ ("far lines") have a load profile b_ij
  with Σ_l l·b_ijl = s + q X_ij − k_i − k′_j. This is the exact identity (I_P), using both pencil loads.
- At every R_m the analogous identity holds with q far lines.

Aggregated far-line part:
- Y[l][ρ] counts far lines by load l and by whether their point on OO′ is in S.
- Every far line meets each row, each column and OO′ exactly once. This gives Σ_j b_ijl = Y_l for
  every row, Σ_i b_ijl = Y_l for every column, and Σ_m c_ml = Y_l.
- S-incidences: Σ_m r_m c_ml = Y[l][1] and Σ_ij X_ij b_ijl = l·Y_l − Y[l][1].

Second moments:
- #(pairs of S grid points in distinct rows and columns) = Σ_l (Y[l][0]·C(l,2) + Y[l][1]·C(l−1,2)).
- #(S grid points)·#(S points R_m) = Σ_l Y[l][1]·(l−1).

Every (1..4)-set with the profile at O gives a feasible point for **every** O′ ≠ O. A single
infeasible O′-type that must exist would therefore refute the profile. The O′-types are (k0, σ′) with
a_{k0} > 0, where σ′ = 1 needs k0 − σ ≥ 1. The model is solved by CP-SAT (one worker, 60 s), and every
solution is re-checked by an independent integer verifier (`verify()`).

**Results (`out/twopoint_q7.txt`, `_q5.txt`, `_q9.txt`).**
- **q = 7, 16 central profiles: feasible for every O′-type** (64 instances, 0.1–3.8 s each). This includes
  U2 (k0 = 2, σ′ ∈ {0,1}) and U3 (k0 = 3, σ′ ∈ {0,1}).
- **q = 7, 8 edge profiles: infeasible for every O′-type** (32 instances, ≤ 0.2 s). These are
  exactly W43's 8 LP-infeasible profiles: the two-point model refutes nothing new.
- Controls: q = 5, U2 and U3 feasible for both types, and the two q = 5 edge V = 0 profiles
  infeasible. q = 9, U2 and U3 feasible for both types.

**Verdict on the two-point model: KILL.** It does not separate q = 7 from q = 9 (or q = 5). In this
two-point aggregated relaxation, where each O′ is tested separately with no cross-O′ consistency and
no constraint on the profile at O′ beyond loads in [1,4], adding a second pencil changes nothing: exact grid incidences, exact per-point identities at all q² grid points
and all R_m, row/column-resolved far-line incidence counts, and the S-pair second moments. The model
coincides with W43's one-point LP on these 24 profiles.

## 5. Interpretation

1. The mod-3 structure of W38 §2.4–2.5 is a *consequence of the pencil alone*, per incidence
   (Prop. 2.1). The W38 heuristic "the q = 7, 8 U3 obstruction is mod-3 counting" was already refuted
   by W43 for aggregated counting. It is now refuted at incidence level, by proof.
2. The q = 7 obstruction for the 16 central profiles is a *two-sided integer range* phenomenon:
   it disappears if either n = 0 or n = 5 is permitted. Any proof must use both the blocking bound and
   the cap bound exactly, at incidence level.
3. This two-point aggregated relaxation (each O′ tested separately, no cross-O′ consistency) does
   not see it either. The next level would need configurations
   of ≥ 3 points or genuine coordinates. That is the "bounded loads ⇒ intermediate-scale structure"
   missing step again, and q = 7 vs 9 is decided only by the exact search.
4. Nothing uses that p is prime. The only characteristic-dependent feature found, the degeneration
   of the F_3 dual form when 3 | q, separates nothing.

## 6. Labels

- **Solid**:
  - Proposition 2.1.
  - The window table: 16 central profiles SAT under [0,4], [1,5], [1,6], [1,∞), with checked models;
    the listed UNSATs DRAT-VERIFIED.
  - Two-point feasibility on all 64 central instances and infeasibility on the 32 edge instances.
    These are CP-SAT verdicts; feasibility is re-checked exactly, while infeasibility is uncertified
    but redundant with W43's LP/DRAT results.
  - The controls at q = 5, 9.
  - U2/U3 UNSAT at q = 7 (reproduced with DRAT).
- **Heuristic**: "a proof needs ≥ 3-point configurations or coordinates" (only 1- and 2-point
  aggregated models were tested); "the F_3 dual encoding is a worse solver encoding" (one solver, 300 s).
- **Refuted**: the W38 §2.5 / W43-E3 hope that the incidence-level F_3 reformulation explains the q = 7
  UNSAT; the idea that two-point counting separates q = 7 from q = 9.
- **Open**: the three edge profiles under R[0,4] marked UNKNOWN; 3-point models; Sherali–Adams level 2.

Novelty: Prop 2.1 is an elementary per-incidence restatement of W38 §2.5's own remark (congruence
automatic; slice view circular) and of W28-p1; cf. W34-c1 for B0 = U2 (BARRIERS rows on W28-p1 and
W34-c1). It is folklore-level and is not claimed as novel. Only the window-sharpness data (§3) and the
two-point-model data (§4) were not found in the repo / literature read.

## 7. Files and compute

- `scripts/plane.py`, `scripts/profiles.py`: copied from W43.
- `scripts/relax_cnf.py`, `scripts/run_relax.py`: load windows (DRAT, model re-check).
- `scripts/twopoint.py`, `scripts/run_twopoint.py`: two-point model.
- `scripts/f3_dual.py`: literal F_3 model.
- `scripts/regen.sh`: regenerates every file in `out/`. CNF/DRAT files go to $WORK outside the repo.
  Proofs were deleted after checking; their sha256 prefixes and the CNF sha256 prefixes are in the logs.
- `out/`: windows_q7.txt, windows_exact_U.txt, twopoint_q{5,7,9}.txt, f3_dual.txt. Note: `f3_dual.txt`
  lists the q = 7 U2/U3 F3-mode rows twice (once from each loop of regen.sh); the duplicates agree.
- Compute: about 25 CPU-minutes, one core, nice 19 (largest items: the two 300 s exact F_3 dual runs and
  the R[0,4] edge cases).

## TRIED_LOG entry draft

### W45-f3-incidence-test — Incidence-level F_3 model and two-point counting model on the q = 7 pencil profiles (U2, U3, all V < 2)
- **Wave / dir:** wave 45, `2026-12-13_wave45_f3_incidence_test/`
- **Direction:** NO (lower bound), proof-shape test; sequel to W38-pencil-uniform-c4 §2.5 and
  W43-pencil-variance-ladder (review E3, untried "two-point counting").
- **Method & exact parameters:**
  - Literal F_3 dual model (W38 §2.5 generalised to any profile; CP-SAT) in modes F3 (mod-3 only),
    block, and exact.
  - Integer load-window relaxations R[lo,hi] with the exact pencil: [1,∞), [0,4], [1,5], [1,6].
    CaDiCaL 3.1 + drat-trim; models re-solved and re-checked.
  - Two-point model: exact q×q grid of the two pencils, exact per-point identities at every grid
    point and on OO′, row/column-resolved far-line incidence counts, second moments; every admissible
    O′-type; CP-SAT with exact re-verification.
  - q = 7: all 24 profiles with V < 2. Controls q = 5, 9 (V = 0). About 25 CPU-min.
- **Outcome:** reviewed (review.md): KILL confirmed; wording/scope edits applied.
  - SOLID, known in substance (W38 §2.5, W28-p1, W34-c1) (Prop. 2.1): every set with the prescribed pencil at O satisfies the whole incidence-level
    F_3 system, and for 3 ∤ q the congruence part of (c) is forced by (a), (b). So the F_3 model is
    feasible for every profile at every q, and confirmed on all 24. For 3 | q the dual form degenerates
    (G constant on parallel classes). Exact F_3 dual: UNKNOWN 300 s at q = 7 (primal CDCL: 2–3 s).
  - SOLID: the 16 central q = 7 profiles, U2 and U3 included, become SAT when the off-pencil range
    [1,4] is widened to [0,4] or to [1,5] (also [1,6], [1,∞)). Example: U3 in [1,5] has off-loads
    {1:18, 2:13, 3:7, 4:8, 5:3}. The obstruction is sharp at both ends.
  - The 8 edge profiles: [1,5] and [1,6] UNSAT (DRAT) for the 5 bottom ones; [0,4] UNSAT (DRAT) for
    0;(0,1,7,0);23, with 2 UNKNOWN at 60 s.
  - Two-point aggregated model (each O′ separately, no cross-O′ consistency): feasible for every
    O′-type on all 16 central profiles (64 instances), infeasible exactly on W43's 8 LP-infeasible
    edge profiles. q = 5, 9 U2/U3 feasible (controls).
  - KILL for both models; no q = 7 / q = 9 separation; nothing uses primality. ROUTE TO PROOF: no.
- **Why it stopped:** the F_3 layer is implied by the pencil, per incidence. The q = 7 obstruction
  lives only in the exact two-sided integer range. Two-point aggregated counting coincides with the
  one-point LP on these profiles.
- **Untried variants:**
  - Three-point / triangle models (exact incidence on three pencils), or Sherali–Adams level 2 on the
    primal, to find the first counting order that refutes U2/U3 at q = 7.
  - The 2 UNKNOWN edge cases under R[0,4] at longer timeouts.
  - The window test at q = 8 (U3 DRAT-UNSAT there) and q = 11.
