# Journal

## 2026-12-09 (23:00 UTC)

PG(2,13), cap 4. 13 of 24 cases are closed (6-24, 6-25, 6-27, 7-24, 7-25, 8-25, 8-26, 8-27, 9-28, 9-29, 10-31, 10-32,
11-34; `results/q13_cap4_status.md`). 11 are open.

Open cases, cheapest first. Items are the D1o+R11d-kept items (`compute/y<KS>/todo.txt`). Cost is the estimate from
120 calibration items with xccl 1.2 (CPU-h); xccl 1.3 uses about 0.6 of that, and D1o keeps about 0.75 of the items.

| order | case | items | est. CPU-h (1.2, D1 items) | run (xccl 1.3, dispatched 22:58 UTC) |
|---|---|---|---|---|
| 1 | 7-26 | 95,440 | 165 | 48425434935 |
| 2 | 9-30 | 8,620 | 239 | 48425447829 |
| 3 | 8-28 | 33,920 | 251 | 48425459836 |
| 4 | 10-33 | 1,380 | 253 | 48425474078 |
| 5 | 7-28 | 28,280 | 325 | 48425487538 |
| 6 | 9-32 | 5,520 | 765 | 48425500294 |
| 7 | 7-27 | 179,960 | 1,242 | 48425514246 |
| 8 | 9-31 | 14,260 | 1,281 | 48425527450 |
| 9 | 8-29 | 52,080 | 1,291 | 48425540705 |
| 10 | 8-31 | 14,140 | 1,406 | 48425553111 |
| 11 | 8-30 | 39,100 | 1,967 | 48425567189 |

