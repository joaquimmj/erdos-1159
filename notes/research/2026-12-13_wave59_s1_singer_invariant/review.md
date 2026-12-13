# Review of W59-S1-singer (Singer-subgroup-invariant sets): adversarial check

Reviewer, 13 December 2026. One core, nice 19, about 25 min of compute. Scratch scripts were independent of
`scripts/`. They rebuild PG(2,p) from a companion matrix whose projective orbit has length N, and use the line z = 0
as D. No code was shared with `singer.py`.

## 0. AGY check (done first, as the user asked)

- I downloaded arXiv:2510.15332 v2 HTML again and extracted Thm 1.2, 1.3 and 3.1 verbatim.
  - Thm 1.2: q odd; no blocking set from fewer than c₀ log q geometrically irreducible conics.
  - Thm 1.3: degrees in {2..d}, char p > d, ℓ(q) → ∞.
  - Thm 3.1: every component reflexive and of degree ≥ 2; not blocking for q large in terms of the *total* degree d̃.
- A text search of v2 finds 0 hits each for "Singer", "torus", "cyclic", "subgroup" and "invariant".
- The memo's AGY summary (§0) and its `novelty_log.md` entry (line 42 ff.) are accurate.
- The memo does not re-prove any AGY statement. Its content concerns subgroups of unbounded order d and index m, and
  asymptotic statements for q → ∞. That is the focus the user asked for.
- AGY are cited in §0, §9 and the TRIED_LOG draft. **Verdict: OK.**

## 1. Per-claim verdicts

