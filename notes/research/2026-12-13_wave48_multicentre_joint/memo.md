# Wave 48: joint multi-centre relaxations of the q = 7 pencil instance U2

Status: research memo, reviewed (review.md); bounded-k joint relaxation REFUTED as an obstruction at q = 7 (tiers 0–1 SAT up to k = q+1 for arcs, exact only at k = q collinear centres; tier-3 k = 1 UNSAT is the exact problem by Lemma E; tier 2 at k = 2, 3 open). Review edits R1–R8 applied.

Direction: NO (lower bound), restricted shape U2 (≡ U3 by W45 Lemma P).
Lens: W45 found that single-centre and separately-tested two-point relaxations are feasible at q = 7 and that the
U2/U3 obstruction is global. Build a joint relaxation with several centres imposed simultaneously, with exact
incidence on the grid of every pair of centres, per-point identities at every point, and aggregated counts on the
remaining lines. Ask how many centres are needed before it becomes UNSAT, and whether that number stays bounded in q.

Labels: **solid** = proof, or solver verdict with a re-checked model (SAT) or a certified / logically reduced
UNSAT; **numerical** = solver verdict without certificate; **heuristic**; **refuted**.
Novelty phrase: "not found in the repo / literature read".
Compute: about 39 CPU-minutes, one core, nice 19 (CP-SAT 9.15 with one worker; RoundingSat; no VeriPB proof was
produced because no run under proof logging returned UNSAT within its time limit).

## 0. Summary

1. **The relaxation family (§1).** R(q, 𝒞, d): one 0/1 variable for every point (so the q × q grid of every pair
   of centres, and the triangle grid of every three, is exact); every line through a centre of 𝒞 has load in
   [1,4]; the first centre O carries U2; each remaining ("far") line is constrained only through per-point
   moment aggregates of tier d. Tier 1 is the per-point identity, tier 2 adds second moments, tier 3 adds third
   moments (equivalently, a nonnegative virtual load distribution on {1,2,3,4} through every point), tier 4 is
   exact. The family is monotone in 𝒞 and in d.
2. **Tier 0 (solid).** With nothing imposed on far lines, R is SAT unless the centres block every line. So the
   threshold is k = q + 1: the centres must contain a whole line, by Bose–Burton. This follows from W45's
   necessary-row result.
3. **Tier 1 (per-point identities, solid on the data).** At q = 7 the relaxation is SAT:
   - for the arc ladder k = 2, …, 8, up to the whole conic (8 centres, 36 exact lines);
   - for collinear centres on ℓ∞, k = 3, …, 6;
   - with all three triangle centres forced to be U2;
   - with the two extra centres forced to have pencil variance V < 2.

   Every model was re-checked. With k = 7 collinear centres the relaxation is *exactly* the U2 problem, by the
   pinned-line lemma (Lemma 2), so it is UNSAT by W45's certificates. **Threshold at tier 1: k = q in the
   collinear family. None up to q + 1 in the arc family.**
4. **Tier 3 (solid, but trivial).** One centre already gives UNSAT at q = 7 (RoundingSat 40 s, CP-SAT 20 s).
   **Lemma E** shows why: at q ≤ 7 the tier-3 per-point condition at a U2 or U3 centre admits *no* far-load
   multiset with a load outside [1,4]. So R(7, {O}, 3) *is* the exact problem. The count of admissible "bad"
   multisets grows with q: 0, 0, 1, 2, 5, 11 at q = 5, 7, 8, 9, 11, 13 (for P ∉ S); the d = 3 count is 0 at
   q = 3, 4, 5, 7 (q = 3, 4 added by the review). The single-centre "certificate" is therefore a small-q
   coincidence (illustration only, ignoring compensation by loads ≥ 5: a load-0 line needs about 7 compensating
   lines among f_P − 1 = q − 1; the enumeration is the proof). The per-point exactness argument fails from q = 8
   on, including q = 8, which is not prime and where U2 is also impossible. Whether R(q,{O},3) is exact or UNSAT
   at q = 8, 11 is open (UNKNOWN at 90 s).
5. **Tier 2 (the only open cell).**
   - k = 1 is SAT. The model is re-checked; its far-load histogram is {0:1, 1:16, 2:16, 4:16}.
   - That witness does not extend to any second centre (**solid**: R(7,{O,c},2) fails for this x at every one
     of the 56 points c ≠ O; checked directly by the review). Whether k = 2 is UNSAT is only heuristic.
   - k = 2 and k = 3 (triangle) are **undecided**: CP-SAT gave UNKNOWN at 60/240 s and 150 s, and RoundingSat on
     a unary PB encoding gave TIMEOUT at 150 s each, both with valid symmetry units.
