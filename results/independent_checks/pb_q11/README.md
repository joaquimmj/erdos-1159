# Pseudo-Boolean confirmation of the q = 11 exclusions (VeriPB)

A third check of the PG(2,11) exclusions for s ≤ 20, by a different method: `gen_opb.py` writes each case
(k, s) and each t4 as an OPB instance (the normal form of `src/gen_cube.py` plus, with `--ext --e2 --lem`, the
counting rows and the rows of Lemma P and Lemma Δ of `results/counting/polynomial/NOTE.md`). RoundingSat with the
SoPlex LP solved each instance and VeriPB checked the proof (`q11_veripb.txt`: 32 instances, all
`s VERIFIED UNSATISFIABLE`, each ≤ 1 s except (6,20) t4 = 25 at 82.5 s).

- Coverage: every t4 of every case with s ≤ 20 except (6,20) t4 = 23 and 26, the same coverage as the level-1 LP
  with the lemmas; (6,20) is closed by DRAT (`results/q11_p0/6-20-*.tsv`). Like the certificates, this is conditional
  on Lemmas P and Δ; without `--lem`, (5,20) t4 = 21..23 get no verdict.
- Soundness tests: `python3 test_opb.py` (CNF and OPB agree on real normalised sets: Klein's 21-set and the PG(2,7)
  sets), `python3 lem_slack.py` (all lemma rows hold on Klein's set; summed Δ rows (336,168), (336,294)).
  VeriPB rejected three tampered controls (wrong formula, deleted proof line, altered Δ row).
- Tools: RoundingSat built with SoPlex, VeriPB; versions as in the run that produced `q11_veripb.txt`. Proof files are
  not archived.
- At q = 13 the same method gave no verdict on the s = 24 spectra in 280 s, and on search it was more than 10× slower
  than CaDiCaL, so it is not used further.
