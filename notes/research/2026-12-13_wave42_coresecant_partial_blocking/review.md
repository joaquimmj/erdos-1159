# Adversarial review: W42-coresecant-partial-blocking

Reviewer: independent reviewer, 2026-12-13. One core, nice 19, about 40 min.
Independent code (not the lead's scripts): my own PG(2,p) for p = 7, 11, 13. For q = 9 and 27 the lines come from
wave-19 `gf.PG`, and I re-checked the plane axioms (line sizes, pairwise intersections) before using them.
My own CP-SAT models are in a session scratchpad outside the repo (`rev/{ind.py,rk.py,two.py}`).
The scratchpad is ephemeral, so the models are described in §2 in enough detail to rebuild.

## 1. Per-claim verdicts

| # | claim | verdict |
|---|---|---|
| 1 | 3\|P*∩K\| = s−1−n2+n3; demand ⌈(s−1−n2)/3⌉ ≥ r−n2 | **CONFIRMED** (re-derived; asserted on all 9 distinct control sets, q = 7, 9, 11, 27). **Not new**: it is W37 Result B / Lemma W (W(P*) = Σ_{L∋P}(x_L−1) = s−1) plus n3. It must be cited (R1). |
| 2 | Lemma K0 (the brief's demand with abstract D is richness) | **CONFIRMED** (trivial: K, D disjoint). |
| 3 | Lemma K1 (derived demand ⇔ n3 ≥ Σ_{k≥5}(k−1)n_k; summed 3t3 ≥ Σk(k−1)t_k) | **CONFIRMED** (re-derived; asserted pointwise on every control and on the repo 29-set: 29/29 violate, 72 vs 380). |
| 4 | Lemma S-K, slack exactly 3t3 on real sets | **CONFIRMED** (algebra re-done). "≈ 9p" is the maximum 3f, not a typical value; say "≤ 3f ≈ 9p". This is an elementary rewriting of the second moment. "Not found in the literature" is an empty novelty claim; drop it or reword it (R6). |
| 5 | Prop K2: \|K\| − ¼Σ(s−1−n2)/3 = t3/2 ∈ [0, f/2] | **CONFIRMED as an identity.** Independently: q = 27 gives 26.0, Klein gives 14.0, q = 7 gives 6.5, q = 9 sets give 8, 1.5, 0, 0. Every case equals t3/2. The surrounding wording **OVERSTATED**, in four ways: (a) "consistent … iff δ ≤ t3/2" should be "only if". (b) The threshold for a contradiction is max over admissible types of t3/2, not f/2. They differ when s ≡ 2 mod 3 (t2 = 0 is impossible). At p = 13, s = 29 the maximum t3 is 39 and f = 40. (c) With the ceiling demands m_P, which any theorem would actually use, the real excess is smaller: q = 27 gives 17 against 26, Klein gives 12.25 against 14. So the bar a theorem must clear is lower than stated. (d) The "≈ 3× Ball's excess" comparison mixes normalisations: Ball's excess is over t(p+1) for a full t-fold set. Label it as a heuristic. |
| 6 | Literature: no prime-only bound for partial multiple blocking of ≈ 2p lines | **CONFIRMED (negative, not exhaustive).** My own arXiv API sweeps ("t-fold blocking" + prime, "multiple blocking" + "subset of lines", "weighted multiple blocking", "relative blocking", "blocking sets" + "given set of lines") found nothing beyond 1703.07843, 1705.03775, 2512.24689. |
| 7 | K is not a full dual blocking set (fold 0 at q = 9, 27) | **CONFIRMED** (lead's `controls_K.out`), but **INCOMPLETE**. The memo misses that 3K + D *is* a full weighted multiple blocking set of the dual plane. At Q ∉ S, 3(n3+n4) + n2 = T + n0 + n3 ≥ T exactly (the same identity, Lemma W at Q). I asserted this on every control. "No full-blocking theorem applies" therefore needs a sentence on the weighted full object: T ≈ p + a − 1 is outside Ball t < p/2 and BHSz T ≤ 3p/8 + 1, and W37 Lemma W already shows that W is weighted T mod p, so the bound is vacuous (R2). |
| 8 | Derived K removes all c2 R0 witnesses at p = 11, 13 | **CONFIRMED** on the repo 29-set (independent). I did not re-run the generator witnesses; the lead's asserts are adequate. |
| 9 | **Abstract R_K feasible at the p = 13 centre** (repo (1..5)-set, \|U\| = 92, E = 22, \|K\| = 79, \|D\| = 13, type (91, 13, 27, 52)) | **REPRODUCED** with independent code, giving exactly the same numbers. **But the KILL it supports is weaker than stated**; see §2. The witness violates the off-S half of the same exact identity, 3\|Q*∩K\| + \|Q*∩D\| ≥ T = 15, at 30 of the 154 points Q ∉ F (minimum 11). Every real (1..4)-set satisfies this constraint. It is also K-demand data, visible to any partial or weighted blocking statement. |
| 10 | "A partial-blocking theorem sees (F*, K, D, multiplicities), not F's loads" | **FALSE as stated.** The s dual lines F* determine, for every dual point L*, how many of them pass through it, and that count is exactly the F-load x_L. The lead's own counting bound in Prop K2 (\|K\| ≥ ¼Σ m_P) uses that each K-point lies on ≤ 4 of the F*-lines. The abstract R_K witness drops this: K contains 19 lines of F-load 5 and 24 lines of F-load ≤ 2 (independent count). Rephrase as "a theorem whose hypotheses are only the per-line multiplicity demands" (R3). |
| 11 | "The only separating form is the derived one = original 'no 5-lines' constraint" | **OVERSTATED.** Intermediate forms were not tested to feasibility: R_K plus the off-S weighted demand (R_K+), and R_K plus the incidence cap "K-points on ≤ 4 F*-lines". See §2. |
| 12 | p = 11 feasibility (s = 23, 24) | Accepted as data (lead re-verifies in code). Same caveat as #9: these witnesses were not checked against the off-S weighted demand. |
| 13 | Route closed / ROUTE TO PROOF: no | **AGREE**, for a different and stronger reason than the p = 13 witness (see §3). |

## 2. New data: the off-S half of the identity

For a real (1..4)-set, every point satisfies 3|X*∩K| + |X*∩D| ≥ (s−1 if X ∈ S, T if X ∉ S). R_K imposes only the
S half; off S it imposes only the unweighted Ball fold |Q*∩U| ≥ t = 5. Tests at p = 13, s = 29, repo (1..5)-set,
all with one worker:

| model | result |
|---|---|
| independent two-stage (c2 U with \|U\| = 92, then split), no off-S weighted demand | FEASIBLE: \|K\| = 79, \|D\| = 13, type (91, 13, 27, 52), matching the memo. Off-S weighted minimum 11 < 15 at 30/154 points. |
| same U, with off-S weighted demand | **INFEASIBLE** |
| two-stage with off-S weighted demand, \|U\| ∈ {92, 94, 96, 98, 100} × 2 seeds | stage 2 **INFEASIBLE** for all 10 U tried |
| joint R_K (memo constraints), 240 s | UNKNOWN |
| joint R_K+ (with off-S weighted demand), 400 s; then hinted, 240 s | UNKNOWN, UNKNOWN |

So the claim "the abstract version is satisfied at the centre of the p = 13 window" holds for R_K as defined, but not
for the full exact K-data. R_K+ at the p = 13 centre is **open** (inconclusive). This does **not** revive the route
(§3), but the memo's KILL sentence must be scoped.

## 3. Why the route is still dead (reviewer's argument)

R_K+ is the statement "w = 3·1_K + 1_D is a weighted multiset of the dual plane with w(P*) ≥ s−1 on the s lines P*
and w(Q*) ≥ T on all other lines, with |K|, |D| of a moment type." Three points:
- (i) The real q = 27 54-set satisfies it (identity, asserted), so only a prime-only theorem could use it.
- (ii) w = W + 1_{3-lines}, with W the W37 Lemma-W multiset. Its total weight is T(p+1) + p + t3, which exceeds the trivial
  T(p+1) bound by p + t3 ≥ p. The prime-only weighted and t-fold theorems (Ball t < p/2; BHSz T ≤ 3p/8 + 1) do not
  reach T ≈ p + a − 1, and where they do apply they give excess ≈ (p+1)/2 < p.
- (iii) So no known theorem contradicts R_K+, and the "partial" half (the P* demands) is weaker than the full
  weighted half.

The verdict is unchanged: no route. Whether R_K+ is feasible at p = 13 is a CP question, not a proof route.

## 4. Repeat / log check

- Not a repeat. This lens is listed verbatim as an untried variant of W34-c2 (TRIED_LOG line ~2505).
- The core identity duplicates W37-mine-blocking Result B (Lemma W), which the memo does not cite.
- No barrier entry covers "partial multiple blocking".
- The W37 weighted-blocking row (B8, Lemma W "vacuous") is the closest prior work and must be cross-referenced.

## 5. Hygiene

- `.git/info/exclude` matches the folder. Nothing staged, and no other files touched (consistent with the lead's report).
- **`out/controls_K.out` mismatch:** the file prints columns `t3/4` and `f/4` (e.g. q = 27: 13.00 and 19.75), but
  memo §3 and Prop K2 compare against t3/2 and f/2 (26 and 39.5). The printed t3/4 is *smaller* than the printed
  |K| − Σ⌈d⌉/4 on q = 7, Klein and q = 27 (5.25 > 3.25, 12.25 > 7, 17 > 13), so a reader checking the output
  against Prop K2 sees an apparent contradiction. The fault is a stale print label/divisor in `controls_K.py` (R4).
- In §4.2, "joint with fold" rows: `rk_abstract.py` does not impose E ≤ 7p/3 (only the two-stage run does), and it
  imposes no upper bound |P*∩U| ≤ p on P ∈ F. Both are stated loosely. Make §4.2 say which model has which
  constraints (R5).

## 6. REQUIRED edits

- **R1.** §1 (1.1) and §6: cite W37-mine-blocking Result B / Lemma W. The identity is W(P*) = s−1 plus n3(P). Reword
  "Exact facts" so that only the K/D split is presented as new.
- **R2.** §2 last bullet and §0: add that 3K + D is a *full* weighted dual blocking multiset with weight ≥ T off S
  (the identity 3(n3+n4) + n2 = T + n3 at Q ∉ S). State why the full weighted theorems do not apply (T ≈ p outside
  t < p/2 and T ≤ 3p/8 + 1; Lemma W vacuity).
- **R3.** §4.2 and the ROUTE line: delete "a partial-blocking theorem sees (F*, K, D, multiplicities), not F's
  loads". F* determines the loads. Replace it with "a theorem whose hypotheses are only the per-line demands". Note that
  the p = 13 witness's K contains 19 F-load-5 and 24 F-load-≤2 lines, so it violates the cap that Prop K2's own
  counting bound uses.
- **R4.** Fix `controls_K.py` to print t3/2 and f/2 (or relabel), regenerate `out/controls_K.out`, and add a
  column with the non-ceiling excess (which equals t3/2 exactly).
- **R5.** Scope the KILL (§0, §4 "Reading", TRIED_LOG outcome): "R_K (P*-demands plus the c2 R0 fold) is feasible
  at the p = 13 centre. R_K+ (plus the off-S weighted demand 3|Q*∩K| + |Q*∩D| ≥ T, which every real set satisfies) is
  open there: two-stage infeasible for 11 U, joint UNKNOWN at 400 s (review)." Add R_K+ at p = 11 and 13 to the
  Untried variants. Soften "the only form that separates is the derived one".
- **R6.** Prop K2 wording: "iff" → "only if". Replace f/2 with max_type t3/2 (≤ f/2; at p = 13, s = 29 it is 19.5,
  not 20). Note that ceiling demands lower the bar (q = 27: 17, not 26). Label "≈ 3× Ball" as a heuristic. In Lemma S-K,
  replace "≈ 9p" with "≤ 3f ≈ 9p", and drop or soften "not found in the literature".

## 7. GO / NO-GO

NO-GO as a route to proof. GO for archiving as a negative result once R1–R6 are applied.

SURVIVES AS ROUTE TO PROOF: no — the core demand is the W37 Lemma-W identity reweighted. Even its full weighted form (including off-S points, which the memo's p = 13 witness violates and whose feasibility at the p = 13 centre is open) is satisfied by the q = 27 set and exceeds every prime-only weighted/t-fold bound's reach (T ≈ p), so no known theorem can use it.
