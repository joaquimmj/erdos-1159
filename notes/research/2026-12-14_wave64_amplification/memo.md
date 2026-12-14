# Wave 64 — amplification of reciprocal pairs at primes: assessment of the stopping point

Date: 2026-12-14. Labels: PROVED / SKETCH / HEURISTIC / NUMERICAL / FALSE / REPEAT.
Literature: Asgarli–Ghioca–Yip, arXiv:2510.15332 (DCC 94 (2026) 217).
External input: the external notes (research/alteration, bf806bc), read-only: rich_maps, reciprocal_axes,
global_reciprocity, binary_spread, ratio_cycles, five_dense. They are unreviewed and are used here as working
hypotheses. Every statement below that depends on them says so.
Repo input: wave63_direct Lemma 1 (T3 bound), wave63_judge, W30-sumproduct (Theorem F), W31-ultra-approx,
W34-c5, W59-S2-data.

Notation. S ⊂ PG(2,q), n = |S|, cap C. A central collineation with centre P is g(v) = v + l(v)P with l a nonzero
linear form, 1 + l(P) ≠ 0. A *hit* of g is a point Q ∈ S, Q ≠ g(Q), with g(Q) ∈ S. M1(P) is the maximum number
of hits of one central collineation with centre P. R_k(S) is the external statistic: the maximum number of
unordered pairs {P,Q} ⊂ S for which some map in the list of P and some map in the list of Q (lists of size ≤ k)
satisfy g_P(Q) = g_Q(P) ∈ S. L = exp((log n)^{1/8}).

## 0. Verdict

1. **The route "amplify R_k from blocking" collapses to a statement equivalent to the problem.** The external
   lower bound R_k ≥ c·n·min(k,n) does not use blocking. It is the count "a central collineation has three free
   parameters" and it holds for every cap-C set with n ≥ (1+ε)q in every field (§1). Given reciprocal_axes, the
   needed amplification "blocking ⇒ R_k ≥ n²/L^D for some k ≤ L^B" is equivalent to non-existence of cap-C
   blockers, with no mechanism attached (§1, Remark 1.3).
2. **Numerical answer to (a): no growth.** On every asymmetric prime blocker tested (p = 17..103) the maximum
   hit count M1 equals the extreme value of a Poisson variable with the mean forced by the collinear-triple
   count, and equals that of a random set of the same size. R_1/n stays between 0.6 and 1.7 (explicit lower
   bounds) and at most 8..18 (exact upper bound n·mean(M1)/2n, growing like log p / log log p). The char-3 set
   S_A has R_1 = 0.24·n². The binary family is at the random level, as the external notes claim (§2).
3. **Why the statistic separates char 3 but not char 2 (PROVED, §3).** In a common chart, homotheties of ratio λ
   about P and μ about Q are reciprocal on (P,Q) iff λ + μ = 1. A set closed under the resulting operation
   contains the F_p(λ)-line through any two of its points. So reciprocity detects K-affine structure for
   subfields K ≠ F_2 (K = F_3 at q = 3^r via λ = −1 = 1/2), and is blind to F_2-additive structure when
   F_4 ⊄ F_q. This is exactly the binary family q = 2^{2j−1}.
4. **Angle (b) is a repeat.** "Many additive coincidences on a cap-C set force a rich line at primes" is PROVED
   modulo Balog–Szemerédi–Gowers and Green–Ruzsa (§4). It is W30 Theorem F and the translation case of
   rich_maps (1). Blocking does not force additive coincidences (W30 review data).
5. **Angle (c)** gives the inequality N_{≥2} ≤ ½ Σ_P M1(P). It is satisfied with a factor ≈ p / log p of room by
   every random-like set and violated only by the char-3 family (§5).
6. **A quantitative constraint on any amplification (PROVED, §6).** Random blockers with cap ≈ 5.7 log p have
   M1 = O(log² p). Hence any amplification R_k ≥ n²/(f(C)·L^D) valid for all caps needs f(C) ≥ exp(0.17·C).
7. Odds that this line produces a NO proof: < 1 %. See §9.

## 1. What the lower bound is (PROVED), and the equivalence