6. **Controls (solid).** Every relaxation here is implied by the exact problem, so it is automatically SAT at
   q = 5 and q = 9, where U2 exists. An exact U2 set at q = 5 and at q = 9 satisfies every tier with k = 1, 3, 6.
   CP-SAT with x fixed to that set confirms feasibility of the CP encoding. The free CP-SAT solve of the q = 9,
   d = 3, k = 1 instance did not find a model in 60 s; this is a solver weakness, since a model exists.
   q = 27 was not run: no U2 set is known there (W38), so it gives no positive control, and the instance is far
   beyond budget.
7. **Scaling.** q = 8 and q = 11 at tier 3, k = 1 are UNKNOWN at 90 s. At q = 11 exact U2 is itself undecided
   (W38, W45-vstar).

**Answer to the lens question.**
- No bounded-k joint relaxation of this kind was found.
- At tiers 0 and 1 the number of centres needed is ≈ q: q + 1 at tier 0, and q (collinear) or more than q + 1
  (arc) at tier 1. That is the global obstruction again.
- The tier-3 single-centre UNSAT is exactness, not a local lemma.
- The tier-2 cells k = 2, 3 are open at q = 7.

ROUTE TO PROOF: no. The answers are "k ≈ q" for tiers 0 and 1, and "the exact problem in disguise" for tier 3.

## 1. The relaxation (scripts/mc.py, scripts/mc_cp.py)

Setting: PG(2,q), O = (0:1:0), U2 at O (O ∉ S, every line through O has load 2, s = 2q + 2). Let 𝒞 ∋ O be a set
of centres. Lines through some centre are *exact*; the others are *far*. For a point P let F_P be the far lines
through P. The unknowns are x_P ∈ {0,1} for every point.

- Exact part: 1 ≤ n_L ≤ 4 for every exact line, and the U2 equalities at O. Optionally (variant B) other centres
  carry prescribed profiles.
- Tier d: for each polynomial p in a list Π_d, and for every point P with F_P ≠ ∅,
  Σ_{L ∈ F_P} p(n_L) ≥ 0. The lists are:
  - Π_1 = {n − 1, 4 − n}. Since Σ_{L∋P} n_L = s + q·x_P is an identity, this is exactly "the per-point
    identity with far loads in [1,4] on average": |F_P| ≤ Σ_{F_P} n_L ≤ 4|F_P|.
  - Π_2 = Π_1 ∪ {(n − 1)(4 − n)}. The extreme rays of the quadratics that are ≥ 0 on {1,2,3,4} are
    (n − 1)(n − 2), (n − 2)(n − 3), (n − 3)(n − 4) and (n − 1)(4 − n) (corrected in review R5; n − 1 and 4 − n
    are not extreme, e.g. n − 1 = ½(n−1)(n−2) + ½(n−1)(4−n), so the n − 1 and 4 − n rows are redundant at
    tier 2). The adjacent-node products are ≥ 0 on all integers, so Π_2 is the full second-moment tier.
  - Π_3 = the four Lagrange polynomials ℓ_1, …, ℓ_4 of the nodes 1, 2, 3, 4. Σ_{F_P} ℓ_l(n_L) is the l-th
    entry of the unique virtual distribution on {1,2,3,4} with the same moments 0 through 3 as the true far
    loads through P. Tier 3 says this distribution is nonnegative. Every cubic that is ≥ 0 on {1,…,4} is a
    nonnegative combination of the ℓ_l, so Π_3 implies Π_1 and Π_2.
  - Tier 4: every far line has load in [1,4] (exact). Adding a fourth moment already gives exactness, because
    (n−1)(n−2)(n−3)(n−4) > 0 at every integer outside [1,4].
- Validity: every condition is implied by the exact problem, since p(n_L) ≥ 0 line by line. More centres or a
  higher tier give a stronger relaxation. A far line that becomes exact replaces its share of the aggregate by
  its individual constraint, which implies that share.
- Encodings:
  - OPB with pair and triple products, with full linearised equivalences;
  - OPB with unary load bits y_{L,t} = [n_L ≥ t], which is much smaller;
  - CP-SAT with integer loads and element tables.

  All three are 0/1 programs over the same x. Every SAT model is re-checked by an independent load count
  (`mc.check`).
