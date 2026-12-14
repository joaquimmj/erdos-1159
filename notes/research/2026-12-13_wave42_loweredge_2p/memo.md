# W42-loweredge-2p: a lower-edge lemma "no (1..C)-set with |S| ≤ 2p + K(C)" at primes

Status: research memo, reviewed (review.md); the finite lower-edge lemma is FALSE (repo witnesses at 2p−7 for
p = 19, 29, 41), Prop D / Cor D1 only re-establish the logged Szőnyi–Weiner vacuity at primes; NO-GO as a route.
Review edits R1–R9 applied.

Direction: NO (partial theorem, field-sensitive). Labels: **solid** = proved here or machine-checked as stated;
**heuristic** = plausible reading only; **refuted** = shown false. **Cited** = taken from the literature or the repo
without re-proof here. Novelty: "not found in the repo / literature read", never more.

Compute: one core, nice 19, about 20 CPU-minutes in total (local search scan about 8 min, SAT calibration 80 s, the rest
seconds). Scripts in `scripts/`, outputs and witnesses in `data/`.

## 0. Summary and verdict

Target lemma LE(C, K): for p prime ≥ p0(C), no S ⊂ PG(2,p) with every line load in [1, C] has |S| ≤ 2p + K(C).

| # | Statement | Label |
|---|---|---|
| 1 | **KILL criterion met from repo data alone** (W16-cap5data, W3-sporadic; review R1, R9). Prime witnesses of size ≤ 2p+5 exist for p ≥ 17, verified with two independent checkers (index form and homogeneous form) and again by the review. Strongest: **(19, 6, 31 = 2p−7)** (W3-sporadic I31), **(29, 6, 51 = 2p−7)** and **(41, 7, 75 = 2p−7)** (W3-sporadic icosahedral sets, `coords/`), (23, 6, 48 = 2p+2) (W3-sporadic). Cap 5 (W16-cap5data): (17, 5, 33 = 2p−1), (19, 5, 33 = 2p−5), (19, 5, 34 = 2p−4), (13, 5, 21 = 2p−5), **(37, 5, 77 = 2p+3)**. The first KILL clause (29, C = 6, \|S\| ≤ 65) is **decided (SAT, 51 points)** by the W3-sporadic set. The local-search sets of §3.1 ((17, 6, 34), already logged at the wave-9 fingerprint entry of TRIED_LOG; (19, 6, 38), (23, 7, 49), dominated) are not new | solid (verified) |
| 2 | Being a (1..C)-set is monotone in C (review R2), so every cap-C witness is a cap-C′ witness for C′ ≥ C. Hence p0(C) > 37 for all C ≥ 5 and K ≥ 3 (from (37, 5, 77)); p0(C) > 29 for C ≥ 6 and K ≥ −7 (icosa (29, 6, 51)); p0(C) > 41 for C ≥ 7 and K ≥ −7 (icosa (41, 7, 75)); p0(5) > 19 for K ≥ −5 and p0(6) > 19 for K ≥ −7 (I31). The finite form of the lemma at the primes the brief names is false | solid |
| 3 | Exact minima from repo data. p = 7, C = 4: **12** = 3(p+1)/2 (Blokhuis bound attained; the known BBW / dual-Hesse set, W1-A05). p = 11, C = 4: **21** = 2p−1 (repo, certified). p = 13, C = 5 (= c(13)): **21** = 3(p+1)/2 = 2p−5, attained by the repo set `PG2_13_cap5_s21_1` (loads {1:126, 2:36, 4:9, 5:12}, re-verified). This is the known sporadic minimal blocking set of size 3(p+1)/2 in PG(2,13) of Blokhuis–Brouwer–Wilbrink 2003 §5.3 (PRIOR_ART.md). The minimum therefore sits at or below 2p−1 at every small prime | solid (given the cited p = 11 certificate) |
| 4 | Prop D (defect lemma): if every load is ≤ C < p and \|B\| = b, then for every k the number of lines with \|B∩L\| ≢ k (mod p) is ≥ [(b − k(p+1))² + p(b − k²)]/C². Hence for p ≥ 2C⁴ **no subset (b ≥ p+1) of a bounded-load set ever satisfies the hypothesis δ < √(p/2)(p+1) of the Szőnyi–Weiner stability theorem** (SW Thm 1.1 also requires q > 17). The 1-mod-p stability ingredient of the brief is void at primes. This is a uniform generalisation (all C, all subsets, all k) of W1-A05 Prop V, with the same conclusion as W28-p1 and W37-mine-blocking B11 (W30 class H3); it is not a new obstruction (review R5) | solid, elementary |
| 5 | Calibration at q = 27 (char 3, C = 4 > p = 3): the two-graph set S_A (2q = 54 points, minimal) has only **79** lines not ≡ 1 mod 3, below the S–W threshold 103. Its integer defect is 287, above the Prop-D bound 132. The step that fails at q = 3^r is "load ≡ 1 mod p ⇒ load = 1", which needs C < p: load 4 ≡ 1 (mod 3). This overlaps the sibling memo `2026-12-13_wave42_szonyi_weiner_defect` (SW Thm 4.3 / 1.1 in char 3 forces three pencils on S_A) and W33 Thm A | solid (computed) |
| 6 | Blokhuis–Brouwer's tangent bound added to the moment LP changes nothing at p = 61, 101, 211 (computed; C = 4, 5, 6, 8). The general-C moment root σ_C·p (σ_5 ≈ 1.38, σ_6 ≈ 1.27) sits below Blokhuis's 1.5p for C ≥ 5. No counting ingredient reaches 2p for C ≥ 5 | solid at the computed p (LP, exact rows) |
| 7 | Independent-lines first moment: random-level (1..C)-sets of size 2p+K disappear at p ≈ 53–61 (K = 0) and p ≈ 61–73 (K = 7), nearly independently of C. The local-search "trend" (excess \|S\|−2p from 0 at p = 17, 19 to +21 at p = 43, C = 8; nothing at 47, 53) is a weak-search artefact (one seed, 30 s): the repo has (29, 6, 51), (41, 7, 75), (23, 6, 48), (29, 6, 66) and (31, 6, 71), all at or below these values | heuristic |
| 8 | Minimal-size witnesses are near the two-graph shape: some external R has only 1–2 lines of load ≥ 3 through it (8 at p = 37). W34-c3_direction_load_tradeoff Lemma 3 (Γ_m) needs 0 such lines, and W34-c1_tangentfree_shapeB Lemma 1 rules out a tangent-free R for s ≤ 2p+1 | data |

