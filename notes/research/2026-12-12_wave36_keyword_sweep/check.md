# Wave 36 keyword sweep: independent check of the literature claims (check.md)

Date: 2026-12-12. Every record below was fetched again by `scripts/check_wave36.py` (zbMATH Open API by Zbl
number; Crossref and OpenAlex by DOI; OpenAlex `filter=cites:` for Illés–Pisinger; a few keyword probes), plus
Semantic Scholar (record and citations of Illés–Pisinger by DOI) and the arXiv export API (Héger–Nagy). Raw answers
stayed in local scratch; nothing third-party is stored here. No full text was read.

Verdicts: **VERIFIED** = title/authors/year/venue/DOI match and the claim is stated in the zbMATH review or the
abstract; **VERIFIED (inference)** = not stated in the source but follows correctly from what is stated;
**UNVERIFIED** = not in any accessible text, or stronger than the text; **WRONG** = contradicted by the source.

## STATUS-CHANGING items

**None.** No source re-queried here proves c(Π) ≥ 5 for any plane, gives c(Π) for any new order, gives a bound
for prime orders beyond ESS/Abbott–Liu, or contradicts a repo belief. The two-citer picture of Illés–Pisinger is
confirmed, so the repo's claim "no published lower bound c(PG(2,13)) ≥ 5 found" stands (as "not found").

## Bibliographic and claim checks

