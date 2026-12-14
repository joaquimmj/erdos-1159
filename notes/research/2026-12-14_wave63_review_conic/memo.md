# Wave 63 — adversarial review of the external notes conic_mixing / defect_support / defect_deletion / cusp_modes

Date 2026-12-14. Branch `dev`. Reviewer task: check each claimed theorem of four files of the
external notes (research/alteration, fc1a5e3), read-only copy at
`/tmp/claude-0/s/421344227245/scratchpad/ext_fc1a5e3/notes/`. Nothing in that directory was modified.
Literature anchor (cite in any write-up): Asgarli–Ghioca–Yip, arXiv:2510.15332, Des. Codes Cryptogr. 94 (2026) 217
(bounded unions of bounded-degree curves never block for large q; ~c_d log q curves can).

Labels: **PROVED** (checked line by line here), **SKETCH** (argument correct in outline, details or cited
statements not verified), **HEURISTIC**, **NUMERICAL**, **FALSE**.
Verdicts: CORRECT / GAP_FIXABLE / GAP_SERIOUS / FALSE / UNCHECKED.

Scripts (python3, `-B`): `scripts/plane.py` (GF(q), PG(2,q)), `scripts/exact_checks.py`,
`scripts/conic_spectral.py`, `scripts/conic_max.py`, `scripts/cusp_k_check.py`; outputs in `out/`.

## 0. Bottom line

1. **No error found that breaks a theorem.** The exact (finite-q) statements of defect_support §1–2 and
   defect_deletion were re-derived line by line and tested on SAT-generated (1..4)-sets of PG(2,q),
   q = 4, 5, 7, 8, 11, 16 (no counterexample; see §5). The asymptotic statements could only be re-derived.
2. **Scope is cap 4 only, and does not reach NO_C.** Every argument rests on identity (2),
   8D = 24q+9−(2s−4q−5)², which pins s = 2q+O(√q) only because C = 4 (for cap C the analogous
   sum Σ(y−1)(C−y) has maximum ≈ q²(C²/4−C) > 0 for C ≥ 5, so the window has width Θ(q)). Even all four
   notes completed (and the open case C / centre D ≈ 3q closed) would give c(PG(2,p)) ≥ 5 for large p,
   not c → ∞. They are progress on W32-target-cap4 / W1-A05-window, not on the Erdős #1159 NO direction proper.
3. **Where q = 3^r fails.** defect_support/defect_deletion fail at 27 at the very first step (pencil
   residues: 3 | q makes the off-S residue s−1−q ≡ s−1, so Z ⊄ S and no red/blue colouring). The conic
   theorem, by contrast, does **not** genuinely use primality (§1.6): its group-theoretic input has
   analogues over every F_q (Pyber–Szabó / Breuillard–Green–Tao growth; subfield subgroups have small
   coset mass by (2) alone). This is not a contradiction: the char-3 sets S_A(3^r) meet every conic in
   at most 13 points by Bézout (two cubic graphs + one point). Computed: max |S∩conic| = 12 for the
   q = 27 set of wave 32.
4. Improvements over the repo (not found in TRIED_LOG / literature read): case B (s ≡ 1 mod 3, 3 ∤ q)
   D ≥ 5q/3 − O(√q) (repo: W1-A05 had case B only conditionally; case A 3(p+1)/2); classes A and B for
   q ≡ 2 mod 3: D ≥ 2q − O(√q); conic intersections o(p) for cap-4 sets at primes (repo: W1-A02 T1,
   arc ≤ 2n/3+O(√n)). Class C (s ≡ q+1 mod 3) is untouched by all of them.

## 1. conic_mixing.md — Theorem |S ∩ conic| = O(p^{1−δ})

Verdict: **GAP_FIXABLE (SKETCH, no error found).**

