# Memo W3-ratio12: local eigen-data of the Rédei foliation, the dual-Hesse counterexample, and the p_g-route obstruction

Date: 2026-12-10. Scope: Erdős #1159, the core case of planes of prime order p. Repo is read-only; all work was done in the scratch directory `./W3-ratio12/`.

---

## Résumé (français)

**Issue : obstruction / clarification (négatif). Ce lead ne fait avancer ni ne réfute c(PG(2,p)) >= 5.**

Verdicts :
- logique : **holds**
- calcul : **holds**
- nouveauté : **holds** (confiance modérée, avec des réserves)

Le résultat est donc **SOLIDE** au sens du protocole (logique = holds et calcul = holds), après les petites corrections listées plus bas (section « Corrections »).

1. **Théorème 1 (rigoureux).** On connaît maintenant les données propres locales complètes du feuilletage de Rédei sur les droites invariantes l_P, et le fait (ii) est démontré. Au point dual d'une 2-sécante PQ, posons rho_P = phi_P'(t0)/F_P'(t0). Alors rho_P + rho_Q = 1. Le rapport normal/tangent ne dépend que du pinceau des tangentes en P (formule de Lagrange). Aux k-sécantes avec k >= 3, le point est radial.
2. **Théorème 2 (contre-exemple).** C'est l'ensemble dual-Hesse S12 de PG(2,7) : 12 points, cap 4, minimal, s < 2p. Son feuilletage de Rédei est le pinceau de Hesse. Aux 12 points des 2-sécantes le rapport vaut -1, ce qui n'est ni 2 ni 1/2. Cela réfute C2, C1 et la congruence t_{>=3} ≡ 7(s-1)^2 + s (mod p). Cet ensemble est le classique ensemble bloquant minimal sporadique de taille 12 de PG(2,7). La nouveauté se limite à son usage contre nos conjectures internes.
3. **Proposition 3.** L'identité (A) réduite mod p est exactement la formule de Baum-Bott en caractéristique p. La congruence n'était donc que « Baum-Bott + C2 » et n'apportait aucune information indépendante.
4. **Théorème 4 (obstruction).** Les pinceaux nodaux de courbes de degré e donnent des feuilletages p-fermés, non dégénérés, de degré 2e-2 < p, avec chi(O_Y) = 1 + (p-1)(e-1)(e-2)/2, soit environ p^3/8. Il n'existe donc aucune borne générale chi <= (1/36 - eps)p^3. Pour combler la « lacune », il faut exploiter la structure de Rédei (l'arrangement des s droites F_p, H = det(w,v)).
5. **Conjectures (indices seulement).** C2' : le rapport vaut exactement 2 aux points singuliers non rationnels pour cap 4. N : non dégénéré implique p-fermé.

Publiable ? Pas seul. C'est une note technique interne. Le Théorème 1 et le Théorème 4 pourraient figurer dans un futur article sur l'approche par feuilletages, mais seulement si celle-ci aboutit.

Prochaine étape : tenter de prouver C2' ; tester N à p = 13 ; chercher une borne supérieure de chi propre à la structure de Rédei, sinon déprioriser la voie p_g.

---

## English details

### Lead W3-ratio12

**Outcome kind:** obstruction. It contains one rigorous structural theorem, one explicit counterexample, one identification of an identity, and one obstruction to a whole proof strategy.

**Status: SOLID** (logic = holds, compute = holds), subject to the minor fixes the verifiers supplied (see "Corrections").

**Novelty:** holds at moderate confidence for the Rédei-foliation-specific statements. Several ingredients are classical; see the novelty section.

#### Setting

S is a blocking set of PG(2,p) with s = |S| and d = s - p - 1 < p. We use the normalised Rédei data from A03-T3:

- H = prod_{P in S \ Q0} l_P = G(T^p - T) + K(m^p - m);
- v = -K ∂_T + G ∂_m;
- l_P = T + a_P m - b_P.

For P = (a0, b0) we define:

- F_P(t) = prod_{R != P} ((a_R - a0)t + (b0 - b_R));
- phi_P = F_P mod (t^p - t);
- c_P = (F_P - phi_P)/(t^p - t).

