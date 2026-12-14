# Wave 63 — adversarial review of `cubic_gap.md` and `cubic_joint.md` (external notes, research/alteration, fc1a5e3)

Date: 2026-12-14. Reviewer scope: the two notes `cubic_gap.md`, `cubic_joint.md` and their scripts
`cubic_gap.py`, `cubic_joint.py` in the external notes (research/alteration, fc1a5e3), read-only copy.
Dependencies `defect_support.md`, `defect_deletion.md`, `conic_mixing.md` were read only to the extent
that `cubic_gap.md` §5 and the `cubic_joint.md` corollary rely on them; they are **not** reviewed here.
Literature anchor: Asgarli–Ghioca–Yip, arXiv:2510.15332 (DCC 94 (2026) 217) — bounded unions of
bounded-degree curves never block for q large (Thms 1.2, 1.3, 3.1); the Weil / Chebotarev-on-the-pencil
technique below is of the same family as their Thm 3.1.

Labels: PROVED / SKETCH / HEURISTIC / NUMERICAL / FALSE. Verdicts: CORRECT / GAP_FIXABLE / GAP_SERIOUS /
FALSE / UNCHECKED.

## 0. Bottom line

* The core of `cubic_gap.md` — the count (2), the cross-pair mixing (3), the dichotomy (1)
  "a ≤ 2p/3 + O(p^{3/4}) or h ≤ 12", the refinements h ≤ 6 / clean ⇒ h = 0, and the trace statement (4) —
  survived every attack I could mount. I re-derived each identity line by line (§1 below), found no
  error, and found the leading constant p²/18 · (1−α)(2−3α) correct. Verdict CORRECT (at the level of a
  careful sketch; constants are ineffective).
* `cubic_joint.md` Theorems 1 and 2 (residual bound O(d²√p), the k-cubic bound kp/(2k−1)) are
  correct as far as I can check; the monodromy/genus bookkeeping is a sketch (GAP_FIXABLE, no error found).
  The weight algebra and the derivation of kp/(2k−1) were checked exactly.
* `cubic_gap.md` §5 ("Proved: full cubic locus when D ≤ (7/4−ε)p") is **conditional** on three
  unreviewed notes, the conic one being essential (the elementary arc bound only gives ≈ 2p/3 on a conic,
  not < (1/2+2ε)p). It also applies only to a very thin band of sizes (§3 below). Label should be
  "conditional", not "Proved".
* The finite audits of both scripts are essentially **tautological** (per-line algebraic identities, the
  fact that two points span one line, Σ_i Σ_j = (Σ)²), and they only test Weierstrass models in one
  fixed coordinate frame. They do not test any asymptotic claim. My independent scripts do the tests below.
* q = 3^r control: the char-3 two-graph (1..4)-sets at q = 9, 27 contain two complete cuspidal cubics,
  so `cubic_joint` Theorems 1 and 2 are **false in characteristic 3**, as they must be; the failing step is
  located exactly (every tangent of y = x³ is a flex tangent, so no simple tangency exists; split events
  are perfectly anti-correlated). `cubic_gap` (1) itself is not contradicted there (h = 0).
* Bearing on Erdős #1159: everything here concerns **cap 4** only, a class that is empty at p = 13
  (c(PG(2,13)) = 5) and whose asymptotic emptiness (NO_4) is open. The method is cap-4 specific, and the
  natural cap-C′ version of the forbidden window is at least as strong as NO_{C′−3} by the W49 union-averaging
  theorem (TRIED_LOG W49-proportion-AGY, Theorem 1). So these notes are sound structure theorems for
  hypothetical cap-4 sets, not a step that scales in C.

## 1. Line-by-line check of `cubic_gap.md`

Notation as in the note: S a (1..4)-set, X the smooth F_p-points of an absolutely irreducible cubic,
N = |X|, A = S∩X, a = |A|, α = a/p, R = S∖X, h = N − a, L = lines with three distinct points of X,
k = |ℓ∩A|, r = |ℓ∩R|, y = k + r on ℓ ∈ L, D = number of lines of load 2 or 3.

