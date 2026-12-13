# Wave 42: the core K = {lines of load 3 or 4} as a partial multiple blocking set of the dual lines P* (C = 4)

Date: 13 December 2026. TRIED_LOG id: W42-coresecant-partial-blocking. Direction: NO (C = 4).

Status: research memo, reviewed (review.md); NO-GO as a route: the core demand is the W37 Lemma-W identity
reweighted, R_K is feasible at the p = 13 centre, R_K+ is open there but satisfied by the q = 27 set, and no
prime-only weighted or t-fold bound reaches T ≈ p. Review edits R1–R6 applied (R4: `controls_K.py` fixed and
`out/controls_K.out` regenerated).
This recombines the wave-34 c2 Lemma S (`2026-12-12_wave34_c2_linefree_ball_rich`) with the wave-37 A1 Ball row on U
(`2026-12-12_wave37_recombine`). Scripts are in `scripts/` (run from `scripts/`), outputs in `out/`. CPU: one core,
nice 19, about 45 minutes in total, most of it CP-SAT time limits.

Labels: **[solid]** proved here (and checked numerically where marked); **[data]** finite computation, every reported
solution re-verified by independent asserts; **[heuristic]**; **[refuted]**.

Notation as in c2 / W28-p6. S ⊂ PG(2,p) is a (1..4)-set, s = 2p + a, x_L is the load of line L, t_k = #{L : x_L = k},
f = t2 + t3 (2f = 6p − 4 + 5a − a²), T = s − p − 1, t = ⌈T/3⌉, r = ⌈(s−1)/3⌉, N = p²+p+1. For P ∈ S, n_k(P) = #lines
of load k through P. Q2 = (s² − (2p+3)s + 2N)/2 and Q3 = s² − (3p+4)s + 3N, so t2 = 3t4 − Q3 and t3 = Q2 − 3t4.
U = {x ≥ 2}, K = {x ∈ {3,4}} (the "core"), D = U \ K = {x = 2}. All three are read as sets of dual points.

## 0. Verdict

- The core K is a partial multiple blocking set of the s dual lines P* (P ∈ S). The exact multiplicity is
  |P*∩K| = (s − 1 − n2(P) + n3(P))/3. This identity is W37-mine-blocking Result B / Lemma W
  (W(P*) = Σ_{L∋P}(x_L − 1) = s − 1) plus n3(P); only the K/D split is new here (review R1). The form
  "≥ r − n2(P)" in the brief is weaker, and with an abstract D it is literally c2's richness |P*∩U| ≥ r
  (Lemma K0). So it adds nothing.
- **Literature.** I found no prime-only bound for multiple blocking sets of a *subset* of the lines (or of a point
  subset of size ≈ 2p). Every prime-only multiple-blocking theorem in the wave-37 table (Ball 1996 t-fold,
  Ball–Blokhuis double, Ball triple, Blázsik–Héger–Szőnyi weighted t mod p, Csajbók–Héger 3q−1, Csajbók et al.
  3-fold) assumes that every line of the plane is blocked. The partial-cover literature (Alon–Füredi, Ball–Serra,
  Bishnoi–Boyadzhiyska–Das–den Bakker arXiv:2305.00825, Bishnoi–Boyadzhiyska–Das–Mészáros arXiv:2101.11947,
  Clifton–Huang arXiv:1904.12885) works over every field, needs grid or subspace structure, and is not prime-only.
  K itself is not a dual blocking set. Its fold on the dual lines Q* (Q ∉ S) is 0 for the q = 9 (s = 18, 19) and
  q = 27 sets, so Ball's theorem cannot be applied to K.
  But 3K + D *is* a full weighted multiple blocking multiset of the dual plane (review R2): at Q ∉ S,
  3(n3+n4) + n2 = T + n0 + n3 ≥ T (Lemma W at Q), and at P ∈ S the weight is s − 1 + n3. The full weighted
  theorems still do not apply: T ≈ p + a − 1 lies outside Ball's t < p/2 and BHSz's T ≤ 3p/8 + 1, and W37 Lemma W
  already shows that this weighted object is T mod p, so the known bounds are vacuous on it.
