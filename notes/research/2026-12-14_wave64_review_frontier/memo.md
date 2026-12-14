# Wave 64 — adversarial review of the frontier notes (rich_maps, reciprocal_axes, global_reciprocity)

Date: 2026-12-14. Labels: PROVED / SKETCH / HEURISTIC / NUMERICAL / FALSE / UNCHECKED.
Verdict scale: CORRECT / GAP_FIXABLE / GAP_SERIOUS / FALSE / UNCHECKED.
Input: the external notes (research/alteration, bf806bc), read-only copy; files `rich_maps.md`,
`reciprocal_axes.md`, `global_reciprocity.md`, `binary_spread.md` and their `.py` scripts.
Literature: Asgarli–Ghioca–Yip, arXiv:2510.15332 (DCC 94 (2026) 217). Their curve-union theorems concern
unions of boundedly many curves of bounded degree. The binary family reviewed in §4 is a union of five graphs
of degree t = √(2q), so it lies outside that class.
Related earlier work of ours: W30-sumproduct (Theorem F, TRIED_LOG) is the translation-only case of
rich_maps (1), with the same Sanders input, and already records that only large characteristic is used.

## 0. Summary

- No error was found in any proof step of the three notes that I read line by line (table in §1).
  The proofs rest on two cited theorems. Sanders, arXiv:1011.0107, Theorem 1.1 was checked against the arXiv
  text and is quoted correctly. The non-commutative Balog–Szemerédi–Gowers lemma cited from Tao's expander
  book could not be opened (host blocked); the statement used is the standard one with polynomial losses
  (Tao, Combinatorica 28 (2008), Thm 5.4), so only the lemma number is unverified.
- **The claimed role of primality is FALSE.** rich_maps (1), hence the reciprocal_axes theorem, hold
  verbatim over F_{p^r} whenever the characteristic p exceeds a fixed power of L(n); for cap-C sets in
  AG(2,p^r) this is every r ≤ c(log q)^{7/8}, in particular r = 2 (§2). The whole frontier is a
  large-characteristic statement, as wave 63 found for the earlier chain.
- The binary family is confirmed from the definition at q = 32, 128, 512, 2048: every line meets it in
  1..10 points, and it is dispersed (§4).
- The gap "Ω(nk) against n²/L^D" is real, but "prime-specific amplification" is a relabelling of the
  problem: given the upper bound, the amplification statement holds for a field iff that field has no
  cap-C blocker (§5). Stored prime witnesses at p = 13, 17, 19 have central maps at the level of random
  cap-C sets, i.e. R_k ≈ nk behaviour as far as such small sets can show.

## 1. Verdict table

