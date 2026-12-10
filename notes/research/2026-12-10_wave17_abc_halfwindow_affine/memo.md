# Memo W17: abc, half-window, affine (Erdős #1159, lead A03 and its affine variant E03)

Date: 2026-12-10. Status: internal working memo. The repo was only read; nothing was committed and nothing was posted.

---

## Résumé (français)

**Bilan global : aucune des trois pistes ne fait avancer #1159.** Aucune ne prouve A03 (pas d'ensemble bloquant à cap 4 dans PG(2,p) pour p grand), même partiellement dans la fenêtre s ≈ 2p. Les trois produisent surtout des **obstructions** bien documentées. Elles produisent aussi quelques petits résultats exacts, en partie déjà connus dans le projet.

| Piste | Type | Logique | Calcul | Nouveauté | SOLIDE ? |
|---|---|---|---|---|---|
| W17-abc | obstruction | tient | **défaillant** (écarts mineurs) | non trouvée (P1/P3 classiques) | **non** (au sens strict) |
| W17-halfwindow | théorème partiel + obstruction | tient | tient | **connu** (paper.tex, Lemme Δ (ii)) | oui, mais **déjà dans le papier du projet** (W17 n'ajoute qu'une petite extension) |
| W17-affine | théorème partiel | **défaillant** (3 lacunes réparables) | tient | en partie nouveau, en partie E01 | **non** au sens strict ; le noyau devient SOLIDE une fois les corrections faites |

- **W17-abc.** Mason–Stothers et ses variantes (Davenport, Brownawell–Masser/Voloch) ne donnent rien. L'identité bloquante λ^{p-1} − μ^{p-1} est *exactement* le cas d'égalité de Mason en caractéristique p. Sur la courbe de Rédei, abc n'est qu'un Riemann–Hurwitz affaibli, qui bute sur la **barrière 2/3** (s ≥ 5p/3 − O(1), alors que la fenêtre est s ≈ 2p). Les mathématiques sont saines. Le vérificateur de calcul a trouvé trois écarts :
  - un pourcentage faux à p = 5 (75–77 % et non « environ 67 % ») ;
  - une raison fausse dans une remarque (« p triangulaire ») ;
  - une couverture surestimée à p ≥ 11 (un seul ensemble cap-4 à p = 11).
  
  À classer dans une note « barrières ». Pas publiable seul. **Abandonner A12.**
- **W17-halfwindow.** Le « Théorème 1 » (G sans facteur carré pour s ≤ 2p ; structure G = A·B² pour s ≤ 3p) est correct et vérifié numériquement (environ 8 400 couples ensemble/tangente). **Mais l'étape (ii) du Lemme Δ de paper.tex le prouve déjà**, sans Homma–Kim, pour e ≤ p−2 (soit s ≤ 2p−1 pour une tangente) **sous l'hypothèse de minimalité**. Apport réel de W17 :
  - le cas limite s = 2p ;
  - l'absence d'hypothèse de minimalité ;
  - la description du cas B ≠ 1.
  
  La partie utile est négative. « Lemme A gradué » et « Corollaire B » sont morts. Le décompte par discriminant laisse un jeu d'environ p²/3 dans la demi-fenêtre [2p − 2√p, 2p]. Signalement à reprendre : l'« exactitude » de W16 Prop C échoue à d = p−1.
- **W17-affine.** On obtient c_aff(AG(2,q)) = 2,3,3,4,4,4,4 pour q = 2..9, avec des preuves humaines pour les bornes inférieures (dont une jolie parité à q = 5) et des témoins revérifiés. On obtient aussi une fenêtre exacte pour cap 4, un lemme de correspondance (le cap C projectif équivaut au problème affine avec une classe parallèle relâchée) et des exemples cap-4 de taille Jamison 2p−1 à p = 5 et 7. Lacunes réparables :
  - « type (1,4) n'existe jamais » n'était vérifié que pour 3^1..3^4 (preuve générale ci-dessous) ;
  - la borne de Jamison est propre au cas désarguésien ;
  - c_aff ≤ c+2 ne vaut que dans PG(2,q).
  
  c_aff(AG(2,11)) et c_aff(AG(2,13)) restent ∈ {4,5}. Point clé : **résoudre le cap 4 affine ne donnerait PAS c(PG) ≥ 5.** C'est un problème frère, pas une réduction.

