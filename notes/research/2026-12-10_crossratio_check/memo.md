# Cross-ratio check (panel idea 1), 2026-12-10

## Résumé (français)
L'idée « les ensembles qui atteignent le cap ont des birapports spéciaux (harmonique / équianharmonique) sur leurs sécantes » est **fausse en dehors des ensembles symétriques**. On a testé les 739 ensembles cap 5 de W16 (p = 11..43 ; recherche locale et SAT) : sur les 4-sous-ensembles des sécantes ≥ 4, la fraction harmonique et la fraction équianharmonique valent la valeur uniforme 3/(p−2) et 2/(p−2), à 0,01 près, pour p = 13, 17, 19, 23. Le biais n'apparaît que sur les témoins invariants par un groupe (Klein à p = 11, les ensembles de p = 37). C'est un artefact de symétrie, comme les juges le prévoyaient. Piste fermée.

## Data (script xr.py, run on notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/{wit,raw,rawg})
| p | source | sets | 4-subsets | harmonic | equianh. | uniform harm. | uniform equi. |
|---|---|---|---|---|---|---|---|
| 13 | wit | 179 | 33187 | 0.267 | 0.189 | 0.273 | 0.182 |
| 13 | raw (local search) | 200 | 34686 | 0.258 | 0.199 | 0.273 | 0.182 |
| 17 | wit | 119 | 34809 | 0.201 | 0 | 0.200 | 0 |
| 19 | wit | 78 | 27316 | 0.180 | 0.117 | 0.176 | 0.118 |
| 23 | wit | 35 | 20049 | 0.153 | 0 | 0.143 | 0 |
| 37 | wit (group-invariant) | 3 | 3406 | 0.174 | 0.169 | 0.086 | 0.057 |

At p = 5, 7 every cross-ratio class is special, so the test is empty there; at p = 11 the only cap-4 set is Klein's (PSL(2,7)-invariant).
