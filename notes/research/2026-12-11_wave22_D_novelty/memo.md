# Wave 22, lead D: novelty and literature check for the sweep bounds (p = 41 cap 5; p = 59..139 cap 7)

Date: 11 December 2026. Internal memo, not committed. Scripts and raw downloads:
`scratch:w22/D/` (`q.sh` and `ab.sh` = arXiv API queries, `raw/` = every XML/HTML/PDF
fetched, `al2.py` = Abbott–Liu bound, `verify_all.txt` = verifier output).

## 0. Summary

- **Recomputed (solid):** all 14 witnesses in `notes/research/2026-12-11_sweep_p41_151/witnesses/` pass all three
  verifiers again: `src/verify.py`, `compute/sweep/verify_pairs.py` and `indep_check.py`. So c(PG(2,41)) ≤ 5 and
  c(PG(2,p)) ≤ 7 for p = 59, 71, 73, 83, 89, 97, 101, 103, 107, 109, 113, 137, 139.
  Each histogram sums to p²+p+1. Output: `verify_all.txt`.
- **Novelty:** we did not find any of these 14 bounds in the sources we could read on 11 December 2026. In every
  readable source, the best published bound at these primes is weaker:
  - Béres–Illés 1993 (BI93), as summarised in the repo brief: cap 7 at p = 41 and cap 8 for p = 53..89;
  - BI93 has no values for p > 89;
  - Abbott–Liu AL2 gives cap ≥ 8 at all 14 primes;
  - the universal explicit bound is about 74–77.

  **One gap prevents calling them new:** the Illés–Pisinger annealing tables (J. Heuristics 7 (2001) 59–76; DIKU TR
  97-13), which cover q up to about 600. They are still unread: Springer returns a JavaScript challenge and its login
  host is blocked by the proxy. Status of every value: **unclear (not found; IP01 unread)**. The safe wording stays
  "not found in the sources we searched (11 Dec 2026)".
- **Method:** prescribing a collineation group is known. It goes back to Kramer–Mesner style searches, and to Braun and
  Braun–Kohnert–Wassermann for (n,r)-arcs. Unions of Singer-subgroup cosets were already used by plasma-ai/erdos for
  capped blocking sets (p = 23, 29, 31, 37, 67). The repo's own wave 3 used A5, S4, PSL(2,7) and G216. The specific
  group/prime pairs of the sweep were not found anywhere.
- **New outside literature (after 2026-11):** one paper the repo does not cite: Conant–Freitag–Mubayi–Terry,
  arXiv:2612.09330 (6 Dec 2026). It does not change the status of #1159; see §4. Nothing new on #1159 itself.
  - erdosproblems.com/1159 is unchanged: open, last edited 10 April 2026, one comment (Zach Hunter, 1 Feb 2026),
    0 proof claims, posting suspended.
  - No OEIS sequence for c(PG(2,q)).

## 1. Recomputation (11 Dec 2026, this lead)

| p | K | |S| | src/verify.py | verify_pairs.py | indep_check.py |
|---|---|---|---|---|---|
| 41 | 5 | 99 | OK | OK {1:672,2:387,3:256,4:96,5:312} | OK |
| 59 | 7 | 195 | OK | OK | OK |
| 71 | 7 | 189 | OK | OK | OK |
| 73 | 7 | 252 | OK | OK | OK |
| 83 | 7 | 304 | OK | OK | OK |
| 89 | 7 | 285 | OK | OK | OK |
| 97 | 7 | 237 | OK | OK | OK |
| 101 | 7 | 327 | OK | OK | OK |
| 103 | 7 | 315 | OK | OK | OK |
| 107 | 7 | 381 | OK | OK | OK |
| 109 | 7 | 399 | OK | OK | OK |
| 113 | 7 | 381 | OK | OK | OK |
| 137 | 7 | 438 | OK | OK | OK |
| 139 | 7 | 453 | OK | OK | OK |

Full histograms are in `verify_all.txt`.

## 2. Sources checked and what they say

