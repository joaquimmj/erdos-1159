# OVERVIEW — index du dépôt / repository index (état au 2026-12-13, branche `dev`)

Ce fichier est un index : où se trouve chaque résultat, chaque preuve, chaque tentative. Il ne remplace pas les sources ;
chaque ligne renvoie à un chemin du dépôt (chemins relatifs à la racine).

Étiquettes utilisées : **solide** = preuve (à la main ou certificat vérifié : DRAT/LRAT/VeriPB/Farkas exact, ou modèle
SAT re-vérifié par un vérificateur indépendant) ; **calculé** = calcul exhaustif sans certificat de preuve ;
**heuristique** = recherche incomplète, modèle, ou données ; une recherche « NOT_FOUND / timeout » n'est jamais une preuve
de non-existence.

---

## 1. Statut en une page / One-page status

### La question
Erdős #1159 : existe-t-il une constante C telle que tout plan projectif fini Π contienne un ensemble S avec
1 ≤ |S ∩ ℓ| ≤ C pour toute droite ℓ ? Notation : c(Π) = plus petit tel C ; « ensemble cap-C » = « (1..C)-ensemble ».
**La question reste ouverte.** Cible interne « A03 » : pas d'ensemble cap-4 dans PG(2,p), p premier grand.

### Ce qui est PROUVÉ (solide)
| Résultat | Où |
|---|---|
| **c(PG(2,13)) = 5** (cap 4 exclu, preuve assistée par ordinateur : 37 cas (k,s), 13 par comptage/Farkas, 24 par DRAT/LRAT, sauf le sous-cas 6-27, t4 = 40, fermé par recherche exhaustive sans certificat ; l'article énonce le théorème sous une base de confiance explicite, §9) | `paper/pg13/main.pdf` (sources `paper/pg13/*.tex`, contrôles `paper/pg13/checks/`), `results/q13_cap4_status.md`, `results/q13_*/` |
| **c(PG(2,11)) = 4** (ensemble de Klein, 21 points, Illés–Pisinger 1997, retrouvé) | `results/q11_cap4.txt` |
| **Taille minimale d'un ensemble cap-4 de PG(2,11) = 21** (Klein optimal) | `results/q11_cap4_min_status.md`, `results/counting/polynomial/`, `results/q11_p0/` |
| c(PG(2,q)) = 3 pour q = 2,3,4 ; = 4 pour q = 5,7,8,9,11,16 ; aucun plan d'ordre q ≥ 5 n'a cap 3 | `README.md` (table), `ENCODING.md` §2, `PRIOR_ART.md` |
| PG(2,13) : un ensemble cap-4 minimal aurait 24 ≤ |S| ≤ 34 (avant fermeture) ; aucun ensemble cap-4 à stabilisateur non trivial | `results/counting/`, `results/q13_symmetric/` |
| PG(2,17) : cap-4 minimal ⇒ 30 ≤ |S| ≤ 43 ; PG(2,19) : 34 ≤ |S| ≤ 47 (certificats exacts) | `results/counting/final_status_p17.txt`, `final_status_p19.txt` |
| PG(2,17), (2,19) : stabilisateur d'un ensemble cap-4 d'ordre ≤ 3 (444 DRAT) | `notes/research/2026-12-10_wave10_status_polymult_q17/` |
| **V\*(7) = 2** (seuil de variance de pinceau, 24 profils exclus : 21 DRAT + 3 LRAT) | `notes/research/2026-12-13_wave43_pencil_variance_ladder/`, `notes/research/2026-12-13_wave45_vstar_arithmetic/` |
| **V\*(8) = 4** (44 profils, 4 970 cubes LRAT ; hashes dans le memo) | `notes/research/2026-12-13_wave48_v8_close/memo.md`, `out/aggregates.jsonl` |
| PG(2,7) : pas d'ensemble de type (1,2,4) de taille 17 (DRAT) | `notes/research/2026-12-10_wave7_type124_014gen/` |
| **B0 vide à p = 11 (LRAT)** (C = 4 ; 12/12 cubes de Lemma P, 660/660 sous-cubes UNSAT avec LRAT vérifié, preuves non stockées, sha256 seulement ; un sous-cube de chacun des cubes 1–11 recertifié par binomial + kissat + drat-trim, cube 0 en entier en W48) ; conséquences : c_B(11) = 5, U2 = U3 = ∅ à q = 11, 5/3 ≤ V\*(11) ≤ 57/4 | `notes/research/2026-12-13_wave48_b0_p11/`, `notes/research/2026-12-13_wave51_b0_p11_finish/` |
| Forme B0 (sans tangente) : UNSAT à p = 7 (LRAT/DRAT) ; q = 7 U2, U3, B0 certifiés (VeriPB/LRAT/DRAT) | `notes/research/2026-12-12_wave34_c1_tangentfree_shapeB/`, `notes/research/2026-12-13_wave45_q7_core_extraction/` |
| Barrières (énoncés prouvés qu'une classe de méthodes ne peut pas conclure) : Tarski–Seidenberg pour les systèmes polynomiaux en q (W19), Théorème K pour la famille K_r (W25), barrière F-énergie (W30), barrières topologiques (W40), etc. | `notes/research/BARRIERS_INDEX.md` |

### Ce qui est CALCULÉ (exhaustif, non certifié)
- **(1..4)-spectre de PG(2,9) = {13, 18, 19, 20, 21, 22, 23, 28}** (deux méthodes, reproduit en revue, non certifié) :
  `notes/research/2026-12-13_wave47_c3_deepen/deepen.md`, données `.../data/`.
- PG(2,13) cas 6-27, t4 = 40 : recherche exhaustive (3 programmes écrits séparément, sans certificat) — seule étape de la
  preuve sans certificat (avec la liste d'orbites de `enum3.py`), voir `paper/pg13/main.pdf` §9. (8-27, t4 = 39 a aussi été
  exclu par recherche exacte, mais ce n'est qu'un contrôle croisé : le cas 8-27 est fermé par la route xcc.)
- Quartiques : pour q = 11, 13, 17, 19 aucune quartique sans composante droite ne bloque toutes les droites (2 programmes) :
  `results/quartics/`.

### Records de bornes supérieures (témoins vérifiés, solides comme bornes supérieures)
| Borne | Témoin | Note |
|---|---|---|
| c(PG(2,p)) ≤ 5 pour p = 13, 17, 19, 23, 29, 31, 37, 41, 43 | voir §4 | 23, 29 aussi dans plasma-ai/erdos |
| **c(PG(2,59)) ≤ 6** (175 pts, invariant μ12, tore mixte ; avant : 7) | `notes/research/2026-12-13_wave47_cap6_p59_target/witnesses/p59_K6_gl2_12_0.txt` (sha256 `5a4fda18…47ce7b`) | revu, re-vérifié indépendamment |
| **c(PG(2,71)) ≤ 6** (213 pts = 3p, Stab = F21 exactement, monomial diag(w, w³, 1) + 3-cycle ; avant dans le dépôt : 7 ; nouveauté vs Illés–Pisinger non vérifiée) | `notes/research/2026-12-13_wave50_cap6_71_73/witnesses/q71_K6_dg_7_1_3_cy.txt` (sha256 `dd78f519…0f37`) | revu (vague 50), 4 vérificateurs, contrôle C = 5 FAIL ; donnée record, pas une route de preuve |
| c ≤ 6 pour p = 47, 53, 61, 67, 79 | §4 | p = 47 nouveau (W4) |
| c ≤ 7 pour 19 premiers de 71 à 197 (p = 197 : W9-C3) | §4 | pas pour 151, 157, 167, 179, 181, 193 (meilleur connu : cap 8) ; pas de cap 6 connu à 73 (71 : cap 6, vague 50, ci-dessus) |
| c ≤ 8 jusqu'à p = 571 (où trouvé ; pas à tout p) | §4 | **p = 571 : cap 8, 2 163 pts** `results/lsinv/run_49002426202/p571_K8_singer_721_0.txt` (avant : 10) |
| **c ≤ 9 pour 8 premiers jusqu'à p = 1229** (p = 401, 461, 499, 631, 677, 733, 797, 1229 ; pas à tout p) | `notes/research/2026-12-12_wave25_structure/witnesses/`, `.../wave25b_singer_oneorbit/witnesses/` | familles K_r / μ4 / Singer |
| c(PG(2,25)) ≤ 5, c(PG(2,49)) ≤ 6 | `notes/research/2026-12-10_wave15_growth_squareorder/` | |
| c(PG(2,4^s)) ≤ 5, c(PG(2,2^r)) ≤ 6, c(PG(2,p^r)) ≤ p+1 (Boros 1988) | `notes/research/2026-12-12_wave33_type1n_primepowers/` | probablement classique |
| Cap 4 dans PG(2,27), PG(2,243) (famille deux-graphes car. 3) | `notes/research/2026-12-12_wave25_nondesarguesian/witnesses/PG27_c4.txt`, `PG243_c4.txt` | |
| Recherche cap 7 à 40 premiers p = 199..997 : NOT_FOUND partout (heuristique, pas une preuve) | `results/lsinv/run_49002426202/summary.tsv` | |

### Ce qui n'est PAS prouvé
- **Aucune preuve générale** dans un sens ou l'autre (ni borne O(1), ni c(PG(2,p)) → ∞).
- Valeurs ouvertes : c(PG(2,17)), c(PG(2,19)) ∈ {4,5} ; c(PG(2,25)) ∈ {4,5} ; c(PG(2,64)) ∈ {4,5} ;
  V\*(11) ∈ [5/3, 57/4] (palier 5/3 ouvert : `.../wave51_b0_p11_finish/`).
- **Étape manquante identifiée** : « charges bornées ⇒ structure à échelle intermédiaire » (bounded loads ⇒
  intermediate-scale structure), formulée dans `notes/research/2026-12-12_wave33_synthesis/memo.md` (§ inverse step S\*,
  ligne ~165) ; S\*(C) ⇔ NO_C pour p grand (reformulation, pas un progrès). Toutes les tentatives de franchir cette étape
  (Fourier d'ordre supérieur, somme-produit, incidences, entropie, Gowers, courbes riches…) sont tuées ou barrées :
  `BARRIERS_INDEX.md`.
- Étiquettes honnêtes : la croissance du meilleur cap connu (5 → 9 de p = 13 à 1229) est **heuristique** ; elle ne
  distingue pas croissance logarithmique et plateau (W22B-growth-fit).

---

## 2. Où trouver quoi / Where to find what

### Racine
| Fichier | Contenu |
|---|---|
| `README.md` | énoncé, table des petites valeurs, réduction en 37 cas, commandes de reproduction, liste des résultats |
| `ENCODING.md` | identités de comptage, normalisation, encodages CNF, splits par cas (§1–§20) |
| `PRIOR_ART.md` | état de l'art (dates de vérification) ; règle : rien n'est « nouveau » sans re-vérification |
| `REVIEW.md` | revue adverse de `ENCODING.md` et `src/gen_cube.py` (2026-11-30) |
| `reports/journal.md` | journal daté des runs (fermeture des cas PG(2,13), numéros de runs, certificats) |
| `OVERVIEW.md` | ce fichier |

### `paper/`
| Chemin | Contenu |
|---|---|
| `paper/pg13/main.pdf` | **article c(PG(2,13)) = 5** (sources `main.tex`, `sec_01_intro.tex` … `sec_11_erdos.tex`, annexes `app_A_reproducibility.tex`, `app_B_cases.tex`) ; §9 = ce qui est prouvé / calculé / à faire confiance |
| `paper/pg13/checks/` | contrôles indépendants (orbites des 1 711 cadres, témoins cap 5, run 6-27) |
| `paper/pg13/review_1.md` … `review_5.md`, `FIXLOG.md`, `OUTLINE.md` | revues et corrections de l'article |
| `paper/paper.tex`, `paper/paper.pdf` | notes de travail (brouillon antérieur, tout le contexte, statut de chaque énoncé) |
| `paper/arxiv/` | kit de soumission arXiv de `paper/paper.tex` (`make_arxiv.sh`, `abstract.txt`) |

### `src/`
`gen_cube.py` (37 cas + CNF), `gen_cnf.py` (encodage simple), `verify.py` (vérificateur indépendant, stdlib),
`extract_model.py`, `test_encoding.py`, `test_cube.py`, `bs.c` (recherche locale), `ls.c`.

### `compute/` (une ligne par sous-répertoire)
| Répertoire | Rôle |
|---|---|
| `allt4/`, `allt4p/`, `allt4q/` | split « tous t4 » par pinceau (ENCODING §20), versions élaguée / lex-leader |
| `probe_allt4/`, `probe_allt4p/`, `probe_929_1032/` | sondes de coût (pas des preuves) |
| `typeprune/` | élagage des types P0 par comptage |
| `harditems/` | exploration des items durs 9-29, 10-32, 11-34 (rien lancé) |
| `c624_t36/` | notes cas 6-24 (non fermé par cette voie) |
| `c625_q/`, `c929_q/` | listes d'items (hash) et scripts de run |
| `c724_l2box/`, `l2box2526/`, `l2T24/`, `l2cat/` | certificats de niveau 2 (s = 24, 25, 26) |
| `c724_t39/`, `c724_t40/` | cas 7-24, t4 = 39 (fermé, 18 480 items DRAT) / t4 = 40 |
| `c726_t36/` | cas 7-26, t4 = 36 (préparé, calibré) |
| `c826_all/`, `c826_t48/`, `t826_36/` | cas 8-26 (fermé tous t4 : 6 600 items DRAT) |
| `c929_all/` | cas 9-29, split tous t4 |
| `t827_39/` | cas 8-27, t4 = 39 |
| `e627t39/`, `chk627/` | cas 6-27 (t4 = 39 par 3 346 cubes DRAT, t4 = 40 par recherche exacte) |
| `e640d/` | tomographie 6-40 |
| `lemmaT25/`, `n4g/`, `n4h/`, `n5h/`, `n6tomo/` | Lemme T (points triples sur 2-, 3-, 4-sécantes), tomographie |
| `q13_8_25/`, `q13_9_28_lx/`, `q13_10_31_lx/` | fermeture DRAT des cas 8-25, 9-28, 10-31 |
| `w_cnc8/` | cube-and-conquer et modèle de coût |
| `xcc/` | **route xcc** (couverture exacte xccl + LRAT) : 9-29, 7-25..7-28, 8-27..8-31, 9-30..9-32, 10-32, 10-33, 11-34 |
| `x725` … `x932`, `x1032` … `x1134` (+ `*cal`) | runs xcc par cas (`*cal` = calibration) |
| `y726` … `y931`, `y1033` | runs xcc avec items filtrés D1o+R11d |
| `u_t1134_82/` | cas 11-34 sous-cas typé |
| `X_orbsat/`, `sym1719/` | SAT invariant par orbites ; symétries q = 17, 19 |
| `sweep/` | balayage SAT invariant par groupe p = 41..151 (`verify_pairs.py`) |
| `lsinv/` | recherche invariante cap-K, p = 200..1000 (`verify_lines.py`) |
| `quartic19/` | quartiques q = 19 |
| `smoke/` | tests de fumée |
| `pg13_final/` | archive des preuves PG(2,13) : `c627_t40/`, `c724_t38/`, `proof_archive/` (inventaire, régénération, `verify_stored.sh` ; `store/` local seulement), `zenodo/` (local seulement) |

### `results/` (une ligne par sous-répertoire)
| Répertoire / fichier | Certificats pour |
|---|---|
| `q13_cap4_status.md`, `cases_q13_cap4.txt` | statut daté des 37 cas PG(2,13) ; liste des cas |
| `q13_825/` | 8-25 (deux splits DRAT indépendants) |
| `q13_826/`, `q13_826_all/`, `q13_826_cnc/`, `q13_826_t48/` | 8-26 (t4 = 36, tous t4, cnc, t4 = 48) |
| `q13_627/` | 6-27 (t4 = 39 DRAT, t4 = 40 recherche exacte) |
| `q13_724_t39/`, `q13_624_t36_calibration.tsv` | 7-24 t4 = 39 ; calibration 6-24 |
| `q13_726_t36/` | calibration 7-26 t4 = 36 |
| `q13_928/` | 9-28 (4 620 items DRAT) |
| `q13_1031/` | 10-31 (1 980 items, 435 600 feuilles DRAT) |
| `q13_725`, `q13_726`, `q13_727`, `q13_728`, `q13_827` … `q13_831`, `q13_929` … `q13_932`, `q13_1032`, `q13_1033`, `q13_1134` | cas fermés par xcc : `acceptance_xcc.txt` + `xcc_<run>/` (logs avec hash de chaque preuve LRAT) |
| `xcc_calibration/` | runs de calibration xcc |
| `counting/` | certificats de Farkas exacts p = 11, 13, 17, 19 (`certs_p*.json`, `verify_certs.py`, `verify_l2.py`), Lemme T (`lemmaT/`, `lemmaT25/`), niveau 2 (`c724_l2box/`, `l2T24/`, `l2box2526/`, `l2cat_q13/`, `l2kills/`), méthode polynomiale (`polynomial/`, Rédei) |
| `q11_cap4.txt`, `q11_cap4_min_status.md`, `q11_p0/` | PG(2,11) : Klein, minimum 21, items par cas |
| `q13_cap5.txt`, `q13_cap5_illes_pisinger24.txt`, `q17_cap5.txt`, `q19_cap5.txt`, `q7_cap4.txt` | témoins petits q |
| `q13_symmetric/` | pas d'ensemble cap-4 symétrique dans PG(2,13) (classes q = 11, 13) |
| `q13_nearmiss/` | quasi-solutions PG(2,13) (arc de 28 points, ensemble de 29 points avec une 8-sécante) |
| `symmetric_q17_19_23/` | recherches symétriques q = 17, 19, 23 |
| `quartics/` | quartiques bloquantes (q = 5, 7 : coups ; 11..19 : aucune) |
| `independent_checks/` | vérifications indépendantes (comptage, pb_q11, involutions, tomographie e640d) |
| `lsinv/run_49002426202/` | run lsinv 40 premiers 199..997 : cap 8 à p = 571 ; `summary.tsv` |
| `test_sets/` | ensembles de test q = 7 |

### `notes/`
| Chemin | Contenu |
|---|---|
| `notes/OBJECTIVE_1159.md`, `notes/RESEARCH_BRIEF_2026-12-05.md`, `notes/L03_priority_check_2026-12-06.md` | objectif, brief de recherche, contrôle de priorité |
| `notes/research/BARRIERS_INDEX.md` | **toutes les routes tuées / barrières**, une ligne par route, renvoi au memo |
| `notes/research/TRIED_LOG.md` | **toutes les tentatives (262 entrées, table des matières en tête, §1 constructions, §2 bornes inférieures, §3 données, §4 littérature, §5 outils, §6 pipeline PG(2,13))** ; à consulter avant toute nouvelle piste |
| `notes/research/<date>_wave<n>_<sujet>/` | un répertoire par piste : `memo.md` (ligne Status/Verdict), `review.md`, `scripts/`, `out/` ou `data/`, `witnesses/` |

### `drafts/`
| Chemin | Contenu |
|---|---|
| `drafts/barriers_note/` | brouillon de note « Barriers for bounded-cap blocking sets » (`barriers.tex`, `barriers.pdf` 19 p., `witnesses/` 3 fichiers) ; ne résout pas #1159, pas pour diffusion |
| `drafts/pg13_zenodo_staging/` | textes de l'archive PG(2,13) : `paper_updates.tex` (18 remplacements proposés, **non appliqués**), `CHECKLIST_PUBLISH.md` (rien n'a été téléversé), `SHA256SUMS`, `make_bundle.sh`, `manifest.py`, `check_paper_updates.py` |
| `drafts/paper_section7_corrections.patch` | corrections proposées pour `paper/paper.tex` (non appliquées) |

---

## 3. Table des vagues de recherche / Research waves

Source : noms des répertoires de `notes/research/`, ligne Status/Verdict de chaque `memo.md`, `TRIED_LOG.md`,
`BARRIERS_INDEX.md`. Préfixe des répertoires : `notes/research/`.

| Date | Vague | Répertoires (glob) | Résultat en une ligne | Résultat clé |
|---|---|---|---|---|
| 12-09/10 | 1 | `2026-12-09_wave1_*`, `2026-12-10_wave1_*` | définissables, Singer, nibble, greedy, absorption, Rédei, mod 3, Alon 3.2 : obstructions, pas de percée | lemme de défaut-droite ; f ≥ 3(p+1)/2 ; barrière e·ln q pour méthodes génériques |
| 12-09 | — | `2026-12-09_q13_round3_memo.md` | PG(2,13) round 3 : symétrie et fusion NO-GO | — |
| 12-10 | 2 | `2026-12-10_wave2_*` | amplification, e_K, p-closed, o-minimal, Strongly Rayleigh | c(37) ≤ 5, c(53), c(61) ≤ 6 |
| 12-10 | 3 | `2026-12-10_wave3_*` | elliptique, ratio, sporadiques, Bohr, supersaturation | c(31), c(37), c(43) ≤ 5 ; C1/C2 réfutées |
| 12-10 | 4 | `2026-12-10_wave4_*` | F_p Green–Tao (conditionnel), Steiner, balayage SAT | **c(47) ≤ 6** |
| 12-10 | 5 | `2026-12-10_wave5_sdp_medial` | Lasserre niveau 2 faisable ; médialité | SDP aveugle à l'intégralité |
| 12-10 | 6 | `2026-12-10_wave6_arith_014` | comptage de profils q = 13 : fenêtre [22,34] | comptage ne prouve pas c ≥ 5 |
| 12-10 | 7 | `2026-12-10_wave7_type124_014gen` | types (1,2,4), (0,1,4) | PG(2,7) s = 17 UNSAT (DRAT) |
| 12-10 | 8 | `2026-12-10_wave8_flag_redei` | comptage de drapeaux, Rédei avec multiplicités | barrières |
| 12-10 | 9 | `2026-12-10_wave9_construct_triangle` | équations par droite ; familles Singer / K_r | c(197) ≤ 7 |
| 12-10 | 10 | `2026-12-10_wave10_status_polymult_q17` | audit statut ; méthode polynomiale ; q = 17 | stabilisateur ≤ 3 à q = 17, 19 (444 DRAT) |
| 12-10 | 11 | `2026-12-10_wave11_alon664_green68` | transfert Alon #664, Green P68 | probablement folklore |
| 12-10 | 12 | `2026-12-10_wave12_*` | Kestenband, Kahn, Alon 3.2, Radon, convolutions plates | cap Θ(log q) pour ces classes |
| 12-10 | 13 | `2026-12-10_wave13_*` | anneau de Galois / p-adique ; SAT signé ; Kestenband | outils p-adiques linéaires inutiles ; Nie (antériorité) |
| 12-10 | 14 | `2026-12-10_wave14_segre_tangents` | Menelaus pondéré, tangentes | pas d'élément d'ordre p dans Stab pour p grand |
| 12-10 | 15 | `2026-12-10_wave15_growth_squareorder` | croissance, ordres carrés | c(25) ≤ 5, c(49) ≤ 6 |
| 12-10 | 16 | `2026-12-10_wave16_nearcube_ratio_cap5data` | quasi-cubes, ratios ; jeu de 420 ensembles cap 5 | « barrière 2/3 » Rédei |
| 12-10 | 17 | `2026-12-10_wave17_abc_halfwindow_affine` | Mason–Stothers, demi-fenêtre, affine | c_aff(AG(2,q)) exacts q ≤ 9 |
| 12-10 | 18 | `2026-12-10_wave18_nonrational_pseudoG` | partie non rationnelle, pseudo-Rédei | fermé |
| 12-10 | 19 | `2026-12-10_wave19_charfilter_proofmining` | **barrière Tarski–Seidenberg** ; extraction de lemmes DRAT | certificats LP/SDP ≤ 6 points impossibles |
| 12-10 | 20 | `2026-12-10_wave20_bmy_gadgets` | BMY pondéré, gadgets char p | aveugle aux 4-points |
| 12-10 | 21 | `2026-12-10_wave21_covers_height` | revêtements, hauteur | vide |
| 12-10 | — | `2026-12-10_crossratio_check`, `2026-12-10_dossier_step2_a03lp`, `2026-12-10_q13_audit` | biais birapport (artefact) ; LP A03 (faisable pour tout q) ; audit PG(2,13) (aucune erreur) | — |
| 12-11 | — | `2026-12-11_sweep_p41_151` | balayage SAT invariant p = 41..151 | c(41) ≤ 5 ; 12 ensembles cap 7 |
| 12-11 | 22 | `2026-12-11_wave22_*` (+ `2026-12-11_wave22_SUMMARY.md`) | structure p = 41, recherche locale invariante, premier moment, nouveauté | c(127), c(131), c(163), c(191) ≤ 7 |
| 12-12 | 23 | `2026-12-12_wave23_largep` | cap 7/8 p = 199..397 | 34 témoins cap 8 |
| 12-12 | 24 | `2026-12-12_wave24_kcensus` | recensement complet K_r | dernier cap 7 à 197 ; 6 cap 8 |
| 12-12 | 25 | `2026-12-12_wave25_*`, `2026-12-12_wave25b_singer_oneorbit` | Théorème K (barrière K_r), Singer, non-desarguésiens, structure, littérature | **cap 9 à 8 premiers jusqu’à p = 1229** ; cap 8 à 461 |
| 12-12 | 26 | `2026-12-12_wave26_crossdomain` | 15 lentilles (ergodique, topo, arith, codage, méta) | toutes mortes |
| 12-12 | 27 | `2026-12-12_wave27_r1_signed` | relaxation signée R1 sur K_r | — |
| 12-12 | 28 | `2026-12-12_wave28_p*` | stabilité mod 3, r ∣ p+1, char 0, plancher de violation, tore, Ball | circulaire pour C = 4 |
| 12-12 | 29 | `2026-12-12_wave29_*` | Conjecture J (litt.), PG(2,64) cap 4, coût de violation | c(64) ∈ {4,5} |
| 12-12 | 30 | `2026-12-12_wave30_*` | somme-produit (barrière F-énergie), clôture, Stepanov, incidences, dichotomie, YES récursif | barrière F-énergie |
| 12-12 | 31 | `2026-12-12_wave31_*` | directions, BBM, ultraproduits, entropie, pinceau elliptique, q = 17, comptage mod p | q = 17 hors de portée (~10⁹ h-cœur) |
| 12-12 | 32 | `2026-12-12_wave32_*` | Möbius/Helfgott, Vosper, petite classification, polychromatique, recherche de programmes, transfert cap 4 | aucun |
| 12-12 | 33 | `2026-12-12_wave33_*` | SDP + axiomes premiers, Nie, synthèse, type (1,n) | **étape manquante S\* identifiée** |
| 12-12 | 34 | `2026-12-12_wave34_c*` | B0 sans tangente, Ball, directions, absorbeurs, perspectivité, Singer+conique | B0 UNSAT à p = 7 |
| 12-12 | 35 | `2026-12-12_wave35_*` | formes linéaires, PFR/Kelley–Meka, complexité des preuves, pseudo-aléatoire, physique stat. | barrières |
| 12-12 | 36 | `2026-12-12_wave36_*` | littérature (citations, mots-clés) | rien qui change le statut |
| 12-12 | 37 | `2026-12-12_wave37_*` | ensembles bloquants (Ball), méthode polynomiale, recombinaison | 70 tailles de haut de fenêtre exclues (p ≤ 1009) |
| 12-12 | 38 | `2026-12-12_wave38_*` | Chebotarev, falsificateur char 3, incertitude jointe, moitié haute, pinceau uniforme, amincissement | — |
| 12-12 | 39 | `2026-12-12_wave39_*` | plans coupants, Hjelmslev, ordre mixte, opérateurs | — |
| 12-12 | 40 | `2026-12-12_wave40_*` | ILP de défaut (A2\*), topologie équivariante | barrières |
| 12-12 | 41 | `2026-12-12_wave41_*` | Boros en avant, chasse open-access | rien qui change le statut |
| 12-13 | 42 | `2026-12-13_wave42_*` | bord bas 2p (FAUX), noyau sécant, absorbeurs, Szőnyi–Weiner, Bezout, cofacteurs | théorème C3 (char 3) |
| 12-13 | 43 | `2026-12-13_wave43_*` | échelle de variance, alignement structuré, relèvement q = 5, minage CP certifié | **V\*(7) = 2** (certification complète en W45) |
| 12-13 | 44 | `2026-12-13_wave44_*` | Gowers dual, cœur SG / Kelly, Wigner/MUB/magie | NO-GO |
| 12-13 | 45 | `2026-12-13_wave45_*` | modèle F_3, cœurs q = 7, V\*(q) arithmétique, B0 q = 9/11 | V\*(7) = 2 certifié ; V\*(8) ≥ 2 |
| 12-13 | 46 | `2026-12-13_wave46_*` | incidence courbes, U⁴/U⁵ exacts, p-rang, YES hors char 3 | NO-GO |
| 12-13 | 47 | `2026-12-13_wave47_*` | cap 6 à p = 59, C3 approfondi, bord bas, pinceau léger | **c(59) ≤ 6** ; **spectre PG(2,9)** |
| 12-13 | 48 | `2026-12-13_wave48_*` | multi-centre (réfuté), char 3 q = 27/81, B0 p = 11 (partiel), V\*(8) | **V\*(8) = 4** |
| 12-13 | 49 | `2026-12-13_wave49_*` | 4/4 NO-GO : p = 103 Hesse partiel forcé par le stabilisateur d'ordre 36 + coïncidence ; lemme de proportion sur une cubique ⇔ NO (moyennage d'unions) ; T1 premier normalisé au niveau nul (11/19) ; richesse cubique = contrôles symétriques (Lemma OB = Corrádi) | — |
| 12-13 | 50 | `2026-12-13_wave50_*` | **arrêtée pendant l'approfondissement, sauvegardée partiellement** (voir `STATUS_STOPPED.md`) : c(PG(2,71)) ≤ 6 (213 points, 4 vérificateurs ; nouveauté face à Illés–Pisinger non vérifiée) ; rien à 73 ; H50 réfutée ; lemmes A, B dérivés de résultats connus ; PG(2,27) : 54 ≤ \|S\| ≤ 59 | **c(71) ≤ 6** (nouveauté vs Illés–Pisinger non vérifiée) |
| 12-13 | 51 | `2026-12-13_wave51_*` | 0/3 survivant : B0 vide à p = 11 (LRAT, c_B(11) = 5, 5/3 ≤ V\*(11) ≤ 57/4) ; LP produit de degré 2 (pas SA niveau 2) réalisable même pour q = 7 exact, 1/16 cubes VeriPB ; audit des lacunes : « détecteur car. 3 » BR-1 réfuté (quasi-triangle de pinceaux), BR-2 répète W30/W46 | **B0 vide à p = 11** |
| 12-13 | 52 | `2026-12-13_wave52_*` | 3/3 NO-GO, aucun survivant : Ess lisse faux à q = 5^impair, C ≥ 9 (corollaire de S_A W33 + Prop O ; preuves supposant car > C non exclues), réductions Prop O / Prop F solides mais non séparantes ; N3 = 3Φ_E + Φ_H − Ω + R_gen exact mais Comp(S) = ρ₃ → 0 renommé ; 26 ensembles asymétriques p = 59..139 au niveau aléatoire/intermédiaire | 26 témoins à stabilisateur trivial |
| 12-13 | 53 | `2026-12-13_wave53_direction_weights` | NO SEPARATION : poids de partition de l'unité dépendant de la direction résolubles ssi S bloque les droites affines (C ne joue aucun rôle), D_min monotone, dépend du repère, suit \|S\| empiriquement (pas une fonction de \|S\|) ; car. 3 pas plus bas que les premiers | — |
| 12-13 | 54 | `2026-12-13_wave54_*` | survivant W54-propO-char3 (raffinement de barrière) : Ess lisse FAUX en car. 3 pour C ≥ 7 (q = 3^r, r ≥ 2) et à q = p^r pour C ≥ p + 6 ; centre bijectif en car. 3 (réfute W52) ; « car > C − 6 nécessaire » FAUX : la condition reste primalité / pas de sous-corps / p > C − 4 ; recensement des tangentes | aucune route |
| 12-13 | 55 | `2026-12-13_wave55_*` | 0/3 survivant, trois memos de barrière : lemme D3 sans instance vraie aux premiers p ≥ 7 (Ball ; répète W51 Prop B / W37 Result A), verdicts q ≤ 9 imposés par m₃(5, 7, 8, 9) = 20, 28, 31, 36 (Braun), m₃(9) = 36 donc D3 échoue à q = 9 ; D(S_A(3^h)) quasi-triangle, σ₃ ≥ q/2 − 5,5 ; lemme d'alignement A2\* = reformulation à C = 4, vide à C ≥ 5 (W37/W40), recensement corrigé ≤ 124/129, égalité A2\* sur deux ensembles de Hesse ; BR-7 fermé (Bruen, exemple de Rédei x³, Szőnyi–Weiner non propre aux premiers, « NT minimal » faux) | — |
| 12-13 | 56 | `2026-12-13_wave56_*` | **arrêtée (décision : priorité au NON), sauvegardée sans relecture** : pistes OUI, chiffres non vérifiés | — |
| 12-13 | 57 | — | **arrêtée pendant l'idéation** (rien dans le dépôt) | — |
| 12-13 | 58 | — | **arrêtée** (remplacée par la vague 59 : stratégies 1 + 2) | — |
| 12-13 | 59 | `2026-12-13_wave59_*` | 1/6 survivant (+ 2e tour W59b) : stratégies 1 + 2 combinées, AGY (arXiv:2510.15332) cité partout, cas e, t bornés laissé à AGY. Tore : théorème de classe restreinte (ensembles invariants par un sous-groupe du tore déployé, indice e ou largeur t non bornés, p premier, asymptotique ; moments de Poisson, j0(C) exact = 4/6/8, forme robuste), pas une voie vers la preuve ; « seul H_{1,3} porte des ensembles de cap 4 à q = 27 » réfuté (H_{1,5}, H_{2,5}). Singer : aucune courbe de degré < √d, aucune borne sur C, fenêtre suspendue à la Conjecture J. S2-AI, RB et X_C : reformulations de NO_C ; « le pont n'a pas besoin de la primalité » réfuté | classe tore restreinte (≈ 1 % voie vers la preuve, ≈ 40 % note publiable) |
| 12-13 | 60 | `2026-12-13_wave60_*` | 2/7 survivants approfondis (tore à largeurs étroites, note tore), aucune route vers une preuve. Pont des stratégies 1 + 2 bloqué : le pont S2 est équivalent à NO_C pour quatre familles d'énoncés inverses (algébrique, spectrale, Singer, S2-AI). Piste Singer fermée comme route. Tore (classe S1 restreinte, AGY cité) : M1/M2/W/N + Thm B re-prouvés une troisième fois, car ∤ st(t−s) suffit ; Thm G′ pour tout t ≥ 2, seul e → ∞ (courbes rencontrées ≫ log p) dépasse AGY ; barrière Thm P (moments sans cap pour \|H\| ≲ p^{(j−2)/(j−1)}). Surévaluations corrigées (car de torus-narrow §7, « une seule zone », « C = 5 ouvert » = échec de recherche, J^dist / J^full) | note tore restreinte (< 1 % voie vers la preuve, 40–45 % note publiable) |
| 12-13 | 61 | `2026-12-13_wave61_*` | 0/5 route : Rédei (Prop M connue), Segre cap 3, conteneurs (tautologie), idéation (répète W38) ; seul fait nouveau : cap-4 de PG(2,17) sans collinéation d’ordre 3 (LRAT) | **en pause** (arrêtée le 12-14 pendant l'approfondissement, pas enregistrée) |
| 12-13 | 62 | `2026-12-13_wave62_*` | **en pause** (arrêtée le 12-14) : effort maximal sur « charges bornées ⇒ structure » (10 angles) ; 62b (combinaisons jamais testées) terminée, pas encore enregistrée | — |
| 12-14 | 63 | `2026-12-14_wave63_*` | Relecture de la chaîne externe (research/alteration, fc1a5e3) + 5 pistes + ligne directe. Chaîne externe : esquisse sérieuse, aucune erreur fatale ; cubic_gap (1)–(4) démontré ; defect_deletion faux pour la classe C (q = 8) ; « primalité essentielle » faux (grande caractéristique suffit) ; tout est propre au cap 4. Cible « grilles fermées » ⇔ NoCubic4 (cas cubique de NO_4). Barrières : Cayley–Bacharach, bornes d'incidence, cas central, étalonnage q = 3^r. Lemme 1 (≥ (q²−q)/2 triples dans tout ensemble bloquant) prouvé ; réduction à E_p très probablement fausse (recuit jusqu'à p = 211). 0 route | NoCubic4 ≈ 10 % ; NO complet < 1 % |
| 12-14 | 64 | `2026-12-14_wave64_*` | Reprise au point d'arrêt externe (research/alteration, bf806bc) : 3 relectures + 1 attaque. Aucune erreur fatale ; une lacune sérieuse (five_dense §1, paramètres circulaires). sts_sign (STS exact ≤ (p−1)/2, p ≡ 3 mod 4) démontré, utilise q = p. Cas central : aucun théorème faux, tout asymptotique (p ≳ 1300), un outil qui utilise vraiment la primalité (interpolation à multiplicités carrées). Frontière (cartes riches, paires réciproques) : correcte mais seulement « grande caractéristique » ; l'amplification manquante ⇔ NO_C, données au niveau aléatoire. 0 route | piste réciproque < 1 % ; NO complet < 1 % |
| 12-14 | 65 | `2026-12-14_wave65_*` | Cas général, 3 pistes, 0 route. Interpolation : forme générale (théorème G) démontrée, mais pour C ≥ 5 elle n'interdit que α < 3/2 (Blokhuis) ; le bootstrap est bloqué par une identité exacte (lemme F) ; portée = C = 4 ou ensembles quasi à deux charges. Tangentes : f(p) = 4, aucun gain en C. NoCubic4 : non démontré ; théorème partiel pour la cubique à pointe (tout bloquant la contenant a ≥ 2p−2 points, aux premiers ; faux en car. 3), moitié basse de la fenêtre exclue pour cette famille | NO complet < 1 % |

Les vagues 49–52 sont exclues localement de git (`.git/info/exclude`, motifs `notes/research/2026-12-13_wave4*/` et
`notes/research/2026-12-13_wave5*/` ; les vagues 42–48 déjà commitées restent suivies) jusqu'à revue ; la vague 53 est déjà commitée (`c5fc1db`), malgré le motif.

---

## 4. Résultats réutilisables / Reusable results

### 4a. Témoins (ensembles avec cap explicite) — meilleur témoin par premier p
Format des fichiers : un point projectif `x y z` par ligne, commentaires `#`. Vérifier avec
`python3 src/verify.py <fichier> <p> <C>`. Colonnes : p, C, |S|, chemin (préfixe `notes/research/` sauf mention).

| p | C | \|S\| | Fichier |
|---|---|---|---|
| 5 | 4 | 9 | `drafts/barriers_note/witnesses/PG2_5_cap4_9pts.txt` |
| 7 | 4 | 12 | `2026-12-10_wave3_sporadic_bohr/W3-sporadic/coords/hesse_p7_C4.txt` (aussi `results/q7_cap4.txt`) |
| 11 | 4 | 21 | `results/q11_cap4.txt` (Klein) |
| 13 | 5 | 21 | `2026-12-10_wave3_sporadic_bohr/W3-sporadic/coords/hesse_p13_C5.txt` ; 24 pts : `results/q13_cap5_illes_pisinger24.txt` |
| 17 | 5 | 33 | `2026-12-10_wave3_sporadic_bohr/W3-sporadic/coords/p17_C5_s33.txt` (aussi `results/q17_cap5.txt`) |
| 19 | 5 | 33 | `2026-12-10_wave3_sporadic_bohr/W3-sporadic/coords/hesse_sub_p19_C5.txt` (aussi `results/q19_cap5.txt`) |
| 23 | 5 | 56 | `drafts/barriers_note/witnesses/PG2_23_cap5_56pts.txt` |
| 29 | 5 | 78 | `drafts/barriers_note/witnesses/PG2_29_cap5_78pts.txt` |
| 31 | 5 | 75 | `2026-12-10_wave15_growth_squareorder/W15-growth/wit/p31_K5_singer_3_1.txt` |
| 37 | 5 | 77 | `2026-12-10_wave9_construct_triangle/W9-construct/wit/p37_K5_w2.txt` |
| 41 | 5 | 99 | `2026-12-11_sweep_p41_151/witnesses/p41_K5.txt` |
| 43 | 5 | 101 | `2026-12-10_wave15_growth_squareorder/W15-growth/wit/p43_K5_klein.txt` |
| 47 | 6 | 129 | `2026-12-13_wave47_cap6_p59_target/witnesses/p47_K6_octa.txt` |
| 53 | 6 | 151 | `2026-12-13_wave47_cap6_p59_target/witnesses/p53_K6_gl2_24_0.txt` |
| **59** | **6** | **175** | `2026-12-13_wave47_cap6_p59_target/witnesses/p59_K6_gl2_12_0.txt` |
| 61 | 6 | 182 | `2026-12-10_wave4_upper_sweep/W4-upper-sweep/wit/p61_K6_singer_13_1.txt` |
| 67 | 6 | 217 | `2026-12-10_wave4_upper_sweep/W4-upper-sweep/wit/p67_K6_singer_31_1.txt` |
| **71** | **6** | **213** | `2026-12-13_wave50_cap6_71_73/witnesses/q71_K6_dg_7_1_3_cy.txt` (nouveauté vs Illés–Pisinger non vérifiée) |
| 79 | 6 | 301 | `2026-12-10_wave4_upper_sweep/W4-upper-sweep/wit/p79_K6_singer_43_1.txt` |
| 73, 83, 89, 97, 101, 103, 107, 109, 113, 137, 139 | 7 | 189..453 | `2026-12-11_sweep_p41_151/witnesses/p<p>_K7.txt` (cap 7 aussi à 71, 189 pts) |
| 127, 131 | 7 | 390, 468 | `2026-12-11_wave22_B_local_invariant_search/witnesses/` |
| 149, 173 | 7 | 595, 691 | `2026-12-10_wave10_status_polymult_q17/W10-status/ver/torus_p149_r3_C7.txt`, `torus_p173_r7_C7.txt` |
| 163, 191 | 7 | 513, 637 | `2026-12-11_wave22_C_invariant_first_moment/witnesses/` |
| 197 | 7 | 787 | `2026-12-10_wave9_construct_triangle/W9-construct/twit/torus_p197_r19_C7.txt` (famille K_r) |
| 151, 157, 167, 179, 181, 193 | 8 | 602..770 | `2026-12-12_wave24_kcensus/witnesses/p<p>_K8_kr_3.txt` |
| 199 .. 397 (27 premiers) | 8 | 777..1587 | `2026-12-12_wave23_largep/witnesses/` (34 fichiers, `SHA256SUMS`) |
| 461 | 8 | 1713 | `2026-12-12_wave25_cap8_401/witnesses/p461_K8_singer_571_1.txt` |
| **571** | **8** | **2163** | `results/lsinv/run_49002426202/p571_K8_singer_721_0.txt` (sha256 `35ea722d…4121`) |
| 401, 461, 677, 733, 797, 1229 | 9 | 1603..4915 | `2026-12-12_wave25_structure/witnesses/p<p>_K9_krmu_m4_r*.txt` |
| 499, 631 | 9 | 1962, 2763 | `2026-12-12_wave25b_singer_oneorbit/witnesses/` |

Autres collections de témoins :
- 420 ensembles cap 5, p = 11..43 : `2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit/`.
- Sporadiques (Hesse, Klein, icosaèdre…) p = 7..61, cap 4..8 : `2026-12-10_wave3_sporadic_bohr/W3-sporadic/coords/` (91 fichiers).
- Plans non desarguésiens et PG(2,q) composés (ordres 9..243 : Hall, Hughes, GTF, Knuth, semi-corps ; PG9/16/27/243 cap 4, PG25/32/64 cap 5) : `2026-12-12_wave25_nondesarguesian/witnesses/` (21 fichiers).
- Affine AG(2,q) : `2026-12-10_wave17_abc_halfwindow_affine/W17-affine/wit/`.
- Bord bas |S| ≈ 2p + K (scans SAT invariants, minima exacts p = 17, 19) : `2026-12-13_wave47_loweredge_decay/data/` (`gscan_all.txt`, `exact_min.txt`).
- Ensembles (1..B) mod r : `2026-12-12_wave28_p2_pplus1/witnesses/` ; signés : `2026-12-12_wave27_r1_signed/witnesses/`.
- p = 97..139 Hesse, cap 7/8 (vague 49) : `2026-12-13_wave49_p103_partial_hesse/out/witnesses/`.
- 26 ensembles à stabilisateur trivial (asymétriques), C = 7 à p = 59, 71, 73 ; C = 8 à p = 103, 113 ; C = 9 à p = 139 (vague 52 ; en-tête : graine, f, chevauchement) : `2026-12-13_wave52_asymmetric_witnesses/witnesses/` (vérifier avec `src/verify.py <fichier> <p> <C>`).

### 4b. Résultats UNSAT certifiés et où sont les certificats
| Résultat | Certificats / hashes |
|---|---|
| PG(2,13) cap 4 impossible (24 cas SAT) | `results/q13_*/acceptance*.txt`, `results/q13_*/xcc_<run>/` (hash par preuve LRAT), `items_done.txt` ; inventaire et régénération : `compute/pg13_final/proof_archive/` (`inventory.tsv`, `regen_item.sh`, `regen_chunk.sh`, `verify_stored.sh`) ; hashes du paquet : `drafts/pg13_zenodo_staging/SHA256SUMS` |
| PG(2,13) 13 cas par comptage / niveau 2 / Lemme T | `results/counting/certs_p13.json`, `verify_certs.py`, `verify_l2.py`, `lemmaT/`, `lemmaT25/`, `l2*` |
| PG(2,11) minimum 21 | `results/q11_cap4_min_status.md`, `results/counting/certs_p11.json`, `results/counting/polynomial/`, `results/q11_p0/` |
| PG(2,17), PG(2,19) fenêtres de taille | `results/counting/certs_p17.json`, `certs_p19.json`, `cert_l2_p1*.json` |
| PG(2,7) type (1,2,4), s = 17 | `2026-12-10_wave7_type124_014gen/` (DRAT) |
| q = 17, 19 : stabilisateur ≤ 3 | `2026-12-10_wave10_status_polymult_q17/W10-q17/` (444 DRAT) |
| B0, A à p = 7 ; U2, U3, B0 à q = 7 | `2026-12-12_wave34_c1_tangentfree_shapeB/`, `2026-12-13_wave45_q7_core_extraction/` |
| V\*(7) = 2 | `2026-12-13_wave43_pencil_variance_ladder/`, `2026-12-13_wave45_vstar_arithmetic/out/` |
| V\*(8) = 4 | `2026-12-13_wave48_v8_close/out/` (`aggregates.jsonl`), table des sha256 dans `memo.md` |
| B0 vide à p = 11 (12 cubes, 660 sous-cubes LRAT : 426 en W48, 234 en W51 ; preuves non stockées, sha256 seulement) | `2026-12-13_wave48_b0_p11/data/`, `2026-12-13_wave51_b0_p11_finish/data/` (`lrat_cubes_w51*.jsonl`, `binom_recheck_w51.jsonl`, `summary_all.txt`, `cnf_hash_check.txt`) |
| C = 3 à q = 5..9 (VeriPB) | `2026-12-13_wave43_cp_certified_mining/` |

Les vérifications de témoins utilisent `src/verify.py`, `compute/sweep/verify_pairs.py`, `compute/lsinv/verify_lines.py`.

---

## 5. Ce qui n'est pas dans le dépôt / Not in the repository

| Élément | Taille | Statut |
|---|---|---|
| `compute/pg13_final/zenodo/` (paquet d'archive PG(2,13) : preuves) | ~7,9 Go | local seulement (`compute/pg13_final/.gitignore`) ; petits fichiers texte copiés dans `drafts/pg13_zenodo_staging/` ; rien téléversé |
| `compute/pg13_final/proof_archive/store/` (preuves DRAT/LRAT stockées) | ~7,0 Go | local seulement ; inventaire et scripts de régénération versionnés |
| `docs/dossier/` | — | privé, ignoré (`.gitignore`) |
| Grosses preuves DRAT/LRAT, CNF (`*.drat`, `*.lrat*`, `*.cnf`) | — | ignorées ; conservées sous forme de hash (logs `acceptance*.txt`, `xcc_<run>/`, `SHA256SUMS`) + scripts de régénération (`compute/*/run.sh`, `compute/pg13_final/proof_archive/regen_*.sh`) |
| `prior_work/` | — | instantanés d'autres dépôts, ignorés (`.gitignore`, licences) ; absent de cette copie |
| Vagues 50 et suivantes (`notes/research/2026-12-13_wave5*`) | — | en cours, exclues localement, poussées dès qu'elles sont enregistrées |

---

## 6. Questions ouvertes pour le propriétaire / Open questions for the owner

1. Appliquer `drafts/pg13_zenodo_staging/paper_updates.tex` (18 remplacements) à `paper/pg13/` ? (non appliqué)
2. Appliquer `drafts/paper_section7_corrections.patch` à `paper/paper.tex` ?
3. Ajouter une ligne p = 59 (c ≤ 6) — et éventuellement p = 571 (cap 8), cap 9 jusqu'à 1229 — à la table des valeurs connues de `README.md` ?
4. Fusionner `dev` dans `main` ?
5. Téléverser l'archive PG(2,13) (`drafts/pg13_zenodo_staging/CHECKLIST_PUBLISH.md`) ?
6. Commiter les vagues 49–51 après revue ?

Nouveauté : les résultats marqués « nouveau » dans les memos signifient « non trouvé dans le dépôt / la littérature lue » (voir `PRIOR_ART.md`, `TRIED_LOG.md` §4).
