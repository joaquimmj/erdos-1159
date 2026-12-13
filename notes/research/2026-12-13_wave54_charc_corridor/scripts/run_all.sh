#!/bin/sh
# Reproduce the wave-54 computations.  Usage: sh run_all.sh WORKDIR   (WORKDIR = scratch directory for big files)
# Run from this scripts/ directory.  Single core, nice 19.  Total about 25 CPU-min.
set -e
W=$1; S=$(pwd); mkdir -p "$W"
gcc -O2 -o "$W/hc" hc_singer.c
gcc -O2 -o "$W/ls_light" ls_light.c
cd "$W"
for ph in "11 2" "13 2" "7 3" "11 3" "13 3" "113 1" "127 1" "167 1" "173 1"; do
  set -- $ph; nice -19 python3 "$S/dset.py" $1 $2 D_$1_$2.txt; done
# p^3 frontier (lane: C <= p-4, i.e. C <= 7 at q = 1331, C <= 9 at q = 2197; empty at q = 343)
for K in 12 11 10 7; do nice -19 ./hc D_11_3.txt $K 60 1 0; done
nice -19 ./ls_light D_11_3.txt 13 60 1 0 s1331_13.txt
for K in 9 10 11; do nice -19 ./hc D_7_3.txt $K 30 1 0; done
nice -19 ./hc D_7_3.txt 11 30 1 35
for kf in 35 103 172; do nice -19 ./hc D_7_3.txt 10 30 1 $kf; done
nice -19 ./hc D_13_3.txt 9 60 1 0
# forced tangents at point 0: lane q = 169 (C = 9 = p-4) and q = 121 (C = 8, p > C), prime controls
for D in D_113_1 D_11_2 D_127_1; do for kf in 0 12 24 36 61; do nice -19 ./hc $D.txt 8 10 1 $kf; done; done
for D in D_167_1 D_13_2 D_173_1; do for C in 8 9; do for kf in 0 17 34 51 85; do nice -19 ./hc $D.txt $C 10 1 $kf; done; done; done
for D in D_13_2 D_167_1 D_173_1; do for kf in 119 135; do nice -19 ./hc $D.txt 9 20 1 $kf; done; done
# forced essential points on the Fermat cubic
for spec in "13 2 D_13_2 9" "167 1 D_167_1 9" "173 1 D_173_1 9" "11 2 D_11_2 8" "113 1 D_113_1 8" "127 1 D_127_1 8"; do
  set -- $spec; q=$(head -1 $3.txt | cut -d' ' -f1)
  for frac in 10 30 50 70; do m=$(( (q*frac+99)/100 ))
    nice -19 python3 "$S/cubic_prep.py" $1 $2 $3.txt $m 1 cub_${q}_$m.txt
    nice -19 ./hc $3.txt $4 20 1 0 - cub_${q}_$m.txt; done; done
# stored witnesses (out/witnesses) and independent FFT verification
nice -19 ./hc D_13_2.txt 9 30 1 85 q169_C9_tangent85.txt
nice -19 ./hc D_167_1.txt 9 30 1 85 p167_C9_tangent85.txt
nice -19 ./hc D_13_2.txt 9 30 1 0 q169_C9_fermat119.txt cub_169_119.txt
python3 "$S/verify.py" D_13_2.txt q169_C9_tangent85.txt
python3 "$S/verify.py" D_167_1.txt p167_C9_tangent85.txt
python3 "$S/verify.py" D_13_2.txt q169_C9_fermat119.txt cub_169_119.txt