| key | bibliographic data | claim in memo | verdict |
|---|---|---|---|
| Illés–Pisinger 2001 | zbMATH 0967.90082, J. Heuristics 7(1) 59–76, doi 10.1023/A:1026517829321: match | abstract unreadable: zbMATH "contents unavailable due to conflicting licenses"; Semantic Scholar "abstract elided by the publisher"; OpenAlex/Crossref none; Springer page redirects to a login host that is not reachable | VERIFIED |
| same | forward citations | exactly two: OpenAlex `cites:W2130964243` = Szőnyi–Gács–Weiner 2003 and Gács–Szőnyi 2008; Semantic Scholar the same two; Crossref is-referenced-by = 1 | VERIFIED |
| same | reference list (Crossref, 17 items) | not stated in memo; contains ESS, Abbott–Liu, Boros, Béres–Illés, Illés–Szőnyi–Wettl 1991 (all in repo), and "Moorhouse, private communication, 1996" | (addition, no new source) |
| "covering number" only used by B–I and I–P | zbMATH `"covering number" & "projective plane"` (5 hits) and `& cc:51E21` (4 hits): besides B–I/I–P only Ryser/τ papers, Füredi 2001, Blokhuis–Storme–Szőnyi 2019, "A new approach to arcs" 1999 | VERIFIED within zbMATH. OpenAlex full-text search also returns Boros–Szőnyi–Tichler 2005 (*On defining sets for projective planes*, doi 10.1016/j.disc.2004.12.015, no abstract); whether it uses the term in this sense is UNVERIFIED |
| Béres–Illés 1993 | zbMATH 0908.90185, Alkalmazott Mat. Lapok 17(3–4) 397–411 | ILP model of Erdős's covering-number problem, greedy algorithm | VERIFIED |
| Erdős–Silverman–Stein 1983 | zbMATH 0521.05004, Ars Combin. 15, 247–259 | blocking set with ≤ c log n points per line in every plane of order n, random construction; less efficient explicit example | VERIFIED |
| Abbott–Liu 1985 | zbMATH 0597.05017, Ars Combin. 20, 217–220 | ESS with c > 2e (n large); c > 2/log 2 "for the planes over a finite field of odd order"; PG(2,p) result improved, more under GRH | VERIFIED. The discrepancy with PRIOR_ART ("q = p^k, k odd") is real as stated; which is right needs the paper |
| Boros 1988 | zbMATH 0646.51015, Ars Combin. 25. zbMATH gives pages 111–113 and title "PG(2,p^3), p>2 ..." (the "3" is evidently a zbMATH typo for s/e); the reference lists of I–P and G–S give 111–114 | p odd: PG(2,p^e) has a 2p^e-point blocking set with ≤ p+1 points per line, y = x^p ∪ y = t x^p ∪ point at infinity of the y-axis, N(t) ∉ {0,1} | VERIFIED (cite pages as 111–113 per zbMATH or 111–114 per citing papers; unresolved) |
| Tallini 1987 | zbMATH 0618.51004, J. Geom. 29(2) 191–199, doi 10.1007/BF01225209 | the equation; m = 1 and q = p^k(n−1) ⇒ Baer subplane or unital; m = 1, n ≥ 4 recurrence P_s = (n−2)P_{s−1} + 1 − P_{s−2}; (n−m)² ≥ q + gcd conditions ⇒ q square, n = m+√q | VERIFIED (all four statements are in the review) |
| Biliotti–Francot 1999 | zbMATH 0935.51005, JCTA 86(2) 395–400, doi 10.1006/jcta.1998.2935 | for fixed m > 0 finitely many non-standard (m,n,q), q prime power; method; full list for m ≤ 1000; existence open | VERIFIED |
| Biliotti–Francot 2000 | zbMATH 0948.51009, Geom. Dedicata 79(2) 121–141, doi 10.1023/A:1005169032357 | numerical results on Tallini's parameters (case \|B\| = y^m); two classifications under large groups | VERIFIED |
| Batten–Dover 2001 | zbMATH 1004.51013, SIAM J. Discrete Math. 14(4) 446–457, doi 10.1137/S0895480100338002 | type (1,m+1,n+1) blocking semioval is the triangle example when q²+q+1 is prime or 3·prime; almost all prime powers q ≤ 1024 | VERIFIED (abstract + review). "cap q−1" and "q = 13 covered (183 = 3·61)": VERIFIED (inference) |
| Batten 1991 | zbMATH 0684.51007, Arch. Math. 56(4) 412–416, doi 10.1007/BF01198230 | flag-transitive blocking set ⇒ Baer subplane (PSL(3,q) ⊴ G) or Hermitian unital (PSU(3,q) ⊴ G) | VERIFIED |
| Biliotti–Korchmáros 1991 | zbMATH 0742.51006, Mitt. Math. Sem. Giessen 201, 35–38 | Σ e_i² = q+v; e_j = 0 ⇒ u ≥ 1+(1+q)/√q; e_j = 1 ⇒ u ≥ 1+q/(1+√q); U contains no line | VERIFIED |
| same | | "blocking examples for **every** q ≤ 37 with q²+q+1 not prime" | UNVERIFIED: the review says only "For q ≤ 37, with q²+q+1 not prime, blocking sets U are found"; it does not say for every such q |
| same | | "line loads of U are the e_i, so cap(U) = max e_i ≥ √((q+v)/u)" | VERIFIED (inference): the line D+t meets U = uZ in #{d : d ≡ −t mod u} = e_{−t} points; Cauchy–Schwarz gives the bound |
| same | | "earliest published single-Singer-orbit search, before the plasma-ai scan" | UNVERIFIED: the same review cites earlier Singer-subgroup-orbit constructions of sets with few line intersection numbers (Brouwer, Eur. J. Comb. 1 (1980), Zbl 0472.05013; Fisher–Hirschfeld–Thas, Ann. Discrete Math. 30 (1986), Zbl 0589.51020). Say "an early published search", not "the earliest" |
| Cossidente–de Resmini 2008 | zbMATH 1203.51002, Contrib. Discrete Math. 3(1) 47–51, doi 10.55016/ojs/cdm.v3i1.61969 | transitive + co-transitive ⇒ Baer subplane, Hermitian curve, or union of Singer-subgroup orbits | VERIFIED, with a correction: the abstract says the classification is of **minimal** blocking sets in Desarguesian planes; the memo drops "minimal" (the review writes "Singer subplanes", evidently for subgroups) |
| Davydov–Giulietti–Marcugini–Pambianco 2008 | zbMATH 1178.51010, Innov. Incidence Geom. 6–7, 139–151, doi 10.2140/iig.2008.6.139 | second part: Singer-subgroup orbits and their characters (line intersection numbers) | VERIFIED (OpenAlex abstract; the zbMATH review mentions only the arcs and codes) |
| Innamorati 2026 | Mathematics 14(7) 1137, doi 10.3390/math14071137 | minimal blocking sets from unions of smallest Singer orbits; no cap in abstract | VERIFIED |
| Botteldoorn–Coolsaet–Fack 2024 | zbMATH 1533.51005, J. Geom. 115(1) paper 4 (online Dec 2023), doi 10.1007/s00022-023-00702-5 | complete classification, 15,429,238 minimal blocking sets up to PΓL; no cap stated | VERIFIED. The abstract also lists all blocking semiovals of PG(2,9). "Data would give c(PG(2,q)) for q ≤ 9": VERIFIED (inference), since c is attained by a minimal blocking set |
| Botteldoorn–Coolsaet–Fack 2025 | zbMATH 1570.51005 (review withheld), J. Combin. Des. 33(10) 388–398, doi 10.1002/jcd.21995 | all minimal blocking sets of PG(2,11) with nontrivial automorphism group; semiovals listed | VERIFIED. "contains Klein's set (group of order 168)": UNVERIFIED (not in abstract). "thesis Ghent 2025": UNVERIFIED (not re-queried) |
| Szőnyi–Gács–Weiner 2003 | zbMATH 1032.51011, J. Geom. 76(1–2) 256–281, doi 10.1007/s00022-003-1702-2 | survey; final subsection on small planes; cites I–P | VERIFIED (citation via OpenAlex and Semantic Scholar; Crossref has no reference list for it) |
| Gács–Szőnyi 2008 | zbMATH 1185.51011, DCC 47(1–3) 267–287 (online 2007), doi 10.1007/s10623-007-9149-3 | survey; reference list contains ESS, Abbott–Liu, Boros, Béres–Illés, I–P, Kahn 1992/1994, Erdős–Lovász; no cap theorem in review | VERIFIED (Crossref reference list, 91 items) |
| Yi Yu 2026 (three deposits) | Zenodo DOIs 10.5281/zenodo.24803087, .24803080, .24732985 (OpenAlex type preprint; Crossref 404 as expected for DataCite DOIs) | block-design variant of #664 in translation / punctured translation / André planes after deletions; K depends on p (or s), d, ...; no peer review per status note | VERIFIED. "No prime-order content": VERIFIED (inference): the bounds depend on the characteristic, so they say nothing uniform at prime order |
| Héger–Nagy | arXiv:2409.14213 = *Avoiding secants of given size in finite projective planes*, Héger, Nagy; doi 10.1002/jcd.21968 | "published in J. Combin. Des. (2024)" | VERIFIED with a correction: Crossref gives J. Combin. Des. **33** (2025), no. 3, 83–93, online 30 Dec 2024 |

