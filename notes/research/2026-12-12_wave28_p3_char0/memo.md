# W28-p3-char0 — Characteristic-0 question Q and what a char-0 → char-p transfer would need

Program P3, untried item 15 of TRIED_LOG. Read first: W20-bmy-B1B2, W20-bmy-liftA, W20-gadgets-theory, W21-height,
W26-ergodic-loeb, BARRIERS_INDEX. Scripts in `scripts/` (run from the repository root; `lifts.py` needs sympy).
Total CPU used: under one minute, one core, nice 19.

Labels: **[solid]** = proved here and checked numerically; **[solid, cited]** = proved here from a cited theorem
whose statement was checked in the source; **[heuristic]**; **[refuted]**; **[literature]**; **[known, repo]** / **[known]** = correct but already in the repo /
in the literature.

## 0. Question Q, stated precisely

Q(C, K): is there a family of finite sets S_n ⊂ P²(ℂ), |S_n| = n → ∞, with every line meeting S_n in at most C
points and t2 + t3 ≤ K n? Here t_k is the number of lines meeting S in exactly k points (k ≥ 2).
For C = 4 the pair count Σ C(k,2) t_k = C(n,2) gives t2 + 3t3 + 6t4 = C(n,2), so Q(4, K) is the same as
"t4 = n²/12 − O(n)": almost every pair lies on a 4-point line.
Strong form Q*(δ): every n-point configuration in P²(ℂ) with ≤ 4 points per line has t4 ≤ (1/12 − δ) n² for n ≥ n0.
Q* (for some δ > 0) implies "no" to Q(4, K) for every K.

## 1. Why Q is the right char-0 shadow of cap-4 blocking sets

**Lemma 1 [known, repo].** Let S be any point set of size s in a projective plane of order q with every line load ≤ 4. Then
  2(t2 + t3) − 4 t0 = 5s − 4q − 4 − (s − 2q)².
Proof: sum (x_L − 1)(4 − x_L) over all lines and use Σx_L = s(q+1), Σx_L² = s(q+s). Checked on 80 random greedy
cap-4 sets in PG(2,q), q = 7, 11, 13, 16 (`nearblock_identity.py`) and, with t0 = 0, on all 62 stored cap-4
blocking sets (q = 5, 7, 8, 9, 11, 16, 27; `identity_check.py`). This is exactly W3-supersat4 T1
(2026-12-10_wave3_supersat4, "4t0 = Phi + 2(t2+t3)" with Phi = s² − (4q+5)s + 4N; expanding Phi gives the same
identity); it is re-derived here only because Section 3 uses the form with t0.

**Corollary [known, repo].** A cap-4 blocking set (t0 = 0) has t2 + t3 ≤ 3q + 9/8 and |s − 2q − 5/2| ≤ √(6q + 9/4).
So t2 + t3 ≤ (3/2 + o(1)) s: every cap-4 blocking set, in every characteristic, is a
Q-type configuration (K = 1.5 + o(1)). Conversely a cap-4 set with t2 + t3 = O(s) and s = 2q + O(√q) misses only
t0 = O(q) lines (near-blocking). The bound t2 + t3 ≤ 3q + 9/8 is W3-supersat4 T1 ("β4 ≤ 3q + 9/8") and W4-steiner
("max (24q+9)/8"); W21-height Cor 4 has t2 + t3 ≤ (3s−3)/2. The window uses only t2 + t3 ≥ 0. It is not the W20-liftA
window s ∈ 2p + 1.5 ± √(2p − 1.75), which comes from Hirzebruch for W_2-liftable sets and is narrower.

Data (`identity_check.py`, distinct profiles): (q, s, t2, t3, t4) = (5,9,6,4,3), (7,16,9,13,12), (7,20,10,6,27),
(8,23,1,14,35), (9,28,0,0,63) [Hermitian unital, an S(2,4,28)], (11,21,0,28,21) [Klein], (16,39,39,0,117),
(27,54,27,52,208). Hirzebruch defect t2 + (3/4)t3 − s is negative on 16 of 62 sets (those cannot lift to ℂ with
their full profile).

## 2. Status of Q for C = 4

**Prop 2 (real case) [solid].** Over ℝ, Melchior (t2 ≥ 3 + Σ_{k≥4}(k−3)t_k) with t_{≥5} = 0 gives
t4 ≤ (C(n,2) − 3)/7 and t2 + t3 ≥ (C(n,2) − 3)/7. The second bound is not sharp: Melchior directly gives
t2 + t3 ≥ (C(n,2) + 18)/7. So real Q-families do not exist (as stated in W20/W21).

