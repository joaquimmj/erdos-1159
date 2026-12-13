# Wave 50 — heavy-pencil census (W50-heavy-pencil-census)

Status: research memo, reviewed (review.md); GO as data, NO-GO as a route: H50 refuted literally at C ≥ 6 (m_4 = 0 at p = 23, 41), at C = 5 only by the pre-registered operational rule (min m_4 = 1); large m_4 is a size effect at the random-control level; Lemma F is the C-general form of the standard per-point identities (paper `lem:std`), not new. Review edits E1–E10 applied. Wave 50 was stopped during deepen (STATUS_STOPPED.md); this lead had no deepen stage.

## 0. Pre-registration (written before any census number was computed)

Notation. S is a (1..C)-set of PG(2,q): every line meets S in between 1 and C points. For a point V let
n_L be the load of a line L through V and

  h_t(V) = #{L ∋ V : n_L ≥ t},   h(V) = h_4(V),   h'(V) = h_{C−1}(V),
  m_t(S) = min_V h_t(V)  (minimum over all q²+q+1 points, also split into V ∈ S and V ∉ S).

Hypothesis H50 (the candidate separation). For each C ∈ {5,6,7,8} there is c(C) > 0 such that every
(1..C)-set in PG(2,p), p prime, has m_4(S) ≥ c(C)·p, while char-3 YES sets (q = 3^r) have a point
with h_4(V) = O(1).

Operational test, fixed in advance:

* H50 is REFUTED at C if some verified (1..C)-set at a prime p ≥ 23 has m_4(S) ≤ 3 (the O(1) level), or if
  the census minimum of m_4(S)/(p+1) over the C-witnesses tends to 0 along the data (decreasing on the
  three largest primes available, with the smallest value < 0.05).
* H50 is SUPPORTED AS DATA (not proved) at C if every verified prime witness at that C has
  m_4(S)/(p+1) ≥ 0.10 AND the witnesses are separated from random controls: their m_4 exceeds the
  95th percentile of both controls of the same (p, |S|) (R1: uniform random |S|-set; R2: uniform random
  set completed greedily to a blocking set of the same size), for at least 80% of the witnesses.
  Otherwise ("heavy pencils at the random level") it is recorded as NO SIGNAL.
* The YES side is checked on char-3 two-graph cap-4 sets at q = 9, 27, 81 and on the p+1-cap two-graph sets at
  q = 25 (C = 6), 49 (C = 8): it holds if each has a point with h_4(V) ≤ 3.

Declared prior knowledge at registration time: the W47 light-pencil memo reports (1..6)-sets at
q = 9..27 and p = 31, 37, 41 with a point V ∉ S whose lines all have load ≤ 3 except at most one, i.e.
h_4(V) ≤ 1. If those witnesses verify, H50 is refuted at C = 6 for p ≤ 41 before any new computation; the
census is still run to see whether search-found witnesses (not built around a light pencil) show a
p-proportional floor, which would leave the weaker "generic" form alive.

Verification rule: every number used in a verdict is computed by two checkers sharing field tables
(line-incidence enumeration vs projection from V, with different point normalisations), plus an independent brute
force at q ≤ 9; the review rechecked the quoted rows with fully independent code.

---

## 1. Short answer

H50 is refuted *literally* at C = 6, 7, 8 (verified witnesses with m_4 = 0 at p = 23, 41). At C = 5 it is refuted only
by the pre-registered operational rule (m_4 ≤ 3 at p ≥ 23; the smallest m_4 is 1); the literal and asymptotic forms at
C = 5 are untouched. The asymptotic form is untestable at every C. There are verified prime (1..C)-sets with a point V
such that h_4(V) ≤ 3:

| C | primes p ≥ 23 with m_4(S) ≤ 3 | smallest m_4 | example (repo file) |
|---|---|---|---|
| 5 | 23, 37 | 1 (p = 23, \|S\| = 53) | W16 `rawg/g_p23_nsf-4_0_4.txt`; p = 37: the 77-point set (W32 / W4), m_4 = 3 |
| 6 | 23, 29, 31, 37, 41 | **0** (p = 23 \|S\| = 50, 52, 72; p = 41 \|S\| = 122) | W47 `ms_41_20_3.txt` (cubic light pencil), W3 `p23_C6_s50.txt` |
| 7 | 29, 31, 41, 43, 59 | 1 (p = 31, 41: icosahedral sets) | W3 `icosa_p59_C7.txt` has m_4 = 3 at p = 59 |
| 8 | 31, 43, 53 | 1 (p = 31 Hesse set, \|S\| = 57; p = 43 octahedral, \|S\| = 81) | W47 `wit_p53_C8_octa_s105.txt` has m_4 = 3 |

