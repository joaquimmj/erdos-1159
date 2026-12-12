# Review of W28-p4-violfloor (violation-floor measurement, untried item 20)

Scope: memo.md, scripts/ (hk.c, vf.c, run_main.sh, analyse.py, verify_sets.py), data/. The reviewer ran everything at nice 19 on one core, using about 9 CPU-minutes. Reviewer code (not kept in the repo):
- an independent point-set checker written in pure Python. It enumerates the lines through each point by cross products and uses its own normalisation; it shares no code with hk.c or verify_sets.py;
- a copy of W12 `ls2.c` changed only to save the best state and print its load profile;
- re-runs of hk and vf.

## Per-claim verdicts

| # | Claim | Verdict | Notes |
|---|---|---|---|
| 1 | W2-amplif statement: e_K < N^{1−1/m} ⇒ c ≤ mK, so e_K < √N ⇒ c ≤ 2K; #1159 ⇔ e_K ≤ q^{2−a} | CONFIRMED | Matches TRIED_LOG W2-amplif: c ≤ K(⌊ln N/ln(N/e_K)⌋+1). The smallest integer m > ln N/ln(N/e) is ⌊·⌋+1, which is what analyse.py uses. |
| 2 | Prop 0: if S is a line, every other line has load 1, so there is 1 bad line and the ls2 soft penalty is p+1−K | CONFIRMED (trivial) | ls2 `pen(c)` is 1 for c = 0 and c−C for c > C, so the penalty is exactly Σ([x=0] + max(0, x−K)). The penalty of a line is p+1−K. |
| 3 | The W12 cap-5 plateau (20, 52, 94, 145, 206) is the line bound 27, 57, 97, 147, 207, slightly undercut; ratios 0.74…0.995; the search converges to one-heavy-line states | CONFIRMED as DATA, mislabelled SOLID | The numbers match W12-kahn/e5.txt and the ratios are right. The reviewer re-ran modified ls2 for 20 s, seed 1. The best state at p = 31 has one line of load 22 and 2 uncovered lines (penalty 20). At p = 101 it has one line of load 99 and 0 uncovered lines (penalty 94). So the reading is correct, but it is an empirical statement about ls2 trajectories, not a consequence of Prop 0. At p = 31 the undercut is 26%, which is not "slight". |
| 4 | vf falls into the 1-bad-line state, even with OV = 1000 ("p = 101, K = 5, best_bad = 1 in every setting tried") | CONFIRMED by re-run; no log in data/ | The reviewer re-ran vf at (101, 5), 20 s, seed 1, with OV = 1 and OV = 1000: best_bad = 1 (unc 0, over 1) both times. data/ holds no K = 5 vf log, though. The saved K = 6 vf logs show the line state only at p = 199. At p = 101, 307 and 401, best_bad is 315, 5262 and 9480. So "falls into exactly this state" depends on the setting. |
| 5 | Item-20 / W12 "αp floor" refuted as evidence | CONFIRMED | Follows from 2 and 3: a state with an overloaded line is not a hard-cap set and gives nothing to W2-amplif. This was already foreseen: item 20 itself says "Barrier: local-search floor is algorithmic, not evidence", and the W12 review says the "glassy floor is algorithmic". The memo should say that it confirms these, not present the finding as new. |
| 6 | Hard-cap table ê_K(p), K = 5, 6, 7, p = 53..401 | CONFIRMED | All 25 best sets (and set_long_p151_K6) were re-checked with the reviewer's own checker. Size, distinctness, max load ≤ K and the external count match the table exactly. hk (101, 7, seed 1, 60 s) reproduces 65. |
| 7 | Fits: e/N rising; slopes 2.36 / 2.58 / 2.88 on p ≥ 199; ê ≤ αp only at (53, 6), (101, 7), (53, 7) | CONFIRMED | Matches analysis.txt and the table. These are local-search upper bounds only (as labelled). |
| 8 | Second method (vf + repair) within 5% of hk at K = 6 | CONFIRMED | 441/438, 3315/3171 (+4.5%), 10164/9737 (+4.4%), 19340/19567 (−1.2%). |
| 9 | Budget: 151/6 gives 1520 at 1 s, 1520 at 100 s, 1500 at 300 s | CONFIRMED | hk_long_p151_K6.log; note this run used seed 2. |
| 10 | "For p ≥ 199 the best set is reached within 1 s and never improves" | REFUTED (minor) | At (199, 7): 1222 at 1 s → 1213 at about 26 s (tbest = 25.9). At (199, 8) and (251, 8) the reviewer's runs had tbest = 48 s and 37 s. The claim holds at K = 5, 6 for p ≥ 199, and at K = 7 for p ≥ 251. |
| 11 | Concurrency spread (maxconc ≈ average plus fluctuation, not a pencil) | CONFIRMED, loosely | maxconc is 1.3–2× the average (e.g. 47 against 22.9 at (401, 7)), far below p+1. |
| 12 | Repo witnesses: "e_5 = 0 for p ≤ 43 (and 41); e_6 = 0 up to p = 79; e_7 = 0 at 101..197; e_8 = 0 up to 461" | REFUTED as stated | No cap-6 set is known at 59, 71 or 73 (W22B-ls2-sweep: "nothing found … at K = 6 for 59, 71, 73"). No cap-7 set is known at 151, 157, 167, 179, 181 or 193: cap 8 is the best known there (W24-kcensus; W22B: "nothing ≤ 7 at 151"; K_r census: kr:3 cap 7 none at 151..997). Cap 8 is not known at 349, 367..389 or 401..457 (W25-cap8-401: only 461 found in 401..509). Correct wording: cap ≤ 5 at the primes 11..43; cap ≤ 6 at 47, 53, 61, 67, 79; cap ≤ 7 at 101..149 except 151 (that is, at 101, 103, 107, 109, 113, 127, 131, 137, 139, 149), and at 163, 173, 191, 197; cap ≤ 8 at every prime 101..353 except 349, and at 397 and 461. |
| 13 | "ê_7(151) = 459 and ê_7(199) = 1213, where the true value is 0. The LS floor is algorithmic" | Examples REFUTED; conclusion CONFIRMED with other examples | No cap-7 set is known at 151 or 199 (197 is the largest prime with one), so "true value 0" there is unsupported. Valid examples from the memo's own table are (53, 6): ê = 24 but c(53) ≤ 6 (W2-eK-sandwich); and (101, 7): ê = 65 but a cap-7 set at 101 is in the repo. Reviewer data: hk at K = 8 (60 s, seed 1) gives ê_8(199) = 250 and ê_8(251) = 736. The repo has cap-8 sets at both primes (W23: SOL at every prime 101..353 except 349), so the true e_8 is 0 there. With these examples, "the floor is algorithmic" stands. |
| 14 | Amplification bound from LS sets: c ≤ 12 (p = 53), c ≤ 14 (p = 101), c ≤ 28..40 from p = 199 | PARTLY REFUTED | analysis.txt itself gives c ≤ 7 at p = 53 (the (53, 7) set has 0 external lines, so it is a cap-7 blocking set). The repo already has c(53) ≤ 6. The figure for 101 and the 28..40 range are correct as computed. |
| 15 | §5 heuristic: β-constant amplification 6.5 / 5.7 / 4.9 · ln p; worse than e·ln q and than C_alg ≈ 2.07 ln p | CONFIRMED (arithmetic), HEURISTIC (as labelled) | 2K/ln(1/β): 10/1.528 = 6.54, 12/2.112 = 5.68, 14/2.865 = 4.89. "e·ln q" is the plain first-moment model threshold (W22C, P3), not a proved "random/nibble constant". Cite that source and reword. |
| 16 | Hygiene | CONFIRMED | There are no absolute paths and no environment-specific references in memo.md, scripts or data. Labels are present. No novelty claims are made. |