**Prop 3 (Chern inequalities) [solid, known].** Hirzebruch's t2 + (3/4)t3 ≥ n (dual arrangement, multiplicities ≤ 4)
and the whole family listed in W20-bmy-B1B2 have no t4 term; the Hesse arrangement dual (n = 12, t2 = 12, t4 = 9)
and the Klein dual (n = 21, t3 = 28, t4 = 21) reach equality. They neither exclude nor force Q. Nothing new.

**Prop 4 (literature) [literature].** Q* is a weak complex form of Erdős's "Conjecture 12" (no k+1 collinear ⇒
number of k-point lines is o(n²) for k ≥ 4), recalled by Elkies, arXiv:math/0612749, §1: "it is not known that
t_k^{(k+1)} = o(n²) for any k ≥ 4". So Q-NO in the strong form t4 = o(n²) is open even over ℝ; over ℝ only the
Melchior constant 1/14 < 1/12 is available. No complex bound below the trivial n²/12 was found (one web search,
two queries; not exhaustive). Only the paper's existence, title and abstract were re-verified; the quoted sentence and
the "Conjecture 12" label were not re-verified beyond the abstract.

**Theorem 5 (Q fails on curves of bounded degree) [known: RSdZ Cor 6.3].** For every d there is c_d such that every finite
S ⊂ ℂ² lying on an algebraic curve of degree ≤ d, with ≤ 4 points on every line, has
  t4 ≤ c_d · n^{11/6}.
In particular no Q-family (any K) lies on curves of bounded degree.

