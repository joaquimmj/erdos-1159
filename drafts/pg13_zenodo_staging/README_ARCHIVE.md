# Archive for the paper "c(PG(2,13)) = 5"

DRAFT of the files of a data/software record.  Nothing in this directory has been uploaded or published.

The paper (`pg13-paper.pdf`, sources in `pg13-paper-src.tar.gz`) proves by computer that the projective plane
PG(2,13) has no blocking set meeting every line in at most 4 points, so c(PG(2,13)) = 5.  Section 9 of the paper
(`sec_09_verification.tex`) lists what has to be trusted; Appendix A (`app_A_reproducibility.tex`) gives every
command.  This record contains everything the paper cites, the material produced afterwards to harden three weak points
that the paper admits, and the clausal proofs that are stored so far.

All paths below are relative to the root of the source tree (unpack `erdos-1159-src.tar.gz`, then unpack
`pg13-hardening.tar.gz` into `compute/pg13_final/` and the proof bundles into `compute/pg13_final/proof_archive/store/`;
section 3.0).

## 1. Files

| file | size | content |
|---|---:|---|
| `pg13-paper.pdf` | 1.3 MB | the paper |
| `pg13-paper-src.tar.gz` | 1.4 MB | LaTeX sources of the paper and `paper/pg13/checks/` (tracked files only) |
| `erdos-1159-src.tar.gz` | 30 MB | snapshot of the repository at the commit in `BUILD.txt`: `compute/`, `src/`, `results/`, `.github/`, `paper/pg13/`, `README.md`, `ENCODING.md`, `PRIOR_ART.md` and the three research notes the paper cites; 1,956 files |
| `pg13-hardening.tar.gz` | 2.0 MB | `c724_t38/` (case 7-24, t4 = 38), `c627_t40/` (case 6-27, t4 = 40), `proof_archive/` (scripts, inventory, sample plan, draft workflow) |
| `pg13-proofs-B825P.tar` | 0.2 MB | DRAT proofs (zstd -19) of the 30 covers of case 8-25, with `manifest.tsv`, `SHA256SUMS`, `tools.txt`, `verify_stored.out` |
| `pg13-proofs-T4.tar` | 1.13 GB | DRAT proofs (zstd -19) of all 7,259 items of T4 (the second derivation of Remark tmaxb; not used by the proof) |
| `pg13-proofs-SAMPLE.tar` | 6.36 GB | LRAT proofs (zstd -9) of a stratified sample of 47 items of the families the proof uses |
| `pg13-proof-c627t40-F0c0.lrat.gz` | 0.92 GB | LRAT proof (gzip -6) of one of the 8,239 cube formulas of case 6-27, t4 = 40 |
| `MANIFEST.tsv` | 1.2 MB | bundle, path, bytes and sha256 of every file inside every tar bundle (9,392 files) |
| `CITED_PATHS.tsv` | 34 kB | every `\path{...}` of the paper and the files of the source snapshot it resolves to |
| `make_bundle.sh`, `manifest.py`, `BUILD.txt` | | how the record was assembled (commit, tar and gzip versions) |
| `SHA256SUMS` | | sha256 of every file of the record except itself, `MANIFEST.tsv` and `CITED_PATHS.tsv` |

Total about 8.4 GB, one record.  `CITED_PATHS.tsv` status values: `file` (163), `dir` (42), `suffix` (116, a relative
name in the text with one matching file), `ambiguous` (31, a bare file name such as `run.sh` that the surrounding text
places in a directory), `pattern` (8, names with `<k>`, `<ks>` and similar placeholders), `external` (17: files of
other repositories such as `test/cnf/lrat-trim.c` of lrat-trim or `FormalConjectures/...`, file names written with a
placeholder such as `results/q11_p0/5-19-t.tsv` for `5-19-2.tsv` etc., uncompressed names of `.json.gz` files, and
command lines).

## 2. What each part proves

The proof of the paper, its trust base and its routes (A: exact level-one/level-two certificates; B: DRAT-checked
splits; C: LRAT-checked splits) are described in Section 9.  The record adds:

### 2.1 Case 7-24 with t4 = 38 (weak point W3): now machine-checked, simpler proof

`compute/pg13_final/c724_t38/`.  The paper excluded the single survivor (of 2,820 level-two vectors) of its T = 3 tree
by a written argument with Lemma P(P1).  The case is now excluded by level one and the root bound with T = 2 alone
(Lemma l2T(a), i.e. Prop. tmax(a)): with f(P) = v1(v1 - 1 - 2v2 - 5v3), (E2) gives sum f = 3,105; f <= 0 on S,
and outside S f > 0 only for the triple type (10,1,0,3), with f = 70; hence 70 x_tr >= 3,105, x_tr >= 45 > 42 = 2t2.
No tree, level two, (P1) or survivor is needed, and the argument holds for every k.

