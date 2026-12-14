# Review — W31-modcount (counting (1..C)-sets modulo primes)

Adversarial review of `memo.md`, `scripts/` and `data/` in this directory. Every numerical claim
below was re-checked with independently written code (a plain point-by-point DFS counter, a
cycle-block fixed-set counter with its own field arithmetic, and a shift-set scanner). That code is
not part of this directory. Compute: about 25 CPU-minutes (20 of them on the C = 6 scan), one core, nice 19.

## Verdict per claim

| # | claim (memo) | verdict | evidence |
|---|---|---|---|
| 1 | Exact N(q,C) table, q ≤ 5 | **CONFIRMED** | Independent DFS reproduces every entry: N(2,·) = 0,0,64; N(3,·) = 0,468,4330; N(4,·) = 0,640,370880,1234016; N(5,3) = 0; N(5,4) = 14 611 075; N(5,5) = 708 297 300. Factorisations re-checked. N(7,3) = 0 and N(5,6) were not re-run. |
| 2 | Burnside / orbit / Sylow congruences, 0 failures (q = 3,4,5) | **CONFIRMED (spot check)** | Fix values re-derived independently at (5,4): homology of order 2 → 10595, order-3 element → 142, elation → 0, J3 → 10. 27 156 000 / 372 000 = 73. Not every class was re-run. |
| 3 | Lemma 1: N ≡ 0 mod p, any q = p^h, C < q | **CONFIRMED** | The proof is correct: the U-orbits are {P₀}, L₀∖P₀ and the affine plane, and each case is excluded as stated. Weak, and the memo says so. |
| 4 | Lemma 2 (elation fixes nothing, p > C) | **CONFIRMED, not new** | Same as W14-tangents-A17p (i); the memo credits it. The proof also works for q = p^h (orbits of size p on m∖P). |
| 5 | Lemma 3(a): J3-invariant (1..C)-sets ↔ shift sets A | **CONFIRMED** | Re-derived: orbit x = c + y(y−1)/2, Δ = (1+2α)² + 8β − 8c. An independent scanner gives Fix(J3) = 10, 0, 28, 56, 0, 0, 165, 0 at the 8 stated (p,C) pairs. A direct cycle-DFS gives the same 8 numbers, and also 40 at (5,5), which confirms that the formula fails for C ≥ p. |
| 6 | Lemma 3(c): Weil thresholds 67 / 409 / 2713 | **CONFIRMED, but the text is logically inverted** | The bound 2^{−k}[p − ((k−2)2^{k−1}+1)√p − k2^k] is correct (the w ∈ A correction is conservative), and so are the thresholds. The sentence "A valid A needs some w with χ(w−a) = −1 for all a" says the opposite of the argument: such a w gives load 0, so a valid A must have **no** such w. See REQUIRED edit E1. |
| 7 | Lemma 3(d): scans | **CONFIRMED and EXTENDED** | Independent scan, reduced to 0 ∈ A and (1 or a fixed non-residue) ∈ A. C = 4: J3-invariant sets exist only at p = 5 among primes 5..257. C = 5: only at p = 7 among primes 7..419. C = 6: only at p = 7, 11, 13, 17, 19 among primes ≤ 139, and **none for any prime 140 ≤ p ≤ 1427** (new, about 20 CPU-min, then stopped by a time limit; see E6). |
| 8 | Theorem D: p³ ∣ N(p,C) for p > C when J3 fixes nothing | **CONFIRMED (logic); novelty overstated** | Order-p elements of PGL(3,p) are unipotent, so they are elations or J3, and each class is a single conjugacy class. The stabilisers are therefore p'-groups and orbits have size divisible by p³. But this is just orbit–stabiliser applied to W14-tangents-A17p ("no element of order p stabilises S once p ≥ ((C−1)2^{C−2})²", i.e. p ≥ 149 for C = 4). What is new is only the effective threshold: 7 instead of 149 for C = 4, and 11 for C = 5. See E2. |
| 9 | Boundary check v₅(N(5,4)) = 2 | **CONFIRMED** | |
| 10 | q = 9, C = 4: elation fixes 7398 (13:108, 19:648, 20:1944, 21:1944, 22:2592, 28:162); J3 fixes 279 | **CONFIRMED exactly** | Reproduced with two different models of F₉ (i² = −1 and t² = 2), including the size histogram. |
| 11 | "Theorem D holds verbatim for q = p^h with large p" | **NOT PROVED: conditional, label must be heuristic** | Lemma 2 does transfer. Lemma 3 does not transfer verbatim: over F_q a J3-orbit has size p, not q, and meets only the p lines y ∈ c + F_p, so the parabola parametrisation and the reduction to shift sets in F_p change. The memo itself writes "whenever … the F_q-analogue of Lemma 3 holds" and then states the conclusion unconditionally in §0, §3, §5 and the TRIED_LOG draft. A direct test at q = 25, C = 4 (J3, 130 orbits of size 5) did not finish in the time budget. See E3. |
| 12 | "Theorem D uses primality: refuted" | **ACCEPT the weaker form** | What is actually shown is that the only step that fails at q = 9 is "orbit size p > C", which is a statement about the characteristic. The memo should not claim that the theorem holds at q = p^h until #11 is proved. Either way the NO-route conclusion stands. |
| 13 | M1 (group congruences reduce to invariant sets) | **CONFIRMED** (trivial, correctly labelled) | |
| 14 | M2 gap N ∈ {0} ∪ [p³,∞) | **CONFIRMED.** The c·p⁶ refinement is **plausible, unverified** | The p'-subgroups of PGL(3,p) I checked (monomial (p−1)²:S₃, Singer normaliser 3(p²+p+1), torus normalisers inside GL(2,p), bounded exceptional groups) all have order O(p²). This was not checked against Mitchell's full list, so the label should be "solid-std (sketch, not re-checked)" and not plain solid-std. |
| 15 | M3 polynomial-method budget | **CONCLUSION CORRECT, STATEMENT IMPRECISE** | Alon's Combinatorial Nullstellensatz allows deg = Σt_i = n (equality), not only "< n". So the cheapest encoding (r = 2, h_L = load mod 2, Σd_L = n) is **not** excluded by degree. It is excluded because the relevant coefficient is per(H) ≡ det(H) mod 2, and det(H) = ±(q+1)q^{(q²+q)/2} is always even. For exact encodings over F_r with r > q+1, h_L must vanish at the q+2−C forbidden loads, so d_L ≥ q+2−C (not "q+1 generically"). See E4. The "mod p loses loads" paragraph repeats the wave-26 mod-p-codes barrier (BARRIERS_INDEX row "Mod-p codes / Schur powers"), which must be cited. |
| 16 | M4 transfer-matrix width ≥ n−q−1 open lines | **CONFIRMED (cut-width)**; the **state lower bound is overstated** | The open-line count is proved correctly (two lines always meet). "Any DP … carries at least 2^{n−q−1} states" does not follow: it needs all 2^{open} zero/non-zero patterns to be reachable and pairwise inequivalent (a Myhill–Nerode or rank argument), and that is not given. It is a bound on the naive state space only. See E5. |
| 17 | M5 Fourier identity (F), q = 2 check, first-moment main term 17.09 | **CONFIRMED** | Re-derived the identity. 2⁷(3/4)⁷ = 17.09. |
| 18 | Novelty: N(5,4), N(5,5), exact Fix(J3), thresholds 7 and 11 | **ACCEPT with rewording** | No hit in the repo outside this directory. A quick arXiv query ("blocking sets" + counting) returned nothing relevant. The thresholds improve the W14-tangents-A17p constant 149, and the memo must say so. Fix(J3) as a count is new only as an explicit formula. Its qualitative content is W14 (iii) and AGY Thm 1.2. |
| 19 | Repeat check vs TRIED_LOG / BARRIERS_INDEX | **Partly a repeat** | Theorem D = W14-tangents-A17p + orbit–stabiliser. The M3 mod-p part = the wave-26 mod-p-codes barrier. M5 = the moment barrier (W24-lowerbound-judgement and others). The repo has no prior entry on M1, M2, M4 or the exact counts, so those parts are new for the repo. |
| 20 | Hygiene | **PASS** | No absolute paths and no tooling or authorship mentions in memo.md or scripts/. Labels are present. The run instructions use relative paths. |