This is Raz–Sharir–de Zeeuw, arXiv:1504.05012, Corollary 6.3 ("Any n points on an algebraic curve of degree d in ℂ²
determine O_d(n^{11/6}) proper collinear quadruples, unless the curve contains a line"), plus a trivial step for line
components. Known (RSdZ Cor 6.3); recorded here because the repo did not have it.
Proof. Cited input: Raz–Sharir–de Zeeuw, Duke Math. J. 165 (2016), arXiv:1504.05012, Theorem 6.1 (statement
checked in the arXiv text): for irreducible curves C1, C2, C3 of degree ≤ d and S_i ⊂ C_i, the number of proper
collinear triples in S1 × S2 × S3 is O_d(|S1|^{1/2}|S2|^{2/3}|S3|^{2/3} + |S1|^{1/2}|S1|^{1/2} + |S2| + |S3|)
= O_d(n^{11/6}), unless C1 ∪ C2 ∪ C3 is a line or a cubic curve. (A projective S is moved into ℂ² by a line at
infinity missing S.) Assign every point of S to one irreducible component of the curve. Line components carry ≤ 4
points each, so ≤ 4d points sit on line components; every point lies on ≤ (n−1)/3 four-point lines, so ≤ 4d·n/3
four-point lines touch them. Take any other 4-line ℓ = {a,b,c,d}: its 4 triples have all points on components of
degree ≥ 2, and a triple is exceptional (components with union a line or cubic) only if all three points are assigned
to the same irreducible cubic E. Two exceptional triples of ℓ share two points, hence the same E, so ℓ would meet E
in 4 points: impossible for an irreducible cubic. So ℓ has ≥ 3 non-exceptional triples; summing over the ≤ d³ triples
of components, 3(t4 − 4dn/3) ≤ O_d(n^{11/6}). ∎
Remark: this is the char-0 counterpart of the AGY barrier (A01, arXiv:2510.15332) — Elekes–Szabó replaces Weil.
It does not say anything about sets that are not on bounded-degree curves, and cap-4 blocking sets in PG(2,p) are on
no curve of degree o(√p) worth using.

**Q for C = 4 is not settled here** (neither construction nor exclusion). What is settled: real case (Melchior), and
bounded-degree-curve case (Thm 5 = RSdZ Cor 6.3). The general case is at least as hard as a complex Erdős-type 4-orchard bound.

## 3. The transfer that a NO for #1159 would need, and where it fails

Route R: (Q* over ℂ) + (a transfer T from cap-4 blocking sets in PG(2,p) to char 0 that keeps almost all 4-lines)
⇒ A03. Since c(PG(2,3^r)) = 4 for r ≥ 2, T must fail for q = 3^r if Q* holds. Three candidate transfers:

**T1. Witt / Teichmüller lifts [solid + data].** The projective Teichmüller map τ(x) = ω(x) coordinatewise
(ω(0) = 0, ω(g^k) = ζ_{q−1}^k) is well defined on P²(F_q) because ω is multiplicative, and is injective.
(i) Collinear in the lift ⇒ collinear in S (reduction of the determinant), so τ(S) has ≤ 4 points per line.
(ii) Three lifted points are collinear iff a ±-sum of ≤ 6 roots of unity of order q−1 vanishes; by Mann's theorem
such a vanishing sum splits into minimal sums with ratios in μ_30 (up to sign), so only "torsion-coset" collinearities
survive [solid for the criterion; the decay below is heuristic].
Exact test (`lifts.py`, cyclotomic remainder mod Φ_{q−1}): fraction of 4-lines kept by τ:
1.00 (q=5, s=9), 0.33 (7,16), 0.29 (11,21 Klein), 0.73/0.55/0.52 (q=7 test sets), 0.16–0.44 (q=8,9),
0.16 (16,39), 0.11 (27,54). τ is the same for primes and for 3^r (W(F_q) is unramified in both cases), so it cannot
see primality; and it is not the right lift even when a lift exists (the Klein set is liftable over Q(√−7) but τ
keeps 6 of its 21 four-lines). Hensel/deformation lifts (W20-liftA) are also uniform in q and fail empirically
(only the Klein profile lifts at p ≥ 11).

**T2. Archimedean / real lifts [solid].** F_p = Z/p lifts to Z ⊂ ℝ (centred representatives); but every F_q also lifts
to a real field: F_q = O_K/(p) for K = ℚ[x]/(f) with f ≡ (Conway poly) mod p and all roots of f real (used here:
x²+2x−1 for q = 9, x³−4x+1 for 27, x³−3x+1 for 8, x⁴−4x²+x+1 for 16; checked for these four fields, general q
plausible but not proved, and not needed since Prop 6 does not use liftability). So "real lift" is not specific to primes.
**Prop 6 [solid].** Any injective lift Ŝ ⊂ P²(ℝ) of a cap-4 blocking set S keeps at most
(6/7)·(C(s,2) − 3)/(C(s,2) − 3(t2+t3)) ≈ (6/7)(1 + 4.5/q) of its 4-lines.
Proof: Prop 2 for Ŝ (lifted lines inside S-lines, so ≤ 4 per line) and t4(S) ≥ (C(s,2) − 3(t2+t3))/6. ∎
(Liftability is not used: the bound holds for any real s-set with ≤ 4 per line. It is a quantitative form of
W21-height Lemma 2, no real realisation for n ≥ 10.) The O(1/q) term is large: on the stored profiles the bound is
4.71 (q=5), 1.86 (7), 1.41 (11, Klein), 1.03 (8), 0.85 (9, unital), 1.01 (16), 1.025 (27), so it is vacuous (> 1) on
every stored profile except the q = 9 unital; this is why `identity_check.py` prints "all violate the real bound:
False". Maximised over all admissible cap-4 blocking sizes s, the bound is < 1 only from q ≥ 32, and it tends to 6/7.
So for q ≥ 32 (asymptotically 6/7) the real version of T, which needs a kept fraction → 1, is false, prime or not:
route R over ℝ is dead at step T asymptotically; for small q Prop 6 says nothing.
Data (best of 30 random projectivities then centred lift, exact arithmetic in Z[x]/(f)): kept 1.00 (q=5), 0.67, 0.29
(Klein), 0.45–0.60 (q=7), 0.28–0.44 (q=8,9), 0.11 (16), 0.08 (27). Melchior verified on every lift (sanity check
of the exact arithmetic).

**T3. Lefschetz / ultraproduct [solid, standard].** For fixed n, Q*(δ) at size n is a first-order sentence; if true
over ℂ it holds over F̄_p for all p ≥ p0(n, δ). This is the one transfer that automatically separates p → ∞ from
q = 3^r (characteristic 3 is fixed, so never ≥ p0). A03 would follow from Q* plus an effective bound
p0(n, δ) ≤ (1/2 − ε)n (cap-4 blocking sets have n = 2p + O(√p)). First failure point: this effective bound
implies A03 (via Lemma 1) and is at least as strong: it also excludes near-blocking cap-4 sets (t0 = O(p)) and every
n-set in P²(F̄_p), including smaller sets and sets in PG(2,p^k). No converse is known. So it is not a reduction:
the bound is at least as hard as A03. Known effective Lefschetz bounds (arithmetic Nullstellensatz) are exponential or worse
in n, and Brylawski's char-p-only configurations of size 2log₂p + 6 show that linear p0 is false for realisability
statements in general; it could only hold for the specific Q* pattern. This is the barrier of W20-gadgets / W26-loeb
seen from the Q side [heuristic for the "no better tool" part].

**Conclusion on transfer [solid for T1 (i)–(ii) and Prop 6; the T3 comparison is one-directional (the bound implies
A03); heuristic for the meta-claim].** The first point where route R fails is the transfer step, not Q: T1 cannot use
primality, T2 is refuted by Melchior for q ≥ 32 (ceiling < 1, tending to 6/7), and T3 needs an effective Lefschetz
bound that implies A03 and is at least as strong. Even a full proof of Q*
over ℂ would therefore not give A03 without a new p-specific lifting or effective-Lefschetz idea.

## 4. What remains

- Q itself (C = 4): open; the Erdős 4-orchard question over ℂ (bound t4 ≤ (1/12 − δ)n²) is the clean target.
  Testing unions of special orbits of the Hessian, Klein and Valentiner groups for (t2+t3)/n < 1.5 at n > 21 was
  planned but not run. This is different from the W21-height transfers, which already reduced the Klein configuration
  to PG(2,7/9/11/23/25) and Wiman/Valentiner to PG(2,19/25).
- Evidence for primality-blindness of char-0 realisations (repo-known, W21-height): the Klein configuration reduces to
  a 21-point cap-4 blocking set in PG(2,9) (char 3) as well as in PG(2,11). The same char-0 object gives cap-4 blocking
  sets in char 3 and char 11. The lift data here do not separate primes from 2^r, 3^r either (kept fractions 0.29–1.00
  at p = 5, 7, 11; 0.15–0.44 at q = 8, 9).
- Thm 5 with "most of S on a bounded-degree curve" (robust version) is not done.
- Partial liftability (best lift, not canonical lifts) of cap-4 sets at p = 7..17: not done (a nonlinear search).

## TRIED_LOG entry draft

```
### W28-p3-char0 — Char-0 question Q (≤ 4 per line, t2+t3 = O(n)) and the char-0 → char-p transfer
- **Wave / dir:** wave 28, 2026-12-12_wave28_p3_char0 (memo.md; scripts/common.py, identity_check.py, nearblock_identity.py, lifts.py)
- **Direction:** NO (lower bound): reduction analysis plus partial theorem
- **Method & exact parameters:** Identity 2(t2+t3) − 4t0 = 5s − 4q − 4 − (s−2q)² for any cap-4 set (known in repo: W3-supersat4 T1; also W4-steiner), re-checked on 62 stored cap-4 blocking sets (q = 5, 7, 8, 9, 11, 16, 27) and 80 random greedy cap-4 sets (q = 7, 11, 13, 16). Theorem 5: sets on a degree-≤d curve with ≤ 4 per line have t4 = O_d(n^{11/6}); known (Raz–Sharir–de Zeeuw arXiv:1504.05012 Cor 6.3, via Thm 6.1, statement checked), recorded because the repo did not have it. Prop 6: any real s-set with ≤ 4 per line (so any real lift of a cap-4 blocking set) keeps ≤ (6/7)(C(s,2)−3)/(C(s,2)−3(t2+t3)) of its 4-lines (Melchior; quantitative form of W21-height Lemma 2); this is < 1 for all cap-4 blocking sizes only for q ≥ 32 (tends to 6/7) and is vacuous on all stored profiles except the q = 9 unital (q = 27: 1.025). Real lifts exist for q = 8, 9, 16, 27 via totally real number fields (general q plausible, not proved). Exact lift tests: Teichmüller lift (cyclotomic remainder) and real centred lift (Z[x]/(f), best of 30 projectivities) on the 17 distinct profiles. Lefschetz transfer analysed. Literature: Elkies math/0612749 (Erdős Conj. 12 open even over R; only the abstract re-verified); one web search for complex 4-orchard bounds, nothing found.
- **Outcome:** Q for C = 4 not settled; solid: real case (Melchior), bounded-degree-curve case (Thm 5 = RSdZ Cor 6.3, known), Prop 6 (asymptotic). Kept fraction of 4-lines: Teichmüller 1.00 (q=5) down to 0.11 (q=27), real 1.00 down to 0.08; Klein set (liftable) keeps only 6/21 under Teichmüller. Transfer verdict: route "Q* over C + lift" fails at the lift: Teichmüller/Witt/Hensel are uniform in q (cannot use primality), real lifts are capped below 1 for q ≥ 32 (asymptotically 6/7; no cap for small q), Lefschetz separates p from 3^r but needs p0(n) ≤ (1/2−ε)n, which implies A03 and is at least as strong (no converse). Klein reduces to cap-4 blocking sets in both PG(2,9) and PG(2,11) (W21-height): char-0 realisation does not see primality. No new barrier beyond the W20/W21 rows; the only addition is the asymptotic quantitative cap on real lifts.
- **Why it stopped:** Barrier at the transfer step; Q itself is an open Erdős-orchard-type question over C.
- **Untried variants:** Special-orbit unions of Hessian / Klein / Valentiner groups as complex Q-candidates with n > 21 (distinct from the W21-height Klein/Wiman/Valentiner reductions); robust Thm 5 (most points on a bounded-degree curve); best (non-canonical) partial lifts of cap-4 sets at p = 7..17; a complex 4-orchard bound t4 ≤ (1/12 − δ)n² (would settle Q-NO but not A03).
```
