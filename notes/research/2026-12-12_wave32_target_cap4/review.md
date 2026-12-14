# Review of W32-target-cap4 (memo.md, scripts/, out/, data/)

Scope: adversarial check of every claim, with independent code for the key ones (a separate field/incidence
implementation for q = 9, a separate Δ-threshold scan for primes up to 1020, and a random-search stress test of Lemma T\*
on arbitrary affine sets at p = 7, 11, 13). The proof of Lemma T in paper/pg13 (Sec. 4, "Cube directions") was re-read
line by line. Compared against BARRIERS_INDEX.md and TRIED_LOG.md (W1-A03-T1, W16-nearcube, W19-charfilter-data,
W28-p6-cap4prime). Compute: about 3 CPU-minutes, one core, nice 19.

## Per-claim verdicts

| # | Claim | Verdict | Notes |
|---|---|---|---|
| 1 | Prop 1.1 (general-q skeleton: t_i formulas, 8D identity, D ≤ 3q+1, per-point identities, mod-3 identity, (k,s) cases) | HOLDS | Re-derived 3v_1 = q+4−δ−2v_2−v_3 and u_2+2u_3+3u_4 = s−q−1 by hand; t_4 = q²/3 + O(q^{3/2}) follows from t_2 ≥ 0 and D ≤ 3q+1. Case counts are from skeleton.py and match the paper's 37 at q = 13 (as the memo says). This restates repo material, as the memo already says. |
| 2 | Prop 2.1 (LHS of (Δ) ≤ (q+1−w)⌊2e/3⌋, so (Δ) follows from counting when this is ≤ e(e−1)) | HOLDS | (y−2)_+ ≤ (2/3)(y−1) for y ∈ {1,…,4}, and the lines through R ≠ ℓ partition S \ ℓ with Σ(y−1) = e. The stated sufficient threshold s ≥ (5q+w+5)/3 + 1 is valid but not sharp ((5q+w+2)/3 + 1 already suffices). Nit only. |
| 3 | "Δ has no content inside the T1 window for every p ≥ 31" | HOLDS (with wording edit) | Independent scan: the non-implied range meets the T1 window for p ≤ 29 (e.g. p = 29: s ∈ {50, 51}), and is empty for every prime 31 ≤ p ≤ 1019. "No content" should read "no content beyond the counting bound". An aggregate LP need not contain that counting bound, so the q = 17/19 remark ("which point counting with off-S types also gives") is unverified: label it HEURISTIC or drop it. |
| 4 | Core(p) is the whole T1 window; the hand-generalisable part of the q = 13 proof is the window ends only | HOLDS | Consistent with W19-charfilter-barrier and W28-p6. Caution for summaries: "64 sizes at p = 1009" (skeleton.txt) is the upper part [2021, 2084] where no tool applies. The whole T1 window [1957, 2084] has 128 sizes ≈ 4√p. The memo body says ≈ 4√p correctly; any outward summary must not say "64 = whole window". |
| 5 | Lemma T\* (paper Lemma T with 3f ≤ p−2 relaxed to f ≤ p−2) | HOLDS mathematically; STATEMENT NEEDS FIXING | The proof uses only: 3 invertible; Σ_c c^k = 0 for k ≤ p−2; 1,…,f invertible (f < p). The hypothesis 3f ≤ p−2 is indeed unused. Two defects in the memo's statement: (a) it defines a centre combinatorially ("on an F-line of every cube direction") and then asserts "at most f centres". That is false when the number n of cube directions is ≤ f. My random search found sets at p = 7 (f = 4, n = 2) with 13 points on an F-line of both cube directions, and at p = 11 (f = 8, n = 2) with 29 such points. The paper's centre is algebraic (η_Q ≡ 0, i.e. X + x_0Y − y_0 divides H). Combinatorial and algebraic centres agree only when n > f. (b) The setting needs ℓ ∩ S ≠ ∅, so that coordinates with V ∈ S ∩ ℓ exist and every direction off S has a finite slope. This is automatic for blocking sets but missing from the statement. |
| 6 | Cor T\*: n ≤ (p+2f)/3 | HOLDS | If n ≤ f the bound is trivial (f ≤ (p+2f)/3). If n > f, every combinatorial centre is algebraic, so c ≤ f, and the incidence count 4fn ≤ (p+3f−c)f + cn is monotone in c as stated. No violation in the random search at p = 7, 11, 13 (weak search: at most 2 cube directions reached). |
| 7 | T\* violated at q = 9: unital (28 lines, 9 > 7) and sets_q9[10] (s = 19, a tangent with 6 > 5) | CONFIRMED independently | My own incidence code (field tables checked for distributivity, lines built by dot product) reproduces both: unital, 28 violating tangents (w=1, f=6, n=9, bound 7); s = 19, one violating tangent (w=1, f=3, n=6, bound 5); no violation on the other stored q = 9 sets. The s = 19 set has line spectrum t_1 = 40, t_2 = 27, t_4 = 24, so D = 27 = 3q, the window centre. |
| 8 | "Both violations lie in the extended range 3f > q−2, as they must" | WRONG REASONING | In characteristic 3 the proof breaks for every f (it divides by 3). Nothing forces the paper range to hold at q = 9; that it does is data. Likewise "over F_q the proof needs char r > f" should read "needs r ≠ 3 and r > f". |
| 9 | "Lemma T\* is the only lemma of the toolbox that a char-3 example violates" | FALSE as worded (repeat conflict) | W19-charfilter-data: eight repo lemmas fail at q = 9, on the Baer subplane and the unitals. This memo tests only P, Δ and T\*. The defensible and genuinely new statement: the s = 19 violation is on a set that is not an exact (1,4)-set (t_2 = 27). All W19 char-3 failures were on exact (1,4)-sets, and BARRIERS_INDEX says the toolkit separates only through them. The unital violation is on an exact (1,4)-set, so it adds nothing new over W19. |
| 10 | P and Δ hold on all char-2/3 sets tested (q = 27: 287 Δ-lines, max ratio 0.69) | PLAUSIBLE (data; not re-run) | Consistent with W19-charfilter-data and with Prop 2.1. It is largely a repeat of W19 and should cite it. T\* is not exercised at q = 27 (at most 1 cube direction per line), so W19's untried variant (q = 27 sets near s ≈ 44 with Lemma T applicable) remains open. |
| 11 | Clean-point count (T\* + mod-3) excludes nothing inside the T1 window; a contradiction needs D < 8p/9 (D < p without centres), but D ≥ p−1 | HOLDS | Re-derived: the mod-3 identity puts every non-clean off-S point on ≥ 2 defect lines; the T\* counts on tangents and 4-lines give UB ≈ 5p²/9 (p²/2 with no centres) against LB ≈ p² − Dp/2; and D ≥ p−1 follows from the T1 window. |
| 12 | "At the centre … T\* is void" (Sec. 3 last line, Sec. 6, ROUTE line, TRIED_LOG draft) | OVERSTATED | What is void is the clean-point counting argument, because the mod-3 identities do not force clean points when D ≈ 3p. T\* itself is a non-vacuous constraint at the centre: the q = 9, s = 2q+1 set (D = 3q) has a tangent with 6 of its 9 off-S points clean and violates T\*. Also, "the mod-3 identity forces no clean points at all" reads as "forces there to be none"; it should read "does not force any clean point". |
| 13 | jspec cross-ratio spectrum inconclusive | AGREE | — |
| 14 | ROUTE TO PROOF: no | AGREE | — |

