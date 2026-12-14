# Adversarial review: W43-p5-seed-lift

Reviewer scope: memo.md, scripts/, data/. All checks below used my own code, written from scratch, which shares
nothing with the lead's scripts. The code is in the reviewer scratchpad (`rv/`: `q5enum.py`, `stab5.py`, `deg.py`,
`vtorus.py`, `mytorus.py`, `fam.c`, `ble2.py`). Compute was 1 core at nice 19, about 25 CPU-min. I did not edit any
other file and did not commit anything.

## Per-claim verdicts

| # | Claim (memo §) | Verdict | Independent evidence |
|---|---|---|---|
| 1 | q = 5 B0: 10 G-orbits, k = 1, 2, 3, 4 giving 2, 2, 4, 2 orbits; stabilisers 1, 2, 4 (§1) | **CONFIRMED** | Plain brute force over all 10⁵ column choices × I, with no symmetry breaking: 15000 B0 sets in 10 orbits of G = AGL(1,5) × shear (order 2000), split (11,1):2, (12,2):2, (13,3):4, (14,4):2. Stabilisers: 1 (6 orbits), 2 (2), 4 (2). |
| 2 | q = 5 Ble2: 50 G-orbits with the stated (\|S\|, k) breakdown; stabilisers 1 (34), 2 (12), 4 (4) (§1) | **CONFIRMED** | 82000 sets, 50 orbits. (12,2):2, (13,2):16, (13,3):4, (14,2):20, (14,3):6, (14,4):2, which matches 8 + 12 = 20 for (14,2). Stabilisers 34/12/4. |
| 3 | p = 7 B0 UNSAT (§1) | **CONFIRMED, certified** | My encoding uses a sequential counter rather than a totalizer, has no shared code, and keeps only the symmetry-breaking units (0,0), (0,1), (1,0). CaDiCaL 3.1.0 gives UNSAT in 4 s, and drat-trim reports **s VERIFIED** on that proof. |
| 4 | p = 7 Ble2 UNSAT (§1) | **CONFIRMED, now CERTIFIED by the review** | Ble2 is encoded as "all lines through R ≥ 2 and \|S\| ≤ 2q + 4". This is equivalent by the partition identity ε = \|S\| − 2q − 2, and it differs from both of the lead's encodings. |
| 5 | The exact ε = 0 sets of PG(2,5) form one Stab(R)-class; the two k = 2 G-orbits merge (§2.1) | **CONFIRMED** | All 12000 elements of Stab_PGL(3,5)(R) applied directly: one orbit of 4000 sets containing both k = 2 G-representatives and the reviewer witness. |
| 6 | Witness: line spectrum 1:9, 2:9, 3:7, 4:6; R is the only tangent-free external point; full stabiliser Z₃ (§2.2) | **CONFIRMED** | Brute force over all 372000 elements of PGL(3,5): the stabiliser has order 3 and fixes R. The external tangent-free set is {R}. |
| 7 | Z₃ = μ₃ of the non-split torus at R; e = 2 is unique (§2.3) | **CONFIRMED** (data level) | `mytorus.py` uses its own β, so its e differs from the lead's: SAT only for e = 3 at p = 5. The conjugation argument (e is not an eigenvalue of an irreducible β) is correct. |
| 8 | deg σ = 4 in every G-representative of both k = 2 orbits (§2.4) | **CONFIRMED, but wording overreaches** | Minimum of deg σ over the full G-orbit is 4 for both k = 2 orbits. However, every function F₅ → F₅ has degree ≤ 4, so "deg 4 = q − 1" only means "generic in these coordinates". "No low-degree description" is too strong: §2.3 itself gives a description, the torus one. See required edit E3. |
| 9 | Character two-graph family minima 5, 5, 8, 7, 13, 16, 16 at p = 11..31; KILL triggered for this class (§3.1) | **CONFIRMED** | My `fam.c` brute-forces (a, b, c₀) over h ∈ {x², …, x⁶, x^{p−2}, x^{(p±1)/2}, x^{(p+3)/2}, x^{(p−1)/2+3}, D₅(1), D₅(ν)}, w ∈ {1, χ, ω₃, ω₄, ω₆}, modes 0/1. It reproduces 5, 5, 8, 7, 13, 16, 16 exactly, and gives p = 13 {x⁴, x⁴ + bω₃} cap 5. I read the cap rule in famscan.c (forced slopes, else the best single slope) and it is correct. |
| 10 | Random-h control ≈ p (§3.1) | **CORRECT but uninformative** | For random h almost every slope class has an empty line, so all slopes are forced and the ℓ∞ load alone is ≈ p. The control measures only the ℓ∞ constraint. The p/2 growth of the families is the same ℓ∞ effect, which the memo says. See nit N1. |
| 11 | Torus SAT sets at (11,3,5), (17,3,6), (19,5,6) (§3.2) | **CONFIRMED** | `vtorus.py` re-reads the data files. R ∉ S; all p + 1 lines through R have load 2; caps 5/6/6; spectra match the memo; R is the unique tangent-free external point. Each set is invariant under the stated M_{β,e}, M has projective order 3/3/5, ν is a non-square, and β has order r mod F_p*. |
| 12 | UNSAT at (11,3,4), (11,4,6), (13,7,5); a single valid e at (11,3,5) (§3.2) | **CONFIRMED** (uncertified) | My own orbit encoding over all e ∈ F_p*, CaDiCaL 1.9.5: every e UNSAT at (11,3,4), (11,4,6), (13,7,5). At (11,3,5) exactly one e is SAT, and that set is re-verified. |
| 13 | "KILL for this family: not triggered" (§3.2) | **CONFIRMED, but it is a partial repeat**: required edit E1 | See the "Repeat / novelty" section. |
| 14 | ROUTE TO PROOF: no (§5) | **AGREE** | See below. |