- **Combination with the moments (Prop K2) [solid].** Exactly, |K| − (1/4)Σ_P (s−1−n2(P))/3 = t3/2. A
  partial-blocking bound with excess δ over counting is consistent with the moments only if δ ≤ t3/2 for some
  admissible type, so a contradiction needs δ > max_type t3/2 (≤ f/2 ≈ 3p/2 at the centre; at p = 13, s = 29 the
  maximum is 19.5, not f/2 = 20). With the ceiling demands m_P that a theorem would actually use the real excess is
  smaller (q = 27: 17 instead of 26; Klein: 12.25 instead of 14), so the bar is lower still. The comparison "about
  3× Ball's excess (p+1)/2" is a heuristic (Ball's excess is over t(p+1) for a full t-fold set). This is the same
  wall as W28-p6 / W37-A1.
- **KILL.**
  - The c2 R0 witnesses at p = 11, 13, taken with their *derived* K, fail the K-demand badly: 20–29 of the s points
    violate it (Lemma K1, `out/r0_witness_K.out`). So the derived lens does remove them, as richness removed the
    W28 witnesses.
  - The abstract relaxation R_K (a theorem whose hypotheses are only the per-line demands) is feasible at primes.
    R_K is c2's R0 (Ball fold t, line-free, richness, moment range, E ≤ 7p/3 in the two-stage run) plus the exact
    K-demand 3|P*∩K| + |P*∩D| ≥ s − 1 plus (|K|, |D|) = (t3+t4, t2) of a moment type. It is feasible, verified,
    at p = 11, s = 23, 24, and at p = 13, s = 29 (window centre, the repo (1..5)-set, |U| = 92, E = 22, |K| = 79,
    |D| = 13).
  - Scope (review R5): R_K+ = R_K plus the off-S weighted demand 3|Q*∩K| + |Q*∩D| ≥ T (which every real set
    satisfies) is **open** at the p = 13 centre. The R_K witness violates it at 30 of 154 points Q ∉ F (minimum 11
    < 15); two-stage runs with the off-S demand were infeasible for all 11 U tried, and the joint model was UNKNOWN
    at 400 s (review). R_K+ at p = 11, 13 is an untried variant.
  - The real q = 27 54-set satisfies every row, including R_K+, by identity. So even an R_K+ obstruction at
    p = 11, 13 would be small-p data, not a route.
  - The KILL criterion is met for R_K as defined.

**ROUTE TO PROOF: no.**

## 1. Exact identities [solid; asserted on all control sets in `controls_K.py`]

(1.1) For every point set F and P ∈ F: Σ_{L∋P}(x_L − 1) = s − 1. For a (1..4)-set, n2 + 2n3 + 3n4 = s − 1, hence

  3|P*∩K| = 3(n3+n4) = s − 1 − n2(P) + n3(P) ≥ s − 1 − n2(P).

So K is a partial multiple blocking set of {P* : P ∈ S} with demand m_P = ⌈(s−1−n2(P))/3⌉. Since
⌈(s−1−n2)/3⌉ ≥ r − n2, this is stronger than the brief's form. The identity is W37-mine-blocking Result B /
Lemma W (W(P*) = s − 1) plus n3(P) and is not new; only the K/D split is (review R1). At Q ∉ S the same identity
gives 3(n3+n4) + n2 = T + n0 + n3 ≥ T, so w = 3·1_K + 1_D is a full weighted dual multiset with weight ≥ T off S
and ≥ s − 1 on the P* (review R2).