| # | Claim (location) | Verdict | Reason / attack |
|---|---|---|---|
| G1 | 8D = 24p+9−(2s−4p−5)², so s = 2p+O(√p), D ≤ 3p+9/8 (§3) | CORRECT (PROVED) | Σ(y−1)(4−y) = 2D re-derived from Σy = s(p+1), Σy(y−1) = s(s−1). |
| G2 | Δ_P sextic; χ(Δ_P) tests splitting (§1) | CORRECT (PROVED) | weighted degree of the binary-cubic discriminant in (v,w) is 6; for disc ≠ 0: 3 roots ⇒ square, 1 root ⇒ non-square, 0 roots (cyclic) ⇒ square. Their 24,732-restriction check is consistent. |
| G3 | separability, ≤ 9 flexes, degree-3 projection tame with a simple smooth tangency (§1) | CORRECT (PROVED, standard) | classes 6/4/3 not divisible by p > 3; R–H gives ramification 6 (g=1) or 4 (g=0); cusp contributes 1, nodal branches 0; no bitangents, so each tangent from a non-flex centre is simple and its third point Q₀ is transverse and smooth. Attack via **outer Galois points** (j = 0, where every line through the centre splits all-or-nothing and Σf_P = N): such centres lie on 3 flex tangents, hence are among the discarded O(1) centres. Survives. |
| G4 | Σ_X f_P = O(√p); #(L through P) = N/6+O(√p); #(L through Q∈X) = N/2+O(1); \|L\| = N²/6+O(p^{3/2}) | CORRECT (PROVED) | odd order at Q₀ ⇒ not a square ⇒ Weil. The Q∈X count is even elementary (partners pair up). NUMERICAL: at p = 101, 211, 307 for smooth / nodal / cuspidal models, max over all off-curve P of \|#−N/6\|/√p ≤ 2.9, s.d. 0.17√p (`out/mixing.txt`). Nodal/cuspidal means are O(1) below N/6 (lines through the singular point), harmless. |
| G5 | Σ_Q\|Σ_P f_P(Q)\|² = O(p^{5/2}), hence (3): Σ_L kr = a\|R\|/2+O(p^{7/4}) for arbitrary A, R (§2) | CORRECT (PROVED) | for P′ off the ≤ 6 nontransverse lines through Q₀ (each with ≤ 4 S-points) the product g_P g_{P′} still has odd order at Q₀; diagonal and exceptional pairs cost O(p²). Cauchy–Schwarz gives p^{7/4}. NUMERICAL attack: alternating adversary (A ← sign of score, R ← top-p scores, 6 rounds) gives E = Σ_ℓ f(ℓ)k r with E/p^{3/2} = 2.8, 3.4, 2.4 (smooth, p = 101, 211, 307) and ≈ 2.0–2.2 (nodal, cuspidal); random sets ≤ 0.5. So the true worst case looks like Θ(p^{3/2}) (HEURISTIC), inside the claimed bound. |
| G6 | moments [k]=3α, [k(k−1)]=6α², [r]=2−α, [kr]=3α(2−α), [y²]=5[y]−4+O(1/p) (§3) | CORRECT (PROVED) | each re-derived; the [y²] step uses y∈{1,4} off the D = O(p) defect lines. |
| G7 | key count (2): #{ℓ∈L : y = r = 1} = p²/18·(1−α)(2−3α)+O(p^{7/4}) | CORRECT (PROVED) | [r(4−y)] = 4[r]−[y²]+[k²]+[kr] = 2−5α+3α² = (1−α)(2−3α); on non-defect L-lines r(4−y) = 3·1[y=r=1]; defects cost ≤ 4D. Leading constant: \|L\|/3 = p²/18. Sanity at α = 0: fraction 2/3 of L-lines have y = 1, matching y∈{1,4}, [y] = 2. |
| G8 | dichotomy (1): a ≤ 2p/3+O(p^{3/4}) or h ≤ 12 | CORRECT (PROVED, ineffective) | sign of (1−α)(2−3α) on (2/3,1); min −1/12 at α = 5/6. HEURISTIC effective range: with the adversarial E ≈ 3.4p^{3/2} the [kr] error is ≈ 10/√p, so the window can be non-empty only for p ≳ 10⁴. The note never states p₀. |
| G9 | §4: d_Q ≥ p/4−O(p^{3/4}) per missing Q, families disjoint, h ≤ 12; no 2-secants ⇒ h ≤ 6; > (2/3+ε)p clean points ⇒ h = 0 | CORRECT (PROVED) | pencil excess at Q∉S is s−p−1 = p+O(√p); paired lines have excess 3 (load 4) or ≥ 1 (defect, ≥ 2 if no 2-secants); a line contains ≤ 3 points of X so families for distinct missing Q are disjoint. Clean case: lines with a clean endpoint ≥ c/2 − O(h) > p/3+εp/2, each of excess 3 > budget. Bad-partner count "7" is generous (tangent at Q: 1; other tangency points from Q: ≤ 4). |
| G10 | "(1) also works in characteristic > 3" | CORRECT (SKETCH) | every step uses only tameness (p > 3) and Weil over F_q. No cap-4 set in PG(2,5^r), PG(2,7^r) is known to test it. |
| G11 | §5: case B, D ≤ (7/4−ε)p ⇒ p ≡ 1 mod 3, no 2-secants, S ⊇ full smooth locus of a cubic | UNCHECKED (conditional) | Internal steps checked: Z ⊆ S (pencil residue s−p−1 ≢ 0 mod 3), Z ≠ ∅ (with only 3-secants each non-clean S-point lies on ≥ 3 of them, so #non-clean ≤ D < s), a cubic component with ≥ 3((1/4+ε)p) > (2/3+ε)p clean points ⇒ h = 0 by G9. Depends on `defect_deletion.md` (t₂ = 0), `defect_support.md` (bounded-degree support with r(2p−D−O(1)) private points), `conic_mixing.md` (conic ≤ O(p^{1−δ}); uses primality via PSL₂ growth). The elementary conic bound a ≤ (s+2+√((s+2)²+48D))/6 ≈ 2p/3 does **not** suffice, so conic_mixing is essential. Scope: with D ≥ 5p/3−O(√p) (defect_support) the hypothesis forces \|s−2p−5/2\| ∈ [√(10p)/2, √(32p/3)/2] up to O(ε) and lower-order terms — a band of ≈ 0.052√p sizes on each side (≈ 52 sizes at p = 10⁶); the centre is untouched, as the note says. |
| G12 | §6 (4): Σ_{P∈R}\|b_P−(ρ−p−2)\| = O(p) when h ≤ 12 | CORRECT (PROVED) | re-derived: Σ_{ℓ∋P}(r−1) = ρ−1; targets 0 on i∈{0,3}, 2 on transverse i = 1; error budget 4U + 2D + O(Σd_l) + O(ρ), with U = u(ρ−p−1)+p+m₂+2h(p+1) = O(p) from the two X-line moments (identity 2m₃−m₀ = p−(p+1)u−m₂ checked). Genus 2 / 1 / 1 for smooth / nodal / cuspidal checked by branch multiplicities. Content is weak: it does not bound a trace fibre, so no contradiction follows (as the note says). NUMERICAL (p = 7, 11, meaningless scale): sums 3–36 ≤ 4ρ. |
| G13 | §7 audits | GAP_FIXABLE (scripts) | Reproduced (`cubic_gap.py`: 291 pairs; `cubic_joint.py`: 15,696 / 660). But `3*good+defect == Σ(4r−y²+k²+kr)` is a per-line polynomial identity, the cross-pair check counts pairs on their unique joining line, the covariance check is Σ_iΣ_j = (Σ)²: none can fail. Only y² = x³+ax+b in one frame is scanned. |

### Small-p audit of all cubics (NUMERICAL, `out/small_audit.txt`)
For the stored cap-4 sets (p = 7: five sets; p = 11: `q11_cap4.txt` and the W3 witness, which give
identical statistics) I enumerated **every** cubic through ≥ 9 points of S by 9-point interpolation
(not only Weierstrass frames) and kept the absolutely irreducible ones (no rational line inside).
* p = 11: 61,404 such cubics; 56 contain a complete smooth or nodal (non-split, N = 12) locus (h = 0);
  a-distribution {8: 84, 9: 56896, 10: 3948, 11: 420, 12: 56}. 60,928 of them have negative leading term
  p²/18(1−α)(2−3α) while G = 0..7: at p ≤ 11 the error terms dominate completely, so these data neither
  support nor refute the asymptotic claim. Cross-pair deviations are within ±24 (p^{7/4} = 66).
* p = 7: full cubics (h = 0) occur in every stored set (24–213 per set).
These are consistency data only.

## 2. `cubic_joint.md`

| # | Claim (location) | Verdict | Reason / attack |
|---|---|---|---|
| J1 | "rule": compositum of symmetric covers keeps each factor when a private transposition exists; base change by a map unramified over that value keeps it (Geometry §) | CORRECT (PROVED, standard) | My worry: pulled back to Y, an S₃-factor could shrink to S₂ if Y→P¹ factors through the cubic's root field. Excluded: the root/closure field M is ramified at t₀ while the Galois closure of Y→P¹ is not, and the only normal subfields of M (K, K(√Δ), M) other than K are ramified at t₀; so M is disjoint from it. The "unramified on every sheet" hypothesis is exactly what is needed. |
| J2 | independence on a good pencil: unmarked cubic 1/6, marked 1/2, O_k(√p) errors | CORRECT (PROVED modulo J1) | NUMERICAL (p = 101, 211, 307): two cubics, P off both: mean joint-split lines 2.65 / p/36 = 2.81 at p = 101 (max dev 0.62√p); P on one cubic: 7.5 vs p/12 = 8.4. Attack: X₂ = image of X₁ under a homology with centre P₀; then all lines through P₀ split simultaneously: 19 joint-split lines at p = 101 vs p/36 = 2.8. P₀ lies on the common tangents, which the note discards (each has ≤ 4 S-points). Survives, and shows the discard is necessary. |
| J3 | second moment (3): Σ_Q\|Σ_P(I_P−w_P)\|² = O_k((g+d)p^{5/2}) (settings 1, 2) | GAP_FIXABLE (SKETCH) | Structure correct (one private branch point Q₀ per factor; O_k(1) interfering P′ per P, each on a nontransverse line through Q₀ with ≤ 4 S-points). Bookkeeping to write out: genus of the pulled-back ordering covers O_k(g+d) (branch values O_k(1) per pencil, ≤ d preimages each), the O(d²) exclusions above singular points of Y, and the diagonal term \|B\|·\|Y(F_p)\| ≤ p(p+g√p). No error found. |
| J4 | Theorem 1: a_X ≥ (1/2+ε)p ⇒ every curve of degree d has O_ε(d²√p) points of S off X; genus form O((g+d)√p); rational covers need total degree Ω(√p) | GAP_FIXABLE (SKETCH, no error found) | Cap step checked: for Q∈S on Y off the cubics, Σ_P I_P(Q) ≤ 3p/6^k+O(√p) vs Σ_P w_P = (s+2M)/6^k+O_k(d²); deficit (2M−p)/6^k ≥ 2εp/6^k once d ≤ c√p with c small (the O(d²) discard cost must be ≤ εp/6^k: the note handles this by choosing c). For d > c√p the bound exceeds s. Consistent with W5-medial (residual near-STS behaves like a random set w.r.t. grids). |
| J5 | Theorem 2 (1): a_j(2M−a_j−p)₊² = O_k(p^{5/2}); (2): M ≤ kp/(2k−1)+O(p^{3/4}) if all a_j ≥ εp | CORRECT (PROVED modulo J3) | Weights re-derived: Σ_P w_P = (3/6^k)(s+2M−a_j) (P off cubics 3/6^k, on Y 6/6^k, on another cubic 9/6^k); cap: ≤ 9p/6^k; deficit (3/6^k)(2M−a_j−p). Applying at a_min ≤ M/k: M ≤ (p+M/k)/2 ⇒ M ≤ kp/(2k−1). k = 2: 2p/3, k = 3: 3p/5 correct. k = 1 gives only a ≤ p (cubic_gap is strictly stronger there). |
| J6 | Corollary: k cubics carry ≤ 2p/3+O_k(p^{3/4}) unless one is complete up to 12 points | CORRECT (given J4, J5, G8) | case a_max > 7p/12: J4 makes the others O(√p), then G8; otherwise the second-largest component has ≥ p/(12k) points and ≤ M/2, and (1) gives 3M/2−p ≤ O(p^{3/4}). Extension to reducible cubics: UNCHECKED (needs conic_mixing). |
| J7 | char 3 | consistency CORRECT | `out/char3.txt`: q = 9 (\|S\| = 18) and q = 27 (\|S\| = 54) two-graphs {y = x³} ∪ {y = a x³+b} ∪ {(0:1:0)} are (1..4)-sets containing both cuspidal cubics completely: M = 2q against the bound 2q/3, and q−1 residual points on one cubic against O(√q). So Theorems 1, 2 fail at q = 3^r, as any NO-type statement must. The failing step: every horizontal line meets y = x³ in one point with contact 3 (inseparable Gauss map), so every centre lies on a flex tangent and the "discard O(1) flex-tangent centres" step (cubic_gap §1, used in cubic_joint) fails; P(both split) = 0 against the product 0.026 (perfect anti-correlation through the slope). cubic_gap (1) itself is not contradicted (h = 0). |

## 3. What the notes do not give (adversarial assessment)

1. **Cap-4 only.** The forbidden window needs y∈{1,4} on all but O(p) lines; this is exactly the C = 4
   second-moment rigidity (s ≈ 2p, D ≤ 3p). For C ≥ 5 the window of sizes has width Θ(p) and the [y²]
   value on L-lines is not determined; the R–R pair term Σ_{P≠P′∈R}1[PP′∈L] is a function of an arbitrary
   p-subset of p² points and has no mixing. HEURISTIC: no direct extension.
2. **Extensions are NO-equivalent.** By W49-proportion-AGY Theorem 1 (union-averaging, SOLID in the repo):
   from any (1..C)-set T and any A ⊆ E(F_p) one gets a (1..C+3)-set S with S∩E = A up to C points
   (p > 4C²). Hence a cubic forbidden window (or a k-cubic bound, or a residual-curve bound) at cap C+3
   valid for all large p would imply NO_C. PROVED (given W49 Thm 1). So the cap-4 results are "free"
   only because no (1..1)-sets exist; any cap-C′ analogue is at least as hard as NO_{C′−3}.
3. **The cap-4 class itself** is empty at p = 13 and plausibly for all p ≥ 13; NO_4 asymptotically is
   open (W3-elliptic reduced it to an F_p Green–Tao stability). The notes advance NO_4 structurally:
   either no rich cubic (centre, open) or a complete cubic plus a residual set R with ≈ p points that
   meets every curve of degree d in O(d²√p) points and has concentrated pencil traces (4).
   This is consistent with W3-elliptic (R a near-STS) and W5-medial (empirically random-like R), and
   does not close the case.
4. **Novelty.** The cross-pair mixing (3) (Weil on the double covers w² = Δ_P pulled back to the cubic)
   is the input that the W49 moment LP lacked (W49 found the (|A|, T(A)) LP excludes nothing realisable
   at C = 4). The window (2p/3, p−12) and the bound kp/(2k−1) were not found in TRIED_LOG / BARRIERS /
   literature read; the technique is in the spirit of Asgarli–Ghioca–Yip (arXiv:2510.15332) Thm 3.1.

## 4. Requested edits to the external notes (if they are imported)

E1. cubic_gap §5 and defect_deletion "Consequence": relabel "Proved" as "conditional on defect_support,
defect_deletion, conic_mixing (unreviewed)"; state the size band \|s−2p−5/2\| ∈ [√(10p)/2, √(32p/3)/2]
(to leading order) explicitly.
E2. cubic_gap §7 / cubic_joint "Finite checks": say plainly that the checks are algebraic identities and
do not test (2), (3), (4) or monodromy; add a non-Weierstrass scan (all cubics through ≥ 9 points).
E3. State that constants are ineffective; give the heuristic p₀ ≳ 10⁴ for the window to be non-empty.
E4. Record the char-3 failure point (inseparable Gauss map / all centres on flex tangents) next to the
"characteristic > 3" remark, with the q = 9, 27 two-graphs as the witnesses.
E5. In cubic_joint, write out the genus bound O_k(g+d) of the pulled-back covers and the exact discard
list for setting 1 (common tangents of Y and each cubic, cubic tangents through singular points of Y).

## 5. Reproduction

```
cd notes/research/2026-12-14_wave63_review_cubic/scripts
python3 -B small_audit.py   > ../out/small_audit.txt   # ~4 min: all cubics through >=9 points, p = 7, 11
python3 -B mixing.py 101 211 307 > ../out/mixing.txt   # ~2 min: pencil counts, adversarial mixing, joint splits, homology attack
python3 -B char3.py 9 27    > ../out/char3.txt         # <1 s: char-3 two-graphs, failure point
```
External scripts reproduced unchanged (copied to a scratch tree with `results/` and `notes/research/`
linked): `cubic_gap.py` prints 291 pairs and the full 12-point cubic of the W3 witness; `cubic_joint.py`
prints 1176/220, 7260/220, 7260/220 pair/triple tests.