Hygiene: no absolute paths and no tooling mentions in memo, scripts, out or data. scripts/gf.py equals the wave-19 file
except for a one-line provenance header, so "verbatim copy" should read "copy with a provenance header". Nothing is
tracked by git (the directory is excluded locally); no other repo file was touched. Labels SOLID/DATA/HEURISTIC are
used, but see items 3 and 12.

Novelty: Lemma T\* is an immediate observation from the paper's own proof (one hypothesis is unused). It should be
described that way and not as a new lemma "not found in the literature". Prop 2.1 is the known 2/3 barrier
(W16-nearcube), as the memo already says. No arXiv check was needed for claims of this kind.

## REQUIRED edits (before commit)

1. Lemma T\* statement: define a centre algebraically (η_Q ≡ 0, i.e. X + x_0Y − y_0 divides H), or keep the combinatorial
   definition and assert "at most f centres" only when n > f. Add the hypothesis ℓ ∩ S ≠ ∅ (coordinates with V ∈ S ∩ ℓ).
   Add a one-line note that Cor T\* is trivial for n ≤ f.
2. Sec. 3, Tests: delete "as they must". State that in characteristic 3 the proof fails for every f, and that the absence
   of paper-range violations at q = 9 is data. Change "needs char r > f" to "needs r ≠ 3 and r > f".
3. Sec. 4 and Sec. 6: replace "Lemma T\* is the only lemma of the toolbox that a char-3 example violates" with "among P, Δ
   and T\*, only T\* is violated". Cite W19-charfilter-data (eight lemmas fail at q = 9, all on exact (1,4)-sets). State
   the new point explicitly: the s = 19 violation is on a set that is not an exact (1,4)-set (t_2 = 27, D = 3q).
4. Sec. 3 last line, Sec. 6, the ROUTE line and the TRIED_LOG draft: replace "T\* is void at the centre" with "the
   clean-point counting with Cor T\* gives nothing at the centre (the mod-3 identities do not force any clean point when
   D ≈ 3p); T\* itself is a non-vacuous constraint there". Change "forces no clean points at all" to "does not force any
   clean point".
5. Prop 2.1 consequences: "no content" → "no content beyond the counting bound (y−2)_+ ≤ 2(y−1)/3". Label the q = 17/19
   remark about LP S-type restrictions HEURISTIC, or drop it.
6. Novelty line (Sec. 6 and TRIED_LOG draft): "Lemma T\* is an immediate relaxation of the paper's Lemma T (the
   hypothesis 3f ≤ p−2 is unused in its proof)". Drop "not found in the literature read" for T\*.
7. TRIED_LOG draft: add "repeat/extension of W19-charfilter-data for P, Δ". Note that the q = 27 54-set does not exercise
   T\* (at most 1 cube direction per line), so W19's untried variant "q = 27 sets near s ≈ 44" stays open. In any summary,
   do not call the 64 sizes at p = 1009 the whole window (it is the upper part; the T1 window has 128 sizes).
8. Nit: in the gf.py provenance, "verbatim" → "verbatim apart from the header line". Optional: the sharp Prop 2.1
   threshold is (5q+w+2)/3 + 1.

## GO / NO-GO for commit

GO after required edits 1–7. These are wording and statement corrections only; no claimed result changes sign. The
memo's lasting contributions are three: the explicit map of where each lemma acts; Lemma T\*/Cor T\* as a pipeline
constraint for s ≡ p+1 (mod 3); and the first char-3 failure of a repo lemma on a set that is not an exact (1,4)-set
(q = 9, s = 19).

SURVIVES AS ROUTE TO PROOF: no — the hand-generalisable part of the q = 13 proof is the window ends only. Core(p) is the
whole T1 window. Lemma T\* is correct, but its only known use (clean-point counting with the mod-3 identities) gives
nothing inside the window, since D ≥ p−1 always and D ≈ 3p at the centre.