## p = 7 Ble2 (claim 4): certified

- Encoding: 56 point variables, R false. Every line has load in [1, 4], and every line through R has load ≥ 2
  (sequential counters). A single cardinality constraint gives |S| ≤ 18 = 2q + 4. The only symmetry breaking is the
  units (0,0), (0,1), (1,0), whose validity I re-derived: AGL × shear moves two points of column 0 to (0,0), (0,1)
  and then shears a point of column 1 to (1,0).
- Result: 1767 variables + 3 units, 3462 clauses. CaDiCaL 3.1.0 gives **UNSAT in 262 s**. drat-trim verifies the
  274 MB text DRAT proof: **s VERIFIED** (368 s).
- CNF sha256 prefixes: Ble2 `4770746efea4daef`, B0 `03e79979753a25c4`.
- So p = 7 Ble2 UNSAT is now a third independent computation and is DRAT-certified. The proof is not stored in the
  repo, but it can be regenerated in about 10 minutes.

## Repeat / novelty (main finding)

The "seed's own symmetry family" of §2.3 / §3.2 is **not a new group class**. Take R as origin and Y = 0 as the
line at infinity. In the affine chart Y = 1, M_{β,e} acts as ξ ↦ (β/e)ξ on F_{p²} ≅ AG(2,p). That is exactly the
**mixed / non-split torus F_{p²}^\* acting by spiral similarities**, which the repo has already studied:

- **W15-sq-lemmaP-thmT, Theorem T (solid):** an invariant subgroup H ≤ F_{p²}^\* of a cap-C set has |H| ≤ C². The
  memo's observation that only the unique e making ⟨M⟩ of order exactly r works is the kernel/homology part of that
  argument. A homology with centre R of order > 2 cannot preserve load-2 lines through R.
- **W26-alg-mixedtorus:** μ_d-invariant sets, "small groups: cap 6 at p = 41 (124 points) and p = 53 (151 points)".
  So it was already known that this family is not dead at cap 6 for small d, at much larger p than 17 and 19.
- **W28-p5-torusK** (non-split ⊂ mixed torus ⇒ m ≤ 2C) also applies.

What is new in §3.2 is only the extra constraint "every line through the centre has load exactly 2" (the ε = 0
tangent-free shape). That makes the cap-6 sets at p = 17, 19 a mild refinement, not a new surviving family. Those
values are also weaker than known values: c(PG(2,17)), c(PG(2,19)) ≤ 5 (README), and c(PG(2,11)) = 4, so cap 5 at
p = 11 is not informative.