**Lemma 1.1 (hit counting, PROVED).** Fix P ∈ S. Call a *request* at P an ordered pair (Q,R) of distinct points
of S∖{P} collinear with P. With fixed lifts, R ~ Q + cP for a unique c ≠ 0, and g_l maps Q to R iff l(Q) = c.
Let m_P be the number of requests. Then:
- m_P = Σ_{M ∋ P} (k_M − 1)(k_M − 2);
- each request is met by exactly q² of the q³ forms, so the mean number of hits of a uniformly random form is
  m_P/q;
- three requests with linearly independent inputs are met by exactly one form.

*Proof.* The conditions are affine-linear in l. ∎

Consequences.
- A map can always be chosen with 3 hits. This is the whole content of global_reciprocity §1, which yields
  R_k ≥ c·n·min(k,n). Blocking is not used: the hypothesis is n ≥ (1+ε)q and cap C, which gives ≥ δn² pairs
  on 3-rich lines.
- Lemma 1 of wave63_direct gives Σ_P m_P = Σ_L k(k−1)(k−2) = 6·T3 ≥ 3(q² − q − 1/4) for every blocking set.
  This feeds the same count and does not change its order.

**Heuristic 1.2 (HEURISTIC, confirmed in §2).** For a set without structure the number of hits of a random form
at P is approximately Poisson with mean λ_P = m_P/q = O_C(1). Then M1(P) is the extreme value over q³ forms:
M1(P) ≈ h*, where q³·Pr[Pois(λ_P) ≥ h*] ≈ 1, i.e. M1(P) ≈ 3 log q / log log q. So R_k ≤ ½ Σ_P (hits of k maps)
= O(n·k·log q / log log q) at the random level.

**Remark 1.3 (equivalence; PROVED given reciprocal_axes).** Let A(C) be the statement: "for some fixed B, D and
all large primes p, every cap-C blocking set S of PG(2,p) has R_k(S) ≥ n²/L^D for some k ≤ L^B". By
reciprocal_axes, A(C) holds iff there is no cap-C blocking set for large p (vacuously in one direction, by
contradiction in the other). The external notes supply no step towards A(C), and A(C) asserts that a blocker
has ≥ n/L^{O(1)} centres with a central collineation with ≥ n/L^{O(1)} hits. That is an approximate-symmetry
statement of the kind tested and found at the random level on prime witnesses in W31-ultra-approx, W34-c5 and
W59-S2-data, here with centres in S. It is an instance of the missing step "bounded loads ⇒ structure"
(BARRIERS_INDEX).

**Remark 1.4 (the frame cannot be rescued by longer lists; PROVED).** The greedy lower bound c·n·k is
constructive and field-independent. So for k = n/L^D no upper bound better than c·n·k is true, in any field.
A contradiction can only come from an amplified lower bound, i.e. from A(C).

## 2. Angle (a): numbers

Scripts: `scripts/rk_stats.py` (exact M1 over all q³ forms per centre; greedy unions for k = 2, 4, 8),
`scripts/rk_recip.py` (explicit R_1 lower bounds, T3, two-success counts). Outputs in `scripts/out/`.

Columns: λ = mean m_P/q; M1 mean/max over centres; "Poisson" = mean over centres of the Poisson extreme value
of Heuristic 1.2 (no fitted parameter); U_k/(nk) with U_k = ½ Σ_P H_k(P), H_k the greedy number of distinct
inputs hit by k maps. U_1 is an exact upper bound for R_1; for k ≥ 2, R_k ≤ (e/(e−1))·U_k.