- Symmetry units used, all valid for the relevant stabiliser, which preserves every tier:
  - k = 1: scheme A of W38/W43/W45, (0,0), (0,1), (1,0) ∈ S.
  - k = 2 (centres O, A = (0,0)): the group (x,y) ↦ (ax, bx + cy) fixes O, A and the U2 profile. It is
    transitive on affine points with x ≠ 0, and after fixing (1,0) it is transitive on (1,y) with y ≠ 0. So
    (1,0), (1,1) ∈ S may be assumed.
  - k = 3 (triangle O, A, B = (1:0:0)): the diagonal torus is regular on points off the sides. The sides carry
    at most 2 + 2 + 4 = 8 < 2q + 2 points of S, so (1,1) ∈ S may be assumed.

## 2. Results

### 2.1 Tier 0 (solid)

**Proposition 1.** If some line L ∌ O passes through no centre, then R(7, 𝒞, 0) is SAT. So R(q, 𝒞, 0) is UNSAT
only if 𝒞 is a blocking set, which needs |𝒞| ≥ q + 1, with equality only for a line (Bose–Burton).

*Proof.* W45 (review R1) shows that for U2 at q = 7, dropping UB(L) alone gives SAT for every line L ∌ O, with
re-checked models. R(7, 𝒞, 0) drops at least both rows of L. ∎

For general q the "dropping one line suffices" input is W45 data at q = 7 and a sample at q = 8. The blocking
statement itself holds at every q.

### 2.2 Tier 1 (solid on the data; out/ladder_q7_d1_*.jsonl, out/variantB.jsonl)

| configuration (q = 7, U2 at O) | k | exact lines | status | far lines with load ∉ [1,4] in the model |
|---|---|---|---|---|
| arc (O, (0,0), (1:0:0), (1,1), greedy arc) | 2 | 15 | SAT | 7 (loads 0,0,5,5,5,5,5) |
| arc | 3 (triangle) | 21 | SAT | 4 (0,5,5,6) |
| arc | 4 / 5 / 6 / 7 | 26 / 30 / 33 / 35 | SAT | 6 / 7 / 5 / 3 |
| arc = whole conic | 8 | 36 | SAT | 6 (0,0,5,5,5,5) |
| collinear on ℓ∞ | 3 / 4 / 5 / 6 | 22 / 29 / 36 / 43 | SAT | 6 / 3 / 3 / 6 |
| collinear on ℓ∞ | 7 | 50 | = exact (Lemma 2), hence UNSAT (W45) | — |
| triangle, all three centres U2 | 3 | 21 | SAT | 7 |
| triangle, O = U2, the other two with V < 2 | 3 | 21 | SAT | 8 |
| the same two variant-B instances at q = 9 | 3 | 27 | SAT (control) | 10 / 15 |

All SAT solves take under 1 s, and every model is re-checked. Scope of the arc ladder (review R6): all arcs
contained in a conic through O are equivalent under the stabiliser of O, so SAT covers every such arc; complete
6-arcs of PG(2,7) were not tested. The variant-B models are not stored (`variantB.py` drops the model; it
re-solves in under 1 s); the review re-solved and re-checked both variants at q = 7 and q = 9. The k = 7 and k = 8 collinear CP-SAT runs returned
UNKNOWN at 40 s. Without symmetry units this is the exact U2 problem, which W45 needed units to close.

**Lemma 2 (pinned lines, solid).** At tier 1, if a far line L has a point P with F_P = {L}, then the tier-1 rows
at P are exactly 1 ≤ n_L ≤ 4. With k = q collinear centres on a line ℓ, missing only P* ∈ ℓ, every far line
passes through P*, and every other point Q of a far line L has F_Q = {L}. So R(q, 𝒞, 1) is the exact problem.
∎

Tier 1 sees nothing until the centres pin every far line. In the collinear family that needs k = q. In the arc
family, even the full conic leaves f_P ≥ 3 at every point off the conic: an exterior point lies on (q−1)/2
external lines, an interior point on (q+1)/2.

### 2.3 Tier 3 (solid; out/multisets.txt, out/k1d3_unary_q7.jsonl, out/batch1.jsonl)

**Lemma E.** For U2 (or U3) at a single centre O, every point P ≠ O has exactly q far lines, and their loads sum
to 2q + q·x_P. Call a multiset of q integer loads in [0, q+1] with this sum (all ≥ 1 if x_P = 1) *admissible
bad* if it contains a load outside [1,4] but satisfies every tier-d inequality. The counts, by enumeration, are:

