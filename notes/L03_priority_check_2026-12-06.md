# L03 priority check: Lemma Delta vs Adriaensen-Szőnyi-Weiner, arXiv:2411.19201 (2026-12-06)

All checks recorded here were done by software agents: two independent reader agents and one reconciling
agent (this note). No human expert has checked the result. Nothing here is a referee report.

## Verdict

- (a) G_m / weighted Rédei identity (Lemma Delta step (i)): **not contained** in arXiv:2411.19201v3.
- (b) Step (ii), squarefreeness of G (and the discriminant count (iii)-(v) and inequality (Delta) built on it):
  **not contained**, and not an immediate consequence of any result stated in the paper.
- Both readers reached this verdict independently, and it agrees with the earlier agent check of the LaTeX
  source (notes/workflow_2026-12-05/README.md, L03 section; PRIOR_ART.md, the Lemma Delta (ii) entry).
- This verdict means only "not found in this one paper (arXiv v3)". It is not evidence of novelty.

## What was read

Source paper: S. Adriaensen, T. Szőnyi, Zs. Weiner, "Multisets with few special directions and small weight
codewords in Desarguesian planes", arXiv:2411.19201 [math.CO]; v1 28 Nov 2024, v2 3 Dec 2024, v3 5 Dec 2024
(dates from the arXiv abstract page). The abstract page gives the related DOI 10.1007/s10623-025-01777-8
(Des. Codes Cryptogr.). The published version was not read: doi.org was refused by the network proxy.

- Reader 1 (agent): full text of the v3 PDF (25 pages) via pdftotext, all sections and the reference list.
  Searched for rédei/redei, discrimin, squarefree/square-free, repeated, multiple root, resultant, derivative,
  Hensel, Gauss, irreducible, separable, blocking.
- Reader 2 (agent): the same PDF, read in full from the end backwards (all numbered statements 1.1-1.22,
  3.1-3.9, 4.1-4.10, 5.1-5.5, 6.1-6.3). Searched for square/squarefree, discrimin, resultant, separab,
  Hensel, multiple root, repeated, derivative, irreducib, gcd. Only hit: the unrelated phrase "square of a prime".
- Reconciler (this note): fetched the v3 PDF again with curl. It is byte-identical to the readers' copy
  (md5 77e220e68a4a92502fddeb6441a6e725). I re-read Section 1.1 (Definitions 1.4-1.5, Result 1.6, Theorems
  1.7-1.9), Proposition 3.6 and the proof of Theorem 1.7, Corollary 3.8 with its proof, Remark 3.9,
  Proposition 1.22, the start of Proposition 6.3 and the reference list. A search of the full text for
  discrimin, squarefree, square-free, resultant and Hensel gives 0 hits. "Rédei" occurs only in the
  introduction (history, and the sentence quoted below) and in "Rédei type" blocking sets (Section 3.3,
  Corollary 3.8). No product of linear forms (a Rédei product) is written anywhere in the paper.
- Repository side: paper/paper.tex lines 343-447 (Lemma P, Lemma Delta with proof (i)-(v), the Literature
  paragraph, Theorem thm:poly).

Scratch copies (not part of the repo): /tmp/claude-0/s/421344227245/scratchpad/l03/dl/paper.pdf,
/tmp/claude-0/s/421344227245/scratchpad/l03/dl/paper.txt,
/tmp/claude-0/s/421344227245/scratchpad/l03/recheck/v3.pdf.

## Lemma Delta, the parts checked

- (a) Step (i): with A = S minus l_inf (|A| = p+e) and M = {m : (1,m,0) not in S},
  R(X,m) = prod_c (X-c)^{n_m(c)} = (X^p - X) Q_m with Q_m = prod_c (X-c)^{e_m(c)}, e_m(c) = n_m(c) - 1;
  the truncation G(X,Y) = sum_{j<=e} (-1)^j sigma_j(Y) X^{e-j} satisfies G(X,m) = Q_m for all m in M.
- (b) Step (ii): G is squarefree in GF(p)[X,Y], from cap 4 (e_m(c) <= 3), minimality and s < 3p+3-2w,
  by cases h >= 2 (double count) and h = 1 (common point Q_0). Steps (iii)-(v) then bound
  deg Disc_X G <= e(e-1) and ord_{Y=m} Disc_X G >= sum_c (e_m(c)-1)_+, which gives (Delta).