| # | Claim | Verdict |
|---|---|---|
| 1 | Set-up: Σ_x L(x)L(x+h) = d + q[h=0], so \|L̂\|² = q | **CONFIRMED.** Re-derived: the nonzero differences of D hit each nonzero residue of Z_N once, giving d − 1 + (q+1) at h = 0. |
| 2 | Theorem A(1): C ≥ max L ≥ (q+d)/(q+1) | **CONFIRMED.** One line; it is the size bound \|S\| ≥ d against \|S\| ≤ CN/(q+1), as the memo says. Not new (A16(C), W56 Cor 2a); the memo labels it correctly. |
| 3 | Theorem A(2): Σ_j(Λ−λ)² = qk(m−k)/m, plus Bhatia–Davis | **CONFIRMED.** Re-derived: Σ Λ² = k²d + qk and mλ² = k²(q+1)²/m, so the difference is qk(m−k)/m, using dm = N. The rewritten form (q/(q+1))λ(1−λ/(q+1)) is the same quantity. |
| 4 | C → ∞ when d/q → ∞, with the index allowed to → ∞ as well | **CONFIRMED.** It is an asymptotic statement with order and index both unbounded, as asked. It is trivial in strength, and the memo says so. |
| 5 | Lemma E: d₁ \| a² − ab + b², so d₁ ≤ 3(deg F)² | **CONFIRMED, but not sharp (REQUIRED edit 1).** The argument is correct. However a = −Δ₀, b = Δ₂ and a − b = Δ₁, so \|a\|, \|b\|, \|a−b\| ≤ e. On that hexagon the maximum of a² − ab + b² is **e²**, reached at the vertices (e,0), (e,e), …. The point (e, −e) used by the memo is not admissible. So d₁ ≤ e². |
| 6 | Theorem B: an orbit of size d lies on no curve of degree < √(d/3) | **CONFIRMED, and improvable to < √d.** Case 2 (gcd/Bezout telescoping) already gives d ≤ (deg R)² ≤ e². With edit 1, Case 1 does too. So **d ≤ e², i.e. e_min ≥ √d**. A16(B)'s binomial curve gives e_min ≤ ~√(4d/3), so e_min is pinned within a factor 2/√3 ≈ 1.155, not 2. |
| 7 | Numerical check of Theorem B (40 pairs) | **CONFIRMED, independently.** My own construction and rank code gives (13, 61) → 9, (29, 67) → 9 and (37, 201) → 16, matching `curve_degree.txt`. New larger cases: (31, 331) → 21 and (43, 631) → 29. All satisfy √d ≤ e_min ≤ √(4d/3) + 0.1. Char-3 sanity check, Baer orbit (q = 81, d = 91): Lemma E needs 91 \| a + 81b, and the minimum is (a,b) = (10,1), i.e. e ≥ 10. That equals the degree q' + 1 = 10 of x⁹y − xy⁹, so Lemma E is sharp there. |
| 8 | Consequence for AGY: ℓδ ≥ √(d/3) (→ √d); excludes O(log q)-curve families once d ≥ (log q)^{2+ε} | **CONFIRMED.** Correct and relevant: it is exactly the statement that K_Singer with d → ∞ lies outside AGY Thms 1.2/1.3/1.4/3.1, even as a subset. Contrast with K_r (torus, bounded r inside AGY) is correct. |
| 9 | Novelty of Theorem B ("not found in the repo / literature read") | **PLAUSIBLE, keep the wording.** Repo grep (Eisenstein norm, a² − ab + b²) finds no lower bound; A16(B) has the same lattice a + bq ≡ 0 (mod d) but only for the upper bound and for lines. The literature on cyclic arcs (Kestenband 1981, Ebert 1985, Boros–Szőnyi 1986, Fisher–Hirschfeld–Thas 1986) gives orbits *on* curves of degree ≈ √d (Hermitian intersections), i.e. upper bounds. The torus-character step of Lemma E is standard. I found no lower-bound statement. |
| 10 | §4: inside the window only C ≥ 4 is available from \|L̂\|² = q; robust variance form gives O(C²/q) | **CONFIRMED as a no-go.** "Exactly C ≥ 4" is asymptotic. Instance-wise BD reaches 5–6 in the window (e.g. (47, m=37) BD 5), and §6 says so. Wording nit only. |
| 11 | §5 window-emptiness statistics, p ≤ 10⁵ | **CONFIRMED, independently** (sympy, own code). 10⁴–10⁵: N prime or 3·prime 14.48%; no divisor in [10, N/10] 17.8%; no divisor in [√p, N/√p] 35.5%. All match. At 10–99 the √p column differs (mine 57%, memo 48%) because the script uses ⌊√p⌋. Cosmetic (edit 3). The list 5, 17, 41, 59, 71, 89, 101, 131 (no index 2 ≤ m ≤ 2p+2) is confirmed. "Upper end never matters" is confirmed: the smaller factor is ≤ √N < 2(p+1). |
| 12 | §6 exact min-cap table, CP-SAT | **CONFIRMED on all instances re-solved.** Exhaustive brute force over all T ⊂ Z_m with my own Singer model: (7,3) 4, (11,7) 6, (11,19) 4, (13,3) 7, (23,7) 10, (29,13) 8, (37,7) 8, (37,21) 7. All equal the memo's optima. The 12 FEASIBLE rows are correctly flagged as upper bounds. The census comparison (4 instances better than k ≤ 4) was not re-checked; it is labelled computed. |
| 13 | q = 9: min 4 via Baer (m = 7) and three Kestenband 7-arcs (m = 13) | **CONFIRMED.** Matches theory: a Baer subplane PG(2,3) has loads 1 and 4; 7 = q − √q + 1. |
| 14 | q = 27: N = 757 prime, class empty | **CONFIRMED** (factorint). |
| 15 | q = 81: N = 7·13·73; q = 243: N = 13·4561, ≥ 20 by Theorem A | **CONFIRMED.** (243 + 4561)/244 = 19.69. The values 8/10/13/9 at q = 81 are taken from the memo's table and are consistent with the Baer bound q'+1 = 10 and Kestenband W1-B20. |
| 16 | "Cap-4 sets of PG(2,3^r) are Singer-structured only at q = 9" | **CONFIRMED for r = 3, 5** (no proper subgroup with order and index > 13). For r = 4 the q = 81 minimum over computed indices is 8. Two bounded-order indices (511, 949) are unresolved (lower bound 4). The claim for r = 4 therefore rests on those being ≥ 5, which is not shown. **REQUIRED edit 2:** state "r = 3, 5 proved (empty class); r = 4: ≥ 8 for m ≤ 91, open for m = 511, 949". |
| 17 | Fails at q = 27 where it must? | **YES, consistent.** No NO statement is proved inside the window, so nothing needs to fail. Theorem A is valid but vacuous at q = 27 (N prime). Theorem B is true at q = 27 (only d = 1, N). The memo correctly places the q = 27 obstruction in the Strategy-2 conjecture: PG(2,27) has cap-4 sets and no proper Singer subgroup. A Singer component cannot distinguish 27 from a prime. No spurious "proof" passes q = 27. |
| 18 | ROUTE TO PROOF: no | **AGREED.** |