| q | d = 1 (x_P = 0 / 1) | d = 2 | d = 3 |
|---|---|---|---|
| 3, 4 | — | — | **0 / 0** (review enumeration) |
| 5 | 18 / 13 | 4 / 4 | **0 / 0** |
| 7 | 78 / 67 | 12 / 12 | **0 / 0** |
| 8 | 146 / 131 | 19 / 19 | 1 / 1 |
| 9 | 261 / 239 | 27 / 27 | 2 / 1 |
| 11 | 750 / 708 | 54 / 54 | 5 / 3 |
| 13 | 1948 / 1871 | 97 / 97 | 11 / 5 |

**Consequence (solid).** R(7, {O}, 3) is the exact U2 problem, hence UNSAT (W45's VeriPB, LRAT and DRAT
certificates). The solvers agree: RoundingSat on the unary encoding gives UNSAT in 40 s (OPB sha256 prefix
7fd72761b1518ced; no proof log), and CP-SAT gives INFEASIBLE in 20 s.

Illustration only (review R4; it ignores compensation by loads ≥ 5, e.g. ℓ_2(5) = 4 > 0, and the enumeration
is the proof): ℓ_2(0) = −6 and ℓ_4(0) = −1, so a load-0 far line through P ∉ S needs roughly 6 far lines of load
2 and 1 of load 4 through P, i.e. 8 lines, while f_P = 7. Lemma E (enumerated at q = 3, 4, 5, 7) is a small-q
coincidence with nothing local about it:
- from q = 8 on, admissible bad multisets exist, for example (0, 2^6, 4) at q = 8 (for P ∈ S: (1, 3^6, 5));
- so the per-point exactness argument fails from q = 8; whether R(q,{O},3) is exact or UNSAT at q = 8, 11 is
  open (UNKNOWN at 90 s; at q = 8 exact U2 is UNSAT, so the relaxation may well be UNSAT too);
- 8 is not prime, and nothing in Lemma E involves primality.

### 2.4 Tier 2 (open at k = 2, 3; out/wit_q7_d2.jsonl, extend_q7_d2.jsonl, k2d2_q7.jsonl, batch2.jsonl)

- k = 1: SAT, with a re-checked model, s = 16. Its far loads are {0:1, 1:16, 2:16, 4:16}: one empty far line,
  and no load 3 at all.
  - It was found by RoundingSat with the pair encoding in 146 s, and by CP-SAT with units in 20–31 s. A second
    CP-SAT seed was UNKNOWN at 60 s.
- Lifting (**solid**, review R3): for this witness, no second centre works. R(7,{O,c},2) fails for this x at
  every one of the 56 points c ≠ O (the review checked all of them directly). This suggests k = 2 may already be
  UNSAT at tier 2 (**heuristic**), but it was not proved.
- k = 2 (O, (0,0), units (1,0), (1,1)): CP-SAT UNKNOWN at 240 s; RoundingSat (unary) TIMEOUT at 150 s.
- k = 3 (triangle, unit (1,1)): CP-SAT UNKNOWN at 60 s and 150 s; RoundingSat (unary) TIMEOUT at 150 s.
- The review's independent CP-SAT model also returned UNKNOWN: k = 2 at 300 s, k = 3 at 150 s.

Lemma E shows that even a positive answer here would not be a bounded-k lemma by itself. At one centre, tier 2
admits 12 bad multisets at q = 7, 19 at q = 8 and 97 at q = 13, so tier 2 relaxes more as q grows. A tier-2
UNSAT at k = 2 or 3 for q = 7 would still need to be tested at q = 8 (U2 UNSAT there by W38/W45-vstar) and at
q = 11. Those instances are larger again, and the solvers already stall at q = 7.

## 3. What the data say about a local-to-global lemma

- **k ≈ q at the tiers that are genuinely relaxations at q = 7 (solid for tiers 0 and 1).**
  - The per-point identity tier needs q centres on a line before it sees U2 at q = 7. At that point it is
    literally exact (Lemma 2).
  - Even the full conic, all three triangle centres forced to U2, or extra centres forced to have V < 2 leave it
    SAT.
  - This extends W45's two-point result (each second centre tested separately) to joint centres, up to q + 1 of
    them. Simultaneous consistency at the per-point-identity level adds nothing.
- **Higher moments buy exactness, not locality (solid for tier 3).** The one tier that closes at k = 1 does so
  because it is the exact problem at q ≤ 7 (Lemma E, enumerated at q = 3, 4, 5, 7). Its admissible slack grows with q, so it is not a uniform
  local certificate.