| certificate | sha256 | checked by |
|---|---|---|
| `certs/T2int_p13_k7_s24_t38.json` (multipliers 2, -2, -5) | `71cc5e0676bfe1df9805244ba06057cc602135f6270422bfc8a42e883a27025b` | `compute/lemmaT25/verify_l2bbTg.py` (unchanged, TMAX=2): `CASE IMPOSSIBLE (k,s,t4) = (7, 24, 38)`; `check_farkas_T2.py` (stdlib, exact, no propagation): `FARKAS-OK`, max w.x = 2940 < 3105 |
| `certs/T2_p13_k7_s24_t38.json` (generator output, one Farkas leaf) | `e5c609e18f839b9d8addc353064d5aa0b584cad85ec8e08ad3fbdf34bceca82d` | both checkers (953.03 < 1406.84) |
| `certs/BB_T3_p13_k7_s24_t38.json` (T = 3 with (P1) as a type restriction; 47 nodes, 7 vectors) | `88a5259e11ebb5d9242797e33f84001374f65f077994c880d6fc0abeb9ec72a9` | `verify_l2bbT4bb.py`: 7 of 7 certified, `CASE IMPOSSIBLE` (second derivation, not needed) |
| `certs/T3_p13_k7_s24_t38.json.gz` (the paper's T = 3 tree, now archived) | content `2e0924568cdcf968a139e83efde98886876e92053660833a650a2c3f820252b9` (= Table A724), file `04d8850d9f0562aa0d5c846e0427449b19848438b973f61838eac6225647c0cc` | `compute/c724_l2box/verify_l2bbT4.py`: 2,819 of 2,820 certified, 1 survivor (no longer used) |

The new proof rests on (E2) and Prop. tmax(a), which the paper already used for this case (Lemma l2T with T = 3).
Side result, not used: with TMAX=2 T4BOX=1 every 7-24 value t4 = 31,...,40 has a certificate accepted by
`verify_l2bbTg.py` (`c724_t38/side/`); the same inequality excludes t4 = 39 (3,990 > 70 * 48 = 3,360).

### 2.2 Case 6-27 with t4 = 40 (weak point W2): NOT certified

`compute/pg13_final/c627_t40/`.  The sub-case still rests on the three exhaustive search programs (assumption A:search
of Section 9).  A certificate route was built: `gen640.py` (sha256 `592002927dce9340673edadedd8065ac5cdca43daad7ff357a63fde19426fd05`)
encodes (D1)-(D3) and (D5) of Lemma 640red plus three consequences of the case (D6)-(D8) that are derived in
`c627_t40/README.md` section 2 but are not proved in the paper; the case is split into 7 x 1,177 = 8,239 cube formulas
with 274,092 variables and 4,880,335 clauses each.  Two cubes are refuted with LRAT proofs accepted by both pinned
checkers (lrat-check-strict `c VERIFIED`, lrat-trim `s VERIFIED`):

| cube | CNF sha256 | LRAT text sha256, bytes | stored |
|---|---|---|---|
| F=0, slope-2 index 0 | `97e38726432289c3a242766a6891672c09e1a4c28c8d61914609789da3e3e1a5` | `8e33c402eae1cc80f3ca38cf9f649fce2590d553e5e36bbbda31fdbb2ade1e7b`, 3,390,511,899 | yes: `pg13-proof-c627t40-F0c0.lrat.gz` (gzip sha256 `7ff627afa99ee5c844820a9cbc71ddc19ea79b348a601e59927aaee1c74b7e7c`, 917,759,392 bytes) |
| F=6, slope-2 index 1176 | `1f8ac485bc073a85a8dc3e56f950cb1a3e8936e8a8cb5eae93cf0ccdc1698454` | `4aeef257e1fe48b5f8253499ff6491a0a82cfe2f0cb1fea0e74357838e80c019`, 3,377,705,694 | no (regenerated bit for bit by a second run) |

8,237 cubes remain (about 2,300 core-hours with checking [estimate]).  Note: `c627_t40/README.md` section 4 and
`c627_t40/paper_snippet_627.tex` state 282,711 variables and 4,896,559 clauses; those numbers belong to an earlier
version of the formula.  The certified formulas have the header `p cnf 274092 4880335`.

### 2.3 Stored clausal proofs (weak point W1): partly stored

`compute/pg13_final/proof_archive/`.  The original DRAT/LRAT proofs were checked on CI runners and not stored.  With
the pinned tools (CaDiCaL 3.1.0 `e4d9bd93`, kissat 4.0.4 `8af8e56f`, xccl 1.3, drat-trim `2e3b2dc`, lrat-check-strict
(patched, source `e22e60b14e4232d0`), lrat-trim 0.2.1-rc3) the solvers are deterministic: regenerated proofs have the
logged hashes (all 30 covers of 8-25, all 7,259 T4 items, B627 cube 707, T3 frame 1441, B739 item 12484).

| bundle | items | used by the proof | checkers (all OK) | sha256 of the chunk's `SHA256SUMS` |
|---|---:|---|---|---|
| `pg13-proofs-B825P.tar` | 30 | yes (Prop. B825, covers of 8-25) | drat-trim, then lrat-check-strict and lrat-trim on the LRAT written by `drat-trim -L` | `cbee3b57ecd7610bc7a444ea9cc9b33cf7a3c60fe131b657cf67f0a842631362` |
| `pg13-proofs-SAMPLE.tar` | 47 | sample of used families: route C 19, T3 6, B627 4, B825C 4, B825 2, 9-28/10-31 leaves 12 | as above (route C: LRAT directly) | `39b8e9b22cd321b7e8c711cfd66211606d9dac003b3f6f1878321cd981a84e82` |
| `pg13-proofs-T4.tar` | 7,259 | no (Remark tmaxb) | as above | `58b1e6dd61b08d8e48c9a803e7f28695b3a0b4f78f871e2e43e8628df66aa8f8` |

Every stored proof is bound to its formula: the CNF is rebuilt by `proof_archive/mkcnf.py` from the repository
generators and its hash equals the hash in the original run log.  For 9-28, 10-31 and route C no proof hash was
logged, so their stored proofs are new refutations of the logged formulas (for route C, cases 7-25, 8-27, 9-29
(xccl 1.0) and 10-32, 11-34 (xccl 1.2) give different, shorter proofs with xccl 1.3).  The 7 sampled items of 7-24
(t4 = 39) and 8-26 are verified by drat-trim only (kissat proofs with RAT lemmas in the core) and are not stored.

## 3. How to re-check

Times are single runs on a shared 4-core machine [estimate].

### 3.0 Setup

    sha256sum -c SHA256SUMS                                   # all OK
    python3 -I manifest.py --check .                          # MANIFEST-CHECK OK 9392 files (a few minutes)
    mkdir erdos-1159 && tar -xzf erdos-1159-src.tar.gz -C erdos-1159 --strip-components=1
    cd erdos-1159 && mkdir -p compute/pg13_final && tar -xzf ../pg13-hardening.tar.gz -C compute/pg13_final
    mkdir -p compute/pg13_final/proof_archive/store
    for b in B825P T4 SAMPLE; do tar -xf ../pg13-proofs-$b.tar -C compute/pg13_final/proof_archive/store; done

Checkers for 3.3 and 3.4: `XB=<build dir> source compute/xcc/tools.sh` clones drat-trim (commit
`2e3b2dc0ecf938addbd779d42877b6ed69d9a985`) and CaDiCaL (commit `e4d9bd93af444c6575a908a24da2c4130cb2a1c7`, which
contains `test/cnf/lrat-trim.c`) into `$XB`, builds lrat-check-strict (with `compute/xcc/lrat-check-strict.patch`) and
lrat-trim, and checks the source hashes (needs git, gcc and access to GitHub).  Then
`(cd $XB/drat-trim-src && gcc -std=gnu99 -O2 -o drat-trim drat-trim.c)`.  Put the three binaries in one directory
`$BIN`; the expected binary hashes are in each chunk's `tools.txt`.

### 3.1 Everything the paper already accepts

The commands of Appendix A of the paper, each with the line it prints on success (counting and polynomial
certificates, route A, acceptance programs of routes B and C, the search programs of 6-27 with t4 = 40).  They need
only the source snapshot.

### 3.2 Case 7-24, t4 = 38 (seconds, standard library only)

    bash compute/pg13_final/c724_t38/run.sh

Expected output: `compute/pg13_final/c724_t38/run_quick.out` (it contains `FARKAS-OK` twice and
`CASE IMPOSSIBLE (k,s,t4) = (7, 24, 38)` three times).  `FULL=1` also re-verifies the T = 3 tree (about 17 min;
`2820 integer level-1 type vectors, 2819 level-2 certificates verified exactly` and one survivor).  `REGEN=1`
regenerates the certificates (needs numpy, scipy, highspy).  Also `sha256sum -c SHA256SUMS` inside `c724_t38/`.

### 3.3 Stored proofs (no solver)

    BIN=$BIN bash compute/pg13_final/proof_archive/verify_stored.sh compute/pg13_final/proof_archive/store/B825P_0of1
    BIN=$BIN bash compute/pg13_final/proof_archive/verify_stored.sh compute/pg13_final/proof_archive/store/SAMPLE
    BIN=$BIN bash compute/pg13_final/proof_archive/verify_stored.sh compute/pg13_final/proof_archive/store/T4_0of1

Each prints one `VERIFY ... OK` line per proof and a final line
`VERIFY-SUMMARY ...: N of N kept proofs re-checked OK` with N = 30, 47 and 7,259 (the archived outputs are
`verify_stored.out` in each chunk).  B825P takes minutes; T4 of the order of one to two hours; SAMPLE several hours,
dominated by the largest route-C items [estimate].  Python 3, zstd and the repository generators are needed to rebuild
the CNFs.

### 3.4 The stored cube of 6-27, t4 = 40 (of the order of 20 min per checker [estimate], about 4.5 GB of disk)

    python3 -I compute/pg13_final/c627_t40/gen640.py 0 --cube2 0 > f0.cnf
    sha256sum f0.cnf                         # 97e38726432289c3a242766a6891672c09e1a4c28c8d61914609789da3e3e1a5
    gzip -dc ../pg13-proof-c627t40-F0c0.lrat.gz > f0.lrat
    sha256sum f0.lrat                        # 8e33c402eae1cc80f3ca38cf9f649fce2590d553e5e36bbbda31fdbb2ade1e7b
    $BIN/lrat-check-strict f0.cnf < f0.lrat  # c VERIFIED, exit 0
    $BIN/lrat-trim --rup -S --no-trim -q f0.cnf f0.lrat; echo $?   # s VERIFIED, 20

`bash compute/pg13_final/c627_t40/run640.sh` re-solves a cube and streams its proof into both checkers (needs CaDiCaL
3.1.0 at `e4d9bd93`; about 600 s solver time per cube); `python3 compute/pg13_final/c627_t40/accept640.py` checks a
results file (on `results_r640.txt` with `--subset 0:0,6:1176`: `ACCEPTED (SUBSET)`; without it: `NOT ACCEPTED`,
8,237 items missing).

### 3.5 Rebuilding this record

    bash compute/pg13_final/zenodo/make_bundle.sh <commit>

gives byte-identical bundles for the same commit, file contents and tar/gzip versions (`BUILD.txt`); `MANIFEST.tsv`
depends on the file contents only.

## 4. What still has to be trusted

Unchanged from Section 9 of the paper except where stated.

1. Generators emit the formulas the paper describes (A:gen); verifiers and checkers are correct (A:verif, A:drat,
   A:lrat); acceptance programs check what they claim (A:accept).
2. Integrity of the archived job logs (A:logs) for every item whose proof is not stored: all of route C except 19
   sampled items, the frames of Prop. tmax(a) except 6, 6-27 with t4 = 39 except 4 cubes, 8-25 except the 30 covers
   and 6 sampled items, 9-28 and 10-31 except 12 leaves, and all of 7-24 with t4 = 39 and 8-26.  Prop. tmax(a), on
   which the new proof of 7-24 with t4 = 38 also rests, is in this list (6 of 1,711 frames stored).
3. 7-24 (t4 = 39) and 8-26: drat-trim is the only checker (RAT lemmas); no second checker has been run.
4. Exhaustive search (A:search) for 6-27 with t4 = 40: unchanged; 2 of 8,239 cube formulas certified, and the route
   would in addition need written proofs of (D6)-(D8).
5. 7-24 with t4 = 38: no longer needs Lemma P(P1) or a hand argument; it needs (E2) and Prop. tmax(a) only.
6. The 9-28 and 10-31 leaf formulas are tied to the logs only through the base-formula hash and `units.py`.

Regenerating the proofs that are not stored is possible with the draft workflow `proof_archive/regen_proofs.yml`
(not installed; costs in `proof_archive/DISPATCH.md`: about 90 runner-hours and 31 GB, band 25-88 GB, for the frames,
6-27 with t4 = 39 and 8-25; about 475 runner-hours and 220 GB for 7-24 with t4 = 39 and 8-26; about 9,000 runner-hours,
hashes only, for 9-28, 10-31 and route C [estimate]).