**Prochaine étape recommandée.** Une seule piste reste ouverte : contrôler la partie **non rationnelle** de Disc_T(G), de degré total environ p²/3, en la reliant au feuilletage p-fermé ou au polynôme H. C'est la seule voie identifiée qui pourrait franchir la barrière 2/3. Par ailleurs, trancher c_aff(AG(2,11)) par découpage SAT avec DRAT vérifié (calcul, faible valeur théorique).

---

## English details

Common setting: S is a cap-4 blocking set of PG(2,p) (every line meets S in 1..4 points), |S| = s, and the line ℓ∞ is tangent to S at P0. G_m(T) = ∏_c (T−c)^{x_{m,c}−1} is the reduced Rédei factor of degree d = s−p−1 = p + O(√p). Counting confines s to the window 2p + 2.5 ± √(6p + 2.25).

Rule applied: a result is **SOLID** only if both logic = holds and compute = holds.

### 1. W17-abc (lead A12: Mason–Stothers on near-cube Rédei factors)

**Outcome kind:** obstruction. A03 is not proved.

**Statement (condensed).** Every abc-type identity the configuration naturally provides satisfies its Mason–Stothers or Davenport bound with room to spare.
- **(P1) Pencil identity.** The blocking identity in a pencil reduces to λ^{p−1} − μ^{p−1} = ∏(λ − tμ). That identity is the equality case of char-p Mason for forms split over P¹(F_p), so it leaves no slack to exploit.
- **(P2) Three-term relations among the G_m.** A coprime relation forces Σ e_{m_i} ≥ 6, where e_m = 2t₂(m) + t₃(m). This is useless for two reasons: the average of e_m is at most about 6, and dependent triples essentially never occur.
- **(P3) Lemma D_k (Davenport type).** (k−1)n + 1 − deg rad G − γ ≤ deg(G − P^k) ≤ (k−1)n − 1. The data sit at the generic upper end, so no contradiction can come from this.
- **(P4) n ≥ 4 terms.** The Brownawell–Masser and Voloch bounds become vacuous.
- **(P5) Meta-obstruction.** abc on the Rédei curve is Riemann–Hurwitz restricted to three fibres. Even full RH over all p fibres gives only (2/3)(pd − E) ≤ d² − d, i.e. s ≥ 5p/3 − O(1). This is the same 2/3 barrier W16 found.

**Verdicts.**
- **Logic: holds.** Every step checks, including Lemma D_k and P5 (RH with different ≥ e−1, δ ≥ r(r−1)/2, and the reducible case). Nits:
  - "p triangular" is misworded;
  - "average e ≈ 6" is really "≤ about 6";
  - for Voloch, n < p is necessary, not sufficient;
  - P4 constants are rough;
  - a non-reduced G is not handled in P5.
- **Compute: flawed** (strict mismatch rule).
  1. The p = 5 share at the upper bound is 75–77 %, not the claimed "about 67 %".
  2. The side-remark reason is wrong: 24q + 9 = k² forces 3 | q, with q = 3·(triangular). The conclusion (only p = 3 among primes) still stands.
  3. The cap-4 coverage at p ≥ 11 is a single set at p = 11. "501 sets at p = 5, 7, 11" overstates it; the split is 200 / 300 / 1.
  
  Everything else reproduced: rank of {G_m} ≈ min(p, d+1); dependent triples only at p = 5, 7, each with a huge gcd; 0 violations of Lemma D₃; D₄ slack up to 25 at p = 29.
- **Novelty: holds.** No source links abc/Mason to Rédei or blocking data, or gives the cap-4 RH barrier. P1 and P3 are classical or folklore. P5 is in substance the project's own W16 barrier.

**SOLID?** No: compute is flawed. The mismatches are cosmetic and do not touch P1, P2, P3 or P5, so the obstruction itself is reliable.