- **The open tier-2 cell.** k = 2 or 3 at tier 2 could still be UNSAT at q = 7. Even so, any lemma read off it
  would have to survive q = 8, 11, 13, where tier 2 is strictly looser per point.
- **Arithmetic (heuristic; corrected in review R1).** Every relaxation of this kind imposes U2 at O and is implied
  by the exact U2 problem, so it is SAT at q = 4, 5, 9, where U2 exists. Existence of U2 at q = 27 is unknown
  (BARRIERS row 93), so no transfer to all q = 3^r is claimed: a (1..4)-set at q = 3^r gives a model only if it
  has a point with all pencil loads 2. A bounded-k, bounded-d certificate that holds "for all q" or "for all
  primes" must fail at q = 9 at least. The tiers depend on q only through counts: f_P, s = 2q + 2, the window,
  and use no arithmetic of q; by Lemma E (d = 2, 3 columns) they get *weaker* per point as q grows. The analogy
  with BARRIERS row 15 is not claimed: row 15's mechanism (Tarski–Seidenberg feasibility at q = 3^r) is not
  available for a U2-anchored 0/1 program. Nothing here uses that p is prime.

## 4. Labels

- **Solid:**
  - Proposition 1 (tier 0 needs a blocking set of centres, so k ≥ q + 1).
  - Lemma 2 (pinned lines; the k = q collinear tier-1 instance is exact).
  - The tier-1 SAT table at q = 7, including variant B, and the q = 9 variant-B controls (re-checked models).
  - Lemma E and its table (enumeration at q = 3, 4, 5, 7, 8, 9, 11, 13), and the resulting "R(7,{O},3) = exact,
    UNSAT via W45".
  - The tier-2 k = 1 SAT model, and the fact that it extends to none of the 56 second centres.
  - The q = 5, 9 controls (exact U2 sets satisfy every tier; CP-SAT encodings feasible at the fixed model).
- **Numerical:** solver agreement on the k = 1 tier-3 UNSAT at q = 7 (redundant given Lemma E).
- **Heuristic:**
  - "tier 2 at k = 2 might already be UNSAT" (the non-liftability of one witness);
  - the arithmetic remark of §3.
- **Open:** tier 2 at k = 2, 3 (q = 7); tier 3 at k = 1 for q = 8, 11 (exactness or UNSAT); everything at
  q = 13; Sherali–Adams level 2 on the primal (not executed here: tier d is a per-point moment aggregate, not SA
  lifting).
- **Refuted (for this lens):** the hope that a joint relaxation with three simultaneous central-profile centres
  (exact triangle grid, per-point identities, aggregated far counts) is UNSAT at q = 7. It is SAT, in under 0.1 s,
  even with all three centres U2.
- **Novelty:** the multi-centre moment-tier family, Lemma 2, Lemma E and the ladders were not found in the repo /
  literature read. This executes the first half (joint multi-centre model) of the W45-f3-incidence-test untried
  variant; its second half (Sherali–Adams level 2 on the primal) remains untried. Tier 1 at k = 1 overlaps W43's
  per-point-identity LP/ILP and W45-f3's two-point model; what this lead adds is the joint centres and exact x. Lemma E is an elementary enumeration. Proposition 1 is a direct corollary of W45 R1 and
  Bose–Burton.

## 5. Files and reproduction

- `scripts/plane.py`: copied from W38/W45.
- `scripts/mc.py`: the model (OPB: pair/triple or unary encoding) and the independent checker `check`.
- `scripts/mc_cp.py`: CP-SAT encoding.
- `scripts/solve.py`: RoundingSat driver, with optional VeriPB.
- `scripts/tools.py`: environment variables W48_BIN and W48_WORK. OPB files and proofs live in W48_WORK, outside
  the repository; only sha256 prefixes are stored.
- `scripts/run_k.py`: centre ladders (arc, line).
- `scripts/batch1.py`, `batch2.py`, `k2d2.py`: tier-2/3 runs with symmetry units.
- `scripts/wit.py`, `scripts/extend.py`: tier-2 witnesses and lifting.
- `scripts/multisets.py`: Lemma E.
- `scripts/control_q9.py`: q = 5, 9 controls. It imports `inst.py` from the W45 core-extraction directory. (A dead
  line was removed after review R8.)