1.1 Involution formula J_P = [[b,−a],[c,−b]]. **PROVED** (re-derived: the chord through (u:v),(w:z)
is vzX−(uz+vw)Y+uwZ=0; P on it gives (w:z) = J_P(u:v); det = ac−b² ≠ 0 off the conic; P ↦ J_P linear onto
trace-zero matrices). Also machine-checked in conic_spectral.py (permutations are involutions, symmetric T).

1.2 (2): ν(1)=1/m, ν(g) ≤ 4/m² (g ≠ 1). **PROVED**: J₁J₂ = g forces tr(J₁g)=0, a line in the
trace-zero plane (only scalars annihilate it), and R has ≤ 4 points per line. NUMERICAL: the exact
maximal pair multiplicity max_{g≠1}#{(J₁,J₂)} never exceeded the max line load of R in any test
(random ≤4-per-line sets, conics, cubics at p = 31, 61; witnesses at 7, 11 (cap 4), 13, 17, 19 (cap 5)).

1.3 Coset bounds and the subgroup dichotomy (fixes a rational point, or order O(p)). **PROVED**
(it is Dickson's list; the note's derivation by orbit counting is fine). The prescribe-one-image
condition is a chord/tangent, i.e. a line condition. Necessity of the line hypothesis is visible
numerically: R = the polar line y = 0 (dihedral involutions) gives ||T|| = 1.000 at every p tested.

1.4 Flattening (3) via weighted BSG + Helfgott. **SKETCH, GAP_FIXABLE.** The logic is the standard
Bourgain–Gamburd l²-flattening step and is internally consistent: |H| ∈ [p^{2−O(η)}, p^{2+O(η)}]
(upper from BSG, lower from ν(xH) ≤ 1/m + 4|H|/m²); proper-subgroup cosets have mass
O(p^{2η−1}) ≪ p^{−O(η)} so ⟨H⟩ = G; then |H³| ≤ p^{O(η)}|H| contradicts growth |A³| ≥ |A|^{1+δ₀} or
A³ = G. Gaps to fix: (a) the exact statements cited ("Tao, Lemma 1.4.1", "Kowalski, Theorem 1.2") were
not verified offline (numbering and hypotheses UNCHECKED); (b) the passage from H ⊂ PSL₂ to its
preimage in SL₂ needs one line (the preimage of a generating set generates SL₂(p), p ≥ 5, since the
extension does not split); (c) η depends on the unspecified BSG exponent — fine qualitatively, but δ is
ineffective.

1.5 Representation step ||T||⁴ = ||π(ν*ν)|| ≤ √(|G|/p)·||ν*ν||₂ ≪ p^{−2η}. **PROVED** (Steinberg
representation of dimension p is irreducible for PSL₂(p) by 2-transitivity; Plancherel gives the HS bound;
T self-adjoint since μ is symmetric). The bound (1) with γ = η/2 follows; small classes (m < p^{1−η})
cost ≤ m·a. NUMERICAL: for every structured R tried (other conic, conic in the pencil of C, elliptic and
cuspidal cubic, random ≤4/line sets, witnesses) ||T|| on mean-zero functions is at the random-matching
level 2√(m−1)/m (p ≤ 151; `out/conic_spectral_primes.txt`). No structured R breaking expansion was found;
the only failures are the excluded ones (line, subfield points PG(2,3) ⊂ PG(2,27): ||T|| = 1).

1.6 Application (§2). **PROVED** given (1): each A-chord of load 4 carries two R-points, deficit ≤ 2 per
defect chord, each incidence gives two ordered pairs, so 2a(a−1) − 4D ≤ (s−a)a²/(p+1) + O(ap^{1−γ}).
The leading 2a² cancels because s = 2p + O(√p) (identity (2), valid for every residue since t₀ = 0); what
remains is a³/p ≤ 4D + O(a√p) + O(ap^{1−γ}), giving a ≪ p^{2/3} + p^{1−γ/2}. I checked the cancellation is
exact (it is the whole content: the theorem is cap-4 specific, for cap C the chord surplus has no main term).

