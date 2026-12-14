# Erdős #1159 — research brief, v3 (2026-12-05, 11:10 Paris)

For: the `erdos-1159` repository (save as `notes/RESEARCH_BRIEF_2026-12-05.md`).
Scope: everything relevant found in a second, longer sweep (primary sources read where reachable, including the
Hungarian paper of Béres–Illés 1993, the plasma-ai/erdos research lead, the quantavane, Heinz1729 and 1337isnot1337
repositories, Green's problem list, Alon's note, Bruen–Fisher 1974, BBW 2003, Blokhuis ICM 2002, AGY 2025/26).
Labels: **[read]** = primary text read; **[reported]** = seen only as quoted by another source; **[repo has]** =
already cited in `paper/paper.tex` or `PRIOR_ART.md` (checked 2026-12-05); **[NEW]** = not in the repo yet.

Rules: no claim of novelty without re-checking PRIOR_ART.md the same day; nothing external; every reference added to
PRIOR_ART.md with today's date before use; sources are cited even when their name or method mentions AI.

---

## PART 0 — RESUME HERE (hand-off for the next session)

**Read in this order:** this Part 0 → Part II §G (ranked shortlist) → `results/q13_cap4_status.md` → paper section
"State of the work". Parts I and II are background; do not re-research what they list as checked.

### 0.1 Where the repo is (main = b5cdff2, 2026-12-05)
- Proven by exact certificates: c(PG(2,11)) = 4 with minimum cap-4 blocking set size 21; at q = 13 a cap-4 blocking
  set must have 24 ≤ s ≤ 34 (s ≤ 23 and s ≥ 35 excluded; conditional on Lemmas P and Δ where the files say so).
- q = 13, cap 4, cases (k = least load-line class, s = size), from `results/q13_cap4_status.md`:
  - **Closed:** 6-24 (Lemma T, TMAX = 3); 6-27 (t4 = 39 DRAT, 3,346/3,346; t4 = 40 exact search, 112/112);
    8-25 (two independent DRAT splits).
  - **In progress:** 9-28 at 3,936 / 4,620 Z-items UNSAT-VERIFIED; remaining list in
    `compute/q13_9_28_lx/todo_remaining.txt` (run 47441490578 had 12 jobs still running).
  - **Partly open:** 7-24 (t4 = 33 excluded; 35..40 open; `compute/l2T24` run 47465196321 queued with TMAX = 4 →
    rerun with TMAX = 3; `compute/c724_t40` calibration run 47438316447).
  - **Unreviewed:** 8-27 t4 = 39 "no set" by two tomography programs (`compute/t827_39`).
  - **Started, weak:** 8-26 cube-and-conquer 0/30 items (`results/q13_826_cnc/`).
  - **Prepared, not dispatched:** 10-31 (`compute/q13_10_31_lx`).
  - All other cases with 24 ≤ s ≤ 34: open.
- Abandoned routes (do not retry): 11-34 typed CNF triangle frame (0 verdicts in 48 items); 6-24 t4 = 36 split
  `c624_t36` (0/49 in 3,600 s); level-2 catalogue `l2cat` excluded no t4 on its own.

### 0.2 Next actions, in order
1. Collect run 47441490578; if items remain, dispatch the rest of `todo_remaining.txt`; when 4,620/4,620 are
   drat-trim `s VERIFIED`, write the 9-28 split soundness in ENCODING.md and mark 9-28 closed.
2. Rerun `l2T24` for 7-24 t4 = 35..40 with TMAX = 3 (Lemma T); read c724_t40 calibration.
3. Review 8-27 t4 = 39 (third program or proof of the reduction), then decide the other t4 of 8-27.
4. Dispatch 10-31 after a 2-chunk calibration (same pattern as 9-28).
5. Generalise Lemma T ("≤ 4 triple points on a 2-secant at s = 24") to s = 25..28; each extra bound tightens the
   level-2 certificates for the next cases.
6. In parallel (theory, no compute): L03 priority check for Lemma Δ; L18 proof write-up; add the new references
   of Part I §7 and Part II to PRIOR_ART.md with today's date.
7. Only after 1–5 stall: L04 automorphism ladder (extend `compute/X_orbsat` to every prime-order class of PGL(3,13)).

### 0.3 Rules that stay in force
- Commits under "Joaquim Manji-Jung" <228074480+joaquimmj@users.noreply.github.com>; no Co-Authored-By, no mention
  of tool attribution in commits; work on `dev`, merge to `main` per validated step; short imperative English messages.
- No force-push or history rewrite without Joaquim's explicit yes (pending: /tmp paths in commit 3243c50).
- Nothing sent outside (no issue/PR/comment on third-party repos, no arXiv, no email): drafts go in `drafts/`.
- Public material: affiliation "Paris" only, no university, no personal email, no mention of AI use.
- Nothing paid without his explicit OK (GitHub Actions minutes on a private repo can be billed: check before a big
  dispatch). A case is closed only with drat-trim `s VERIFIED` on every item plus a written split argument.
