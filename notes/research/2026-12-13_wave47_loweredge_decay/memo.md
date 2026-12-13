# W47-loweredge-decay: does the lower edge |S| ≈ 2p die out where the first moment says?

Status: research memo, reviewed (review.md); data entry only, no route — "model beaten at p = 71" FALSE (W42 hypergeometric model: log10 E = +0.2 / +2.2, the set sits at the model's last prime), part (a) superseded by BBW 2003, excesses are restricted-search upper bounds.

Direction: NO-side test (falsifier for the wave-42 heuristic) plus data. Review edits R1–R8 are applied below.
Labels: **solid** = proved here or machine-checked as stated; **heuristic**; **refuted**; **data**; **cited**.
Novelty: "not found in the repo / literature read", never more.

Compute: one core, nice 19, about 49 CPU-minutes in total (group-invariant scan about 20 min, exact-minimum SAT
7.5 min, char-3 calibration about 12 min, the rest under 2 min). Scripts in `scripts/`, outputs and witnesses in `data/`.

## 0. Summary

Question (from W42-loweredge-2p, untried variant): the independent-lines first moment predicts that
(1..C)-sets of size ≤ 2p+K stop existing near p ≈ 53–73. Do structured (group-invariant) sets follow this curve?

| # | Statement | Label |
|---|---|---|
| 1 | An A5-invariant (icosahedral) (1..7)-set of size **147 = 2p+5 at p = 71**. Under the W42 (hypergeometric) model it lies exactly at the last prime with E ≥ 1 (log10 E(71, C, 147) = +0.2 for C = 7 and +2.2 for C = 8). It exceeds only the binomial surrogate used in a draft (−4.7 and −2.5). **No falsification of the W42 heuristic** (review R1; the draft headline "curve beaten at (7, 5), (8, 5)" is FALSE). Checked by two independent load counters (`data/verify_witnesses.txt`) and the reviewer's checker. Smallest A5-invariant size at C = 7 and at C = 8 (UNSAT at 146): solver UNSAT (CaDiCaL; reproduced with kissat in review), uncertified | solid (witness); group-minimality uncertified |
| 2 | Lower-edge witnesses not found in the repo (S4 = monomial group of order 24): **(43, 8, 81 = 2p−5)** and (43, 7, 89 = 2p+3), each the smallest S4-invariant size by solver UNSAT (CaDiCaL; reproduced with kissat in review), uncertified; **(53, 8, 105 = 2p−1)** (not shown minimal). These lie above the binomial surrogate's s* (s*(43, 8) = 79, s*(53, 8) = 102), so they are consistent with the model | solid (witnesses); minimality uncertified |
| 3 | Largest p with a known witness at \|S\| ≤ 2p+K (repo + this run), against the W42 hypergeometric model's last prime with E ≥ 1: table §3.2. For C = 5, 6 and for K ∈ {−7, 0} the witnesses stop before the model curve; (7, +5) and (8, +5) tie with the model at p = 71. **No entry exceeds the model curve** | data |
| 4 | The same first moment restricted to G-invariant sets (exact orbit counts, independent Bernoulli(s/N) inclusions) gives log10 E_A5 ≈ −5.9, −7.8, −12.0 at the existing A5 witnesses (29, 6, 51), (41, 7, 75), (71, 7, 147), and E_A5 < 1 for every s ≤ 3p at these p; log10 E_S4(43, 8, 81) = −7.0 (values corrected in review R4). All these witnesses use the short (non-regular) orbits | computation of a heuristic model (solid as arithmetic); heuristic reading |
| 5 | Excess (smallest G-invariant size found, all decided groups) − 2p at C = 8: −7 (29), −5 (31, Hesse), −7 (41), −5 (43), +11 (47), ≤ −1 (53), +17 (59), +7 (61), +31 (67), **+5 (71)**, +19 (73), +27 (79), ≤ +47 (89), +43 (97), ≤ +101 (101). These are **upper bounds** on m(p, C) − 2p from a restricted symmetric search; a non-monotone sequence of upper bounds is no evidence either way about a 2p + f(p) law for the true minimum (review R6) | data (upper bounds) |
| 6 | (a) **Superseded by the BBW 2003 classification** (Blokhuis–Brouwer–Wilbrink, all minimal blocking sets of size 3(p+1)/2 in PG(2,p), p < 41; cited in PRIOR_ART.md): the only non-Rédei examples are at p = 7 and 13, and a Rédei-type set of size 3(p+1)/2 has a (p+3)/2-secant (11 at p = 19, 10 at p = 17), which exceeds C ≤ 6. Hence **m(19,6) = 31** (attained by I31), m(19,5) ∈ [31, 33], m(17,6) ∈ [28, 31], m(17,5) ∈ [28, 33] (review R3). The 30-point SAT runs (UNKNOWN after 150 s per case) are superseded | cited (BBW 2003 / Blokhuis 2002, computer classification) + witnesses |
| 7 | Char-3 calibration: q = 9: m(9, C) = 13 for C = 4..8 (Baer subplane, loads {1, 4}; Bruen's bound q+√q+1 = 13, cited), far below 2q. q = 27: Frobenius-invariant search found a set of 63 at C = 7, hence the best C = 8 value found is ≤ 63 (the draft's "69 at C = 8" is inconsistent, review R5); nothing decided at ≤ 2q+5 (time-outs). No q = 27 witness was saved | solid (q = 9); data, unverified (q = 27) |

**ROUTE TO PROOF: no.** Structured sets reach 2p+5 at p = 71, which is exactly the W42 hypergeometric model's last
prime with E ≥ 1 at that size; this neither falsifies nor confirms the heuristic. The symmetric first moment (a crude
heuristic model) is below 1 by 10^6–10^12 at every symmetric witness. The excess data are upper bounds from a
restricted search and give no evidence either way on a 2p + f(p) law.

## 1. Setting and the heuristic under test

S ⊂ PG(2,p), p prime, is a (1..C)-set if every line meets S in 1..C points. W42 refuted the finite lower-edge lemma
(witnesses at 2p−7 for p = 19, 29, 41) and recorded the heuristic: with log E = log binom(N, s) + N log P(1 ≤ X ≤ C),
E crosses 1 at s = 2p+K only near p ≈ 53–73.

Here (`scripts/gmoment.py`, `data/gmoment_triv.txt`) X ~ Bin(p+1, s/N) instead of the hypergeometric law. This is a
**binomial surrogate**, not the W42 model. The crossing primes agree with W42 only at K = 0 (s = 2p: last prime 53 for
C = 5, 59 for C = 6, 61 for C = 7, 8); at K = −7 and K = +5 the two models disagree (review R1). Define
s*(p, C) = least s with E ≥ 1 in the surrogate. Values of s* − 2p (C = 7, surrogate): −10 at p ≤ 29, −8 (41), −6 (47), −3 (53), 0 (61), +4 (67),
+6 (71), +12 (79), +19 (89), +29 (101). Remark (solid, trivial): for p ≤ 29, s* < 3(p+1)/2, so the model ignores
Blokhuis's bound; it is not calibrated at the low end either.

Last prime with E ≥ 1 (corrected per review R2: W42 hypergeometric model, reproduced by the reviewer against W42
`data/firstmoment.txt`; the binomial surrogate is kept in brackets for reference only):

| C | K = −7 | K = 0 | K = +5 |
|---|---|---|---|
| 5 | 41 [37] | 53 [53] | 61 [59] |
| 6 | 43 [43] | 59 [59] | 67 [67] |
| 7 | 47 [43] | 61 [61] | 71 [67] |
| 8 | 47 [43] | 61 [61] | 71 [67] |

Hypergeometric log10 E at s = 2p+5 for p = 67 / 71 / 73 (review): C = 7: 14.0 / +0.2 / −7.4; C = 8: 15.8 / +2.2 / −5.3.

## 2. Part (a): exact minima at p = 17, 19

**Superseded (review R3).** By Blokhuis–Brouwer–Wilbrink 2003 / Blokhuis 2002 (cited in PRIOR_ART.md: all minimal
blocking sets of size 3(p+1)/2 in PG(2,p) for p < 41; computer classification), the only non-Rédei examples of that
size are the 12-point set in PG(2,7) and the 21-point set in PG(2,13). A Rédei-type blocking set B has a line with
|B| − p points, i.e. (p+3)/2 points at size 3(p+1)/2: 11 at p = 19 and 10 at p = 17, both > 6. A minimum (1..C)-set is a
minimal blocking set, so size 3(p+1)/2 is impossible for C ≤ 6 at p = 17, 19. Hence **m(19, 6) = 31** (I31),
m(19, 5) ∈ [31, 33], m(17, 6) ∈ [28, 31], m(17, 5) ∈ [28, 33]. The SAT runs below on (19, 6, 30) were unnecessary;
they are kept as a record only.

Encoding (`scripts/exact_min.py`): minimal blocking set with |S| = s exactly, all loads ≤ m, one line of load
exactly m (case split on the maximal load m), symmetry breaking (a max-load line is z = 0 with (1:0:0), (0:1:0),
(1:1:0) in S; then (0,0) ∈ S via the perspectivities with axis z = 0), and the Blokhuis–Brouwer row (cited: every point of
a minimal blocking set B lies on ≥ 2p+1−|B| tangents), encoded with tangent indicators. A minimum-size (1..C)-set is
minimal, so m(p, C) = least s with a SAT case.

Results (`data/exact_min.txt`): (19, 6, s = 30) with m = 4, 5, 6: UNKNOWN after 150 s each (CaDiCaL 3.1.0,
about 70k variables, 360k clauses). No DRAT proof was produced. With the remaining budget I did not run the other
instances; plain SAT at this size was already UNKNOWN in W42.

**Lemma M4 (solid, elementary; a weak form of the cited C = 4 window W1-A03-T1).** Let S have all loads in [1, 4]
in a plane of order n, s = |S|, and D = 4s(n+1) − s(s−1) − 4(n²+n+1) = Σ_L (4−x_L)(x_L−1).
Then exactly D/2 lines have load 2 or 3. If s ≢ 1 (mod 3), every P ∈ S lies on such a line, so s ≤ 3D/2.
*Proof.* Each 2- or 3-line contributes 2 to D, and the others contribute 0. For P ∈ S, Σ_{L∋P}(x_L − 1) = s − 1.
If P is on no 2- or 3-line, this sum is 3·#{4-lines through P}, so 3 divides s − 1. Each 2- or 3-line holds at
most 3 points of S. ∎
It closes (19, s = 30) and (17, s = 27) with max load ≤ 4 (`data/lemma_m4.txt`). The cited window
|2s − 4q − 5| ≤ √(16q+17) closes more: max load ≤ 4 forces s ≥ 32 at p = 19 and s ≥ 28 at p = 17.

Bounds (corrected per review R3; lower bounds from Blokhuis + the BBW 2003 classification, cited):

| (p, C) | lower | upper | upper witness |
|---|---|---|---|
| (17, 5) | 28 | 33 | W16-cap5data |
| (17, 6) | 28 | 31 | W42 `data/ls_p17_C6_s31.txt` |
| (19, 5) | 31 | 33 | W16-cap5data |
| (19, 6) | 31 | 31 | W3-sporadic I31 |

The draft called (19, 6, 30) an open "BBW-type sporadic set" question and said such sets are "known at p = 7, 13".
That misread PRIOR_ART.md: BBW 2003 is a completed classification for p < 41, so there is no open question here.

## 3. Part (b): group-invariant SAT at the lower edge

### 3.1 Method (`scripts/gsat_size.py`, `scripts/scan.py`, `scripts/run_phase2.sh`)
- Variables: one per G-orbit on points. For each line-orbit representative the constraints are: load ≥ 1, and
  weighted load ≤ C (Sinz counter).
- Size: Σ|O_i| x_i ≤ B, with an order encoding of the weighted sum.
- Groups: the repo generators (`compute/sweep/gsweep.py`, `groups3.py`, copied unchanged). These are icosahedral
  A5 (p ≡ ±1 mod 5), octahedral S4 (monomial, all p), Hesse G216 and its subgroups of order 72 (p ≡ 1 mod 3),
  Klein PSL(2,7) (p ≡ 1 mod 7), Singer subgroups with Frobenius (all divisors d > 3 of p²+p+1), torus groups
  (6m², 3m²), conic stabilisers (csd, cnd) and nonsplit tori with Frobenius.
- Per (p, G, C): first probe B = 2p+5. If SAT, descend B := |S| − 1. If UNSAT, restart at B = 3p to measure the
  excess. UNSAT at 3p for cap C implies UNSAT for every smaller cap.
- Phase 1: all groups with ≤ 60 orbits, 6 s per call. Phase 2: groups with ≤ 140 orbits, then S4 at
  p = 47..73 and A5 at p = 79, 89, 101 with 45 s calls. Extra 120 s probes: S4 at p = 59, 61 (C = 8, B = 2p+5).
- Pilot at p = 43: all groups, 8 s per call (`data/gscan_p43_pilot.txt`).
- Not run: groups with more orbits (A4, groups of order ≤ 12, most conic groups; they time out). A time-out
  is not evidence.
- Calibration: icosa (29, 6) min 51, UNSAT at 50; (41, 7, 75) SAT; Hesse (31, 8, 57) SAT; icosa (59, 7) min 135. All
  reproduce W3-sporadic.
- Every SAT model is re-checked by brute force over all lines, and the written witnesses again by the W42
  homogeneous checker (`scripts/verify_homog.py`).

### 3.2 Largest p with a witness at |S| ≤ 2p+K (repo witnesses from W42 §0 + this run)

| C | K = −7 | K = 0 | K = +5 | W42 hypergeometric model (−7 / 0 / +5) |
|---|---|---|---|---|
| 5 | none known for p ≥ 17 | 19 ((19,5,33)) | 37 ((37,5,77)) | 41 / 53 / 61 |
| 6 | 29 ((29,6,51)) | 29 | 29 | 43 / 59 / 67 |
| 7 | 41 ((41,7,75)) | 41 | **71** ((71,7,147), this run) | 47 / 61 / 71 |
| 8 | 41 | **53** ((53,8,105), this run) | **71** | 47 / 61 / 71 |

The bold entries are not found in the repo before this run. The other p = 43, 53 entries ((43,8,81), (43,7,89)) do not move the table. The
search is incomplete: S4 at p ≥ 59 and A5 at p = 101 time out at 2p+5, and only groups with few orbits were
decided. So the table gives lower bounds for "largest p", except that the model column is exact.

Reading:
- **No falsification (review R1).** Under the W42 hypergeometric model the A5 set (71, 7/8, 147) lies exactly at the
  last prime with E ≥ 1 (log10 E = +0.2 and +2.2). It exceeds only the binomial surrogate (−4.7 and −2.5). The draft's
  "refuted as an existence predictor" is withdrawn.
- For C = 5, 6 and for K ≤ 0, nothing reaches the model curve. Consistent with the heuristic, not evidence for it.

### 3.3 The symmetric first moment fails (`scripts/gmoment.py`, `data/gmoment_icosa.txt`)
E_G(s) = A_G(s)·Π_{line orbits} P(1 ≤ Σ m_il X_i ≤ C), where A_G(s) is the exact number of unions of orbits of size s
and X_i ~ Bernoulli(s/N). Values:

| set | log10 E_G |
|---|---|
| A5 (29, 6, 51) | −5.9 |
| A5 (41, 7, 75) | −7.8 |
| A5 (71, 7, 147) | −12.0 |
| S4 (43, 8, 81) | −7.0 |

(Corrected per review R4: the draft's −7.0 for (41, 7, 75) and −7.6 for (43, 8, 81) were values at s = 82 and s = 79;
the draft row "A5 (41, 6, 75)" was not a set — the repo A5 set at (41, 6) has 105 points — and is deleted.)

For A5, E_G < 1 at every s ≤ 3p (s*_G undefined), at all of p = 29, 41, 59, 61, 71, 79. The witnesses use the
short orbits: orbit sizes {30, 60, 12, 15, 30} at (71, 147) and {8, 24, 12, 12, 4, 12, 6, 3} at (43, 81).
Heuristic reading: symmetric lower-edge sets come from char-0 configurations reduced mod p (short orbits = axes,
conic orbits). Their existence is decided by which short orbits are F_p-rational, not by a random-set count. So
the decay of witnesses with p cannot be read off any first moment, random or symmetric. (The G-moment mixes exact orbit
counts with Bernoulli(s/N) inclusions; it is a heuristic of the same crude type as the random one.)

### 3.4 Excess law (data, `data/best_excess.txt`)
Best G-invariant size − 2p, cap ≤ 8, over all decided groups:

| p | excess | group |
|---|---|---|
| 43 | −5 | S4 |
| 47 | +11 | S4; S4-min by solver UNSAT, uncertified |
| 53 | ≤ −1 | S4 |
| 59 | +17 | A5 min |
| 61 | +7 | torus:6 min; A5 +19 |
| 67 | +31 | |
| 71 | +5 | A5 min |
| 73 | +19 | |
| 79 | +27 | A5 min |
| 89 | ≤ +47 | |
| 97 | +43 | Hesse |
| 101 | ≤ +101 | |

All entries are upper bounds on m(p, 8) − 2p from a restricted symmetric search; for the large-p entries most of the
excess is a search artefact (only big groups were decided). The best excess found is not monotone in p (it drops from
+17 at 59 to +5 at 71), but a non-monotone sequence of upper bounds is **no evidence either way** about a 2p + f(p)
law for the true minimum (review R6).

## 4. Characteristic 3 (`scripts/charthree.py`, `data/charthree.txt`)
- q = 9: SAT finds 13-point (1..4)-sets. The lower bound is Bruen's q + √q + 1 = 13 (cited), so m(9, C) = 13 for
  C = 4..8. At square order the lower edge is the Baer subplane, at q + √q + 1, far below 2q.
- q = 27: Frobenius-invariant search (261 orbits): descending runs found 63 (C = 7), hence ≤ 63 at C = 8 (a (1..7)-set
  is a (1..8)-set; the separate C = 8 descent stopped at 69, and `data/charthree.txt` calls that a "min", which is
  wrong; review R5). Unverified: no witness was saved. The probes at 2q+5, 2q, 2q−7 timed out (15 s). Undecided.
- The cap-4 two-graph sets (54 = 2q, W33/W38) remain the known char-3 lower-edge sets for C = 4. The moment window
  for C = 4 is [44, 69] (W38-fixedchar-falsifier).

## 5. What this says for the program
- The lower-edge story of W42 rested on a random-level heuristic. The p = 71 A5 set sits exactly at that model's edge
  (no falsification). The symmetric first moment is below 1 by 10^6–10^12 at every symmetric witness, so neither
  first moment predicts the symmetric sets.
- As a witness fact (not "beyond the model"; review R2): any lemma "no (1..C)-set of size ≤ 2p+K for p ≥ p0(C)" needs
  p0(7) > 71 for K = 5 and p0(8) > 53 for K = 0.
  Existence near 2p is governed by short-orbit arithmetic (p mod 60 for A5, p mod 4 and 3 for S4). This is the same
  "sporadic configurations block ≤ 2 orders" pattern as W3-sporadic, now at the lower edge.
- Untried here (budget): S4 / A4 at p ≥ 59 with long runs; A6 (Valentiner, p ≡ 1, 19 mod 30) and PSL(2,7) at
  p ≡ 2, 4 mod 7, which the repo generators do not cover.

## 6. Files
- `scripts/gsat_size.py`: G-invariant size-capped SAT (library and CLI).
- `scripts/scan.py`, `scripts/run_phase2.sh`: the scan.
- `scripts/gsweep.py`, `scripts/groups3.py`: unchanged copies of `compute/sweep/`.
- `scripts/gmoment.py`: random and G-invariant first moments.
- `scripts/exact_min.py`: exact-minimum CNF with DRAT option.
- `scripts/lemma_m4.py`: Lemma M4 table.
- `scripts/charthree.py`, `scripts/plane.py`: q = 9, 27. `plane.py` and `verify_homog.py` are copied from W42.
- `data/gscan_all.txt`: every scan line (`gscan_p43_pilot.txt` + `gscan.txt`); `gscan_aborted_p47.txt` is an aborted
  first attempt, kept for provenance.
- `data/best_excess.txt`, `data/gmoment_*.txt`, `data/exact_min.txt`, `data/charthree.txt`, `data/octa_long.txt`,
  `data/verify_witnesses.txt`.
- Witnesses `data/wit_p<p>_C<C>_<group>_s<size>.txt` (homogeneous coordinates, header with load spectrum).
  `wit_p71_C8_*` is the same set as `wit_p71_C7_*`; `wit_p43_C7_torus-2_*` equals the S4 set (torus:2 is the monomial S4).
- Solver: CaDiCaL 3.1.0. The scripts call the binary named by the environment variable `CADICAL` (default: `cadical`
  on the PATH). Build CaDiCaL from source in a scratch directory outside the repo and run e.g.
  `CADICAL=<path-to>/cadical python3 scripts/gsat_size.py ...` (review R8).

## 7. TRIED_LOG entry draft

```
### W47-loweredge-decay — Does the lower edge |S| ≈ 2p die out where the first moment predicts? (group-invariant SAT + exact minima)
- **Wave / dir:** wave 47, `2026-12-13_wave47_loweredge_decay/` (memo.md; scripts/gsat_size.py, scan.py, run_phase2.sh, gmoment.py, exact_min.py, lemma_m4.py, charthree.py, copies of gsweep.py, groups3.py, plane.py, verify_homog.py; data/)
- **Direction:** NO-side falsifier test (executes the W42-loweredge-2p untried variants) + data
- **Method & exact parameters:**
  - (a) Exact-minimum CNF: minimal S, |S| = s exactly, case split on the max load m, max-load line z = 0 with 3 fixed points plus (0,0), Blokhuis–Brouwer tangent row; CaDiCaL 3.1.0, 150 s per case, (19, 6, 30), m = 4, 5, 6. Lemma M4 (C = 4 mod-3 incidence count).
  - (b) Orbit SAT with weighted size cap (order encoding) for A5, S4, Hesse(216, 72), Klein, Singer+Frobenius (all d | p²+p+1), torus, conic and nonsplit-torus groups; p = 43..101, C = 5..8, probe 2p+5 then descend (and from 3p); 6–45 s per call (120 s for S4 at 59, 61); only groups with ≤ 140 orbits plus S4, A5. Every SAT model re-checked over all lines and by the W42 homogeneous checker.
  - Random first moment (binomial; agrees with W42) and G-invariant first moment (exact orbit counts, independent line orbits).
  - Char 3: q = 9 exact minima (plain SAT), q = 27 Frobenius-invariant probes.
  - About 49 CPU-min, 1 core.
- **Outcome:**
  - SOLID (witnesses): A5-invariant (71, 7, 147 = 2p+5); S4-invariant (43, 8, 81 = 2p−5) and (43, 7, 89); (53, 8, 105 = 2p−1). Group-minimality (A5 at C = 7, 8; S4 at 43) is solver UNSAT (CaDiCaL; reproduced with kissat in review), uncertified.
  - NOT falsified: under the W42 hypergeometric model the (71, 7/8, 147) set lies exactly at the last prime with E ≥ 1 (log10 E = +0.2 / +2.2); it exceeds only a binomial surrogate (−4.7 / −2.5). The draft's "REFUTED" line was withdrawn in review.
  - Largest p with a witness ≤ 2p+K (C; K = −7/0/+5): C = 5: –/19/37; C = 6: 29/29/29; C = 7: 41/41/71; C = 8: 41/53/71 (hypergeometric model: C = 5: 41/53/61; C = 6: 43/59/67; C = 7, 8: 47/61/71). No entry exceeds the model.
  - Computation of a heuristic model: G-invariant first moment gives log10 E_G = −5.9, −7.8, −12.0 (A5) and −7.0 (S4 (43, 8, 81)) at the existing lower-edge witnesses; witnesses use short orbits.
  - DATA (upper bounds from a restricted search): best excess over 2p (C ≤ 8): −5 (43), +11 (47), ≤ −1 (53), +17 (59), +7 (61), +5 (71), +27 (79); no evidence either way on a 2p + f(p) law.
  - Part (a) SUPERSEDED by BBW 2003 (cited in PRIOR_ART.md): m(19,6) = 31; m(19,5) ∈ [31,33], m(17,6) ∈ [28,31], m(17,5) ∈ [28,33]. The (19, 6, 30) SAT runs (UNKNOWN at 150 s) were unnecessary. Lemma M4 (elementary, weaker than W1-A03-T1).
  - q = 9: m(9, C) = 13 (Baer, Bruen) for C = 4..8; q = 27 Frobenius-invariant: found 63 (C = 7), so ≤ 63 at C = 8 (unverified, no witness saved); 2q+K probes timed out.
  - ROUTE TO PROOF: no.
- **Why it stopped:** the lower edge is populated by sporadic symmetric configurations whose existence follows short-orbit arithmetic, not a first moment (random or symmetric); the p = 71 set sits exactly at the W42 model's edge. The excess data are restricted-search upper bounds and say nothing about a law for the true minimum.
- **Untried variants:**
  - DRAT/LRAT certificates for the group-minimality claims; exact m(17,6) ∈ [28,31] and m(19,5) ∈ [31,33].
  - S4 / A4 / order-≤12 groups at p ≥ 59 with long runs; Valentiner A6 (p ≡ 1, 19 mod 30); PSL(2,7) at p ≡ 2, 4 mod 7.
  - Predict the A5 / S4 excess from the rational short orbits (p mod 60) and test at p ≤ 200.
```