## 2. Attempts to refute (none succeeded)

- **Theorem B, Case 2.** The concern is whether O ⊂ {Q_j = 0} is needed. It is not: each point of O lies on {Q₀ = R = 0}
  and off {Q_J = 1 = 0}, so it has a first exit index j. There it lies on {A_j = 0} ∩ {B = 0} with A_j, B coprime. The
  Bezout count is valid over F̄_q.
- **Lemma E, non-monomial step.** The eigen-coordinates (z, z^q, z^{q²}) of a rational point are all nonzero, so a
  monomial cannot vanish there. Correct.
- **Semi-invariance of F' = gcd(F∘h).** H permutes the F∘h up to scalars (GL lift), so the gcd is fixed up to a scalar.
  Correct.
- **Phrasing nit.** "q is a primitive cube root of unity mod d" fails for d = 3 (q ≡ 1 mod 3). The proof does not use
  primitivity. Say "q³ ≡ 1, q²+q+1 ≡ 0 mod d".

## 3. REQUIRED edits

1. **Sharpen Lemma E / Theorem B to d ≤ e².** Use the hexagon constraint |a|, |b|, |a−b| ≤ e, i.e. a² − ab + b² ≤ e².
   Restate Theorem B as "no curve of degree < √d". Update §3, §8, §9, the lead summary and the `novelty_log.md` line 54
   ("√(d/3)" → "√d"). Record that √d ≤ e_min ≲ √(4d/3), the upper bound coming from A16(B)'s binomial curve. Consequence
   for AGY: ℓδ ≥ √d. Update the "untried variant" accordingly: only the factor 2/√3 remains.
2. **q = 81 / r = 4 qualification** (claim 16). "Not Singer-structured for r ≥ 3" is proved for r = 3, 5 only. At
   r = 4, m = 511 and 949 are open (≤ 8, ≥ 4). Downgrade to "r = 3, 5; r = 4 modulo two unresolved bounded-order
   indices". The memo's own "Refuted" bullet in §8 must carry this caveat.
3. **§5 table:** state that the √p column uses ⌊√p⌋ and the order bound 7(p+1). The independent exact-√p value for
   10–99 is 57%. Other bands agree to ±1%.
4. **Phrasing:** replace "q is a primitive cube root of unity mod d" by "q² + q + 1 ≡ 0 (mod d)".
5. **Keep the AGY citation** (arXiv:2510.15332 v2, DCC 94 (2026) 217) in any write-up of Theorem B. Theorem B's only
   role is to delimit the class from AGY, so the citation is load-bearing.

## 4. Independent artefacts (reviewer scratch files, kept outside the repository)

- `rev/indep.py`: own PG(2,p) and brute-force min-cap.
- `rev/cb.py`: own e_min rank check.
- `rev/win.py`: own window statistics.

SURVIVES AS ROUTE TO PROOF: no — the only unconditional NO result (Theorem A) is the size bound, and it applies only
where d/q → ∞. The window d ≤ Cq needs Conjecture J, which has no proof. The class is empty for q = 27 and for about a
third of primes. Theorem B, sharpened to e ≥ √d, is a correct and apparently new separation of K_Singer from AGY, but
it gives no lower bound on C.