- `scripts/variantB.py`: variant B. It does not store the models (only status and load statistics).
- `scripts/regen.sh`: regenerates `out/`.
- `out/`: one jsonl file per experiment, plus `multisets.txt`. `single_centre_q5_q7.jsonl` and
  `roundingsat_k1_pairenc_q7.jsonl` hold the first runs with the pair/triple encoding (no units, then scheme-A
  units).

No DRAT/LRAT/VeriPB proof is stored or referenced as new. The only UNSAT verdicts are the k = 1 tier-3 instance,
reduced to W45's certified instance by Lemma E, and the k = q collinear tier-1 instance, reduced by Lemma 2.

## 6. TRIED_LOG entry draft

### W48-multicentre-joint — joint multi-centre moment relaxations of U2 at q = 7 (k centres, per-point tier d)
- **Wave / dir:** wave 48, `2026-12-13_wave48_multicentre_joint/`
- **Direction:** NO (lower bound), restricted shape U2 (≡ U3). Sequel to W45-f3-incidence-test (two-point model,
  separate O′) and W45-q7-core-extraction (global core).
- **Method & exact parameters:**
  - The relaxation R(q, 𝒞, d) has x_P exact for every point. Every line through a centre has load in [1,4], and
    U2 holds at O.
  - Far lines are constrained only through per-point aggregates Σ_{L∈F_P} p(n_L) ≥ 0, for p in tier d:
    - d = 1: n − 1, 4 − n (the per-point identity);
    - d = 2: adds (n−1)(4−n);
    - d = 3: the Lagrange basis on {1,…,4} (a nonnegative virtual distribution);
    - d = 4: exact.
  - Centre families: arc (up to the whole conic) and collinear. Variant B: all three triangle centres U2, or the
    two extra centres with V < 2.
  - Solvers: CP-SAT with one worker, and RoundingSat on OPB with pair/triple or unary encodings. Valid symmetry
    units for k = 1, 2, 3. Every model is re-checked.
  - Lemma E enumeration at q = 5..13. Controls: q = 5, 9 exact U2 sets. About 39 CPU-min.
- **Outcome:**
  - Tier 0 needs the centres to block every line: k ≥ q + 1 (W45 R1 + Bose–Burton).
  - Tier 1 is SAT at q = 7 for arcs k = 2..8 (whole conic) and collinear k = 3..6, and with all three triangle
    centres U2 or V < 2. Collinear k = q is exactly the U2 problem (pinned-line Lemma 2).
  - Tier 3 is UNSAT already at k = 1, but Lemma E shows that at q ≤ 7 it *is* the exact problem: no admissible
    out-of-range far-load multiset (enumerated at q = 3, 4, 5, 7). The count of such multisets is 0, 0, 1, 2, 5,
    11 at q = 5, 7, 8, 9, 11, 13; the per-point argument fails from q = 8, and R(8 or 11,{O},3) is open.
  - Tier 2: k = 1 is SAT (far loads {0:1, 1:16, 2:16, 4:16}), and the witness lifts to none of the 56 second
    centres (solid). k = 2, 3 are undecided (CP-SAT up to 300 s, RoundingSat 150 s).
  - q = 8, 11 tier 3 at k = 1 are UNKNOWN at 90 s.
  - No bounded-k certificate. Nothing uses primality. ROUTE TO PROOF: no.
- **Why it stopped:** simultaneous multi-centre consistency at the per-point-identity level adds nothing until
  about q centres pin every line. That is the global obstruction again. Higher per-point moments become exact at
  small q rather than local: tier 3 = exact at q ≤ 7 and the per-point argument fails from q = 8 on. The
  relaxations are implied by the exact U2 problem, so they are SAT at q = 4, 5, 9 where U2 exists; U2 at q = 27
  is unknown, so no transfer to all q = 3^r is claimed. Any all-q certificate must fail at q = 9, and the tiers
  use no arithmetic of q.
- **Relation to earlier entries:** executes the first half of the W45-f3-incidence-test untried variant (joint
  multi-centre). Sherali–Adams level 2 on the primal remains untried. Partial overlap with W43 per-point
  identities at k = 1.
- **Untried variants:**
  - Decide tier 2 at k = 2, 3 for q = 7, using cube-and-conquer on the unary OPB or longer runs. If UNSAT, test
    q = 8.
  - Tier 3 at k = 1 for q = 8 (only the bad multiset (0, 2^6, 4) survives, so this is a near-exact instance).
  - Mixed tiers: tier 3 only at points on the triangle sides.
  - Weighted aggregates over the points of S only.
  - Sherali–Adams level 2 on centre-line pairs (the untried half of the W45-f3-incidence-test variant).
