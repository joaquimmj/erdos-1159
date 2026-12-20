# Passation — reprendre le travail sur Erdős #1159 (état au 2026-12-20, branche `dev` = `main`)

Ce document donne à un nouveau collaborateur tout ce qu'il faut pour reprendre le travail sans relire tout le dépôt.
Il complète `OVERVIEW.md` (index détaillé) et `reports/journal.md` (journal de bord chronologique).

## 1. Le problème

Erdős #1159 : existe-t-il une constante absolue C telle que tout plan projectif fini Π contienne un ensemble de points S
avec 1 ≤ |S ∩ ℓ| ≤ C pour toute droite ℓ ? On note c(Π) le plus petit tel C ; un tel S est un « (1..C)-ensemble »
(ensemble bloquant qui est aussi un (k,C)-arc). **Le problème est ouvert.**

Direction suivie (décision du propriétaire) : **NON uniquement**, c'est-à-dire montrer c(PG(2,p)) → ∞ pour p premier.
La direction OUI n'est plus travaillée.

## 2. Faits établis (solides)

- c(PG(2,q)) = 3 pour q = 2, 3, 4 ; = 4 pour q = 5, 7, 8, 9, 11, 16.
- **c(PG(2,13)) = 5** (preuve assistée par ordinateur, DRAT/LRAT ; un sous-cas par recherche exhaustive sans
  certificat) : `paper/pg13/main.pdf`.
- **c(PG(2,3^r)) = 4 pour tout r** (familles en caractéristique 3). Conséquence clé : tout argument NON doit
  **échouer à q = 3^r** ; il doit utiliser la primalité, l'absence de sous-corps propre, ou p > C − 4.
- Records (témoins vérifiés) : c(59) ≤ 6, c(71) ≤ 6, cap 8 à p = 571, cap 9 pour 8 premiers jusqu'à 1229.
  Les données suivent c ≈ 1,07 ln p ; les témoins aux premiers ont l'air aléatoires (stabilisateur trivial).
- Résultats certifiés auxiliaires : V\*(7) = 2, V\*(8) = 4, B0 vide à p = 11 (LRAT), spectre (1..4) de PG(2,9).
- Littérature à respecter : Asgarli–Ghioca–Yip, arXiv:2510.15332 (DCC 94 (2026) 217), Thms 1.2, 1.3, 3.1, 1.4 — les
  unions d'un nombre borné de courbes de degré borné ne bloquent jamais pour q grand ; environ c_d log q courbes de degré d
  peuvent bloquer. À citer dans toute rédaction (`novelty_log.md`, `PRIOR_ART.md`).

## 3. Ce qui a été essayé (61 vagues de recherche)

