# Wave 34: line-free branch of the Ball route on U, with the richness of the dual lines P* (C = 4)

Status: research memo, reviewed (review.md); no route to a proof — the Ball route on U with richness is dead at
the R0 level for p ≤ 17 (verified (U, F) witnesses at p = 11, 13, 17 with excess well below E_max); the E_max table
is a re-derivation of W28-p6 / W37-A1, Lemma S is an elementary rewriting of the moment identities, the line-free
framing is obsolete (W37-mine-blocking Result A); the coupled sec2 level bites at p = 13 but is a (U, F) condition
close to the original problem, not a Ball bound. Required review edits 1–10 applied (marked "corrected after
review").

Date: 12 December 2026. TRIED_LOG id: W34-c2_linefree_ball_rich. Builds on W28-p6-cap4prime (barrier row "Ball's
t-fold prime bound on the dual set U"). Scripts are in `scripts/` (run from `scripts/`), outputs in `out/`.
CPU: one core, nice 19, about 40 minutes in total (the p = 17 / 19 F-searches took most of it).

Labels: **[solid]** proved here and checked numerically; **[data]** exact computation with independent verification
of every reported solution; **[heuristic]**; **[refuted]**.

Notation as in W28-p6. S ⊂ PG(2,p) is a (1..4)-set, s = |S| = 2p + a, x_L the load of line L, t_k = #lines of
load k, f = t2 + t3, T = s − p − 1, t = ⌈T/3⌉. U = {L : x_L ≥ 2}, viewed as a set of dual points. For P ∈ S,
v_k(P) = #lines of load k through P. "Line-free branch": every point off S lies on a tangent (with S minimal, every
point of S also does), so U contains no dual line.

## 0. Verdict

Framing note (corrected after review): W37-mine-blocking Result A (BARRIERS row "Ball's t-fold prime bound on U over
the whole window") shows that Ball's Thm 4.2 needs no line-free hypothesis for t ≥ 2, so the line-free /
non-line-free split of the Ball route no longer exists. The line-free constraint is kept in R0 below; it only
tightens R0, so feasibility of R0 is the stronger statement.

The new constraint (each dual line P*, P ∈ S, carries many points of U) is real: it excludes every generic
t-fold set of the W28 type (§3). But it is satisfied, up to a slack of about 5p, by any point set F with about
p²/3 lines of load 3 or 4 (Lemma S, §2). Such sets exist at small primes: near-(1..4)-sets with a few lines of load
5 or 6. With them the relaxation (U, F) is feasible, with excess well below 7p/3, at every size s = 2p..2p+5 for
p = 11 and 13, and at s = 36 and 39 for p = 17 (§4). p = 19 was not reached. The KILL criterion of the plan is met
in a scoped form: the Ball route on U, with richness, is dead for p ≤ 17 (centre sizes listed above). For large p,
R0 feasibility is the existence of near-(1..4)-sets with O(p) defects (open; heuristic). At the R0 level richness
adds nothing that separates primes from q = 27; the coupled level sec2 does bite at p = 13 (§5), but it is a
(U, F) condition close to the original problem, not a Ball-route bound.
**ROUTE TO PROOF: no.**

## 1. Re-derivations (check (i)) [solid; `symbolic.py`, `out/symbolic.out`]

- Richness. From v1+v2+v3+v4 = p+1 and v2+2v3+3v4 = s−1: |P* ∩ U| = v2+v3+v4 = (s − 1 + 2v2 + v3)/3 ≥ ⌈(s−1)/3⌉.
  Near the centre this is 2t − 1 to 2t + 1, so it is stronger than the "2t − 3" of the plan. The exact bound
  r = ⌈(s−1)/3⌉ is used everywhere below.
- Identity 3|U| = T(p+1) + p + 2t2 + t3: checked symbolically from the three moment equations (difference 0).
- Moment ("D") identity: 2f = 2(t2+t3) = 6p − 4 + 5a − a². With 2t2 + t3 = 2f − t3, the excess
  E = |U| − t(p+1) is exactly as follows. This table is a re-derivation (exact form) of W28-p6; W37-recombine A1
  already gave the exact Ball row on the whole window (corrected after review):

  | T mod 3 | E | E_max (t3 = 0) | E_min (t3 = f) |
  |---|---|---|---|
  | 0 | 7p/3 − 4/3 + (5a−a²)/3 − t3/3 | 7p/3 + (5a − a² − 4)/3 | 4p/3 + (5a − a² − 4)/6 |
  | 2 | 2p − 5/3 + (5a−a²)/3 − t3/3 | 2p + (5a − a² − 5)/3 | p + (5a − a² − 6)/6 |
  | 1 | 5p/3 − 2 + (5a−a²)/3 − t3/3 | 5p/3 + (5a − a² − 6)/3 | 2p/3 + (5a − a² − 8)/6 |

  (The rows are indexed by T ≡ −ρ mod 3 with t = (T + ρ)/3; ρ is renamed from r after review, since r is the
  richness bound elsewhere.) So "E ≤ 7p/3" is implied by the moments in every
  case, up to +2/3 at a = 2, 3 for T ≡ 0 (e.g. p = 13, s = 29: E_max = 31 > 30.33). A structured Ball bound
  contradicts the identity only if it gives E > E_max. That needs about 7p/3, 2p, 5p/3 for T ≡ 0, 2, 1, that is
  4.7, 4, 3.3 times Ball's (p+1)/2, which is the W28 figure. The exact per-size ranges of |U| and E for
  p = 11..47 and 101 are tabulated in `out/symbolic.out`.

## 2. What richness really says: Lemma S [solid; elementary rewriting of the moment identities, no novelty claimed; `budget.py`, `out/budget.out`]

**Lemma S.** Let F be any set of s points of PG(2,p), with line loads x_j, and U any set of lines such that every
P ∈ F lies on at least r lines of U. Then

  Σ_{j∈U} (x_j − 3)(x_j − 4)/6 + Σ_{j∉U} x_j(x_j − 1)/6 = s(s−1)/6 + 2|U| − Σ_{j∈U} x_j ≤ B := s(s−1)/6 + 2|U| − s·r.

Proof. Σ_{j∈U} x_j = Σ_{P∈F} |P* ∩ U| ≥ sr, and Σ_j x_j(x_j−1) = s(s−1) for every point set. Also
(x−3)(x−4)/6 = x(x−1)/6 − x + 2. ∎ The identity is checked exactly on the stored real sets (q = 7, 9, 11) and on
20 random (F, U) pairs at p = 13.

Every term on the left is ≥ 0. The weights are 2, 1, 1/3, 0, 0, 1/3, 1, 2 for loads 0..7 on U-lines, and
x(x−1)/6 on the other lines. With |U| = moment maximum and r = (s−1)/3:
B = 5p − 10/3 + (25a − 5a²)/6 ≈ 5p (exact values, e.g. B = 44.3 at p = 13, s = 26, are in `out/budget.out`).

Consequences.
1. Richness together with |U| ≤ moment maximum forces U to consist, up to O(p) exceptions, of lines meeting F
   in exactly 3 or 4 points. Equivalently, F carries about p²/3 lines of load 3–4, and at most 3B ≈ 15p lines of
   U have load 5 (fewer of higher load).
2. For the real pair (U = {x ≥ 2}, F = S) the left side equals t2/3 exactly, and B equals t2/3 plus the richness
   surplus Σ_U x − sr (corrected after review). So Lemma S is a rewriting of the moment equations, and it is exactly
   as sharp as they are.
3. Hence richness is a stability statement of the form "F is a (1..4)-set up to O(p) defects". It is blind to the
   difference between a (1..4)-set and a (1..5)-set with O(p) lines of load 5, and those exist at small primes.

## 3. Check (ii): the W28 counterexamples do not survive richness [data; `check_ii.py`, `out/check_ii_p13.out`]

At p = 13, s = 23..29, U was built as in W28 (CP-SAT small line-free t-fold set, randomly padded without completing
a pencil) at the moment minimum and maximum of |U|, one random padding per target. Of the 14 cases, 11 are valid and
3 are padding misses: a starting set was already larger than the moment minimum (marked valid=False). In all 14
cases the rich points R = {P : ≥ r lines of U} number
only 6–38, far fewer than s, and **R does not even block all lines**. So no family F exists. Generic t-fold sets
fail richness by a wide margin, as Lemma S predicts: their U-lines are not organised into 3–4-secants of any
2p-set. **(ii) is NOT a kill.** Richness does remove the W28 witnesses.

## 4. Check (iii): the relaxation (U, F) is feasible at primes [data; `relaxF.py`, `sweep.py`, `out/sweep_*`]

Relaxation R0 (in the original plane). F is a set of s points meeting every line, and U is a set of lines with:
- every point on ≥ t and ≤ p lines of U (t-fold, line-free);
- every P ∈ F on ≥ r = ⌈(s−1)/3⌉ lines of U;
- |U| in the exact moment range for s, and E ≤ 7p/3.

The joint CP-SAT model (`relax.py`) returned UNKNOWN in 60 s at p = 13, s = 26, so a two-stage search was used.
F is a greedy (or, if greedy fails, CP-SAT) blocking set of size s with maximum load 5, 6 or 7. U is then found by
CP-SAT, minimising |U|. Every reported solution is re-verified by in-script asserts in `solveU` (these share the PG
and U_range code with the solver, so they are not independent; corrected after review). The review re-checked
p = 11 and 13 with independent code: p = 11, s = 24: E = 15 (matches); p = 11, s = 27: E = 16 with another F (memo
17; not a conflict). The p = 17 solutions were not saved, so they rest on the in-script asserts only.

| p | s (a) | F max load | result | E found (moment range of E) |
|---|---|---|---|---|
| 11 | 22..27 (0..5) | 5 | feasible, all six sizes | 13, 15, 15, 13, 17, 17 (E_min 6..15, E_max ≤ 26) |
| 13 | 26..31 (0..5) | 5 (s = 27: 6) | feasible, all six sizes | 23, 17, 18, 22, 17, 18 |
| 17 | 36 (2), 39 (5) | 6 | feasible | 33, 33 (7p/3 = 39.7) |
| 17 | 34, 35, 37, 38 | – | no F found / U UNKNOWN in 20 s | – |
| 19 | 38..41 | – | no F of load ≤ 7 found (20 s; 200 s at s = 41, cap 6) | – |

Also (console runs of `relaxF.py 13 29 cap5 60 1 [sec2]` and `relaxF.py 13 26 cap6 30 3`, output not saved):
- The repo's 29-point (1..5)-set of PG(2,13) (`results/q13_cap5.txt`, a = 3, the window centre) itself serves as
  F. Optimal |U| = 92, E = 22 < 30.33 (confirmed by independent re-run in the review; U contains 2 lines of F-load
  1, 32 of load 2 and 19 of load 5, as Lemma S allows).
- [unverified: console output not saved, not re-run] At p = 13, s = 26, a greedy F with max load 6 gives E = 22.

Off-centre, the repo (1..5)-sets at p = 17 (s = 44, a = 10) and p = 19 (s = 50, a = 12) give R0 INFEASIBLE
(`out/relaxF_cap5_p17_19.out`). There the moment range of |U| is narrow (|U| ∈ [170,177], [211,215]), so B is
small. This concerns only the upper window, not the centre.

Positive controls [data; `controls.py`, `out/controls.out`]. The real sets satisfy R0 automatically when they lie
in the line-free branch. They do:
- q = 27, the 54-set (a = 0, the centre): **in the line-free branch**, minimal; type (470, 27, 52, 208), t = 9,
  E = 35, richness 19..27 ≥ r = 18.
- q = 9: s = 18, 19, 20, 28 are in the line-free branch. s = 22 (a = 4) is NOT (3 points with no tangent), which
  matches W28.
- p = 7 (s = 16) and p = 11 (s = 21) repo sets are in the line-free branch.

p = 11 is weak evidence: a proof for large p does not need to work at p = 11 (corrected after review; the earlier
sentence inferring this from the s = 21 set at p = 11 was a non sequitur, since s = 21 says nothing about
s = 22..27). Side remark from the review: the q = 9, s = 28 set has |U| = 63 < (t+½)(q+1) = 65, so Ball's bound
fails at q = 9, as it should (q not prime). At q = 9, 27 the separate R0 sweep was not run (budget). The control is the real sets.

Conclusion of (iii): **KILL criterion met** at p = 11, 13 (all centre sizes) and p = 17 (s = 36, 39), with
excess ≤ 7p/3. Excesses as low as 13 (p = 11), 17 (p = 13), 33 (p = 17) occur. These are all below 3p and below
E_max, so no "structured Ball bound" E ≥ 3p (or even E > E_max) built from fold, line-freeness, richness and |U|
can hold for p ≤ 17 at these sizes (scoped after review). For large p, R0 feasibility is the existence of
near-(1..4)-sets with O(p) defects (open; heuristic), so for large p the question reduces to a ±1 version of the
problem. The SUCCESS branch (a structured lacunary-polynomial bound) was therefore not attempted.

Where primality would have entered: only in Ball's theorem (t-fold, t < p/2 ⇒ |U| ≥ (t+½)(p+1); no line-free
hypothesis needed for t ≥ 2, W37-mine-blocking Result A). The R0 witnesses are at primes p ≤ 17, so neither Ball's
bound nor any strengthening that uses only (t-fold, line-free, richness, |U|) reaches the centre at p ≤ 17; for
large p this is open (heuristic, see above).

## 5. Why it stops (structural)

By Lemma S, "rich dual blocking family" = "F is a (1..4)-set up to O(p) weighted defects", with defect budget
B ≈ 5p. The real constraint (C = 4 exactly) differs from R0 only inside this O(p) budget. The candidates that fill
it, (1..5)/(1..6)-sets with about 10–20 lines of load 5–6 at p = 11..17, exist at primes, and they are as random-looking
as the prime witnesses. So this repeats the wave 30–33 obstruction: a NO proof would have to show that a (1..5)-set
with only O(p) lines of load 5 cannot exist at the centre, which is the original problem in a ±1 form.
[heuristic for large p: R0 feasibility at p ≥ 19 needs near-(1..4) sets, whose existence is open; c(PG(2,p)) ≤ 5
is known only up to p = 41.]

Intermediate coupling. Requiring also U ⊆ {lines with F-load ≥ 2} ("sec2") makes the 29-point (1..5)-set at
p = 13 INFEASIBLE (console run, confirmed by the review). Adding "loads ≤ 4" gives back the full problem, which is
infeasible at p = 13 by the repo computer proof. The review ran sec2 with other F (corrected after review; CP-SAT F
with load ≤ 5, fallback ≤ 6, 25 s per F, 40 s per U, at most 2 F per size):

| p | s | sec2 result |
|---|---|---|
| 11 | 23 | FEASIBLE, E = 19 (E_max 21.7) |
| 11 | 24 | INFEASIBLE (1 F) |
| 11 | 25, 26 | INFEASIBLE (2 F each) |
| 11 | 27 | FEASIBLE, E = 24 (E_max 24.3) |
| 13 | 29 | INFEASIBLE (repo 29-set, plus 1 CP-SAT F) |
| 13 | 30, 31 | INFEASIBLE (2 F each) |
| 13 | 26, 27, 28 | no F with load ≤ 6 found in 25 s |

sec2 is the first level where richness bites at p = 13 (0 of 7 tested F at s = 29..31 admit a U). But sec2 is
satisfied by every real (1..4)-set (q = 9, 27 controls), so a sec2 contradiction would have to use primality
somewhere other than Ball, which only sees U: it is a coupled (U, F) statement close to the original problem, not
a Ball-route result. At p = 13 the original problem is already infeasible, so sec2 infeasibility there is
uninformative. "Richness adds nothing" holds at the R0 level only.

## 6. Claims

| claim | label |
|---|---|
| \|P*∩U\| = (s−1+2v2+v3)/3 ≥ ⌈(s−1)/3⌉; identity 3\|U\| = T(p+1)+p+2t2+t3; exact E_max/E_min table | solid (symbolic); the table is a re-derivation of W28-p6 (exact form) |
| E ≤ 7p/3 is implied by the moments (up to +2/3); a contradiction needs E > E_max ≈ 7p/3, 2p, 5p/3 | solid; re-derivation of W28-p6 / W37-recombine A1 |
| Lemma S (richness ⇔ O(p)-stability towards a 3/4-secant structure, B = 5p − 10/3 + (25a−5a²)/6) | solid; elementary rewriting of the moment identities; no novelty claimed |
| W28 generic t-fold sets admit no rich blocking family (p = 13, s = 23..29, 14 cases: 11 valid, 3 padding misses) | data |
| R0 feasible at p = 11 (s = 22..27), p = 13 (s = 26..31), p = 17 (s = 36, 39), E ≤ 7p/3 | data (in-script asserts; independently re-checked by the review at p = 11, 13) |
| sec2 (U ⊆ F-secants): p = 11 feasible at s = 23, 27, infeasible at 24..26; p = 13 infeasible for 7 F at s = 29..31 | data (review) |
| p = 19 centre and p = 17, s = 34, 35, 37, 38 not reached | data (negative = nothing) |
| q = 27 54-set and q = 9 sets of sizes 18, 19, 20, 28 lie in the line-free branch; q = 9, s = 22 does not | data |
| Ball route on U, with richness, dead for p ≤ 17 (R0 witnesses); for large p open (near-(1..4)-sets with O(p) defects) | data + heuristic (KILL criterion of the plan met in scoped form) |

## 7. Reproduction (from `scripts/`)

```
python3 symbolic.py > ../out/symbolic.out           # seconds
python3 controls.py > ../out/controls.out           # ~1 min (PG(2,27))
python3 budget.py > ../out/budget.out
python3 check_ii.py 13 10 > ../out/check_ii_p13.out # ~5 min
python3 sweep.py 20 x 11 13                         # ~5 min. out/sweep_R0_p11_13.out was produced by the first version
                                                    # (no CP-SAT fallback for F). Only p = 13, s = 27 can differ.
python3 sweep.py 20 x 17 19                         # ~20 min, out/sweep_R0_p17_19_q9_27.out (stopped before q = 9, 27)
python3 relaxF.py 19 50 cap5 60 1; python3 relaxF.py 17 44 cap5 60 1
python3 p19.py 19 41 6 200 90
```

## 8. TRIED_LOG entry draft

### W34-c2_linefree_ball_rich — Ball t-fold route on U in the line-free branch, plus richness of the dual lines P*
- **Wave / dir:** wave 34, 2026-12-12_wave34_c2_linefree_ball_rich
- **Direction:** NO (C = 4), relaxation test + barrier
- **Method & exact parameters:**
  - Exact richness |P*∩U| = (s−1+2v2+v3)/3 ≥ ⌈(s−1)/3⌉.
  - Exact excess table from the moment identity 2f = 6p−4+5a−a² (re-derivation of W28-p6 / W37-recombine A1).
  - Lemma S (elementary rewriting of the moments): Σ_U (x−3)(x−4)/6 + Σ_{∉U} x(x−1)/6 ≤ s(s−1)/6 + 2|U| − sr.
  - (ii) on W28-type padded t-fold sets at p = 13, s = 23..29.
  - (iii) two-stage CP-SAT: F a greedy/SAT blocking set with load ≤ 5..7, then U minimising |U| under t-fold,
    line-free, richness, the moment range and E ≤ 7p/3, at p = 11, 13, 17, 19, s = 2p..2p+5.
  - Controls: real sets at q = 7, 9, 11, 27.
- **Outcome:**
  - Richness kills all 14 W28 generic witnesses (11 valid, 3 padding misses): rich points do not block.
  - But R0 is feasible at p = 11 (s = 22..27), p = 13 (s = 26..31) and p = 17 (s = 36, 39), with E = 13..33 < 7p/3,
    using near-(1..4) sets F (max load 5–6); in-script asserts, independently re-checked by the review at p = 11,
    13. The repo 29-set (1..5) at p = 13 works directly (E = 22, confirmed by the review).
  - sec2 coupling (review): p = 11 feasible at s = 23, 27; p = 13 infeasible for 7 F at s = 29..31. It is a coupled
    (U, F) condition close to the original problem, not a Ball-route bound.
  - p = 19 centre not reached.
  - The q = 27 54-set is in the line-free branch (E = 35, richness ≥ 19). q = 9, s = 22 is not.
  - E ≤ 7p/3 is implied by the moments, so a contradiction needs E > E_max (≈ 4.7/4/3.3 × Ball's bound).
  - Line-free framing obsolete: Ball's Thm 4.2 needs no line-free hypothesis for t ≥ 2 (W37-mine-blocking
    Result A).
  - KILL criterion met in scoped form (p ≤ 17). ROUTE TO PROOF: no.
- **Why it stopped:** barrier (data for p ≤ 17, heuristic beyond). By Lemma S, richness means "F is a
  (1..4)-set up to an O(p) defect budget, B ≈ 5p". Near-(1..4) sets with O(p) lines of load 5–6 exist at
  p = 11, 13, 17 and satisfy everything. Separating them from true (1..4)-sets is the original problem in a ±1 form.
- **Untried variants:**
  - "sec2" coupling at p = 17, 19 centre sizes with a better F generator, and at q = 9, 27 with near-(1..4) F that
    are not real sets (to see whether sec2 infeasibility is prime-specific; expected to collapse into the original
    problem).
  - The R0 sweep at q = 9, 27 beyond the real sets.
  - p = 19 / 23 centre with a better F generator (e.g. trimming cap-5 sets of larger size, or symmetric F).
  - A Lemma-S-weighted lacunary polynomial, (x−3)(x−4) as a vanishing condition, at the centre.
