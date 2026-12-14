# Adversarial review — W43 pencil-variance ladder

Reviewer scope: memo.md, scripts/, out/. Independent code lives in the reviewer scratchpad (own PG(2,q),
own GF(8) with t³+t²+1 and GF(9) = F₃[i], naive-subset CNF encoding of every line constraint, one-hot load
indicators with subset clauses, totalizer profile counts, and a *different* symmetry-breaking scheme:
largest load on l_inf with (1:0:0), (1:1:0) ∈ S, second on x = 0 with (0,0) ∈ S, third on x = 1; pysat
CaDiCaL 1.5.3; models re-checked). Around 30 CPU-min, one core, nice 19. No repo file other than this one
was touched; nothing committed.

## Per-claim verdicts

| # | Claim | Verdict |
|---|---|---|
| 1 | Profile enumeration, moment window [(4q+5∓√(24q+9))/2], V_O = Σ(n_L−μ)² levels (q = 7: 0, 7/8, 3/2, 15/8, 2) | **CONFIRMED** (re-derived; own enumeration gives the same 30 profiles with V ≤ 2 at q = 7). |
| 2 | Symmetry breaking (PGL(2,q) 3-transitive on the pencil; kernel (x,y)↦(x,by+cx+d) 2-transitive on x = 0, then transitive on x = 1) | **CONFIRMED** (re-derived; the reviewer's alternative scheme, which uses the kernel's AGL(1,q) action on l_inf, gives identical verdicts). |
| 3 | q = 7: all 24 profiles with V < 2 impossible | **CONFIRMED independently**: all 24 UNSAT with the reviewer's encoding (max 18 s). This includes the 3 profiles that the memo rests on HiGHS alone (see E1). |
| 4 | q = 7: V = 2 realised by (1,6,1,0) s = 16, (4,4,0,0) s = 12, (0,1,6,1) s = 17, (0,4,4,0) s = 13; the other two V = 2 profiles impossible | **CONFIRMED**: all four witness files pass an independent checker. The reviewer's solver finds its own models for these 4 profiles and reports UNSAT for 0;(0,4,4,0);20 and 1;(0,0,4,4);21. **V\*(7) = 2 stands.** |
| 5 | "Low-variance points are isolated" | **PARTLY FALSE as worded.** True for the s = 16 and s = 17 witnesses (next V: 4 or 39/8, then 39/8 or 6). But the s = 12 witness has **9** points with V = 2. The s = 13 witness has one V = 2 point and **8** points with V = 31/8, which is below the repo minimum of 39/8. The sentence "never on a large set of points" (§3.1) is wrong (E4). |
| 6 | q = 8: "V\* ∈ (0, 4]" and "V\*(8) ∈ {8/9, …, 4}" | **UNSUPPORTED as written.** U2 at q = 8 (σ = 0, (0,9,0,0), s = 18) is UNKNOWN in the memo's own scan, so V = 0 was not excluded. U3 alone does not give V\* > 0. **The reviewer resolved the gap**: U2 at q = 8 is UNSAT (26 s), and all four V = 8/9 profiles are UNSAT (28 to 287 s). These verdicts are solver-only, not DRAT. So V\*(8) ∈ [14/9, 4] holds at solver level (E2). The reviewer's run of (1,7,1,0) at q = 8 was stopped after about 5 min with no verdict. |
| 7 | q = 8 V = 4 witness (2,5,2,0), s = 18 | **CONFIRMED** (independent check with GF(2)[X]/(X³+X+1)). Its next-smallest V values are 62/9 and 8. |
| 8 | q = 9 control: U2 and U3 SAT; 6 of 8 profiles at V = 9/10 and 8/5 SAT | **CONFIRMED** for U2 and U3 (reviewer models found in < 1 s, own GF(9)). The 6/8 count matches out/ladder_q9.txt; it was not re-run. |
| 9 | Counting model: every LP-feasible profile is ILP-feasible (126/126); all 16 SAT-needed q = 7 profiles are ILP-feasible; U3 example t = (21,7,7,14) | **CONFIRMED as computed**. The model is correct: the per-point identity Σ_{off} = s + qτ − k, the per-line z-counts and the class-level ordered-pair counts were re-derived. The exact integer recheck is in the code. The example t satisfies Σt = 49, Σn = 136 = 17·8 and Σn(n−1) = 272 = 17·16. |
| 10 | "Refutes W38's heuristic that the obstruction is mod-3 counting" | **OVERSTATED.** What is refuted is *type-aggregated* first-order counting plus class-level second-order counting, with integrality. Pair counts are **class-level, not all pair counts** (the lead summary says "all pair counts"). W38 §2.5 also gives an *exact* F₃ reformulation of U3. That reformulation is per-line incidence data, and the model does not include it. The TRIED_LOG line "the q = 7, 8 obstruction is NOT mod-3 / pair counting" must be scoped (E3). For U2 the same negative was already reported by W34-c1 ("no obstruction at the level of per-direction residues + second moments + summed point residues"). |
| 11 | "Model cannot separate q = 7 from q = 9" | **CONFIRMED** (agg_q9.txt). Add: nor from q = 5. The reviewer's q = 5 run gives **V\*(5) = 0**, with U2 (s = 12) and U3 (s = 13) both SAT. So among q = 5, 7, 8, 9 the threshold is 0, 2, ≥ 14/9, 0. It is not monotone and has no prime/composite pattern. This supports ROUTE = no. |
| 12 | Novelty: "the U2 case at q = 9", "U2 not treated in W38 apart from …" | **REPEAT, must be corrected.** U2 is exactly W34-c1's shape **B0** (R ∉ S, all lines through R of load 2, ε = 0). There it is UNSAT at p = 7 (LRAT + DRAT, independently reproduced) and SAT at q = 5 and q = 9, with the explicit family {x³} ∪ {−x³+dx+e}. W38 also had U23-all-2 (O ∉ S) UNSAT at q = 7, and U3m1 (σ = 1, one load-2 or load-4 line) UNSAT at q = 7. Those are 2 of the 6 V = 7/8 profiles. New in W43: the ladder itself (it was listed as an untried variant in W38-pencil-uniform-c4), V\*(7) = 2, and the counting-model results. W34-c1's untried "Ble2 at p = 7" is partly decided here: σ = 0, a = (0,7,1,0) and (0,6,2,0) are UNSAT. Cross-link it. |
| 13 | Literature | A quick arXiv/web search found nothing on pencil-variance thresholds for (1..C)-sets. Novelty wording "not found in the repo or literature read" is acceptable once the B0/U3m1 repeats are acknowledged. |
| 14 | Labels / hygiene | "16 DRAT-verified + 8 LP-infeasible, solid" is accurate except for the sentence "each of the q = 7 ones that matters is also DRAT-UNSAT or redundant". That is false for 1;(0,6,2,0);11, 0;(5,3,0,0);11 and 1;(0,5,3,0);12, which are HiGHS-only. The reviewer's SAT confirms them in 0.0 s, uncertified. profiles.py's docstring defines V as the mean variance; the code and memo use Vsum. That is a cosmetic mismatch. extra_probes.txt records the discarded invalid probe correctly. No other repo files were modified. |

