# Wave 25, side lead "lit": novelty and literature check (12 December 2026)

Scope: is the Illés–Pisinger 2001 table readable; arXiv 2024–2026 sweep; erdosproblems.com/1159 status; our
upper bounds on c(PG(2,p)) against the best bound in every source we could read. No computation beyond a recount
of the Abbott–Liu AL2 value. No witnesses were produced, so there is no SHA256SUMS file. Raw downloads, query
results and scripts: local scratch (not committed), w25side/lit/ (raw/, arx/, scripts/al2.py, scripts/al2.txt).

## 1. Illés–Pisinger 2001 (IP01): still not readable
- **Bibliographic facts (solid).** T. Illés, D. Pisinger, "Upper bounds on the covering number of Galois-planes
  with small order", J. Heuristics 7 (2001) 59–76, doi 10.1023/A:1026517829321. Earlier version: DIKU technical
  report 97-13 (Copenhagen, 1997). One of Illés's publication lists also gives a Delft report number 97-36 (seen only
  in a search snippet). Keywords as catalogued: Galois plane, blocking sets, 0-1 programming, simulated annealing.
- **Access attempts on 12 Dec 2026, all failed:**
  - link.springer.com article page and PDF URL: HTTP 200, but the body is a 3 kB JavaScript "Client Challenge" page
    (w25side/lit/raw/f.11636, local scratch). A second fetch is redirected (303) to the login host idp.springer.com,
    which is blocked. On a later fetch the same day the article page itself answered 303 to idp.springer.com.
  - doi.org, pureportal.strath.ac.uk (the Strathclyde record), hjemmesider.diku.dk (Pisinger's publication page)
    and web.cs.elte.hu (Illés's publication list): refused by the proxy or not resolvable. No further hosts tried.
  - No arXiv copy. Searches of the arXiv listing for "simulated annealing" with "projective" found none.
- **What we know of the content (heuristic: search-engine summaries of the Springer abstract, not read directly).**
  An ILP formulation of the problem, solved heuristically by simulated annealing. Instances have up to about
  360,000 binary variables. The authors conclude that the theoretical upper bounds can probably be improved.
  360,000 is about q²+q+1 at q = 599 (599² + 599 + 1 = 359,401; at 607 it is 369,057). That fits the wave-10 reading
  "q up to 599" better than PRIOR_ART's "q ≤ 607". This is an inference, not a reading.
- **Values known second-hand (from PRIOR_ART):** 4 at q = 7, 8, 9, 11 and 5 at q = 13 (24 points; that file is in
  `results/`). **Values at every q ≥ 17 are still unknown to us.**
- **Consequence.** IP01 remains the one source that could hold bounds equal to or better than ours at any prime up
  to about 600. No value of ours can be called "new". The correct wording stays "not found in the sources we could
  read (12 Dec 2026); IP01 unread". The only fix is to read IP01 through a library or institutional login, or to ask
  for a copy. Asking for a copy is external contact and needs the owner's OK.

## 2. arXiv and web sweep, 2024–2026 (solid as a record of what was searched)
- The arXiv API (export.arxiv.org) returned "Rate exceeded" after a few queries. The ones that ran are in
  w25side/lit/arx/q*.xml (local scratch, not committed). They were: "blocking set" with "projective plane",
  "bounded", "multiplicity" and "Desarguesian"; "line intersection" + "projective plane"; "covering number" +
  "projective plane"; and "every line" + "projective plane" + "at most".
- The rest went through the arxiv.org abstract search, newest first, 100 per query (w25side/lit/arx/s*.html,
  local scratch).
  Queries: "blocking set(s)", "Galois plane", "projective plane(s)" + Erdős, "sets of type", "secants" + "projective
  plane", "hitting set" + "projective plane", "covering number" + "projective", "power residue" + blocking,
  "intersection numbers" + "projective plane", "property B" + "projective plane", "two-intersection" sets, and
  "simulated annealing" + "projective".
- All 204 distinct ids from 2024–2026 were screened by title, and the abstract was read where the title was
  relevant. **No paper gives values of, or new bounds on, c(PG(2,q)), "(1,C)-blocking sets", or bounded line
  intersections of blocking sets.**
  - The ones that are relevant at all are already in the repo or the local dossier (2505.08551):
    2510.15332 (Asgarli–Ghioca–Yip), 2409.14213 (Héger–Nagy, avoiding k-secants), 2610.28541, 2610.30503, 2610.28002,
    2610.41357, 2505.08551, 2612.09330.
  - Newly seen and off topic: 2612.09891 (Szpond, point–line operators in P³); 2610.13096 (graph "blocking sets");
    2610.12819 (strong blocking sets in PG(k−1,q)); 2512.24689 (3-fold blocking sets in PG(2,p^n), cap not bounded);
    2507.07673 and 2507.11828 (Mishra–Santonastaso, power residues ↔ blocking sets in PG(n,q), no line caps).
- **Web search (standard and extended, 4 queries).** Nothing new on values. Two items to note:
  - A GitHub issue teorth/erdosproblems #618 claims C ≥ 3 for all planes and exact values for q = 2, 3, 4. This is
    weaker than the repo's c ≥ 4 for q ≥ 5, so it changes nothing. It was already in the 5 Dec brief
    (RESEARCH_BRIEF_2026-12-05), so it is not a new find.
  - The repository github.com/<this project's origin> shows up in search results. It is this project's own public
    remote, not an independent source.
- **erdosproblems.com/1159 (fetched 12 Dec 2026; sha256 60d339ea…b157, forum d097c857…d0a)**: unchanged.
  - Statement as before; ESS83 O(log n) bound.
  - "Last edited 10 April 2026", 0 proof expositions, 0 proof claims.
  - 1 comment (Zach Hunter, 1 Feb 2026, pointing to Green's Problem 68); posting suspended.
  - No status change and no new values. (The page shows status only through styling, and the text gives no
    "solved" marker. The problem is open, as on 10 and 11 Dec.)

## 3. Our bounds against the best readable literature (prime p)
Literature columns:
- BI93: Béres–Illés 1993, read 5 Dec.
- plasma: plasma-ai/erdos, Singer cosets.
- AL2: Abbott–Liu, cap ≤ 2h(p)+2. Recomputed in w25side/lit/scripts/al2.txt (local scratch). The definition of h is
  uncertain (see wave 22 D).
- ESS/explicit: the universal bound, about 70–80 in this range.

IP01 is unread at every q ≥ 17. The table covers p ≤ 397 (the wave-25 cap-8 set at 461 is outside it). BI93 per-prime
values come from the brief's range summary; BI93's per-prime table was not re-read.

| p | ours | best readable literature | status |
|---|---|---|---|
| 5, 7, 11 | 4 (= c) | 4 (5: plasma, quantavane; 7: BBW03, IP01, plasma; 11: IP01 (Klein configuration), plasma; BI93 has 5 at 11) | **NOT new** (exact, known) |
| 13 | 5 | 5 (BI93 30 pts; IP01 24; BBW 21) | **NOT new** |
| 17, 19 | 5 | 6 (BI93) | better than readable; IP01 unread |
| 23, 29 | 5 | 5 (plasma; BI93 6 / 7) | **NOT new** (plasma) |
| 31, 37 | 5 | 6 (plasma); 7 (BI93) | better than readable; IP01 unread |
| 41, 43 | 5 | 7 (BI93) | better by 2; IP01 unread |
| 47 | 6 | 7 (BI93) | better; IP01 unread |
| 53, 61 | 6 | 8 (BI93) | better; IP01 unread |
| 67, 79 | 6 | 6 (plasma); 8 (BI93) | **NOT new** (plasma) |
| 59, 71, 73, 89 | 7 | 8 (BI93) | better by 1; IP01 unread |
| 83 | 7 | 8 (BI93; plasma single orbit) | better by 1; IP01 unread |
| 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 163, 173, 191, 197 | 7 | AL2 ≥ 10 (10 at 113); ESS about 75 | nothing tabulated except possibly IP01 |
| 151, 157, 167, 179, 181, 193 | 8 | AL2 ≥ 12 | same |
| 199, 211, 223, 227, 229, 233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283, 293, 307, 311, 313, 317, 331, 337, 347, 353, 359, 397 | 8 | AL2 ≥ 12 (12 at 241 and 293) | same |
| 349, 367, 373, 379, 383, 389 | none | AL2 12–20 | no bound of ours |

**Flagged as not new:**
- p = 5, 7, 11, 13 (all published);
- cap 5 at p = 23 and 29 (plasma);
- cap 6 at p = 67 and 79 (plasma).

Everything else in the table has no equal or better value in any source we could read. Under the AL2 reading used
here, AL2 never matches our caps for p ≥ 41. Its minimum over 11 ≤ p ≤ 397 is 8, at p = 11, 17 and 29.

## Summary by strength
- **Solid:**
  - IP01 is not readable from this environment (JS challenge; login, DOI, Strathclyde, DIKU and ELTE hosts blocked).
  - erdosproblems.com/1159 is unchanged.
  - No arXiv paper from 2024–2026 found by the listed queries gives c-values or bounded-intersection blocking-set
    bounds.
  - Eight primes (5, 7, 11, 13, 23, 29, 67, 79) have records already in the literature (p ≤ 13, and 23, 29, 67, 79
    via plasma).
- **Heuristic:** IP01's instance size points to q up to about 599, so it probably covers every prime in our table.
  Whether its annealing reached cap ≤ 7 or 8 at q ≈ 100–600 is unknown. Do not guess.
- **Not evidence:** search-engine summaries of IP01's abstract. Negative results of keyword searches: they do not
  prove that no such source exists (journals, MathSciNet and zbMATH were not searched in full text).
