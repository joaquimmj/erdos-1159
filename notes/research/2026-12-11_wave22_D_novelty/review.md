# Wave 22, lead D (novelty check): adversarial review, 11 Dec 2026

Reviewer scripts and outputs: scratch:w22/D_review/
(myver.py: my own all-lines checker, written independently with numpy; al.py: my own quadratic-residue runs;
stab.py: monomial stabilizer of the p = 41 set; arx.xml, ep.html, epf.html: fetched sources).

## Verdict per claim

| # | Claim | Verdict | Reason |
|---|---|---|---|
| 1 | All 14 witnesses are valid (cap 5 at p = 41 with 99 points; cap 7 at p = 59, 71, 73, 83, 89, 97, 101, 103, 107, 109, 113, 137, 139) | **CONFIRMED** | My own checker plus all three repo verifiers: every line of PG(2,p) meets the set in 1..K points. Histograms sum to p²+p+1. No duplicate points. SHA256SUMS match. Sizes: 99, 195, 189, 252, 304, 285, 237, 327, 315, 381, 399, 381, 438, 453. |
| 2 | p = 41 set is invariant under a group G48 = μ4²⋊C3 that contains the tetrahedral spec | **CONFIRMED** (monomial part only) | Monomial stabilizer in PGL(3,41) has order exactly 48: diag(a,b,1) with a,b in {1,9,32,40} (the 4th roots of unity mod 41) times cyclic C3. Non-monomial elements were not searched, so the full stabilizer may be larger. |
| 3 | With p = 41 the repo now has cap 5 at every prime 13 ≤ p ≤ 43 | **CONFIRMED** | I re-checked one repo witness at each of p = 13, 17, 19, 23, 29, 31, 37, 43 with my checker: all OK. Wave 3 memo line 99 had said "except possibly p = 41". |
| 4 | Previous repo record at p = 41 was cap 6 (A5, wave 3) | **CONFIRMED** | wave3_sporadic_bohr memo, table row "41 \| 6 / 105 \| A5". |
| 5 | Abbott–Liu AL2 values 2h+2 = 12, 12, 14, 10, 16, 14, 14, 12, 16, 14, 22, 10, 12, 12; ≥ 8 under either reading of h | **CONFIRMED** (arithmetic) | Independent recomputation matches (non-residue runs, with or without wrap). With residue runs: min 8 at p = 41, otherwise ≥ 10. The brief's p = 17 → 7 and p = 37 → 9 match neither reading (I get 8/6 and 10/10). So how the brief defines h is still unclear. Whether AL2 is exactly "cap < 2h+3 with h = longest non-residue run" is UNVERIFIED: the definition is second-hand (via Béres–Illés). |
| 6 | Heinz1729 universal explicit bound gives 74–77 at these primes | **CONFIRMED** | ⌈e ln q − ½ ln ln q + 64⌉ (formula as given in dossier 01 line 25) = 74 (p = 41) up to 77 (p = 113, 137, 139). |
| 7 | Béres–Illés 1993: 7 at p = 41, "53–89 → 8" | **UNVERIFIED** | The host was not reachable, and the numbers are second-hand from the brief. The dossier table only says "primes ≤ 89: ≤ 8". The per-prime values were never read. |
| 8 | plasma: Singer single orbit at p = 83 gives cap 8 (index 19); nothing at 41, 59, 71, 73, 89, ≥ 97 | **CONFIRMED in part** | The wave 4 memo records "(83,19) with cap 8". "Nothing at …" relies on an archive copy I did not re-read: UNVERIFIED. |
| 9 | Illés–Pisinger 2001 is unread; Springer is blocked | **CONFIRMED** | link.springer.com redirects to idp.springer.com, which the proxy rejects with 403. |
| 10 | erdosproblems.com/1159: open, last edited 10 April 2026, 1 comment (Zach Hunter, 1 Feb 2026), 0 proof claims, posting suspended | **CONFIRMED** | Fetched today. The page has "Comments (1)", "Proof claims (0)", "last edited 10 April 2026", and the comment is by zach hunter at 15:45 on 01 Feb 2026. The forum says "The ability to post new comments has been suspended". |
| 11 | OEIS has no sequence for c(PG(2,q)) | **CONFIRMED** (weakly) | My keyword searches return nothing relevant. Absence can't be proved this way. |
| 12 | arXiv 2612.09330 (Conant–Freitag–Mubayi–Terry, 6 Dec 2026): every finite partial plane embeds in a finite projective plane; Kantor–Williams semifields of characteristic 2; no bound on c | **CONFIRMED** | The arXiv API abstract and the PDF text say this: "semifield of characteristic 2", "Kantor and Williams". The word "blocking" appears 0 times in the text. |
| 13 | "Bounded local configurations cannot obstruct, as in Lemma LE"; semifield planes of order 2^n as a new test family with "no bound on c in any source" | **UNVERIFIED / interpretive** | The lead flags this as its own reading. No consequence for c follows from the paper. "No bound" is overstated: the universal e ln q + O(1) bound (ESS, Heinz1729) applies to every plane, semifield planes included. It should read "no plane-specific bound". |
| 14 | Sziklai arXiv:2610.30503 and 2610.28002; Low–Schmidt arXiv:2611.20974; Braun arXiv:2106.05908 (q ≤ 31, prescribed automorphisms plus ILP) | **CONFIRMED** | All four exist with matching titles, authors and content (2610.30503: Linearity Conjecture for p^e ≠ 3, 4; 2611.20974: abelian group of order n(n−1) ⇒ Desarguesian; 2106.05908: (n,r)-arcs, q ≤ 31, prescribed automorphisms plus ILP). |
| 15 | The method (prescribed-group search) is known; the specific (group, prime) pairs were not found | **CONFIRMED** (as a "not found" statement) | This is consistent with the sources above. Absence is not proved. |
| 16 | Novelty of the 14 bounds | **UNVERIFIED** (the lead says so correctly) | Illés–Pisinger (annealing, q up to about 600) is unread and could contain caps ≤ 7 or even ≤ 5 at these q. Béres–Illés per-prime tables are unread. |

## Overclaiming check

- The lead does not claim novelty. It writes "not found in the sources we searched (11 Dec 2026)". That is correct.
- All bounds are upper bounds proved by explicit finite certificates (exhaustive line check). No solver verdict is used as a proof, and no lower bound is claimed.
- These are finite data points. They say nothing for or against a bounded c across all planes. The repo heuristic (c ~ 1.05 ln p) predicts about 3.9–5.2 at p = 41..139, so caps 5–7 are consistent with it and are not evidence of boundedness.
- The one wording fix needed is claim 13: "no bound on c in any source" should read "no plane-specific bound".
- The Béres–Illés values (7 at p = 41, 8 for 53–89) are second-hand and should be marked [reported, not read] wherever they appear.

## Overall

No claim refuted. The computational content is solid. Novelty stays open until Illés–Pisinger 2001 (or DIKU TR 97-13) is read for q = 41..139.

The most important surviving fact is c(PG(2,41)) ≤ 5, from an explicit 99-point set with monomial stabilizer μ4²⋊C3 of order 48. It is checked by four independent programs. With it, the repo now has explicit cap-5 witnesses at every prime 13 ≤ p ≤ 43.