| set | q | n | cap | centres | λ | M1 mean | M1 max | Poisson | U_1/n | U_2/2n | U_4/4n | U_8/8n |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| stored cap 4 | 7 | 16 | 4 | all | 3.27 | 8.6 | 10 | 9.0 | 4.3 | 3.3 | 1.7 | 0.9 |
| random | 7 | 16 | 5 | all | 3.11 | 7.7 | 10 | 8.6 | 3.8 | 2.9 | 1.6 | 0.8 |
| stored cap 4 (Klein, see below) | 11 | 21 | 4 | all | 2.91 | 16.0 | 16 | 10.0 | 8.0 | 4.5 | 2.5 | 1.3 |
| random | 11 | 21 | 7 | all | 2.94 | 8.0 | 12 | 9.6 | 4.0 | 3.3 | 2.0 | 1.0 |
| stored cap 5 | 17 | 44 | 5 | all | 5.65 | 14.9 | 18 | 15.8 | 7.5 | 6.3 | 4.6 | 2.5 |
| random | 17 | 44 | 7 | all | 5.61 | 14.6 | 18 | 15.6 | 7.3 | 6.2 | 4.6 | 2.5 |
| stored cap 5 | 19 | 50 | 5 | all | 5.79 | 15.9 | 20 | 16.2 | 8.0 | 6.8 | 5.1 | 2.9 |
| random | 19 | 50 | 7 | all | 5.90 | 15.6 | 20 | 16.5 | 7.8 | 6.7 | 5.0 | 2.8 |
| S_A, t = 3 (char 3) | 27 | 54 | 4 | all | 3.64 | **27.0** | 52 | 12.9 | **13.5** | 8.9 | 5.8 | 3.3 |
| random | 27 | 55 | 10 | all | 3.75 | 13.2 | 18 | 13.3 | 6.6 | 5.8 | 4.7 | 2.9 |
| binary family (external) | 32 | 157 | 10 | all | 21.1 | 41.3 | 93 | 42.0 | 20.6 | 18.2 | 14.5 | 9.5 |
| random | 32 | 157 | 11 | all | 22.3 | 41.9 | 50 | 43.5 | 21.0 | 18.4 | 14.4 | 9.5 |
| p41_K5 (symmetric witness) | 41 | 99 | 5 | 40 | 5.55 | 20.0 | 96 | 17.6 | 10.0 | 8.6 | 7.3 | 5.3 |
| p59_K7 (symmetric witness) | 59 | 195 | 7 | 30 | 10.1 | 41.3 | 188 | 27.1 | 20.6 | 15.9 | 12.6 | 9.5 |
| p59_C7 asymmetric witness | 59 | 208 | 7 | 30 | 11.6 | 30.5 | 36 | 29.3 | 15.2 | 14.0 | 12.3 | 9.8 |
| p71_C7 asymmetric witness | 71 | 249 | 7 | 24 | 11.6 | 31.3 | 34 | 30.0 | 15.6 | 14.7 | 13.1 | 10.6 |
| p103_C8 asymmetric witness | 103 | 392 | 8 | 12 | 13.9 | 35.8 | 38 | 35.1 | 17.9 | 17.3 | 15.9 | 13.6 |

(At q ≤ 19 the columns k ≥ 4 are saturated by H_k ≤ n − 1.) Witness files: `results/*.txt`,
`2026-12-11_sweep_p41_151/witnesses`, `2026-12-13_wave52_asymmetric_witnesses/witnesses`.

Explicit R_1 lower bounds (`rk_recip.py`): BEST = max-hit map at each centre; COORD = the external coordinated
greedy with k = 1.

| set | q | n | T3 | R_1 ≥ (BEST) | R_1 ≥ (COORD) | R_1 ≤ ½ΣM1 | (BEST)/n | (COORD)/n | triples with ≥ 2 successes / T3 (BEST, COORD) |
|---|---|---|---|---|---|---|---|---|---|
| stored cap 4 | 7 | 16 | 61 | 29 | 24 | 68 | 1.81 | 1.50 | 0.44, 0.43 |
| stored cap 4 (Klein) | 11 | 21 | 112 | **84** | 36 | 168 | **4.00** | 1.71 | 0.25, 0.34 |
| random | 11 | 21 | 113 | 25 | 34 | 83 | 1.19 | 1.62 | 0.31, 0.31 |
| stored cap 5 | 17 | 44 | 704 | 57 | 74 | 328 | 1.30 | 1.68 | 0.087, 0.126 |
| random | 17 | 44 | 699 | 48 | 72 | 321 | 1.09 | 1.64 | 0.077, 0.122 |
| stored cap 5 | 19 | 50 | 916 | 67 | 80 | 398 | 1.34 | 1.60 | 0.071, 0.099 |
| random | 19 | 50 | 934 | 57 | 76 | 390 | 1.14 | 1.52 | 0.074, 0.097 |
| S_A, t = 3 | 27 | 54 | 884 | **702** | 94 | 728 | **13.0** | 1.74 | **0.265**, 0.114 |
| random | 27 | 55 | 929 | 48 | 85 | 363 | 0.87 | 1.55 | 0.052, 0.097 |
| binary family | 32 | 157 | 17670 | 137 | 270 | 3239 | 0.87 | 1.72 | 0.013, 0.023 |
| random | 32 | 157 | 18633 | 195 | 283 | 3292 | 1.24 | 1.80 | 0.013, 0.023 |
| p41_K5 | 41 | 99 | 3760 | 61 | 152 | 1008 | 0.62 | 1.54 | 0.018, 0.045 |
| random | 41 | 99 | 3658 | 74 | 153 | 888 | 0.75 | 1.55 | 0.023, 0.046 |
| p59_C7 asymmetric | 59 | 208 | 23766 | 135 | 333 | 3180 | 0.65 | 1.60 | 0.0066, 0.0161 |
| random | 59 | 208 | 24246 | 142 | 331 | 3184 | 0.68 | 1.59 | 0.0065, 0.0164 |
| p71_C7 asymmetric | 71 | 249 | 34146 | 143 | 396 | 3920 | 0.57 | 1.59 | 0.0042, 0.0133 |