7-27 has the most items, but its items are cheap; 8-30 is the most expensive case.
Solver for every run: xccl 1.3 (`compute/xcc/xccl.c`, sha16 in each log's TOOLS line), flags as in
`compute/xcc/run_item.sh`, deterministic (no seed). Every UNSAT carries an LRAT proof checked by lrat-check-strict and
lrat-trim; acceptance `python3 compute/xcc/accept.py K S <logs> --drop d1or11d`.

## 2026-12-10 03:50 UTC: 7-26 closed
- Run 48425434935 (y726), xccl 1.3, deterministic (no seed), flags as in `compute/xcc/run_item.sh`.
- 95,440/95,440 D1o+R11d-kept items UNSAT, each LRAT proof checked by lrat-check-strict and lrat-trim.
- `python3 compute/xcc/accept.py 7 26 <logs> --drop d1or11d`: ACCEPTED, 0 sha mismatches (local acceptance 7 min CPU).
- Certificates: `results/q13_726/xcc_48425434935/` (job logs with per-item proof hashes), `results/q13_726/acceptance_xcc.txt`.
- 14 of 24 cases closed; 10 open.

## 2026-12-10 04:50 UTC: 9-30 closed
- Run 48425447829 (y930), xccl 1.3, deterministic (no seed), flags as in `compute/xcc/run_item.sh`.
- 8,620/8,620 D1o+R11d-kept items UNSAT, each LRAT proof checked by lrat-check-strict and lrat-trim.
- `python3 compute/xcc/accept.py 9 30 <logs> --drop d1or11d`: ACCEPTED, 0 sha mismatches (local acceptance 77 s).
- Certificates: `results/q13_930/xcc_48425447829/`, `results/q13_930/acceptance_xcc.txt`.
- 15 of 24 cases closed; 9 open.

## 2026-12-10 07:00 UTC: 8-28 and 10-33 closed
- Runs 48425459836 (y828) and 48425474078 (y1033), xccl 1.3, flags as in `compute/xcc/run_item.sh`.
- 8-28: 33,920/33,920 and 10-33: 1,380/1,380 D1o+R11d-kept items UNSAT, each LRAT proof checked by lrat-check-strict and lrat-trim.
- `accept.py ... --drop d1or11d`: both ACCEPTED, 0 sha mismatches (local acceptance 6 min and 20 s).
- Certificates: `results/q13_828/`, `results/q13_1033/`.
- 17 of 24 cases closed; 7 open (7-27, 7-28, 8-29, 8-30, 8-31, 9-31, 9-32).

## 2026-12-10 09:05 UTC: 7-28 closed
- Run 48425487538 (y728), xccl 1.3: 28,280/28,280 D1o+R11d-kept items UNSAT, each LRAT proof checked by lrat-check-strict and lrat-trim.
- `accept.py 7 28 <logs> --drop d1or11d`: ACCEPTED, 0 sha mismatches (local acceptance 2 min). Certificates: `results/q13_728/`.
- 18 of 24 cases closed; 6 open (7-27, 8-29, 8-30, 8-31, 9-31, 9-32).

## 2026-12-10 13:15 UTC: 9-32 closed
- Run 48425500294 (y932), xccl 1.3: 5,520/5,520 D1o+R11d-kept items UNSAT, each LRAT proof checked by lrat-check-strict and lrat-trim.
- `accept.py 9 32 <logs> --drop d1or11d`: ACCEPTED, 0 sha mismatches. Certificates: `results/q13_932/`.
- 19 of 24 cases closed; 5 open (7-27, 8-29, 8-30, 8-31, 9-31).

## 2026-12-10 23:10 UTC: 7-27 closed
- Run 48425514246 (y727), xccl 1.3: 179,960/179,960 D1o+R11d-kept items UNSAT, each LRAT proof checked by lrat-check-strict and lrat-trim.
- `accept.py 7 27 <logs> --drop d1or11d`: ACCEPTED, 0 sha mismatches. Certificates: `results/q13_727/`.
- 20 of 24 cases closed; 4 open (8-29, 8-30, 8-31, 9-31).

## 2026-12-11 03:05 UTC: queue timeout, re-dispatch
- GitHub cancelled every job still queued 24 h after dispatch (02:18 UTC on 11 December): runs 48425540705 (8-29, 83/83
  chunks), 48425553111 (8-31), 48425567189 (8-30) and 24 of the 87 chunks of 48425527450 (9-31: chunks 55, 64-86).
  No item result is lost: a cancelled chunk never started.
- Re-dispatched the 24 cancelled 9-31 chunks: run 48702702722 (`name=y931 chunks=87 only=55,64-86 tools=no`, ref dev;
  compute/xcc, compute/allt4q and compute/y931 unchanged since the first dispatch).
- 8-29, 8-31, 8-30 will be re-dispatched one case at a time once the queue is short, so no job waits 24 h.

## 2026-12-11 08:13 UTC: 8-29 re-dispatch, first half
- Run 48742847970: `name=y829 chunks=83 only=0..41 tools=no`, ref dev (compute/xcc, compute/allt4q, compute/y829
  unchanged since the first dispatch except compute/xcc/NOTE.md). Chunks 42..82 follow when the queue is short, so no
  job waits 24 h. 9-31 re-dispatch 48702702722: 12 running, 12 queued at 08:12.
- Sweep run 48454282389 also lost chunks 0, 4, 15 to the 24 h queue limit; to be re-dispatched.

## 2026-12-11 12:25 UTC: 9-31 closed
- Runs 48425527450 + 48702702722 (y931), xccl 1.3: 14,260/14,260 D1o+R11d-kept items UNSAT, each LRAT proof checked by lrat-check-strict and lrat-trim.
- `accept.py 9 31 <logs> --drop d1or11d`: ACCEPTED, 0 sha mismatches. Certificates: `results/q13_931/`.
- 21 of 24 cases closed; 3 open (8-29, 8-30, 8-31).

## 2026-12-11 12:30 UTC: 8-29 re-dispatch, second half
- Run 48780365436: `name=y829 chunks=83 only=42..82 tools=no`, ref dev (same code). With 48742847970 (chunks 0..41) this covers all 83 chunks of 8-29.

## 2026-12-11 17:22 UTC: 8-31 re-dispatch, first half
- Run 48835383528: `name=y831 chunks=90 only=0..44 tools=no`, ref dev at 2ffbfc9 (compute/xcc, compute/allt4q, compute/y831, .github unchanged since 41376327 except compute/xcc/NOTE.md). Queue had 5 jobs waiting. Chunks 45..89 follow when the queue is short.
- 8-29: run 48742847970 (chunks 0..41) finished: 26,373 items, all UNSAT, all checked by both checkers. Run 48780365436 (chunks 42..82): 19 done, 18 running, 5 queued.
- Sweep run 48752251757: chunk 0 (p = 41) gave a cap-5 blocking set of size 99, verified (2ffbfc9). Chunks 4 and 15 still running.

## 2026-12-11 20:40 UTC: 8-29 closed
- Runs 48742847970 + 48780365436 (y829), xccl 1.3: 52,080/52,080 D1o+R11d-kept items UNSAT, each LRAT proof checked by lrat-check-strict and lrat-trim; 0 duplicate item indices.
- `accept.py 8 29 <logs> --drop d1or11d`: ACCEPTED, 23,160 of 75,240 dropped, 0 sha mismatches. Certificates: `results/q13_829/`.
- 22 of 24 cases closed; 2 open (8-30, 8-31). 8-31 first half (run 48835383528) running; 8-30 not yet re-dispatched.
- Sweep run 48752251757 finished: p = 109 gives a verified cap-7 set (2494929); p = 61 no witness.

## 2026-12-11 21:34 UTC: 8-31 re-dispatch, second half
- Run 48880495418: `name=y831 chunks=90 only=45..89 tools=no`, ref dev at 45f753e (same code; only compute/xcc/NOTE.md differs from 41376327). With 48835383528 (chunks 0..44: 19 done, 20 running, 7 queued) this covers all 90 chunks of 8-31.

## 2026-12-12 01:41 UTC: 8-30 re-dispatch, first third
- Run 48914447463: `name=y830 chunks=126 only=0..41 tools=no`, ref dev at c76e646 (compute/xcc, compute/allt4q, compute/y830, .github unchanged since 41376327 except compute/xcc/NOTE.md). The first 8-30 run (48425567189) was cancelled by the 24 h queue limit before any job started. Chunks 42..83 and 84..125 follow when the queue is short.
- 8-31: run 48835383528 (chunks 0..44) finished: 7,075 items, all UNSAT, all checked by both checkers. Run 48880495418 (chunks 45..89): 17 done, 20 running, 9 queued.

## 2026-12-12 05:00 UTC: 8-31 closed
- Runs 48835383528 + 48880495418 (y831), xccl 1.3: 14,140/14,140 D1o+R11d-kept items UNSAT, each LRAT proof checked by lrat-check-strict and lrat-trim; 0 duplicate item indices.
- `accept.py 8 31 <logs> --drop d1or11d`: ACCEPTED, 6,320 of 20,460 dropped, 0 sha mismatches. Certificates: `results/q13_831/`.
- 23 of 24 cases closed; 1 open (8-30, run 48914447463 chunks 0..41 running; 42..125 to follow).
- Wave 23 committed (17966a9); wave 24 lead A (K_r census) running locally.

## 2026-12-12 05:48 UTC: 8-30 re-dispatch, second third
- Run 48938198124: `name=y830 chunks=126 only=42..83 tools=no`, ref dev at 2fde5b1 (compute/xcc, compute/allt4q, compute/y830, .github unchanged since 41376327 except compute/xcc/NOTE.md). Run 48914447463 (chunks 0..41): 15 done, 20 running, 7 queued. Chunks 84..125 follow when the queue is short.

## 2026-12-12 09:54 UTC: 8-30 re-dispatch, last third
- Run 48960238666: `name=y830 chunks=126 only=84..125 tools=no`, ref dev at f02260a (compute/xcc, compute/allt4q, compute/y830, .github unchanged since 41376327 except compute/xcc/NOTE.md). With 48914447463 (chunks 0..41, finished: 13,060 items, all UNSAT, both checkers VERIFIED) and 48938198124 (chunks 42..83: 14 done, 20 running, 8 queued) this covers all 126 chunks of 8-30.

## 2026-12-12 17:12 UTC: 8-30 closed
- Runs 48914447463 + 48938198124 + 48960238666 (y830, chunks 0..41, 42..83, 84..125), xccl 1.3: 39,100/39,100 D1o+R11d-kept items UNSAT, each LRAT proof checked by lrat-check-strict and lrat-trim; 0 duplicate item indices.
- `accept.py 8 30 <logs> --drop d1or11d`: ACCEPTED, 17,000 of 56,100 dropped, 0 sha mismatches. Certificates: `results/q13_830/`.
- 24 of 24 cases closed. Human-review items (Lemma Delta, Lemma T, lex-leader, D1/D1o/R11d corollaries) remain before stating c(PG(2,13)) = 5 as a theorem.

## 2026-12-12 17:14 UTC: lsinv dispatch (wave 24 lead B)
- Run 49002426202: `name=lsinv chunks=40 tools=no`, ref dev at c5dcf2d (compute/lsinv unchanged since 17966a9). Invariant search for cap-7/cap-8 sets at the 40 primes 199..997 of `compute/lsinv/params.txt`; outputs `VERDICT … VERIFIED/PARTIAL/FAILED/NO_WITNESS` per prime.

## 2026-12-12 17:30 → 2026-12-13 12:00 UTC: waves 24–53
- Research waves 24 to 53 ran and were recorded one by one; each has a row in `OVERVIEW.md` §3, one entry per lead in
  `notes/research/TRIED_LOG.md` and rows in `notes/research/BARRIERS_INDEX.md`. Main outcomes: c(PG(2,13)) = 5 paper
  (`paper/pg13/`), V\*(7) = 2, V\*(8) = 4, c(59) ≤ 6, spectrum of PG(2,9), B0 empty at p = 11 (LRAT).

## 2026-12-13 12:23 UTC: waves 52–53 recorded (41eb871)
## 2026-12-13 12:59 UTC: wave 51 recorded (1b6414b) — B0 empty at p = 11 (LRAT), c_B(11) = 5.
## 2026-12-13 14:14 UTC: waves 50 and 56 stopped and saved partially (beeae9f); wave 55 recorded (dce67ca)
- Decision of the owner: NO direction only; the YES-direction wave 56 and the construction wave 50 were stopped and saved
  without review (`STATUS_STOPPED.md` in each directory). Wave 57 (ideation) and wave 58 stopped and replaced by wave 59.

## 2026-12-13 14:23 UTC: novelty log created (4823956)
- `novelty_log.md`: check against Asgarli–Ghioca–Yip, arXiv:2510.15332 (DCC 94 (2026) 217), Thms 1.2, 1.3, 3.1, 1.4.
  Unions of boundedly many bounded-degree curves are theirs; only torus/Singer subgroups with order and index unbounded,
  asymptotic in q, are pursued.

## 2026-12-13 14:40 UTC: waves 54 and 50 recorded (a0a017c)
- c(PG(2,71)) ≤ 6 (213 points, Stab = F21, 4 checkers). Smooth essential-cubic lemma false in char 3 for C ≥ 7.
  TRIED_LOG 269 entries.

## 2026-12-13 14:59–18:03 UTC: novelty-log entries from wave 59 (6bd24de, 6b8f8d0, 4d78fc3, 4585506)

## 2026-12-13 18:15 UTC: wave 59 recorded (78bb404)
- Strategies 1 + 2 combined. Strategy 1 (NO for a structured class): solid restricted-class theorem for
  split-torus-invariant (1..C)-sets with index e or width t unbounded, p prime large (Theorems B, B♭, D, R\*, exact
  j0(C) certificate). Strategy 2 (one structure conjecture landing in that class): the chain is correct, but every
  version (S2-AI, RB, X_C) is equivalent to NO_C. Singer: no bound on C without Conjecture J.
- Honest estimate: about 1 % that this becomes a proof; about 40 % that a torus note is publishable. TRIED_LOG 278.

## 2026-12-13 20:43 UTC: wave 60 recorded (035ad0f)
- Monodromy lemmas M1, M2, N, W re-proved independently (third pass). Torus narrow widths t = 2, 3 closed (Theorems G,
  G′, G_rob). Barrier Theorem P: cap-free moment methods cannot pass |H| ≈ p^(2/3).
- Singer track closed as a route. The inverse step ("bounded loads ⇒ structure") is equivalent to NO_C for four
  families of statements (algebraic, spectral, Singer, S2-AI). Strategy 1 + 2 bridge blocked.
- Torus note written: `notes/research/2026-12-13_wave60_torus_note/note.md` and `paper/` (4 review edits R1–R4 still
  to apply to the PDF). TRIED_LOG 285.

## 2026-12-13 20:10 UTC: external sketch reviewed (no changes made to it)
- Private repository erdos-1159-research, branch `research/alteration`, `notes/curve_sieve.md` (commit 5b3f3f4):
  unions of irreducible curves of degrees ≥ 2 with product of degrees ≤ p^(1/100) contain no blocking set.
- Three independent reviews: A, B, C correct at the level of a careful sketch, five repairs needed (exact-degree
  condition in the Noether-form test, self-contained generic monodromy, bin bound, drop O_C in A since the cap is not
  used, cite W38 Thm B). A is an effective, growing-degree version of AGY Thm 3.1. The open §6 concentration assertion
  is strictly stronger than NO and belongs to the known inverse-step family. 0–5 % toward a full solution.
- Proposed merged target Q\*(C): curve class of curve_sieve A together with the torus class of waves 59–60.

## 2026-12-13 20:50 UTC: wave 61 launched
- New architectures after the strategy 1 + 2 bridge stalled (NO direction only): Rédei / lacunary polynomials at
  primes with bounded loads; Segre-type rigidity for cap 3; containers / entropy counting; exact c(17), c(19);
  fresh ideation (Chebotarev's theorem on minors of the prime-order DFT, Tao's uncertainty principle).
  Directories `notes/research/2026-12-13_wave61_*/`, pushed when recorded.

## 2026-12-13 22:30 UTC: wave 61 judged; wave 62 launched
- Wave 61: 0/5 routes to proof. Only new fact: a cap-4 blocking set of PG(2,17) has no collineation of order 3, so
  its stabiliser has order ≤ 2 (LRAT; involution cases still open). c(17), c(19) remain in {4, 5}. Rédei Prop M is
  known in substance; containers reduce to a tautology (repeat of W31); the prime-only lemma of the ideation track
  repeats W38 Prop N. Recording follows when its deepen stage ends.
- Wave 62 (maximum effort on the inverse step "bounded loads ⇒ structure", NO direction): ten angles —
  minimal blocking sets at primes above 3(p+1)/2, Elekes–Szabó / Green–Tao collinear-triple structure, Fourier slice
  with Tao's uncertainty principle and Chebotarev's minor theorem, Rédei conjecture M2, a uniform proof for C = 4,
  ultraproducts / model theory, polynomial method, recent-literature sweep, the merged curve + torus target Q\*(C),
  and the involution case of the PG(2,17) stabiliser. Directories `notes/research/2026-12-13_wave62_*/`.

## 2026-12-13 23:20 UTC: novelty audit of wave 62; wave 62b and c(17) compute packaging launched
- Audit of the ten wave-62 angles against TRIED_LOG / BARRIERS: ultraproducts and field-scale Elekes–Szabó were
  already tried (W26-ergodic-loeb, W31-ultra-approx), Chevalley–Warning in W31-modcount, Ball–Gács in W37/W40,
  Chebotarev in W38/W61. Those tracks must state how they differ; reviewers check repeats.
- Wave 62b launched: 20 cross-field method combinations generated, each checked against TRIED_LOG, BARRIERS and every
  memo; only the three best never-tried combinations are worked on (`notes/research/2026-12-13_wave62b_combo*/`).
- The owner approved GitHub Actions compute. The PG(2,17) cap-4 involution-stabiliser cases are being packaged as
  `compute/c17inv/` for the generic `compute` workflow (dispatch after an independent check).

## 2026-12-13 23:55 UTC: compute/c17inv committed and dispatched
- `compute/c17inv/`: the 12 open involution-stabiliser cases of a cap-4 blocking set in PG(2,17) (chunks 0–11) plus
  5 controls (chunks 12–16: order-3 cases at q = 17 known UNSAT, q = 11 Klein SAT, q = 11 and q = 13 UNSAT). Encoding
  identical to wave 61 (CNF hashes match). Streamed LRAT checked by two checkers; UNSAT only if both pass, SAT only
  if `src/verify.py` passes. Local controls: 3/3 PASS. Independent check: READY.
- Dispatched with the generic `compute` workflow: name=c17inv, chunks=17, tools=yes (run 49178988828, dispatched 23:29 UTC).

## 2026-12-14 00:30 UTC: wave 62b finished (never-tried combinations)
- 20 cross-field combinations generated and checked one by one against TRIED_LOG, BARRIERS and every memo: none fully
  tried before, 14 partially (a component already used in the same role), 5 never tried (C06, C10, C11, C16, C20);
  C15 tautological, C16 refuted by computation at p = 13, C03/C14/C17 rest on false claims about q = 27.
- The three best never-tried ones were worked and reviewed (`notes/research/2026-12-13_wave62b_combo{1,2,3}/`):
  Weisfeiler–Leman closure → Schur–Wielandt → torus theorem (re-encodes W14 (iii) / AGY; asymptotic form ⇔ NO_C);
  planar functions → Gluck–Rónyai–Szőnyi–Hiramine (exact identity per slope; witnesses match the random model,
  612/612); Peluse nonlinear Roth → conics (ratios to random 0.9993–1.0012 for p ≥ 29: killed). No route to proof.
- Common mechanism of the three failures: any statistic valid at primes for all dense sets cannot tell a (1..C)-set
  from a random set. To be recorded with wave 62.
- Also launched: independent review of the external note `notes/cusp_trace.md` (erdos-1159-research, commit
  5277949: cap-4 sets containing the cuspidal cubic y = x³, elliptic-trace constraints). Read-only.

## 2026-12-14 00:50 UTC: external note cusp_trace.md reviewed (read-only)
- erdos-1159-research, branch research/alteration, commit 5277949, `notes/cusp_trace.md`: (1..4)-sets containing a
  cuspidal cubic up to h points; residual orbits constrained by Frobenius traces of E_t: w² = 4m³ − 27(t − m)².
- Three independent reviews: no wrong step. Fixes: state d ≤ N; Lenstra citation probably Prop 1.9(b), not (a);
  the q = 27 failure is a characteristic-3 degeneration (H_t = t(z − 1)⁶), not a primality effect — bounds (1), (2)
  hold over any F_q of characteristic ≥ 5. Budget §2 overlaps W3. Trace mechanism not found in the repo.
- Scope: hypothesis class possibly empty (computed, uncertified: no (1..4)-set contains a whole cuspidal cubic at
  p = 11); known prime witnesses have only 27–45 points on their best cubic. Excludes the extreme configurations
  (one heavy orbit, random-like residual), not the √p × √p one (Paley-type clique barrier).
- Estimates: excluding the restricted class 10–15 %; contribution to "no cap 4 at large p" ≤ 2 %; full #1159 ≈ 0 %.

### 2026-12-14 00:10 UTC — point d'étape
- Calcul c17inv (run 49178988828) : 6/17 jobs terminés (succès), 12 en cours.
- Vagues 61 et 62 : toujours en cours.
- Prochain point dans 60 min.

### 2026-12-14 00:15 UTC — PAUSE demandée
- Vague 61 (wf_fc9b1b97-a14) et vague 62 (wf_236ad095-663) arrêtées en cours de route ; reprise possible depuis le cache des workflows. Non enregistrées.
- Processus solveurs locaux de la vague 61 (q=19) arrêtés.
- Calcul c17inv (run 49178988828) annulé. Contrôles terminés avant l'arrêt, tous PASS :
  inv13_00 UNSAT (certifié), nst3_11_00 SAT (vérifié), nst3_11_01 UNSAT, nst3_17_00 UNSAT, nst3_17_01 UNSAT.
  Les 12 cas ouverts (0–11) n'ont pas abouti : aucun résultat sur c(17).
- Rappels horaires supprimés.

### 2026-12-14 — Vague 63 lancée (grilles + cas central)
- Notes externes lues (research/alteration, jusqu'à fc1a5e3 : grid_dispersion, cubic_gap, cubic_joint, conic_mixing, defect_support, defect_deletion, cusp_modes). Non relues indépendamment.
- Premier constat : la cible « les contraintes d'incidence forcent une proportion positive de grilles fermées » recoupe W5-medial (conjecture T). Les données de W5 (p=11..31) montrent des quasi-STS non cubiques qui ferment les grilles au taux aléatoire ~1/m. C'est un signal contre la cible, à vérifier.
- Vague 63 (wf_c8f8bb68-8d9) : 3 relectures adversariales de la chaîne externe, 5 pistes (grid_truth, cb_closure, collinear_energy, central_generic, qmodel_test), juge, 2 approfondissements.
- Les vagues 61 et 62 et le calcul c(17) restent en pause.

### 2026-12-14 — Ligne directe (continuation de la chaîne externe, supposée juste)
- Lemme 1 (prouvé, vérifié sur 5 ensembles stockés) : tout ensemble bloquant de PG(2,q) a au moins (q²−q)/2 triples colinéaires ; pour |S|≈2p, au moins (p−1)².
- Réduction : sous les énoncés externes, les deux verrous (grilles, cas central) se ramènent à un seul énoncé E_p(C) : « pas d'ensemble dispersé de taille ≥εp, ≤C points par droite, ≥εp² triples colinéaires ». E_p(4) ⇒ pas de (1..4)-ensemble pour p grand. E_q est faux à q=3^{2j+1}, comme il se doit.
- Note : notes/research/2026-12-14_wave63_direct/memo.md.

### 2026-12-14 — Vague 63 terminée et enregistrée
- Chaîne externe (fc1a5e3) : esquisse sérieuse, aucune erreur fatale. cubic_gap (1)–(4) démontré. defect_deletion faux pour la classe C (q = 8, D = 10). « La primalité est essentielle » est faux : une grande caractéristique suffit. Tout est propre au cap 4.
- La cible « grilles fermées » équivaut à NoCubic4 (le cas cubique de NO_4) ; ce n'est pas une étape intermédiaire. 4 barrières : Cayley–Bacharach, bornes d'incidence, cas central, étalonnage q = 3^r.
- Ma réduction à E_p est très probablement fausse : le recuit trouve des ensembles de cap 4, d'aspect dispersé, avec ≈ 0,17 p² triples jusqu'à p = 211. Note corrigée (§5). Le lemme 1 reste prouvé.
- Approfondissement NoCubic4 par projections : barrière (relativisation : S_A(3^r) satisfait toutes les entrées).
- TRIED_LOG +11, BARRIERS +4, OVERVIEW ligne 63 ; vagues 61 et 62 marquées en pause.

### 2026-12-14 — État de la chaîne externe lu, reprise préparée
- research/alteration avancée jusqu'à bf806bc (20 commits après fc1a5e3, non relus) : grilles (barrière abstraite, STS ≤ (p−1)/2 pour p ≡ 3 mod 4), cas central (bornes sur t₂, t₃, z₂), puis cartes affines riches et paires réciproques.
- Point d'arrêt : le blocage donne Ω(nk) paires réciproques (optimal sur tous les corps finis, contre-exemple binaire), la borne aux premiers est n²/L^D. Il manque une amplification propre aux premiers.
- Note de reprise : notes/research/2026-12-14_external_state/STATE.md (résumé des 20 commits, point d'arrêt, liens avec la vague 63, plan). Rien lancé : j'attends le feu vert.

### 2026-12-14 — Vague 64 lancée (reprise au point d'arrêt externe bf806bc)
- 3 relectures adversariales des notes externes après fc1a5e3 : frontière (rich_maps, reciprocal_axes, global_reciprocity, famille binaire), grilles (sts_sign, hexagon, pencil_capacity, grid_barrier, open_rows, five_dense, ratio_cycles), cas central (double_defects … strata).
- 1 attaque : amplification propre aux premiers des paires réciproques (calcul de R_k sur les ensembles stockés, statistique sans Frobenius, usage du lemme 1).
- Dossiers : notes/research/2026-12-14_wave64_*.

### 2026-12-14 — Vague 64 terminée et enregistrée
- Relecture des 20 notes externes après fc1a5e3 : aucune erreur fatale. Une lacune sérieuse : five_dense §1 (paramètres circulaires), dont dépendent five_dense §3 et ratio_cycles.
- Solide : sts_sign (STS colinéaire exact ≤ (p−1)/2 pour p ≡ 3 mod 4 ; utilise vraiment q = p ; les cosets de cubiques ne sont pas des contre-exemples) ; cas central sans théorème faux (836 ensembles testés) mais asymptotique et limité à cap 4, classe C, p ≡ 1 mod 3 ; lemme d'interpolation à multiplicités carrées = outil propre aux premiers.
- Frontière : rich_maps / reciprocal_axes corrects mais valables en grande caractéristique (pas la primalité). Famille binaire (1..10) vérifiée jusqu'à q = 2048.
- Attaque « amplification » : équivalente à NO_C ; la borne inférieure Ω(nk) n'utilise pas le blocage ; données aux premiers (p ≤ 103) au niveau aléatoire. Piste arrêtée.
- TRIED_LOG +8, BARRIERS +1, OVERVIEW ligne 64.

### 2026-12-14 — Vague 65 lancée (cas général)
- 3 pistes : (1) étendre le lemme d'interpolation à multiplicités carrées (seul outil vraiment propre aux premiers) à toute charge C et toute classe de p ; (2) NoCubic4 par le cube de Rédei, caractères cubiques, extension de sts_sign aux quasi-Steiner ; (3) stratégie générale en C par la structure des tangentes (S ↔ ensemble dual des tangentes).
- Dossiers : notes/research/2026-12-14_wave65_*.

### 2026-12-14 — dev fusionnée dans main
- À la demande : tout le travail de dev (vagues 59–64, journal, HANDOFF, compute/c17inv, note de reprise) est fusionné dans main (b5f734a), sans conflit ; README et article de main inchangés. Chemins temporaires et noms d'outils retirés de 4 notes avant la fusion. main et dev sont alignées.

### 2026-12-14 — Vague 65 terminée et enregistrée (cas général)
- Interpolation (seul outil propre aux premiers) : forme générale démontrée (théorème G), mais pour C ≥ 5 elle n'interdit que les tailles < 3p/2 ; pour C = 4 rien dans la fenêtre. Bootstrap bloqué par une identité exacte (lemme F). Une « borne dorée » 1,618p tentée est FAUSSE (triangle projectif).
- Tangentes : la méthode donne seulement c(p) ≥ 4 ; aucun gain en C.
- NoCubic4 : non démontré. Théorème partiel aux premiers pour la cubique à pointe : tout ensemble bloquant la contenant a ≥ 2p−2 points (atteint à p = 7, 11, 13) ; moitié basse de la fenêtre exclue pour cette famille.
- Note : un agent a installé python-flint (pip) dans l'environnement.
- Enregistré dans TRIED_LOG, BARRIERS, OVERVIEW.

## 2026-12-17 — capped minimum size (CP-SAT) finished
- `notes/research/2026-12-17_capped_min/`: least blocking-set sizes with loads 1..C, p = 7, 11, 13, C = 4..8 (240 s each). Cap 4 near 2p; from cap 5 sizes reach 3(p+1)/2, so "s >= 2p − c(C)" is not a useful constraint beyond cap 4. Data only, no certificate. PG(3,7) cap 5: UNKNOWN after 1800 s; cap 4 run ongoing.
- 2026-12-17: PG(3,7) cap 4 also UNKNOWN after 1800 s (CP-SAT). c3(7) stays in [4, 6]. Recorded in compute/c3_pg3/README.md.

## 2026-12-19 — chaîne externe plafond 4 : relecture, bornes, barrières, verrou trilinéaire (vague 66)
- Mémo `notes/research/2026-12-19_cap4_chain/memo.md`. Aucune contradiction ; le plafond 4 (p ≡ 1 mod 3) reste ouvert.
- Relecture : chaîne correcte sauf sélection §7 éq. (18) (fausse, hors chemin critique) et la comparaison du fichier d'état (fausse, ≈ 30 ordres de grandeur). Preuve de b ≥ 3/4 écrite.
- Bornes : classe centrale D ≥ 21p/8 (3 relectures), 8p/3 (esquisse, 1 relecture) ; classes non centrales 2,61p ; il faudrait D > 3p+1.
- Barrières : modèle aléatoire (J₆ entre les bornes), plafond LP d = 2,70 < 3, lemme 3 de G faux hors fenêtre, double blocage ≤ 3p−1, comptage points–coniques au 1er moment.
- |E| ≥ 0,27023p² sans Lewko (certificat rationnel exact, scripts/cert_z.py).
- Verrou : conjecture IT (norme boîte de χ(det)) ⇒ pas de classe centrale (esquisse) ; restreinte aux familles issues de S, IT est équivalente au théorème (circulaire). IT fausse sur F_{q²} (Baer). Réduction IT ⇐ (ENERGIE) avec un facteur p de marge.
- TRIED_LOG +9 (W66-*), BARRIERS +5.

## 2026-12-19 — correction du mémo cap4_chain §7
- La réduction IT ⇐ (ENERGIE) est fausse telle qu'énoncée (contre-exemple : droite riche + grille, R ≥ c√p) ; ENERGIE est plus forte qu'IT. Forme corrigée (ENERGIE*) ouverte. « Deux faisceaux de coniques partagent ≤ 4 membres » était faux : au plus 1.
- Ajout Prop. W (esquisse) : famille sur J droites ⇒ ‖χ(det)‖⁸ ≤ 28J²/p ; Baer casse à J = √N.

## 2026-12-19 — verrou trilinéaire, second passage (vague 67)
- Mémo `notes/research/2026-12-19_trilinear_lock_step2/memo.md`. Aucune contradiction.
- Borne W′ par support de droites (auto-audit 58 cas), réduction d'IT au régime étalé, étape A : cas non tordu exclu au-dessus de p^{4/7} (modulo Stevens–de Zeeuw), trou p^{4/7}..p^{1−δ}, cas tordu ouvert.
- Classes non centrales : D ≥ 2,618p (lemme Z, esquisse) ; barrière des jets à la constante 1/2.
- TRIED_LOG +4 (W67-*), BARRIERS +3.

## 2026-12-19 — classes non centrales : ZW sans hypothèse (vague 68)
- Mémo `notes/research/2026-12-19_noncentral_zw/memo.md`. Aucune contradiction.
- Jets du quotient Q dans toute direction (prouvé) + borne de type Teissier en caractéristique p ⇒ borne pondérée ZW sans hypothèse « sans facteur carré » (esquisse).
- Classes non centrales : D ≥ (8/3 − o(1))p (avant 2,618p), 2,6684p avec LEW1 ; seconde preuve par Riemann–Hurwitz sur la partie non cubique.
- Classe centrale : aucun effet (min 2,6675). Barrière : au-delà de 8/3 = problème ouvert des doubles ensembles bloquants (3p − O(1)).
- TRIED_LOG +3 (W68-*), BARRIERS +1.

## 2026-12-20 — une droite bleue à la fois (vague 69)
- Mémo `notes/research/2026-12-20_wave69_line_rigidity/memo.md`. Aucune contradiction, 8/3 inchangé sans condition.
- Prouvé : A⁻¹ ≡ Aᵀ + J (mod 3) pour p ≡ 1 mod 3 (la relaxation mod 3 équivaut au problème) ; centre exact s = 2p + 3 + i ⇒ D = 3p + 1 − i(i+1)/2, atteint à p = 7 ; jet de (A, B₁, C) aux points de base ⇒ l'étape de Teissier de ZW est atteinte ; direction singulière rationnelle δ* ; Δ = B₁² − 4AC localement carré ssi δ* est une direction bleue.
- Prouvé : identité de rigidité par droite bleue n·T′² + ρ = 0 sur l'ensemble des points doubles, 3ω ≤ p + k − 1 ; le budget de degrés s'équilibre exactement à d = 3 ; exceptions de type Pell–Abel (cosets, Dickson) ; seul τ = (p−1)/3 (résidus cubiques) a la bonne taille.
- Conditionnel : si le 2-tissu se scinde (Δ carré), d ≥ 17/6. Non décidé.
- Mur identifié : droites invariantes des 2-tissus en caractéristique p (Bonnet, Pereira) ; TRIED_LOG +7 (W69-*), BARRIERS +3.

## 2026-12-20 — classe centrale : arrangement fantôme exact à d = 3 (vague 70)
- Mémo `notes/research/2026-12-20_central_phantom/memo.md`. Aucune contradiction ; le centre n'est pas fermé.
- Arrangement exact (3 faisceaux cyclotomiques + 1 faisceau rouge, Ceva) : w ≡ 0 mod 3 hors de 3 droites, D/p → 3, b → 1, vérifié p = 13, 31, 61. Toute contrainte ne voyant que les défauts est satisfaite. Pendant global de l'exception τ = (p − 1)/3 de la vague 69.
- Relecture de (6) : l'estimation opposée n'est pas attendue au centre (heuristique). p = 7 : plafond 4 pour s = 12..20.
- La stabilité mod 3 « absolue » est déjà une impasse connue (vague 28). Cotes : centre ~2 %, plafond 4 < 1 %.
- TRIED_LOG +3 (W70-*), BARRIERS +1.
- Ajout (vague 70) : `HANDOFF.md` (état du verrou central, question précise, voies fermées, 3 pistes non testées) et `scripts/lp_phantom_laws.py` (lois extrémales du PL central à d = 3, 2,9, 2,8).

## 2026-12-20 — working notes et passation mises à jour
- `paper/paper.tex` (version du 20 décembre, PDF recompilé) : nouvelle section « Towards large primes (9–20 December 2026) » (hors version arXiv) : faits de calibration, classes restreintes, chaîne plafond 4 (vagues 63–70), barrières récurrentes ; ligne (Q1) corrigée (24/24 cas fermés) ; résumé complété.
- `HANDOFF.md` : état au 2026-12-20, section 3 bis (chaîne plafond 4, point de reprise du verrou central).