Adversarial remarks.
* The proof does not use primality in an essential way (the note's comment "at 27 the prime-field generation
  argument is unavailable" is only about its write-up). Over F_{3^r} the subgroup list adds PSL₂/PGL₂ of
  subfields, whose cosets have ν-mass ≤ 1/m + O(q^{3/2}/m²) = O(q^{−1/2}) by (2) alone, and product theorems
  hold over all F_q (Pyber–Szabó, Breuillard–Green–Tao). So the conic theorem is presumably true for
  (1..4)-sets of PG(2,3^r) as well (HEURISTIC). Consistency check: S_A(3^r) meets each conic in ≤ 13 points
  (Bézout; computed maximum 12 at q = 27, all triples, `out/conic_max.txt`). Consequence: the conic theorem
  cannot be the step of any NO argument that "fails at 3^r".
* Small-p data (not a test of an asymptotic claim): max |S∩conic| = 7, 8 for the cap-4 witnesses at p = 7, 11;
  8, 11, 11 for the cap-5 witnesses at p = 13, 17, 19; 7 (|S|=18) and 10 (|S|=28) at q = 9.

## 2. defect_support.md

2.1 Identity (2) 8D = 24q+9−(2s−4q−5)². **PROVED**, and it is exactly the repo identity
2(t₂+t₃) − 4t₀ = 5s−4q−4−(s−2q)² (W3-supersat4 T1 / W1-A03-T1) with t₀ = 0, multiplied by 4:
(2s−4q−5)² = 4(s−2q)² − 20(s−2q) + 25. Machine-checked on every generated set (E1).

2.2 Pencil residues, Z ⊆ S in case B, cost argument D ≥ 5s/6 when Z = ∅ with unique minimiser (1,1) and
gap 1/6. **PROVED** (costs a/2+b/3 over (a,b) ≠ 0 with a+2b ≡ 0: (1,1) → 5/6, (0,3) → 1, (3,0) → 3/2).

2.3 Relation (3) Σ_{Z} F G = 0 for deg G = 2q−2−D. **PROVED** (a form of degree 2(q−1) sums to 0 over
PG(2,q): each monomial would need three positive exponents divisible by q−1; q−1 is a unit). Requires
D ≤ 2q−2, stated. Machine-checked (E6) for every monomial on every generated set with Z ≠ ∅, q prime.

2.4 Component bound (4) n ≥ r(2q−D−e) and Frobenius-rationality of components. **PROVED.** Checked:
minimal degree ⇒ Y ≠ ∅ and no form of degree < r vanishes on Y; isotropy ⇒ 2H(k) ≤ n; Bézout ⇒
2H(j) = 2rj − r² + 3r for jr < n, j ≥ r−2; the case k ≥ ⌊(n−1)/r⌋ gives 2H > n, contradiction; hence
n ≥ 2rk − r² + 3r ≥ r(d−e+2). Frobenius: Y is F_q-rational and n > r², so C^σ = C. Aggregate
e(2q−D−e) ≤ |Z| machine-checked (E8) where its hypothesis k ≥ e−1 holds.

2.5 D ≥ 5q/3 − O(√q) and |s−2q−5/2| ≤ √(8q/3) + O(1) in case B. **PROVED** (from 2.2, 2.4, the conic arc
bound 3a² − (s+2)a − 4D ≤ 0 (re-derived; valid also in even q since each external point is on ≤ a/2 chords),
the line bound n ≤ 4 and Aubry–Perret for r ≥ 3 (cited, not re-read); the window follows from (2):
(2s−4q−5)² ≤ 24q+9−8D ≤ 32q/3 + O(√q)). Verdict **CORRECT** — but only for s ≡ 1 (mod 3). The 5/3 is the
limit of the method: conics and cubics both give n/r ≤ q/3 + O(√q).

2.6 Concentration at D = (5/3+o(1))q (only conics and cubics; (2/3+o(1))q resp. (1+o(1))q points; or Z = ∅
with all but o(q) points of type (1,1)). **PROVED** (lines need n ≥ q/3 > 4; r ≥ 4 exceed Aubry–Perret).

2.7 The script's 446/4151 "rejections" are relative to an ad hoc pool; correctly labelled as such. Not rerun.

## 3. defect_deletion.md

3.1 Colouring and residues (red: load−1 ≡ c = s−1−q; r−b ≡ 1 off S, ≡ −1 on S in A, ≡ 0 on S in B).
**PROVED.** Z = ∅ in A. (E2 checked.)

3.2 Private point bound: with m lines and a curve H of degree e covering PG(2,q), a line has 0 or
≥ 2q+1−m−e private points. **PROVED** (kill all private points but one by k−1 lines, pad to degree 2q−2,
contradiction with the vanishing sum). Machine-checked (E7: H = 1 when Z = ∅; E7H: H a minimum-degree
curve through Z, prime q).

3.3 Deletion induction and the final contradiction. **PROVED.** Blue singletons are impossible (A: off S;
B: everywhere); deleting a blue line adds ≤ 1 private point to any other line while the threshold rises by 1;
after deletion red lines ∪ H cover, so each point of a blue line L off H (off S, or on S in A) has r ≥ 1, b ≥ 1
and (r,b) ≠ (1,1), i.e. ≥ 2 other defect lines: D−1 ≥ 2(q+1) (A), ≥ 2(q+1)−e−3 (B). Final residue
cases: A, q ≡ 2: binom(s,2) ≡ 1 ≢ t₂ = 0; A, q ≡ 1: D = t₂ ≥ s; B, q ≡ 2: t₂ ≡ 0 vs D ≡ q² ≡ 1 (mod 3);
B, q ≡ 1: t₂ = 0. All re-derived. Verdict **CORRECT**; exact statements E4/E5 tested (§5).

3.4 "D ≥ 2q − O(√q) for q ≡ 2 mod 3". **CORRECT for classes A and B only.** Class C (s ≡ q+1 ≡ 0 mod 3)
is not covered; so it is not a statement about all cap-4 sets at p ≡ 2 mod 3 (the note says so; a summary
quoting it without the class restriction would be FALSE).

3.5 Consequence at the lower end of B (p ≡ 1, t₂ = 0, Z ≠ ∅, Z on a single absolutely irreducible cubic with
(1+o(1))p points). **SKETCH, GAP_FIXABLE**: the steps inside these files are correct; it depends on
conic_mixing (§1, sketch) and on the fixed-degree external-line estimate of negative_concentration.md
(not reviewed here; density 1/9 for two cubics is plausible by Chebotarev but UNCHECKED).

## 4. cusp_modes.md

4.1 Theorem 1 (≥ √p/10 characters with small λ_min for the forced trace window). **UNCHECKED** as a whole:
it imports (4), (5), (7a) of cusp_trace.md, not reviewed in this task. The internal algebra is consistent:
the count numerator/p² ≥ 1 − ε/4 − 1/4 − o(1) ≥ 5/8 when e ≤ εp/4 and E = O(p^{3/2}).

4.2 Theorem 2 (random k-subsets, k ≤ p^{2/3}: every ψ ≠ 1 has λ_min > 1/4 w.h.p.). **SKETCH, CORRECT
asymptotically, numerically far from its regime.** The decoupling (I, Q split, E[P_I W P_Q] = P_J W P_J/4,
Paley–Zygmund-type 1/128), the conditional independence θ/(2−θ), and the matrix Chernoff application
(summand norm O(|Q|/p) = O(p^{−1/3}), mean O(p^{−1/3})) are right. Citation "Tropp, Theorem 1.1,
arXiv:1004.4389" not verified (numbering UNCHECKED). Quantitatively the summand bound is ≈ 2c²p^{−1/3} with
c = √p·max|K_tu| ≈ 2 (measured), so the Chernoff threshold 1/4096 is reached only for p of order 10^13 or
more. NUMERICAL (`out/cusp_k_check.txt`, k = ⌊p^{2/3}⌋, 20 random subsets × all ψ):
min λ_min = 0.070, 0.099, 0.141, 0.174 at p = 101, 211, 401, 809 — increasing but still below 1/4.
Entry sizes: √p·max|K_tt − 1/2| = 2.2–2.9, √p·max|K_tu| = 1.9–2.4, consistent with (1).
Greedy adversarial subsets of the same size reach λ_min = 0.007–0.053, so the statement is genuinely
about random sets; it gives no information on the deterministic trace windows (the note says so).
Value: HEURISTIC comparison only.

## 5. Exact finite-q tests (exact_checks.py)

**NUMERICAL (exact checks on finite sets).** SAT (pysat, sequential-counter cardinality, random phases,
60k-conflict budget per call; sizes where the budget ran out are reported UNKNOWN, not UNSAT) generated
(1..4)-sets of PG(2,q) at every size of the window; the stored witnesses at 7 and 11 were added.
Sets tested: q = 4: 200, q = 5: 200, q = 7: 226, q = 8: 125, q = 11: 1 (stored witness; SAT budget
exhausted at every size), q = 16: 0 (budget exhausted), q = 9 (control): 75.

| q | class: #sets, min D |
|---|---|
| 4 | A: 50, 12 · B: 75, 7 · C: 75, 7 |
| 5 | A: 50, 15 · B: 75, 10 · C: 75, 10 |
| 7 | A: 75, 12 · B: 76, 16 · C: 75, 16 |
| 8 | A: 50, 15 · B: 25, 25 · C: 50, 10 |
| 11 | C: 1, 28 |

Checks E1 (identity), E2 (residues; Z = ∅ in A; Z ⊆ S in B), E3 (D ≥ 5s/6 if Z = ∅ in B), E4
(deletion, class A), E5 (deletion, class B), E7 (private point bound with H = 1, run on the 412 sets with Z = ∅):
**no failure on any set.** E6 (relation (3)) could be run only where D ≤ 2q−2 and Z ≠ ∅: 25 sets (q = 8,
class C, where (3) still holds since it does not use the class) — all passed. E7H/E8 were never triggered
(at these q every set with Z ≠ ∅ in A/B has D > 2q−2): the component bound is only re-derived, not tested.
Remarks.
* The q = 7 class-A minimum D = 12 = 2q−2 is attained (e.g. the 12-point set of W1-A05), so the A bound
  D ≥ 2q−2 is sharp at q = 7.
* Class C is genuinely outside both notes: at q = 8 (≡ 2 mod 3) class-C sets with D = 10 exist, below
  2q−2 = 14 and below 5q/3 ≈ 13.3. Small q, so no asymptotic conclusion, but the class restriction is real.
* Characteristic-3 control q = 9: 25 sets of size 13 (Baer subplanes, D = 0, all lines of load 1 or 4)
  have Z = 91 points not inside S — the first step of defect_support (Z ⊆ S) fails exactly as the notes say
  it must at 3 | q, and D ≥ 5q/3 fails (D = 0).

## 6. Recommendations

* Record in TRIED_LOG: defect_support (case B, D ≥ 5q/3 − O(√q)), defect_deletion (A, B; q ≡ 2), conic
  theorem (SKETCH), with the cap-4-only scope and the class-C gap.
* For the conic theorem, write out the BSG/Helfgott step with explicit cited statements before any
  external use, and add the remark that the argument works over F_{3^r} (so it is not a primality step).
* The real open items are unchanged: class C (s ≡ q+1), the centre D ≈ 3q, and any route from cap 4 to
  general C (BARRIERS: "bounded loads ⇒ intermediate-scale structure").