| # | claim (location) | verdict | reason |
|---|---|---|---|
| 1 | rich_maps §2, group estimate: symmetric F ⊂ F_p^d ⋊ F_p^*, n/L^{O(1)} ≤ \|F\| ≤ nL^{O(1)}, ≤ L^{O(1)} points on every parameter line ⇒ energy < n³/L^{O(1)} | CORRECT (PROVED modulo the two citations) | every step recomputed (§2.1); works in the non-abelian group because all non-abelian content is reduced to translations by commutators |
| 2 | rich_maps §3, identity Σ_g w(w−1) = Σ_h r_h² ≤ (C−1)n²(n−1), parameter-line bound m ≤ 2CL^B, energy ≥ n³/L^{O(1)} | CORRECT (PROVED; identity also NUMERICAL) | double counting and two Cauchy–Schwarz steps check; identity asserted in `rich_maps_fields.py` on every set |
| 3 | rich_maps (1): #{g : \|A∩gA\| ≥ n/L^B} < n/L^B, A cap-C in AG(2,p) | CORRECT, ineffective | follows from 1 + 2; "eventually" means roughly log n > (cB')^{56} with the Sanders exponents (HEURISTIC estimate, §2.3) |
| 4 | rich_maps §1, sentence "the distinction exploited is that a nonzero additive subgroup over a prime field contains a full ambient-field line" as a prime/non-prime distinction | FALSE as an interpretation | F_p·v ⊂ F_q·v, so in F_q² a nonzero subgroup contains p collinear points; (1) holds over F_{p^r} for p > L^{O(1)} (§2.2) |
| 5 | rich_maps §1, centre corollary (all but < n/L^B centres need Ω(L^B) ratios) | CORRECT (PROVED) | unique fixed point + Σ k(k−1) ≥ 2Σ(k−1); n − p ≥ n/3 follows from Blokhuis' 3(p+1)/2, no need for deficit.md |
| 6 | rich_maps §1, (1) fails on the binary family | CORRECT (PROVED + NUMERICAL q = 32, 128) | x ↦ x^t is additive; min overlap 44/156 and 140/636 over all q translations |
| 7 | rich_maps §4, five alignments | UNCHECKED | depends on ratio_cycles.md and grid_dispersion (4), not in scope |
| 8 | reciprocal_axes §2 (1): reciprocity ⇔ l_P(Q) m_Q(P) = 1; cubic (2) | CORRECT (PROVED) | two-dimensional span comparison; (2) from linearity of m_Q |
| 9 | reciprocal_axes §2: dense reciprocity graph ⇒ Ω(τ³n) good centres with one common axis, τ = ρ⁴/100 | CORRECT (PROVED) | counting constants recomputed; the 63-axis bound (36 secant + 27 tangent lines) and the 3C + 9 intersection bound hold; attempts to break it in §3 |
| 10 | reciprocal_axes §1/§3: fewer than n²/L^D ordered reciprocal pairs with lists ≤ L^B, independent axes, PG(2,p) | CORRECT conditional on 3 | random selection keeps density L^{−D−2B}; same-axis maps with distinct centres are distinct scalar affine maps; also valid over F_{p^r} of large characteristic |
| 11 | reciprocal_axes §1 corollaries on collinear triples | CORRECT conditional on 10 | two successes in a triple give a reciprocal pair after appending inverses |
| 12 | reciprocal_axes §4, one-pencil random model | CORRECT (PROVED) | union bound (3eC²/r)^r against p³ forms |
| 13 | global_reciprocity §1: R_k(S) ≥ c(C,ε) n min(k,n) for n ≥ (1+ε)q | CORRECT (PROVED), elementary | three requests per map by interpolation; greedy budget C + C(C−2) per vertex; uses no blocking beyond the size |
| 14 | global_reciprocity §2 (1): #{x : F(x,x^t) = 0} ≤ 2e² | CORRECT (PROVED) | σ²(F) = F², F ∤ σ(F) for irreducible F, Bézout with deg σ(F) ≤ 2e |
| 15 | binary_spread §1 / global_reciprocity §3: S meets every line of PG(2,2^{2j−1}) in 1..10 points, \|S\| = 5q − 3 | CORRECT (PROVED + NUMERICAL q = 32, 128, 512, 2048) | trace argument recomputed by hand; full line spectra in §4 |
| 16 | S is dispersed (≤ 10e² + 1 points on a degree-e curve) | CORRECT (PROVED; NUMERICAL sanity) | from 14; random and interpolated conics/cubics at q = 32, 128 carry ≤ 20 points |
| 17 | global_reciprocity §3: a projectivity with > 18 hits X_d → X_f is diagonal affine | CORRECT (PROVED) | Bσ(H) − bHσ(A) has degree ≤ 3; derivative argument in X, then in X² |
| 18 | global_reciprocity §4: ≤ 451 nonfixed hits per central map at centres ≠ O, V; R_k ≤ 451nk + 1 | CORRECT (PROVED + NUMERICAL) | λ = d/f, 1−λ = h/f forces d + h = f, excluded for D (also when two of d, h, f coincide); exhaustive maxima 42, 38, 39, 40, 44 at q = 32 reproduced |
| 19 | global_reciprocity §5: "a prime-specific step is still needed" | GAP_SERIOUS as a programme statement (not a proof error) | the upper bound is not prime-specific (row 4), and the missing step is equivalent to the conjecture itself in that characteristic range (§5) |
| 20 | binary_spread (1), frame bound O(q^{7/2} + \|E\|q²) | UNCHECKED | not used by the three frontier notes; only §1 of binary_spread is used |

## 2. Question 1 and 2: rich_maps

### 2.1 The proof of the group estimate, step by step (PROVED modulo citations)

Notation as in the note: G = F_p^d ⋊ F_p^*, (v,a)(w,b) = (v + aw, ab), K = L^{O(1)}.

1. BSG. Energy ≥ n³/K with \|F\| ≈ n up to K gives a K^{O(1)}-approximate group H, \|H\| ≤ K^{O(1)}n, and a
   coset with \|F ∩ gH\| ≥ n/K^{O(1)}. This is the standard non-commutative statement; it holds in every
   group, so the semidirect product causes no difficulty.
