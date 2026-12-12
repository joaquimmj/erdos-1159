# Adversarial review of W30-lit-typeset (memo.md, scripts/, out/)

Date: 2026-12-12. Scope: every claim in memo.md §0–§7. I re-derived the arithmetic, re-ran Lemma U with
independent code (own GF(p^r) arithmetic, own flag parametrisation, characters from the dot-product pairing on
F_p^r coordinates instead of the trace form), and re-read the primary sources that are reachable: the arXiv TeX
source of Nie 2609.07736 and Héger–Nagy 2409.14213, the arXiv abstracts of Lewko 2609.27023 and AGY 2301.06019, and
erdosproblems.com #664 and #1159. Cross-checked against BARRIERS_INDEX.md, TRIED_LOG.md, PRIOR_ART.md and the wave-1
E02 memo. Compute: under a CPU-minute, one core, nice 19. Review scratch was not added to the repo.

## Verdict summary

| # | Claim | Verdict |
|---|---|---|
| 0 | No proof, conditional or not, of c(PG(2,p)) → ∞ in the sources read | HOLDS (as a reading record; correctly labelled heuristic as a statement about the whole literature) |
| 1a | Nie: random half R contains no blocking k-arc of PG(2,q) | HOLDS in substance, MISSTATED quantifier (see E1) |
| 1b | Nie §4 says Alon's PRC-V Conj. 4.7 (size form) is open | HOLDS (verified verbatim: "This conjecture remains open.") |
| 1c | BARRIERS_INDEX row "Alon Conj. 3.2 … solved by Nie" overstates | HOLDS, and the hedge can be removed (see E2) |
| 1d | erdosproblems #664 is out of date | HOLDS (page last edited 27 Jan 2026; still says "[Er81] remains open"; Nie is Sept 2026) |
| 2 | Héger–Nagy: #1159 is an f*-avoiding instance with q+1−C forbidden values; Nullstellensatz with A_i = {0,1} needs C ≥ q | HOLDS (source checked; degree N(q+1−C) vs Σ(|A_i|−1) = N). Scope: kills this method only |
| 3 | Disjoint blocking sets: < 2(p+1)/3 in PG(2,p) vs Q²−Q+1 Baer classes in PG(2,Q²); not a NO lever | HOLDS as arithmetic; "clean prime/square separation" OVERSTATED (see E3) |
| 4 | Lewko's F_p bound is upper-direction and weaker than the second moment until k ≈ 30|S|/p | HOLDS for p ≥ 10⁴ only; at p = 101, 1009 the crossover is far later (see E4). Direction point duplicates BARRIERS_INDEX row 29 |
| 5 | Lemma U (Tao/Chebotarev on pencil projections) holds at primes, fails for Baer/Hermitian at q = 9, also for random q = 9 sets, holds for the q = 27 two-graph set | Lemma U HOLDS (theorem). All data REPRODUCED independently. Label "refuted" is wrong for a true lemma (see E5) |
| 6 | Kahn / few-intersection / semiarc / non-Desarguesian: no bearing | HOLDS as a reading of abstracts/greps; correctly marked [abs] |
| — | Facts W, Z, minimality bound s ≤ 1+q(C−1), type-(m,m+1) exclusion | HOLDS (re-derived) |

## Details

### Nie 2609.07736 (TeX source re-read)
- Nie's definition: X is a k-arc if |X∩L| < k for every line (strict). The memo never says which convention it uses.
- The proof fixes k = ⌈log q/(40 log log q)⌉ and shows P(some k-arc in R is a transversal) ≤ exp(−q/(100k)). The
  final sentence of Nie's proof says "where k ≥ log n/(100 log log n)": that is a remark about the size of this one
  k, not a quantifier. Read as "for all k ≥ …" the memo's sentence is false, since at k = q+2 the whole of R is a
  transversal k-arc. The equivalent correct form is the one in PRIOR_ART.md: every transversal meets some block in
  ≥ log n/(100 log log n) points.
- Container constants (exp(10¹²k¹¹(log q)²q^{1−1/k}), |C| ≤ 2kq, exp(−q/(50k))) match the source.
- "Key lemma" is loose: it is the conclusion of the proof of Thm 1.2. The container lemma is Lemma "k-arc-HCL".
- Conj. 4.7 of Alon's PRC-V is quoted by Nie as: whp |B|/q ≥ f(q) → ∞ for every transversal B of R, maybe
  f = Ω(log q), and "This conjecture remains open." Verified.

### Alon Conj. 3.2 bookkeeping
- The wave-1 E02 memo (which PRIOR_ART says was written with remark191 read) states Conj. 3.2 as
  "τ(R_{1/2})/q → ∞ whp", i.e. the size form. So the memo's hedge "If remark191's Conj. 3.2 is the size form" is
  answered by the repo itself. Whether remark191 Conj. 3.2 and PRC-V Conj. 4.7 are literally the same text is
  unverified, but both are size statements, and Nie proves only the cap form.