Reading (NUMERICAL).
- **Prime blockers sit at the random level in every column.** M1 agrees with the parameter-free Poisson
  extreme value to within one unit on the asymmetric witnesses, and with the random control of the same size.
  R_1/n is ≈ 1.6 by the coordinated greedy (the "three parameters" value 3/2, plus accidents) and bounded above
  by ½·mean(M1), which grows like log p / log log p. R_k/(nk) does not grow at primes.
- **Symmetric witnesses** (p41_K5, p59_K7) have a bounded number of centres with an exact homology (M1 = n − 3,
  n − 7); the mean is unaffected. This is Lemma P territory (W15) and contributes O(n) to R_k.
- **The char-3 set S_A** has R_1 ≥ 702 = 2·C(27,2) = 0.24 n²: every pair inside one graph is reciprocal (§3).
- **The binary family** is at the random level except at the two special points O and V, as claimed in
  global_reciprocity §4, §6 (their maxima 38..44 at five representatives; here the mean over all centres is
  41.3 against Poisson 42.0).
- **p = 11.** The stored 21-point (1..4)-set has M1 = 16 at every centre and R_1 ≥ 84 = 0.19 n².
  `scripts/klein_check.py` verifies: the max-hit map at each point is an involutory homology preserving S,
  the 21 involutions generate a group of order 168, and the reciprocal pairs are the 84 pairs with
  s_P(Q) = s_Q(P), i.e. (s_P s_Q)³ = 1. So S is the orbit of involution centres of a group of order 168,
  Klein's group PSL(2,7) ⊂ PGL(3,11) (compare W3-sporadic "Klein stabiliser 168" and the BARRIERS_INDEX row
  "reached exactly by Klein at p = 11"). This is a bounded configuration (n = 21 for
  every p with −7 a square). It shows that the prime upper bound is asymptotic only, and that "sets of
  involution centres of a subgroup of PGL(3,p)" are the exact-symmetry extremisers of R_1. The subgroups of
  PGL(3,p) with ≍ p involutions (dihedral groups in torus normalisers) have collinear centres (HEURISTIC, from
  the subgroup classification; not checked case by case).

## 3. Why reciprocity sees F_3 and not F_2 (PROVED)

**Proposition 3.1.** Work in an affine chart over any field F. Let g_P be the homothety of ratio λ about P and
g_Q the homothety of ratio μ about Q, P ≠ Q. Then g_P(Q) = g_Q(P) iff λ + μ = 1.

*Proof.* g_P(Q) − g_Q(P) = (1 − λ − μ)(P − Q). ∎

**Proposition 3.2.** Let λ ∈ F_q∖{0,1} and let H ⊂ AG(2,q) be closed under x∘y = (1−λ)x + λy. Then for any two
points P, Q ∈ H, H contains P + K(Q − P), where K = F_p(λ) is the subfield generated by λ. In particular:
- over a prime field, H is a point or contains a full line;
- a cap-C set with C < |K| contains no such H with two points.

*Proof.* M = {a ∈ F_q : P + a(Q−P) ∈ H} contains 0, 1 and is closed under ∘. (F_q, ∘) is a quasigroup, since λ
and 1−λ are invertible, and a finite subset closed under the operation of a quasigroup is closed under both
divisions. So M is closed under a ↦ λa (= 0∘a), a ↦ (1−λ)a, their inverses, and therefore under
a + b = ((1−λ)^{-1}a) ∘ (λ^{-1}b). Hence M is an additive subgroup containing 1 and stable under λ, i.e. M ⊇ K. ∎

NUMERICAL: `scripts/closure_check.py` confirms M = F_p(λ) for every λ at q = 5, 7, 11, 13, 8, 9, 16, 27, 32,
and the identity of Proposition 3.1.