## REQUIRED edits

1. **§4 "Comparison with invariant witnesses" and §6 / §8:** replace the witness list with the correct one (row 12). Remove "true value is 0" for ê_7(151) and ê_7(199). Support "the LS floor is algorithmic" with (53, 6) → 24 against 0 and (101, 7) → 65 against 0. Optionally also cite K = 8: ê_8(199) = 250 and ê_8(251) = 736 against known cap-8 sets (reviewer runs: `./hk 199 8 60 1 out 0.3`, `./hk 251 8 60 1 out 0.3`). Fix the TRIED_LOG draft line "ê_7 = 459 / 1213 at p = 151 / 199, where invariant cap-7 sets give e_7 = 0" in the same way.
2. **§4 amplification bound:** change "c ≤ 12 (p = 53)" to "c ≤ 7 at p = 53 (the (53, 7) set is a cap-7 blocking set; the repo already has c(53) ≤ 6)".
3. **§4 budget:** change "For p ≥ 199 the best set is reached within 1 s and never improves" to "For K = 5, 6 at p ≥ 199 and K = 7 at p ≥ 251 …; at (199, 7) it improves 1222 → 1213 at about 26 s".
4. **§2 labels:** keep Prop 0 as SOLID. Relabel "the W12 plateau is the line bound / the search converges to one-heavy-line states" as DATA, and support it with an inspection of the best state: a load-22 line at p = 31 and a load-99 line at p = 101 in a re-run of ls2. Drop "slightly" (the p = 31 undercut is 26%). In the TRIED_LOG draft, change "SOLID: the W12 … plateau … is the trivial line bound" to "SOLID: Prop 0; DATA: W12 plateau states are one-heavy-line states".
5. **§2 vf claim:** either save the (101, 5) vf logs (OV = 1 and 1000) to data/ and add them to run_main.sh, or drop the "DATA" tag. Also note that the saved K = 6 vf runs reach the line state only at p = 199 (best_bad 315 / 5262 / 9480 at 101 / 307 / 401).
6. **§5:** attribute "e·ln q" to the plain first-moment threshold (W22C, P3) rather than calling it a "generic random/nibble constant".
7. **§6 / §8:** state that the outcome confirms the barrier already recorded for item 20 ("local-search floor is algorithmic, not evidence") and the W12 review caveat. This lead adds the concrete mechanism (Prop 0 plus heavy-line states) and the hard-cap numbers; the conclusion itself is not new.

## Overall

- The data are sound: every set was re-verified independently, and the hk and vf results were reproduced.
- Prop 0 is trivially correct. The W12 plateau really is a one-heavy-line artefact (re-run confirmed).
- One supporting comparison is wrong: no cap-7 set is known at 151 or 199, and the witness ranges are overstated. The conclusion still holds with the corrected examples.
- No YES signal. The verdict "ROUTE TO PROOF: no" is correct.

SURVIVES AS ROUTE TO PROOF: no