**Normalisation assumptions** (implicit in the original statement; added at the verifiers' request):

- Q0 is the vertical point at infinity.
- The line at infinity is a tangent at Q0, so S \ Q0 is affine.
- P has at least one tangent line, so phi_P is not identically 0. This is automatic for minimal sets.
- The ratio formulas in (c) assume phi_P'(t0) != 0, i.e. nondegeneracy.

#### Theorem 1: local data on the invariant lines (rigorous)

**(a)** G|_{l_P} = -phi_P, so v|_{l_P} = -phi_P(t) ∂_t. Also (K_T - a0 G_T)|_{l_P} = c_P, and the cofactor h_P of l_P (v(l_P) = h_P l_P) satisfies h_P|_{l_P} = -c_P.

**(b)** The affine singular points on l_P are exactly the roots tau of phi_P in F_p-bar. At such a root:

- the tangent eigenvalue (along l_P) is -phi_P'(tau);
- the normal eigenvalue is -c_P(tau).

**(c)** Let t0 be a rational root. It is the dual of a secant L through P with k = |L ∩ S| >= 2. Then:

- c(t0) = phi'(t0) - F'(t0);
- phi'(t0) = sum over tangent directions u at P of F(u)/(t0 - u) (Lagrange);
- the normal/tangent ratio is r_P = 1 - F'(t0)/phi'(t0).

Consequences:

- **k >= 3: the point is radial.** F'(t0) = 0 gives equal eigenvalues. A Jordan block is excluded because the same point lies on the invariant lines l_R for every R in L ∩ S, which gives at least 3 distinct eigendirections. (This fix was supplied by both verifiers; the original only argued from F'(t0) = 0.)
- **k = 2 with L = PQ.** Then lambda_Q - lambda_P = F_P'(t0), which is nonzero. Put rho_P = phi_P'(t0)/F_P'(t0); then rho_P + rho_Q = 1 and r_P = 1 - 1/rho_P.
- **C2 at PQ** (ratio in {2, 1/2}) is equivalent to rho_P lying in {-1, 2}.

**Proof.** This is the proof given in the lead.

- (a) Differentiate H = l_P·H_P in T and restrict to l_P. Then divide by t^p - t, which is unique because the degree is d < p.
- (b) Differentiate v along l_P. For the normal eigenvalue use dl∘A = h·dl at a zero of v.
- (c) Use phi(t) = sum_u F(u)(1 - (t-u)^{p-1}) and F = phi + (t^p - t)c.

Both verifiers re-derived every step independently.

**Numerical check.** verify1d.py ran 8714 rational singular-point checks over 128 sets at p = 5, 7, 11, with 0 failures.

**Verdicts:**

- Logic: holds. There are three small omissions (Jordan block, nondegeneracy, normalisation), all fixed above.
- Compute: holds.
- Novelty: no prior source found. The Rédei-foliation framework itself appears to be project-internal.

#### Theorem 2: the dual-Hesse set refutes C2, C1 and the congruence (finite computation plus structure proof)

S12 is the dual Hesse configuration in PG(2,7):

- **Incidences.** 12 points, with 9 four-secants, 12 two-secants and 36 tangents. The counts close up: 9 + 12 + 36 = 57 lines, and 36 + 24 + 36 = 96 = 12·8 incidences. There are no external lines.
- **Minimality.** Each point lies on 3 tangents, so the set is minimal. It has cap 4 and s = 12 < 14 = 2p.
- **The foliation is the Hesse pencil (d = 4 = 2e - 2 with e = 3).** The 2-secant graph splits into 4 triangles. With C_i the product of the 3 dual lines of triangle i, C_j v(C_i) - C_i v(C_j) = 0 holds identically for all 6 pairs.
- **Singular points.** There are 21, all nondegenerate:
  - the 9 four-secant duals are radial, with tr^2/det = 4;
  - the 12 two-secant duals are the nodes of the singular fibres, with linear part x∂x - y∂y, so the ratio is -1 = 6 in F_7. That is neither 2 nor 4 = 1/2.
- **p-closed but not C1.** The foliation is p-closed (v^p ∧ v = 0), but v^p = f·v with deg f = 18, so f is not constant. C1 fails, as it already did for the Klein set.
- **Congruence fails.** t_{>=3} = 9 ≡ 2 (mod 7), while 7·121 + 12 = 859 ≡ 5 (mod 7).
- **Invariants of Y.** Identity (A) gives chi(O_Y) = 7. An independent Jacobi-multiplier count gives p_g = 6. Both agree with Y being birational to the Frobenius base change of the rational elliptic surface Bl_9 P^2, for which chi = p·deg(lambda) - (g - 1) = 7·1 - 0 = 7.

Why this set was missed before: W2's 68-set check used only the cap-5 files g_p7_c5_*.

**Verdicts:**