**ROUTE TO PROOF: no.** The finite lemma is refuted by verified repo witnesses: 2p−7 at p = 19, 29 (C = 6) and
p = 41 (C = 7), 2p−5 at p = 19 and 2p+3 at p = 37 for C = 5. The asymptotic form LE(C, K) is open. It holds at the random level (heuristic §3.4), but
its only prime-sensitive ingredients are Blokhuis (1.5p) and 1-mod-p stability. Prop D shows that stability can never
engage on bounded-load sets at primes, and Blokhuis plus moments stop at ≤ 1.5p. A proof would again need the missing step
"bounded loads ⇒ structure", here at the lower edge.

## 1. First checks (brief)

**Existing lower bounds on s in the repo** (grep of TRIED_LOG):
- C = 4: W1-A03-T1 window |2s−4q−5| ≤ √(16q+17); W1-A05 Thm 2; W28-p6 / W37 Ball-on-U residue cuts (single sizes
  only); W33-nie-adapt: zero supersaturation on the lower half of the C = 4 window.
- C ≥ 5: only Blokhuis s ≥ 3(p+1)/2 and the moment root (§2.2).
- Nothing near 2p for C ≥ 5.

**Exact minima** (see item 3 above). The verification output is in `data/verify_w16.txt` and `data/verify_c5.txt`:
- p = 7, C = 4: 12. The wave-34 c5 SAT file `sat_q7_C4.jsonl` contains 12-point sets, and Blokhuis gives ≥ 12.
- p = 11, C = 4: 21. This is cited from `results/q11_cap4_min_status.md` (DRAT and Farkas certificates; it rests on
  Lemmas P and Δ). Klein's set has loads {1:84, 3:28, 4:21}.