**Corollary 3.3 (char 3; PROVED, checked at q = 27).** Let q = 3^r and let S contain an additive subgroup H of
F_q² (in some chart). With g_P = the point reflection x ↦ 2P − x (ratio λ = −1 = 1/2) at every P ∈ H, every pair
{P,Q} ⊂ H is reciprocal, with common image −P−Q ∈ H. So R_1(S) ≥ C(|H|,2). For S_A at q = 27 this gives
2·C(27,2) = 702, the value found in §2.

**Corollary 3.4 (char 2).** If F_4 ⊄ F_q (q = 2^{odd}) there is no λ ∉ {0,1} with |F_2(λ)| ≤ 4, and λ + μ = 1 with
λ = μ is impossible. Constant-ratio reciprocity in a common chart forces K-lines with |K| ≥ 8 inside S. The
binary family (five F_2-subspaces with ≤ 2 points per line each) has none. Its symmetries are translations,
i.e. elations whose centres are at infinity and outside S, so R_k, which only uses centres in S, does not
register them.

**Consequence for the route.** The statistic R_k measures K-affine structure of S with centres in S, for small
subfields K ≠ F_2. At primes K = F_p and this structure means long lines. A (1..C)-set at a prime has no reason
to carry it, and §2 shows the witnesses do not. The identifiable step that separates the fields is "the
subfield generated by λ": F_3 at 3^r, absent at 2^{odd}, all of F_p at primes.

Not found in TRIED_LOG / literature read: Propositions 3.1–3.2 as an explanation of where the external
statistic is blind. They are elementary.

## 4. Angle (b): additive coincidences and twisted graphs (REPEAT, with a clean statement)

**Proposition B1 (exact; PROVED, trivial).** Let f: F_q → F_q and Per(f) = {u : x ↦ f(x+u) − f(x) is constant}.
Then Per(f) is an additive subgroup of F_q and u ↦ f(x+u) − f(x) is additive on it. If q = p is prime and
Per(f) ≠ 0, then f is affine and its graph is a line. Over F_{p^r}, Per(f) = F_q for every f = a·x^{p^j} + b.

This is the exact form of "translation by (u, u^t) with t a power of the characteristic". The step that uses
primality is "a nonzero subgroup of (F_p, +) is F_p". It is the same step as in rich_maps §2 and W40
("C < p ⇒ free translation action").