**Assessment.**
- Does it advance #1159? No. It closes A12 and explains why: the blocking data is the tight case of abc, and abc on Γ is weaker than RH, which itself stops at 5p/3.
- Publishable? Not alone. At most a paragraph in a "barriers" note.
- Next step: drop A12. The only abc idea not yet excluded is a rational function on Γ (or on Γ_α: G + αH = 0) with three fibres all dominated by triple contacts. Test numerically whether such a function exists before investing; the heuristic says none does.

### 2. W17-halfwindow (closing A03 on s ∈ [2p − 2√p, 2p])

**Outcome kind:** partial theorem, mostly an obstruction. No part of the window is closed.

**Statement (condensed).**
- **Thm 1.**
  - (a) If s ≤ 2p, then G is squarefree in F_p[T,M] for every choice of (P0, ℓ∞).
  - (b) If s ≤ 3p, then G = A·B², where B is a product of parallel F_p-lines whose centres Q_i ∈ S have only 3- and 4-secants (other than Q_iP0), and s ≥ 2p+1 when B ≠ 1.
  - The proof uses Homma–Kim for factors of degree r ≥ 2 and a pencil count at the centre for r = 1.
- **Cor. 2.** "Graded Lemma A" (many near-cube fibres ⇒ a global cube factor) is refuted, because the global cube part of G is trivial for s ≤ 2p. A dichotomy c ≤ 3 or c ≳ (2p − 10)/3 holds for s ≤ 3p.
- **Prop. 3.** All the fibre-collision accounting collapses to one inequality: (2dp − 2t₂′ − t₃′)/3 ≤ Σ_{m∈F_p} ord_m Disc_T G ≤ d(d−1). It gives a contradiction only for s ≲ 5p/3. In the half window the slack is about p²/3 (heuristic estimate). Stöhr–Voloch is weaker still (a 1/2 barrier).
- **Prop. 4.** Corollary B (clean outside points) is nearly vacuous: it needs 3 | d, and it loses a factor of about p. Data: at most 3 clean points on a tangent against the allowed d = 9 at p = 11.

**Verdicts.**
- **Logic: holds.** Thm 1(a), Thm 1(b) and Prop 3 are correct. Fixes needed:
  - the pencil sums are upper bounds (≤ d, resp. ≤ s−2), not equalities, so the B ≠ 1 conclusion sharpens to s ≥ 2p+2;
  - D′ ≤ 3p + O(1), not < 3p;
  - the c ≤ 3 branch of Cor 2 is only a sketch, and it is vacuous anyway, since c ≥ d/2 contradicts Blokhuis' bound s ≥ 3(p+1)/2;
  - "tame Dedekind since c < p" should be replaced by "different ≥ e−1", which holds in general.
- **Compute: holds.** Independent re-implementation on about 8,400 (set, tangent) pairs (all 501 repo cap-4 sets plus the Klein set), no mismatch:
  - squarefreeness for s ≤ 2p;
  - Klein: Σ ord Disc = 58 against d(d−1) = 72;
  - the W16 Prop C exactness failure at d = p−1 (12 vs 7 at p = 5; 22 vs 19 at p = 7) is reproduced;
  - the clean-point maxima match.
  
  One subtlety: for s > 2p, G is not unique. Another admissible G has a square factor (T+2)² in 2 cases. Both match Thm 1(b) exactly, so the theorem stands, but "G squarefree every time" depends on which G is chosen.
- **Novelty: known.** paper/paper.tex, Lemma Δ ("discriminant"), step (ii), already proves G squarefree, more elementarily (double counting instead of Homma–Kim). Steps (iii)–(v) of the same lemma already contain the discriminant inequality of Prop 3, credited there as a variant of Weiner (FFA 2004, Lemma 3.4) and Szőnyi–Weiner (arXiv:1901.09649).
  
  Correction to the novelty verifier, from my reading of the lemma: its hypotheses are 0 ≤ e ≤ p−2 (for a tangent, s ≤ 2p−1) **and minimality** of S (used in the h = 1, Q0 ∈ S case). So it is not "stronger, up to s ≤ 3p" as the verifier stated. Relative to Lemma Δ, W17 adds three small things:
  - the edge case s = 2p (d = p−1);
  - no minimality assumption;
  - the explicit description of the non-minimal case B ≠ 1.
  
  W17's claim that it "fills a gap W16 flagged" is wrong. The W16 memo's flag (line 79) was a bookkeeping error, since the paper already had the result. Outside the project, squarefreeness is still "not found in sources searched" (PRIOR_ART.md passes 5 and 7).

