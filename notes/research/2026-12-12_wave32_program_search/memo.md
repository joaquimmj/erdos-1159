# Wave 32 — YES side by formula (program) search across primes

Status: research memo, reviewed (review.md); no route: formulas whose clauses lie on boundedly many bounded-degree curves are excluded by AGY via a containment argument (Prop. O, solid modulo W1-A01-defin), scores sit at the random level, and the one non-random signal (formula #6 blocking at q = 3^r) is a characteristic-3 effect, not a prime-using step; band/Bohr atoms remain open (item 22); required review edits applied.

Lens: instead of searching a set at one prime, search short uniform formulas that define a point set of PG(2,q) for every q, and score each formula at many primes at once (max line load and missed lines). TRIED_LOG id: W32-program-search.

Summary: no formula in the grammar beats the ~log p trend, or even i.i.d. random sets under the same repair. The best pure formulas #0 and #4 miss a stable fraction of lines (4–7 % at p = 127..499); reading this as the AGY δ is a heuristic interpretation. Through a containment argument the AGY definable-set theorem covers every formula of this grammar, order atoms included, because every clause contains a sparse ring atom (Section 2). Formulas with order atoms did no better than the others. One non-random signal: formula #6 is a pure blocking set with cap ≤ 7 at q = 9, 27, 81, 243 (characteristic 3), and misses 2–6 % of lines at every prime tested; this is a characteristic-3 effect, not a prime-using NO step (§3.4).

## 1. Setup

### 1.1 Grammar (scripts/engine.py)

A formula F gives a set S_F(q) = A ∪ I. Here A ⊂ AG(2,q) is the affine part (points (x:y:1)). I is a set of points at infinity: the points (1:t:0) with rep(t) < k, plus optionally (0:1:0). The integer k and the on/off switch for (0:1:0) are part of the genotype. A is a union of up to 4 clauses. Each clause is the AND of one **sparse atom** and 0–4 **filters**. Polynomials have degree ≤ 3, integer coefficients in [−2, 2], and must involve both x and y in sparse atoms.

Sparse atoms (each defines about K curves, so |A| ≈ Kq):
- `int`: rep(P) ∈ [lo, lo+K), with lo ∈ {0, ⌊q/2⌋, ⌊q/3⌋, ⌊q/4⌋} and K ≤ 7;
- `geo`: log_g P ∈ [s, s+K), where g is the least primitive root (a discrete-log interval);
- `sq`: P ∈ {i² : i < K}.

Filters (dense):
- `res`: log_g P ≡ r mod m, for m ∈ {2, 3, 4, 6} (power-residue characters);
- `frac`: rep(P) < (a/b)q;
- `cmp`: rep(P) < rep(Q) (the mixed ring + order predicate listed as an untried variant under W1-A01-defin in TRIED_LOG; see also W2-nondef and TRIED_LOG open item 22, "Mixed ring+order definable sets").

rep is the integer representative in [0, q). For q = 3^r it is the base-3 digit value, with tables for the fields F_9 = F_3[i]/(i²+1) and F_27 = F_3[i]/(i³+2i+1). So the same formula is also evaluated at q = 9 and 27. All parameters are independent of q.

### 1.2 Score

For each q we record:
- the pure cap (maximum line load) and the number of missed lines of S_F(q);
- the **repaired cap**. A deterministic greedy pass goes through the missed lines; for each one it adds the point on it that minimises the resulting maximum load (ties broken by the smaller sum of loads). Formulas that miss more than 8 % of the lines get penalty 60 and are not repaired.

The fitness is the sum of the repaired caps at p = 31, 53, 79, 101. The search is an evolutionary run (mutation, crossover and fresh random formulas, elitism 1/4, population 60, 120 generations) with three seeds, 16 379 distinct formulas in all (scripts/search.py). Held-out validation is at p = 127, 151, 181, 211 and 251..499, plus q = 9 and 27 (scripts/validate.py, scripts/analyze.py).

### 1.3 Baselines (scripts/randbase.py)

- **Random:** i.i.d. affine sets of density K/q (K = 2..4) plus 3 points at infinity, then the same greedy repair; 3 to 5 seeds per (q, K).
- **Greedy from empty:** the same repair started from S = {(0:1:0)}.
- **Known witnesses** (lsinv and earlier waves): cap 7 for p ≤ 197, cap 8 for p = 211..461.

Compute: about 17 CPU-minutes, one core, nice 19.

## 2. A structural statement: what the grammar can and cannot do

**Lemma D (solid, elementary).** For bounded K, every sparse atom and every `res` filter is defined in the language of rings, uniformly in q. The `geo` atom also needs the parameter g. The reason is that each target set is a finite set of constants:
- [lo, lo+K) with lo = ⌊q/b⌋ becomes {c/b + i}, a set of bounded-height rationals mod p, which may depend on p mod b. That is a finite case split, so the set is still uniformly definable.
- {g^s, ..., g^{s+K−1}} is a finite set of parameters.
- {i²} is a finite set of constants.
- "log_g P ≡ r mod m" holds iff P ∈ g^r·(F_q^*)^m, which is ∃-definable with the parameter g^r.

So a formula without `frac` or `cmp` atoms defines a set D_F(q) with complexity bounded independently of q. The cap-C version of the AGY / W1-A01-defin theorem then applies: for char > p0(F, C), a definable set with at most C points per line misses at least δq² lines. Hence **no order-free formula in this grammar can give a YES family.** (Label: solid modulo the W1-A01-defin theorem, which is solid in TRIED_LOG, and its standard uniformity in parameters.)

**Proposition O (solid modulo W1-A01-defin, uniform in parameters; proof from the review).** The same conclusion holds when `frac` and `cmp` filters are present. Proof (containment):
- Every clause is contained in its sparse atom set, so S ⊂ D ∪ I, where D is the union of the atom sets: at most 4K curves of degree ≤ 3, ring-definable with parameter g. The filters are irrelevant.
- Let D' be D minus its line components, and B = S ∩ (line components). Then |B| ≤ C·#(line components), which is bounded.
- T = D' ∪ B ∪ I is definable with boundedly many parameters. Its cap is at most 12K + |B| + |I|. It contains S, so it blocks whenever S does.
- AGY then gives a contradiction for char > p0. ∎

Proposition O is a short corollary of AGY / the bounded-union-of-curves barrier (BARRIERS_INDEX row 33, W25).

Consequence: within any grammar in which each clause lies in a bounded union of bounded-degree curves (bounded degree, bounded K, constant parameters), a YES family is impossible for char > p0. Within such grammars, a YES witness family must have description complexity that grows with p; that is the W30-yes-recursive regime, and it is where the random/log p behaviour sits (K ≈ log p curves). This settles TRIED_LOG open item 22 only for clauses that contain a sparse ring atom. Order-sparse atoms (bands |rep(y) − rep(f(x))| < K, Bohr sets) and mixed ring+order sets with no sparse ring atom are **outside** this result (item 22, W2-nondef, W3-bohr, the BARRIERS skew-product band row).

The numerical search therefore tests something weaker but still useful: whether a short formula gives a better starting point than randomness at moderate p (≤ 500). That is the only way the lens could feed the YES side, as seeds for lsinv-type searches.

## 3. Results (numbers)

### 3.1 Score distribution

Over 16 379 formulas, fitness (sum of repaired caps at p = 31, 53, 79, 101):

| class | n | best | 1 % | 10 % | median |
|---|---|---|---|---|---|
| with order atoms | 10 929 | 33 | 33 | 34 | 58 |
| ring-definable only | 5 450 | 34 | 34 | 34 | 59 |

The fitness values are almost the same for the two classes, so the order predicates did not help. For comparison, random sets give a best of 7+8+9+10 = 34 over 3 seeds and a mean of about 37. Greedy from empty gives 8+9+9+10 = 36.

### 3.2 Pure formulas: missed lines against cap (p = 101)

Smallest missed-line fraction among formulas with pure cap ≤ c (size ≥ p):

| c | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|
| min miss fraction | 0.097 | 0.039 | 0.020 | 0.019 | 0 |

An i.i.d. set of matching cap does about as well: for example, K = 2.5 gives cap 9–10 with 8 % missed. Pure blocking appears only at cap ≥ 10. That is worse than greedy from empty (cap 10 at p = 101) and far from the known witnesses (cap 6–7).

### 3.3 Held-out validation of the best formulas

The best formulas are listed below in distinct-signature order (data/analyze.log, data/distinct_top.jsonl). Entries are (q: pure cap, miss fraction, repaired cap).

- **#0** (screen fitness 33). Formula: (rep(xy−x³−y³) ∈ [q/3, q/3+2) & 3 order filters) ∪ (log_g(y−2xy−y²) = 1 & xy non-residue) ∪ (rep(2x²−y²+2x³) ∈ [q/2, q/2+2)); infinity: t < 2, plus the vertical direction.
  - q = 9: 6, 0.033, 6
  - q = 27: 7, 0.038, 7
  - p = 127: 9, 0.049, 10
  - p = 211: 10, 0.059, 11
  - p = 307: 10, 0.063, 12
  - p = 401: 12, 0.059, 13
  - p = 499: 11, 0.062, 13
- **#4** (fitness 33). Formula: log_g(xy² − xy − y) ∈ [0, 2), together with a sparse order clause.
  - q = 9: 5, 0.066, 5
  - q = 27: 8, 0.083, 8
  - p = 127: 9, 0.064, 10
  - p = 211: 9, 0.067, 11
  - p = 499: 9, 0.067, 13
- **#6** (fitness 34; the shortest formula). Formula: S = {1 − y² − 2xy² ∈ {g², g³, g⁴}} ∪ {(1:0:0), (0:1:0)}, i.e. three curves y²(1+2x) = 1 − c.
  - q = 9: 5, **0**, 5
  - q = 27: 7, **0**, 7
  - p = 127: 9, 0.018, 10
  - p = 211: 9, 0.041, 11
  - p = 307: 9, 0.045, 12
  - p = 401: 7, 0.047, 13
  - p = 499: 9, 0.036, 13

Random baseline (best / mean repaired cap over 5 seeds, best K):

| p | best | mean |
|---|---|---|
| 127 | 10 | 10.4 |
| 151 | 11 | 11.0 |
| 181 | 11 | 11.0 |
| 211 | 11 | 11.8 |

Greedy from empty: 10, 10, 11, 12 at p = 127, 151, 181, 211.

Witnesses (all verified OK by compute/lsinv/verify_lines.py; wit_6_p127 also by src/verify.py):

| witness | |S| | cap |
|---|---|---|
| data/wit_0_p127 | 622 | 10 |
| data/wit_0_p211 | 1 138 | 11 |
| data/wit_0_p499 | 3 045 | 13 |
| data/wit_4_p127 | 618 | 10 |
| data/wit_4_p211 | 1 147 | 11 |
| data/wit_4_p499 | 3 093 | 13 |
| data/wit_6_p127 | 531 | 10 |
| data/wit_6_p211 | 1 117 | 11 |
| data/wit_6_p499 | 3 010 | 13 |

These are blocking sets, but their caps are well above the known witnesses: 10 vs 7 at p = 127, 11 vs 8 at p = 211. No record.

### 3.4 Reading the data

1. **No formula beats the log p trend.**
   - The best repaired caps are 10–11 at p = 127..211 and 13 at p = 499. They track i.i.d. random sets under the same repair: the formula is better by at most 0.4 on average and equal to the best random seed. The selection over 16 k formulas on the screen primes does not carry over to the held-out primes beyond that margin.
   - Pure caps of the best formulas sit at 9–12 at 499 ≈ 1.5–1.9·ln p, with a missed fraction that does not tend to 0.
2. **The missed fraction stabilises at 4–7 % for the top formulas #0 and #4.** It does not decay with p. Reading this as the AGY δ seen numerically is a **heuristic interpretation**; the independence product of single-curve rates explains the numbers equally well. For #6 the missed fraction goes 0.018 → 0.047 (p = 127..401), matching the independence product ≈ 0.33³ ≈ 0.036 of three single-curve skew rates of about 1/3.
3. **Characteristic check (q = 3^r).** Formula #6 is a pure blocking set with caps 5, 7, 7, 7 and 0 missed lines at q = 9, 27, 81, 243 (checked for r ≤ 5; q = 81, 243 computed in review.md). At every prime tested (29..499) it misses 2–6 % of lines (p = 31: 4 %). The cause is characteristic 3: each single curve misses about 1/3 of the lines in both regimes, but in characteristic 3 the three skew-line sets are disjoint, not independent (at q = 243 the prime-level rate would predict about 2 000 missed lines; 0 occur). This is consistent with AGY (whose hypothesis is char > p0), it is a known kind of phenomenon (bounded-cap families in char 3, Bruen–Fisher; c(PG(2,3^r)) = 4), and it gives no prime-using NO step. Known optima are c(PG(2,9)) = c(PG(2,27)) = 4, and nothing in the grammar reaches 4 there. As data, this bears on the W1-A01-defin untried variant ("are fixed-characteristic examples uniformly definable?"): a uniformly definable cap-7 family in char 3 is observed for r = 2..5, not proved for all r.
4. **YES vs NO.** The score distribution is unimodal around the random level and has no outlier. A short uniform description buys nothing at moderate p. This is weak evidence (heuristic), in line with W22/W25/W26/W30. A bounded-cap family, if it exists for large characteristic, is not definable in (F_p, +, ·) with order filters by a formula whose clauses lie in a bounded union of bounded-degree curves (Lemma D and Proposition O, solid modulo W1-A01-defin). Order-sparse (band / Bohr) atoms are outside this result.

## 4. Labels

| statement | label |
|---|---|
| Lemma D (order-free grammar ⊂ ring-definable, hence AGY/W1-A01-defin applies) | solid modulo the cited theorem |
| Proposition O (order filters do not escape AGY, by containment in the sparse atoms) | solid modulo W1-A01-defin (uniform in parameters) |
| Formula #6 blocks at q = 3^r, r = 2..5, cap ≤ 7 (characteristic-3 effect) | data |
| No formula beats random or the log p trend at p ≤ 499 | data, 16 379 formulas, one grammar |
| Missed fraction ≈ 0.04–0.07 stable for #0 and #4 (#6: 0.018 → 0.047) | data; "= AGY δ" is a heuristic interpretation |

Novelty: none claimed for the method. Proposition O is a corollary of AGY / BARRIERS row 33. Searching program or formula space for extremal constructions is prior art (FunSearch: Romera-Paredes et al., Nature 2024, which treats cap sets). Lemma D is a direct corollary of the W1-A01-defin entry. New here are the data (scores at the random level, formula #6 in characteristic 3).

## 5. Files

- scripts/engine.py: field tables (prime and 3^r), grammar, loads, greedy repair.
- scripts/search.py: GA.
- scripts/randbase.py: random baseline.
- scripts/validate.py, scripts/analyze.py: held-out validation and statistics.
- data/: GA logs and all evaluated formulas (ga_s1{1,2,3}.jsonl), baselines, validation, and 9 verified witnesses.

Reproduce: `cd scripts; python3 search.py 11 120 60 ../data/ga_s11.jsonl` (repeat with seeds 12 and 13), then `python3 analyze.py ../data ../data/ga_s1*.jsonl`.

ROUTE TO PROOF: no. Short uniform formulas of this grammar are contained in definable sets of bounded complexity (Lemma D; order filters by the containment argument of Proposition O), and AGY then forces ≥ δq² missed lines for char > p0. The data agree: a stable 4–7 % missed fraction for #0 and #4, and repaired caps at the random level. Formula #6 blocks at q = 3^r (r = 2..5), a characteristic-3 effect. The lens gives neither a YES family nor a prime-using NO step; band/Bohr atoms remain open (item 22).

## TRIED_LOG entry draft

### W32-program-search — Uniform formula (program) search across primes (YES side)
- **Idea:** search short formulas that define S ⊂ PG(2,q) uniformly in q. The grammar: degree ≤ 3 polynomials; sparse atoms are integer-rep intervals, discrete-log intervals and small squares; filters are power-residue classes, rep(P) < aq/b and rep(P) < rep(Q). Score at p = 31..101 by the greedy-repaired cap; validate at 127..499 and at q = 9, 27.
- **Outcome:**
  - 16 379 formulas evaluated. Best screen fitness 33 against 34 for random; formulas with order atoms gave the same fitness as order-free ones.
  - Held-out repaired caps are 10, 11, 13 at p = 127, 211, 499. That equals random plus the same repair (10–12) and is well above the known 7–8.
  - Pure top formulas #0 and #4 miss a stable 4–7 % of lines up to p = 499 ("= AGY δ" is a heuristic reading); #6 goes 0.018 → 0.047, matching the independence product ≈ 0.33³.
  - Formula #6 is a pure blocking set with caps 5, 7, 7, 7 at q = 9, 27, 81, 243 (0 missed lines; r ≤ 5) and misses 2–6 % at every prime 29..499: a characteristic-3 effect (single-curve skew sets disjoint), consistent with AGY (char > p0) and Bruen–Fisher-type char-3 families, not a prime-using NO step.
  - Lemma D (solid modulo W1-A01-defin): every order-free formula of bounded size is ring-definable, so AGY applies. Proposition O (solid modulo W1-A01-defin, by the review's containment argument): order filters do not escape this, since every clause lies in its sparse atom set. Corollary of AGY / BARRIERS row 33.
  - Scope: covers grammars whose clauses lie in a bounded union of bounded-degree curves; settles open item 22 only for clauses with a sparse ring atom; band/Bohr order-sparse atoms are not covered.
  - Reviewed (review.md), required edits applied. ROUTE TO PROOF: no.
  - Nine verified blocking witnesses with cap 10, 11, 13 (no records).
- **Why it stopped:** finished; no formula beats the log p trend, and grammars whose clauses lie on boundedly many bounded-degree curves are covered by AGY (containment).
- **Untried variants:**
  - Grammars whose size grows with p (degree or K ≈ log p): this is the W30-yes-recursive regime.
  - Formula sets as seeds for lsinv instead of greedy repair.
  - Order-sparse atoms (bands |rep(y) − rep(f(x))| < K, Bohr sets) and mixed ring+order clauses with no sparse ring atom (open item 22).
  - Whether formula #6 blocks with bounded cap at all q = 3^r (observed r = 2..5).
- **Files:** notes/research/2026-12-12_wave32_program_search/
