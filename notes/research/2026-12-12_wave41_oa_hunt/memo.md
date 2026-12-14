# Wave 41: search for legal open-access copies (12–13 December 2026)

Status: research memo, reviewed (check.md); no new full text read and nothing status-changing; the CiteSeerX = DIKU TR 97-13 identification is unverified and the BST05 "covering number" remark is softened (see check.md).

Targets: Illés–Pisinger 2001 (IP01, doi 10.1023/A:1026517829321), Szőnyi–Gács–Weiner 2003 (SGW03, J. Geom. 76,
doi 10.1007/s00022-003-1702-2), Gács–Szőnyi 2008 (GS08, DCC 47, doi 10.1007/s10623-007-9149-3), Boros–Szőnyi–Tichler
2005 (BST05, doi 10.1016/j.disc.2004.12.015), Kahn 1994 (JAMS 7, doi 10.1090/S0894-0347-1994-1224593-5), and
Béres–Illés 1993 (BI93).
Only additions to PRIOR_ART.md, the wave-25 and wave-30 literature memos and the wave-36 memos are reported.

Files: `scripts/oa_locations.py` (Unpaywall, OpenAlex, Semantic Scholar and zbMATH metadata; cache directory set by
`W41_CACHE`, not committed), `scripts/retry_rate_limited.sh` (retries of the rate-limited full-text search
endpoints). `data/oa_locations.json` (OA metadata and zbMATH reviews), `data/access_log.json` (every access attempt
and its outcome). No third-party text is stored.

Reliability key: [F] full text read; [R] zbMATH review; [A] abstract; [M] metadata only.

## 0. Result in one line
**No new full text could be read.** Both papers with a legal publisher copy (Kahn 1994 at ams.org, BST05 in the
Elsevier open archive) return a bot-verification page instead of the PDF. The other three (IP01, SGW03, GS08) are
closed at the publisher. Their author-version records exist only on hosts that cannot be reached from here.
BI93 was already read in full (PRIOR_ART, seventh pass: real-j.mtak.hu/456), so it was not searched again.

## 1. Open-access status per paper (Unpaywall, OpenAlex, Semantic Scholar; all [M])

| paper | publisher OA | other recorded locations | reached? |
|---|---|---|---|
| IP01 | closed | CiteSeerX 10.1.1.11.6355 (submitted version; probably, but UNVERIFIED, the DIKU report 97-13); Univ. Copenhagen research profile | no: neither host is reachable |
| SGW03 | closed | eprints.sztaki.hu/5122 (submitted version) | no: host not reachable |
| GS08 | closed | eprints.sztaki.hu/5644 (submitted version) | no: host not reachable |
| BST05 | bronze (Elsevier open archive) | eprints.sztaki.hu/4026; Rutgers repository | no: ScienceDirect robot challenge |
| Kahn 1994 | bronze (AMS free back issue) | JSTOR 10.2307/2152722 | no: ams.org connection-verification page |

OpenAlex flags `any_repository_has_fulltext = false` for all five, so the SZTAKI records may be metadata only. The
CiteSeerX record of IP01 is new to the repo. It is the most promising location for the IP01 table, because CiteSeerX
normally keeps a cached PDF. (Check correction: OpenAlex labels it only a submitted version, with no title or report
number, so its identity with DIKU TR 97-13 is plausible but UNVERIFIED.)

Author pages: www.cs.elte.hu/~szonyi and ~gacs redirect to web.cs.elte.hu, which never answers. www.renyi.hu/~gacs
gives 403. gyuri3909.web.elte.hu redirects to a math.elte.hu staff page (not followed). Springer landing pages
redirect to an identity host that is blocked. CORE (web: JavaScript challenge; API: blocked), HAL API (blocked),
scholar.archive.org (rate limit on every call for about 40 min) and the Semantic Scholar snippet search (429 on all
18 calls) gave nothing. EuDML has nothing relevant.

## 2. What could be extracted about c(Π)

- **BST05** [R, zbMATH 1086.51008]: *On defining sets for projective planes*. A set of lines is defining if the plane
  is the only projective plane that contains it. Every plane of large order q has a defining set of at most
  22 q log q lines. PG(2,q) has one of at most 5 q √(q log q) lines. This sharpens Kahn's 1992 random-lines method.
  Keywords: projective plane, dense set, saturated set, defining set. **Nothing in the review concerns c(Π) or
  "covering number".** (Check correction: this does not refute the wave-36 remark. OpenAlex full-text search for
  "covering number" plus "projective plane" still returns BST05, and also Kahn 1994, so the term very likely occurs
  in the full text, most probably in the hypergraph cover-number τ sense of Kahn; the review gives no sign of c(Π).) The overlap is
  only methodological (random lines in the style of Kahn, applied to all planes rather than only PG(2,q)). The
  full text was not read, so a passing remark on Erdős's question cannot be excluded.
- **Kahn 1994** [R, zbMATH 0792.05080]: proves n(r) = O(r): there is an r-uniform intersecting hypergraph with
  τ = r and O(r) edges. The earlier O(r log r) bound (Kahn 1992) needed a projective plane of order r − 1. The
  known lower bound is n(r) ≥ 8r/3 − 3. The reviewer calls the proof "involved and nonconstructive". **The review
  says nothing about blocking sets that meet lines in a bounded number of points.** The question in the wave-30
  memo, whether Kahn's internal construction gives a template for o(log q) caps, stays unanswered.
- **IP01, SGW03, GS08**: nothing beyond wave 36 (reviews and reference lists only). The IP01 table is still unread.
  The repo's IP01 row (best ρ = 4 for q = 7, 8, 9, 11; 5 for q = 13; q ≤ 607) still rests on the 1997 technical
  report as recorded in PRIOR_ART, not on the journal version.
- **Blokhuis, *Blocking sets in projective and affine planes*** (Ghent intensive course notes, April 1998,
  cage.ugent.be/geometry/notes/intensive1998/blo.ps) [F, read outside the repo; nothing stored]: a survey of blocking sets (sizes,
  Rédei type, the Bruen–Silverman spectrum, the link between complements and sets meeting every line in at most
  k points). **It does not mention Erdős's bounded-intersection question, Erdős–Silverman–Stein or Illés's
  "covering number".** This is weak negative evidence that, in 1998, the question was not among the standard
  open problems of the blocking-set survey literature. (Check addition: the notes cite Illés–Szőnyi–Wettl 1991, but
  only for spectrum constructions in PG(2,9) and strong representative systems, not for its bounded-intersection
  results.)

## 3. Status of the questions asked
- Values or bounds of c(Π), conjectures, whether c → ∞ or bounded for primes, the IP01 table: **no new information.**
  No source read in this wave states any of them.
- Status of Erdős's question in GS08 (the best candidate for a 2007 status statement): unread.

## 4. How to get further (needs access outside this environment)
1. The CiteSeerX record 10.1.1.11.6355 (an IP01 submitted version, possibly the report with the table), or Pisinger's DIKU report 97-13.
2. eprints.sztaki.hu 5122 and 5644 (SGW03, GS08 author versions, if files are attached).
3. A browser session for ams.org (Kahn 1994 is free there) and ScienceDirect (BST05 is open archive).
4. scholar.archive.org and Semantic Scholar snippet search, when not rate-limited, for the phrase "Illés and Pisinger".