## Derived claims in the memo

* **"Wave-33 Prop. C is already published."** VERIFIED, and more strongly than the memo says. Tallini–Scafati
  gives (n−1) | q, so in a plane of prime-power order q = p^r we have n−1 = p^e and q = p^{r−e}(n−1). The Tallini
  1987 statement in the review ("m = 1 and q = p^k(n−1) ⇒ Baer subplane or unital") then covers Prop. C for
  **all** p and r, not just p ≤ 47, r ≤ 14, and it classifies the sets, not only the parameters. The exact
  hypotheses (k ≥ 1, any plane or only Desarguesian) need the paper.
* **"Prop. C is a special case of Biliotti–Francot 1999."** UNVERIFIED as worded. BF99 gives finiteness for fixed
  m and a list for m ≤ 1000. The review does not say whether the m = 1 list has non-standard entries with
  (n−1) | q. Cite Tallini 1987 as the source of Prop. C and BF99 for the general (m,n) finiteness.
* **"Two-valued bounded-cap blocking sets exist in at most finitely many prime-power planes."** VERIFIED
  (inference), read as "for each fixed cap C". Then m < n ≤ C, standard orders satisfy q = (n−m)² ≤ C², and BF99
  leaves finitely many non-standard q for each m. Not status-changing: #1159 concerns multi-valued sets.
* **"The covering-number thread is closed / no publication states c(PG(2,13)) ≥ 5."** VERIFIED as far as the
  three indexes go (OpenAlex, Semantic Scholar and Crossref agree on the citing works). Wording should stay "not
  found in the sources searched".

## Corrections to apply to memo.md / key_papers.json

1. Biliotti–Korchmáros: drop "every" and "earliest". Cite Brouwer 1980 and Fisher–Hirschfeld–Thas 1986 as earlier
   Singer-orbit constructions.
2. Cossidente–de Resmini: say "minimal blocking sets" (Desarguesian planes).
3. Héger–Nagy: J. Combin. Des. 33 (2025) 83–93.
4. Boros: pages 111–113 (zbMATH) vs 111–114 (citing papers). Note the zbMATH title typo.
5. Prop. C: Tallini 1987 is the primary source and covers all p, r. BF99 is supporting.
6. BCF 2025 "Klein's set" and "thesis Ghent 2025": mark as unconfirmed.