## REQUIRED edits (before commit)

- **E1 (logic wording, Lemma 3(c)).** Replace "A valid A needs some w with χ(w−a) = −1 for all
  a ∈ A" with: "A valid A admits **no** w ∉ A with χ(w−a) = −1 for all a ∈ A, because such a w
  gives a line of load 0. For |A| = k the number of such w is at least … > 0 once p ≥ …, so no valid
  A exists."
- **E2 (attribution of Theorem D).** In §0, §3, §5 and the TRIED_LOG draft, state that Theorem D is
  orbit–stabiliser applied to W14-tangents-A17p (iii) (equivalently Szőnyi 1992 / AGY Thm 1.2). The
  new content is the exact Fix(J3) formula and the effective thresholds p_J(4) = 7, p_J(5) = 11, which
  replace the W14 constant p ≥ 149 for C = 4. Do not present "Theorem D" as a new theorem.
- **E3 (prime-power claim).** Relabel "Theorem D holds verbatim for q = p^h with large p" as
  **heuristic / conditional on an F_q-analogue of Lemma 3, not proved**. Add the reason: over F_q a
  J3-orbit meets only p of the q lines y = c. In the claims table, change "Theorem D uses primality —
  refuted" to: "the only step that fails at q = 9 is orbit size p ≤ C (a characteristic statement);
  extension to q = p^h, p > C, is conditional". The q = 9 numbers themselves are confirmed.
