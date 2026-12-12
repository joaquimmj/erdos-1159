# Wave 32: target "no cap-4 blocking set in PG(2,p) for every prime p >= 13" (W32-target-cap4)

Status: research memo, reviewed (review.md; deepening in deepen.md, reviewed in review_deepen.md); no route: Core(p) is the whole T1 window, Lemma T* (an immediate relaxation of the paper's Lemma T) is prime-only and non-vacuous at the window centre but its clean-point counting gives nothing there, and as LP cuts it gives zero gain at q = 17/19 for s ≡ p+1 (mod 3); required review edits applied.

Lens: the intermediate theorem A03 for all large primes, cap C = 4. The aims were to (i) say exactly which parts of the
PG(2,13) proof (paper/pg13) carry over by hand to every prime, (ii) isolate the remaining core statement, and (iii) try
to attach a prime-sensitive input where the 3^r examples live. Labels: SOLID (proved here or checked exact
identity), DATA (finite computation), HEURISTIC, REFUTED.

Notation: s = |S| = 2p + δ; t_i = number of i-secants; for P ∈ S, v_i(P) = number of i-secants through P; for R ∉ S,
u_i(R) likewise; D = t_2 + t_3 (defect lines); N = p² + p + 1.

Scripts are in `scripts/`, outputs in `out/`, input sets in `data/` (copied from `results/` and from
`2026-12-10_wave19_charfilter_proofmining/W19-charfilter/`). Total compute: under 5 CPU-minutes, one core, nice 19.

## 1. The general-p skeleton (what generalises from Sections 2-3 of the paper)

**Prop 1.1 (SOLID; elementary, the q = 13 statements of paper Sec. 2 with q general).** Let S be a cap-4 blocking set
of a projective plane of order q.
1. t_2 = 3t_4 − (s² − (3q+4)s + 3N), t_3 = ½(s² − (2q+3)s + 2N) − 3t_4, t_1 = ½(s² − (4q+5)s + 6N) − t_4 (paper Lemma tsol).
2. 8D = 24q + 9 − (2s − 4q − 5)² (W1-A03-T1), so D ≤ 3q + 1, and t_4 = q²/3 + O(q^{3/2}), t_1 = 2q²/3 + O(q^{3/2}).
   Window: (2s−4q−5)² ≤ 24q+9 (moments), ≤ 16q+17 when 3 ∤ q (W1-A03-T1). So s = 2q + 5/2 ± √(4q + O(1)):
   the "centre of the size window" for C = 4 is s ≈ 2p, width ≈ 4√p.
3. Per point P ∈ S (with δ = s − 2q): 3v_4 = s − 1 − v_2 − 2v_3 and 3v_1 = q + 4 − δ − 2v_2 − v_3. Hence
   k := max v_4 ≤ (s−1)/3, and Σ_{P∈S}(v_2 + 2v_3) = 2t_2 + 6t_3 ≤ 6D: on average a point of S sees O(1) defect lines,
   and every point of S has v_4 within O(1)-on-average of (s−1)/3 ≈ 2q/3.
4. Per point R ∉ S: u_2 + 2u_3 + 3u_4 = s − q − 1. If 3 ∤ q this gives the mod-3 identity
   u_2 + 2u_3 ≡ s − q − 1 (mod 3).
5. Cases (k,s) (paper Prop. cases37): 1 + 3k ≤ s ≤ 1 + 3k + 2(q−k), 4t_4 ≤ ks, L(s) ≤ t_4 ≤ U(s).
   `scripts/skeleton.py` evaluates this for any q; at q = 13 it prints exactly the 37 cases and t_4-ranges of the
   paper's Table (checked line by line). Number of cases: 44 (p=17), 47 (19), 65 (37), 107 (101), 334 (1009);
   k ranges over [≈ 2p/3 − O(√p), ≈ 2p/3 + O(√p)] (e.g. [648, 699] at p = 1009).

None of 1.1 uses primality (1-3 hold in every plane of order q; 4 needs 3 ∤ q). The level-one / point-type
certificates of paper Sec. 3 are field-agnostic linear systems: by W1-A03-T2 and W19-charfilter-barrier they are
feasible near the window centre for every large q, so their hand-generalisable content is the trimming of the window
ends (at q = 13: from [20,37] to [23,34]).

## 2. Where the polynomial lemmas of paper Sec. 4 act, for general p

`scripts/skeleton.py` also prints, for each p, the s-range inside the moment window where each tool is applicable and
not void. Summary (out/skeleton.txt):

| tool | hypothesis / non-void range | p = 13 | p = 41 | p = 1009 |
|---|---|---|---|---|
| P1 (Blokhuis–Brouwer, all q) | gives ≥ 2 tangents only for s ≤ 2p − 1 | [20,25] | [69,81] | [1943,2017] |
| P2 | non-void only for s ≤ 2p − 1 (beats P1 by 1) | [20,25] | [69,81] | [1943,2017] |
| P3 | non-void only for s < (3p+5)/2 | {20} | ∅ | ∅ |
| Δ (applicable) | some w with 2 ≤ s−w−p ≤ p−2, s < 3p+3−2w, i.e. s ≤ 2p+2 | [20,28] | [69,84] | [1943,2020] |
| Δ (not implied by counting, Prop 2.1) | (p+1−w)⌊2e/3⌋ > e(e−1) | [20,23] | [69,70] | ∅ |
| T (paper hypothesis 3f ≤ p−2) | s ≤ 2p+2 | [20,26] | [69,84] | [1943,2018] |
| Ball on U (W28-p6) | s ≤ 2p+1 | [20,27] | [69,83] | [1943,2019] |

The W1-A03-T1 window is [21,36] (p=13), [72,97] (p=41), [1957,2084] (p=1009).

**Prop 2.1 (SOLID; the "2/3 barrier" of W16/W17 in explicit form, known in substance).** Let S be a cap-4 blocking
set in any plane of order q, ℓ a line with w = |ℓ ∩ S|, e = s − w − q ≥ 0. For R ∈ ℓ \ S the q lines through R other
than ℓ partition S \ ℓ, so Σ (y_L − 1) = e with y_L − 1 ∈ {0,1,2,3}, hence Σ_{L∋R, L≠ℓ} (y_L − 2)_+ ≤ ⌊2e/3⌋. Therefore
the left side of inequality (Δ) of paper Lemma Δ is at most (q+1−w)⌊2e/3⌋, and (Δ) is a consequence of the blocking
and cap-4 conditions alone (no polynomial, no primality, no minimality) whenever (q+1−w)⌊2e/3⌋ ≤ e(e−1), in particular
for s ≥ (5q + w + 5)/3 + 1 (valid, not sharp: (5q + w + 2)/3 + 1 already suffices). Consequences: (Δ) and Cor. Δ-lin
have no content beyond the counting bound (y−2)_+ ≤ 2(y−1)/3 inside the W1-A03-T1 window for every p ≥ 31
(out/skeleton.txt: the "not implied" range ends below the window start from p = 31 on; an independent scan in review.md
confirms it meets the T1 window for p ≤ 29, e.g. p = 29: s ∈ {50, 51}, and is empty for every prime 31 ≤ p ≤ 1019; at
p = 13 it ends at s = 23, which matches the paper, where Δ-certificates are used only at s ≤ 23 for q = 13). HEURISTIC
(unverified): at q = 17, 19 the paper's Δ-certificates sit at s ≤ 31, 34, where they act through S-type restrictions in
the LP, which point counting with off-S types may also give; an aggregate LP need not contain the counting bound.

**Conclusion of Sections 1-2 (SOLID).** For p ≥ 31 the whole of paper Sec. 4 contributes, inside the T1 window, beyond the counting bound only
P1/P2 (s ≤ 2p − 1; P1 is a theorem in every PG(2,q)), Ball-on-U (s ≤ 2p+1; removes one size at 9 primes ≤ 200,
W28-p6) and Lemma T (Section 3 below). The remaining core is

> **Core(p).** There is no S ⊂ PG(2,p) with every line meeting S in 1, 2, 3 or 4 points and
> (2s − 4p − 5)² ≤ 16p + 17.

For p = 13 the paper settles Core(13) by computation on [24,34] after hand/LP exclusions at the ends; no part of the
interior was done by a hand argument that extends to all p. Core(p) is the full A03 restricted to the T1 window; the
reduction removes only O(1) sizes at each end (Sec. 1) — the window itself (≈ 4√p sizes; 128 sizes [1957, 2084] at
p = 1009) is untouched. (The "64 sizes" printed for p = 1009 in out/skeleton.txt are only the upper part [2021, 2084],
where no tool applies, not the whole window.)

## 3. A prime-only lemma in the upper half: Lemma T extended

The proof of paper Lemma T (cube directions) divides by 3 and uses Newton's identities up to order f. Re-reading it:
the hypothesis 3f ≤ p − 2 is never used; the proof needs only f ≤ p − 2 (for Σ_{c∈F_p} c^k = 0, k ≤ f, and for the
invertibility of 1, …, f) and p ≠ 3.

**Lemma T\* (SOLID: the paper's proof verbatim with the weaker hypothesis; an immediate relaxation of the paper's
Lemma T, since the hypothesis 3f ≤ p−2 is unused in its proof).**
Let p ≥ 5 be prime, S ⊂ PG(2,p), ℓ = ℓ_∞ a line with ℓ ∩ S ≠ ∅ (so that coordinates with V ∈ S ∩ ℓ exist and every
direction off S has a finite slope; automatic for blocking sets), A = S \ ℓ with |A| = p + 3f, 1 ≤ f ≤ p − 2. Call
R ∈ ℓ \ S a cube direction if every other line through R meets A in 1 or 4 points; its f four-point lines are its
F-lines. Call an affine point Q = (x_0, y_0) a centre if η_Q ≡ 0, i.e. X + x_0Y − y_0 divides H (the paper's algebraic
definition). Then (T1), (T2) of the paper hold: an affine point lies on at most f F-lines unless it is a centre, and
there are at most f centres. (A centre lies on an F-line of every cube direction. The converse, i.e. the combinatorial
definition "on an F-line of every cube direction", agrees with the algebraic one only when the number n of cube
directions exceeds f; for n ≤ f the review found sets at p = 7 (f = 4, n = 2) with 13, and at p = 11 (f = 8, n = 2) with
29, combinatorial centres, so "at most f centres" is false for the combinatorial definition when n ≤ f.)

**Cor T\* (SOLID).** The number n of cube directions on ℓ satisfies n ≤ (p + 2f)/3.
Proof: if n ≤ f the bound is trivial (f ≤ (p+2f)/3). If n > f, combinatorial and algebraic centres agree, so c ≤ f.
Count incidences (Q, F-line) with Q ∈ A: exactly 4fn. A non-centre contributes ≤ f, a centre n, and there are
c ≤ f centres: 4fn ≤ (p + 3f − c)f + cn, so n ≤ (p+3f−c)f/(4f−c) ≤ (p+2f)/3 (the bound increases in c since f < p). ∎

Why it matters: in the upper half s ≥ 2p+3 every line has e = s − w − p ≥ p − 1, so Lemma Δ cannot even be set up
there (and is void by Prop 2.1), whereas Lemma T\* applies to every line ℓ with 3 | s − w − p, i.e. throughout the
window, including its centre. It is a genuinely characteristic-sensitive statement: over F_{q}, q = r^h, the same
proof needs r ≠ 3 and r > f ≈ q/3, which for q ≥ 9 forces q prime.

**Tests (DATA, out/lemmaT_extended.jsonl, `scripts/lemmaT_test.py extended`).** T2 and Cor T\* on all lines with
f ≤ q − 2:
- primes: 5 sets at p = 7 (s = 16..20), Klein's set at p = 11 — no violation (up to 4 cube directions per line);
- char 2: 4 classes at q = 8, the 39-set at q = 16 — no violation;
- char 3: **violated** at q = 9 by the unital (s = 28: 28 lines with 9 cube directions > (9+12)/3 = 7; 756 T2
  violations) and by sets_q9[10] (s = 19 = 2q+1, the window centre: a tangent with f = 3 carries 6 cube directions
  > 5; 18 T2 violations). Both violations lie in the extended range 3f > q − 2. In characteristic 3 the proof fails for
  every f (it divides by 3), so nothing forces the paper's range to hold at q = 9; that it gives no violation anywhere
  (out/lemmaT_paper.jsonl) is data. The q = 27 54-set has at most 1 cube direction per line, no violation, so T\* is
  not exercised there. Both q = 9 violations were reproduced independently in review.md; the s = 19 set has line
  spectrum t_1 = 40, t_2 = 27, t_4 = 24, so D = 27 = 3q (window centre), and it is **not an exact (1,4)-set**.

So T\* is a statement that is true for primes, false in char 3 at the centre of the window (q = 9, s = 2q+1), on a set
that is not an exact (1,4)-set.

**Attempt to use T\* (failed, SOLID negative).** Cube directions on a line of load 1 or 4 are exactly the clean
off-S points on it (all lines through them of load 1 or 4); clean points exist only if s ≡ p + 1 (mod 3). Then the
mod-3 identity (1.1.4) forces every non-clean off-S point onto ≥ 2 defect lines, so
|X| ≥ N − s − (t_2(p−1) + t_3(p−2))/2, while T\* gives |X|(p+1−f_1) ≤ t_1(p+2f_1)/3 and |X| f_1 ≤ t_4(p+2f_4)/3.
`scripts/clean_count.py` (all t_4 in the a-priori range): the comparison excludes sizes only at the moment-window ends,
all outside the W1-A03-T1 window (e.g. p = 1009: s ∈ {1949,1952,1955,2087,2090,2093}; T1 window [1957,2084]); best
ratio LB/UB is about 1.2-1.4 at the ends and negative at the centre. At leading order LB ≈ p² − Dp/2 and
UB ≈ 5p²/9 (≈ p²/2 if there are no centres), so a contradiction needs D < 8p/9 (resp. D < p), but D ≥ p − 1 always
(W1-A03-T1), with D ≈ p − 1 exactly at the T1 window ends.
At the centre D ≈ 3p, so the mod-3 identities do not force any clean point, and the clean-point counting with Cor T\*
gives nothing there; T\* itself is a non-vacuous constraint at the centre (the q = 9, s = 2q+1 set, D = 3q, has a tangent
with 6 of its 9 off-S points clean and violates T\*).

## 4. Do the prime-proved lemmas separate primes from 3^r? (q = 9, 27 tests)

`scripts/lemma_test.py` evaluates the conclusions of Lemma P (P1-P3, divisibility read as "char divides") and of
Lemma Δ (every line satisfying (a), (b)) on stored cap-4 sets (out/lemma_test.jsonl):

| q | sets | P violations | Δ lines tested | Δ violations | max LHS/e(e−1) |
|---|---|---|---|---|---|
| 7 | 5 (s = 16..20) | 0 | 0 | — | — |
| 11 | Klein (21) | 0 | 133 | 0 | 0.93 |
| 8 | 4 classes | 0 | 54 | 0 | 0.50 |
| 9 | 5 classes (s = 18..28) | 0 | 92 | 0 | 0.76 |
| 16 | 39-set | 0 | 0 | — | — |
| 27 | 54-set (s = 2q) | 0 | 287 | 0 | 0.69 |

DATA: Lemmas P and Δ hold on every char-2 and char-3 set tested, including the q = 27 set at s = 2q (the window
centre, where Δ is applicable). So, empirically, P and Δ do not use primality in any way that the 3^r examples
detect; with Prop 2.1 this is expected (Δ is implied by counting in most of the window). This largely repeats
W19-charfilter-data for P and Δ. Among P, Δ and T\*, only T\* is violated by a char-3 example. (W19-charfilter-data
found eight repo lemmas failing at q = 9, all on exact (1,4)-sets: the Baer subplane and the unitals; the unital
violation of T\* adds nothing new over W19. The new point is the s = 19 violation, on a set that is not an exact
(1,4)-set, t_2 = 27, D = 3q.)

Cross-ratio check (`scripts/jspec.py`, out/jspec.jsonl, DATA, inconclusive): the j-invariants of the 4-point lines take
1-2 values at p = 7, 11 and q = 8, 9, 16 (all harmonic at p = 11, all equianharmonic at q = 16, harmonic = equianharmonic
in char 3) but 4 values at q = 27; with only ~q/6 j-classes available at these orders this separates nothing.

## 5. Where a prime input would have to act (HEURISTIC, but backed by Sections 2-4)

- In the char-3 constructions the 4-lines have the form {a, b, −a−b, ∞} for a, b in an additive F_3-subspace; this is
  collinear only because 3 = 0 (for a, b linearly independent, −a−b ∈ ab forces λ = 2 and λ = −1 in a + λ(b−a)). This is
  the additive mechanism of W30 (H + H = H at q = 27); at primes the analogous closure produces full lines.
- Every prime-sensitive lemma available (Δ, T\*, Ball on U, Rédei/Szőnyi–Weiner) acts through off-S points or lines with
  little excess: low-excess lines (Δ; implied by counting for e ≥ 2(p+1−w)/3 + 1) or clean off-S points (T\*, in its
  counting use). At the window centre
  the exact identities give D ≈ 3p defect lines, i.e. on average 3 defect lines through each off-S point (Σ_{R∉S}
  (u_2+u_3) = t_2(p−1) + t_3(p−2)), and nothing forces clean points or low-excess lines to exist. This is the
  structural reason (stronger than the earlier "2/3 barrier" wording) why the toolbox stops at the window ends.
- What is missing is a statement of the type "a near-(1,4)-set (all loads 1..4, D ≤ 3p+1) has a line carrying
  ≥ (5/9 + ε)p clean points" or any other forced local regularity at the centre. In char 3 sets_q9[10] (s = 2q+1) has a
  tangent with 6 of its 9 off-S points clean, so such regularity is not absurd; but nothing proves it, and it would
  itself be a structure theorem of the "bounded loads ⇒ intermediate-scale structure" kind that waves 30-31 failed on.

## 6. Status

- SOLID: Prop 1.1 (general skeleton; recomputes the 37 cases at q = 13); Prop 2.1 (Lemma Δ void by counting for
  s ≥ (5q+w+5)/3 + 1, hence no content beyond the counting bound in the T1 window for p ≥ 31); Lemma T\* and Cor T\*
  (Lemma T with f ≤ p−2, algebraic centres, ℓ ∩ S ≠ ∅; n_cube ≤ (p+2f)/3); the negative result of the clean-point count
  (nothing inside the T1 window; the clean-point counting gives nothing at the centre, though T\* itself is
  non-vacuous there).
- DATA: P, Δ hold at q = 8, 9, 16, 27 (no prime separation; repeats W19-charfilter-data); among P, Δ, T\* only T\* is
  violated in char 3: at q = 9 (unital, an exact (1,4)-set as in W19; and the s = 19 window-centre set, not an exact
  (1,4)-set, D = 3q); T\* holds at p = 7, 11, q = 8, 16, and is not exercised at q = 27 (≤ 1 cube direction per line).
- REFUTED: none of the targets claimed; the idea "T\* + mod-3 counting closes the window ends further than T1" is false
  (it is weaker than W1-A03-T1).
- Not done here: Lemma T\* has not been inserted into the q = 17/19 pipelines in this memo (later: done in deepen.md,
  zero gain for s ≡ p + 1 mod 3; see the Status line).
- Novelty: Lemma T\* is an immediate relaxation of the paper's Lemma T (the hypothesis 3f ≤ p−2 is unused in its proof);
  the explicit Prop 2.1 threshold is not found in the repo; Prop 2.1 is the known 2/3 barrier in substance
  (W16-nearcube); Prop 1.1 is a restatement of repo material.

ROUTE TO PROOF: no — the hand-generalisable part of the q = 13 proof is the window plus O(1) sizes at its ends;
Core(p) is the whole T1 window; the only lemma found that is prime-only and non-vacuous at the window centre (T\*) gives
nothing there through clean-point counting, because the mod-3 identities do not force any clean point when D ≈ 3p.

## TRIED_LOG entry draft

### W32-target-cap4 — "No cap-4 blocking set in PG(2,p), p ≥ 13": general-p skeleton, reach of the paper's lemmas, Lemma T*
- **Wave / dir:** wave 32, 2026-12-12_wave32_target_cap4 (memo.md; scripts/skeleton.py, lemma_test.py, lemmaT_test.py, clean_count.py, jspec.py)
- **Direction:** NO (lower bound): reduction analysis + partial lemma
- **Method & exact parameters:** General-q version of the paper's Sec. 2 skeleton (moment window, D = t2+t3 identity, per-point identities 3v4 = s−1−v2−2v3, 3v1 = q+4−δ−2v2−v3, cases (k,s); recomputes the 37 cases at q = 13; 44/65/107/334 cases at p = 17/37/101/1009). Applicability map of Lemmas P, Δ, T and Ball-on-U for p up to 1009. Prop 2.1: (Δ) is implied by the blocking + cap-4 conditions when (q+1−w)⌊2e/3⌋ ≤ e(e−1). Lemma T* = paper Lemma T with 3f ≤ p−2 relaxed to f ≤ p−2 (same proof; algebraic centres, ℓ ∩ S ≠ ∅), Cor T*: ≤ (p+2f)/3 cube directions per line (trivial for n ≤ f). Tests of P, Δ, T* on cap-4 sets at p = 7, 11 and q = 8, 9, 16, 27; clean-point count (T* vs mod-3 lower bound) for p ≤ 2003; 4-line j-invariant spectra. Under 5 CPU-minutes.
- **Outcome:** Solid: skeleton; Prop 2.1 (Δ has no content beyond the counting bound inside the W1-A03-T1 window for p ≥ 31; known in substance as the 2/3 barrier, W16-nearcube); Lemma T*, Cor T* (an immediate relaxation of the paper's Lemma T: the hypothesis 3f ≤ p−2 is unused in its proof). Data (repeat/extension of W19-charfilter-data for P, Δ): P and Δ hold on all char-2/char-3 sets (q = 27 54-set: 287 Δ-lines, max ratio 0.69), so they do not detect primality; among P, Δ, T* only T* is violated in char 3: at q = 9 by the unital (an exact (1,4)-set, as in W19) and by the s = 19 = 2q+1 set (6 > 5 cube directions on a tangent; D = 3q, window centre; not an exact (1,4)-set, the first such char-3 failure of a repo lemma); T* holds at p = 7, 11, q = 8, 16, and is not exercised at q = 27 (≤ 1 cube direction per line), so W19's untried variant "q = 27 sets near s ≈ 44" stays open. Clean-point count excludes only sizes outside the T1 window (weaker than W1-A03-T1). Core(p) = A03 on the whole T1 window (≈ 4√p sizes, 128 at p = 1009); hand-generalisable part of the q = 13 proof = window ends only. ROUTE TO PROOF: no.
- **Why it stopped:** at the window centre D ≈ 3p, so the mod-3 identities force neither clean off-S points nor low-excess lines (needed by Δ); the clean-point counting with Cor T* gives nothing at the centre (the mod-3 identities do not force any clean point when D ≈ 3p), although T* itself is a non-vacuous constraint there; every prime-sensitive lemma available acts through such objects.
- **Untried variants:** add Cor T* (and T2 incidence rows) to the q = 17/19 pipelines for s ≡ p+1 (mod 3) in the upper half; a "forced clean points" structure statement at the centre (a near-(1,4)-set has a line with ≥ (5/9+ε)p clean points), true or false at q = 9, 27 data; versions of T* for "near-cube" directions with a bounded number of defect lines (power sums with weights 1/3, 2/3 do not give a polynomial with roots; no method yet).