- Logic: holds. The structure argument via nodes of the pencil is valid.
- Compute: holds. Verifier 2 reproduced everything with independent code on all 30 copies: normalisation, eigen-data, Baum-Bott, the Hesse identity, v^p, and p_g = 6.
- Novelty: the 12-point set is **not new**. It is the classical sporadic size-12 minimal blocking set of PG(2,7), the non-Rédei one; cite Hirschfeld or the PG(2,7) classification. An attribution to arXiv:2507.07673 is unconfirmed and should not be used. What is new is only its use against C2, C1 and the congruence, which are project-internal conjectures, so the refutation has no literature weight.

#### Proposition 3: identity (A) mod p is Baum-Bott

The local term of (A) satisfies p·eps(q) ≡ 2 - q - 1/q (mod p). Also 3(p-1)d(p-d) ≡ 3d^2 (mod p). So reducing (A) mod p gives

sum_x (q_x + 1/q_x - 2) = -3d^2.

There are N = d^2 + d + 1 singular points and tr^2/det = q + 1/q + 2. The identity is therefore equivalent to sum_x tr^2/det = (d+2)^2, which is Baum-Bott.

Under C2, every non-radial term equals 1/2. This forces N_rad = 7d^2 + d + 1 = 7(s-1)^2 + s (mod p), which is exactly the memo's congruence. So the congruence was never independent evidence for C2.

**Numerical check.** Baum-Bott was verified as the trace of tr^2·det^{-1} in F_q[x,y]/(f1, f2), using a random F_{p^4} or F_{p^5} chart. It held on 77 foliations at p = 7, 11, with 0 failures.

**Verdicts:**

- Logic: holds (the algebra was re-derived).
- Compute: holds.
- Novelty: char-p Baum-Bott at nondegenerate points is presumably standard (Grothendieck residues / Euler-Jacobi), but no explicit reference was found. Only the identification "(A) mod p = Baum-Bott" is new, and it is minor.

#### Theorem 4: the general p_g / chi route cannot close the gap (obstruction; standard facts cited)

Take a nodal pencil of plane curves of degree e with 2e - 2 < p. Its foliation is p-closed of degree d = 2e - 2, with e^2 radial points and 3(e-1)^2 nodes of ratio -1. Let g = (e-1)(e-2)/2 be the genus of the fibres. Then:

- chi(O_Y) = 1 + (p-1)g;
- p_g(Y) = (p-1)g;
- q(Y) = 0.

**Proof sketch** (from the lead, as tightened by the verifiers):