## REQUIRED edits

- **E1.** §2/§3.1/§6: replace "each of the q = 7 ones that matters is also DRAT-UNSAT or redundant" with
  "three LP-only exclusions (1;(0,6,2,0);11, 0;(5,3,0,0);11, 1;(0,5,3,0);12) are HiGHS verdicts. They are
  confirmed UNSAT by the reviewer's independent SAT encoding but have no DRAT certificate." Alternatively,
  run them through ladder_run.py with DRAT=1; each takes about 0 s. Only then keep "certified" for V\*(7) = 2.
- **E2.** §3.2, outcome line, lead summary and TRIED_LOG: "V\* ∈ (0, 4]" was not supported, because U2 at
  q = 8 was UNKNOWN. Replace it with "U3 (DRAT, W38) and, per the review, U2 and all four V = 8/9 profiles are
  UNSAT (solver verdicts without DRAT; reviewer encoding). Hence V\*(8) ∈ [14/9, 4] at solver level." Either
  DRAT-certify these five profiles or label them as uncertified.
- **E3.** §4, "Refuted" label and TRIED_LOG. Scope the mod-3 claim: "not implied by per-point (hence all
  per-point mod-3) identities, per-pencil-line incidence counts and *class-level* pair counts, with
  integrality". Drop "all pair counts". State that W38 §2.5's exact F₃ reformulation is incidence-level and
  untested. Change "the q = 7, 8 obstruction is NOT mod-3 / pair counting" to "… is not explained by
  aggregated mod-3/pair counting". Cite W34-c1 for the same negative on U2.
- **E4.** §3.1/§5: delete "never on a large set of points". Report that the s = 12 witness has 9 V = 2 points,
  and the s = 13 witness has 8 points at V = 31/8. Keep "isolated" only for the window-centre witnesses
  (s = 16, 17) and as a heuristic.
- **E5.** Novelty (§1, §6, TRIED_LOG):
  - U2 = W34-c1 shape B0. Its p = 7 UNSAT and q = 9 SAT are repeats, so remove "the U2 case at q = 9" from
    the novelty list.
  - σ = 1 (0,1,7,0) and (0,0,7,1) at q = 7 are W38 U3m1 repeats.
  - Add the cross-link: this lead partially decides W34-c1's untried "Ble2 at p = 7".
- **E6.** Optional but recommended: add q = 5 (V\* = 0, U2 and U3 SAT) to the controls. This shows the
  threshold is non-monotone across q = 5, 7, 8, 9.

## GO / NO-GO

**GO as data** (a correct, reproducible V\*(7) = 2, plus aggregated-counting negative results) once E1–E5 are
applied. **NO-GO as a route.** The ladder breaks at V = 2 at q = 7, at the window centre. V\*(5) = V\*(9) = 0.
Nothing uses primality, and the counting model cannot see the q-dependence.

SURVIVES AS ROUTE TO PROOF: no — the variance ladder breaks at V = 2 already at q = 7 (independently reproduced; V*(5) = V*(9) = 0), so a "some point has low pencil variance" restriction cannot reach general (1..4)-sets, and the q = 7 exclusions are not explained by aggregated (mod-3/pair) counting.
