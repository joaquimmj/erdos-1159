# Review of wave 25 side lead "lit" (memo.md in this directory), 12 December 2026

Method: own fetches of public pages (erdosproblems.com, arxiv.org abstract pages, link.springer.com); own recount of
AL2 (sympy Legendre symbols, separate code); cross-check of the "ours" column against the repo (barriers note table,
sweep p41_151, waves 22 to 24); cross-check of the literature columns against RESEARCH_BRIEF_2026-12-05 and
PRIOR_ART. One core, nice 19. Scratch: local scratch (not committed), w25side/lit_review/ (al2r.py, al2r.txt, dl/).

## Verdicts per claim

1. **IP01 cannot be read from this environment. CONFIRMED.**
   - link.springer.com/article/10.1023/A:1026517829321 now returns 303 to idp.springer.com. The lead saw a 200
     JS-challenge page earlier; either way the content is not served.
   - doi.org is refused by the proxy (403).
   - The bibliographic data match PRIOR_ART (line 33) and wave 22 D.
2. **"360,000 binary variables means q about 599, not 607". Arithmetic CONFIRMED, reading UNVERIFIED.**
   - The arithmetic holds: 599²+599+1 = 359,401 and 607²+607+1 = 369,057.
   - That a variable count of about 360,000 means one variable per point is an inference. The memo labels it as one,
     which is correct.
   - PRIOR_ART line 33 still says "q ≤ 607". Leave it until the paper is read.
3. **IP01 values known only second-hand (4 at q = 7, 8, 9, 11; 5 at 13); unknown for q ≥ 17. CONFIRMED** as a
   description of the repo's knowledge (PRIOR_ART line 33).
4. **arXiv sweep found nothing new. CONFIRMED as a record, not as proof of absence.**
   - I re-fetched the abstract pages of 10 cited ids. Titles and authors match the memo's descriptions:
     2612.09891 (Szpond), 2610.13096, 2610.12819, 2512.24689 (Csajbók–Kepes, 3-fold), 2507.07673 and 2507.11828
     (Mishra–Santonastaso), 2610.28541, 2505.08551, 2409.14213, 2610.41357 (Blokhuis–Markó).
   - The newly seen ones are off topic for capped blocking sets of PG(2,p), judged by title and abstract.
   - Nit: 2505.08551 is cited only in docs/dossier, which is local and not committed. "Already in the repo" should
     read "in the local dossier".
5. **teorth/erdosproblems #618. CONFIRMED as not new.** It was already in RESEARCH_BRIEF_2026-12-05 (line 58), so it
   is not a new find. GitHub was not re-fetched.
6. **erdosproblems.com/1159 unchanged. CONFIRMED** (re-fetched 12 Dec, page and forum).
   - The page shows "last edited 10 April 2026", Comments (1), Proof claims (0) and Proof expositions (0).
   - The forum shows the comment by Zach Hunter (1 Feb 2026) and "The ability to post new comments has been
     suspended."
   - The page sha256 differs from the lead's, but the page is the same size (32149 bytes). The difference is dynamic
     markup, not content.
7. **AL2 recount. CONFIRMED** under the memo's reading (2h+2, h = longest run of non-residues in 1..p−1).
   - My output is identical to w25side/lit/scripts/al2.txt (local scratch) for every prime from 11 to 397.
   - The minimum is 8, at p = 11, 17 and 29.
   - Over the 15 cap-7 primes from 97 to 197 the minimum is 10 (at 113).
   - Over the cap-8 primes the minimum is 12 (at 157, 193, 241 and 293).
   - At 349, 367, 373, 379, 383 and 389 the values are 14, 20, 12, 18, 18 and 12. That is within "12–20".
   - **"AL2 never matches our caps for p ≥ 41" holds under every reading I tried:** non-residue runs, residue runs,
     the minimum of the two, and 2h+1 instead of 2h+2.
   - Caveat (already in the memo through wave 22 D): AL2 as tabulated in BI93 Table 1 (17: B(7)) matches none of
     these readings.
8. **"ours" column. CONFIRMED.**
   - It matches the repo's tables (barriers note; sweep p41_151; wave 22; waves 23 and 24).
   - Every prime from 97 to 197 and from 199 to 397 is accounted for: 15 + 6 = 21 and 27 + 6 = 33.
   - The table ends at 397 and so leaves out the wave-25 cap-8 set at p = 461. This is fine, but say "p ≤ 397".
9. **Literature columns: mostly CONFIRMED, with two attribution errors (REFUTED in detail).**
   - **p = 11:** BI93's best cap at q = 11 is **5**, not 4 (brief, item 1). Cap 4 at 11 is due to IP01 (Klein
     configuration) and plasma.
   - **p = 5:** BI93 covers only primes 7 ≤ q ≤ 89, and the second-hand IP01 values start at q = 7. The sources for
     cap 4 at p = 5 are plasma and quantavane (barriers note line 916). "BI93/IP01" there is wrong.
   - **Other BI93 values:** 13 → 5, 17, 19, 23 → 6, 29–47 → 7, 53–89 → 8. These come from the brief's range summary;
     BI93's per-prime table was not re-read (wave 22 D §5).
   - **plasma values:** 23 and 29 → 5; 31, 37 and 67 → 6; 79 → 6 (single orbit); 83 → 8. These agree with the brief
     and with wave 22 D.
10. **"Six of our records are already in the literature". REFUTED (count).** The memo's own list is p = 5, 7, 11, 13,
    23, 29, 67 and 79. That is **eight** primes. The list is right and the number is wrong.
11. **Novelty wording. CONFIRMED correct.**
    - Nothing is called "new". The memo uses "not found in readable sources; IP01 unread" throughout.
    - "Better than readable" is used in the table. It is acceptable because every such row adds "IP01 unread".
12. **Repo hygiene. CONFIRMED.**
    - No tooling mentions.
    - Scratch paths are marked as local scratch.
    - No third-party text is pasted, only titles, short facts and the page's status strings.
    - The project's remote is not named.
    - There are no witnesses, so no SHA256SUMS file is needed.

## GO / NO-GO
**GO for commit after these edits:**
1. §3 table, row "5, 7, 11": replace "4 (BI93/IP01/plasma/Klein)" with sources per prime:
   - 5: plasma, quantavane;
   - 7: BBW03, IP01, plasma;
   - 11: IP01 (Klein configuration), plasma. Add: BI93 has 5 at 11.
2. Summary: "Six of our records" becomes "Eight primes (5, 7, 11, 13, 23, 29, 67, 79)".
3. §2: "already in the repo" becomes "already in the repo or the local dossier (2505.08551)". Mark teorth #618 as
   already in the 5 Dec brief.
4. §3 header: state that the table covers p ≤ 397 (the cap-8 set at 461 is outside it), and that BI93 per-prime
   values come from the brief's range summary.
5. Optional: record that Springer now answers 303 to idp.springer.com (12 Dec, second fetch).

The edits above do not change any conclusion. IP01 remains the one blocking gap. Reading it needs a library login or
the owner's OK to ask the authors.