2. Non-commuting case. A commutator of two elements of H is a nonidentity translation (v,1) ∈ H⁴;
   conjugating by h ∈ H with scalar λ gives (λv,1) ∈ H⁶. Then (a_g λv,1)·D ⊂ gH⁷, and for a fixed output the
   inputs lie on the parameter line {(u + sv, a)}, each input determining λ. Hence
   \|Λ\|·\|D\| ≤ L^{O(1)}\|H⁷\|, so \|Λ\| ≤ L^{O(1)}. Checked.
3. Commuting case with a scalar ≠ 1. The centraliser of (w,a), a ≠ 1, is {((1−b)x, b)}, a parameter
   line; its left translate gH is again a line (u + cx − b'x, b'). So \|D\| ≤ L^{O(1)}, contradiction. Checked.
4. Slice. A constant-scalar slice U of D has \|U\| ≥ n/L^{O(1)}, U − U ⊂ gH²g^{−1}, U + U − 2u₀ ⊂ gH⁴g^{−1}.
   So \|U + U\| ≤ K'\|U\| with K' = L^{O(1)}.
5. Sanders, Theorem 1.1 with A = S = U (statement verified against arXiv:1011.0107): 2U − 2U contains a proper
   symmetric coset progression of dimension O(log⁶ 2K') = O((log n)^{3/4}) and size ≥ n^{1−o(1)}.
   If its subgroup part is nonzero it contains F_p·v (p collinear points). Otherwise the longest side has
   length ≥ exp(Ω((log n)^{1/4})), which exceeds every fixed power of L = exp((log n)^{1/8}).
6. U + P ⊂ (slice of) gH⁵ and each sum has ≤ L^{O(1)} representations because s − P is collinear.
   So \|P\| ≤ L^{O(1)}, contradiction.

The energy step of §3 is also right: Σ_{g,h∈F}\|A_g ∩ A_h\| ≥ δ²n\|F\|², \|A_g ∩ A_h\| ≤ w(g^{−1}h), at least
δ²\|F\|²/2 pairs have w(g^{−1}h) ≥ δ²n/2, the quotients take ≤ nL^{O(1)} values by the second-moment
identity, and Cauchy–Schwarz gives E(F) ≥ δ⁴\|F\|⁴/(4nL^{O(1)}) ≥ n³/L^{O(1)} because \|F\| ≥ n/L^B.

### 2.2 Primality is not used (answer to question 2)

PROVED modulo the same two citations. The only field-dependent sentence is "for a nontrivial subgroup take
a line of size p by primality" (step 5). Over F_q, q = p^r, a nonzero subgroup M of F_q² contains
F_p·v = {kv : k ∈ F_p} for any v ∈ M∖0, and F_p·v ⊂ F_q·v, which is an F_q-line through the origin. So M
contains p collinear points (checked exhaustively at q = 25, 49: all 156 and 400 subgroups of order p).
Everything else in §2–§3 is field-independent:
- parameter lines are F_q-lines and the bound m ≤ 2CL^B uses only the cap;
- an arithmetic progression {kv} is collinear in any characteristic;
- BSG and Sanders are group statements.

Hence step 6 gives the contradiction as soon as p > L(n)^{B'} for the fixed exponent B' of the proof.
A cap-C set in AG(2,q) has n ≤ (C−1)(q+1) + 1, so p ≥ (n/C)^{1/r}. Therefore:

**(1) holds for cap-C sets in AG(2,p^r) for every fixed r, and more generally whenever
r ≤ c(log q)^{7/8}; it can fail only when the characteristic is at most L(n)^{O(1)}.**

Consequences:
- reciprocal_axes §1 holds over the same fields (its reduction is projective geometry over any field).
- The lower bound of global_reciprocity §1 also transfers. A cap-C blocker in PG(2,p^r) with p ≥ C has
  size ≥ 3(q+1)/2: a smaller one contains a small minimal blocking set, whose line intersections are
  ≡ 1 mod p (Szőnyi 1997), so some line carries ≥ p + 1 > C points. SKETCH (classical input, not re-derived).
- So the frontier chain says nothing that separates F_p from F_{p²}. It is consistent with what is known:
  Baer subplanes have cap p + 1, and no bounded-cap blocker is known in PG(2,p²) for large p
  (W30 deepen searches at q = 25, 49, 121 found none for cap 4).
- Any completion of this route would prove c(PG(2,p^r)) → ∞ for fixed r as well. That is not known to be
  false, but it means the route cannot be "prime-specific"; the resource is large characteristic. This
  matches the wave 63 judge verdict on the earlier chain and W30 Theorem F.

NUMERICAL (`scripts/rich_maps_fields.py`, `out_rich_maps_fields.txt`). Simulated annealing over cap-4 sets
of size n = q and 3q/2 in AG(2,q), maximising Σ_{g≠id} w(g)⁴, 60 000 steps (20 000 for q ≥ 47), two runs
each. Rich-map counts N(τ) = #{g ≠ id : w(g) ≥ τn}:

| q | n | max w | N(n/2) | N(n/3) | N(n/4) |
|---|---|---|---|---|---|
| 23 | 23 | 22, 22 | 16, 6 | 43, 29 | 77, 78 |
| 25 | 25 | 24, 24 | 9, 9 | 18, 18 | 60, 60 |
| 23 | 34 | 34, 34 | 1, 13 | 21, 61 | 33, 81 |
| 25 | 37 | 36, 36 | 1, 1 | 16, 1 | 49, 9 |
| 47 | 47 | 32, 15 | 1, 0 | 3, 0 | 22, 3 |
| 49 | 49 | 12, 24 | 0, 0 | 0, 1 | 0, 1 |
| 47 | 70 | 14, 13 | 0, 0 | 0, 0 | 0, 0 |
| 49 | 73 | 14, 16 | 0, 0 | 0, 0 | 0, 0 |

Reading: at these sizes a cap-4 set can be given a full point reflection (max w = n − 1 or n) and a dozen
maps with w ≥ n/2, equally at q = 23 and q = 25. This is far from the asymptotic regime of (1) (L(n) is
below 5 for n < 10⁸), so the table neither supports nor contradicts (1). It shows no visible difference
between a prime field and F_{p²}, in agreement with the proof. Annealing at q = 47, 49 is under-converged
(few steps, results differ between the two runs); those rows are not evidence either way.

### 2.3 Remarks on strength (HEURISTIC)

- Ineffectivity. With K' = L^{B'}, Sanders gives rank ≤ cB'⁶(log n)^{3/4}, so the longest side is
  ≥ exp((log n)^{1/4}/(cB'⁶)); it beats L^{B'} only when (log n)^{1/8} > cB'⁷. With B' ≥ 10 this is
  log n > 10^{56}. The statement has no content for any plane one can compute in.
- Not tight in the other direction either. Generic projections of {0..C−1}^d into F_p² have cap C (W30
  Prop Q); they have about L^{cB log log n} translations with overlap ≥ n/L^B. So the number of rich maps of
  a cap-C set over a prime field can exceed every fixed power of L. This is consistent with (1) and shows
  that (1) cannot be sharpened to a bound L^{O(1)}.

## 3. Question 3: attempts to break reciprocal_axes

All attempts failed; the reduction stands (PROVED conditional on rich_maps (1)).

1. Lifts. Identity (1) depends on fixed lifts of P and Q on both sides; the note fixes them. Fine.
2. Degenerate cubics. If F_P ≡ 0 then l_P divides l₁l₂l₃, so the axis of P is a base axis; these are set
   aside. If P lies on a side of the base triangle (some c_i = 0), F_P is reducible but nonzero. Fine.
3. Common components of F_P and F_R with different axes.
   - Line components: ≤ C points of S each, ≤ 3C in total.
   - A common nonlinear component Y: restricting F_R to the axis l_R = 0 gives l₁l₂l₃, so the axis of R
     meets Y only inside Y ∩ {l₁l₂l₃ = 0} (≤ 3d points). Two distinct intersection points: ≤ C(9,2) = 36
     lines. One point with multiplicity d: Y has multiplicity < d there (it is irreducible and nonlinear),
     so the line is one of ≤ d − 1 tangent lines; ≤ 27. Total ≤ 63.
   - After removing common components, Bézout gives ≤ 9.
   I found no configuration where two centres with different, non-listed axes share more than 3C + 9
   common neighbours.
4. Greedy/Cauchy–Schwarz. (rτn)² ≤ n(rn + (3C+9)r²) gives r ≤ 2/τ² once τ²n > 2(3C+9); true since
   τ = L^{−O(1)}. Each chosen centre removes ≤ 64 axes. Fine.
5. Distinctness after sending the axis to infinity. One map per centre; a homology has its centre as unique
   affine fixed point, an elation is a translation in the direction of its centre. Distinct centres give
   distinct maps. At most 2C hits are lost on the axis. Fine.
6. Density bookkeeping. 3.125τ − τ ≥ τ for the number of good centres; triples of neighbours
   d(d−1)(d−C) ≥ d³/2 for d ≥ ρn/2. Fine.

What the theorem does not do: it is an upper bound on a statistic that nothing forces to be large. Its own
§4 shows that prescribed loads on one pencil are compatible with every central map having O(log p/log log p)
hits.

## 4. Question 4: the binary family

Definition used (binary_spread §1): q = 2^{2j−1}, t = 2^j, D = four F₂-independent elements and their sum,
S = ∪_{d∈D} {(x, d^{t−1}x^t)} ∪ {V = (0:1:0)}.

By hand (PROVED): for slope u^{t−1} ≠ 0 and intercept h, the substitution x = uz/d gives z^t + z = dh/u^t;
the map z ↦ z^t + z has kernel {0,1} and image the trace-zero hyperplane; the five traces Tr(dh/u^t) sum to
zero, so 1, 3 or 5 of them vanish, giving 2, 6 or 10 points (6 when h = 0). Horizontal lines carry 1 or 5
points, vertical lines 2 or 6, the line at infinity 1.

NUMERICAL (`scripts/binary_family.py`, own field arithmetic, D = {1, g, g², g³, 1+g+g²+g³};
`out_binary_family.txt`), all q² + q + 1 lines:

| q | \|S\| | line spectrum (load: number of lines) |
|---|---|---|
| 32 | 157 | 1: 2, 2: 311, 5: 31, 6: 682, 10: 31 |
| 128 | 637 | 1: 2, 2: 5081, 5: 127, 6: 10414, 10: 889 |
| 512 | 2557 | 1: 2, 2: 81761, 5: 511, 6: 164542, 10: 15841 |
| 2048 | 10237 | 1: 2, 2: 1310081, 5: 2047, 6: 2624254, 10: 259969 |

So S meets every line in 1..10 points, with exactly two tangent lines (y = 0 and the line at infinity).

Dispersed: yes. PROVED by (1) of global_reciprocity §2: a curve of degree e carries ≤ 10e² + 1 points of S,
uniformly in q. NUMERICAL sanity: 20 000 random conics and cubics and 3 000 conics through five points of S
at q = 32 carry ≤ 20 points (bounds 41 and 91); same maxima at q = 128.

Central maps: exhaustive over all 31 743 nonidentity central maps at each of five representative centres at
q = 32: maxima 42, 38, 39, 40, 44 nonfixed hits, identical to the external script. At q = 128, all
homotheties plus 20 000 random central maps per centre: maxima 47, 43, 43, 42, 44 (bound 451, \|S\| = 637).
The sampled q = 128 figures are a sanity check, not an exhaustive maximum.

The family has cap 10 and lives in odd-degree binary fields only. Smaller caps are known in
PG(2,2^r) (TRIED_LOG, cap 5 for even r ≥ 4), so it is not an extremal example; its value is the bounded
hit count of central maps together with dispersion.

## 5. Question 5: is the gap real, and can a prime-specific amplification exist?

Logical status (PROVED from the reviewed statements). Fix C, B, D. Let AMP be: "every cap-C blocker S in
PG(2,q) has lists of ≤ L^B central maps per point with ≥ n²/L^D reciprocal pairs". By reciprocal_axes, in
large characteristic no cap-C set has such lists. So in that range AMP ⇔ "there is no cap-C blocker".
The amplification is the conjecture, restated; it is not a smaller target. For the same reason AMP is
false at every q where a cap-C blocker exists and the upper bound applies.

Size of the gap (HEURISTIC). The lower bound Ω(nk) is the interpolation count: one central map serves three
requests. The union bound of reciprocal_axes §4 suggests that a set without algebraic symmetry has
O(log p/log log p) hits per central map, so R_k ≤ nk·O(log p), far below n²/L^D for k ≤ L^B. Closing the
gap needs about n/L^{O(1)} centres each carrying a central map with n/L^{O(1)} hits, that is, a positive
"L-proportion" of approximate central symmetries. Nothing in the blocking condition is known to produce
even one map with more than O(log p) hits.

NUMERICAL (`scripts/reciprocity_prime.py`, `out_reciprocity_prime.txt`). Exhaustive over all p³ central
maps at every centre. h = nonfixed hits of a map; E = pairs whose line has a third point (R_k ≤ E);
U_k = ½Σ_P min(deg P, top-k hit sum) ≥ R_k; L_k = pairs realised by a coordinated greedy choice ≤ R_k.

| set | n | E | mean h | mean / max over P of max h | random cap-C control (mean h; mean / max of max h) | U₁/n, U₃/3n, U₈/8n | L₁/n, L₃/3n, L₈/8n |
|---|---|---|---|---|---|---|---|
| q7_cap4 | 16 | 111 | 3.28 | 8.56 / 10 | 2.97; 7.96 / 10 | 4.28, 2.31, 0.87 | 2.56, 2.31, 0.87 |
| q11_cap4 | 21 | 210 | 2.91 | 16.00 / 16 | 2.37; 8.05 / 10 | 8.00, 3.33, 1.25 | 4.00, 3.19, 1.25 |
| q13_cap5 | 29 | 352 | 4.36 | 12.03 / 16 | 3.76; 10.94 / 14 | 6.02, 4.05, 1.52 | 2.76, 3.17, 1.52 |
| q17_cap5 | 44 | 862 | 5.65 | 14.91 / 18 | 5.21; 14.33 / 20 | 7.45, 6.51, 2.45 | 3.05, 3.74, 2.45 |
| q19_cap5 | 50 | 1148 | 5.79 | 15.92 / 20 | 5.38; 15.15 / 18 | 7.96, 7.35, 2.87 | 3.18, 3.81, 2.87 |

Reading:
- p = 13, 17, 19: the richest central map at a centre has 12–16 hits on average, the same as for random
  cap-5 sets of the same size that are not blocking. R_k/(nk) lies between about 3 and 8 for small k and
  R_k saturates at E once k ≈ 8. This is R_k ≈ nk behaviour, with a constant a little above the guaranteed 3
  only because p is small (a random map already has about 5.5 hits when n ≈ 2.6p).
- p = 11: the stored 21-point set is exceptional. At all 21 centres the richest central map preserves S
  (16 nonfixed hits + fixed points), with line spectrum 4: 21, 3: 28, 1: 84. This is the incidence pattern
  of the 21 involution centres of a group of order 168 (TRIED_LOG records a Klein stabiliser 168; the
  identification of this particular file with it is HEURISTIC, the invariance under 21 central maps is
  NUMERICAL). Here rich maps exist because the witness is a symmetric object at a tiny prime, not because
  blocking forces them; the p = 13, 17, 19 witnesses have no centre whose richest map preserves S.
- These sets have n ≤ 50, where L(n) ≈ 3.3. They cannot test an asymptotic statement; they only show that the
  known prime witnesses give no sign of forced amplification.

Assessment. The gap is real and is the full difficulty. I see no mechanism for a prime-specific
amplification, for three reasons:
1. the upper-bound side is a large-characteristic statement, so any amplification compatible with it must
   also hold over F_{p²} with p large;
2. the amplification is equivalent to non-existence of blockers in that range;
3. the binary family shows that blocking + cap + dispersion do not force a single rich central map in
   general, and the only place where characteristic 2 enters that example is σ² = Frobenius, which gives no
   handle on what large characteristic should force instead.
A different incompatible statistic would have to be one that the binary family violates and that is
sensitive to the characteristic being large; the present notes do not propose one.

## 6. What to record

- TRIED_LOG candidates (not written by this memo):
  - W64-review-frontier: rich_maps / reciprocal_axes / global_reciprocity reviewed, no proof error found;
    primality claim FALSE (large characteristic suffices, valid over F_{p^r}, r ≤ c(log q)^{7/8});
    binary (1..10)-family confirmed at q = 32..2048; amplification ⇔ conjecture.
  - The non-abelian (scalar affine) form of W30 Theorem F — not found in TRIED_LOG / literature read
    before these external notes; the translation case is W30.
- Not reviewed here: rich_maps §4, binary_spread (1) (frame bound), ratio_cycles.md, deficit.md.

## 7. Reproduction

All scripts: Python 3 + numpy, run with `python3 -B`.
- `scripts/binary_family.py` (11 s): line spectra, dispersion samples, central-map hits → `out_binary_family.txt`.
- `scripts/reciprocity_prime.py` (12 s): R_k statistics on results/q*_cap*.txt and controls → `out_reciprocity_prime.txt`.
- `scripts/rich_maps_fields.py 60000` (about 6 min): subgroup check and annealing → `out_rich_maps_fields.txt`.