Other dedupe checks:
- The character two-graph class is, as the memo says, a refinement of W34-c4 (fixed structured f plus absorber) and of
  the W33 two-graph constructions.
- §2.4's q = 9 additive structure restates W34-c1's family {x³, −x³ + dx + e}.

Literature: one arXiv search found only the AGY union-of-curves paper (arXiv:2510.15332), which is already in
PRIOR_ART. I found nothing on tangent-free points or on torus-invariant (1..C)-sets.

## Labels and hygiene

- The "solid" labels for (i) and (ii) are justified: I reproduced them independently.
- For (iii), the memo's "solid" label was supported only by two uncertified solver runs. The review's DRAT
  certificate now backs it; see E4.
- "50 G-orbits" for Ble2 counts flagged pairs (S, ℓ∞). G fixes ℓ∞, and for Ble2 any line through R can play ℓ∞.
  The memo should say "G-orbits of (S, ℓ∞)" (nit N2). The same applies to B0, where the k = 2 G-orbits merge.
- No TRIED_LOG or BARRIERS_INDEX edit was found: both files have mtimes before this lead's files, and the repo has
  no W43-p5 string outside this directory.

## REQUIRED edits

- **E1 (dedupe).** §3.2, §5 and the TRIED_LOG draft must state that M_{β,e} is, in the chart Y = 1, the
  spiral-similarity group ξ ↦ (β/e)ξ of W15 Theorem T and W26-alg-mixedtorus. They must cite W26's small-d cap-6 sets
  at p = 41, 53, and narrow the claim to "with the additional ε = 0 tangent-free constraint". Replace "the same
  regime as W22/W23/W25" by this precise pointer. Note that Theorem T (|H| ≤ C²) together with the homology argument
  explains the "single valid e" observation.
- **E2 (context of the cap-6 data).** Add that c(PG(2,17)), c(PG(2,19)) ≤ 5 and c(PG(2,11)) = 4 are already known
  (README). So "KILL not triggered" concerns the family's survival only and gives no new upper bound.
- **E3 (wording).** §2.4 / §4 / TRIED_LOG: replace "no low-degree description" by "deg σ = 4 = q − 1 (generic) in
  every AGL(1,5) × shear representative; the only structure found is the μ₃ torus symmetry". At q = 5 every function
  has degree ≤ 4, so the degree statement carries little information.
- **E4 (p = 7 Ble2 label).** Replace "uncertified" by "DRAT-certified in review (independent sequential-counter
  encoding with |S| ≤ 2q + 4, CaDiCaL 3.1.0, drat-trim VERIFIED)" in §1, §5 (iii) and the TRIED_LOG draft. Also say
  that the lead's own two runs remain uncertified.

Nits:
- **N1.** Say explicitly that the random-h control and the ≈ p/2 growth are both driven by the ℓ∞ (forced-slope)
  constraint of B0.
- **N2.** Say "G-orbits of flagged pairs (S, ℓ∞)".
- **N3.** In the §3.1 table, note that the p = 13 cap-5 family {x⁴, x⁴ + a + bω₃} has h = ω₃. So A lies on 6
  horizontal lines plus column 0, a degenerate "few horizontal lines" configuration.

## GO / NO-GO

**NO-GO as a route to proof. GO for archiving**, once E1–E4 are applied. The q = 5 classification (single
Stab(R)-class, μ₃-torus structure) and the exhaustive q = 5 counts are correct and reproducible, and the
character-family kill is reproduced exactly. The only surviving family is the W15/W26 mixed-torus invariant search
with an extra tangent-free constraint. It gives sets at the lower size edge with caps weaker than already known
values, and nothing in it uses primality.

SURVIVES AS ROUTE TO PROOF: no — the seed's only structure is a μ_r subgroup of the mixed torus (W15 Theorem T /
W26-alg-mixedtorus, a known small-group invariant search), whose cap-6 sets at p = 17, 19 are weaker than known
c ≤ 5; the definable two-graph lifts die (min cap ≈ p/2, independently reproduced).