- Before announcing any result: same-day novelty check (Part II §F watch list: erdosproblemaday, grandchallenge
  #2430, teorth #618, plasma-ai, quantavane, Heinz1729, Hungarian group).
- Reviewers in the repo are programs/agents: say so; never imply human referees.

### 0.4 Prompt to paste into the next session
> Read `notes/RESEARCH_BRIEF_2026-12-05.md` Part 0, then `results/q13_cap4_status.md`. Do Part 0 §0.2 steps 1–5 in
> order, in parallel where independent; keep the rules of §0.3. After each closed item: update the status file and
> the paper's "State of the work", commit on `dev`. Report in French, ≤ 5 lines, with numbers. Stop and ask before
> any spend, any merge to `main`, any announcement, or any change to history.

---

## 0. Five things that change something for the repo (read first)

1. **Béres–Illés 1993 is open access and was read** [NEW, read]. Alkalmazott Matematikai Lapok 17 (1993) **397–411**
   (the article header says 397; the repo's bib entry gives 379–411 "as recorded in pw" — fix it). Full volume PDF:
   https://real-j.mtak.hu/456/1/ALKMAT_17.pdf (PDF pages 405–419). Contents (Hungarian; English abstract p. 411):
   ILP model + greedy delete/extend heuristic, all primes 7 ≤ q ≤ 89 and q = 8, 9, 16; Table 2–3 give their best caps
   and line-type vectors. **Priority consequences:** (a) they already had a **cap-4 blocking set in PG(2,8)** in 1993
   (Table 2: q = 8, max intersection a = 4, |B| = 18; text: "q = 8 … smallest known intersection number"), which
   predates quantavane's "new as far as we could find" claim for PG(2,8); (b) they had a **cap-5 set in PG(2,13) of
   30 points** (Table 3: D1..D5 = 70, 45, 30, 20, 18), predating Illés–Pisinger's 24-point set; (c) their Állítás 2.1
   proves cap 3 impossible for q ≥ 5 (as Bruen–Fisher Thm 6(iv)), and Állítás 2.2 gives the cap-4 size interval
   (same quadratic as below), credited to a 1992 communication of E. Boros. Their best caps: q=11→5, 13→5, 16→6,
   17,19,23→6, 29–47→7, 53–89→8. Their stated open question: does PG(2,p), p prime, have minimal blocking sets larger
   than ~ p log p?
2. **Lemma Δ prior art: plasma-ai/erdos already wrote the Rédei identity with multiplicities** [NEW, read].
   In `wiki/research/leads/projective_plane_bounded_blocking/_index.md` (created 2026-10-16/17, unreviewed, "author
   proofs by Plasma AI"): with a least-load line at infinity, ∏(T − b + ma) = (T^p − T)·G_m(T),
   G_m = ∏_c (T − c)^{x_{m,c} − 1}, deg G_m = |S'| − p, and at cap 4 the "near-cube" form G_m = U_m³ V_m. This is the
   G of Lemma Δ (i). Lemma Δ's squarefreeness step (ii) and discriminant count (iii)–(v) are not there, but the paper
   must cite plasma for the identity alongside Szőnyi–Weiner.
3. **Fixed characteristic is bounded; only large characteristic is open** [reported via Szőnyi 1992 survey p. 102,
   Blokhuis ICM 2002, plasma; Bruen–Fisher read]. Bruen–Fisher 1974 Thm 12: PG(2,3^s) has a blocking set with ≤ 4
   points per line (union of two cubic-type sets and a point, |S| = 2n) — so c(PG(2,3^s)) = 4 for s ≥ 2. Boros 1988:
   PG(2,p^r), p odd, blocking set of 2p^r points with ≤ p+1 per line. Illés–Szőnyi–Wettl 1991: PG(2,2^r) caps 5 (r even)
   / 6 (r odd). The repo paper mentions Bruen–Fisher but **not Boros or ISW** — add the sentence "bounded in every fixed
   characteristic; q = 13 is the smallest prime where c is undecided".
4. **Expert opinion leans negative for primes** [NEW, read]. Ben Green, 100 open problems, commentary to Problem 68:
   suspects no blocking set with O(1) points per line exists in PG(2,p) for large primes p, and conjectures that any
   A ⊂ F_p² meeting every line in O(1) points has all but o(p) points on a curve of bounded degree (which, via
   plasma's curve reduction, would give a negative answer). https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf
   This is the right framing for c(PG(2,13)) = 5 if that is the outcome.
5. **Order-9 non-Desarguesian planes are done** [read]: quantavane computed c = 4 for Hall, dual Hall, Hughes (Baer
   subplanes already give it). The non-Desarguesian track must move to orders 16, 25, 27 (§6, T2).

## 1. Status of #1159
- erdosproblems.com/1159: open, "cannot be resolved with a finite computation". Forum thread **[read via browser]**:
  one comment only (Zach Hunter, 1 Feb 2026, pointing to Green's list, Problem 68); posting suspended. Source tag
  [Va99, 4.70] ("Some of Paul's favorite problems", Budapest 1999 booklet).
- Formal statement: google-deepmind/formal-conjectures `ErdosProblems/1159.lean` (all finite planes).
- No entry for 1159/664 on Tao's AI-contributions wiki (checked 2026-12-05).
- #664 (partial designs) solved negatively by Alon; Er81 design version open.

## 2. Bounds known for all planes
- **Upper:** ESS83 k(n) < c log n, c > 2e (probabilistic) [reported, also in plasma library]; constructive
  k(n) < n − c'√n. **Heinz1729/erdos1159-shallow-blocking** [repo has]: Lean-verified universal bound
  |S ∩ ℓ| ≤ ⌈e ln q − ½ ln ln q + 64⌉ for every plane of order q ≥ 2 (manuscript states AI authorship). Its listed open
  targets: a universal **o(ln q)** bound — any sub-logarithmic universal bound would be genuine progress on #1159
  itself (§6, T4a).
- **Lower:** c(Π) ≥ 4 for every plane of order q ≥ 5 (Bruen–Fisher 1974 Thm 6(iv) [read]; Béres–Illés Állítás 2.1
  [read]; plasma L27). For cap 4 (any plane): with t_i lines of load i,
  s ∈ [(4q+5)/2 − √(24q+9)/2, (4q+5)/2 + √(24q+9)/2] and t₂ + t₃ = −½(s² − (4q+5)s + 4N) ≤ (24q+9)/8 (BI93 Állítás 2.2;
  plasma). At q = 13: 20 ≤ s ≤ 37, t₂ + t₃ ≤ 40 (repo's 24 ≤ s ≤ 34 is sharper).
- **Special families bounded:** fixed characteristic (§0.3); translation planes of bounded dimension over a kernel
  of bounded characteristic (1337isnot1337/solved-conjectures, `results/erdos-bounded-blocking-set`, review pending)
  [repo has].

## 3. Prime planes: constructions, computations, structure
- Abbott–Liu 1985 (Ars Combin. 20, 217–220) [reported in BI93, read there]: AL1: c > 2/log 2 in ESS for odd
  q = p^k with k odd; **AL2: for p prime, PG(2,p) has a blocking set with fewer than 2h(p)+3 points per line**, where
  h(p) = length of the longest block of consecutive quadratic non-residues mod p (Burgess: h(p) = O(p^{1/4+ε}); under
  GRH O(log² p)). Construction: unions of parabolas chosen by quadratic residues. BI93 Table 1 lists AL2 values
  (e.g. p = 13: B(11); 17: B(7); 29, 37: B(9)). [NEW in repo]
- Szőnyi 1992 (Combinatorica 12, 227–235) [abstract read]: minimal blocking sets containing k ≤ log₂ q /2 conics,
  size > q log₂ q /2 (q ≡ 1 mod 4), parabolas a_i with a_i − a_j non-squares (Paley independent sets); BI93: cap ~ 2k.
- Ughi 1988; Asgarli–Ghioca–Yip 2023–2026 (DCC 94 (2026) Paper 217; arXiv 2510.15332): bounded unions of bounded-degree
  curves never block for large q (odd); ≥ c₀ log q conics needed. [repo has AGY]
- Plasma-ai/erdos lead [read]: exact witnesses cap 4 (p = 5, 7, 11), **cap 5 (p = 23, 29), cap 6 (p = 31, 37, 67)**
  as unions of Singer-subgroup orbits; exhaustive *within Singer-orbit families*: PG(2,13) cap 4 none (M = 61),
  PG(2,37), PG(2,47) cap 5 none, PG(2,61), PG(2,67 with M=93) cap 6 none. Single-orbit scan p ≤ 2000: bounded caps
  only for (p,m) = (7,3),(13,3),(37,7),(67,21),(79,21),(83,19),(283,73). First-moment (independent-load) heuristic:
  largest order with a cap-C set ≈ 23 (C=5), 70 (C=6), 168 (C=7), 360 (C=8) — explicitly not a bound, contradicted by
  structured planes. **Singer-orbit reduction:** a union of residue classes K mod M (M | N) meets D + t in
  Σ_{r∈K} μ(r − t), μ(a) = #{d ∈ D : d ≡ a mod M}; reduces to covering Z/M by translates of one histogram.
- dvgyl 2026 [repo has]: Lean proof that blocking sets of PG(2,13) invariant under the fixed-point-free Singer subgroup
  meet some line in ≥ 5 points.
- Structure: Blokhuis 1994 (|B| ≥ 3(p+1)/2); Szőnyi 1997 (1 mod p for small minimal sets); Blokhuis–Brouwer 1986
  (min sizes 18 / 21 for q = 11 / 13); **BBW 2003** [read] classification of size 3(p+1)/2, p < 41, sporadic 21-point
  PG(2,13) set; method: enumerate f = x^p g + h (deg g, h ≤ (p+1)/2) splitting into linear factors, one per pencil
  pattern, recurrence + PGL(2,p) reduction (p = 37 in 4 days on a Pentium).
- Plasma identities [read]: pencil identity Σ_{ℓ∋P} x_ℓ = s + q·1_S(P); variance Σ(x_ℓ − μ)² = sq(1 − s/N); modular
  lemma (m ∤ q: lines with load ≢ 1 mod m cover S or its complement; m = 3 at q = 13: 2- and 3-secants cover S or its
  complement). Note: these follow from the per-point pencil equations already in the repo's LP, so they add no
  exclusion there; they may help as SAT side-constraints.
- Plasma negative route [read]: pencil count — in PG(2,q), q odd, a bounded-cap blocking set has ≥ q − O(√q) points
  off any bounded union of lines and conics (claimed for any fixed-degree curve in large prime planes via tame
  monodromy + Entin's Chebotarev); negative answer would follow from a **positive-proportion extraction premise**
  (a fixed fraction of every cap-C set of ≥ (1−ε)p points lies on a curve of degree D(C)). Unproved; for arcs it
  follows from Voloch. Green's Problem-68 conjecture is a stronger form.

## 4. Arcs (cap-4 blocking set = (s,4)-arc with no external line)
- m₄(2,13) ∈ {38, 39} (Daskalov–Wassermann table 38–40; (40,4) excluded by Daskalov–Jiménez Contreras, J. Geom. 80
  (2004); a (39,4)-arc would be rigid, Braun arXiv 2106.05908). Weaker than the repo's s ≤ 34; useful as seeds and for
  the ILP-with-prescribed-automorphisms method (Braun arXiv 1808.02702). Ball's table:
  https://web.mat.upc.edu/simeon.michael.ball/codebounds.html
- Bruen–Fisher Thm 1 [read]: dual of the secants of a complete k-arc (k < n+2) is a blocking set of C(k,2) points with
  at most k−1 per line — another seed family (small complete arcs).

## 5. Methods and data
- Certified SAT: Bright–Cheung–Stevens–Kotsireas–Ganesh (Lam's problem): cube-and-conquer + CAS symmetry breaking,
  isomorph-free generation, DRAT (≈ 300 GB–1 TB); an earlier independent check missed cases → the case split needs a
  proof (the repo already does this). arXiv 2012.04715.
- **Moorhouse's list of all known planes of order < 34** [read]: https://www.ericmoorhouse.org/pub/planes/ — 4 planes
  of order 9, 22 of order 16 (13 up to duality), 193 of order 25, 13 of order 27; incidence files + automorphism groups.
- ILP/heuristics history: Béres–Illés 1993 (CPLEX failed already at q = 7–17 in 1993), Illés–Pisinger 2001 (simulated
  annealing, up to 360,000 boolean variables; abstract read: "indicates that the current theoretical results may be
  improved"; cites Moorhouse private communication 1996 and Burgess).

## 6. Research tracks (updated)

**T1 — close c(PG(2,13)) (current).**
- BBW-style exact pencil enumeration (Lemma P setting g = X^p a + b, deg a, b ≤ e = s−p−1): for s ≤ 26 enumerate all
  splitting g with multiplicities ≤ 3 per point type, up to PGL(2,13); impossible types become exact filters for the
  level-2 catalogue (6-25, 7-24, 7-25 …). Same on the Rédei side (G_m with prescribed multiplicities per slope).
- Use the near-cube form at cap 4: x − 1 ∈ {0,3} except on ≤ 40 lines, so G_m = U_m³ V_m with Σ deg V_m ≤ (24q+9)/4 ≈ 80
  (plasma). Try to turn "U³V splitting with small V" into an exclusion for s ≥ 27 where Lemma Δ stops.
- Seeds for constructive search: BI93 30-point cap-5 set (coordinates not printed — line-type vector only), IP 24-point
  set, BBW 21-point sporadic set, Daskalov–Wassermann (38,4)-arc, Bruen–Fisher duals of small complete arcs.
- Expected answer: every heuristic and every search so far (plasma first-moment, Singer exhaustive M = 61, dvgyl,
  BI93, IP, pw, gacha, repo symmetric searches) points to c(PG(2,13)) = 5. Plan the paper around "first prime plane
  with c = 5", consistent with Green's expectation.

**T2 — non-Desarguesian planes of order 16, 25, 27 (cheap, likely new data).** Order 9 is done (quantavane: all 4).
Compute c(Π) for the 22 known planes of order 16 and, if cheap, the 13 of order 27 and a sample of the 193 of order
25 (Moorhouse files). Cap 4 vs 5 by SAT + symmetry, certificates as in the repo. A plane of order 16 with c = 5 would
be the first non-Desarguesian plane where c exceeds the Desarguesian value; all c = 4 would also be a clean table.
Check first: quantavane (only PG(2,16)), tp1337 (translation planes, bounds not exact values), Moorhouse pages.

**T3 — growth along primes.** Upper bounds: improve BI93's greedy table (caps 6–8 for p ≤ 89) with Singer-orbit unions
and SAT, p ≤ 100 (plasma already: 23, 29 → 5; 31, 37, 67 → 6). Exact values only where certifiable (13, 17, 19).
A monotone-looking table (4,4,5,5,5,6,…) is evidence for the negative answer, not a proof.

**T4 — theory (long shots, but these touch #1159 itself).**
- (a) Universal **o(log q)** bound (open per Heinz1729): e.g. nibble/absorption with a cap-preserving completion
  invariant. Plasma proves specific bounded-deletion repair rules fail (maximal-arc obstruction); selective absorbers
  are not excluded.
- (b) Negative direction for primes: prove the extraction premise for cap 4 only (near-cube structure), giving
  c(PG(2,p)) ≥ 5 for all large p — itself a publishable theorem.
- (c) AL2 + quadratic non-residue runs: explore modified parabola unions with caps controlled by other character
  patterns; Szőnyi/AGY lower bounds say pure curve unions cannot reach O(1).
- (d) Design version: experiments on Alon's Conjecture 3.2 (random half of PG(2,p), p ≤ 31, ILP for the minimum
  blocking set of the restricted lines; container results of Balogh–Samotij and Balogh–Solymosi are the related
  theory). Note: a negative design answer does not settle #1159.

## 7. Corrections and additions for `paper/paper.tex` and `PRIOR_ART.md`
- BI93: pages 397–411; now read; credit it for cap 4 at q = 8 (1993), cap 5 at q = 13 (30 points, 1993), the cap-4
  size interval (with Boros, communication 1992), and the ILP formulation.
- Add Boros 1988, Illés–Szőnyi–Wettl 1991, Abbott–Liu 1985 (AL1, AL2), Szőnyi 1992 (Combinatorica; Ratio Math.
  survey), Ughi 1988, BBW 2003 (method + sporadic set), Blokhuis–Brouwer 1986, Green Problem 68, Alon note + Conj. 3.2,
  Moorhouse database, Bright et al. (SAT certification), plasma lead (Rédei/near-cube identity, Singer table, curve
  reduction) with its date and "unreviewed" status.
- Lemma Δ: cite Szőnyi–Weiner **and** plasma for the G_m identity; keep step (ii) + discriminant count as the
  contribution only after a human expert confirms neither is in the literature.
- "Reviewed by three independent reviewers" must say how (independent programs/agents), not imply human referees.

## 8. Reading list (status)
| Source | Where | Status |
|---|---|---|
| Béres–Illés 1993 | real-j.mtak.hu/456 (PDF p. 405–419) | read (Hungarian) |
| Bruen–Fisher 1974 | msp.org/pjm/1974/53-1/pjm-v53-n1-p06-p.pdf | read |
| BBW 2003 | emis.univie.ac.at/journals/AG/3-5/2003_245.pdf | read |
| Blokhuis ICM 2002 | arXiv math/0304463 | read (relevant section) |
| Alon, blocking partial designs | web.math.princeton.edu/~nalon/PDFS/remark191.pdf | read |
| AGY 2025/26 | arXiv 2510.15332 | read (intro, theorems) |
| Plasma lead + identities | github.com/plasma-ai/erdos wiki/research/leads/projective_plane_bounded_blocking | read |
| Quantavane 1159 | github.com/arhancanli/quantavane-erdos-results/tree/main/1159 | read |
| Heinz1729 universal bound | github.com/Heinz1729/erdos1159-shallow-blocking | README read |
| 1337isnot1337 translation planes | github.com/1337isnot1337/solved-conjectures | README read |
| Green, 100 open problems, #68 | people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf | read (#68) |
| Illés–Pisinger 2001 | doi 10.1023/A:1026517829321 | abstract + refs only (paywall) |
| Szőnyi 1992 Combinatorica | doi 10.1007/BF01204725 | abstract only |
| Boros 1988; ISW 1991; Abbott–Liu 1985; Ughi 1988; ESS83 | print journals | not read (statements via BI93/plasma/Szőnyi survey) |
| Szőnyi 1992 Ratio Math. survey | — | not read (plasma read p. 102) |
| Silverman–Stein 1992, IJCGA 2 (O(n³) blocking-set algorithm) | World Scientific | not read |

---

# PART II — Leads catalogue (v3 sweep, 2026-12-05, second session)

Format: **Lnn. Lead** — source → what to try in the repo → expected payoff. Marks: *(not read in full)* = only an
abstract/snippet was seen; *(summary)* = theorem statements came from an automatic summary of the full text, so check
any exact number in the paper before reuse; *(idea)* = our own idea, no source, needs a novelty check first. DOIs in
links were resolved against Crossref on 2026-12-05.

## A. Closing c(PG(2,13)) — exact tools for the current hand-off

- **L01. Ghidelli's rich/poor directions (checked 2026-12-05: no gain).** Ghidelli, "On rich and poor directions
  determined by a subset of a finite plane" (arXiv 1903.03881, abstract read): either U lies in ⌈#U/p⌉ lines or U has
  many U-special directions (a line is rich if it has ≥ #U/p + 1 points, poor if ≤ #U/p − 1). The bound quoted by
  Adriaensen–Szőnyi–Weiner is ≥ ⌈(p+n+2−r)/(n+1)⌉ special directions for #U = np − r. For U = S \ ℓ∞ with
  #U ≈ 2p − r, r > 0, a direction is special as soon as one of its lines has ≥ 3 points; a cap-4 set has ≈ p²/3
  4-secants, so almost every direction is special and the inequality is satisfied trivially. Record as a dead end.
  (Kiss–Somlai [2024](https://doi.org/10.1007/s10623-024-01404-y), arXiv 2609.21779, 2609.40023 *(not read in full)*
  stay relevant only for sets of size divisible by p.)
- **L02. "Uncertainty in finite planes" lemma (weak).** arXiv 1808.07424, Lemma 4 *(not read in full)*: a set
  P ⊂ F_p² with (3p+7)/2 ≤ |P| ≤ 2p+7 not in two lines has a direction with all lines ≤ (p+5)/2 points and one ≥ 3.
  At cap 4 this is implied by the cap itself. Dead end.
- **L03. Multisets with few special directions.** Adriaensen–Szőnyi–Weiner arXiv 2411.19201 *(not read in full)*:
  extends direction theory to multisets in AG(2,q) and classifies codewords up to weight 5p − 36. → The weighted
  Rédei product in Lemma Δ is a multiset statement; check whether their "mod-equidistributed" framework already
  contains the squarefreeness step (ii). This is a **priority check for the novelty of Lemma Δ**, not a new tool.
- **L04. Prescribed-automorphism ILP over all subgroups.** Braun–Kohnert–Wassermann
  [2005](https://doi.org/10.2140/iig.2005.1.133) *(not read in full)*; Braun arXiv 1808.02702, 2106.05908
  *(not read in full)*: the latter *excluded* putative (39,4)-arcs in PG(2,13) "by systematically excluding possible
  automorphisms". → Same ladder for cap-4 blocking sets: for every conjugacy class of elements of prime order in
  PGL(3,13) (orders 2, 3, 7, 13, 61; check the full list with GAP), solve the orbit SAT. "Every cap-4 blocking set of
  PG(2,13) has trivial stabiliser" is a clean side result and removes symmetry from the remaining search.
  The repo already has `compute/X_orbsat` and `results/q13_symmetric/`: start from those and extend to all classes.
- **L05. Delsarte / MacWilliams test (run 2026-12-05: no gain).** A cap-C blocking set of size s is a projective
  [s,3]_q code with nonzero weights in [s−C, s−1]; MacWilliams gives the dual distribution B_j, which must be ≥ 0 with
  B_1 = B_2 = 0. Exact test (Fractions, all j ≤ s) on every integer line-type vector (t1..t4) satisfying the three
  counting identities: **q = 13, s = 20..37: every vector passes; q = 11, s = 17..32: every vector passes**, although
  the true minimum at q = 11 is 21. So dual positivity adds nothing beyond the two moments here. Script in Appendix A.
  Record as a negative result (one sentence in the paper's "methods that do not help").
- **L06. Semidefinite (Schrijver/Lasserre) bounds.** Bachoc–Passuello–Vallentin, SDP bounds for projective codes,
  arXiv 1205.6406 *(not read in full)*. Since L05 gave nothing, an SDP on weight data alone is unlikely to help; only
  an SDP on point-triples (level 3) could add information. Low priority.
- **L07. Complement as a multiple blocking set (checked, weak).** S cap 4 ⇒ complement is a 10-fold blocking set of
  PG(2,13) with no line. Ball's bound (t-fold, no line: ≥ tq + √(tq) + 1, quoted in arXiv 2512.24689) gives only
  s ≤ 54; Blokhuis' prime-plane bound needs t < p/2. Minimal multiple blocking set upper bounds
  ([Bishnoi–Mattheus–Schillewaert 2018](https://doi.org/10.37236/7810), expander mixing lemma) *(not read in full)*
  go the wrong way. → Record as "checked, no gain".
- **L08. Secant-distribution theory (checked, weak).** Nagy–Weiner arXiv 2610.28541 *(summary)*: the four moment
  identities and a Cauchy–Schwarz bound on non-dominant lines; Cor. 5.5 (p ≥ 19). For s ≈ 2p a cap-4 set has t₄ ≈ p²/3,
  far above their thresholds, so no contradiction follows. → Cite as context only.
- **L09. Two-colouring stability (context).** Blokhuis–Markó–Szőnyi–Weiner arXiv 2610.41357 *(summary)*: colourings
  with ≤ max{3p+1, 4p−22} unbalanced lines in PG(2,p), p ≥ 19, include the Kiss–Somlai set. Same group, same
  polynomial toolbox; they are the natural expert readers for Lemma Δ.
- **L10. Mod-3 modular lemma as SAT side constraints.** Plasma's modular lemma (lines with load ≢ 1 mod 3 cover S or
  its complement at q = 13) → add as redundant clauses / symmetry-safe lemmas to speed the 9-28 cube.

## B. Other planes and small orders (new data that nobody has)

- **L11. Moorhouse planes of order 16, 25, 27** (T2 of Part I). Payoff: first c-values for non-Desarguesian,
  non-order-9 planes.
- **L12. Maximal arcs → bounded-cap sets** *(idea)*. In a plane of order q with a maximal (qn−q+n, n)-arc K (exists
  for q even; [Ball–Blokhuis–Mazzocca 1997](https://doi.org/10.1007/BF01196129): none in PG(2,q), q odd), the external
  lines of K form a dual maximal arc, so each point off K lies on 0 or q/n of them. A set B of points meeting every
  external line about once gives a blocking set K ∪ B with cap n + O(1). This is close to the Illés–Szőnyi–Wettl even-q
  construction (check). → Try in the order-16 planes with degree-4 maximal arcs (arXiv 2403.03189 *(not read in
  full)* studies 2-(52,4,1) designs embedded as maximal arcs there).
- **L13. Bruen–Fisher Thm 1 seeds.** Dual of the secants of a small complete k-arc: C(k,2) points, ≤ k−1 per line
  ([Bruen–Fisher 1974](https://doi.org/10.2140/pjm.1974.53.73)). Smallest complete arcs: PG(2,13) has one of size 15
  (Marcugini–Milani–Pambianco, arXiv 1005.3412 *(not read in full)*) → cap ≤ 14 only, so seeds for local search, not
  a construction.

## C. Towards a positive answer (upper bounds below log)

- **L14. The right hypergraph picture.** In the dual, points are pencils, and any two pencils share a line: the
  family is *intersecting*. So matchings, nibble and conflict-free-matching theorems
  ([Glock–Joos–Kim–Kühn–Lichev 2023](https://doi.org/10.1137/1.9781611977554.ch115)) do not apply directly (a matching
  has one edge). The live literature is the Erdős–Lovász cover-number line: Kahn
  [1992, random lines in a projective plane](https://doi.org/10.1007/BF01305234) and
  [1994, n(r) = O(r)](https://doi.org/10.1090/S0894-0347-1994-1224593-5) *(not read in full)*; Barát arXiv 2011.04444;
  Bucić–Jain–Sivashankar arXiv 2503.14918; arXiv 2606.24878 (2026, part formalised in Lean) *(all not read in full)*.
  → Read Kahn 1994: he beats the random log factor with a structured-then-random construction inside projective
  planes. The same "structure + randomness" scheme is the obvious template for an o(log q) cap.
- **L15. Rounding view** *(idea)*. x_P = 1/(q+1) for all P is a fractional solution with every line load exactly 1.
  #1159 asks whether it rounds to {0,1} with loads in [1, C]. Independent rounding gives max load ~ log q/log log q
  but leaves empty lines; ESS fixes this at cost c log q. → Try dependent rounding (pipage/swap rounding, Srinivasan
  style) that preserves pencil sums, or Lovett–Meka partial colouring with many tight constraints; Spencer's
  projective-plane discrepancy ([1985](https://doi.org/10.1090/S0002-9947-1985-0784009-0)) is the nearest proven
  rounding statement. Honest prior: discrepancy methods control ±√q errors, far too coarse; worth one afternoon only.
- **L16. AGY Question 5.4 (concrete, publishable).** [Asgarli–Ghioca–Yip 2026](https://doi.org/10.1007/s10623-026-01958-z)
  *(summary)*: curves y z^{d−1} = x^d − α z^d, about 2 log q / log(d/(d−1)) of them block; Theorem 1.4 gives c_d log q
  curves of degree d always suffice; they ask for the sharp constant, and the case gcd(d, q−1) = 1 is open. → A
  sharp answer is a self-contained paper and the repo already has the machinery (Weil bounds, exact checks).
- **L17. Abbott–Liu AL2 ceiling.** Cap < 2h(p)+3 with h(p) the longest run of non-residues. Unconditionally
  h(p) ≤ p^{1/4+o(1)} ([Burgess 1957](https://doi.org/10.1112/S0025579300001157)); h(p) ≥ c log p log log log p
  infinitely often (Graham–Ringrose, quoted in arXiv 1311.7016 *(not read in full)*). So AL2 can never give a constant.
  Record as a known dead end.

## D. Towards a negative answer (c → ∞ along primes)

- **L18. "No definable solution" theorem** *(idea; strongest new lead)*. Chatzidakis–van den Dries–Macintyre
  (Crelle 427, 1992) *(not read in full)*: for a first-order formula φ in the language of rings, each fibre has size
  ≤ A or ≥ c·q. So a definable blocking set with bounded cap has all line sections finite, hence dimension ≤ 1, hence
  lies in a curve of bounded degree. Then AGY Theorem 1.3 (unions of curves of degree 2..d are not blocking for large
  q in characteristic > d), plus the observation that line components carry ≤ C points each, gives: *for every φ there
  is q₀ such that no instance over F_q, char > q₀, is a bounded-cap blocking set; in fact every definable blocking set
  has a line with ≥ c_φ q points.* This covers quadratic-residue constructions, Paley-type sets and every
  bounded-complexity algebraic idea in one statement, generalising AGY and plasma's curve reduction. Kowalski's
  exponential sums over definable sets (arXiv math/0504316 *(not read in full)*) give the quantitative version.
  → Write the proof carefully (the dimension-1 step and line components need care), then check novelty with an expert.
- **L19. Plasma extraction premise, cap 4 only.** Prove that a cap-4 set of ≥ (1−ε)p points has a positive
  proportion on a bounded-degree curve, using the near-cube form G_m = U_m³ V_m. → c(PG(2,p)) ≥ 5 for large p.
- **L20. New incidence bounds over F_p.** "A Szemerédi–Trotter theorem in arbitrary fields", arXiv 2609.27023 (2026)
  *(not read in full)*, with prime-field projection/Furstenberg corollaries. → Test whether its Cor. 12 (lines each
  meeting X in many points) constrains the 1-secant structure of a bounded-cap blocking set; likely weak for |S| ≈ 2p.
- **L21. Green's conjecture.** Problem 68 (read in Part I). → Any partial result (e.g. for sets of size ≤ 3p) feeds L19.

## E. Polynomial-method tools to import

- **L22. Nowhere-zero / Alon–Jaeger–Tarsi.** A blocking set is a code with no full-weight word, the setting of
  [Alon–Tarsi 1989](https://doi.org/10.1007/BF02125351) *(not read in full)*; Nagy–Pach settle AJT via group-ring
  identities (JEMS 2025, arXiv 2107.03956) *(not read in full)*; arXiv 2608.23647 (2026) treats several maps at once
  and cites Blokhuis 1994 and Bruen 1971 *(not read in full)*. → Read 2608.23647 first: it may already contain a
  bounded-multiplicity blocking statement.
- **L23. Maximal-arc polynomial method.** Ball–Blokhuis–Mazzocca (above) and Ball–Blokhuis "easier proof" (Proc. AMS
  1998) *(not read in full)*: the product ∏(1 − bx) over the arc in GF(q²) with symmetric-function vanishing. Our S is
  an (s, C)-arc with no external line, so the same generating function applies with loads 1..C instead of 0/n. → Try
  to adapt; it is the only known method that kills an arc family in odd characteristic outright.
- **L24. Stability of k mod p multisets.** Szőnyi–Weiner arXiv 1901.09649 *(not read in full)*: their polynomial
  g(X,Y) = Σ (X + a_v Y − b_v)^{q−1} + … is the right object for "almost all lines have load in a small set".
- **L25. Blocking-set lower bounds in prime planes.** [Blokhuis 1994](https://doi.org/10.1007/BF01305953),
  [Bruen 1971](https://doi.org/10.1137/0121041): the size floor 3(p+1)/2 is what Lemma P works against.

## F. Watch list (priority and duplication risk)

- **L26.** erdosproblemaday.com/report/1159 (wave of 2026-07-29) independently reaches c ≥ 4, c(PG(2,3^r)) = 4, and
  has c(PG(2,11)) ≤ 5 with q = 11 open on their side; no mention of plasma, quantavane, Heinz or Abbott–Liu.
- **L27.** grandchallenge/MATH-PROGRAMME issue #2430 (Oct 2026): a research-design task on #1159.
- **L28.** teorth/erdosproblems issue #618 reappears in search ("Universal C ≥ 3 … PG(2,2..4) witnesses"); the page
  failed to load on 2026-12-05. Re-check before any announcement.
- **L29.** google-deepmind/formal-conjectures issue #1986 (statement, Feb 2026).
- **L30.** Hungarian group (Szőnyi, Weiner, Nagy, Kiss, Somlai, Markó): three arXiv papers in Sep–Oct 2026 on
  directions and secant distributions. They are the most likely people to prove Lemma-Δ-type statements next.

- **L31. Nowhere-zero for several maps (checked, no direct use).** Jafari, arXiv 2608.23647 (2026, abstract and
  theorem list read): simultaneous nowhere-zero vectors when q = p^k, k ≥ r; Thm 5.2 expresses an extremal quantity in
  rank 3 through τ(q), the least size of a line-free blocking set. Nothing on bounded intersections. Cite only if the
  paper discusses τ(q).
- **L32. Novelty search for L18** (2026-12-05): web search for definable / pseudofinite-field statements about
  blocking sets found nothing. Not a proof of absence: ask a model theorist before claiming.

## G. Ranked shortlist (what to do this week)

1. Finish the running q = 13 work (Part 0 below): 9-28 remaining items, 7-24 t4 = 35..40, 8-26, 10-31.
2. L04 automorphism ladder at q = 13 (days; publishable side result; extends `compute/X_orbsat`).
3. L18 definable-sets theorem (proof write-up; strongest theory lead, novelty unchecked).
4. L03 priority check for Lemma Δ (half a day of reading).
5. L16 AGY Question 5.4 (self-contained paper).
6. L11/L12 order-16 planes (new data).
Dropped after checking: L01, L02, L05, L07, L08.

## Appendix A — Delsarte test script (put in `results/counting/delsarte_check.py`)

```python
from fractions import Fraction as F
from math import comb
def kraw(j, i, n, q):
    return sum((-1)**h * (q-1)**(j-h) * comb(i, h) * comb(n-i, j-h) for h in range(j+1))
def vectors(q, s):
    N = q*q + q + 1
    for t4 in range(N+1):
        a, b, c = N - t4, s*(q+1) - 4*t4, s*(s-1) - 12*t4
        if (c - 2*(b-a)) % 2: continue
        t3 = (c - 2*(b-a)) // 2; t2 = (b-a) - 2*t3; t1 = a - t2 - t3
        if min(t1, t2, t3) >= 0: yield (t1, t2, t3, t4)
def passes(q, s, t):
    A = {0: 1}
    for i, v in enumerate(t, 1):
        if v: A[s-i] = A.get(s-i, 0) + (q-1)*v
    for j in range(1, s+1):
        B = F(sum(a*kraw(j, w, s, q) for w, a in A.items()), q**3)
        if B < 0 or (j <= 2 and B != 0): return False
    return True
for q in (11, 13):
    for s in range(1, 4*q):
        vs = list(vectors(q, s))
        if vs: print(q, s, len(vs), sum(passes(q, s, t) for t in vs))
```
Output on 2026-12-05: every row has equal counts (all vectors pass) for q = 11 (s = 17..32) and q = 13 (s = 20..37).
