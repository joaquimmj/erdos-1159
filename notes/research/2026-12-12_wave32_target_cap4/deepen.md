# Deepening of W32-target-cap4: Lemma T\* / Cor T\* at q = 17, 19 and at the window centre (W32-target-cap4-deepen)

Status: research memo, reviewed (review_deepen.md); no route: Cor T\* cuts give zero gain for s ≡ p+1 (mod 3) at q = 17, 19 (0/213 spectra, ρ ≤ 0.76); only 3 lower-end spectra fall, via the paper's own Lemma T; that T\* is far from tight at the centre is HEURISTIC (level-one LP and prime data only); required review edits applied.

Scope (judge brief): only Lemma T\* in the corrected form of review.md (algebraic centre, ℓ ∩ S ≠ ∅; Cor T\*: a line
with |S \ ℓ| = p + 3f, 1 ≤ f ≤ p − 2, carries at most ⌊(p+2f)/3⌋ cube directions, trivially when n ≤ f).
(A) Cor T\* as cuts in the q = 17, 19 cap-4 LP pipeline; (B) does anything prime-only force Θ(p) cube directions on
a line at the centre (D ≈ 3p)? Labels: SOLID, EXACT (rational certificate, one implementation), DATA, HEURISTIC.
Scripts in `deepen_scripts/`, outputs in `deepen_out/`. Compute: about 10 CPU-minutes, one core, nice 19.

## A. Cor T\* as cuts in the q = 17, 19 pipeline