## Verbatim statements from arXiv:2411.19201v3 (numbering of the compiled v3 PDF)

Section 1.1, after Result 1.6 (the paper's stated choice of method):
> "The original proof uses the so-called Rédei polynomial, which encodes the size of S ∩ ℓ for a line ℓ as the
> multiplicity of certain roots. We will prove that this proposition extends to our more general setting, by
> encoding intersection sizes in an additive instead of multiplicative way. Although the use of the Rédei
> polynomial extends to our setting, the additive approach avoids the use of more advanced results such as the
> Newton identities, and highlights the connection with coding theory."

Definition 1.4:
> "Let M be a multiset in AG(2, q). We say that the direction (d) ∈ Fq ∪ {∞} is modularly equidistributed, or
> simply mod-equidistributed, if every line with slope d contains the same number of points of M modulo p. If
> (d) is not modularly equidistributed, we call it modularly special or mod-special."

Definition 1.5:
> "Consider a multiset M of points in AG(2, q), with q = p^h and p prime. For each direction (d) ∈ Fq ∪ {∞},
> define the projection function pr_{M,d} of M from (d) as the function Fq → Fp, which maps b ∈ Fq to the
> number of points of M on the line Y = dX + b, or the line X + b = 0 if d = ∞, reduced modulo p. [...]"

Theorem 1.7:
> "Let M be a multiset of points in AG(2, q) determining k ≥ 2 mod-special directions. Then for every direction
> (d), deg pr_{M,d} ≤ k − 2."

Theorem 1.8:
> "Let M be a multiset of points in AG(2, q), with q = p^h and p prime. Then M has either 0 or at least
> q/p + 2 mod-special directions."

Proposition 3.6 (the only multivariate polynomial attached to a multiset in the paper):
> "F_M(T, D, B) = Σ_{(x,y)∈M} 1 − (yT − (Dx + B))^{q−1} − Σ_{e∈E} r_e (1 − (D − eT)^{q−1})."
> "Then for d, b ∈ Fq, F_M(1, d, b) = pr_{M,d}(b) if d ∉ E, 0 if d ∈ E; F_M(0, 1, b) = pr_{M,∞}(b)."

Proof of Theorem 1.7 (the interpolation step):
> "By Proposition 3.6, we have F_M(1, d, B) ≡ 0 when (d) is a mod-equidistributed direction, since
> deg_B F_M ≤ q − 1. Note that there are q + 1 − k such directions, implying f_i(D) ≡ 0 for i < q + 1 − k and
> hence deg F_M(1, d′, B) ≤ k − 2."

Corollary 3.8 (closest statement to Lemma Delta):
> "Let M be a minimal weighted n-fold Rédei type blocking set in PG(2, q), q = p^h, h ≥ 1 and n < q, and let ℓ
> be a Rédei line of M. (1) If ℓ meets M in at most q/p + 1 different points, then M intersects every line in
> n mod p points. (2) If h > 1 and ℓ meets M in fewer than np + 1 different points, then M is the union of n
> not necessarily distinct lines."

Remark 3.9:
> "Similar results were obtained in [FSSW08, Theorem 2.13, Proposition 2.15]. But in Corollary 3.8, (1) also
> applies for relatively large n, and in (2) we have a different condition to ensure that M is the weighted sum
> of lines."

(pdftotext renders q/p as "pq"; the fraction is q/p.)

## Reasoning for the verdict

(a) G_m identity. The paper never writes the Rédei product prod (X - b + mY) or the factorisation
(X^p - X) Q_m. It says it replaces the multiplicative encoding (root multiplicities) by an additive one,
F_M and pr_{M,d} mod p. The data are related, since pr_{A,m}(c) = n_m(c) mod p, and the proof of Theorem 1.7
has the same shape as step (i) (expand in one variable, coefficient degree <= index, vanishing at many
directions). But neither the identity R(X,m) = (X^p - X) Q_m nor the truncation G appears. The credit for (i)
stays as paper.tex has it: the reduced Rédei polynomial, Weiner [We04] / Szőnyi-Weiner [SzW19], and the
plasma lead.

(b) Step (ii). The paper contains no statement about squarefreeness, irreducible factors, discriminants,
resultants, separability, Hensel lifting or repeated roots, and no hypothesis bounding line intersections
(caps or arcs). Its framework also says nothing useful in the Lemma Delta setting. For 1 <= e <= p-2, each
line y = mx + c (m in M) meets A in 1 to 4 < p points, and these counts sum to p + e. They cannot all be
congruent mod p, since then they would be equal and their sum a multiple of p. So every m in M is
mod-special, k >= p+1-w, and Theorem 1.7 gives only deg pr <= p-1-w. Corollary 3.8 has different
hypotheses: a Rédei line with exactly nq affine points (e = 0 here) and at most q/p+1 distinct points on it.
Its conclusion is a mod-p or union-of-lines statement, not a multiplicity statement.

## Reconciliation of the two readers

The verdicts, the closest statement (Corollary 3.8) and the reasons agree. Neither reader contradicts the
other on any fact. Their side remarks differ, and each was checked against the PDF:

1. Numbering. Reader 2 notes that the earlier note (notes/workflow_2026-12-05/README.md, L03) calls the
   Rédei-type corollary "Cor. 3.9" (inferred from LaTeX counters). The compiled v3 PDF has **Corollary 3.8**;
   3.9 is the Remark that follows. Confirmed. Any text copying "Cor. 3.9" should say Corollary 3.8.
2. Citation of SzW19. Reader 1 notes that ASW cite the Szőnyi-Weiner stability paper as [SW18], J. Combin.
   Theory Ser. A 157 (2018) 321-333, while paper.tex \bibitem{SzW19} gives only arXiv:1901.09649 under a 2019
   key. Confirmed from the ASW reference list. Reader 2 adds that ASW cite [SW18] only for codeword results.
   Confirmed: ASW cite it only in Result 1.14 ([SW18, Theorem 4.3]), Result 1.17 ([SW18, Theorem 4.8,
   Corollary 4.10]) and Result 5.1 ([SW18, Theorem 4.2, Corollary 4.9]), never for the resultant lemma
   (Result 2.1). The two remarks are consistent. The journal data come from ASW's reference list only and
   were not checked against the journal. A 2018 volume for a paper with a 2019 arXiv number is unusual, so
   the data should be checked before they go into paper.tex.
3. Weiner 2004 ([We04]) is not cited by ASW (Reader 2). Confirmed: it is not in their reference list.
4. Reader 1 remarks that ASW's multisets carry multiplicities on points, whereas in Lemma Delta A is a set and
   the multiplicities are root multiplicities (line intersection sizes). So calling the weighted Rédei product
   "a multiset statement" (research brief) fits only loosely. This is a wording point, not a disagreement.

## Consequence for paper.tex

- Keep the present wording of the Literature paragraph: "We could not find step (ii) or the resulting
  inequalities for cap-4 sets in the sources we searched, and we make no claim of novelty." Do not write
  "new", "first" or "novel" for step (ii), for (Delta), or for the G_m identity unless a human expert in the
  area confirms it. The checks so far are agent readings of a limited set of sources.
- Steps (i) and (iii)-(v) remain credited as the reduced Rédei polynomial and a variant of [We04] Lemma 3.4 /
  [SzW19] Result 2.1 and Remark 2.4.
- Optional: one sentence naming ASW as related work that does not contain (ii), e.g. "Adriaensen, Szőnyi and
  Weiner (arXiv:2411.19201, Theorem 1.7 and Corollary 3.8) bound the degree of the projection function for
  multisets and treat weighted Rédei-type multiple blocking sets, encoding line counts additively mod p; they
  do not use the Rédei product or squarefreeness of G." Use Corollary 3.8, not 3.9.
- Optional, after checking: add the journal data of the Szőnyi-Weiner stability paper to \bibitem{SzW19}.
- PRIOR_ART.md and notes/RESEARCH_BRIEF_2026-12-05.md (L03) can record that the PDF of v3 has now been read
  twice more by agents, with the same verdict. This note does not edit them.

## Not checked

- The published Des. Codes Cryptogr. version (doi 10.1007/s10623-025-01777-8); the proxy refused doi.org.
- Other papers by these authors, and other sources beyond this one paper.
- Whether [We04] Lemma 3.4 itself states (ii) or something equivalent (that paper was not read here).
