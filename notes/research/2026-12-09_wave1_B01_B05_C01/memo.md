# Memo: leads B01, B05, C01 (Erdős #1159), 2026-12-09

## Résumé (français)

**Verdict global : aucune des trois pistes ne fait avancer #1159 vers une borne O(1), ni vers une preuve du contraire pour les plans d'ordre premier.** Ce sont deux obstructions, plus un théorème annexe sur une famille de courbes. Tous trois sont mathématiquement corrects d'après les vérificateurs. Aucun n'est un « breakthrough » sur le problème direct.

| Piste | Type | Logique | Calcul | Nouveauté | SOLIDE ? | Avance #1159 ? |
|---|---|---|---|---|---|---|
| B01 (portage GGGKKP, arXiv 2607.05255) | obstruction | holds | flawed (cosmétique) | (B) plausiblement nouveau ; (A),(C),(D) connus/élémentaires | **Non** au sens strict (calcul = flawed) ; solide mathématiquement | Non : ferme une piste |
| B05 (nibble + réparation) | obstruction (Théorème A) | holds | holds | aucune trace trouvée ; note d'Alon non lue | **Oui** | Non : montre que les méthodes génériques ne passent pas sous e·ln q |
| C01 (Question 5.4 d'AGY) | théorème | holds | holds | aucune trace trouvée ; ingrédients classiques | **Oui** | Non : famille de cap Θ(log q) |

- **B01.** Le portage de la machinerie « no-(k+1)-in-line » aux plans projectifs échoue de façon structurelle. Dans la version littérale, le nombre de couplage vaut 1, car deux points sont toujours alignés. Dans la version fidèle (un nombre borné de pinceaux lourds), les charges sur les droites légères suivent Poisson(k), ce qui laisse Θ(q²) droites vides et Θ(q²) droites surchargées. De plus, tout « switch » touche Ω(qt) droites. Le seul défaut du calcul : la tolérance « 0,003 » annoncée est fausse à p=101 (l'écart réel est 0,008). Ça ne change rien au fond.
- **B05.** Le Théorème A est le meilleur résultat du lot. Prenons une sous-famille aléatoire « à la Alon » d'un plan quelconque (incidences gardées avec probabilité ρ). Avec forte probabilité, tout transversal a une droite de charge ≥ (κ(ρ)−o(1)) ln q, et κ(ρ)→e quand ρ→0. Conséquence : la constante e de la borne universelle e·ln q est optimale pour toute méthode qui n'utilise que linéarité, degrés, codegrés et pseudo-aléatoire. Pour faire mieux, il faut les axiomes du plan (deux points ⇒ une droite). C'est un mur quantitatif, pas une avancée. Conjecture annexe : dans PG(2,q), des unions d'images de cubiques donneraient environ 2,41·ln q. Ce serait meilleur que e et qu'Abbott–Liu (2,885), mais toujours en Θ(log q), et la suppression reste à rendre rigoureuse.
- **C01.** Ce lead résout à constantes près le cas gcd(d,q−1)=1 de la Question 5.4 d'AGY : m(q,d)=Θ_d(log q), avec une borne inférieure explicite (≈0,157·ln q pour d=3) et une borne supérieure ≈2/ln(1/D_d)·ln q. C'est publiable comme note (monodromie S_d, Goursat, Weil). Pour #1159 c'est une obstruction de plus (O3), pas un progrès.

**Réponse honnête à la demande (« breakthrough sur 1159 »).** Ce lot ne le donne pas. Ce qu'il apporte, c'est une carte plus nette des murs.
1. Tout argument « générique » (aléatoire, nibble, couplage) est bloqué exactement à e·ln q (B05).
2. Tout portage du type GGGKKP produit des charges poissonniennes (B01).
3. Les familles algébriques restent en Θ(log q) (C01, AGY).

Une borne O(1) sur les plans premiers devrait donc exploiter l'identité de pinceau Σ_{ℓ∋P}|S∩ℓ| = |S| + q·1_S(P), ou une autre propriété globale du plan absente de la famille d'Alon. Inversement, une preuve de « non » devrait passer par une construction (ou un argument) qui *utilise* les axiomes, car la famille d'Alon montre déjà que les axiomes faibles ne suffisent pas.

Publiable : C01 (note seule), B05 Théorème A (note, après lecture de la note d'Alon remark191). B01 est surtout utile en interne, éventuellement en remarque.

---

## English details

Rule applied: a result is **SOLID** only if the logic verdict is `holds` AND the compute verdict is `holds`. Novelty is reported separately and is unknown unless stated otherwise.

### B01: porting the GGGKKP no-(k+1)-in-line machinery (arXiv 2607.05255) to projective planes

**Outcome kind:** obstruction (not a solution of #1159).

**Statement (condensed).** Notation: Π is a plane of order q, N = q²+q+1, M is the incidence matrix with MᵀM = qI+J.
- **(A) Literal port.** Let H have the lines as vertices and the points as edges. H is (q+1)-uniform with codegree 1, but ν(H)=1 and ν(H^(k))=k, while the fractional matching number is N/(q+1) ≈ q. Lemma 2.2's hypotheses also fail (r = q+1 is unbounded, and exp(Δ^γ) → e < e(H)).
- **(B) Faithful port.** Take m fixed heavy pencils. Lemma 2.2 applies. For every outcome of the guaranteed matching, Σ_{light ℓ} C(load ℓ, j) = (1+o(1))(k^j/j!)q² for all j ≤ L. These are Poisson(k) moments. Consequently there are ≥ (e^{−k} − k^{J+1}/(J+1)! − o(1))q² empty lines, and Θ(q²) lines are overloaded (the overload count is asserted, not written out). Deletion cannot repair the empty lines.
- **(C) Switching is global.** If f ≠ 0 has support t and every load change is ≤ D, then at least max(qt/D², t(q+2−t)) lines change.
- **(D) Tight lines.** For cap C = 4: n₁ ≥ (7/12−o(1))q² and n₄ ≥ (1/4−o(1))q². For C = 5: n₁ ≥ (1/4−o(1))q². The inequalities give nothing for C ≥ 6. They check out on Klein (q=11) and Illés–Pisinger (q=13).

**Verdicts.**
- **Logic: holds.** All four parts are correct and use only the plane axioms. Minor points: the repeat count should read O(q^δ), not O(k²) (harmless), and the w_1 definition needs a small fix. Caveats: (C) shows that switching is non-local, but does *not* prove that repair is impossible. The "rigorous for the whole class" claim in the significance section is overstated; only line-vertex encodings with boundedly many heavy pencils are covered.
- **Compute: flawed (cosmetic).** At p=101 the Poisson match is about 0.008, not the claimed 0.003 (at p=211 the claim is right). Everything else was reproduced: the (D) inequalities on six repo cap-4/5 sets, 9000 random tests of (C) with no violation, and the (A)/(B) setup. The mathematics is unaffected.
- **Novelty: holds.** (A) is already in dossier 14 §2 and O1. (C) is a variant of the "exchange footprint" lemma in archive/plasma_identities.md. (D) is the standard-equations technique. **(B), the formal Poisson-load obstruction to the GGGKKP port, was not found anywhere** and is plausibly new.

**SOLID?** No under the strict rule (compute = flawed). The failure is a misreported tolerance, so the obstruction is sound in substance. Fix: restate it as "≈0.008 at p=101, ≈0.003 at p=211".

**Assessment.**
- *Advances #1159?* No. It closes the "pseudorandom matching + deletion + bounded switching" route at the approximate stage, and it makes coupon-collector heuristic O13 rigorous for line-vertex encodings only. It does not move c(PG(2,p)).
- *Publishable?* Not on its own; at most a remark or section in a survey-type note on barriers.
- *Next step.* (i) Generalise (B) to every bounded-uniformity encoding, i.e. "Poisson concentration on test functions of uniformity ≤ L implies (e^{−λ}−o(1))N empty lines". (ii) The only escape is a structured skeleton (O(1) conics or Singer orbits) that leaves o(q²) lines empty, with the random matching run only on those lines. Part (B) predicts this fails unless the skeleton itself is near-blocking, which per AGY needs about log q conics. Low priority.

Evidence: /tmp/claude-0/s/421344227245/scratchpad/atk/B01/pois.py, /tmp/claude-0/s/421344227245/scratchpad/atk/B01/latin.c, /tmp/claude-0/s/421344227245/scratchpad/atk/B01/dl/p.txt, /tmp/claude-0/s/421344227245/scratchpad/atk/ref_B01_1/chk.py.

### B05: nibble / conflict-free matching plus repair

**Outcome kind:** obstruction (Theorem A, with a proof), plus a conjecture about curve unions.

**Statement.**
- **Theorem A.** Let Π be any projective plane of order q. Keep each incidence (P,ℓ) independently with probability ρ, and let A_ℓ be the kept points of ℓ. For every ε > 0 there is ρ₀(ε) such that for every fixed ρ ≤ ρ₀, with probability ≥ 1−N^{−2}, every set S meeting all the A_ℓ has some |S∩A_ℓ| ≥ (e−ε) ln q.
- **Fixed-ρ version (sketched).** The constant is κ(ρ) = x/ρ′, where ρ′ = −ln(1−ρ) and x solves D(x‖ρ) = ρ′. Values: κ(1/2) = 1/ln 2, κ(0.1) = 2.482, κ(0.01) = 2.695, and κ(ρ) → e.
- **Corollary (meta-statement, not a theorem).** No method that uses only linearity, degree, codegree, size and pseudorandomness, plus generic alteration, nibble or repair, can beat e·ln q. In particular B05 as phrased cannot reach o(log q).
- **Conjecture/evidence.** In PG(2,q), unions of random projective images give about 2.41·ln q (cubics) and 2.68·ln q (half-conics), assuming a rigorous deletion step. Without deletion the rigorous values are 2.731 (cubics) and 2.885 (conics), and the conic value equals Abbott–Liu's constant.

**Proof idea.** The events "1 ≤ |S∩A_ℓ| ≤ k−1" depend on disjoint coin sets, so P(S good) = Π_ℓ f(s_ℓ) exactly. Convexity of h1 = −ln(1−(1−ρ)^s), and of h2 by log-concavity of the negative binomial tail, gives a Jensen bound at the mean load. This is compared with ln C(N,m) in three regimes of the mean load: Case 1 by direct comparison, Case 2 by Ash's binomial lower bound with rate D(cρ′‖ρ)/ρ′ → c ln c − c + 1 < 1 iff c < e, and Case 3 by Chernoff.

**Verdicts.**
- **Logic: holds.** Line-by-line check with no gap: independence, convexity and Jensen, counting, all three cases, and the κ numerics. Caveats: the fixed-ρ κ(ρ) is only sketched, the Corollary is informal, and sharpness at e needs ρ → 0.
- **Compute: holds.**
  - κ table recomputed.
  - An independent first-moment check (fm2.py) gives a negative log-expectation below threshold for very large q and a positive one above it, with the worst case at mean load ≈ ln q/ρ′. The o(1) term converges slowly (it is not yet negative at q = 1009).
  - Curve-union constants 2.6796, 2.4051, 2.7307 and 2.8854 = 2/ln 2 reproduced.
  - alter.py gives caps 5/6/6 at p = 13/23/37, and alter_alon gives 3/3/4.
- **Novelty: holds (as far as checked).** No sharp constant was found in the literature: Alon's #664 is stated as "≫ log n", ESS has 2e, Abbott–Liu have 2/ln 2, and AGY have c₀ log q. **Caveat:** Alon's note remark191.pdf could not be fetched (host not allowed), so an explicit constant there is not excluded.

**SOLID?** **Yes**: logic holds and compute holds. Novelty is probable but not confirmed.

**Additional caveat: attribution.**
- The "Heinz e·ln q" upper bound comes from an AI-authored, non-peer-reviewed repo. The peer-reviewed universal constant is ESS's 2e (or e via a cleaner alteration, which is folklore-level).
- The task summary credits ESS with "about e·ln q". This should be reconciled in the dossier.
- Theorem A shows that "e" is the natural barrier for generic methods either way.

**Assessment.**
- *Advances #1159?* Not directly. It is the sharpest statement yet of *why* the problem is hard. It turns O2/O13 and the Alon test (B06) into a quantitative wall exactly at the alteration constant, and it implies that any o(log q) upper bound must use "two points span a line" or "two lines meet". It also corrects O13: the obstacle is the load, not the size, since a set of size 2q can repair everything. It says nothing about the "no" direction for PG(2,p).
- *Publishable?* Yes, as a short note ("the alteration constant e is sharp for linear hypergraphs with plane parameters"), conditional on checking Alon's remark191 and related literature on random linear hypergraphs and discrepancy.
- *Next steps.*
  1. Get access to remark191 to settle novelty.
  2. Make the deletion step rigorous for cubic-image unions in PG(2,q). This needs joint large deviations for the intersection numbers of two intersecting lines and would give c(PG(2,q)) ≤ (2.41+o(1)) ln q, the first constant below e for prime planes. Modest, and still Θ(log q).
  3. Strategically, the most useful product of B05 is the *criterion*: an approach to O(1) is only worth pursuing if it provably fails on Alon's family, i.e. if it uses the pencil identity or the plane's global structure.

Evidence: /tmp/claude-0/s/421344227245/scratchpad/atk/B05/kappa.py, /tmp/claude-0/s/421344227245/scratchpad/atk/B05/curves.py, /tmp/claude-0/s/421344227245/scratchpad/atk/B05/arcs.py, /tmp/claude-0/s/421344227245/scratchpad/atk/B05/nodel.py, /tmp/claude-0/s/421344227245/scratchpad/atk/B05/alter.py, /tmp/claude-0/s/421344227245/scratchpad/atk/B05/alter_alon.py, /tmp/claude-0/s/421344227245/scratchpad/atk/ref_B05_1/fm2.py.

### C01: AGY Question 5.4 (unions of C_α: y z^{d−1} = x^d − α z^d), case gcd(d, q−1) = 1

**Outcome kind:** theorem.

**Statement.** Let m(q,d) be the least |S| such that ∪_{α∈S} C_α(F_q) blocks PG(2,q). D_d is the derangement proportion in S_d.
- **Theorem A.** Assume p > d and any gcd. If q−1 > d(d−2)k(k−1) and q·D_d^k > (2^{dk}−1)(k(d−1)/2+1)(√q+2), then no k-set S blocks. Hence m(q,d) ≥ (1/(2 ln(2^d/D_d)) − o(1)) ln q, which is ≈ 0.157·ln q for d=3 and ≈ 0.112·ln q for d=5.
- **Theorem B.** If gcd = 1 and p > d, then m(q,d) ≤ (2/ln(1/D_d) + o(1)) ln q; for d=3 this is 1.82·ln q. AGY's bound is ≈ 2d·ln q.
- **Corollary.** If gcd(d,q−1) = 1, then m(q,d) = Θ_d(log q). This answers AGY Q5.4 up to constants and makes their Theorem 1.3 effective for this pencil.
- **Conjecture (heuristic).** m(q,d) ~ 2 ln q / ln(1/D_d).

**Proof idea.**
1. Reduce to the condition r_u(w+s) = 0 for all s ∈ S, where r_u counts roots of x^d + ux = t.
2. Choose u so that the critical-value sets CV − s are pairwise disjoint.
3. f_u is a Morse polynomial, so it has monodromy S_d.
4. Goursat plus inertia give the product group S_d^S.
5. Inclusion–exclusion in the binomial basis, then Weil on the fibre-product curves with a tame Riemann–Hurwitz genus bound.

**Verdicts.**
- **Logic: holds.** Every step was re-derived (reduction, good-u count, monodromy, product group, genus bound, error bookkeeping, Theorem B, affine invariance). Caveats: the ρ bound with k=1 in Theorem B is classical (Birch–Swinnerton-Dyer 1959, S.D. Cohen 1970) and must be cited. The "≤ 2 for every d" claim is fine for odd d, which is the only relevant case.
- **Compute: holds.**
  - An independent non-SAT exhaustive search reproduced all exact minima: d=3, p=5..89 gives 3,4,5,5,5,5,5,6,6,6,6,6; d=5, p=7..73 gives 4,5,5,5,5,5,6,6,6,7,6,6,7.
  - The error term was observed ≤ 1.7√q, well within the bound.
  - The main-term ratio N/(qD^k) is 0.85–1.03 at q ≈ 10⁴.
- **Novelty: holds (as far as checked).** No answer to Q5.4 in the gcd=1 case was found: AGY v2, Asgarli's later papers, arXiv and web searches all came up empty. The Semantic Scholar citation check was not possible. The ingredients are classical.

**SOLID?** **Yes**: logic holds and compute holds. It appears novel as an answer to Q5.4.

**Assessment.**
- *Advances #1159?* **No.** Each line meets the union in ≤ d|S| points, so this family has cap Θ(log q). Theorem A is an explicit, quantitative version of obstruction O3 for one algebraic family.
- *Publishable?* **Yes**, as a self-contained short note answering AGY Q5.4. It is the most publication-ready item of the three.
- *Weakness.* The lower-bound constant is meaningful only for astronomically large q.
- *Next steps.*
  1. Improve the constant via the S_d-character expansion of the derangement indicator: d=3 cost 7 → 1 per factor, roughly 0.36·ln q.
  2. Extend Theorem A to unions of arbitrary reflexive curves of degree ≤ d. Project from a generic point; this would give an effective AGY Theorem 1.3 in every degree.
  3. A proper novelty check (Szőnyi, Slavov, Cohen).
  4. A SAT test of the conjecture up to q ≈ 300.

Evidence: /tmp/claude-0/s/421344227245/scratchpad/atk/C01/code/agy_exact.py, /tmp/claude-0/s/421344227245/scratchpad/atk/C01/code/d3.txt, /tmp/claude-0/s/421344227245/scratchpad/atk/C01/code/d5.txt, /tmp/claude-0/s/421344227245/scratchpad/atk/C01/code/check_main.py, /tmp/claude-0/s/421344227245/scratchpad/atk/ref_C01_1/indep.py, /tmp/claude-0/s/421344227245/scratchpad/atk/ref_C01_1/errchk.py, /tmp/claude-0/s/421344227245/scratchpad/atk/ref_C01_0/chk.py.

### Bottom line for the "direct breakthrough" goal

None of B01, B05 or C01 bounds c(PG(2,p)) by O(1), and none proves unboundedness. Together they sharpen the barrier map:
- **Generic methods** (random, nibble, matching, alteration) are capped at exactly e·ln q (B05, Theorem A).
- **Matching-port methods** produce Poisson loads on Θ(q²) lines (B01).
- **Algebraic curve unions** are Θ(log q) (C01, AGY).

Implications for the main attack:
- *For "yes" (bounded).* The construction must exploit the pencil identity Σ_{ℓ∋P}|S∩ℓ| = |S| + q·1_S(P), or another global axiom, and must provably fail on Alon's random subfamily.
- *For "no" (unbounded on primes).* Alon's family already shows that the weak axioms allow Θ(log q). So a lower-bound proof has to identify which consequence of "every two lines meet" survives in PG(2,p) but not in fixed characteristic. Fixed characteristic is bounded because subgeometries and Baer/Hermitian-type structure exist there.

The highest-value follow-up from this batch is B05's criterion used as a filter on the remaining leads, not any of the three results themselves.