**SOLID?** Yes on logic and compute, but the core content is **prior work in the project's own paper**. Only the minor extensions above are new.

**Assessment.**
- Does it advance #1159? No. Its value is negative and clarifying:
  - near-cubeness lives only fibre by fibre (vertical flexes), never globally;
  - counting those flexes is exactly the discriminant / 2/3 barrier, with about p²/3 slack in the half window;
  - the route recommended to the workflow (graded Lemma A, double-counting Corollary B, budget Σ deg V_m) is closed.
- Publishable? No. At most a remark extending Lemma Δ (ii) to s = 2p and to non-minimal sets.
- Next steps:
  1. The one live question: bound the non-rational part E(M) of Disc_T(G), of degree about p²/3, using the p-closed foliation (s < 2p) or H in R = (T^p − T)G + (M^p − M)H. A bound deg E < p²/3 − Cp would close the half window.
  2. Correct the W16 Prop C exactness claim at d = p−1, and the W16 memo flag.
  3. Cite Lemma Δ instead of presenting Thm 1 as new.

### 3. W17-affine (lead E03: c_aff(AG(2,q)))

**Outcome kind:** partial theorem.

**Statement (condensed).**
- **(A) Exact values.** c_aff = 2, 3, 3, 4, 4, 4, 4 for q = 2, 3, 4, 5, 7, 8, 9. Lower bounds have human proofs; witnesses are independently verified.
  - c_aff(AG(2,11)), c_aff(AG(2,13)) ∈ {4,5}: cap-5 witnesses exist; cap 4 is undecided after about 12 + 10 CPU-min of SAT.
  - Heuristic witnesses give ≤ 5 for p = 17, 19 and ≤ 6 for p = 23, 29, 31.
- **(B) Counting.** Σ(i−1)(C−i)t_i = −s² + (Cq + C + 1)s − C(q² + q) ≥ 0.
  - C = 3 is impossible for q ≥ 6. A parity argument kills q = 5.
  - C = 4: 2(t₂+t₃) = 6q + 25/4 − (s − 2q − 5/2)², so t₂ + t₃ ≤ 3q + 3.
- **(C) Correspondence lemma.** Projective cap C is the affine problem with one relaxed parallel class (which may contain empty lines). Hence c(PG) ≤ c_aff + 1 in every plane.
- **(D) Obstruction.** Cap-4 affine blocking sets of the exact Jamison size 2p−1 exist at p = 5 and 7. A "Jamison stability" statement strong enough to force a 5-point line is equivalent to c_aff ≥ 5, so it is circular.

**Verdicts.**
- **Logic: flawed** (repairable).
  1. "Exact type (1,4) never occurs" was justified by checking q = 3¹..3⁴, a finite check offered as an infinite claim. A correct general proof: m² = 24q + 25 gives 3 ∤ m, and s = 2q + (5 ± m)/2 ≡ (5 ± m)/2 (mod 3). The condition s ≡ 1 (mod 3) then forces 3 | m, a contradiction. This works for every q.
  2. Jamison's bound s ≥ 2q − 1 holds only for Desarguesian AG(2,q), yet (B) is headed "any affine plane".
  3. c_aff ≤ c + 2 rests on the conic construction of E01, so it is valid only in PG(2,q), not "all planes". Only c ≤ c_aff + 1 is general.
  
  Labels to downgrade to heuristic: "q − o(q) stability refuted by p = 5, 7" (the asymptotic claim cannot be refuted by small cases); "τ(P) − 1 ≈ q/3"; "deg G_m = p + O(√p)".
- **Compute: holds.** Everything recomputed with no mismatch:
  - all witnesses, with GF(4), GF(8), GF(9) rebuilt and the affine-plane axiom checked;
  - brute force over all 2^{p²} subsets confirms no cap-1 set in AG(2,2), no cap-2 set in AG(2,3), no cap-3 set in AG(2,5), and 2,522,200 cap-4 sets in AG(2,5);
  - the orbit counts (4 and 7);
  - Klein loads {1:84, 3:28, 4:21}, with 4 tangents at every point.
  
  DRAT certificates are unchecked, which is harmless because every lower bound has a human proof.