- p = 11, C = 5: at most 21. `PG2_11_cap5_s21_1` has loads {1:72, 2:30, 3:10, 4:15, 5:6}.
- p = 13, C = 5: exactly 21 = 3(p+1)/2. The lower bound is Blokhuis, since a set with loads ≤ 5 contains no line.
  - This set is a minimal blocking set of size 3(p+1)/2 in PG(2,13) whose longest line has 5 points, so it is not
    a projective triangle (which has (p+3)/2 = 8-secants). It is the known sporadic example of Blokhuis, Brouwer &
    Wilbrink, Adv. Geom. 2003 §5.3 (PRIOR_ART.md); Lovász–Schrijver uniqueness of the triangle needs a
    (p+3)/2-secant. It is also a 2p−5 witness (review R3).

## 2. Solid statements

### 2.1 Reduction to minimal sets (solid, trivial)
If S is a (1..C)-set, every minimal blocking subset B ⊆ S is a (1..C)-set: loads can only drop, and B still blocks.
So min |S| at cap C equals the minimum size of a minimal blocking set with all loads ≤ C. The extra points
E = S \ B play no role at the lower edge. The brief's split "B plus at most p/2 + K extra points" therefore carries no
information beyond B itself.

### 2.2 What counting gives (solid)
- Σ_L (C − x_L)(x_L − 1) = C s(p+1) − s(s−1) − C(p²+p+1). Every term is ≥ 0. For C = 4 this is the brief's identity
  4p + s − (s−2p−2)², checked on Klein's set: 56 = 56.
- So s ≥ s_C := [C(p+1)+1 − √((C(p+1)+1)² − 4C(p²+p+1))]/2 ≈ σ_C p, where σ_C = (C − √(C²−4C))/2. This gives
  σ_4 = 2, σ_5 ≈ 1.382, σ_6 ≈ 1.268, σ_8 ≈ 1.172.
- For C ≥ 5 the moment root lies below Blokhuis's 3(p+1)/2. The lower edge for C ≥ 5 is therefore Blokhuis's 1.5p,
  not 2p.
- Blokhuis–Brouwer (cited, = repo T3): every point of a minimal blocking set B lies on ≥ 2p+1−|B| tangents. Adding
  the row t_1 ≥ b(2p+1−b) to the real moment LP (`scripts/momentlp.py`, `data/momentlp.txt`) leaves the smallest
  feasible b unchanged at p = 61, 101, 211 (computed) for C ∈ {4, 5, 6, 8}. It moves the minimum by 1–3 only at
  p ≤ 37 for C ≥ 6.
- HEURISTIC remark (not proved): the row only forces the mean of (x−1) over non-tangent lines to be ≥ 1/(β−1)
  (b = βp), which looks implied by Blokhuis as soon as C ≥ 3.

### 2.3 Every blocking set of PG(2,p) has a line with ≥ 3 points (solid, used for SAT symmetry breaking)
Suppose all loads were in {1, 2}. Then t_1 + t_2 = N, t_1 + 2t_2 = s(p+1) and 2t_2 = s(s−1). These give
s² − (2p+3)s + 2N = 0, whose discriminant is −4p² + 4p + 1 < 0. So PGL(3,p), which is transitive on collinear ordered
triples, lets us fix (0,0), (0,1), (0,2) in S.

### 2.4 Prop D: bounded loads keep every k-mod-p defect quadratic (solid; elementary, probably folklore)
**Statement.** Let B be a point set in a projective plane of order n with all loads ≤ C, and let b = |B|. Fix an
integer 0 ≤ k ≤ C. Then

  δ_k(B) := #{L : |B∩L| ≠ k} ≥ [(b − k(n+1))² + n(b − k²)] / C².