**Proposition B2 (robust; PROVED modulo the cited theorems; REPEAT of W30 Theorem F).** Let A ⊂ F_p², p prime,
|A| = n, with additive energy E_+(A) ≥ n³/K. Then some line contains at least
min( p/f(K), (n/K^c)^{1/d(K)} / f(K) ) points of A, where c is the Balog–Szemerédi–Gowers exponent and d(K),
f(K) are the dimension and size losses in the Green–Ruzsa form of Freiman's theorem. In particular a cap-C set
with n → ∞ has E_+(A) = o(n³) in every affine chart, and a union of O(1) graphs of functions f_i with ≥ εp²
pairs (x,y) satisfying f_i(x) + f_i(y) = f_i(x+y) + const has a line with ≥ c(ε)·p^{c'(ε)} points.

*Proof.* BSG gives A' ⊂ A with |A'| ≥ n/K^c and |A'+A'| ≤ K^c|A'|. Green–Ruzsa puts A' in a coset progression
H + P of dimension d and size |H|·ΠN_i ≤ f|A'|. The subgroups of F_p² are 0, the p+1 lines through 0, and F_p²;
the last is too large once p > f·n/p. If H is a line, H + P is a union of at most f|A'|/p parallel lines, so
one of them contains ≥ p/f points of A'. If H = 0, the progression is covered by ΠN_i/N_1 collinear
progressions of length N_1 = max N_i ≥ |A'|^{1/d}, so one line contains ≥ |A'|·N_1/(f|A'|) ≥ |A'|^{1/d}/f
points of A'. ∎

The step that fails at q = p^r is the list of subgroups of F_q²: an F_p-subspace can meet every line in at
most p points (graphs of x^{p^j}). This is the step named in W30 ("fails in char 3: graph of x³ in F_27²").

NUMERICAL (`scripts/mono_energy.py`): monomial graphs y = x^t, normalised energy E/q³ against cap.

| q | exponents with E/q³ = 1 | max E/q³ among graphs with cap ≤ 8 | random level 2/q | largest E/q³ (t, cap) |
|---|---|---|---|---|
| 27 | t = 3, 9 (cap 3) | 1 | 0.074 | — |
| 32 | t = 2, 4, 8, 16 (cap 2) | 1 | 0.063 | — |
| 31 | none | 0.126 (cap 5, 7) | 0.065 | 0.35 (t = 15, cap 15) |
| 101 | none | 0.055 (cap 5) | 0.020 | 0.36 (t = 50, cap 50) |
| 211 | none | 0.023 (cap 4, 5, 7) | 0.0095 | 0.37 (t = 105, cap 105) |

At primes large energy occurs only with large cap (exponents with gcd(t, p−1) or gcd(t−1, p−1) large, where
x^t or x^{t−1} takes few values). Consistent with B2.

**What does not follow.** Blocking does not force additive coincidences. A blocker with n ≈ 2p has trivial
energy ≍ n² and random energy ≍ n⁴/p² ≍ n². The W30 review found constructed prime witnesses 3–10 % above
random, far from n³/K. So B2 excludes the twisted-graph shape at primes and nothing else. "What replaces
x ↦ x^t at primes" has the answer: nothing; additive maps F_p → F_p are x ↦ ax, and B2 is the stable version.
The whole of angle (b) is W30 Theorem F plus the translation case of rich_maps (1); the remaining implication
"blocking ⇒ additive coincidences" is again the missing inverse step.

## 5. Angle (c): the concrete inequality from Lemma 1 and reciprocal_axes §1

Fix one central collineation g_P per P ∈ S. For a collinear triple τ = {P,Q,R} ⊂ S, entry P *succeeds* if g_P
maps Q to R or R to Q. Let N_j be the number of triples with exactly j successes, N_{≥2} = N_2 + N_3.

**Lemma 5.1 (PROVED).** Σ_τ (number of successes) ≤ Σ_P M1(P), hence N_{≥2} ≤ ½ Σ_P M1(P) ≤ n·max M1 / 2. With
lists of k maps, N_{≥2} ≤ ½·k·Σ_P M1(P).

*Proof.* A success at entry P of {P,Q,R} is witnessed by a hit of g_P with input Q or R and image the other
point; distinct triples at P give distinct hits. ∎

**The external statement** (reciprocal_axes §1, for primes, k ≤ L^B): N_{≥2} = o(n²). **Lemma 1** (wave63_direct):
T3 ≥ (q² − q − 1/4)/2 ≥ c_C·n² for blockers. Together: at primes, N_{≥2}/T3 → 0 for every choice of lists of
size ≤ L^B.

Test (last column of the second table in §2):
- prime blockers: N_{≥2}/T3 = 0.44, 0.09, 0.07, 0.018, 0.0066, 0.0042 at p = 7, 17, 19, 41, 59, 71, equal to
  the random controls. By Lemma 5.1 and Heuristic 1.2 the random level is O(log p / (p log log p));
- S_A at q = 27: 0.265 with N_3 = 234 = 2·C(27,2)/3, i.e. all triples inside a graph succeed at all three
  entries;
- the Klein set at p = 11: N_3 = 28.

So the inequality is satisfied with a factor ≈ p/log p of room by everything random-like, including every
prime witness, and is violated only by the char-3 family. No blocker-specific inequality comes out: Lemma 1
enters only as the normalisation T3 ≍ n². The combination "Lemma 1 + at most one success" is a true
statement about prime blockers with no force.

**One-sided versions are false (PROVED example).** "Few centres carry a rich map" fails for cap-C sets:
if S ⊇ K, K a conic, then every P ∈ S∖K has the harmonic homology with centre P and axis the polar of P, which
preserves K and has p − 1 hits in K if P is an external point and p + 1 if P is internal (p odd). So reciprocity (both endpoints rich, same third point) is essential to reciprocal_axes, and a
lower bound must produce it.

## 6. A constraint on any amplification (PROVED)

**Proposition 6.1.** Let K > 2 and let S be a random subset of PG(2,p), each point independently with
probability δ = K log p / p. With probability 1 − o(1):
- S meets every line, and every line has at most a(K)·log p points, where a ln(a/K) − a + K > 2
  (a(2.1) = 5.7 works);
- every nontrivial central collineation (any centre, any axis) has at most 40·K² log² p hits.
Hence R_k(S) ≤ 40·K²·n·k·log² p for every k.

*Proof.* The first item is the standard union bound over p² + p + 1 lines with Chernoff's inequality. For the
second, fix g ≠ id. The non-fixed points form the cycles of g; colour the pairs {Q, gQ} with three colours so
that pairs of one colour are disjoint. In each colour class the hit indicators are independent with
probability δ², and there are at most p² + p + 1 pairs, so the class sum has mean ≤ 1.1·K² log² p and exceeds
13·K² log² p with probability < p^{−8} (Chernoff in the form Pr[X ≥ t] ≤ 2^{−t} for t ≥ 6·E X, p large). Union
over three classes and < 2p⁵ maps. ∎

**Corollary 6.2.** Suppose an amplification "every cap-C blocker of PG(2,p) has R_k ≥ n²/(f(C)·L^D) for
k = L^B" held for all C ≤ a·log p. Then f(a log p) ≥ p^{1−o(1)}, i.e. f(C) ≥ exp((1/a − o(1))·C), with
1/a ≈ 0.17. The amplification must therefore lose a factor exponential in C; no argument with polynomial
dependence on the cap can work. This is the reciprocal-pair instance of the universal barrier "dense
statistics cannot separate (1..C)-sets from random sets" (BARRIERS_INDEX), and it is independent of the
external theorems.

NUMERICAL: the random controls of §2 (M1 ≈ Poisson extreme value) are consistent with Proposition 6.1.

## 7. Angle (d): other ideas considered

All were checked against TRIED_LOG / BARRIERS_INDEX by keyword.

| idea | step that must fail at 2^r, 3^r | status |
|---|---|---|
| Add elations with centres off S (translations) to the lists, to see the binary family | subgroups of (F_q, +) | upper bound side is rich_maps (1), which already covers it; lower bound side is again 3 parameters per map. Same collapse. The joint object is the approximate stabiliser X_δ of W31-ultra-approx (REPEAT). |
| Fourth "consistency energy" N_4(P) = number of 4-tuples of requests at P met by one map (random level m_P⁴/q) | — | reformulation of M1 large; one-sided versions false by the conic example (§5). No forcing from blocking. |
| Ratio spectrum: c_λ = number of ordered collinear triples of affine ratio λ in a chart; Lemma 1 gives Σ_λ c_λ ≍ n², rich_maps gives c_λ = o(n²) at most centres | subfield generated by λ | blocking forces only the average c_λ ≍ n; concentration is not forced. Close to XR-crossratio (closed: symmetry artefacts only). |
| Union amplification (W49): replace S by ∪_{h∈H} hS for a finite group H to create exact central symmetries | — | gives O(|H|) rich centres, never n/L^{O(1)}; the cap grows to |H|·C. Dead. |
| Sets of involution centres of subgroups of PGL(3,p) as exact extremisers of R_1 (Klein at p = 11, §2) | subgroup classification (Bloom / Mitchell) differs in small characteristic | describes the extremal side only; bounded size or collinear at primes (HEURISTIC). No route to NO. |

None of these is a route. I found no statistic forced by blocking that the twisted families satisfy only
through additivity, other than those already in TRIED_LOG (W30, W31, W32, W40, W44).

## 8. What is PROVED here, what failed

PROVED (elementary, checked numerically):
- Lemma 1.1; Remarks 1.3 (given reciprocal_axes) and 1.4.
- Propositions 3.1, 3.2; Corollaries 3.3, 3.4.
- Proposition B1; Proposition B2 modulo BSG and Green–Ruzsa (REPEAT of W30 Theorem F).
- Lemma 5.1; the conic example.
- Proposition 6.1 and Corollary 6.2.

NUMERICAL: the two tables of §2; the monomial table of §4; the Klein identification at p = 11.

FAILED:
- (a) No growth of R_k/(nk) at primes; the amplification has no numerical support.
- (b) Collapses to W30 Theorem F; blocking does not force additive coincidences.
- (c) The inequality is true and slack by p/log p; nothing is violated.
- (d) No candidate survives.

Not verified here: the external proofs of rich_maps §2 (Tao Lemma 1.4.9 + Sanders) and reciprocal_axes §2
(cubic identity, 63-axes count). Nothing above needs them except Remark 1.3 and the reading of §5.

## 9. Best next step, and odds

- **Do not continue the reciprocal-pair line.** It needs A(C), which is the problem itself with an
  approximate-symmetry conclusion that all prime witnesses contradict at the random level, and which must
  lose exp(Ω(C)) by Corollary 6.2.
- **If the external upper bounds are to be kept as assets**, the useful work is an adversarial review of
  rich_maps §2 and reciprocal_axes §2 as standalone structure theorems ("a cap-C set over F_p has no
  n/L^{O(1)} centres with reciprocal rich central maps"). Their natural extremal examples are identified here:
  K-affine sets for small subfields K ≠ F_2 (§3) and involution-centre orbits (§2).
- **The one remaining selected line** is unchanged from wave 63: nocubic4-xprojection.

Odds:
- that an amplification of R_k from blocking exists and is provable: < 1 %;
- that this wave moves c(PG(2,p)) → ∞ closer: < 1 %, unchanged;
- that rich_maps / reciprocal_axes survive review as stated: about 60 % (they use standard inverse theorems;
  the delicate points are the non-commutative step and the common-component count).

## 10. TRIED_LOG rows (proposed)

- W64-recip-numerics — R_k of the external notes (central collineations with centres in S, reciprocal pairs)
  computed exactly over all q³ forms on stored prime blockers p = 7..103, random controls, S_A (q = 27), the
  external binary family (q = 32) — NUMERICAL: prime blockers at the random level (M1 = Poisson extreme value,
  R_1/n ≈ 1.6, upper bound ≈ ½M1·n); S_A has R_1 = 0.24n²; binary family at the random level; the 21-point set
  at p = 11 is the involution-centre orbit of Klein's group (R_1 ≥ 84). Partial repeat of W31-ultra-approx,
  W34-c5, W59-S2-data (overlap statistics), here with centres in S and reciprocity.
- W64-recip-equivalence — "blocking ⇒ R_k ≥ n²/L^D" — EQUIV to NO_C given reciprocal_axes; the external lower
  bound Ω(nk) uses no blocking (three parameters per map) and is sharp for all k, so only an amplified lower
  bound could help; random blockers with cap ≈ 5.7 log p have M1 = O(log² p), so any amplification loses
  exp(0.17·C) (PROVED).
- W64-recip-subfield — why R_k separates 3^r and not 2^r — PROVED: common-chart reciprocity ⇔ λ + μ = 1;
  closure under (1−λ)x + λy contains F_p(λ)-lines; F_3 via λ = −1 at 3^r (R_1 ≥ C(|H|,2) for subgroups H);
  blind to F_2-additive sets when F_4 ⊄ F_q.
- W64-additive-coincidence — unions of graphs with many additive coincidences at primes — REPEAT of W30
  Theorem F / rich_maps translation case; clean statement B2 (BSG + Green–Ruzsa + subgroups of F_p²);
  monomial-graph data p = 31, 101, 211; blocking does not force the hypothesis.
- W64-two-success — Lemma 1 + "at most one successful entry per triple" — true and slack by ≈ p/log p on every
  random-like set (N_{≥2} ≤ ½ΣM1); violated only by S_A; one-sided versions false (conic ∪ T).

## 11. BARRIERS_INDEX row (proposed)

| Route | Result | Memo |
|---|---|---|
| Amplifying reciprocal pairs of central collineations from blocking (external notes rich_maps / reciprocal_axes / global_reciprocity) (wave 64) | EQUIV / BARRIER: the lower bound Ω(nk) is a parameter count valid for all cap-C sets in all fields and is sharp; the needed amplification is equivalent to NO_C given the external upper bound; prime witnesses at the random level (M1 = Poisson extreme value); any amplification must lose exp(Ω(C)) (random blockers at cap ≍ log p); the statistic detects K-affine structure for subfields K ≠ F_2 only | 2026-12-14_wave64_amplification |

## 12. Reproduction

From `scripts/` (each run under 2 minutes):
- `./run_a.sh` → `out/rk_stats.jsonl` (first table of §2);
- `./run_c.sh` → `out/rk_recip.jsonl` (second table of §2, §5);
- `python3 -B closure_check.py` → `out/closure_check.json` (§3);
- `python3 -B mono_energy.py p r` for (3,3), (2,5), (31,1), (101,1), (211,1) → `out/mono_energy.jsonl` (§4);
- `python3 -B klein_check.py ../../../../results/q11_cap4.txt` → `out/klein_check.json` (§2).