- Y is birational to the Frobenius base change S' of the fibration S = Bl_{e^2} P^2 -> P^1.
- S' has A_{p-1} points over the nodes and 1/p(1,1) points over the base points. Both are rational singularities, so chi and p_g are birational invariants here.
- Relative duality on S gives 1 = deg lambda - (g - 1), so deg lambda = g. On S' this becomes chi(O_{S'}) = p·g - (g - 1).
- The verifiers show that f_*omega_{S/P^1} ≅ O(1)^g:
  - h^0(f_*omega(-1)) = g (plane curves of degree e - 3);
  - h^0(f_*omega(-2)) = 0;
  - alternatively, q(S) = 0 already forces every summand to have positive degree.
  So the "ample Hodge bundle" assumption in the original is not needed: q(S') = 0 and p_g = (p-1)g follow.
- **Remaining cited input:** existence of nodal pencils with reduced nodal fibres for p > 2. Strict Lefschetz is not required.

**Cross-checks:**

- Identity (A), with eps(-1) = 2(p-1)(p-2)/p, reproduces 12(chi - 1) = 6(p-1)(e-1)(e-2) exactly. This is the first independent confirmation of (A) beyond q in {1, 2}.
- Jacobi multipliers give p_g = (p-1)g in all 8 cases (p,e) in {(7,3), (7,4), (11,3), (11,4), (11,5), (11,6), (13,4), (13,5)}. Verifier 2 independently matched (7,3), (7,4) and (11,3).

**Consequence.**

- Taking e = (p+1)/2 gives d = p - 1 and chi ~ p^3/8.
- Verifier 2's extension covers the whole relevant range. Nontrivial blocking sets of PG(2,p) have d >= ~p/2 (Blokhuis). Pencils with d ~ p/2 still give chi ~ p·d^2/8 >= ~p^3/32 > p^3/36.
- Hence no inequality of the form chi(O_Y) <= (1/36 - eps)p^3 holds for p-closed, nondegenerate foliations of degree < p, even in the degree range where cap-4 sets would live.
- Any contradiction must use the Rédei / line-arrangement structure (H = det(w,v), with s invariant F_p-lines), not just p-closedness and degree.

**Verdicts:**

- Logic: holds, modulo the cited existence of nodal pencils.
- Compute: holds.
- Novelty: the ingredients (Frobenius base change, the Hodge-bundle chi formula, A_{p-1} points) are classical. Using them as an obstruction to this strategy is new framing, not a new theorem. Not yet checked: Hirokado, Ekedahl, and Mendson-Pereira (p-closed foliations and Zariski surfaces). A bound or construction showing p^3/8-type growth may already be there.

#### Conjectures (evidence only; not results)

- **C2'.** For a cap-4 set, at every non-rational singular point of the Rédei foliation the normal/tangent ratio is exactly 2.
  - Holds: 20/20 points of Klein (p = 11), and all such points in the 20 cap-4 sets with p = 7, s = 13.
  - Fails: cap-5 and cap-6 p-closed sets, where ratios 3, 4 and 5 occur.
  - So it may be a genuine cap-4 signature, but the evidence is thin (one class at p = 11, a few classes at p = 7).
- **N.** For a minimal blocking set with d < p, if every singular point is nondegenerate, then the foliation is p-closed.
  - At p = 7: 75/75 nondegenerate sets are p-closed, and 147/147 non-p-closed sets have a degenerate point.
  - At p = 11: 73/73 non-p-closed sets are degenerate.
  - Cap 4 does not obviously force nondegeneracy, so N alone does not give a route to p-closedness.

#### Honest assessment

- **Does it advance #1159?** Not directly: there is no new bound on c(PG(2,p)). It does advance the project's *map*:
  - it kills three internal conjectures (C2, C1, the congruence);
  - it shows that the congruence was circular (Baum-Bott + C2);
  - it proves that the generic "bound chi(O_Y)" strategy is dead (Theorem 4);
  - it puts the local eigen-data on rigorous footing (Theorem 1).

  The net effect is to narrow the foliation route to the use of line-arrangement-specific structure.
- **Publishable?** Not as a standalone paper.
  - Theorem 1 and the Theorem 4 obstruction would be reasonable lemmas or remarks in a paper on a Rédei-foliation approach, if that approach yields a positive result.
  - The Hesse counterexample is a classical object and only refutes internal conjectures.
- **Next steps (priority order):**
  1. **Prove or refute C2'.** By Theorem 1, C2' is equivalent to the following at non-rational roots tau of phi_P:

     sum_u (e_u - 1/2)/(tau - u) = c'(tau)/c(tau), where e_u = k_u - 1 lies in {0,1,2,3}.

     Look for a polynomial identity mod (t^p - t) for F_P = prod (t - u)^{e_u} when the loads are capped at 4. Test it on Klein (p = 11) and on any new near-cap-4 data at p = 13.
  2. **Test N at p = 13** using IP24 and the cap-5 data.
  3. **Compute chi(O_Y) for Rédei-type p-closed families** (projective triangles, etc.) and check whether chi/(p d^2) stays below the pencil value 1/8. Identify which feature of the s-line arrangement depresses chi. If no such feature appears, deprioritise the p_g route.

#### Corrections to carry into any write-up

1. In the k >= 3 radiality argument, cite ≥ 3 invariant lines through the point, which excludes a Jordan block.
2. State the normalisation, the "P has a tangent" condition and the nondegeneracy assumptions explicitly.
3. Replace "Hodge bundle ample (assumed)" with the proof that f_*omega ≅ O(1)^g (or that q(S) = 0 forces positivity).
4. State the obstruction for d ~ p/2 as well (chi ≳ p^3/32), not only for d = p - 1.
5. Attribute the 12-point set to the classical PG(2,7) classification (Hirschfeld), not to arXiv:2507.07673.

#### Evidence files

Lead scripts and data, in `./W3-ratio12/`:

- core.py, verify1d.py, c2scan.py, eigs.py
- hesse7.json, hessepencil.py, misc.py
- bb.py, degscan.py, nonrat.py, nr2.py
- pencil.py, fint.py, fibres.py, ptri.py
- w2/ident.py

Verifier 2's independent recomputation, in `./ref_W3-ratio12_1/`:

- chk.py, chk2.py, pg.py, pen.py

Related memo: `./memo_W2-pclosed-test_W2-pclosed-proof.md`

Total CPU is about 5 minutes for the lead, plus the verifiers' reruns; within budget.