If n = p is prime and C < p, then "≠ k" is the same as "≢ k (mod p)", and for k > C every line counts.

*Proof.* Σx_L = b(n+1) and Σx_L² = b(b+n). With N = (n+1)² − n this gives
Σ(x_L − k)² = (b − k(n+1))² + n(b − k²). Lines with x_L = k contribute 0, and every other line contributes at most
max(k, C−k)² ≤ C². ∎

**Corollary D1.** Let p ≥ 2C⁴ and b ≥ p+1. Then δ_k(B) > √(p/2)(p+1) for every k ∈ [0, p−1].
*Proof (corrected in review R4).* p ≥ 2C⁴ gives C² ≤ √(p/2). By Prop D (the bracket is ≥ p(b − k²) ≥ p(p+1−C²) for
k ≤ C, and larger for k > C), δ_k ≥ p(p+1−C²)/C² ≥ p(p+1−√(p/2))/√(p/2) > √(p/2)(p+1), because the last
inequality is p(p+1) − p√(p/2) > (p/2)(p+1), i.e. (p+1)/2 > √(p/2). ∎ Read B as a multiset with 0/1 weights.
Szőnyi–Weiner, JCTA 157 (2018), arXiv:1901.09649, Thm 1.1 (proof read by the review) needs q > 17 and
δ < √(q/2)(q+1). That hypothesis therefore fails for
every subset of size ≥ p+1 of a bounded-load set, at every k. Neither deletion nor thinning helps, because the bound
holds for every subset.

What is not covered: multisets with general weights in F_p supported on S. W37-mine-blocking Lemma W already shows that
the natural weighted dual object is vacuous.

Status (review R5): Prop D / Cor D1 are a uniform generalisation of W1-A05 Prop V (SW vacuous for cap-4 sets,
q ≥ 20) and reach the same conclusion as W28-p1 ("SW step needs defect sets of half the forced size") and
W37-mine-blocking B11 / W30 catalogue class H3 ("our defect is Θ(p²)"). They are not a new obstruction.

**Data** (`data/shape.txt`): the actual δ_1 is far above both bounds on every witness. Examples: 161 against the S–W
threshold 52 at (17, 6, 34), and 721 against 163 at (37, 5, 77).

### 2.5 Calibration: why the char-3 set escapes, and which step fails (solid, computed)
Cross-reference: the sibling memo `2026-12-13_wave42_szonyi_weiner_defect` (Theorem C3: SW Thm 4.3 in char 3 forces
three pencils on S_A(9, 27, 81)) treats the same calibration in depth; this section is a short overlap with it.

S_A = G(x³) ∪ G(νx³) ∪ {(0:1:0)} is W33 Theorem A with Q = 3 (`scripts/char3.py`, `data/char3.txt`):
- q = 9: 18 points, loads {1:50, 2:9, 3:16, 4:16}, minimal (all 200 greedy minimalisations keep all 18 points).
- q = 27: 54 points, loads {1:470, 2:27, 3:52, 4:208}, minimal.

The q = 27 set is far above Blokhuis's 42 and above the true char-3 lower bound of about q + q^{2/3} + 1 = 37. So the
size step does not separate it from the prime case. The separating step is the residue step:
- Lines not ≡ 1 (mod 3): **79** < √(27/2)·28 ≈ 103. So S–W Thm 1.1 (k = 1) applies at q = 27, and the 79 defect lines
  lie on ⌈79/28⌉ = 3 pencils.
- Counted as integers, δ_1 = 287 ≥ 132 (the Prop D bound). Prop D cannot be beaten there, because load 4 ≡ 1 (mod 3).

So the field-sensitive input "1 mod p ⇒ load 1" is exactly what fails at q = 3^r. This is the same
mechanism as the W33 fact "additive structure forces a line with ≥ p points" (here p+1 = 4 ≤ C).