- **E4 (M3 precision).** Rewrite the budget condition as: Chevalley–Warning / Brink / Schauz need
  Σ(r−1)d_L < n, and Alon's CN allows Σd_L = n. Add that the borderline parity encoding has leading
  coefficient per(H) ≡ det H ≡ 0 (mod 2), since det H = ±(q+1)q^{(q²+q)/2}. Replace "d_L = q+1
  generically" by "d_L ≥ q+2−C". Cite the wave-26 BARRIERS_INDEX row (mod-p codes / Schur powers) for
  the Lucas / mod-p load-merging remark.
- **E5 (M4).** Change "any DP or transfer matrix … carries at least 2^{n−q−1} states" to "a DP that
  records the zero/non-zero status of open lines has a state space of size up to 2^{n−q−1}; a lower
  bound on the minimal automaton size is not proved". Relabel the "refuted by M4" table row as
  "barrier for naive DP (heuristic for general DP)".
- **E6 (data update, optional but recommended).** The C = 6 gap shrinks: the independent scan finds no
  J3-invariant (1..6)-set for any prime 140 ≤ p ≤ 1427. So Theorem D for C = 6 now holds on
  23 ≤ p ≤ 1427 and p ≥ 2713, and 1429 ≤ p ≤ 2711 remains open. Record this as "review scan, not
  in scripts/" or re-run `j3scan5.py`-style code with C = 6 and add the output to `data/`.
- **E7 (M2 label).** Change "solid-std (Mitchell)" for the c·p⁶ gap to "solid-std sketch, not
  re-checked against Mitchell's full list".

None of these edits changes the route verdict.

## GO / NO-GO for commit

**GO after E1–E5 and E7** (E6 is optional). The data and the main lemmas are correct and
reproducible. The defects are one inverted sentence, over-attributed novelty for Theorem D, an
unconditional statement of a conditional prime-power claim, and over-stated forms of M3 and M4. All
of these are text fixes.

SURVIVES AS ROUTE TO PROOF: no — every provable congruence (Sylow, orbit, Theorem D = W14-A17p + orbit–stabiliser) is satisfied by N = 0. Existence reduces to invariant-set search (M1), and non-existence to N < p³ ⇔ N = 0 (M2), which is the problem itself.