- **Novelty: holds** (not found). Within the project, part of the content is the wave-1 memo E01: c ≤ c_aff + 1, values at q = 2, 3, 5, 7 by SAT, and c_aff(13) ≤ 5. The type-(1,4) divisibility condition is classical (Tallini Scafati, sets of type (m,n)). Genuinely new:
  - the values at q = 4, 8, 9;
  - the human parity proof at q = 5;
  - the exact cap-4 window and defect identity;
  - the Jamison-size cap-4 examples;
  - the relaxed-class formulation of the correspondence.
  
  The search was not exhaustive: the full Erdős–Silverman–Stein paper and erdosproblems.com were not read.

**SOLID?** Not as written, because logic is flawed. After the three repairs (general type-(1,4) proof; Jamison restricted to Desarguesian planes; c_aff ≤ c + 2 scoped to PG(2,q)), the core (A), (B) and (C) for AG(2,q) / PG(2,q) would be SOLID: logic then holds, and compute already holds.

**Assessment.**
- Does it advance #1159? Marginally, by clarification only. |c_aff − c(PG(2,q))| ≤ 2 shows that boundedness is the same question in both settings. But closing affine cap 4 for large p would give only c(PG) ≥ 3, which is already known; projective cap 4 is a sibling problem, not a consequence. Jamison stability, as proposed, is false for small q and circular for large p.
- Publishable? The exact small values plus the correspondence lemma could fit as a short section or table in the project paper. Not standalone.
- Next steps:
  1. Decide c_aff(AG(2,11)) ∈ {4,5} by splitting each orbit case on s ∈ [21, 33] and on a second 4-line, checking DRAT with drat-trim, and staying within budget. The original run was 60–70 CPU-min against a 40-min budget, which should be avoided.
  2. Treat affine cap 4 and projective cap 4 (one relaxed class) as one family. The bivariate lift W(T,M) of degree about p/3 of the near-cube factorisation is the polynomial-method question. Note, though, that W17-halfwindow shows the *global* cube part of G is trivial, so any such lift must be of a different, non-factor kind.
  3. Drop Jamison stability.

---

## Cross-lead conclusions

1. All three leads hit the same wall. Information visible on F_p-rational fibres (abc, discriminant orders at m ∈ F_p, RH over the p fibres) is bounded by the **2/3 barrier**: it excludes only s ≲ 5p/3, while cap-4 sets live at s ≈ 2p.
2. Combining W17-abc P5 with W17-halfwindow Prop 3 pins the missing input precisely: control of the ~p²/3 degree of Disc_T(G) supported at **non-rational** m. This is the single most concrete open target. No known tool addresses it.
3. Housekeeping:
   - W17-halfwindow Thm 1 should cite paper.tex Lemma Δ (ii); W17 adds only s = 2p and non-minimal sets.
   - The W16 memo's "squarefreeness unproved" flag and its Prop C exactness claim at d = p−1 need correcting.
   - In the W17-affine statement, (B) must be restricted to Desarguesian planes and c_aff ≤ c + 2 to PG(2,q).
4. Nothing here changes the expert lean toward "no" for primes. No new theorem toward #1159 is claimed.

## Evidence files

- W17-abc:
  - ./W17-abc/{a1,a2,a3,run3,run4}.py
- W17-halfwindow:
  - ./W17-halfwindow/{dich,disc,corb}.py
  - independent re-check: ./ref_W17-halfwindow_1/{mine,run1..run4}.py
  - prior work: /home/user/erdos-1159/paper/paper.tex (Lemma Δ "discriminant", lines ~399–452)
- W17-affine:
  - ./W17-affine/ (ag.py, sat_aff.py, verify.py, wit/*.txt)
  - independent re-checks: ./ref_W17-affine_0/chk.py and ./ref_W17-affine_1/{chk.py,bf.c}
- Context:
  - /home/user/erdos-1159/notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/memo.md
  - ./memo_B02_B03_B20_E01.md
  - /home/user/erdos-1159/PRIOR_ART.md