### 2.6 The two-graph tools at the lower edge (solid remarks)
- W34-c1_tangentfree_shapeB Lemma 1: for s ≤ 2p+1 every external point lies on a tangent, so shape B0 with a
  tangent-free R is impossible there.
- W34-c3_direction_load_tradeoff Lemma 3 (Γ_m) and W34-c4_structured_f_sat_absorber Lemma M describe the exact
  two-graph shape only. On the lower-edge witnesses the best external R
  still has 1–2 lines of load ≥ 3 (8 at p = 37, 6 at (29, 8, 65)) (`data/shape.txt`). So Γ_m applies only after
  removing a few exceptional pencil lines.
- Lemma M's covering slack is positive at 2p + O(1) (W34-c4_structured_f_sat_absorber memo §3). The two-graph counting gives no contradiction, consistent
  with the witnesses.

## 3. Numerical tests

### 3.1 Local search for small (1..C)-sets (`scripts/ls_min.c`, `scripts/run_scan.sh`, `data/scan.txt`)
Method:
- Tabu repair at fixed size, then delete the cheapest point and repeat.
- One seed, 30 s per (p, C), started at 2.5p.
- Each final set was re-verified (`data/verify_ls.txt`).
- Provenance of `data/ls_p17_C6_s34.txt` (review R8): it is output of the same command,
  `ls_min 17 6 42 1 30 ../data/ls` (seed 1, 30 s), from a run not recorded in `data/scan.txt`; `ls_min` writes one
  file per size reached and the run is time-limited, so the smallest size depends on machine speed. (17, 6) is now
  in `run_scan.sh`. A re-run of that command during the log step reached **31 = 2p−3** at (17, 6)
  (`data/ls_p17_C6_s31.txt`, loads {1:182, 2:57, 3:34, 4:16, 5:12, 6:6}, checked with `verify_file.py` and an
  independent homogeneous check; DATA, not reviewed).

| p | C | smallest found | \|S\| − 2p |
|---|---|---|---|
| 17 | 6 | 34 | 0 |
| 19 | 6 | 38 | 0 |
| 23 | 6 / 7 | 50 / 49 | +4 / +3 |
| 29 | 6 / 7 / 8 | 70 / 66 / 65 | +12 / +8 / +7 |
| 31 | 6 / 8 | 77 / 70 | +15 / +8 |
| 37 | 6 / 8 | none at 92 / 88 | — / +14 |
| 41 | 8 | 101 | +19 |
| 43 | 8 | 107 | +21 |
| 47, 53 | 8 (and 10 at 53) | none at 2.5p | — |

Local search failure is not evidence of non-existence, and this search is weak: the repo already holds (29, 6, 51),
(41, 7, 75), (23, 6, 48), (29, 6, 66) and (31, 6, 71) (W3-sporadic), all at or below the values in this table. The
apparent growth of the excess with p is a weak-search artefact (review R1).

### 3.2 Repo witnesses re-verified (`scripts/verify_homog.py`, `scripts/verify_c5.py`)
- W16-cap5data, cap 5: 21 at p = 11; 21, 22 at 13; 33 (5 sets) at 17; 33, 34 (×3) at 19; 53 at 23; 75 at 31; 77 at
  37; 101 at 43. The Illés–Pisinger 24-set at 13 was also re-checked.
- Wave-34 c5 files: all 717 sets are valid. Their minima are (17, 6) 38 and (19, 6) 43.
- The 77-point set at p = 37 has a load spectrum divisible by 7 (686, 336, 168, 21, 196). It is probably invariant
  under a group of order 7 (not checked).

### 3.3 Size-capped SAT (`scripts/sat_cap.py`)
- Encoding: sequential counters per line, a totalizer for |S| ≤ s_max, and the symmetry breaking of §2.3, run with
  external CaDiCaL 3.1.0.