**Pipeline used.** The level-one type LP of `results/counting` ((E0)–(E2), minimality v_1 ≥ 1 on S, the case row
"some S-point has v_4 = k"), run on every (k, s, t_4) still listed as open in
`results/counting/final_status_p17.txt` / `final_status_p19.txt` (these include the level-2 certificates; the
paper's polynomial certificates of Thm poly(c) are not subtracted there, see below). There is no SAT pipeline for
cap 4 at q = 17, 19 in the repo (wave 31: the xcc route is out of reach), so the gain is measured on this LP only.

**The cut (SOLID, linear in the type counts).** For an outside point R and a line ℓ ∋ R, R is a cube direction of ℓ
iff every other line through R has load 1 or 4. At the type level:
- clean type (u_1, 0, 0, u_4): cube direction of each of its u_1 tangents and u_4 four-lines (only if s ≡ p+1 mod 3);
- u_2 = 1, u_3 = 0: cube direction of its one 2-line only (s ≡ p+2 mod 3);
- u_3 = 1, u_2 = 0: cube direction of its one 3-line only (s ≡ p mod 3).
Counting pairs (R, w-line) gives Σ_τ x_τ inc_w(τ) ≤ ⌊(p+2f_w)/3⌋ t_w whenever f_w = (s − w − p)/3 is an integer in
[1, p−2]. The brief asked only for s ≡ p+1; the two single-defect residues are the same lemma and cost nothing, so
they were run too and are reported separately.

**Results (DATA: HiGHS LP; `deepen_out/tstar_lp_p17.jsonl`, `tstar_lp_p19.jsonl`).** ρ = LP maximum of the left
side divided by the bound, over the baseline polytope (ρ ≤ 1: the cut is redundant for that (k,s,t_4)).

| p | s | s−p−1 mod 3 | lines cut (w) | (k,s,t_4) open | killed by cut | max ρ |
|---|---|---|---|---|---|---|
| 17 | 30, 33, 36, 39, 42 | 0 (clean) | 1, 4 | 3, 27, 32, 23, 6 | 0 | 0.76, 0.55, 0.46, 0.44, 0.42 |
| 17 | 31 | 1 | 2 (f = 4) | 15 | **3** | 1.68 |
| 17 | 34, 37, 40, 43 | 1 | 2 | 41, 42, 33, 4 | 0 | 0.70, 0.59, 0.90, 0.73 |
| 17 | 32, 35, 38, 41 | 2 | 3 | 22, 30, 30, 20 | 0 | 1.38, 0.61, 0.56, 0.95 |
| 19 | 35, 38, 41, 44, 47 | 0 (clean) | 1, 4 | 16, 34, 36, 30, 6 | 0 | 0.62, 0.53, 0.43, 0.44, 0.50 |
| 19 | 34 | 2 | 3 (f = 4) | 12 | **2** | 1.64 |
| 19 | 36, 39, 42, 45 | 1 | 2 | 25, 35, 32, 17 | 0 | 1.33, 0.80, 0.70, 1.00 |
| 19 | 37, 40, 43, 46 | 2 | 3 | 37, 49, 42, 22 | 0 | 1.44, 1.10, 1.00, 1.34 |

Totals: p = 17, 328 (k,s,t_4) tested, 3 killed; p = 19, 393 tested, 2 killed. Run time 4 s each (LP, no time-outs).

- **For the requested class s ≡ p+1 (mod 3) the gain is zero at both primes**: 0 of 91 (p = 17) and 0 of 122 (p = 19)
  open spectra are removed, and the cut is far from active: ρ ≤ 0.76 at p = 17 and ≤ 0.62 at p = 19, with
  ρ ≈ 0.42–0.50 at the window centre (s = 36 at p = 17, s = 41 at p = 19). The LP can satisfy all pair equations with
  at most about half the cube-direction incidences that Cor T\* allows.
- **The only removals are at the lower window end, in the paper's own range 3f ≤ p − 2** (f = 4 in both): p = 17,
  case 10-31, t_4 ∈ {60, 61} (2-lines), and 9-31, t_4 = 61 (already removed by the paper's polynomial certificates,
  Thm poly(c)); p = 19, case 11-34, t_4 = 85 (3-lines), and t_4 = 86 (already removed by the paper). EXACT: rational
  Farkas certificates for 10-31/60, 10-31/61, 9-31/61 (p = 17) and 11-34/85 (p = 19) were found and checked in exact
  arithmetic, with two independent row builders (`deepen_scripts/tstar_cert.py`, `deepen_out/tstar_certs.jsonl`; and
  `review_deepen_scripts/chk_cert.py`, which rebuilds the rows from scratch); the 11-34/86 rounding failed in both checks
  (not needed; the paper covers it, and the floating-point LP is infeasible in both implementations). **No (k,s) case is closed**: 10-31 keeps t_4 ∈ {59, 65, …, 70}, 11-34 keeps t_4 ∈ {76, …, 80}.
  These use the paper's Lemma T (not the relaxation T\*) on 2-/3-lines through "single-defect" outside points, a use
  the paper makes only at p = 13 (triple points). Net gain: 3 spectra out of 721, none at the centre.

## B. Is there a prime-only statement that forces cube directions at the centre?

**B1. Direct counts (DATA, `deepen_out/cube_counts.jsonl`).** For every line with 3 | s − w − q, 1 ≤ f ≤ q − 2:
n = number of cube directions, compared with the bound b = (q+2f)/3.

| set | q | s | D | clean off-S pts | max n | max n/b | lines with n > b |
|---|---|---|---|---|---|---|---|
| sets_q9[10] (char 3) | 9 | 19 | 27 = 3q | 6 (all on one tangent) | 6 | **1.20** | 1 |
| stored cap-4 sets | 7 | 16, 17, 19, 20 | 22, 22, 19, 16 | 0, 2, 0, 3 | 1–2 | 0.27–0.46 | 0 |
| Klein | 11 | 21 | 28 | 28 | 4 | 0.80 | 0 |
| near-miss arc (4 external lines) | 13 | 28 | 48 | 0 | 1 | 0.14 | 0 |
| near-miss (one 8-secant) | 13 | 29 | 54 | 7 | 2 | 0.29 | 0 |
| local search, 2 seeds (7 bad lines) | 13 | 29 | 54 | 1, 3 | 1, 2 | 0.14, 0.29 | 0 |
| local search, 2 seeds (18, 22 bad lines) | 17 | 36 | 94, 96 | 0 | 0 | 0 | 0 |
| local search, 2 seeds (26, 31 bad lines) | 19 | 41 | 116, 123 | 0 | 0 | 0 | 0 |

(Lemma T/T\* uses neither the blocking nor the cap-4 property, so it is a theorem for the near-miss sets as well; cap-4
sets at the centre do not exist at p = 13 and are unknown at p = 17, 19, so near-misses are the only prime data
there. The q = 17, 19 local-search sets are rough, with D far above 3p and 18–31 bad lines (loads 0 or ≥ 5); any bad
line through R destroys cubeness, so their "0 clean points" is close to an artefact of roughness and uninformative as
prime evidence. q = 27: the stored 54-set has at most 1 cube direction per line, memo Sec. 3.)

At primes the largest ratio is 0.80 (Klein, s = 21, lower half of the p = 11 window). At or near the centre it is
≤ 0.29 at p = 13 and 0 at p = 17, 19 (the latter uninformative, see above). The only set above the bound is the char-3
one. **The brief's stop condition is met in substance: in the level-one LP (ρ ≈ 0.45) and on all available prime data,
T\* is far from tight at the centre** (b − n ≥ (q+2f)/3 − 2 on every tested centre line). This is HEURISTIC: there is no
proof of Θ(p) slack, and the B1 counts are on near-miss or rough sets, not on cap-4 sets.

**B2. The identities do not force clean points (SOLID for the mod-3 identity, DATA for the full LP,
`deepen_out/clean_lp.jsonl`).** Mod-3 argument: for s ≡ p+1, a non-clean off-S point has u_2 + 2u_3 ∈ {3, 6, …}, so it
lies on ≥ 2 defect lines; Σ_{R∉S}(u_2+u_3) = t_2(p−1) + t_3(p−2) ≈ Dp, so the number of non-clean points can be as large as
≈ Dp/2 ≈ 3p²/2 > N − s when D ≈ 3p. Nothing is forced. The full level-one LP (all pair equations, much stronger than the
mod-3 identity) agrees: at the centre (p = 17, s = 36, D = 52; p = 19, s = 41, D = 58) the minimum number of clean points,
minimised over t_4 within each (k,s) case, is 0 for every open case except 9-36 at p = 17 (minimum 10, still ≤ (p+2f)/3
per line on average). Single spectra can force more (review_deepen.md: up to 27 at p = 17, 9-36/79, and 17 at
10-36/80), which is irrelevant to Cor T\*, since that is far fewer than any per-line bound could use. The LP lower bound on
clean points (minimised over t_4) is positive only near the window ends (p = 17, s = 30: ≥ 37; 8-33: ≥ 48; p = 19, s = 47: ≥ 22), where
D ≈ 2p.

**B3. What is missing (HEURISTIC).** A NO proof through T\* would need a statement "at the centre some line carries
≥ (p+2f)/3 + 1 cube directions", i.e. that the clean points concentrate on a line. The q = 9, s = 19 set does exactly
this (all 6 clean points on one tangent, a subfield-type alignment), but at primes nothing produces clean points at all,
and the prime data have no concentration (max n ≤ 2 near the centre at p = 13). So T\* bounds a quantity that prime
configurations do not come near; it separates q = 9 from primes but cannot exclude anything at the centre without an
independent structure theorem forcing aligned clean points, which is the same missing step "bounded loads ⇒
intermediate-scale structure" as waves 30–31. No new lemma is proposed.

## Status

- SOLID: Cor T\* is a valid linear cut of the type LP for each residue of s (clean points for s ≡ p+1; single-defect
  points on 2-/3-lines for the other residues).
- DATA: s ≡ p+1 at q = 17, 19: zero gain (0/91, 0/122 spectra; ρ ≤ 0.76, ≈ 0.45 at the centre). Other residues: 3 removals
  at the lower end, 2 of them not in the paper.
- EXACT (checked with two independent row builders: deepen_scripts/tstar_cert.py and review_deepen_scripts/chk_cert.py):
  p = 17, 10-31 loses t_4 ∈ {60, 61}; p = 19, 11-34 loses t_4 = 85 (paper's Lemma T range, f = 4). No case closed.
- HEURISTIC barrier: in the level-one LP (ρ ≈ 0.45) and on all available prime data T\* is far from tight at the centre
  (counts 0–2 against bounds 7–11, on near-miss or rough sets); there is no proof of Θ(p) slack. The counting
  identities, even with all pair equations, allow zero clean points when D ≈ 3p (minimum over t_4 per case). T\* is
  violated only by the char-3 alignment at q = 9.
- Novelty: the use of Lemma T on single-defect points at q = 17, 19 and the three spectra are not found in the repo /
  literature read; everything else is a measurement.

ROUTE TO PROOF: no — Cor T\* is redundant for the requested class s ≡ p+1 at q = 17, 19 (zero gain, ρ ≤ 0.76). At
primes T\* is far from tight at the window centre in the level-one LP and in all available data (heuristic; no proof of
Θ(p) slack), and the identities do not force any clean point there.

## TRIED_LOG entry draft

### W32-target-cap4-deepen — Cor T\* as LP cuts at q = 17, 19; forced cube directions at the centre
- **Wave / dir:** wave 32, 2026-12-12_wave32_target_cap4 (deepen.md; deepen_scripts/tstar_lp.py, tstar_cert.py, cube_counts.py, clean_lp.py)
- **Direction:** NO (lower bound): pipeline cut + prime-only structure test
- **Method & exact parameters:** Cor T\* (≤ ⌊(p+2f)/3⌋ cube directions on a line with |S\ℓ| = p+3f) as type-LP cuts: clean types on tangents/4-lines (s ≡ p+1), single-defect types on 2-/3-lines (other residues); all (k,s,t_4) open in results/counting/final_status_p17/p19 (328 + 393 spectra). LP max of cut-left-side / bound (ρ). Exact Farkas certificates for removals. Cube directions per line vs bound on q = 9 s = 19, p = 7 (4 sets), Klein p = 11, p = 13 near-misses (2 stored + 2 local search, s = 29), local-search near-misses p = 17 s = 36, p = 19 s = 41. LP min/max of clean points at s ≡ p+1. About 10 CPU-minutes.
- **Outcome:** s ≡ p+1: zero gain (0/91 at p = 17, 0/122 at p = 19), ρ ≤ 0.76 (≈ 0.45 at the centre). Other residues (paper's Lemma T range, f = 4, lower window end): p = 17 10-31 loses t_4 ∈ {60,61}, p = 19 11-34 loses t_4 = 85 (exact certificates, checked with two independent row builders; no case closed). Prime data: max n/bound 0.80 (Klein), ≤ 0.29 near the centre at p = 13, 0 at p = 17, 19 near-misses; q = 9 s = 19 has 1.20 (6 clean points aligned on one tangent). The level-one LP allows 0 clean points at the centre (D ≈ 3p), minimised over t_4, in all open cases but one. The p = 17/19 local-search counts are uninformative (too many bad lines).
- **Why it stopped:** stop condition of the brief, met in substance: in the level-one LP (ρ ≈ 0.45) and on all available prime data T\* is far from tight at the centre (HEURISTIC; no proof of Θ(p) slack); it constrains a quantity (aligned clean points) that only the char-3 alignment produces, and nothing forces clean points when D ≈ 3p.
- **Untried variants:** level-2 LP (verify_l2 types) with the T\* cut at the lower end s ≈ 2p − 3 (where ρ > 1); T2 centre-incidence rows with S-types (needs line-local data, not linear at type level); a weighted T for points with exactly 2 defect lines (no polynomial identity known); T-cut combined with the Thm poly Δ/P rows in one LP at the lower window end.
