# Wave 64 — adversarial review of the central-case notes (double_defects … strata)

Date 2026-12-14. Branch `dev`. Task: check every claimed theorem of ten files of the external notes
(research/alteration, bf806bc): `double_defects.md`, `triple_defects.md`, `square_cost.md`, `deficit.md`,
`upper_repair.md`, `mixed_packing.md`, `mesoscopic.md`, `pencil_removal.md`, `local_tail.md`, `strata.md`.
Read-only copy: `/tmp/claude-0/s/421344227245/scratchpad/ext_bf806bc/notes/` (nothing there was modified; the
companion `.py` files were read, not executed — they need the author's stored sets).
Literature anchor (cite in any write-up): Asgarli–Ghioca–Yip, arXiv:2510.15332, Des. Codes Cryptogr. 94 (2026) 217.

Labels: **PROVED** (re-derived line by line here), **SKETCH** (outline re-derived, some cited statement or detail not
verified), **HEURISTIC**, **NUMERICAL**, **FALSE**. Verdicts: CORRECT / GAP_FIXABLE / GAP_SERIOUS / FALSE / UNCHECKED.

Scripts (`python3 -B`, in `scripts/`; outputs in `out/`): `gen_sets.py` (SAT generator, 836 sets),
`tests_sets.py`, `fourier_check.py`, `ineq_checks.py`, `nonprime.py`, `sat_extra.py` (+ `sat_extra_lib.py`),
`sat_centre7.py`, `sat_weighted.py`, `gen16.py`.

## 0. Bottom line

1. **No false theorem found.** The polynomial core of the chain (grid expansion in U = X^p − X, V = Y^p − Y, the
   directional resultant, squared multiplicities, the residue endgame) was re-derived for double_defects §1–3,
   triple_defects, square_cost, deficit, upper_repair §1–3, pencil_removal. Every exact finite statement that could
   be extracted was tested on 836 (1..4)-sets (q = 4, 5, 7, 8, 9, 11), four cap-5 witnesses (13, 13, 17, 19), the
   char-3 sets S_A(27), S_A(81), and by targeted SAT searches: no failure at primes.
2. **Everything is asymptotic with non-explicit or astronomically weak error terms.** None of the headline
   inequalities is informative at any p where a (1..4)-set is known (p ≤ 11): D ≥ 5p/2 − O(√p) is vacuous for
   p ≤ 23 with the constants of the proof (worst case z ≈ 6p; also vacuous at p = 7 with the actual z); triple_defects (1) is vacuous for p < 1415 (threshold p²/2000000);
   square_cost's (3/4 − o(1))p is **numerically violated at p = 7**: a (1..4)-set of PG(2,7) with s = 17 = 2p+3,
   D = 22 = 3p+1 and t₂ = 4 < 3p/4 = 5.25 exists (§3.3). This is data, not a refutation.
3. **Scope is cap 4, one residue class, and it does not reach a contradiction.** The strong statements need
   s ≡ p+1 (mod 3) *and* p ≡ 1 (mod 3) (cubic character). For p ≡ 2 (mod 3), class C stays essentially open:
   at q = 5 a class-C set at the exact centre (s = 12, D = 16) with t₂ = 0 exists, and the stored p = 11 witness
   is class C with t₂ = 0, z₀ = 28 uncovered exterior points. The chain ends with an interval
   0.2713 ≤ z₂/p² ≤ ab/3 ≤ 3/4 that the notes themselves show cannot be closed by first and second moments.
4. **No silent use of the false class-C statement of defect_deletion.md, and none of negative_concentration.md**
   (§5). External dependencies of the ten notes: `divisible.md` §2 (double_defects §4, strata §1–5) and
   `conic_mixing.md` (strata §6) only — both outside this review, so those parts are UNCHECKED/conditional.
5. **Primality is genuinely used** (not only characteristic ≠ 2, 3), at one step: "a polynomial of X-degree < p
   dividing its X-derivative is constant in X" (invariant factors are pencils or dual curves). Over F_{p²} the
   lemmas are false: unions of 2 or 3 disjoint Baer subplanes violate deficit Theorem A (3) at q = 25, 49
   (verified, §4). The Fourier bound z T² ≤ 4q t₁ needs only q ≡ 1 (mod 3); the moment/residue statements need
   only 3 ∤ q; the Stevens–de Zeeuw step needs large characteristic only.
6. **The "moment barrier" of mixed_packing §2 is correct as stated** (LP-certified here, §6), with three
   qualifications: it is the balanced case only, it concerns the relaxation "support + first two moments" only,
   and the lower endpoint 1/3 is approached only by laws with unbounded multiplicities (with N ≤ K the LP minimum
   is 1/3 + 7/(12(K/2 − 1))) — which is exactly what mesoscopic/pencil_removal/local_tail then attack.

## 1. Verdict table

| # | Note, claim | Verdict | Label | One-line reason |
|---|---|---|---|---|
| 1 | double_defects §1: Z ∩ S = ∅, z T² ≤ 4p t₁ (q ≡ 1, s ≡ q+1 mod 3) | CORRECT | PROVED + NUMERICAL | re-derived; valid for every q ≡ 1 mod 3; lift, coset constancy and energy checked on 152 sets (q = 4, 7) |
| 2 | double_defects §2: double-cover lemma (D ≥ 5p/2 − O_K(√p) or two nearly full pencils) | CORRECT | PROVED (asymptotic) | all five factor cases re-derived; prime field needed; false over F_{p²} |
| 3 | double_defects §3: D ≥ 5p/2 − O(√p), \|s − 2p − 5/2\| ≤ √p + O(1) (p ≡ 1, class C) | CORRECT | PROVED (asymptotic) | both pencil cases re-derived; O(√p) ≈ 12√p, vacuous for p ≤ 23, two-pencil exclusion needs p ≳ 10⁴ |
| 4 | double_defects §4: D_Y ≤ D − 2p + O(√p); complete-cubic bound (2) | UNCHECKED | SKETCH | rests on the projection estimate of divisible.md §2 (not reviewed); the counting on top of it is right |
| 5 | triple_defects (1): h > p²/2·10⁶ or m ≥ 7p/2 − (9/2)√(2(h+s)) | CORRECT | PROVED (asymptotic) | re-derived incl. repeated lines (corank ≥ a) and repeated centres; vacuous for p < 1415 |
| 6 | triple_defects consequences (colour patterns, (2), p/2 − O(√p) per colour at s = 2p+3, §5 matchings) | CORRECT | PROVED | residue bookkeeping exact (tested on all sets); König / maximal-matching steps fine |
| 7 | square_cost (2): resultant divisible by ℓ^{a²} | CORRECT | PROVED | intersection multiplicity ≥ product of multiplicities; exact weighted test at p = 5, 7 (§3.5) |
| 8 | square_cost Result 1: t₂, t₃ ≥ (3/4 − o(1))p (C = 4, c = 0, z = o(p²), D = 3p+o(p)) | CORRECT | PROVED (asymptotic) | (3) re-derived for r = 1, 2, 3; at p = 7 the constant is not attained (t₂ = 4 < 5.25) |
| 9 | square_cost Results 2–4, §5 (general C under hypothesis (1); c ≠ 0: a + ν ≥ 3p/8) | CORRECT | SKETCH | re-derived; conditional on D = (3+o(1))p, which for C ≥ 5 is an assumption, not a consequence |
| 10 | deficit Theorem A, finite form (3), (1), (2), α ≥ 3/2 | CORRECT | PROVED + NUMERICAL | re-derived; e = 0 is the Blokhuis / Ball multiple-blocking bound (already in TRIED_LOG: W28, W37); violated at q = 9, 25, 49 as it must |
| 11 | deficit Theorem B (6z₀+z₂, 3z₁+z₂ ≥ p²/18; 9/98 variant) | CORRECT | PROVED (asymptotic) | three-pencil endgame re-derived |
| 12 | deficit §4: z₂ ≥ (9/128 − o(1))p² | CORRECT | PROVED (asymptotic) | uses #8; all four factor patterns re-derived |
| 13 | upper_repair (1), (2): z₂/p² ≤ ab/3, ≤ 3/4 | CORRECT | PROVED | Cauchy–Schwarz with exact moments; ab/3 is not the moment optimum off balance (LP with N ≤ 120: 0.534 vs 0.5625 at b = 3/4) |
| 14 | upper_repair (3): two pencils carry ≤ (2 − λ₀)p = 1.90284p defects | CORRECT | PROVED (asymptotic) | both cases re-derived; "agree" case uses #8 |
| 15 | upper_repair (4) weighted obstruction, §4 disjoint sections | CORRECT | PROVED (asymptotic) | re-derived; sharp at α = 3/2 (doubled blocking set); exact t = 2 analogue SAT-tested (§3.5) |
| 16 | mixed_packing §1: Z ≥ max(…) ≥ 149/576 | CORRECT | PROVED | pointwise inequalities verified for N ≤ 400, moment algebra symbolic |
| 17 | mixed_packing §2: moment barrier [1/3, 3/4] | CORRECT (as stated) | PROVED + NUMERICAL | both laws verified exactly; LP reproduces the endpoints; see qualifications in §6 |
| 18 | mixed_packing §3: packing theorem via LP duality + Kahn | GAP_FIXABLE | SKETCH | duality/rounding re-derived; the cited fractional-matching theorem (Keevash Thm 5.17) not verified offline |
| 19 | mesoscopic §1: Z ≥ b₀/3 = 0.27128 | CORRECT | PROVED | inequalities and algebra verified |
| 20 | mesoscopic §2: (1), 4/9 of the mass at K ≤ N ≤ p^{3/7+ε} (balanced endpoint) | CORRECT | SKETCH | exponents re-derived; Stevens–de Zeeuw Thm 3 quoted from memory (hypotheses match), conditional on saturation |
| 21 | mesoscopic §3: disjoint low/high pairs meeting in E | CORRECT | PROVED | random sampling argument; valid in every PG(2,q) |
| 22 | pencil_removal: Σ N(P_i) ≤ 4/3 p; 13/9 | CORRECT | PROVED (asymptotic, conditional on saturation) | inequality (1) and both convexity cases re-derived; q = 2 excluded by the prime-field step |
| 23 | local_tail §1: Z ≥ x* = (9 − √33)/12 | CORRECT | PROVED | exact arithmetic in Q(√33), §3.6 |
| 24 | local_tail §2: Z ≥ 1/3 + \|F\|/(6Kp) | CORRECT | PROVED + NUMERICAL | exact line inequality tested on every defect line of 278 class-C sets (q = 4, 5, 7, 8, 11) and 30 sets at q = 9 |
| 25 | local_tail §3 (2), balanced case | CORRECT | PROVED (conditional on saturation) | re-derived |
| 26 | local_tail §3 unbalanced case, §4 (3) | CORRECT | SKETCH (conditional on saturation) | outline re-derived: T_L ≥ (a − 2)p resp. (2 − b)p/3 > p/6; maximum pencil ((1+t)/(1−t))(2 − 2b*)p = 2p/3 checked numerically; the uniform strict loss at N ≥ 5 taken from the completed square |
| 27 | local_tail §5 | CORRECT | PROVED | Markov on the cube sum |
| 28 | strata (1), (2), table | UNCHECKED | SKETCH | local inequalities, cross moment and the three table rows verified; the stratum estimate is divisible.md |
| 29 | strata §6: at most one rich conic if A > C − 4/3 | UNCHECKED | SKETCH | algebra re-derived; inputs = conic_mixing chord lemma (SKETCH in wave 63) with "4 → C", and divisible.md |

"Asymptotic" means: the statement is of the form "for p ≥ p₀" or "− o(1)" with p₀ / o(1) not made explicit by the notes.

## 2. Details per note

### 2.1 double_defects.md

*§1 (PROVED; no primality).* Pencil sums: Σ_{L∋P}(y_L − 1) = s − q − 1 + q·1_S(P). With s ≡ q+1 and q ≡ 1 (mod 3) the
defect labels sum to 0 off S and to 1 on S, so Z ∩ S = ∅, a covered exterior point is on ≥ 2 defects, and a point
of Z is on T = q + 1 − (s − q − 1)/3 tangents. The lift w = χ(∏ l_M^{y_M − 1}) has degree ≡ 1 (mod 3), mean zero,
‖w‖² = (q − 1)z. On the plane above a tangent L at x the product is const · λ_x · (cube), so w is constant on the
nonzero entries of each coset of ⟨x⟩ and each such coset has z_L nonzero entries; the averaging operators P_x keep
the frequencies orthogonal to x, each nonzero frequency is kept by ≤ 4 points of S. Hence Σ_L z_L² ≤ 4qz and
zT² ≤ 4q t₁. All steps hold in F_q for any q ≡ 1 (mod 3). `fourier_check.py` verifies (i) ‖w‖², mean; (ii) coset
constancy and counts on every tangent; (iii) Σ_x‖P_x w‖² ≤ 4‖w‖² on all class-C sets at q = 4 (75) and q = 7 (77):
no failure, worst ratio 0.82.
Caveat (NUMERICAL): at these q the consequence zT² ≤ 4q t₁ is weaker than the trivial Σ z_L² ≤ zT + z(z − 1)
(z ≤ 6 there), so the sets test the mechanism, not the strength. The inequality also holds on all class-C sets at
q = 5, 8, 11 where it is not claimed (same trivial reason).

*§2 Lemma (PROVED; prime field).* H = B²·∏ℓ vanishes doubly on the grid ⇒ H = Q(X,Y,U,V), Q a binary quadratic form
with coefficients of degree ≤ k = D + 2e − 2p (triangular basis X^iY^jU^aV^b; first derivatives kill a + b = 1).
On a selected line with direction (a,c), (U,V) = (τ^p − τ)(a,c), so some factor R(X,Y,a,c) vanishes on it, and so
does W = uR_X + vR_Y; Res_{u,v}(R,W) has degree ≤ (r+1)j + r(j−1). R | W forces W = 0 (degree), and then
R(X, mX + t, 1, m) has zero X-derivative and X-degree < p, hence R = F(u, v, uY − vX) — **this is the only place
where p prime (rather than q) is used**. Cases: no invariant factor D ≤ 5k; one invariant quadratic impossible;
invariant + non-invariant linear k ≥ p/2 − e − 1/2; two invariant linear ⇒ two rational centres with ≥ p − 2e − 1
lines. All correct. Explicit form: D ≥ 5p/2 − 3e − 1/2 unless the two centres exist, e = ⌊√(2·#exceptions)⌋.

*§3 (PROVED).* With exceptions S ∪ Z (|S ∪ Z| ≤ 8p + o(p), so e ≈ 4√p): same predominant load ⇒ ≥ p²/2 exterior
points on exactly two defects of equal label (residue ≠ 0); opposite loads ⇒ all but O(√p) points of S have
residue 1 + 2 = 0 from the two pencils and the ≤ p/2 + O(√p) other defects cover ≤ 3p/2 + O(√p) of them. Correct.
The error term is explicit in principle: ≈ 12√p for the first alternative (so the bound is negative for p ≤ 23),
and the two-pencil exclusion needs (number of exceptional lines)·4 < p/2 − O(√p), i.e. p of order 10⁴ or more
(HEURISTIC estimate of the constants). At the only testable primes: p = 7 class C has D ∈ {16, 19, 22}
(5p/2 = 17.5); p = 13 has no (1..4)-set at all (c(13) = 5).

*§4 (UNCHECKED).* (1) and (2) use the off-curve projection estimate of `divisible.md` §2 (full symmetric pencil
monodromy for all but O(1) centres; a Pirola–Schlesinger-type statement in large characteristic). Given that, the
count "(D − D_Y)μp ≥ 2|E| − O(p)" is right. Not reviewed further.

### 2.2 triple_defects.md

*Theorem (1) (PROVED).* H = B³G, cubic form Q with base degree ≤ k = m + 3e − 3p < p. deg R* = rp + j exactly
(leading monomials X^{a + p(r−i)}Y^{b + pi}, a + b = j < p, cannot cancel). Repeated lines: Y^a | R* ⇒ Y^{a−i} | R_i
for i < a (coefficient comparison mod Y^a, V ≡ −Y, distinct powers of U separated because j < p) ⇒ R, W ∈ (Y,v)^a
⇒ the Sylvester matrix has corank ≥ a mod Y ⇒ Y^a | Res. So rp + j − 3e ≤ (2r+1)j, j ≥ p/2 − 3e/2,
m ≥ 7p/2 − 9e/2. Invariant factors: degree 2, 3 dual curves have ≤ (r−1)(p+1)+1 rational points, multiplicity > 1
only at singular points; three pencils leave ≤ p/2 + 3e outside defects, ≤ 36e + O(√p) exceptional pencil lines,
and the residue on S (c + p ≢ c) fails for ≥ 2p − 3p/2 − 153e − O(√p) > 0 points since e ≤ p/900. Correct.
The threshold p²/2000000 makes the unit-weight statement empty for p < 1415.

*Consequences (PROVED).* Colour patterns: c ≠ 0 ⇒ an exterior point on ≤ 2 defects is private to one red line or
on exactly two blue lines; c = 0 ⇒ it is on 0 or on one line of each load (tested on all 756 sets with 3 ∤ q:
no failure). (2), the p/2 − O(√p) bound at s = 2p+3 (p ≡ 1 mod 3; uses 2.1 §1 for z ≤ 6p), and §5 are correct.
The explicit O(√p) is (9/2)√(2(z+s)) ≈ 18√p: "t₂, t₃ ≥ p/2 − O(√p)" is negative for p < 1300.

### 2.3 square_cost.md

*(2) (PROVED).* Both R and W have multiplicity ≥ a at (Y, v) = (0, 0) over k(X); the order of the homogeneous
resultant at Y = 0 is the sum of the intersection multiplicities over Y = 0, hence ≥ a². The note's Sylvester
valuation count gives the same.

*Result 1 (PROVED, asymptotic).* B = smaller load class covers the mixed-pair graph; weights 2 on B; k = b + o(p).
At most one non-invariant factor; with it, n₂ ≥ b − u₀ − (k − j) and rj ≥ rp/2 + n₂ − o(p) give
(r−1)j ≥ rp/2 − u₀ − o(p): r = 1 needs u₀ ≥ p/2, r = 2 needs u₀ ≥ p − j ≥ p/4, r = 3 (u₀ = 0) needs j ≥ 3p/4.
A nearly full pencil has predominant class ≠ B (else |B| ≥ p − o(p)), so u₀ = o(p); three pencils die by the
residue on S. Correct. Hypotheses: C = 4, D = 3p + o(p), s ≡ p+1 (mod 3), z = o(p²) — the last one is proved only
for p ≡ 1 (mod 3) (2.1 §1), and fails at small q ≡ 2 (q = 5, s = 9: 6 of the 22 exterior points are uncovered; q = 11, s = 21: 28 of 112).

*Results 2–4, §5 (SKETCH, CORRECT).* The order-m character generalisation (z T² ≤ C p t₁ for p ≡ 1 mod m,
s ≡ p+1 mod m) is right (degree ≡ p ≡ 1, multiplicities ≡ 0 off the contact point). The exclusion of three
pencils for C ≥ 5 (3θ − 2θ² < 1 for θ ≤ (3 − √5)/2; three labels −1 do not sum to 0 mod m ≥ 4) is right.
All of it is conditional on D = (3 + o(1))p, which the moments do not give for C ≥ 5 (the note says so).
§5 (c ≠ 0): 3p + j + 2(j − o(p)) ≤ 7j ⇒ j ≥ 3p/4 ⇒ a + ν ≥ 3p/8 under the concurrency hypothesis. Correct.

### 2.4 deficit.md

*Theorem A (PROVED).* Dualise; A of degree e = ⌊√Σ d(d+1)⌋ raises grid multiplicities to t; invariant factors
need e_R ≥ p + 1 − C (pencil) or ≥ p − r (dual curve), excluded by e < p − max(C,t); every non-invariant factor
gives j ≥ p/2 − e_R/(2r); one factor ⇒ (3), several ⇒ k ≥ p − e/2. Correct. With e = 0 this is the lower bound
for t-fold blocking sets without large line sections (Blokhuis for t = 1; Ball's multiple-blocking bound — used
in TRIED_LOG rows W28-p6-cap4prime, W37-recombine, W55-D3-lemma); the deficit-tolerant form with e > 0 and its
corollary (2), t₁/p² ≥ (8/25)(5/2 − α)₊², were not found in TRIED_LOG / literature read (closest: the
defect-tolerant Lemma T of W37/W40; relation not checked).
Tests: t = 1 holds on all 431 prime sets; t ≥ 2 is vacuous on every stored set because e ≥ p − max(C,t)
(many tangents); SAT: no double blocking set of PG(2,5) of size ≤ 12 (with or without the cap), none with cap 3,
t₁ ≤ 1, s ≤ 11 (`out/sat_extra_a.txt`; p = 7 instances exhausted the budget: UNKNOWN). Cap-5 witnesses:
t₁/p² = 0.42, 0.69, 0.32, 0.34 against 0.023, 0.137, 0, 0 (p = 13, 13, 17, 19) — satisfied with a wide margin,
and (2) is empty as soon as α ≥ 5/2 (p = 17, 19).
The "separation from the moments" example (α = 49/20, loads 2, 7, 8) is arithmetically right.

*Theorem B and §4 (PROVED, asymptotic).* e² ≤ 12z₀ + 6z₁ + 2z₂ + O(p), k = e + o(p). A non-invariant factor forces
e ≥ p/3; three pencils with l ≤ e + 3 < p/3 missing directions lead to "every exceptional pencil line has a point
seeing only predominant lines elsewhere", hence no exceptions, hence the residue contradiction on S. For §4:
e < 3p/8 leaves only "two pencils + one non-invariant linear factor", l ≤ 3e − p < p/8; opposite labels give
z₂ ≥ p²/2 − (5/2)lp ≥ 3p²/16; equal labels give ≤ 6l + o(p) < 3p/4 lines of the other label, contradicting
square_cost Result 1. Correct.
Small-q data (not tests, `out/tests_sets.txt`): at p = 7, s = 17: z₂/p² ∈ [0.18, 0.39]; (6z₀ + z₂)/p² ≥ 0.43.

### 2.5 upper_repair.md

*(1), (2) (PROVED; no field hypothesis beyond 3 ∤ q for "mixed").* F = K exactly on mixed pairs, E F² = K + o(1),
K = 3/(ab) when a + b = 3 (symbolic check). (2): E(r + u − 6)² = 12.
*(3) (PROVED).* Opposite labels: N ≤ binom(N,2) + RB on residue-0 points (checked for N ≤ 400), +1 on the
≤ 2λp² bad points, so 1 + λ ≤ (3/4)(1 + λ)² + 2λ, i.e. 3λ² + 10λ − 1 ≥ 0. Equal labels: ≤ 6λp lines of the other
label against Result 1. Data: max two-pencil sum / q = 1.86 (p = 7 centre), 1.62 (q = 8), but 2.0–2.5 at q = 4, 5.
*(4) (PROVED, asymptotic).* One non-invariant factor of full degree t, Σa² ≥ 3L − 2αp, (2t+1)j ≥ Σa²,
k ≥ j ⇒ (t − 1)β ≥ t(t + 1/2 − α). Sharp at α = 3/2, t = 2 (a doubled blocking set of size 3p/2 has β = 3/2).
Exact finite analogue derived here for t = 2, e = 0 (PROVED, same argument): *p ≥ 3 prime, S with at most p − 1
points on every line, weights in {1,2}, every line of weight ≥ 2 ⇒ n ≥ 3p or n + s ≥ 5p + 1.* Proof: project from
a point off S; G = Q(X,Y,U,V) with base degree ≤ k = n − 2p; if k < p: an invariant linear factor would put p or
p + 1 collinear points in S, an invariant quadratic factor has ≤ p + 1 rational lines, all simple; two
non-invariant linear factors need j₁ + j₂ ≥ p + 1 > k; one non-invariant quadratic factor gives
5j − 2 ≥ Σa² ≥ 3(2p + j) − 2s and n − 2p ≥ j. SAT search for a violation: §3.5.
*§4 (PROVED).* Greedy by nondecreasing load; a skipped line gains ≥ A − (its load) at the meeting point.

### 2.6 mixed_packing.md, mesoscopic.md, pencil_removal.md, local_tail.md

All pointwise inequalities were checked on the support {N ≥ 2, R ≡ B mod 3}, N ≤ 400 (local_tail: N ≤ 60 in exact
arithmetic), with the stated equality cases; all moment evaluations were checked symbolically
(`out/ineq_checks.txt`). Constants confirmed: 149/576; b₀/3 = 0.27128378; x* = 0.2712864461;
λ₀ = 0.0971675; strata table 5/12, 71/96, 3/8, 3/4, 277/720, 2149/2880.

*mixed_packing §3 (SKETCH).* LP dual: Σ v_L = O(p^{3/2}) ⇒ all but O(p^{7/4}) lines have v_L ≤ p^{−1/4}; the
rounding w_x = 1 + ⌊(t−1)min(1, u_x/(1 − p^{−1/4}))⌋ raises those sections to t (Σ of floors > t − 1 − j); then
upper_repair (4). The integral step quotes a fractional-matching theorem (pair codegree o(1) ⇒ almost perfect
integral matching) that could not be re-read offline; the padding to uniformity k = max(2, t − 1) looks right.

*mesoscopic §2 (SKETCH).* Σ(18I − 36 + 9N + (R − B)²) = (18Z − 6 + o(1))p² with nonnegative summands off O(p)
points ⇒ Σ_{N≥5}N = o(p²), proportions 1/3, 1/3, 1/3 at N = 2, 3, 4, tail factorial moment 7/3. Large centres:
J² ≤ D(J + M²) ⇒ J ≤ (3 + o(1))p, N ≤ 2p/3 ⇒ ≤ 17/9. Dyadic classes in [p^{3/7+ε}, p^{0.51}]: the exponent
bookkeeping (M k² ≪ p^{11/4}k^{−7/4}) is right; the hypotheses M^{7/8} < D < M^{8/7}, M^{−2}D^{13} ≪ p^{15} match
Stevens–de Zeeuw Thm 3 as remembered (not re-read; needs large characteristic, not primality).
Note that points of S can carry a positive share of Σ N² (up to 6p²); the argument does not need otherwise.

*pencil_removal (PROVED).* (1) 7/3 ≤ Σx_i² + n² − max(0, 2(n − 1)) (residual integer multiplicities satisfy
M(M − 1) ≥ 2(M − 1)); q > 2: 2q/3 + (3 − q)² < 7/3; 4/3 < q < 2: 7/3 − 4u/3 + 2u² < 7/3; q = 2: p + o(p) lines
covering all but o(p²) points once ⇒ a nearly full pencil (prime-field step), against N ≤ 2p/3.

*local_tail §2 (PROVED + NUMERICAL).* For every defect line L of a class-C set,
Σ_{P∈L}H(P) ≥ 9(D + q − 4(q+1)) + 3Σ_L g − 2y_L (H ≥ 9(N − 4) + 3g at exterior points since g ≡ 0 mod 3, also
at uncovered points where both sides are −36; g² − 3g ≥ −2 on S). Tested on every defect line of every class-C
set at q = 4, 5, 7, 8, 11 and on the q = 9 sets with s ≡ 1 (mod 3): minimum slack 0, no failure.
§3 balanced case re-derived (|Σ_L(M − 2)| ≤ 3T_L + o(p), T_L ≥ p/6, Cauchy with Σ_{N≥K}N² = (3 − 2Z)p²).
§3 unbalanced case and §4 (SKETCH): joint equality of the two tests of §1 only at (1,1), (3,0), (2,2), so at
saturation Σ_{N≥5}N and Σ_{N≥5}(B − tR)² are o(p²); blue lines: Σ_L(R − 2) = (a − 2)p with nonpositive terms below
five, so T_L ≥ (a − 2)p ≈ 0.186p; red lines: T_L ≥ (2 − b)p/3 ≈ 0.395p; the maximum-pencil computation on a
typical blue line through a large centre gives ((1+t)/(1−t))(2 − 2b*) = 0.6667. Outline correct; the uniformity
of the loss for N ≥ 5 was not re-derived beyond the completed-square formula.

All of mesoscopic §2, pencil_removal and local_tail §3–4 are **conditional on saturation** (Z → 1/3 with a, b → 3/2,
or Z → x*). Nothing shows saturation occurs or fails; these are structure theorems about a hypothetical extremal
configuration, two steps removed from any (1..4)-set.

### 2.7 strata.md (UNCHECKED)

Verified: U = 2T² + WT ≥ 0 off S; on J = 1: U ≥ 21(4 − N − 2·1_{N=2}) − 3(1 − K) (only N = 3 matters);
E U = 2(3 + c²) + α + cf; the table. Not verified: E_j N = (3 − α + j)μ_j − e_j, i.e. equidistribution of the
strata J = j on every line off Y, from divisible.md. §6: (3) follows from "average residual load on S-chords of a
conic = A − a" (chord lemma of conic_mixing with 4 replaced by C: plausible, not checked) and Σ(y − 1)(C − y)/p²
→ Ag − C. Consistency check: for C = 4, A = 2, g = 2 it gives a³ ≤ 0, i.e. no rich conic, in agreement with
conic_mixing.

## 3. Exact tests

### 3.1 Sets
SAT (pysat/CaDiCaL, same generator as the wave-63 conic review, 25 solutions per size) plus stored witnesses:
q = 4: 200, q = 5: 200, q = 7: 230 (incl. `results/q7_cap4.txt` and four `results/test_sets`), q = 8: 125,
q = 9: 80 (control), q = 11: 1 (`results/q11_cap4.txt`). Stored in `out/sets.json`. q = 16: no set found
(s = 32, 35, 38; 800 s each; UNKNOWN). p = 13: none exists. Cap-5: `results/q13_cap5*.txt`, `q17_cap5.txt`,
`q19_cap5.txt`. Char 3: S_A(27), S_A(81) (s = 54, 162).

### 3.2 Results (`out/tests_sets.txt`, `out/fourier_check.txt`) — NUMERICAL
* Moment identity, pencil residues, colour patterns: no failure (all sets with 3 ∤ q).
* double_defects §1: no failure (q = 4, 7 claimed; q = 5, 8, 11 not claimed). z ≤ 6 at q = 4, 7.
* deficit Theorem A (3): t = 1 ok on all sets at q = 4, 5, 7, 8, 11 and violated by the 15 Baer subplanes at
  q = 9 (as it must); t ≥ 2 vacuous on all stored sets.
* local_tail §2 line inequality: no failure.
* Class C minimum D by q: q = 4: 7; q = 5: 10; q = 7: 16; q = 8: 10; q = 11: 28. (5q/2 = 10, 12.5, 17.5, 20, 27.5.)

### 3.3 The exact centre at small q (`out/sat_centre7_*.txt`, `out/sat_extra_b.txt`) — NUMERICAL
| q | s | D | class | min t₂ | min t₃ | q/2 | 3q/4 |
|---|---|---|---|---|---|---|---|
| 4 | 11 = 2q+3 | 13 | C, q ≡ 1 | 4 (exact) | 3 (exact) | 2 | 3 |
| 5 | 12 = 2q+2 | 16 | C, q ≡ 2 | **0** (exact) | ≥ 2, ≤ 4 | 2.5 | 3.75 |
| 7 | 17 = 2p+3 | 22 | C, p ≡ 1 | **≤ 4** | ≤ 6 | 3.5 | 5.25 |

Status of the bounds: q = 4 exact (UNSAT below). q = 5: t₂ = 0 is SAT; t₃ ≤ 1 UNSAT, t₃ ≤ 2, 3 UNKNOWN within the
budget, t₃ ≤ 4 SAT. p = 7: t₂ ≤ 4 SAT and t₃ ≤ 6 SAT; t₂ ≤ 3 and t₃ ≤ 5 UNKNOWN (870 s wall-clock limit reached
— the two status lines in `out/sat_centre7_t2_le3.txt`, `out/sat_centre7_t3_le5.txt` and the line in
`out/gen16_s35.log` were written by hand after the processes were stopped by the time limit, before they printed
anything). The 26-set random SAT sample at p = 7, s = 17 only showed min(t₂, t₃) = 6: sampling is biased, the
targeted search is what found t₂ = 4.

Witness at p = 7 with t₂ = 4 (loads: 22 tangents, 4 two-secants, 18 three-secants, 13 four-secants; z₀ = 2,
z₂ = 12, max N = 6):
(0,0,1) (0,2,1) (0,5,1) (1,1,1) (1,5,1) (2,6,1) (3,5,1) (4,3,1) (5,3,1) (6,1,1) (6,3,1) (6,4,1) (6,5,1) (1,1,0)
(2,1,0) (3,1,0) (4,1,0).
Reading: "t₂, t₃ ≥ (3/4 − o(1))p" has a genuinely positive o(1) at p = 7; the q = 5 line shows that without the
character (p ≡ 2 mod 3) one colour can vanish at the exact centre, in agreement with the notes' own remark that
p ≡ 2, c = 0 "still allows many uncovered points" (z₀ = 28 for the p = 11 witness, which has t₂ = 0, D = 28).

### 3.4 Central data vs the asymptotic constants — NUMERICAL (not tests)
p = 7, s = 17: z₂/p² ∈ [0.184, 0.388] (claimed limit window [0.2713, ab/3]); (6z₀ + z₂)/p² ≥ 0.43 (≥ 1/18);
two-pencil sums ≤ 1.86p (≤ 1.903p). q = 4 (s = 11): (6z₀ + z₂)/q² = 0 occurs, two-pencil sum 2.5q.

### 3.5 Weighted double covers (`out/sat_weighted.txt`) — NUMERICAL
Statement of §2.5 (t = 2, e = 0): n ≥ 3p or n + s ≥ 5p + 1. p = 5, split by s = 9, 10, 11, 12 with (0,0,1) ∈ S,
(1,0,0) ∉ S fixed, hypothesis weakened to "no full line": all four instances UNSAT (2–9 s) — no violation.
The bound is not attained at p = 5 (n ≤ 14, n + s ≤ 26: UNSAT for s = 12, 13). p = 7 (s = 12..17): UNKNOWN
(110 s per instance). Together with the unweighted instances of §2.4 this is the only test with bite of the
resultant mechanism below p = 7; it is an exact check of the a² ≥ 3a − 2 accounting at p = 5.

### 3.6 Inequalities and constants (`out/ineq_checks.txt`) — PROVED by exact computation where stated.

## 4. Primality, characteristic, or nothing

| Statement | Needs | Evidence |
|---|---|---|
| moment identity; pencil sums | nothing | all q |
| residue colourings (c, labels mod 3), upper_repair (1)(2), mixed_packing §1 (as a function of b), mesoscopic §1, local_tail §1–2 | 3 ∤ q (plus the hypothesis z₀ = o(q²) where used) | tested q = 4, 5, 7, 8, 11; local_tail §2 also on q = 9 with s ≡ 1 mod 3 |
| double_defects §1, square_cost §2 character bound | q ≡ 1 (mod 3) resp. (mod m); no primality | tested q = 4, 7 |
| mesoscopic §3, local_tail §5 (sampling) | nothing | — |
| mesoscopic §2 dyadic step | large characteristic (Stevens–de Zeeuw) | — |
| double-cover lemma, triple_defects (1), square_cost (2)–(3), deficit A/B/§4, upper_repair (3)(4), pencil_removal q = 2 | **p prime** (X-degree < p ⇒ derivative argument) | violated over F_{p²}, below |
| double_defects §4, strata | large characteristic + divisible.md | not reviewed |

*Counterexamples over F_{p²} (PROVED classical fact + NUMERICAL, `out/nonprime.txt`).* k pairwise disjoint Baer
subplanes of PG(2,q), q = q₀², form a k-fold blocking set of size k(q + √q + 1) with loads ≤ k(√q + 1).
Verified at q = 9, 25, 49 for k ≤ 3. Then s − kq = k(√q + 1) < q/2 violates Theorem A (3) with e = 0: k = 1 at
q = 9, 25, 49; k = 2 at q = 25 (12 < 12.5), 49 (16 < 24.5); k = 3 at q = 49 (24 < 24.5). Dually, 2(q + √q + 1)
lines cover every point twice with no point on more than 2(√q + 1) of them: the double-cover lemma fails over
F_{q₀²} (2q + 2√q + 2 < 5q/2 − c√q for large q), and likewise the triple-cover theorem
(3q + 3√q + 3 < 7q/2 − c√q). So these steps separate F_p from F_{p²} even in large characteristic — unlike the
grid-type steps of wave 63 (review_grid), which only needed large characteristic.
At 3^r: S_A(27), S_A(81) satisfy (3) at t = 1 and make it vacuous for t ≥ 2; the residue arguments do not start
(3 | q), as in wave 63.

## 5. Dependency audit

* `defect_deletion.md`: not cited by any of the ten notes. The class-C statements here are proved independently
  and only for p ≡ 1 (mod 3). Combined picture for class C (s ≡ q+1 mod 3): p ≡ 1: D ≥ 5p/2 − O(√p)
  (double_defects, CORRECT asymptotically); p ≡ 2: **no lower bound** (q = 8: D = 10; q = 5: D = 10; consistent with
  the wave-63 finding). A summary that states "D ≥ 2q − O(√q) for q ≡ 2" or "t₂, t₃ ≥ (3/4 − o(1))p at the centre"
  without the residue of p would be FALSE/unsupported; the notes themselves keep the restriction
  (triple_defects §1: "This dichotomy includes p ≡ 2 mod 3" only for the alternative "z large or …").
* `negative_concentration.md`: not cited.
* `divisible.md` §2: double_defects §4, strata §§1–5, strata §6 (joint projection). `conic_mixing.md`: strata §6.
* Internal chain: double_defects §1 → triple_defects → square_cost → deficit §4 → upper_repair (3) →
  mixed_packing §1 (the value 149/576) → mesoscopic §1 → local_tail §1. double_defects §2–3 are used only
  through their method. pencil_removal → local_tail §4.

## 6. The moment barrier (mixed_packing §2)

Claim: in the balanced case, with only (i) support N ≥ 2, R ≡ B (mod 3) and (ii) E R = E B = Var R = Var B = 3/2,
Cov = 0, the value Z = P((1,1)) can be anything in (1/3, 3/4]. **CORRECT.** Both laws have the stated moments
(exact rational check). The LP "min / max P(1,1) subject to (i), (ii), N ≤ N_max" gives max = 3/4 for every
N_max ≥ 6 and min = 0.5278, 0.4500, 0.3981, 0.3640, 0.3483, 0.3407 for N_max = 8, 12, 20, 40, 80, 160, equal to
the note's law with k = N_max/2 (1/3 + 7/(12(k − 1))): the infimum 1/3 is not attained and needs multiplicity → ∞.
Qualifications (PROVED / NUMERICAL):
* It is a statement about one relaxation. It does not cover: third moments (not determined by D, t₂, t₃),
  line-by-line second moments (Σ_{P∈L}(N − 1) = D − 1 for *each* defect line — used by local_tail §2 to get
  Z ≥ 1/3 + |F|/(6Kp)), the points of S, or any geometry. The notes say this ("not a family of geometric examples").
* With bounded multiplicities the lower endpoint moves: N ≤ K forces Z ≥ 1/3 + 7/(6(K − 2)) (LP, K even, K ≥ 8).
  So "bounded pencils ⇒ Z ≥ 1/3 + c_K" is available from moments alone; the barrier lives entirely in points of
  unbounded multiplicity, where mesoscopic §2 and pencil_removal operate.
* Off balance the note's upper bound ab/3 is not the LP optimum (b = 3/4: LP max 0.534 < 0.5625; b = 1: 0.665 <
  0.667), and its lower bound max(…) is below the LP minimum (b = 3/4: LP ≥ 0.283 at N ≤ 120 vs 0.2587); the
  optimised lower bound of local_tail §1 (x* = 0.27129 at b*) is consistent with the LP (0.2817 at N ≤ 120,
  decreasing in N_max).

## 7. What is solid enough to build on

Solid (re-derived, tested where possible):
1. The **interpolation / directional-resultant lemma with squared multiplicities** (triple_defects §§2–4,
   square_cost (2), deficit §2): for n weighted lines in AG(2,p), p prime, raising all grid multiplicities to t
   with an auxiliary polynomial of degree e gives a binary form of degree t in (U,V) with base degree
   ≤ n + e − tp; non-invariant factors cost Σa² ≤ (2r+1)j; invariant factors are pencils or dual curves of degree
   ≤ t. This is a reusable prime-specific tool (a deficit-tolerant version of the Blokhuis/Ball method) and is
   false over F_{p²}.
2. **deficit Theorem A (3)** as an exact statement for every prime p > max(C,t), any cap C: usable for general C
   (the only item of the ten notes that says something for all C without a sparsity hypothesis, together with
   upper_repair (4) and mixed_packing §3).
3. **double_defects §1** (Fourier bound, any q ≡ 1 mod 3) and its order-m version.
4. local_tail §2 (exact line inequality) and the pointwise/moment inequalities.

Usable with care (asymptotic, constants not explicit): double_defects §3 (class C, p ≡ 1: D ≥ 5p/2 − O(√p)),
triple_defects (1), square_cost Result 1, deficit Theorem B/§4, upper_repair (3)(4), pencil_removal.

Do not build on without further review: double_defects §4 and strata (divisible.md), strata §6,
mixed_packing §3 integral step; and treat everything "at saturation" (mesoscopic §2, pencil_removal,
local_tail §3–4) as conditional structure theory.

Limits to keep in mind (unchanged from wave 63): cap 4 only for the residue statements; class C with p ≡ 2
(mod 3) is not constrained; no step produces a contradiction at the centre; the general-C statements
(Theorem A, upper_repair (4), packing) are constraints of Ball type, well below what NO_C would need.

Suggested TRIED_LOG rows: `W64-review-central` (this memo); `W64-deficit-A` (deficit-tolerant Ball bound,
exact, primes only, Baer counterexamples at q = 25, 49); `W64-centre7-t2` (p = 7, s = 17: t₂ = 4).