- Calibration instance (17, C = 6, |S| ≤ 34) is known to be SAT. The solver returned UNKNOWN at 80 s.
- The KILL instance (29, C = 6, |S| ≤ 65) was therefore not run: a timeout would carry no information within this
  budget.
- Status of that instance (corrected in review R1): it is **decided, SAT**. The W3-sporadic icosahedral set
  `coords/icosa_p29_C6.txt` has 51 = 2p−7 points with loads {1:570, 2:120, 3:70, 4:60, 5:36, 6:15}. Both KILL clauses
  are met.

### 3.4 First-moment heuristic (`scripts/firstmoment.py`, `data/firstmoment.txt`; heuristic)
Model: log E = log binom(N, s) + N log P(1 ≤ X ≤ C), with X hypergeometric. Last prime with E ≥ 1:

| C | at s = 2p | at s = 2p+7 |
|---|---|---|
| 5 | 53 | 61 |
| 6 | 59 | 71 |
| 7–12 | 61 | 73 |

E is huge at p ≤ 41 (10^30–10^68). So every witness in §3.1–3.2 (and the W3-sporadic 2p−7 sets) is consistent with
random-level existence, and LE(C, K) could only start beyond p ≈ 75. The maximiser of E sits at s ≈ 3.3–3.9p (C = 6), far from the lower edge.

## 4. What a lower-edge lemma would need

A true LE(C, K) for p ≥ p0(C) must:
1. let the q = 3^r sets of size 2q through. Prop D shows these sets differ from prime-plane sets only in the residue
   step (§2.5);
2. fail at p ≤ 37 for C = 5 (K ≥ 3), at p ≤ 29 for C = 6 and at p ≤ 41 for C = 7 (K ≥ −7) (§0, items 1–2);
3. go beyond every counting ingredient, which stops at max(1.5p, σ_C p) (§2.2).

The only prime-sensitive inputs available (Blokhuis, Szőnyi 1 mod p, Szőnyi–Weiner stability) act either below 1.5p or
on sets with δ = O(p^{3/2}), and Prop D rules the latter out for all bounded-load configurations. What remains is the
missing step of waves 30–41 at the lower edge: bounded loads at |S| ≈ 2p must force a structured sub-configuration
(a near-1-mod-p multiset, or a graph with large Ball–Gács index) that a prime-only theorem can kill. The near-two-graph
shape of the witnesses (§2.6) is the most concrete such candidate. It is not forced by any argument found here.

## 5. Files

- `scripts/plane.py`: PG(2,q) lines for p prime and q = 9, 27.
- `scripts/verify_c5.py`, `scripts/verify_file.py`, `scripts/verify_homog.py`: independent checkers.
- `scripts/ls_min.c`, `scripts/run_scan.sh`: local search and the scan.
- `scripts/sat_cap.py`: size-capped CNF. Set `CADICAL` to the solver path.
- `scripts/char3.py`: q = 9, 27 calibration.
- `scripts/shape.py`, `scripts/run_shape.py`: shape and defect statistics.
- `scripts/momentlp.py`: moment LP with the Blokhuis–Brouwer row.
- `scripts/firstmoment.py`: first-moment heuristic.
- `data/`: scan, verification outputs, minimum-size local-search witnesses `ls_p*_C*_s*.txt` (index form: affine (x,y) →
  x·p+y, (1:m:0) → p²+m, (0:1:0) → p²+p).

## 6. TRIED_LOG entry draft