- The overstatement is not only in BARRIERS_INDEX.md line 21. TRIED_LOG.md also says it: line 106 ("conjecture later
  solved by Nie") and line 1013 ("Later: solved by Nie"). W13-rigid (line 1381) and PRIOR_ART.md say "cap form"
  correctly.

### Héger–Nagy 2409.14213 (TeX source re-read)
- Their existence theorem, permanent/Hall argument, modular version, the q²+q+2 construction and the M(q) problem
  (Problem "fstaravoiding") are as the memo says.
- Degree count re-derived: ∏_ℓ ∏_{a∈f*(ℓ)}(Σ_{P∈ℓ}x_P − a) has degree N(q+1−C). The Non-vanishing lemma with
  |A_i| = 2 needs a monomial with every exponent ≤ 1, so total degree ≤ N, so q+1−C ≤ 1.
- Precision: #1159 at cap C is the statement "this particular f* is avoidable". A bound M(q) ≥ q+1−C would give the
  YES side; the construction shows M(q) ≤ q−1. So the M(q) problem sits on the YES side. The memo's "no bearing on
  either side" is fine.
- The wall matches BARRIERS_INDEX row 42 (Alon permanent lemma, wave 28). The memo cites this correctly.

### Disjoint blocking sets
- Arithmetic checked: with ≥ 2 disjoint blocking sets, none contains a line, so each has ≥ 3(p+1)/2 points
  (Blokhuis, p odd). Hence k ≤ 2(p²+p+1)/(3(p+1)) < 2(p+1)/3. Also Q⁴+Q²+1 = (Q²+Q+1)(Q²−Q+1). OK.
- But the "separation" is only the ratio of the smallest nontrivial blocking set sizes (3(p+1)/2 vs q+√q+1). It holds
  with no cap condition at all, and BMPS06 (via AGY) gives (1/3 − o(1))q disjoint blocking sets in every PG(2,q). So
  prime planes have between about q/3 and 2q/3 classes, against q − √q + 1 for squares. That is a factor-of-order-1
  size effect, not a statement about caps. The memo's own conclusion ("not a NO lever") is right. The adjective
  "clean" and the phrase "separates prime from square orders" in §0 item 3 and the TRIED_LOG draft (3) oversell it.

### Lewko vs second moment
- The Lewko abstract (re-read) gives 3(mn)^{2/3} + m + n + 2mn/p, with coefficient 1 over F_p. Matches.
- I re-derived the two bounds in lewko_vs_moment.py: the incidence count k·n ≤ I, and the exact affine moments
  Σx = m(p+1), Σx² = m(p+1) + m(m−1). Both are correct. The single-crossing bisection is fine (f is concave in n).
- Crossovers in out/lewko_vs_moment.txt: K = 2, 4, 8 give k = 60, 116, 229 at p = 100003 and 60, 119, 244 at
  p = 10007, i.e. ≈ 30K. But at p = 1009 they are 73, 4802, 9289, and at p = 101 they are 309, 573, 1078. "Until
  k ≳ 30|S|/p" therefore holds only for p ≳ 10⁴. Below that, Lewko is never better in any useful range.
- The "wrong direction" conclusion is already BARRIERS_INDEX row 29 (rich-line upper bounds, Szemerédi–Trotter over
  F_p). The addition is quantitative only. It is honest, but the memo should cite row 29.

### Lemma U (independent re-run)
Lemma U re-derived. Since h = g − mode, supp h has p − m_d points, and Tao gives |supp ĥ| ≥ m_d + 1. On ξ ≠ 0,
ĝ = ĥ, so ĝ is nonzero on ≥ m_d punctured frequencies. Also m_d ≥ p/C, because g takes ≤ C values whether or not
d ∈ S. Correct.

Independent code (own field tables; x²+1 for F_9, x³+2x+1 for F_27; dot-product characters). Flag counts below
exclude the flags where h ≡ 0.

| set | flags | margin min/med/max | violations | memo |
|---|---|---|---|---|
| p = 7 witness | 456 | 0/3/4 | 0 | same |
| p = 11 witness | 1596 | 1/3/6 | 0 | same |
| p = 13 witness | 2562 | 1/6/9 | 0 | same |
| q = 9 Baer | 832 (78 const) | −4/0/3 | 52 | same |
| q = 9 Hermitian | 882 (28 const) | −4/0/3 | 252 | same |
| q = 27 two-graph (54 pts) | 21196 | 0/9/11 | 0 | same |
| q = 9 random 30-sets that block (7 of 40 seeds) | 910 each | min −4..0 | 0, 3, 17, 1, 1, 1, 0 | memo: one sample, 2 |

So the data reproduce, and the random-q = 9 point is robust: 5 of 7 random blocking 30-sets violate. I did not
re-run p = 17, 19 or the q = 13 and q = 27 random controls.

Objections:
- Lemma U is a theorem. What failed is the hope that it is a lever, so "REFUTED" is the wrong label. Use "true but
  not a lever (data + heuristic)".
- The q = 9 / q = 27 behaviour only tests whether the statement *would* discriminate outside primes. At primes it
  holds for every function, so it can only work jointly with other constraints. The memo says this in its last
  bullet. That bullet is the real argument and should lead.
- "All prime witnesses satisfy it with slack" should say that the minimum margin is 0 at p = 7, so the bound is
  attained on some flags there. The slack is in the median only.
- The memo table's "flags 910" for Baer and Hermitian counts constant flags. Add the const counts (78 and 28), or the
  violation rates are misread.

### Remaining checks
- Fact Z (projective triangle, 3(p+1)/2 points, blocking) and Fact W are classical. The minimality bound
  s ≤ 1 + q(C−1) is re-derived.
- Type-(m,m+1) exclusion: exactly, Σ(x−μ)² = s·q·(1 − s/N). For s ≥ 3(p+1)/2 this exceeds N/4, which is the maximum
  for a two-valued {m, m+1} distribution. OK. Giving the exact formula would be better than "≈ s·p".
- Hygiene: no absolute paths, no tooling mentions in memo.md, scripts or out/. uncert.py reads
  `results/…` relative to a root argument (default `.`), so it has to be run from the repo root. Document that in §6.
- The TRIED_LOG id W30-lit-typeset is unused. The draft entry carries the same overstatements as §0 (items 3, 5).
- Novelty wording is careful ("not in the repo", "not evidence of absence"). Nothing is claimed new.

## REQUIRED edits (before commit)

- **E1 (§0 item 1, §2.2, TRIED_LOG draft (1)).**
  - Fix Nie's quantifier. Write: "for k = ⌈log q/(40 log log q)⌉ (which is ≥ log n/(100 log log n)), whp no k-arc
    of R (Nie: < k points per line) is a transversal; equivalently, every transversal meets a block in
    ≥ log n/(100 log log n) points."
  - Drop "for k ≥ …".
  - State Nie's strict k-arc convention.
  - Replace "key lemma" with "Theorem 1.2 (proof)".
- **E2 (§2.2 bookkeeping, TRIED_LOG draft (1)).**
  - Replace the conditional hedge with the repo evidence: the wave-1 E02 memo states Conj. 3.2 as the size form
    τ(R_{1/2})/q → ∞.
  - List all overstating locations: BARRIERS_INDEX.md line 21, TRIED_LOG.md lines 106 and 1013.
  - Keep "did not edit, needs a separate bookkeeping commit".
- **E3 (§0 item 3, §2.4, TRIED_LOG draft (3)).**
  - Remove "clean". Say: "the disjoint-blocking-set count differs between prime and square orders only through the
    minimum nontrivial blocking-set size (Blokhuis 3(p+1)/2 vs Bruen q+√q+1); with BMPS06 it lies in
    [(1/3−o(1))p, 2(p+1)/3) for primes; no cap information".
- **E4 (§0 item 4, §2.5, TRIED_LOG draft (4)).**
  - Qualify "k ≳ 30|S|/p" as "at p ≥ 10⁴; at p = 101 and 1009 the crossover is k = 309–9289".
  - Cite BARRIERS_INDEX row 29 as already recording the wrong-direction conclusion. Mark the Lewko part as a
    quantitative addition only.
- **E5 (§0 item 5, §3.1, TRIED_LOG draft (5)).**
  - Relabel to "Lemma U: solid (theorem); as a lever: not useful (data + heuristic)". Do not write "refuted".
  - Lead with the argument that at primes it holds for every function, so only a joint version could act.
  - Note the min margin 0 at p = 7.
  - Give the const-flag counts (78, 28) for Baer and Hermitian.
  - Optionally add the robustness figure: 5 of 7 random blocking 30-sets at q = 9 violate.
- **E6 (§6).** State that uncert.py takes the repo root as its argument (it reads `results/q*_cap*.txt`).

Optional: give the exact variance formula sq(1−s/N) in §2.7.

## GO / NO-GO for commit

GO after E1–E6. These are wording and labelling fixes. No mathematical claim of the memo is wrong in its
conclusion, and all computations reproduce. Commit the memo, scripts, out/ and this review only. Keep the
BARRIERS_INDEX / TRIED_LOG corrections of E2 for a separate bookkeeping commit that the owner approves.

SURVIVES AS ROUTE TO PROOF: no — literature survey only; every primality-using tool found (Blokhuis, Szőnyi, Rédei/Gács, Lewko, Tao/Chebotarev) acts below 3(p+1)/2, bounds rich lines from above, or holds for every set; Lemma U is true but non-discriminating at primes; no "bounded loads ⇒ structure" step exists in any source read.