A (1..C)-set is also a (1..C′)-set for C′ ≥ C, so the C = 5, 6 examples refute H50 at all larger C too.
On the YES side every prime-power two-graph set (q = 9, 25, 27, 49, 81) has a point with h_3 = h_4 = 0: every line
of the vertical pencil has load ≤ 2 (q − 1 lines of load 2, and x = 0 and ℓ∞ of load 1).

Where m_4 is large, the reason is size, not the prime. Over all 214 prime witnesses, m_4/(p+1) correlates
0.95 with |S|/(p+1) and 0.94 with the median of the uniform-random control R1 of the same size. The mean
excess over R1 is +0.037(p+1), with SD 0.053(p+1). The p = 59 set ("h ≥ 16 everywhere") is at the random level:
m_4 = 16 against an R1 median of 13. Every large-p witness (p ≥ 101; all are at |S| ≥ 3.0(p+1)) is at the random level:
p = 461, m_4 = 218 against R1 = 202; p = 571, m_4 = 274 against R1 = 266. The trivial floor of Lemma F explains a third of
this. There is no clean separation, so no candidate structure statement for a NO proof comes out of this lens.
ROUTE TO PROOF: no.

## 2. Elementary lemmas (all solid, characteristic-free, any projective plane of order q)

**Lemma Σ (pencil-sum identity; the per-point equation of paper `lem:std` / Sec. 2, stated for general C; renamed to
avoid a clash with the paper's `lem:P`).** For every set S, |S| = s, and every point V: Σ_{L∋V} n_L = s + q·[V ∈ S].
*Proof.* Each point of S ∖ {V} lies on exactly one line through V. If V ∈ S, V is counted q+1 times instead of once. ∎

**Lemma F (heavy-line floor and ceiling).** Let S be a (1..C)-set with C ≥ 4. Then for every V

  ⌈(s + q[V∈S] − 3(q+1)) / (C−3)⌉ ≤ h_4(V) ≤ ⌊(s + q[V∈S] − (q+1)) / 3⌋.

*Proof.* Split the q+1 lines through V into h = h_4(V) lines with load in [4, C] and q+1−h lines with load in [1, 3].
By Lemma Σ, s + q[V∈S] ≤ Ch + 3(q+1−h) and s + q[V∈S] ≥ 4h + (q+1−h) (the upper bound uses the blocking
property n_L ≥ 1). ∎ (Lemma F is the C-general form of the standard per-point moment identities, not a new tool.)

Consequences. (i) If s ≥ (3+ε)(q+1), every point has h_4 ≥ ε(q+1)/(C−3), in every plane and every characteristic.
In the C = 7, 8 window centres (≈ 3.5q, 4q) this floor is linear in q, so a linear floor there carries no
arithmetic information. (ii) If s ≤ 3(q+1), the floor is 0 for V ∉ S, and for V ∈ S it is positive only when s > 2q+3.

**Lemma G (shape).** For V ∉ S, h_t(V) ≤ k if and only if S minus the union of k suitable lines through V is covered by t−1
partial graphs over the pencil at V (one point per remaining pencil line per graph). Thus h_3(V) = O(1) is
"two-graph plus O(1) lines" and h_4(V) = O(1) is "three-graph plus O(1) lines". (This is W47 Lemma 0 with k exceptional lines.)
So H50 restricted to large p says exactly: no near-three-graph bounded-cap sets at large primes. That is a
consequence of NO, which itself implies the bounded-cap two-graph exclusion (W34-c3 / c_B(p) → ∞), so it is as hard as
that open question.

**Lemma M (monotonicity).** A counterexample to H50 at C is one at every C′ ≥ C. ∎

## 3. Computation

Scripts (one core, nice 19, about 45 CPU-minutes in total):

* `pg.py`: GF(q) tables (prime and prime-power), PG(2,q), and two checkers sharing these field tables.
  **A**: loads of all lines (float matmul mod p, or table dot products), then h_t(V) by enumerating the points of every
  line of load ≥ 3, with points normalised first-nonzero = 1. **B**: projection from every V (cross products V × s, line
  normalisation last-nonzero = 1, multiplicities by sorting, plus [V ∈ S]). B also re-checks blocking (Σ_{V∈S} Σ_{L∋V}
  1/n_L = N) and the maximum load. `test_small.py`: A = B = pure-Python brute force on random sets at q = 4, 5, 7, 8, 9.
* `collect.py`: scans every `.txt` in the repo for coordinate triples, infers p from the file name or header, recomputes
  loads, and keeps only genuine (1..C)-sets (min load ≥ 1), deduplicated by the sorted index list. Result: 682
  distinct sets with 11 ≤ p ≤ 600, of which **214 have p ≥ 23 and max load C ∈ {5,…,8}** (manifest in
  `out/manifest_p23_C5-8.json`, with per-(p, C) counts in §4). They include the W47 light-pencil, lower-edge and p = 59 sets, the
  W23/W25 cap-8 sets up to p = 461, and the cap-8 set at p = 571.
* `census.py`: for each set, h_3..h_9 at all points (A and B), and the controls. **R1** is a uniform random set of the same size.
  **R2** is a uniform random set completed to a blocking set by adding uniform points on uniform uncovered lines, with the start size
  tuned so the final size is within 2% of |S|. Repetitions: 10 for p ≤ 100, 3 for p ≤ 191, 1 above. R2 was skipped for p ≥ 250
  (cost; recorded as −1). All loads stated for controls are from A only; A = B was checked on all 214 witnesses and on
  the 5 YES sets.
* `yes_sets.py`, `yes_census.py`: two-graph sets {(x, x^p)} ∪ {(x, ν x^p)} in PG(2, p^r). The first ν that blocks
  gives q = 9 (ν = 3, |S| = 18, cap 4), 27 (ν = 2, 54, cap 4), 81 (ν = 3, 162, cap 4), 25 (ν = 2, 50, cap 6) and 49 (ν = 2, 98, cap 8).
  The two graphs share (0,0), giving 2q − 1 affine points; the ideal point (0:1:0) is added to block ℓ∞, so |S| = 2q.
* `lp_sat.py`: a CNF for "a (1..5)-set with all lines through V ∉ S of load ≤ 3". At p = 23 CaDiCaL hit the 110 s limit
  (UNKNOWN); p = 29 was aborted. This is no evidence either way.

**Checker agreement: A = B on all 214 prime witnesses and all 5 YES sets (every h_t, t = 3..9, at every point).**

## 4. Results

Per C (prime witnesses, p ≥ 23; from `analyse.py`):

| C | n | p range | #(m_4 ≤ 3) | min m_4/(p+1) | median m_4/(p+1) | m_4 > max R1 | median over sets of m_4 / max(1, R1 median) |
|---|---|---|---|---|---|---|---|
| 5 | 53 | 23–43 | 13 | 0.042 | 0.167 | 47/53 | 2.00 (small-number artefact: R1 ≈ 0–3) |
| 6 | 90 | 23–79 | 30 | 0.000 | 0.158 | 34/90 | 1.19 |
| 7 | 26 | 29–197 | 5 | 0.024 | 0.305 | 11/26 | 1.02 |
| 8 | 45 | 31–571 | 4 | 0.023 | 0.472 | 25/45 | 1.01 |

(Another p = 41, |S| = 122 set, W3 `p41_C6_s122.txt`, which is not the light pencil, has m_4 = 9.)

R2 (random blocking) is never beaten at C = 5 and C = 7. It is beaten 3/90 times at C = 6 and in 0 of the 21 C = 8 cases where R2 was run.
The rest of that column's count comes from p ≥ 250, where R2 was not run.

By size class (all C):

| \|S\|/(p+1) | n | m_4/(p+1) range | mean R1-median/(p+1) |
|---|---|---|---|
| < 2.5 | 55 | 0.000 – 0.289 | 0.049 |
| 2.5 – 3.0 | 84 | 0.000 – 0.312 | 0.135 |
| 3.0 – 3.5 | 27 | 0.000 – 0.412 | 0.284 |
| ≥ 3.5 | 48 | 0.352 – 0.575 | 0.457 |

Selected rows (m_4; then V ∈ S minimum; Lemma F floors out/in; R1; R2):

| p | C | \|S\| | m_4 | m_4 (V∈S) | m_3 | m_{C−1} | floors | R1 | R2 |
|---|---|---|---|---|---|---|---|---|---|
| 41 | 6 | 122 (light pencil) | 0 | 20 | 17 | 0 | 0/13 | 8 | 14 |
| 31 | 8 | 57 (Hesse) | 1 | 4 | 4 | 0 | 0/0 | 0 | 9 |
| 59 | 6 | 175 | 16 | 30 | 24 | 8 | 0/18 | 13 | 27 |
| 79 | 6 | 301 | 46 | 67 | 49 | 28 | 21/47 | 32 | 40 |
| 211 | 8 | 777 | 89 | 126 | 136 | 11 | 29/71 | 89 | 145 |
| 461 | 8 | 1713 | 218 | 334 | 290 | 26 | 66/158 | 202 | — |
| 571 | 8 | 2163 | 274 | 412 | 388 | 42 | 90/204 | 266 | — |

YES side (`out/yes_table.tsv`): q = 9, 25, 27, 49, 81 all have m_3 = m_4 = m_{C−1} = 0 (at V∞ = (0:0:1) in the pg.py
encoding, the vertical direction). Their mean h_4 is 1.8, 2.4, 7.7, 2.3, 25.7. The R1 controls of the same size have m_4 = 0–4.
These sets sit at |S| = 2q, the lower edge, where random sets also have m_4 = O(1) at these q.

Full table: `out/census_table.tsv` (one row per witness, with source path).

## 5. Interpretation

1. **The YES-side half of the separation holds but is uninformative.** A two-graph set has h_3(V∞) = 0 by construction
   (Lemma G). It also sits at |S| ≈ 2q, where Lemma F forces nothing and random sets of the same size have m_4 = O(1)
   for q ≤ 81.
2. **The prime-side half fails at every C tested.** Small prime witnesses at |S| ≈ 1.8p–2.5p (the W3 sporadic
   icosahedral/octahedral/Hesse sets, the W16 cap-5 data, the W47 lower-edge sets) and the W47 light pencils have points with
   h_4 ≤ 3, up to p = 59 (C = 7) and p = 53 (C = 8). For the light pencils at p = 41 (C = 6) the value is 0.
   Several of these sets are also near-two-graph. The p = 31 Hesse set and the p = 23 C = 6 sets have m_3 = 3–4, i.e. a point whose pencil has
   only 3–4 lines of load ≥ 3.
3. **What looks like a prime floor is a size effect.** All witnesses at p ≥ 101 come from invariant searches at
   |S| ≥ 3.0(p+1). There m_4 is fixed to within about ±10% by |S| (R1 level), and partly forced by Lemma F (at p = 571 the floor is 90, against
   a measured 274 and R1 266). The p = 59 observation (h ≥ 16 everywhere) is the same phenomenon. That set is at 2.97p, and its
   V ∈ S value 30 is above the Lemma F floor of 18, but its outside value 16 is at the R1 level (13).
4. **The asymptotic form cannot be tested with existing data.** For p ≥ 71 the only witnesses at |S| ≲ 2.5p are
   W47's (71, 7, 147), which has m_4 = 5 against R1 = 4, and (97, 7, 237) (`sweep_p41_151/witnesses/p97_K7.txt`),
   m_4 = 14 against R1 = 12; both at the size-effect level. (The file `wit_p71_C8_icosa_s147.txt` holds a C = 7 set.) A random-like set of size 2p would itself have m_4 ≈ (P(Poi(2) ≥ 4) − o(1))·p
   ≈ 0.14p for large p (heuristic). So "every prime witness is random-like" already *implies* a linear m_4 floor. H50
   in its asymptotic reading is therefore the standing barrier statement "prime witnesses must look random" (no near-three-graph
   shape), restricted to one pencil. That is a consequence of NO (weaker than NO, but still implying the two-graph exclusion), not a tool for it. The W47 first-moment heuristic (a light pencil
   costs only ≈ 1.45q nats) predicts that such near-three-graph sets exist as long as unrestricted sets do (heuristic).

## 6. Labels

* SOLID: Lemmas Σ, F, G, M (elementary, standard). All census numbers: two checkers sharing field tables (A, B) agree
  on every witness, both match an independent brute force (q ≤ 9), and the review's fully independent code confirms
  the quoted rows. Verified witnesses with m_4 ≤ 3 at p = 23, 29, 31, 37, 41, 43, 53, 59
  (C = 5..8), and m_4 = 0 at p = 23, 41 (C = 6). YES two-graph sets at q = 9, 25, 27, 49, 81 have m_3 = 0.
* HEURISTIC: "size effect" reading (correlations 0.95 / 0.94; the R1 control is a non-blocking null, and R2 has unbounded loads,
  so neither is the conditional (1..C) null). The Poisson estimate 0.14p at |S| = 2p.
* REFUTED: H50 literally at C = 6, 7, 8; at C = 5 only by the operational rule; the asymptotic form untested. Also "the p = 59 heavy-pencil property indicates a prime-dependent floor" (it is at
  R1 level).
* NO EVIDENCE: the C = 5 light-pencil SAT at p = 23 (timeout).
* Novelty: the census numbers were not found in the repo or the literature read (several m_4 values were already
  known from W47). Lemma Σ is the paper's standard equation, Lemma F its C-general consequence, Lemma G is W47 Lemma 0
  with k exceptional lines.

## 6b. Hygiene

During this lead a `pkill -f cadical` was run. CaDiCaL processes of a concurrent job (waves 48/51 LRAT cube runs) may
have been killed; the owner of those runs should re-check them. Compute: about 45 CPU-minutes (the lead's summary said
47).

## 7. Reproduction

`scripts/run_all.sh` (writes large intermediates to `scripts/work/`, which should stay out of version control). The test
`python3 scripts/test_small.py` checks A = B = brute force. Pass `analyse.py` the JSONL outputs to regenerate the §4 tables.

## 8. TRIED_LOG entry draft

### W50-heavy-pencil-census — Heavy-pencil census: min_V h_4(V) on all repo (1..C)-sets, C = 5..8, p = 23..571, vs char-3/prime-power two-graph YES sets
- **Wave / dir:** wave 50, `2026-12-13_wave50_heavy_pencil_census/` (memo.md; scripts/pg.py, collect.py, census.py, yes_sets.py, yes_census.py, analyse.py, lp_sat.py, test_small.py, run_all.sh; out/census_table.tsv, yes_table.tsv, manifest_p23_C5-8.json)
- **Direction:** NO (structure statement "every point sees ≥ c(C)p lines of load ≥ 4 at primes"); pre-registered hypothesis H50 with a fixed refutation and support rule.
- **Method & exact parameters:** repository scan → 214 distinct verified (1..C)-sets, p = 23..571, C = 5..8. h_t(V) at all points by two checkers sharing field tables (line enumeration vs projection from V; they agree on all sets). Controls: R1 uniform same-size sets and R2 random-greedy blocking sets (10/3/1 reps; R2 skipped at p ≥ 250). YES side: two-graph sets at q = 9, 27, 81 (cap 4), 25 (cap 6), 49 (cap 8). CaDiCaL 110 s on the C = 5 light-pencil CNF at p = 23 (timeout).
- **Outcome:** H50 REFUTED literally at C = 6, 7, 8 (m_4 = 0 at p = 23, 41); at C = 5 only by the operational rule (min m_4 = 1); asymptotic form untestable. Prime witnesses with m_4 ≤ 3 at p = 23, 37 (C = 5), 23–41 (C = 6, m_4 = 0 at p = 23 and 41), 29–59 (C = 7), 31, 43, 53 (C = 8). YES sets have m_3 = m_4 = 0 at V∞ (a repeat of the known two-graph shapes, W38/W47). Large m_4 is a size effect: corr(m_4/p, |S|/p) = 0.95, and m_4 sits at the R1 level for all p ≥ 101 (p = 461: 218 vs 202; p = 571: 274 vs 266). The p = 59 "h ≥ 16" is the same (16 vs R1 13). SOLID (standard, C-general form of paper `lem:std`) Lemma F: h_4(V) ≥ ⌈(s + q[V∈S] − 3(q+1))/(C−3)⌉ in any plane, so linear floors at |S| > 3q are characteristic-free. Lemma G: h_4(V) = O(1) ⇔ three-graph + O(1) lines, so the asymptotic H50 is a consequence of NO that still implies the two-graph exclusion (W34-c3), not a tool. Cross-references: W38-pencil-uniform-c4, W43-pencil-variance-ladder, W47-light-pencil-C6 (the C = 6 refutation was already implied by W47's light-pencil sets). Hygiene: a `pkill -f cadical` may have killed CaDiCaL runs of a concurrent job. ROUTE TO PROOF: no.
- **Why it stopped:** the separation fails on existing data at both ends. Small primes have points with h_4 = 0..3, and the large-p data are all at |S| ≥ 3.0(p+1), where size alone fixes m_4.
- **Untried variants:** light-pencil / near-two-graph (m_3 ≤ 4) SAT at p = 43..71 with the icosahedral/octahedral groups of W3/W47; the same census conditioned on |S| ≤ 2.3p once lower-edge witnesses exist past p = 71; a (1..C)-conditioned null (e.g. MCMC over (1..C)-sets at p ≤ 31) in place of R1/R2.