```
### W42-loweredge-2p — Lower-edge lemma "no (1..C)-set with |S| ≤ 2p+K(C)" at primes (Blokhuis + 1-mod-p stability)
- **Wave / dir:** wave 42, `2026-12-13_wave42_loweredge_2p/` (memo.md; scripts/plane.py, verify_c5.py, verify_file.py, verify_homog.py, ls_min.c, run_scan.sh, sat_cap.py, char3.py, shape.py, run_shape.py, momentlp.py, firstmoment.py; data/)
- **Direction:** NO (partial theorem attempt) + data
- **Method & exact parameters:**
  - Reduction to minimal blocking subsets; general-C moment identity Σ(C−x)(x−1) and its root σ_C p; moment LP with the Blokhuis–Brouwer row (p ≤ 211, C = 4, 5, 6, 8).
  - Prop D: Σ(x−k)² = (b−k(p+1))² + p(b−k²), so δ_k ≥ that/C²; compared with the Szőnyi–Weiner Thm 1.1 threshold √(q/2)(q+1) (arXiv:1901.09649, statement read).
  - Calibration on the char-3 two-graph sets S_A at q = 9, 27 (loads, minimality, mod-3 defect).
  - Independent re-verification of the repo witnesses (W16-cap5data, wave-34 c5 files, q7/q11/q13 sets).
  - Tabu local search for minimum size at p = 17..53, C = 6, 7, 8, 10 (30 s each).
  - Size-capped CNF with CaDiCaL 3.1.0 (calibration only).
  - Independent-lines first moment at s = 2p, 2p+7.
- **Outcome:**
  - KILL met from repo data alone (W16-cap5data, W3-sporadic; review): witnesses down to 2p−7 at p = 19, 29, 41, namely (p,C,|S|) = (19,6,31) I31, (29,6,51), (41,7,75), plus (19,5,33 = 2p−5), (13,5,21 = 2p−5), (23,6,48 = 2p+2), (37,5,77 = 2p+3). By monotonicity in C: p0(C) > 37 for C ≥ 5 (K ≥ 3), > 29 for C ≥ 6 and > 41 for C ≥ 7 (K ≥ −7). The (29, 6, ≤ 65) clause is decided (SAT, 51 points).
  - Exact minima: 12 at (7,4) (BBW / dual Hesse); 21 at (11,4) (repo certificate); 21 = 3(p+1)/2 at (13,5) (repo set PG2_13_cap5_s21; the known BBW 2003 §5.3 sporadic set, PRIOR_ART.md).
  - SOLID: Prop D and Cor D1 (proof corrected in review): for p ≥ 2C⁴, every subset of size ≥ p+1 of a bounded-load set has > √(p/2)(p+1) lines not k mod p for every k, so Szőnyi–Weiner stability (Thm 1.1, q > 17) never applies. A uniform generalisation of W1-A05 Prop V; same conclusion as W28-p1 and W37-mine-blocking B11 (class H3). Char-3 calibration (overlaps the sibling W42-szonyi-weiner-defect): S_A at q = 27 has 79 < 103 lines not 1 mod 3 (load 4 ≡ 1).
  - SOLID at p = 61, 101, 211 (computed): the BB tangent row adds nothing to the moment LP; for C ≥ 5 counting stops at 1.5p (σ_5 ≈ 1.38).
  - DATA: local search (one seed, 30 s) is weak; its growing excess over 2p is an artefact. SAT calibration (17, 6, ≤ 34, known SAT) was UNKNOWN at 80 s. Near two-graph shape: the best external R has 1–2 lines of load ≥ 3 through it (6–8 at p = 29, 37).
  - HEURISTIC: random-level sets at 2p+K vanish only beyond p ≈ 53–73.
  - ROUTE TO PROOF: no.
- **Why it stopped:** the finite lemma is false (KILL). For the asymptotic form, the prime inputs act only below 1.5p (Blokhuis) or at defect O(p^{3/2}) (stability, void by Prop D). The missing step "bounded loads ⇒ structure" reappears at the lower edge.
- **Untried variants:**
  - Exact minimum at (17,5) and (19,5) (≥ 27, 30 by Blokhuis; ≤ 33).
  - Weighted F_p-multisets on S that are near k mod p (outside Prop D).
  - A "lower edge ⇒ near two-graph centre R" lemma (min_R #lines ≥ 3 through R bounded) as a structural target.
  - Structured (group-invariant) searches at 2p+O(1) for p = 41..101 to test whether LE(5, K) can hold beyond the random-level range.
```