**Lemma K0 (the brief's demand is richness).** For abstract disjoint line sets K, D with U = K ∪ D, the condition
|P*∩K| ≥ r − |P*∩D| is the same as |P*∩U| ≥ r (c2 richness). The exact form, in weighted-richness form, is
3|P*∩K| + |P*∩D| ≥ s − 1. It is strictly stronger and is the one used below. ∎

**Lemma K1 (derived demand for near-sets).** Let F be any set of s points with loads ≥ 1 on the lines through P ∈ F.
Take K = {F-load 3, 4} and D = {F-load 2}. Then 3|P*∩K| + |P*∩D| ≥ s − 1 holds iff n3(P) ≥ Σ_{k≥5} (k−1) n_k(P).
Summing over F gives the necessary condition 3t3 ≥ Σ_{k≥5} k(k−1) t_k.
*Proof.* s − 1 = n2 + 2n3 + 3n4 + Σ_{k≥5}(k−1)n_k. Subtract this from 3n3 + 3n4 + n2. ∎ (asserted in `r0_witness_K.py`.)

**Lemma S-K (the K-analogue of c2 Lemma S).** For abstract (F, K, D) satisfying the exact demand at every P ∈ F:

  Σ_{L∈K} (x_L − 2)² + Σ_{L∈D} (x_L − 1)² + Σ_{L∉K∪D} x_L(x_L − 1) ≤ 4|K| + |D|.

*Proof.* Sum the demand over F: 3Σ_K x + Σ_D x ≥ s(s−1) = Σ_L x(x−1). Then use x(x−1) − 3x = (x−2)² − 4 and
x(x−1) − x = (x−1)² − 1. ∎ For a real (1..4)-set the slack is exactly 3t3 ≤ 3f ≈ 9p. Two consequences:
- The K-demand is a stability statement with a looser budget than Lemma S (≈ 5p).
- Its weight is minimal at x = 2, not at x ∈ {3, 4}. So abstract K may absorb 2-secants (and, pointwise,
  5-secants) cheaply, and the solutions in §4 do exactly that.

**Prop K2 (combination with t2 = 3Σ_U(x−3)(x−4)/6 and the moments).** For a (1..4)-set:
- |K| = Q2 − 2t4, Σ_P|P*∩K| = 3t3 + 4t4 = 3Q2 − 5t4, t2 = 3t4 − Q3.
- The identity t2 = 3Σ_U (x−3)(x−4)/6 is a tautology: the weight is 1/3 at x = 2 and 0 at x = 3, 4.
- Σ_P (s−1−n2(P))/3 = (s(s−1) − 2t2)/3 = 2t3 + 4t4. Hence

  |K| − (1/4) Σ_P (s − 1 − n2(P))/3 = t3/2 ∈ [0, f/2].

Any lower bound |K| ≥ (1/4)Σ m_P + δ that uses only the demands is consistent with the moments only if δ ≤ t3/2
for some admissible type (review R6: "only if", not "iff"), so a contradiction needs δ > max_type t3/2, which is
≤ f/2 = (6p − 4 + 5a − a²)/4 ≈ 3p/2 at the centre. The two differ when s ≡ 2 mod 3 (t2 = 0 impossible); at
p = 13, s = 29 the maximum t3 is 39, so the threshold is 19.5, not 20. With the ceiling demands m_P the real excess is
smaller (q = 27: 17 against 26; Klein: 12.25 against 14), so the bar a theorem must clear is lower than t3/2.
HEURISTIC comparison: this is ≈ 3× Ball's excess (p+1)/2 for full t-fold blocking sets (different normalisations).
Through the Ball row on U the same wall is the W28/W37-A1 factor 3.3–4.7. ∎ (Numbers: q = 27, t3/2 = 26 against f/2 = 39.5. p = 11 Klein 21-set: t3/2 = 14 = f/2, so at s = 21,
p = 11 no bound with δ > 14 can hold, since the real set sits at the top of the range.)

## 2. Literature search [searched; nothing found]

Question: is there a bound for t-fold (or weighted) blocking sets of a set of about 2p lines (dually, covering a
point subset of size ≈ 2p with multiplicity by lines) that uses that p is prime?
- The wave-37 mining table (`2026-12-12_wave37_mine_blocking/memo.md`, rows B1–B23) was re-read. Every prime-only
  item needs the full set of lines. In Ball's lacunary argument the Rédei polynomial is evaluated on all lines
  through every point off B. B11 (Szőnyi–Weiner) needs all but δ = O(q^{3/2}) lines blocked, and here N − s lines
  are unconstrained.
- arXiv API sweeps: "multiple blocking set(s)", "t-fold blocking", "relative blocking", "partial cover" + plane,
  "blocking set" + "external/secant lines", "multiple blocking" + prime, author Héger, author Nagy. The relevant hits
  were:
  - 2512.24689 (Csajbók et al., small 3-fold blocking sets, full blocking);
  - 1703.07843, 1705.03775 (minimal multiple blocking sets, upper bounds);
  - 1805.01267 (Csajbók–Héger, double, full);
  - 1909.02867 (BHSz, weighted, full);
  - 2409.14213 (Héger–Nagy, Nullstellensatz, needs C ≥ q);
  - 2305.00825 and 2101.11947 (covering grids or F_2^n \ {0} with multiplicity; any field, product structure);
  - 1904.12885 (almost k-covers of hypercubes).
  None treats a partial multiple blocking set of an arbitrary set of ≈ 2p lines in a prime plane.
- A polynomial (Bezout / Alon–Füredi type) bound for a set K meeting each of s arbitrary lines m times gives at most
  |K| ≥ m (a curve of degree < m containing ≥ m points of a line contains it). Here |K| ≈ p²/3 ≫ m ≈ 2p/3, so such
  bounds are vacuous [solid, elementary].
- K is not a full dual blocking set (`out/controls_K.out`, column "K-fold on Q*"): min over Q ∉ S of #K-lines
  through Q is 0 at q = 9 (s = 18, 19) and at q = 27, 2 at p = 7 and q = 9 (s = 20, 22), 3 at p = 11, and 6 at
  q = 9 (s = 28, the unital). So no full-blocking theorem applies to K itself.
- The weighted object 3K + D, however, is a full weighted dual multiset with weight ≥ T at every Q ∉ S (identity
  above; asserted on every control in the review). The full weighted theorems do not reach it: T ≈ p + a − 1 is
  outside Ball's t < p/2 and BHSz's T ≤ 3p/8 + 1, its total weight T(p+1) + p + t3 exceeds the trivial bound by only
  p + t3, and W37 Lemma W shows that the underlying multiset is weighted T mod p, so the bound is vacuous (review R2;
  W37-mine-blocking row B8).

Conclusion: no bound found. Per the brief, the combination step was then only carried out abstractly (Prop K2),
which gives the threshold any future bound would have to beat.

## 3. Controls: real sets [data; `controls_K.py`, `out/controls_K.out`]

Columns: "|K| − Σ⌈d⌉/4" uses the ceiling demands; the non-ceiling excess |K| − Σ((s−1−n2)/3)/4 equals t3/2
exactly (Prop K2, asserted in `controls_K.py`). `controls_K.py` was fixed after review (R4): it previously printed
t3/4 and f/4 under stale labels; it now prints t3/2, f/2 and the non-ceiling excess, and `out/controls_K.out` was
regenerated.

| set | q | s | (t1,t2,t3,t4) | \|K\| (moment range) | \|P*∩K\| | exact demand | min slack | \|K\| − Σ⌈d⌉/4 | t3/2 | f/2 |
|---|---|---|---|---|---|---|---|---|---|---|
| repo | 7 | 16 | 23,9,13,12 | 25 [17,31] | 4..7 | 4..5 | 0 | 5.25 | 6.5 | 11 |
| w19 | 9 | 18 | 50,9,16,16 | 32 [22,38] | 6..8 | 6 | 0 | 5.00 | 8 | 12.5 |
| w19 | 9 | 28 | 28,0,0,63 | 63 [63,63] | 9 | 9 | 0 | 0 | 0 | 0 |
| repo Klein | 11 | 21 | 84,0,28,21 | 49 [31,49] | 8 | 7 | 1 | 12.25 | 14 | 14 |
| w19 | 27 | 54 | 470,27,52,208 | 260 [226,278] | 18..26 | 18 | 0 | 17.00 | 26 | 39.5 |

The identity 3|P*∩K| = s−1−n2+n3 holds at every point of every set (asserted). The q = 27 54-set satisfies the
lens: it is a real (1..4)-set, in the line-free branch with fold 9 and richness ≥ 19 (c2 controls). So any
field-agnostic partial-blocking statement strong enough to matter is false (W19 Tarski barrier).

## 4. KILL tests at primes [data]

(4.1) Derived K on the c2 R0 witnesses (`r0_witness_K.py`, `out/r0_witness_K.out`). These are the same generator
and seeds as c2, F greedy with max load 5 (6 at p = 13, s = 27).

| p | s | F loads t1..t5(,t6) | 3t3 vs Σk(k−1)t_k (k ≥ 5) | points violating exact demand | brief demand |
|---|---|---|---|---|---|
| 11 | 22..27 | e.g. 64,35,16,8,10 | 48 vs 200 … 75 vs 300 | 20/22 … 25/27 | 8/22 … 16/27 |
| 13 | 26..31 | e.g. 84,60,15,5,19 | 45 vs 380 … 93 vs 380 | 26/26 … 29/31 | 11..20 per size |
| 13 | 29 (repo (1..5)-set) | 71,54,24,15,19 | 72 vs 380 | 29/29 | 20/29 |

So with derived K and D, the K-demand (Lemma K1) kills every c2 R0 witness, including the repo 29-set. This is the
one new piece of separating information. But it is a statement about F's own 5-lines: it is the original
constraint (no 5-lines) in weighted form, not a partial-blocking bound.

(4.2) Abstract R_K: the test for a theorem whose hypotheses are only the per-line demands. (Review R3: F* does
determine F's loads, since the number of F*-lines through a dual point L* is x_L; R_K drops that information, and
the p = 13 witness's K contains 19 lines of F-load 5 and 24 of F-load ≤ 2, so it violates the "≤ 4 F*-lines per
K-point" cap that Prop K2's own counting uses.) Constraints, by model (review R5):
- c2 R0: every Q ∉ F on t..p lines of U = K ∪ D (joint models); richness |P*∩U| ≥ r. `rk_abstract.py` imposes no
  upper bound |P*∩U| ≤ p on P ∈ F.
- 3|P*∩K| + |P*∩D| ≥ s − 1 for P ∈ F.
- (|K|, |D|) = (t3+t4, t2) for a moment type of size s.
- E ≤ 7p/3 as in c2: only in the two-stage run (`rk_twostage.py`), not in `rk_abstract.py`.
- None of the models imposes the off-S weighted demand 3|Q*∩K| + |Q*∩D| ≥ T (R_K+); see the review rows below.
Every solution is re-verified by independent code.

| p | s (a) | F | model | result |
|---|---|---|---|---|
| 11 | 23 (+1) | c2 generator | joint, 60 s, hint | FEASIBLE: \|K\| = 50, \|D\| = 13; K holds 10 F-4-lines and 11 F-5-lines |
| 11 | 24 (+2) | c2 generator | joint, 60 s | FEASIBLE (two runs): \|K\| = 59/57, \|D\| = 6/9 |
| 11 | 22, 25, 26 | c2 generator | joint | UNKNOWN (60 s) |
| 11 | 27 | c2 generator | joint | INFEASIBLE in one run, UNKNOWN in the hinted run |
| 13 | 29 (+3, centre) | repo (1..5)-set | two-stage: c2 U with \|U\| = 92, E = 22, then split | **FEASIBLE: \|K\| = 79, \|D\| = 13, type (91,13,27,52)** |
| 13 | 29 | repo (1..5)-set | no fold, no coupling | FEASIBLE: \|K\| = 81, \|D\| = 10 |
| 13 | 29 | repo (1..5)-set | coupling K ⊆ {F-load ≥ 3}, D ⊆ {F-load ≥ 2} | INFEASIBLE (both with and without fold) |
| 13 | 28, 31 | c2 generator | no fold | FEASIBLE (\|K\| = 83, 94); s = 26: INFEASIBLE for that F |
| 13 | 26..31 | c2 generator | joint with fold | UNKNOWN (60 s); s = 27: INFEASIBLE for that F |
| 13 | 28 | c2 generator | two-stage | stage 2 INFEASIBLE for the six U tried (\|U\| = 91..96); inconclusive |
| 13 | 28..30 | derived model (`rk_derived.py`), cap 5 | joint | UNKNOWN (90 s) |
| 11 | 21 | Klein (real) | joint | FEASIBLE (positive control) |
| 27 | 54 | real | joint | UNKNOWN in 60 s (N = 757). It is satisfied by the derived (K, D), by the identities of §1 and the c2 controls |
| 13 | 29 (review) | repo (1..5)-set | same U (\|U\| = 92) plus off-S weighted demand (R_K+) | INFEASIBLE |
| 13 | 29 (review) | repo (1..5)-set | two-stage R_K+, \|U\| ∈ {92, …, 100} × 2 seeds | stage 2 INFEASIBLE for all 10 U (11 U with the one above) |
| 13 | 29 (review) | repo (1..5)-set | joint R_K+, 400 s, then hinted 240 s | UNKNOWN, UNKNOWN |

Reading:
- R_K (the c2 R0 data plus the exact core demand on the P* plus the moment type) is satisfied at the window centre
  of p = 13, where c(PG(2,13)) = 5, by the repo (1..5)-set with 19 lines of load 5. So no theorem whose hypotheses
  are only these per-line demands can exclude cap 4 at p = 13. This is the KILL, scoped to R_K.
- R_K+ (adding the off-S weighted demand that every real set satisfies) is open at the p = 13 centre (review). It
  is satisfied by the q = 27 set, so it could only be used by a prime-only theorem, and none reaches T ≈ p.
- Separating versions found so far: the coupled one (K and D tied to F-loads, which by Lemma K1 says "few 5-lines
  and ≥ 4 3-lines through each point of a 5-line", the original problem in weighted form). Intermediate forms (R_K+,
  or R_K plus the cap "K-points on ≤ 4 F*-lines") were not decided; no prime input enters any of them.

## 5. Why it stops

The core demand is an exact rewriting of Σ_{L∋P}(x_L − 1) = s − 1. Summed, it is the second moment (Prop K2 and
Lemma S-K). Pointwise, it lets an abstract K absorb 5-secants at the price of a few 1- and 2-secants (Lemma S-K
weights). A partial-blocking theorem would have to beat counting by more than max_type t3/2 (≤ f/2 ≈ 3p/2; lower
with ceiling demands), heuristically about 3× what Ball's prime theorem gives in the much stronger full-blocking
setting. The full weighted object 3K + D (weight ≥ T off S) is also out of reach of every prime-only weighted or
t-fold bound (T ≈ p; W37 Lemma W). No such theorem exists in the literature read. For
an arbitrary set of ≈ 2p lines, the polynomial method gives only |K| ≥ m. The prime witnesses (repo cap-5 sets)
satisfy R_K at p = 13 (R_K+ open there) and the 54-set at q = 27 satisfies everything. Same missing step as waves
30–41: bounded loads ⇒ intermediate-scale structure.

## 6. Claims

| claim | label |
|---|---|
| 3\|P*∩K\| = s−1−n2+n3; demand ⌈(s−1−n2)/3⌉ ≥ r − n2 | solid (checked on all controls); = W37 Lemma W plus n3, not new |
| Lemma K0: the brief's demand with abstract D is c2 richness | solid |
| Lemma K1: derived demand ⇔ n3 ≥ Σ_{k≥5}(k−1)n_k | solid (asserted on 13 sets) |
| Lemma S-K, slack 3t3 ≤ 3f ≈ 9p on real sets | solid; an elementary rewriting of the second moment |
| Prop K2: non-ceiling excess over counting = t3/2; a contradiction needs δ > max_type t3/2 (≤ f/2 ≈ 3p/2) | solid (identity); "≈ 3× Ball" heuristic |
| 3K + D is a full weighted dual multiset (≥ T off S); no prime-only bound reaches T ≈ p | solid (identity); literature (negative) |
| No prime-only bound for partial multiple blocking of ≈ 2p lines in the literature read | literature (negative, not exhaustive) |
| K is not a full dual blocking set (fold 0 at q = 9, 27) | data |
| Derived K kills all c2 R0 witnesses at p = 11, 13 | data |
| Abstract R_K feasible at p = 11 (s = 23, 24) and p = 13 (s = 29, centre, with Ball fold) | data (verified) |
| R_K+ (with off-S weighted demand) at the p = 13 centre | open (review: 11 U infeasible in two stages, joint UNKNOWN) |
| Route closed | heuristic-solid (KILL met for R_K; q = 27 satisfies R_K+) |

## 7. Reproduction (from `scripts/`; imports wave-19 `gf.py` and wave-34 c2 scripts read-only)

```
python3 controls_K.py | grep -v dup > ../out/controls_K.out           # ~1 min (PG(2,27))
python3 r0_witness_K.py > ../out/r0_witness_K.out                    # ~2 min
python3 rk_abstract.py 11 22 27 60 > ../out/rk_abstract_p11_hint.out  # ~6 min; rk_abstract_p11.out is the run before hints were added
python3 rk_abstract.py 13 26 31 60 > ../out/rk_abstract_p13_hint.out
python3 rk_abstract.py 13 26 31 30 nofold > ../out/rk_abstract_p13_nofold.out
python3 rk_repoF.py 60 > ../out/rk_repoF.out
python3 rk_twostage.py 20 20 > ../out/rk_twostage_p13_repo.out       # the centre witness at p = 13
python3 rk_twostage.py 10 10 11 22; python3 rk_twostage.py 10 10 13 28   # out/rk_twostage_gen.out
python3 rk_derived.py 13 28 30 5 90 > ../out/rk_derived_p13.out
```

## 8. TRIED_LOG entry draft

### W42-coresecant-partial-blocking — core K = {load 3,4} as a partial multiple blocking set of the dual lines P*
- **Wave / dir:** wave 42, 2026-12-13_wave42_coresecant_partial_blocking (memo.md; scripts/kcommon.py, controls_K.py,
  r0_witness_K.py, rk_abstract.py, rk_repoF.py, rk_twostage.py, rk_derived.py; out/)
- **Direction:** NO (C = 4), literature search + relaxation test; recombines c2 Lemma S (W34) with the Ball row on U (W37-A1)
- **Method & exact parameters:**
  - Exact multiplicity 3|P*∩K| = s−1−n2+n3 (= W37 Lemma W plus n3). Lemma K0: the r − n2 demand is richness. Lemma K1: the derived demand
    is n3 ≥ Σ_{k≥5}(k−1)n_k. Lemma S-K: weights (x−2)² on K, slack 3t3. Prop K2: the excess over counting is t3/2.
  - Literature: the wave-37 table plus arXiv sweeps (multiple / t-fold / relative / partial blocking, Héger, Nagy,
    grid covering with multiplicity).
  - Controls q = 7, 9, 11, 27.
  - Derived-K test on c2 R0 witnesses (p = 11, s = 22..27; p = 13, s = 26..31; repo 29-set).
  - Abstract R_K by CP-SAT, joint (60 s) and two-stage (c2 U, then split), plus a derived model.
- **Outcome:**
  - No prime-only bound for partial multiple blocking of ≈ 2p lines found. All prime-only theorems need every line
    blocked, and K has fold 0 on some Q* at q = 9, 27.
  - A contradiction needs excess δ > max_type t3/2 (≤ f/2 ≈ 3p/2) over counting (heuristically ≈ 3× Ball's).
  - The derived K kills every c2 R0 witness (20–29 of s points violate).
  - But the abstract R_K is feasible, verified, at p = 11 (s = 23, 24) and at the p = 13 centre (s = 29, repo
    (1..5)-set, |U| = 92, E = 22, |K| = 79, |D| = 13). R_K+ (off-S weighted demand) is open at the p = 13 centre
    (review). The q = 27 54-set satisfies everything.
  - KILL met for R_K. ROUTE TO PROOF: no.
- **Why it stopped:** barrier. The core demand is the pointwise form of Σ(x_L − 1) = s − 1, and summed it is the
  second moment. A theorem whose hypotheses are only the per-line demands cannot separate: the prime witnesses
  with 5-lines satisfy R_K. The full weighted form (R_K+) is satisfied by q = 27 and lies beyond every prime-only
  weighted/t-fold bound (T ≈ p). The derived form is the original "no 5-lines" constraint in weighted form.
- **Untried variants:**
  - Joint R_K with fold at p = 13, s = 26..28, 30, 31 and at p = 17 with longer limits or better F (UNKNOWN at 60 s).
  - A prime-only "partial Ball" theorem for line sets that are themselves dual (1..C)-sets: it would need excess
    > 3p/2 and must fail at q = 27.
  - The derived model at p = 13 with longer limits.
  - R_K+ (R_K plus the off-S weighted demand) at p = 11 and at the p = 13 centre, and R_K plus the cap "K-points on
    ≤ 4 F*-lines" (review R5; low priority, since q = 27 satisfies R_K+).
