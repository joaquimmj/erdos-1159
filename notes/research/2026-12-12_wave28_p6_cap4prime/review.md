# Review of W28-p6-cap4prime (prime-plane bounds on derived dual objects)

Date: 12 December 2026. Adversarial review of `memo.md`, `scripts/`, `sets/` and the `*.out` files.
Independent code: my own PG(2,q) model (q prime and q = 9 with F_9 = F_3[i], i² = −1, using the same point
indexing as `plane.py`), my own type enumeration, my own CP-SAT models. One core, nice 19, about 12 minutes.
Nothing outside this file was edited. Nothing was committed.

## 1. Per-claim verdicts

| # | claim | verdict | notes |
|---|---|---|---|
| 1 | Window: 2f = 6p − 4 + 5a − a², so \|a − 5/2\| ≤ √(6p + 9/4); one free parameter t3 | CONFIRMED | Re-derived by hand from the three moment equations. |
| 2 | Lemma 1: U = {lines of load ≥ 2} is a ⌈T/3⌉-fold dual blocking set | CONFIRMED | Pencil identity g2 + 2g3 + 3g4 = T off S, and s − 1 on S. My checker reproduces fold = ⌈T/3⌉ on the minimal stored sets, with these exceptions: one p = 7 instance (s = 17, fold 4), and q = 9, s = 22 (fold 5). |
| 3 | Lemma 2: U has no dual line when S is minimal and s ≤ 2p+1 | CONFIRMED | Proof correct. The hypothesis s ≤ 2p+1 is needed. At q = 9, s = 22 = 2q+4, minimal stored sets have U containing a dual line (my checker). |
| 4 | Identity 3\|U\| = T(p+1) + p + 2t2 + t3 | CONFIRMED | Re-derived. It is a direct consequence of Σ(x_L − 1) = s(p+1) − N, so the 3350-instance check is a consistency check of the code, not evidence. |
| 5 | Ball's prime bound (t-fold, p prime, t < p/2, no line ⇒ ≥ (t+½)(p+1)) | CONFIRMED (secondary source), primary unread | The memo calls it "recalled". arXiv 2512.24689 (Small 3-fold blocking sets in PG(2,p^n)) is readable from here. Its introduction states: "for p > 3 prime and t ≤ (p+1)/2 Ball proved the lower bound tp + t + (p+1)/2 for the size of t-fold blocking sets", citing S. Ball, *Multiple blocking sets and arcs in finite planes*, J. London Math. Soc. 54 (1996) 581–593. arXiv 1703.07843 gives the same reference. So the journal citation in the memo is right. `results/counting/NOTE.md` wrongly gives "JCTA 1996, …Desarguesian planes". Independent CP-SAT check: no line-free 2-fold set of size ≤ 14 in PG(2,5) (INFEASIBLE, bound 15). At p = 7, t = 2, size ≤ 19: UNKNOWN after 100 s. |
| 6 | Prop. 3: 2t2 + t3 ≥ (p+3)/2, (3p+5)/2, (5p+7)/2 for T ≡ 0, 2, 1 | CONFIRMED (conditional only on the primary statement of Ball's theorem) | Arithmetic re-derived. Hypotheses hold: 1 ≤ t ≈ p/3 < p/2 and p ≥ 13 > 3. **Scope:** it applies only to s ≤ 2p+1, i.e. a ≤ 1, the lower half of the window. The centre (a = 5/2) and the whole upper half are untouched. |
| 7 | Only gain over W1-A05 is case B, p ≡ 2 mod 3: f ≥ (5p+7)/4, one size removed at p = 53, 59, 83, 107, 113, 149, 179, 191, 197 | CONFIRMED | Independent script over all primes 5 ≤ p ≤ 200. It applies W1-A05 Thm 1(A), (B), (C) (including the t3 = 0 / t2 = 0 refinements of (C)), Thm 2 and f ≥ p − 1 per type vector, then Ball-U. The sizes it kills are exactly 94, 106, 151, 196, 208, 277, 334, 358, 370, all with s ≡ 1 and T ≡ 1 (mod 3), and nothing else. Caveat: TRIED_LOG lists only Thm 1(A), (C) of W1-A05 as SOLID. Thm 1(B) (f(p−1) ≥ N − s) is elementary and correct (each defect line has ≤ p−1 points off S), but the memo should say it re-checked it. |
| 8 | §2.3: among load-defined W ⊆ {2,3,4}, only D (case A) and U are forced to cover every point | CONFIRMED (minor gap) | W = {3} is missing from the list (fold 0: take g3 = 0 and g2 + 3g4 = T). W = {2} has fold 1 when T = 1, which is outside the window. Also, D covers every point only in case A. |
| 9 | §2.4: the lacunary argument on the weighted U reduces to dual Rédei / W8 barrier | UNVERIFIED (plausible) | No independent derivation was attempted. This is consistent with W8-redei and W1-A15 in TRIED_LOG. |
| 10 | Data: all p = 5, 7, 11 stored sets satisfy the prime inequalities. q = 9 fails exactly on the Baer subplanes (13 < 15) and the unital (63 < 65) | CONFIRMED | My checker agrees on `sets/q5.txt`, `q7.txt`, `q9.txt`. The unital was checked from `derived_q5_7_9.out` only. Instance counts 70/72/38/154 match the outputs. The raw set files have 75/77/42 records; the memo should say which records are excluded (blank or duplicate). |
| 11 | BBW 12-set at p = 7: \|U\| = 21 vs bound 20 | CONFIRMED | Type (36,12,0,9), \|U\| = 21. |
| 12 | Non-prime planes: q = 27, s = 54, E_U = 35; q = 16, E_U = 20 | CONFIRMED (arithmetic from the stored type vectors) | 2t2 + t3 = 106, T ≡ 2, E_U = (106 − 1)/3 = 35. |
| 13 | §4(a) centre budget E_U ≈ 0.67p .. 2.33p | CONFIRMED as stated | Formulas re-derived. "About 4 times Ball's bound" is loose: the factor is between about 3.3× and 4.7× depending on T mod 3. |
| 14 | §4(b) U-only relaxation feasible at p = 13 for s = 23..27 | CONFIRMED | My own CP-SAT found line-free t-fold sets of PG(2,13) of exact size 63 (t = 3, s = 23), 85 (t = 4, s = 26) and 91 (t = 5, s = 27), verified line by line. **Wording error:** s = 23..27 (a = −3..1) is the lower-middle of the window, not its centre. The centre s ≈ 28–29 has s > 2p+1, where Prop. 3 does not apply at all. For s = 20..22 the relaxation was not shown feasible ("not reached"), so the barrier is not demonstrated there. |
| 15 | `excess.out` "KILLED" labels | REFUTED (as printed) | `excess.py` marks sizes KILLED without the s ≤ 2p+1 condition of Lemma 2. Examples: p = 101, s = 226, 227, 229 (a = +24..+27), and other a > 1 entries. These labels are invalid. The memo text does not rely on them, but its phrases "near the window ends" (plural) and "\|a − 5/2\| ≲ √(3.5p)" (symmetric) look inherited from them. |
| 16 | Novelty "not found in the repo: identity, Prop. 3, case-B gain" | CONFIRMED with a missing cross-reference | Nothing in TRIED_LOG or BARRIERS_INDEX uses a dual multiple blocking set of secant lines. But the repo does already apply Ball's t-fold prime bound to cap-4 sets: on the complement (dossier O10, A21 / v3 L07, `results/counting/NOTE.md`, PRIOR_ART l.175/219). There it fails because t ≥ p/2. The memo must cite this and say that U, with t ≈ p/3, is exactly what gets around the t < p/2 obstruction. |
| 17 | ROUTE TO PROOF: no | CONFIRMED | Stronger than the memo states. Prop. 3 cannot touch any s ≥ 2p+2, which includes the window centre, whatever excess bound is used. Below the centre, the p = 13 relaxation is feasible. |
| 18 | Hygiene | CONFIRMED | No absolute paths and no references to the working environment in the memo, scripts or outputs. Paths in `derived.py` are relative. |

## 2. Counterexample search

- No counterexample to Lemmas 1–2, the identity or Prop. 3 on any stored set with p prime (p = 5, 7, plus the outputs
  for p = 11).
- The only violations are the expected q = 9 objects (Baer subplane, unital), where Ball's theorem does not apply.
- Where the hypotheses fail, the lemmas do too: Lemma 2 fails exactly when s > 2q+1 (q = 9, s = 22). This confirms
  that the hypothesis is needed and that the "upper half" restriction is real.

## 3. REQUIRED edits

1. **Scope of Prop. 3 (§0, §2.2 Consequences, §4, §5, TRIED_LOG draft).** State explicitly that Prop. 3 applies only
   to s ≤ 2p+1 (a ≤ 1), the lower half of the window. Replace "kills whole sizes only near the window ends" and the
   symmetric "|a − 5/2| ≲ √(3.5p) / √(4.5p) / √(5.5p)" with one-sided statements, e.g. "a ≥ 5/2 − √(3.5p)" etc.
   Add to §4 that the centre s = 2p+2, 2p+3 is out of reach of Prop. 3 for a structural reason (Lemma 2 fails;
   U may contain a dual line, as seen at q = 9, s = 22), independently of the excess-bound argument.
2. **§4(b) wording.** At p = 13, s = 23..27 is the lower-middle of the window (centre ≈ 28.5), not "the centre".
   Say that for s = 20..22 the relaxation was not shown feasible.
3. **`excess.py` / `excess.out`.** Either apply the s ≤ 2p+1 condition before printing "Ball cuts some types" and
   "KILLED", or add a header line saying these labels ignore Lemma 2's hypothesis and are invalid for a > 1.
   Regenerate the output.
4. **Citation status of Ball's theorem.** Replace "statement as recalled; source could not be opened" with: primary
   unread; statement confirmed by a secondary source, arXiv 2512.24689 §1 ("for p > 3 prime and t ≤ (p+1)/2 …
   tp + t + (p+1)/2"), reference J. London Math. Soc. (2) 54 (1996) 581–593. Note that `results/counting/NOTE.md`
   cites it wrongly as JCTA. Add the hypothesis p > 3.
5. **Novelty / prior use in the repo.** Add a cross-reference: Ball's t-fold bound was already tried on the
   complement of S (dossier O10, A21 / v3 L07, `results/counting/NOTE.md`, PRIOR_ART) and fails since t ≥ p/2.
   The new point is the dual set U with t ≈ p/3. Keep "not found in the repo" only for the identity, Prop. 3 and
   the case-B gain.
6. **W1-A05 Thm 1(B) status.** TRIED_LOG marks only Thm 1(A), (C) as SOLID. Add one line proving
   f(p−1) ≥ N − s in case B (each defect line has at most p−1 points off S), or cite it as re-checked here.
7. **§2.3.** Add W = {3} (fold 0) to the list. Note that W = {2} has fold 1 only for T = 1 (outside the window), and
   that D is forced to cover every point only in case A.
8. **§2.2 identity label.** The identity is algebraically implied by the moment equations. Say "checked as a code
   consistency test" rather than presenting the 3350 instances as evidence.
9. **§3 counts.** Say which records of `sets/q*.txt` are excluded: the files have 75/77/42 records, against 70/72/38
   instances reported.
10. **§4(a).** Replace "about 4 times Ball's" with "about 3.3 to 4.7 times, depending on T mod 3".

## 4. Bottom line

- The lead is sound as a partial result. Lemmas 1–2, the identity and Prop. 3 are correct. Ball's bound is now
  confirmed via a secondary source. The case-B gain (one size at 9 primes ≤ 200) was reproduced exactly by
  independent code against all of W1-A05.
- The gain is marginal. Prop. 3 is structurally restricted to the lower half of the window, so it cannot reach the
  centre at all. The barrier claim at p = 13 was independently verified.

SURVIVES AS ROUTE TO PROOF: no