Tout est consigné : `notes/research/TRIED_LOG.md` (285 entrées, une par piste), `notes/research/BARRIERS_INDEX.md`
(énoncés prouvés qu'une classe de méthodes ne peut pas conclure), `OVERVIEW.md` §3 (une ligne par vague).
**Avant toute nouvelle idée, vérifier qu'elle n'y figure pas.**

Le point bloquant universel : « charges bornées ⇒ structure à l'échelle intermédiaire » pour |S| ≈ 2p..Cp.

Dernier programme (vagues 59–60, stratégies 1 + 2) :
- Stratégie 1 (NON pour une classe structurée) : **réussie pour la classe tore**. Les ensembles invariants par un
  sous-groupe du tore déployé, d'indice ou de largeur non bornés, ne sont pas des (1..C)-ensembles pour p premier grand
  (moments poissonniens, monodromie S_t^k, certificat exact j0(C)). Note rédigée :
  `notes/research/2026-12-13_wave60_torus_note/note.md`. Limites : barrière |H| ≈ p^(2/3) (Théorème P) ; seuils
  astronomiques (p ≥ 4,55·10^10 pour C = 4).
- Piste Singer : fermée (sommes de Gauss en famille mince, hors de portée des outils actuels).
- Stratégie 2 (une conjecture de structure dont la conclusion tombe dans la classe) : **bloquée**. Toutes les versions
  (S2-AI, RB, X_C, versions algébriques et spectrales) sont équivalentes au problème lui-même (NO_C) ou vides.
- Estimation honnête : < 1 % que cette chaîne devienne une preuve ; 40–45 % que la note tore soit publiable.

Travail externe relu (dépôt privé erdos-1159-research, branche `research/alteration`, `notes/curve_sieve.md`) :
les unions de courbes irréductibles de degrés ≥ 2 avec produit des degrés ≤ p^(1/100) ne contiennent pas d'ensemble
bloquant. Correct au niveau esquisse, 5 réparations à faire ; version effective d'AGY Thm 3.1 ; l'assertion ouverte §6
(concentration sur une courbe) est plus forte que le problème. Cible fusionnée proposée Q\*(C) : classe des courbes
(curve_sieve A) ∪ classe tore (vagues 59–60). Voir `reports/journal.md`, entrée du 2026-12-13 20:10.

## 3 bis. Chaîne plafond 4 (vagues 63–70, 14–20 décembre)

Résumé détaillé : `paper/paper.pdf`, section « Towards large primes ». Cible : pas d'ensemble (1..4) dans PG(2,p),
p ≡ 1 mod 3, p grand. On note D le nombre de 2- et 3-sécantes ; 8D = 24p + 9 − (2s − 4p − 5)², donc D ≤ 3p + 1 ; il
faudrait D > 3p + 1.
- Classe centrale (s ≡ p + 1 mod 3) : D ≥ 21p/8 (prouvé, 3 relectures) ; PL des types : min d = 2,6675, d = 3
  réalisable. Arrangement fantôme exact à d = 3 (vague 70, `notes/research/2026-12-20_central_phantom/`) : aucune
  contrainte sur les seuls défauts ne peut fermer le centre ; il faut utiliser le plafond sur S.
  Point de reprise : `notes/research/2026-12-20_central_phantom/HANDOFF.md`.
- Classes non centrales : D ≥ (8/3 − o(1))p (esquisse, `2026-12-19_noncentral_zw`) ; au-delà, problème ouvert des
  doubles ensembles bloquants.
- Vague 69 (`2026-12-20_wave69_line_rigidity`) : identité de rigidité par droite bleue, équilibre exact à d = 3 ;
  relaxation mod 3 équivalente au problème ; d ≥ 17/6 si le 2-tissu se scinde (conditionnel).
- Verrou trilinéaire (vagues 66–67) : IT ⇒ classe centrale ; IT fausse sur F_{q²} ; circulaire restreinte à S.
- Estimations : centre ~2 %, plafond 4 complet < 1 %.

## 4. En cours

Vague 61 (`notes/research/2026-12-13_wave61_*/`) : polynômes de Rédei / lacunaires aux premiers avec charges bornées ;
rigidité de type Segre pour le cap 3 ; conteneurs / entropie ; c(17) et c(19) exacts ; idéation sur des faits vrais
seulement pour p premier (théorème de Chebotarev sur les mineurs de la matrice de Fourier d'ordre premier, principe
d'incertitude de Tao |supp f| + |supp f̂| ≥ p + 1).

**À faire (ajouté le 2026-12-15) :**
- [ ] **c(PG(2,17)) et c(PG(2,19)) : 4 ou 5 ?** (ajouté le 2026-12-18) Résidus finis, même méthode qu'à q = 13 :
  bornes de comptage (nombre minimal de 4-sécantes), normalisation en un point le plus chargé, découpage en cas (k, s),
  SAT par cas avec preuves DRAT/LRAT vérifiées. Si un cas est SAT : témoin à plafond 4, c = 4, vérifié indépendamment.
  Les témoins à plafond 5 existent déjà (`results/q17_cap5.txt`, `results/q19_cap5.txt`).
- [~] **c₃(p) en dimension 3.** (fait : p = 2, 3, 5 ; 4 ≤ c₃(7) ≤ 6, voir `compute/c3_pg3/`) Calculer par SAT le plus petit C tel qu'un S ⊂ PG(3,p) rencontre chaque droite de PG(3,p)
  en 1..C points, pour p = 2, 3 (puis 5 si faisable) ; comparer à c(PG(2,p)). Ensuite chercher une obstruction 3D qui
  utilise deux plans passant par une même droite. Détails : `notes/research/2026-12-15_ideas/memo.md` §2.
- [ ] **Lean, témoin c(PG(2,13)) ≤ 5.** Compiler `lean/pg13_witness/PG13Cap5.lean` (modèle de Singer Z/183, `decide +kernel`),
  puis le relier à `Configuration.ProjectivePlane` (énoncé formel de #1159) via `pdsProjectivePlane` de plby/lean-proofs
  (Erdos707.lean, sans copier le code : pas de licence). Plan : `lean/pg13_witness/README.md`.
- [ ] **Lean, borne O(log p).** Adapter les lemmes de probabilité de plby `Erdos664/` (queue supérieure + union sur les droites).

## 5. Méthode de travail

- Chaque piste : un répertoire `notes/research/AAAA-MM-JJ_waveNN_<nom>/` avec `memo.md` (anglais), `scripts/`,
  sorties ; puis une relecture adverse indépendante (`review.md`) qui tente de tout réfuter (re-dérivation, code
  indépendant, petits premiers et contrôles q = 9, 27) ; puis enregistrement : corrections appliquées, ligne Status,
  entrée TRIED_LOG, ligne BARRIERS, ligne OVERVIEW, entrée `novelty_log.md`.
- Étiquettes : **solide** / esquisse / heuristique / réfuté. Une recherche « non trouvé » n'est jamais une preuve.
- Nouveauté : écrire « non trouvé dans le dépôt / la littérature lue », jamais « nouveau ».
- Chaque argument NON doit dire quelle étape échoue à q = 27.
- Ne jamais versionner le texte d'articles tiers (citer seulement), ni de fichiers > 5 Mo, ni de binaires compilés.
- Vérifier un témoin : `python3 src/verify.py <fichier> <p> <C>`.

## 6. Questions en attente du propriétaire

Voir `OVERVIEW.md` §6 : corrections de l'article (`drafts/`), ligne p = 59 dans `README.md`, fusion `dev` → `main`,
téléversement de l'archive PG(2,13), report de `curve_sieve.md` dans ce dépôt.
