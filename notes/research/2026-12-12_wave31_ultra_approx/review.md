# Adversarial review — W31-ultra-approx (ultraproducts, approximate stabilisers)

Scope: `memo.md`, `scripts/`, `data/`. I re-derived every lemma by hand and re-checked the numerics
with independent code: my own GF(q) arithmetic (including the ls.c encoding for q = 9, 27), my own
perspectivity matrices, and an exact stabiliser search pruned by point signatures. That code did not
import `gf.py`/`analyze.py`; it is scratch and is not committed. I checked the arXiv abstracts and
compared the memo against `BARRIERS_INDEX.md` and `TRIED_LOG.md`. Compute was under 15 CPU-min at
nice 19 on one core.

## Independent checks performed

| check | result |
|---|---|
| all `ls_*.txt` witnesses and `repo_p41_K5.txt`: loads in [1, C] | **ok** for all 20 files (q = 9..41) |
| `ls_q27_C5_s*.txt.best` | **not blocking** (min load 0, max load 7 / 6): partial runs, not witnesses |
| Lemma 5 identity Σ(x−1)(x−2) = (s−q)² + q² − 3s + 2q + 2 | exact on all 22 files (it does not need blocking) |
| Lemma 2 identity, 60 random (centre, axis) pairs each, q = 9 (Baer and s2), 13, 17, 27 | 0 failures; Cor. 2.1 numerator never exceeded (max ratio 0.60) |
| Exact Stab_PGL (signature-pruned, exhaustive over frame images) | Baer 5616; q = 9 s1/s2/s3: 8 / 168 / 1; q = 13 s1, s2, s3: 1; q = 17 s1: 1; q = 19 s1: 1 (the last two extend the memo); **p = 41 K_r witness: order 48, element orders {1:1, 2:3, 3:32, 4:12}, so non-abelian** |
| Lemma 3 exact moments, q = 13 s1, by orbit counting | m3 = 213.84, m4 = 1141.87, frame part 849.97 (= memo); my 4·10⁴-sample Monte Carlo gives 214.2 / 1145.0 |
| arXiv 1302.5777 | Elekes–Szabó, "On triple lines and cubic curves — the Orchard Problem revisited": the cubic question is posed, not proved (memo correct) |
| arXiv 2411.13084 | Jing–Zou, group-action Szemerédi–Trotter, orchard problems in all characteristics, including F_q (memo's citation correct; see C9) |
| arXiv 2510.15332 | Asgarli–Ghioca–Yip, "Blocking sets from a union of plane curves" (correct) |
| hygiene (absolute paths, tooling mentions) | clean in memo, scripts, data |

## Per-claim verdicts

- **C1. Ultraproduct set-up; Lemma 1.1 (a)–(d); Q-subplanes exist but are not internal — SOLID**
  (standard Łoś). One slip: "internal subgroups of every order dividing p−1" should read q−1 (the
  non-standard q). In (d) the order predicate is needed; the memo says so.
- **C2. Lemma 1.2: "char 0" adds only p → ∞ and does not separate p from p² — SOLID, but not new.**
  It is the same point as W30-sumproduct Theorem T ("a structure step must fail in char 3") and the
  wave-24 "field-agnostic arguments capped by c(PG(2,3^r)) = 4" row. It must cite them.
- **C3. "Primality in usable form": BKT/BGK transferred ⇒ approximate subrings have dim 0 or 1 —
  SOLID.** The Hrushovski Lie-model sentence ("for prime ultraproducts the Lie model is
  connected") is asserted without proof or reference and is labelled solid. **Relabel heuristic**
  or give the argument (no standard finite quotients, so the compact model has a torsion-free dual).
- **C4. Lemma 2 (perspectivity identity) and Cor. 2.1 (≤ 2C/δ) — SOLID, verified independently.**
  It is the approximate version of **W15-sq-lemmaP-thmT, Lemma P** (an exact perspectivity group
  preserving S has order ≤ C, in any plane), which the memo does not cite. Novelty: modest.
- **C5. Lemma 3 (overlap moments by orbits, k ≤ 4) — SOLID, with an error-term correction.** The
  orbit list and the orbit sizes are right (re-derived: frames regular; 4 orbits of size
  N(N−1)(q−1)q²; q−2 cross-ratio orbits of size N(q+1)q(q−1)). But "E(ov)_4 = (|S|/q)⁸ + O(C⁸/q)"
  is off by one power of C. F(S) = |S|⁴(1 − O(C/|S|)), so F²/|G| = λ⁸(1 + O(C/q)) and the
  absolute error is O(C⁹/q), or better "relative O(C/q)". At the tested sizes the main term is not
  numerically meaningful: at q = 13, (|S|/q)⁸ = 2189 while m4 = 1142. Use F(S)²/|G| as the stated
  main term. The consequence |X_δ| ≤ (1+o(1))|S|⁴/δ⁴ (dim ≤ 4) holds. It is elementary (a g in
  X_δ is fixed by one frame of S ∩ g⁻¹S and its image), so it should not be presented as
  needing the moment computation.
- **C6. Consequence 1 (X_δ not commensurable with Borel/parabolic/PGL(3)) — SOLID.** The list of
  "not excluded" groups omits the dim-4 point–line stabiliser GL(2) and the mixed torus (dim 2).
  Add them.
- **C7. Proposition 4 (no unipotent symmetry at primes) — SOLID, folklore, correctly attributed**
  to W9-construct-C1 L4/L5 and W14-tangents-A17p. I re-derived the elation case, the parabola
  orbits of u_t and 2A + (Q∪{0}) = F_p. Note |A| ≤ C−1 comes from the lines y = k through O.
- **C8. "Stab(S) is a p′-group, hence (Larsen–Pink/Mitchell) in the normaliser of a split torus or
  a Singer torus; order ≤ 6(p−1)² or 3(p²+p+1)" — PARTLY REFUTED.**
  1. **It omits the third class of maximal tori of PGL(3,p): the mixed torus (F_{p²}^* × F_p^*)
     modulo scalars, of order p²−1, normaliser order 2(p²−1).** It fixes a point and a line not
     through it, is a p′-group, and lies in neither a split-torus nor a Singer normaliser. The repo
     knows it: W15 Theorem T (|H| ≤ C² for H ≤ F_{p²}^* preserving S) and W26-alg-mixedtorus.
     Theorem T in fact strengthens the classification, so cite it.
  2. **"Abelian" is wrong.** In the lead summary and in the TRIED_LOG draft ("Stab(S) is abelian
     p′"), Larsen–Pink/Jordan gives only an abelian normal subgroup of bounded index. The memo's
     own p = 41 K_r witness is a counterexample: its full stabiliser has order 48 with 32 elements
     of order 3, so it is non-abelian (shape (C4×C4)⋊C3, the G48 of BARRIERS_INDEX row
     "wave 22"). Calling it "invariant under a cyclic subgroup of a split torus" is true but
     understates it.
- **C9. Tool screen (§4) — mostly SOLID as a screen.** Stabiliser theorem/BGT blocked (no
  approximate-group input): agree. Larsen–Pink harmless: agree, after the C8 fix. Algebraic
  regularity inapplicable: agree, and it repeats W1-A01. Jing–Zou: the paper explicitly treats
  orchard problems over F_q, so dismissing it from the abstract alone must stay labelled
  heuristic. The memo does label it so; keep that.
- **C10. Lemma 5 — SOLID** (identity verified exactly). The bound "≥ (q² − (3C−2)q)/((C−1)(C−2))
  3-rich lines" also silently uses |S| ≤ Cq + C/(q+1), which is fine for q + 1 ≥ 1.5C. It is
  vacuous at every tested q (bounds 0–96 against 86–664 actual). The "collinear triples ≥
  3q² − O(Cq)" count is for *ordered* triples; say so.
- **C11. "Field-scale saturation barrier" — SOLID as stated, NOT NEW.** It restates the wave-24
  rich-line row ("Szemerédi–Trotter over F_p, Vinh cannot force…") and W30-incidence (Lemma G:
  S-anchored configurations never violate Stevens–de Zeeuw; dense ones have only Vinh). It must
  cite both, and it should not be given a new barrier name in BARRIERS_INDEX.
- **C12. Cross-ratio section (§5) — data correct, NOT NEW.** XR-crossratio (739 non-symmetric
  cap-5 sets: uniform) and W30-sumproduct (cross-ratios of 4-sections, Baer/Hermitian subfield
  signature at q = 9) already contain it. Cite them.
- **C13. Numerics (Tables 1–3) — CONFIRMED** where I re-ran them: witnesses blocking, stabilisers,
  m3/m4, Lemma 2. The witnesses match random controls. This is weak evidence (q ≤ 41, one control
  per set, controls not blocking), and the memo says so. Table 2 (cubics) is acknowledged weak.
- **C14. q = 9 statements — CONFIRMED** (8, 168, 1; Baer 5616). Addition: the order-168 group has
  56 elements of order 3, which are unipotent in characteristic 3. This is direct evidence for the
  memo's point that p-elements appear exactly when q ≠ p. "Contains homologies" is automatic:
  every involution of PGL(3,q), q odd, is a homology.
- **C15. Route-to-proof verdict "no" — AGREE.** No step supplies the approximate-group input.
  The only primality-sensitive step is folklore and, after C8, excludes still less than claimed
  (mixed-torus symmetry is also allowed, bounded by W15 Thm T).

## Repeat check (TRIED_LOG / BARRIERS_INDEX)

The overall direction is new as a lens (no prior entry on approximate stabilisers, Lie models or
BGT). The components overlap heavily with existing entries:
- W15-sq-lemmaP-thmT (Lemma P, Theorem T);
- W30-sumproduct (char-3 structure step, cross-ratios);
- W30-incidence and the wave-24 rich-line row (saturation);
- XR-crossratio;
- W26-ergodic-loeb (the ultraproduct/Loeb lens, already killed as folklore);
- W1-A01;
- W9-construct-C1 / W14-tangents-A17p (cited).

Of these, only the last two are cited. The genuinely new content is Lemma 3 (exact k ≤ 4 overlap
moments; dim X_δ ≤ 4) and the approximate Lemma 2. Both are elementary.

## REQUIRED edits (before commit)

1. §3 Proposition 4 consequence, the lead summary and the TRIED_LOG draft: replace "abelian …
   torus or Singer type" with "has an abelian normal p′-subgroup of bounded index, contained in
   a maximal torus of split, **mixed (order p²−1)** or Singer type". Add 2(p²−1) to the order
   bounds and cite W15 Theorem T and W26-alg-mixedtorus. Correct the p = 41 sentence: its full
   stabiliser has order 48 and is non-abelian (32 elements of order 3).
2. Lemma 3: change O(C⁸/q) to O(C⁹/q), or "relative O(C/q)", and state the main term as
   F(S)²/|G|. Add a sentence that λ⁸ is not a numerical approximation at q ≤ 31 (q = 13:
   2189 against 1142). Note that dim X_δ ≤ 4 also follows directly from frame-determinacy.
3. Lemma 2 / Cor. 2.1: cite W15 Lemma P as the exact version.
4. §4 saturation barrier: cite the wave-24 rich-line row and W30-incidence (Lemma G). Mark it
   as a restatement, not a new barrier row.
5. §5: cite XR-crossratio and W30-sumproduct. Lemma 1.2: cite W30-sumproduct Theorem T. §1:
   cite W26-ergodic-loeb.
6. §1 "Primality in usable form": relabel the Hrushovski Lie-model sentence heuristic (or prove
   it). Fix "dividing p−1" to "dividing q−1".
7. Consequence 1: add GL(2) (dim 4) and the mixed torus (dim 2) to the list of groups not
   excluded by dimension.
8. Data hygiene: `data/ls_q27_C5_s*.txt.best` are **not** blocking (min load 0). Either delete
   them or add a line in §6 stating they are failed partial runs, not witnesses.
9. Lemma 5: say "ordered" collinear triples. Optionally add the q + 1 ≥ 1.5C side condition.

Optional: add q = 17 s1 and q = 19 s1, both with |Stab| = 1 (this review, signature-pruned exact
scan), to Table 1.

## GO / NO-GO for commit

**GO after the required edits 1–8** (9 is cosmetic). The memo is a correct and honest
negative-result record, and its numerics reproduce independently. Edit 1 fixes a substantive
mathematical omission and edit 8 a data-labelling issue. The rest are attribution and precision
fixes. The TRIED_LOG entry should list the overlaps above, and the BARRIERS_INDEX row (if any)
should be a single "approximate-stabiliser / Lie-model lens: blocked, no input" line, not a new
saturation barrier.

SURVIVES AS ROUTE TO PROOF: no — bounded loads supply no approximate-group input (overlap moments up to order 4 are random-like, dim X_δ ≤ 4, data show trivial stabilisers), and the only primality-sensitive step is the folklore unipotent exclusion, which leaves split-, mixed- and Singer-torus symmetry allowed.