| source | status | what it gives at these primes |
|---|---|---|
| erdosproblems.com/1159 and /forum/thread/1159 (fetched 11 Dec 2026) | read | problem open; ESS83 O(log n); "last edited 10 April 2026"; Comments (1): Zach Hunter 1 Feb 2026 (Green's Problem 68); Proof claims (0); "The ability to post new comments has been suspended". No values. |
| Béres–Illés, Alk. Mat. Lapok 17 (1993) 397–411 | read in the 5 Dec brief (host real-j.mtak.hu not allowed today) | best caps from their greedy/ILP: 29–47 → 7, 53–89 → 8; no primes > 89. |
| Illés–Pisinger, J. Heuristics 7 (2001) 59–76, doi 10.1023/A:1026517829321 | **not readable** (Springer JS challenge; idp.springer.com blocked) | annealing for q up to about 600 (wave 10 suggests 599). Known from earlier passes: ρ = 4 for q = 7, 8, 9, 11 and 5 for q = 13. **Values at 41..139 unknown. This is the one source that could already contain our bounds.** |
| Abbott–Liu 1985, AL2, as reported via BI93 | reported | cap < 2h(p)+3, h = longest run of consecutive non-residues. Recomputed in `al2.py`: 2h+2 = 12, 12, 14, 10, 16, 14, 14, 12, 16, 14, 22, 10, 12, 12 for p = 41, 59, …, 139. If h counts residue runs instead, the minimum is still 8 (p = 41) and at least 10 elsewhere (`al2_runs.txt`). Note: the brief's AL2 table values (p = 17: B(7); p = 37: B(9)) match neither reading of h, so the definition used there is uncertain. It is ≥ 8 here either way. |
| Erdős–Silverman–Stein 1983; Heinz1729 (Lean) | known | probabilistic O(log q); explicit ⌈e ln q − ½ ln ln q + 64⌉ = 74..77 at these primes. |
| plasma-ai/erdos lead (archive copy, read) | read | Singer-coset method; cap 6 at p = 67 and 79 (single orbit, index 21), cap 8 at p = 83 (single orbit, index 19). Exhaustive Singer-coset failures: cap 5 at p = 37 and 47; cap 6 at p = 61 (M = 97) and 67 (M = 93). Nothing at 41, 59, 71, 73, 89 or ≥ 97. |
| Repo before this sweep (drafts/barriers_note table; waves 3, 4, 9; wave 22 C) | read | p = 41: cap 6 (A5, wave 3), so cap 5 is new to the repo; it completes "cap 5 for every prime 13 ≤ p ≤ 43". p = 59, 71, 73: only BI93's 8. p = 47 ≤ 6, 53 ≤ 6, 61 ≤ 6, 67 ≤ 6, 79 ≤ 6 (repo/plasma). Repo cap 7 also at 149, 173, 197 (wave 9) and 163, 191 (wave 22 C). |
| Blokhuis–Brouwer–Wilbrink 2003; Bruen–Fisher 1974; Boros; Illés–Szőnyi–Wettl | known | no values at these primes (small p, or prime powers). |
| Braun arXiv:2106.05908 (prescribed automorphisms for (n,r)-arcs, q ≤ 31) | abstract (seen in query) | method precedent only; not blocking; q ≤ 31. |
| OEIS (keyword searches "blocking set projective plane", "blocking set line intersection", "covering number projective plane", and the value strings 3,3,3,4,4,4,4 / 4,4,4,4,5) | searched | no relevant sequence. |

### arXiv API queries run (export.arxiv.org, newest first; raw XML in `raw/`)
These queries returned nothing that gives capped-blocking-set values:
- `all:"blocking set" AND all:"projective plane"` (15 hits, newest 2610.30503)
- `abs:"blocking set"` (172)
- `abs:Erdős AND abs:"projective planes"` (17)
- `abs:"blocking set" AND abs:Erdős` (2: 2510.15332, 2406.01459)
- `abs:"PG(2,p)"` (3), `abs:"PG(2,q)"` (137), `abs:"projective plane"` (newest 40), `abs:"finite projective plane"` (93)
- `abs:Singer AND abs:blocking` (22, all off topic)
- `abs:"multiple blocking"`, `all:Pisinger`, `all:Illes AND all:blocking`, `all:Beres`
- `all:Silverman AND all:Stein AND all:blocking` (0), `all:1159 AND all:Erdős` (8, all about Turán density)
- `abs:"covering number" AND abs:projective`, `abs:"simulated annealing" AND abs:blocking`
- `abs:arc AND abs:"external line"` (3), `abs:"prescribed automorphism" AND abs:arcs` (1: 2106.05908)
- `abs:"blocking arc"`, `abs:"two-intersection set" OR "sets of type"`, `ti:blocking AND cat:math.CO`

Not possible: full-text search of journals, Google Scholar, MathSciNet, zbMATH, and cited-by searches for IP01 and
BI93.

## 3. Verdict per value

| bound | best published bound we could read | verdict |
|---|---|---|
| c(PG(2,41)) ≤ 5 (99 pts, G48 = μ4²⋊C3 inside the tetrahedral spec) | 7 (BI93); repo 6 | **unclear**: not found; IP01 unread. Improves BI93 by 2. |
| c(PG(2,59)) ≤ 7 (A5) | 8 (BI93) | unclear (IP01) |
| c(PG(2,71)) ≤ 7 (PSL(2,7)) | 8 (BI93) | unclear (IP01) |
| c(PG(2,73)) ≤ 7 (Hesse, order 36) | 8 (BI93) | unclear (IP01) |
| c(PG(2,83)) ≤ 7 (Singer C19⋊C3) | 8 (BI93; also plasma single orbit) | unclear (IP01) |
| c(PG(2,89)) ≤ 7 | 8 (BI93) | unclear (IP01) |
| c(PG(2,p)) ≤ 7 for p = 97, 101, 103, 107, 109, 113, 137, 139 (p = 97: G216; p = 109: Singer C21⋊C3) | AL2: 10–22; nothing tabulated beyond BI93's range except, possibly, IP01 | unclear (IP01). No other source has any value here. |

Plainly: we found no evidence that any of these 14 values is known, and only one unread source could make them known.
Some IP01 values are certainly known for q ≤ 13 (4 for 7, 8, 9, 11; 5 for 13). The table of the much later wave 10 memo
suggests IP01 ran annealing up to about 600 points per side. Annealing in 1997 reached cap 5 at 13. Whether it reached
cap 7 or less at q around 100 is unknown. Do not guess.

## 4. Things after 2026-11 that bear on #1159 and that the repo does not cite

- **Conant, Freitag, Mubayi, Terry, "A solution to the Erdős–Evans–Welsh problem", arXiv:2612.09330 (6 Dec 2026),
  read (PDF, introduction and §2–3 skimmed).**
  - Theorem 1.2: every finite partial plane embeds in an affine plane coordinatised by a finite semifield of
    characteristic 2 (Kantor–Williams presemifields). Hence every finite partial plane embeds in a finite projective
    plane.
  - Bearing on #1159 (our reading, not theirs; the paper does not mention blocking sets):
    - It confirms in a strong form that bounded local configurations cannot obstruct anything in the class of all
      finite planes. This matches the repo's Lemma LE / "refutations are global" (BARRIERS_INDEX, wave 19).
    - It also adds a new natural test family: semifield planes of order 2^n. For PG(2,2^r), ISW91 gives cap ≤ 5 or 6.
      Whether c is bounded for non-Desarguesian semifield planes of order 2^n is not in any source we read.
    - It gives no lower or upper bound on c.
- **Sziklai, "The linearity Conjecture", arXiv:2610.30503 (21 Oct 2026)**: claims a proof of the Linearity Conjecture
  for p^e ≠ 3, 4. Also **Sziklai, arXiv:2610.28002 (20 Oct 2026)**: functions determining few directions, the last case.
  Both concern small minimal blocking sets (size < 3(q+1)/2), so they are irrelevant to bounded caps at prime q, where
  small minimal blocking sets are lines and Rédei-type sets anyway. Not cited by the repo; context only.
- **Low–Schmidt, arXiv:2611.20974 (16 Nov 2026)**: planes with an abelian collineation group of order n(n−1) are
  Desarguesian. Not relevant to caps.
- Nothing posted after 2026-11 gives a new lower or upper bound on c for any plane or family, as far as these
  searches go. erdosproblems.com/1159 shows no new activity.

## 5. What would settle novelty
1. Read Illés–Pisinger 2001 (or DIKU TR 97-13) Table(s) for q = 41..139 (library or the authors). Until then, the
   wording is "not found in the sources we searched (11 Dec 2026); Illés–Pisinger 2001 not read".
2. Re-read BI93 Table 2–3 per prime for 41, 59, 71, 73, 83, 89. The brief gives ranges ("29–47 → 7, 53–89 → 8"), not
   a per-prime table.

## Files
- This memo: `notes/research/2026-12-11_wave22_D/memo.md` (uncommitted).
- Scratch: `scratch:w22/D/`:
  - `verify_all.txt`;
  - `al2.py`, `al2_out.txt`, `al2_runs.txt`;
  - `q.sh`, `ab.sh`;
  - `raw/` (arXiv XML, erdosproblems HTML, OEIS JSON, the 2612.09330 PDF and text).
